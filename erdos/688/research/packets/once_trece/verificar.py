"""Reproduce B-313 en aritmética entera. No invoca los programas de búsqueda."""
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

def ends(h,k,p):
    u,s=divmod(h,p)
    v,t=divmod(k,p)
    c=p*u*v+u*t+v*s
    return c+max(0,s+t-p),c+min(s,t)

def triangle(q,r,detail):
    minima=[]
    for b in primes(q,r):
        h=b//3
        k=b+1-h
        gap=h*k-sum(ends(h,k,p)[1] for p in primes(q,b))
        gap+=sum(ends(h,k,p*q)[0] for p in primes(q+1,b))
        require(gap>0,"triángulo",q,b,gap)
        minima.append((gap,b))
    if detail:print("INICIOS",q,r,len(minima),min(minima))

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
    require(1<=len(P)<=3 and P[-1]==k and R,"prefijo")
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

def fraction(q,n,k,c,d,terms,detail=False):
    require((q,n,k) in [(11,1321,17),(13,2477,19)] and 2*c==n+1,"prueba")
    require(type(d)==int and d>0,"unidad")
    P=primes(q,k)
    L={p:d for p in primes(k+1,n)}
    W={x:d for x in range(1,n+1) if all((x-c)%p for p in P)}
    for p,a,f in terms:
        require(all(type(t)==int for t in (p,a,f)) and p in L and 0<=a<p and 0<f<=d,"residuo")
        L[p]-=f
        require(L[p]>=0,"exceso")
        for x in range(a or p,n+1,p):
            if x in W: W[x]-=f
    v=sum(max(0,x) for x in W.values())
    require(v<=sum(L.values()),"déficit")
    if detail:print("MEZCLA",q,n,len(W),len(L),d,len(terms),v,sum(L.values()),sum(L.values())-v)

def adversaries(blocks,mixtures):
    def reject(f,kind):
        try:
            f()
        except ValueError as err:
            require(err.args[0][0]==kind,"causa",err.args)
            return
        raise RuntimeError("aceptó el error")
    q,b,r,k,A=blocks[0]
    a,w,caps=A[0]
    reject(lambda:block(q,b,r,k,[]),"faltan fases")
    reject(lambda:block(q,b,r,k,[[a,[1]*b,caps]]),"prefijo cobrado")
    reject(lambda:block(q,b,r,k,[[a,[0]*b,[0]*len(caps)]]),"margen")
    reject(lambda:block(q,b,r,k,[[a,[-1]*b,caps]]),"peso")
    reject(lambda:block(q,b,r,k,[[a,w,[0]*len(caps)]]), "tope superado")
    q,n,k,c,d,T=mixtures[0]
    p=T[0][0]
    reject(lambda:fraction(q,n,k,c,d,[[p,0,d],[p,1,1]]),"exceso")
    reject(lambda:fraction(q,n,k,c,d,[]),"déficit")
    print("VIOLATION: se rechazaron siete alteraciones de fases, pesos y fracciones")
    return 10

def main():
    blocks,mixtures=json.loads(lzma.decompress(Path(__file__).with_name("datos.json.xz").read_bytes()))
    if "--self-test" in sys.argv:return adversaries(blocks,mixtures)
    direct="--directo" in sys.argv or sys.byteorder!="little" or array("I").itemsize!=4 or array("H").itemsize!=2
    detail="--detalle" in sys.argv
    out=[]
    for q,start,stop in [(11,953,1290),(13,1789,2410)]:
        triangle(q,start-1,detail)
        low=start
        count=total=0
        for t in blocks:
            if t[0]!=q:continue
            require(t[1]==low,"hueco",low)
            total+=block(*t,direct,detail)
            count+=1
            low=t[2]+1
        require(low==stop+1,"extremo")
        out.append((q,stop,count,total))
    require(sum(c for q,b,c,t in out)==len(blocks),"bloques extras")
    require([a[:2]for a in mixtures]==[[11,1321],[13,2477]],"faltan mezclas")
    for row in mixtures:
        fraction(*row,detail)
    print("CONTROL_OK",out,"dos mezclas fraccionarias")
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
