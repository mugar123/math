"""Reproduce B-329 en aritmética entera. No invoca los programas de búsqueda."""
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
    from hashlib import sha256
    h=Path(__file__).parent
    blocks=[(2503,2592,498,"588d5fbce9790ccfe0aebd4f20900397541d8ccb8b4c6dd150ca53c2bdaaaac6"),
        (2593,2632,713,"4f53b2b39bff73d5e218a63bbf1b7235cf6b8705c77d40bb7f47035707b16d6a"),
        (2633,2662,906,"87654a8cc19d4414ae408e9654614547ec2caba8338f5d4e4538a31b0acd3904")]
    complete="--completo" in sys.argv
    emit="--emitir" in sys.argv
    count=0
    for name,(b,r,t,digest) in zip("abc",blocks):
        data=(h/(name+".json.xz")).read_bytes()
        require(sha256(data).hexdigest()==digest,"huella")
        item=json.loads(lzma.decompress(data))
        require(item[:4]==[13,b,r,23] and len(item[-1])==t,"bloque")
        if "--self-test" in sys.argv:return adversaries(item)
        if emit:
            print(b,r,t)
            for a,w,P in item[-1]:print(a,len(w),*w,*P)
        elif complete:count+=block(*item,"--directo" in sys.argv,True)
        else:
            a,w,P=item[-1][0]
            require(all(not any(w[(a-1)%p::p]) for p in (13,17,19,23)),"marca")
            require(deficit(w,primes(29,r),P,True)>0,"muestra")
            count+=1
    z=json.loads((h/"once.json").read_text())
    require(len(z)==18,"cantidad")
    b=2503
    if emit:print(len(z))
    for row in z:
        n,V=row["n"],row["residuos"]
        P=primes(11,n)
        require(11==row["q"] and P[-1]==b and len(V)==len(P),"lista")
        if emit:print(n,len(V),*V)
        free=set(range(1,n+1))
        for p,a in zip(P,V):
            require(type(a)==int and 0<=a<p,"resto")
            free.difference_update(range(a or p,n+1,p))
        require(not free,"hueco")
        b=n+1
    require(b==2663,"fin")
    if not emit:print("CONTROL_OK",len(z),"listas y",count,"hojas","completo" if complete else "muestra")
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
