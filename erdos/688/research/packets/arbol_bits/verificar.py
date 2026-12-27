"""Control exacto de las máscaras de B-317 sin importar ni Lean ni el generador."""
from pathlib import Path
from math import prod, isqrt
from functools import lru_cache
from array import array
import json,lzma,re,sys

HERE=Path(__file__).resolve().parent
B=1<<32
def check(ok,why):
    if not ok:
        raise ValueError(why)

def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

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
    a,w=item
    m,z,a0,c=t
    check(a==a0 and type(a)==int and 0<=a<S,'fase')
    check(len(w)==m and 0<m<=b<2048 and z==encode(w),'cifras')
    check(all(type(v)==int and 0<=v<(1<<20) for v in w),'peso')
    check(all(not any(w[(a-1)%p::p]) for p in F),'prefijo')
    cap=[maximum(z,p) for p in R]
    check(c==encode(cap),'máximos')
    check(sum(cap)<sum(w),'margen')
    x=0
    for j in range(b+1-m):
        x|=1<<((a+j)%S)
        x|=1<<((m+1-a+j)%S)
    return x

def expand(u,S,p):
    mask0=(1<<S)-1
    v=0
    for j in range(p):
        v|=(u&mask0)<<(S*j)
    return v

def close(M,S):
    check(M==(1<<S)-1,'incompleto')

def listed(code,name,P):
    raw='private def '+name+' : List ℕ := ['+', '.join(map(str,P))+']\n'
    check(code.count(raw)==1,'lista de primos')

def reject(func,why):
    try:
        func()
    except ValueError as err:
        check(str(err)==why,'causa')
        return
    raise RuntimeError("no rechazado")

def negative():
    u=expand(29,3,7)
    check(all((u>>j)&1==(29>>(j%3))&1 for j in range(21)),'levantar')
    reject(lambda:close(u,21),'incompleto')
    reject(lambda:listed("private def r : List ℕ := [7, 11, 12]\n","r",[7,11,13]),'lista de primos')
    w=[1]*6+[0]
    def trial(W=w,D=0,A=0,R=(),m=7):
        return leaf(7,7,[7],R,(0,W),(m,encode(W),A,D))
    check(trial()==3,'reflexión')
    reject(lambda:trial(A=1),'fase')
    reject(lambda:trial(m=6),'cifras')
    reject(lambda:trial([1]*7),'prefijo')
    reject(lambda:trial([1<<20]+[0]*6),'peso')
    reject(lambda:trial(D=2,R=[11]),'máximos')
    reject(lambda:trial([1]+[0]*6,D=1,R=[11]),'margen')
    print("VIOLATION: ocho alteraciones rechazadas por su causa")
    return 10

def main():
    if '--self-test' in sys.argv:
        return negative()
    code=(HERE.parents[2]/'PriceBranch.lean').read_text(encoding='utf-8')
    data=json.loads(lzma.decompress((HERE.parent/'ramas_cortas'/'datos.json.xz').read_bytes()))
    tickets=[tuple(int(z,0) for z in t) for t in re.findall(
        r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩",code)]
    i=nr=nc=na=0
    start=599
    for b,r,initial,levels in data:
        check(b==start and b<=r<=630 and initial==13 and 1<=len(levels)<=4,'bloque')
        start=r+1
        S=7*11
        M=0
        listed(code,'primes'+str(r),primes(7,r))
        for (p,W),q in zip(levels,primes(13,r)):
            check(p==q,'orden')
            F,R=primes(7,p),primes(p+1,r)
            suffix=f'{r}p{p}'
            listed(code,'front'+suffix,F)
            listed(code,'rest'+suffix,R)
            before=S-M.bit_count()
            M=expand(M,S,p)
            S*=p
            check(S==prod(F) and S-M.bit_count()==before*p,'hijos')
            for item in W:
                M|=leaf(b,S,F,R,item,tickets[i])
                i+=1
                nc+=len(R)
                na+=len(item[1])
            nr+=1
        close(M,S)
    check(start==631 and i==len(tickets)==2660,'intervalo')
    print("CONTROL_OK",len(data),nr,i,na,nc,"599..630")
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
