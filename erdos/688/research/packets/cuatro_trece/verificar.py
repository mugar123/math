"""Reproduce B-314 en aritmética entera. No invoca los programas de búsqueda."""
from math import isqrt,prod
from pathlib import Path
from array import array
from functools import lru_cache
import sys,json,lzma

def require(test,*what):
    if not test:raise ValueError(what)

@lru_cache(None)
def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

@lru_cache(None)
def layers(p,bits):
    mask=(1<<(p*bits))-1
    ones=mask//((1<<bits)-1)
    return mask,ones,ones<<(bits-1)


@lru_cache(None)
def steps(p,bits,stages):
    return [((p<<j)*bits,layers(p<<j,bits)[0]) for j in range(stages-1,0,-1)]

def deficit(w,R,caps,direct):
    require(len(R)==len(caps) and all(type(t)==int and t>=0 for t in caps),"topes")
    s=sum(w)
    if direct or sys.byteorder!='little' or array('I').itemsize!=4 or array('H').itemsize!=2:
        for p,t in zip(R,caps):
            sums=[0]*p
            for i,v in enumerate(w):
                sums[(i+1)%p]+=v
            require(max(sums)<=t,"tope superado",p)
            require(max(sums)==t,"máximo",p)
        return s-sum(caps)
    bound=max(w)*((len(w)+R[0]-1)//R[0])
    bits=16 if bound<32768 else 32
    require(bound<1<<(bits-1) and max(caps)<1<<(bits-1),"acarreo")
    z=int.from_bytes(array("H" if bits==16 else "I",w),"little")
    m=len(w)
    high=max(w)
    for p,t in zip(R,caps):
        if p>=m:
            require(t==high,"unitaria",p)
            continue
        a=z
        c,ones,flag=layers(p,bits)
        for shift,limit in steps(p,bits,((m-1)//p).bit_length()):
            a=(a&limit)+(a>>shift)
        a=(a&c)+(a>>(p*bits))
        if (flag+t*ones-a)&flag!=flag:raise ValueError(("tope superado",p))
    return s-sum(caps)

def block(q,b,r,k,rows,direct=False,detail=False):
    require(q in (11,13) and q<=k<=b<=r<=3000,"dominio")
    P=primes(q,k);R=primes(k+1,r);M=prod(P)
    require(len(P)==4 and P[-1]==k and R,"prefijo")
    seen=set()
    gaps=[]
    for a,w,caps in rows:
        m=len(w)
        require(type(a)==int and 0<=a<M and k<=m<=b,"fase")
        require(all(type(v)==int and v>=0 for v in w),"peso")
        for p in P:
            require(not any(w[(a-1)%p::p]),"prefijo cobrado")
        g=deficit(w,R,caps,direct)
        require(g>0,"margen",q,b,r,k,a,g)
        gaps.append(g)
        for t in range(b+1-m):
            seen.add((t+a)%M)
            seen.add((t+m+1-a)%M)
    require(len(seen)==M,"faltan fases")
    if detail:print("BLOQUE",q,b,r,k,M,len(rows),min(gaps),flush=True)
    return len(rows)

def adversaries(t):
    def reject(f,kind):
        try:
            f()
        except ValueError as err:
            require(err.args[0][0]==kind,"causa",err.args)
            return
        raise RuntimeError("aceptó el error")
    q,b,r,k,A=t
    a,w,caps=A[0]
    reject(lambda:block(q,b,r,k,[]),"faltan fases")
    reject(lambda:block(q,b,r,k,[[a,[1]*b,caps]]),"prefijo cobrado")
    reject(lambda:block(q,b,r,k,[[a,[0]*b,[0]*len(caps)]]),"margen")
    reject(lambda:block(q,b,r,k,[[a,[-1]*b,caps]]),"peso")
    reject(lambda:block(q,b,r,k,[[a,w,[0]*len(caps)]]), "tope superado")
    reject(lambda:block(q,b,r,19,[]),"prefijo")
    print("VIOLATION: se rechazaron seis alteraciones de fases, pesos, topes y primos")
    return 10

def main():
    item=json.loads(lzma.decompress(Path(__file__).with_name("datos.json.xz").read_bytes()))
    require(item[:4]==[13,2411,2477,23],"intervalo")
    if "--self-test" in sys.argv:return adversaries(item)
    leaves=block(*item,"--directo" in sys.argv,"--detalle" in sys.argv)
    print("CONTROL_OK",item[:4],leaves,prod(primes(13,23)))
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
