"""Control exacto de las tablas de B-326 sin importar ni Lean ni el generador."""
from pathlib import Path
from math import prod, isqrt
from functools import lru_cache
from array import array
import json,re,sys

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

def unpack(z,m):
    check(0<=z<1<<(32*m),"desbordamiento")
    if array("I").itemsize==4:
        s=array("I")
        s.frombytes(z.to_bytes(4*m,'little'))
        if sys.byteorder!="little":
            s.byteswap()
        return s
    return [(z>>(32*i))%B for i in range(m)]

def leaf(b,S,F,R,item,completo):
    m,z,a,c=item
    check(0<=a<S,'fase')
    check(0<m<=b<4096,'ventana')
    w=unpack(z,m)
    check(max(w)<(1<<19),'peso')
    check(all(not any(w[(a-1)%p::p]) for p in F),'prefijo')
    cap=unpack(c,len(R))
    check(max(cap)<1<<31,"umbral")
    if completo:
        check(list(cap)==[maximum(z,p)for p in R],"máximos")
    diff=sum(w)-sum(cap)
    check(diff>0,"margen")
    return diff

def positive(text):
    ref='check_ok (q := 11) (b := 2477) (r := 2502) (k := 49) (ps := ending)'
    check(text.count(ref)==1,"uso positivo")
    t=text.split('private def ending : List (ℕ × ℕ) :=')[1].split(']')[0]
    L=[(int(p),int(a))for p,a in re.findall(r"\((\d+),(\d+)\)",t)]
    check(witness(11,2502,L)==2477,"extremo")
    data=json.loads((HERE/'2502.json').read_bytes())
    check(data=={'n':2502,'q':11,'residuos':[a for p,a in L]},"origen")
    return len(L)

def block(code,b,r,k,completo):
    F=primes(13,k);S=prod(F);R=primes(k+1,r)
    for name,p in [('front',F),('rest',R)]:
        check(code.count('private def '+name+str(r)+' : List ℕ := '+str(p)+'\n')==1,"primos de la prueba")
    ref=f"apply exclude19 (S := {S}) (front := front{r}) (rest := rest{r}) (vs := table{r}) _ _ _ hb hr\n"
    check(code.count(ref)==1,"uso")
    ts=code.split('private def table'+str(r)+' : List Ticket :=')[1].split(']')[0]
    values=[tuple(int(z,0) for z in t)for t in re.findall(
        r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩",ts)]
    gaps=[];seen=set()
    for t in values:
        gaps.append(leaf(b,S,F,R,t,completo))
        m,_,a,_=t
        for j in range(b+1-m):
            seen.add((a+j)%S)
            seen.add((m+1-a+j)%S)
    check(len(seen)==S,"faltan fases")
    return len(gaps),len(gaps)*len(R),min(gaps),S

def negative():
    def reject(f,why):
        try:
            f()
        except ValueError as err:
            check(str(err)==why,"otro motivo")
            return
        raise RuntimeError("no rechazado")
    reject(lambda:witness(11,13,[(13,3)]),"primos")
    reject(lambda:witness(11,13,[(11,11),(13,3)]),"residuo")
    reject(lambda:witness(11,13,[(11,1),(13,3)]),"hueco")
    def test(w,a=0,c=1):
        m=len(w)
        return leaf(m,13,[13],[17],(m,encode(w),a,c),True)
    check(test([1,1])==1,"bueno")
    for m in [2047,2048,4095]:
        w=[int(i%13!=0)for i in range(1,m+1)]
        check(test(w,0,maximum(encode(w),17))>0,"frontera")
    reject(lambda:test([1]*4096),"ventana")
    reject(lambda:test([1,1<<19]),"peso")
    reject(lambda:test([1,1],1),"prefijo")
    reject(lambda:test([1,1],0,0),"máximos")
    reject(lambda:test([1,1],0,1<<31),"umbral")
    reject(lambda:test([1,1],0,1<<32),"desbordamiento")
    reject(lambda:test([0,1]),"margen")
    text=(ROOT/'WideExact.lean').read_text()
    reject(lambda:positive(text.replace('ps := ending','ps := other')),"uso positivo")
    text=(ROOT/'WideThirteen.lean').read_text()
    reject(lambda:block(text.replace("vs := table1970","vs := table2038"),1871,1970,17,False),"uso")
    print("VIOLATION: doce alteraciones rechazadas por su causa")
    return 10

def main():
    if "--self-test" in sys.argv:
        return negative()
    completo="--completo" in sys.argv
    A=positive((ROOT/'WideExact.lean').read_text())
    j=1871;counts=[]
    for f,ends in [("WideThirteen",[1970,2038,2128,2190,2238,2280,2310,2340,2360]),
                   ("WideMiddle",[2380,2398,2410]),("WideLast",[2502])]:
        code=(ROOT/(f+'.lean')).read_text()
        for r in ends:
            head=f"theorem exclude_{j}_{r} (n : ℕ) (hb : {j} ≤ n) (hr : n ≤ {r}) :\n    ¬Feasible 13 n := by"
            check(code.count(head)==1,"enunciado")
            k=17 if r<=2038 else 19 if r<2502 else 23
            counts.append(block(code,j,r,k,completo))
            j=r+1
    check(j==2503,"cierre")
    print("CONTROL_OK",A,len(counts),sum(z[0]for z in counts),sum(z[1]for z in counts),
          min(z[2]for z in counts),sum(z[3]for z in counts),"1871..2502",
          "con máximos" if completo else "sin recalcular máximos")
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
