"""Control exacto de las tablas de B-322 sin importar ni Lean ni el generador."""
from pathlib import Path
from math import prod, isqrt
from functools import lru_cache
from array import array
import json,lzma,re,sys

HERE=Path(__file__).resolve().parent
B=1<<32
PK=HERE.parent
ROOT=HERE.parents[2]
def check(ok,why):
    if not ok:
        raise ValueError(why)

@lru_cache(None)
def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def witness(q,r,classes):
    P=primes(q,r)
    check(P==[p for p,_ in classes],"primos")
    hits=[0]*(r+1)
    for p,a in classes:
        check(0<=a<p,"residuo")
        for j in range(a or p,r+1,p):
            hits[j]+=1
    check(0 not in hits[1:],"hueco")
    return P[-1]

def encode(w):
    if sys.byteorder=='little' and array("I").itemsize==4:
        return int.from_bytes(array("I",w),"little")
    return int.from_bytes(b"".join(v.to_bytes(4,"little") for v in w),"little")

@lru_cache(None)
def mask(p):
    return (1<<(p*32))-1

def maximum(z,p):
    c=mask(p)
    while z>c:
        z=(z&c)+(z>>(p*32))
    if sys.byteorder=='little' and array("I").itemsize==4:
        return max(memoryview(z.to_bytes(p*4,'little')).cast("I"))
    return max((z>>(32*j))%(1<<32) for j in range(p))

def leaf(b,S,F,R,item,t):
    a,w,C=item
    m,z,a0,c=t
    check(a==a0 and type(a)==int and 0<=a<S,'fase')
    check(len(w)==m and 0<m<=b<2048 and z==encode(w),'cifras')
    check(all(type(v)==int and 0<=v<(1<<20) for v in w),'peso')
    check(all(not any(w[(a-1)%p::p]) for p in F),'prefijo')
    cap=[maximum(z,p) for p in R]
    check(c==encode(cap) and (C is None or C==cap),'máximos')
    check(sum(cap)<sum(w),'margen')
    return sum(w)-sum(cap)

def positive(code,q,start,end,origin):
    rows=re.findall(r"private def w(\d+)_(\d+) : List \(ℕ × ℕ\) :=\s+\[([^\]]*)\]",code)
    refs=re.findall(r"check_ok \(q := (\d+)\) \(b := (\d+)\) \(r := (\d+)\) \(k := (\d+)\) \(ps := w(\d+)_(\d+)\)",code)
    check(len(rows)==len(refs)==len(origin),"número")
    lookup={item["n"]:item for item in origin}
    j=start
    total=0
    for (Q,N,T),ref in zip(rows,refs):
        r=int(N)
        check(int(Q)==q and j<=r<=end,"bloque")
        check(tuple(map(int,ref))==(q,j,r,isqrt(r)-1,q,r),"referencia")
        L=[(int(p),int(a))for p,a in re.findall(r"\((\d+),(\d+)\)",T)]
        check(witness(q,r,L)==j,"extremo")
        data=lookup[r]
        check(data["q"]==q and [a for p,a in L]==data["residuos"],"origen")
        j=r+1
        total+=len(L)
    check(j==end+1,"tramo")
    return total

def block(code,b,r,k,W):
    F=primes(11,k);S=prod(F);R=primes(k+1,r)
    for name,p in [('front',F),('rest',R)]:
        check(code.count('private def '+name+str(r)+' : List ℕ := '+str(p)+'\n')==1,"primos de la prueba")
    ref=f"apply exclude (S := {S}) (front := front{r}) (rest := rest{r}) (vs := table{r}) _ _ _ hb hr\n"
    check(code.count(ref)==1,"uso")
    ts=code.split('private def table'+str(r)+' : List Ticket :=')[1].split(']')[0]
    values=[tuple(int(z,0) for z in t)for t in re.findall(
        r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩",ts)]
    check(len(W)==len(values),"hojas")
    gaps=[];seen=set()
    for item,t in zip(W,values):
        gaps.append(leaf(b,S,F,R,item,t))
        m,_,a,_=t
        for j in range(b+1-m):
            seen.add((a+j)%S)
            seen.add((m+1-a+j)%S)
    check(len(seen)==S,"faltan fases")
    return len(W),len(W)*len(R),min(gaps)

def negative():
    def reject(f,why):
        try:
            f()
        except ValueError as err:
            check(str(err)==why,"otro motivo")
            return
        raise RuntimeError("no rechazado")
    reject(lambda:witness(7,11,[(11,3)]),"primos")
    reject(lambda:witness(7,11,[(7,8),(11,3)]),"residuo")
    reject(lambda:witness(7,11,[(7,1),(11,3)]),"hueco")
    def test(w,a=0,c=1):
        return leaf(2,11,[11],[13],(a,w,None),(2,encode(w),a,c))
    check(test([1,1])==1,"bueno")
    reject(lambda:test([1,2**20]),"peso")
    reject(lambda:test([1,1],1),"prefijo")
    reject(lambda:test([1,1],0,0),"máximos")
    reject(lambda:test([0,1]),"margen")
    text=(ROOT/'TableSeven.lean').read_text()
    data=json.loads((PK/'puente_siete/testigos.json').read_bytes())
    reject(lambda:positive(text.replace('ps := w7_910','ps := w7_918'),7,907,1870,data),"referencia")
    text=(ROOT/'TablePrices.lean').read_text()
    reject(lambda:block(text.replace("vs := table936","vs := table946"),907,936,11,[]),"uso")
    print("VIOLATION: nueve alteraciones rechazadas por su causa")
    return 10

def main():
    if "--self-test" in sys.argv:
        return negative()
    A=positive((ROOT/'TableSeven.lean').read_text(),7,907,1870,
               json.loads((PK/'puente_siete/testigos.json').read_bytes()))
    B=positive((ROOT/'TableEleven.lean').read_text(),11,1871,2477,
               json.loads((PK/'testigos_once/testigos.json').read_bytes()))
    blocks=[]
    for b,r in [(907,936),(937,946),(947,952)]:
        W=[(a,[0 if i%11==a else min(i,b+1-i,b//3) for i in range(1,b+1)],None) for a in range(11)]
        blocks.append((11,b,r,11,W))
    more,_=json.loads(lzma.decompress((PK/'once_trece/datos.json.xz').read_bytes()))
    blocks.extend(z for z in more if z[0]==11)
    first=907
    code=(ROOT/'TablePrices.lean').read_text()
    counts=[]
    for q,b,r,k,W in blocks:
        check(first==b and b<=r<=1290,"hueco de pruebas")
        counts.append(block(code,b,r,k,W))
        first=r+1
    check(first==1291,"cierre")
    print("CONTROL_OK",A,B,len(blocks),sum(z[0]for z in counts),sum(z[1]for z in counts),
          min(z[2]for z in counts),"907..1290")
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
