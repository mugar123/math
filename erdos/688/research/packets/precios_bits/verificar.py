"""Control aritmético de B-311. No importa ni Lean ni el generador."""
from pathlib import Path
from math import prod
from functools import lru_cache
import sys,json,re

B=1<<32
G=1<<31
L=1<<20
HERE=Path(__file__).resolve().parent


def require(ok,tag):
    if not ok:
        raise ValueError(tag)


@lru_cache(None)
def primes(r):
    flags=bytearray([1])*(r+1)
    for k in range(2,r+1):
        if flags[k]:
            for j in range(k*k,r+1,k):
                flags[j]=0
    return [k for k in range(7,r+1) if flags[k]]


@lru_cache(None)
def constants(p):
    M=(1<<(32*p))-1
    return M,M//(B-1)


def pack(W):
    return int.from_bytes(b''.join(v.to_bytes(4,"little") for v in W),"little")


def checkrow(front,rest,a,w,m,b):
    require(type(a)==int and 0<=a<prod(front),"ancla")
    require(0<m<2048 and m<=b and len(w)==m,"longitud")
    require(all(type(v)==int and 0<=v<L for v in w),"peso")
    z=pack(w)
    require(z&((L-1)*constants(m)[1])==z,"máscara")
    A=sum(w)
    require(A<G and z%(B-1)==A,"suma")
    for p in front:
        j=(a+p-1)%p
        require(not any(w[j::p]) and (z%constants(p)[0]>>(32*j))%B==0,"prefijo")
    caps=[]
    for p in rest:
        M,U=constants(p)
        folded=z
        while folded>M:
            folded=(folded&M)+(folded>>(p*32))
        require(folded<M,"reducción")
        if p<13:
            require(folded==z%M,"módulo")
        col=[0]*p
        for i,v in enumerate(w):
            col[i%p]+=v
        t=max(col)
        require(t<G and ((G+t)*U-folded)&(G*U)==G*U,"tope")
        if t:
            require(((G+t-1)*U-folded)&(G*U)!=G*U,"tope mínimo")
        caps.append(t)
    require(A>sum(caps),"igualdad o déficit")
    return m,z,a,pack(caps)


def strip(s,a,d):
    v=((1<<d)-1)<<(a%s)
    return v|(v>>s)


def block(b,r,m,P,rows,encoded=None):
    R=primes(r)
    require(7<=b<=r<=598 and P and P==R[:len(P)] and P[-1]<=b,"prefijo incompleto")
    Q=R[len(P):]
    S=prod(P)
    marks=0
    phases=set()
    if encoded is not None:
        require(len(encoded)==len(rows),"número de filas")
    for i,(a,w) in enumerate(rows):
        t=checkrow(P,Q,a,w,m,b)
        if encoded is not None:
            require(t==encoded[i],"codificación")
        d=b+1-m
        marks|=strip(S,a,d)|strip(S,m+1+S-a,d)
        for h in range(d):
            phases.add((a+h)%S)
            phases.add((m+1-a+h)%S)
    require(len(phases)==S and marks%(1<<S)==(1<<S)-1,"fases")
    return S,len(rows),m*len(rows),len(rows)*len(Q)


def negative():
    def reject(f,kind):
        try:
            f()
        except ValueError as err:
            require(str(err)==kind,"causa")
            return
        raise RuntimeError("no rechazado")
    u=[1]*6+[0]
    require(block(7,10,7,[7],[[j,[int((i+1-j)%7!=0)for i in range(7)]] for j in range(7)])==(7,7,49,0),"control bueno")
    reject(lambda:block(7,10,7,[7],[[0,u]]),"fases")
    reject(lambda:block(7,10,7,[7],[[0,u]],[(7,0,0,0)]),"codificación")
    reject(lambda:block(7,10,7,[9],[[0,u]]),"prefijo incompleto")
    reject(lambda:checkrow([7],[],7,u,7,7),"ancla")
    reject(lambda:checkrow([7],[],0,u,8,7),"longitud")
    reject(lambda:checkrow([7],[],0,[L]+u[1:],7,7),"peso")
    reject(lambda:checkrow([7],[],0,u[:-1]+[1],7,7),"prefijo")
    reject(lambda:checkrow([7],[11],0,[1]+[0]*6,7,7),"igualdad o déficit")
    print("VIOLATION: ocho alteraciones rechazadas por su causa")
    return 10


def main():
    if "--self-test" in sys.argv:
        return negative()
    rows=json.loads((HERE.parent/"tabla_fija"/"exclusiones.json").read_bytes())
    code=(HERE.parents[2]/"PriceBlocks.lean").read_text(encoding="utf-8")
    tickets=[tuple(int(t,0) for t in tags)for tags in re.findall(
        r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩",code)]
    i=0
    sizes=set()
    totals=[0]*4
    for b,r,m,P,T in rows:
        sizes.update(range(b,r+1))
        counts=block(b,r,m,P,T,tickets[i:i+len(T)])
        i+=len(T)
        totals=[u+v for u,v in zip(totals,counts)]
    require(i==len(tickets) and sizes==set(range(7,599)),"intervalo")
    require(len(rows)==28 and totals==[9632,680,372661,65561],"total")
    print("CONTROL_OK",len(rows),*totals,"7..598")
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
