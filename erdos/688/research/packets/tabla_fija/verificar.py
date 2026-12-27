"""Reproduce B-307 con enteros. No llama al programa de búsqueda."""
from pathlib import Path
from math import isqrt,prod
import json,sys

def require(test,*what):
    if not test:
        raise ValueError(what)

def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d != 0 for d in range(2,isqrt(p)+1))]

def lower(t,seen):
    n,q,A=t["n"],t["q"],t["residuos"]
    P=primes(q,n)
    require(q==5 and 239<=n<=682 and len(A)==len(P) and all(type(a)==int and 0<=a<p for a,p in zip(A,P)),"primos",n)
    for x in range(1,n+1):
        require(any(x%p==a for p,a in zip(P,A)),"sin cubrir",n,x)
    seen.update(range(P[-1],n+1))

def verify_block(b,r,m,moduli,leaves):
    require(7<=m<=b<=r<=598,"tamaños")
    S=prod(moduli)
    require(moduli and 7<=max(moduli)<=b and moduli==primes(7,max(moduli)), 'prefijo')
    P=primes(max(moduli)+1,r)
    verified=set()
    cost=[]
    for a,w in leaves:
        require(type(a)==int and 0<=a<S and len(w)==m,"lista")
        require(all(type(v)==int and v>=0 for v in w),"peso")
        require(all(v==0 for x,v in enumerate(w,1) if any((x-a)%p==0 for p in moduli)),"sitio cubierto")
        rhs=sum(w)
        lhs=0
        for p in P:
            T=[0]*p
            for x,v in enumerate(w,1):
                T[x%p]+=v
            lhs+=max(T)
        require(lhs<rhs,"margen",b,r,a,lhs,rhs)
        cost.append((a,lhs,rhs,rhs-lhs))
        for h in range(b-m+1):
            verified.add((a+h)%S)
            verified.add((h+m+1-a)%S)
    require(verified==set(range(S)),"ramas",b,r,verified)
    return cost

def fraction(t,verbose=False):
    n,k,a,d,terms=t
    require((n,k,a,d)==(599,13,300,100000),"cabecera de mezcla")
    current={x:d for x in range(1,n+1) if all((x-a)%p for p in primes(7,k))}
    free={p:d for p in primes(k+1,n)}
    for p,r,w in terms:
        require(p in free and type(r)==int and 0<=r<p and type(w)==int and w>0,"término")
        free[p]-=w
        require(free[p]>=0,"exceso por primo",p)
        for x in current:
            if x%p==r:
                current[x]-=w
    deficit=sum(max(0,y) for y in current.values())
    budget=sum(free.values())
    require(deficit<budget,"mezcla fraccionaria insuficiente",deficit,budget)
    if verbose:
        print("MEZCLA",len(current),len(free),len(terms),deficit,budget,budget-deficit)

def falsify(D):
    def rejection(action,label):
        try:
            action()
        except ValueError as err:
            require(err.args[0][0]==label,"control inesperado",label)
            return
        raise RuntimeError("prueba alterada aceptada")
    t=dict(D["coberturas"][0])
    rejection(lambda:lower(dict(t,residuos=t["residuos"][:-1]),set()),"primos")
    rejection(lambda:lower(dict(t,residuos=[0]*len(t["residuos"])),set()),"sin cubrir")
    b,r,m,P,L=D["exclusiones"][0]
    rejection(lambda:verify_block(b,r,m,P,[]),"ramas")
    b,r,m,P,L=D["exclusiones"][-1]
    rejection(lambda:verify_block(b,r,m,P,[[L[0][0],[0]*m]]),"margen")
    f=D["barrera"]
    rejection(lambda:fraction(f[:4]+[[[17,1,100001]]]),"exceso por primo")
    rejection(lambda:fraction(f[:4]+[[]]),"mezcla fraccionaria insuficiente")
    print("VIOLATION: se rechazaron seis alteraciones de primos, cobertura, ramas, pesos y mezcla")
    sys.exit(10)

def main(D,control=False,verbose=False):
    if control:
        falsify(D)
    fraction(D['barrera'],verbose)
    pos=set()
    neg=set()
    for t in D["coberturas"]:
        lower(t,pos)
    for b,r,m,P,L in D["exclusiones"]:
        c=verify_block(b,r,m,P,L)
        if verbose:print(b,r,m,P,len(L),min(v[-1] for v in c))
        neg.update(range(b,r+1))
    e=pos&neg
    require(pos==set(range(239,683)),"faltan coberturas")
    require(neg==set(range(7,599)),"faltan exclusiones")
    require(e==set(range(239,599)),"discontinuidad")
    print("CONTROL_OK",len(pos),min(pos),max(pos),len(neg),min(neg),max(neg),"L(n)=5",min(e),max(e),len(e))

if __name__=="__main__":
    try:
        folder=Path(__file__).resolve().parent
        data={name:json.loads((folder/(name+".json")).read_text()) for name in ("coberturas","exclusiones","barrera")}
        main(data,"--self-test" in sys.argv,"--detalle" in sys.argv)
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
