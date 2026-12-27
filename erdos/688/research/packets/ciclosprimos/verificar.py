"""Ciclos aislados y brecha de cobertura para todos los primos altos."""
from itertools import combinations as choose,product
from math import isqrt,prod
import sys
def exigir(test,*why):
    if not test:
        print("VIOLATION:",*why)
        raise SystemExit(10)

def criba(n):
    s=bytearray(b'\1')*(n+1)
    s[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if s[i]:
            s[i*i:n+1:i]=bytes(1+(n-i*i)//i)
    return s

def construir(n,k):
    aux=[2,3,5,7,11,13,17][:k]
    R=prod(aux)
    pr=criba(n)
    m=sum(pr[n//2+1:])
    lo,hi=3*n//5,5*n//8
    labels=[set(x) for x in choose(aux,k//2)]
    g=len(labels)//2
    used=set()
    groups=[]
    for p in range(lo,hi+1):
        if not pr[p] or p in used:continue
        hops=[h for h in range(R,(p-lo)//2+1,R) if
              pr[p-h] and pr[p-2*h] and p-h not in used and p-2*h not in used]
        w=next(((a,b) for a,b in choose(hops,2) if b!=2*a),None)
        if w is None:continue
        a,b=w
        groups.append((p,a,b))
        used.update([p,p-a,p-2*a,p-b,p-2*b])
        if len(groups)==g:break
    exigir(len(groups)==g and len(used)==5*g,"colores")
    if "--self-test" in sys.argv:labels[1]=labels[0]
    cycles=[]
    for j,(p,a,b) in enumerate(groups):
        for i,h in enumerate((a,b)):
            A=labels[2*j+i]
            c=prod(A)
            # x=0 mod R/c, x=-p mod c.
            x=R//c*((-p*pow(R//c,-1,c))%c)
            x=x if x else R
            exigir(all((x+p)%s==0 if s in A else x%s==0 for s in aux),"residuos")
            cycles.append(({x,x+h},{x+p-h,x+p},p,h,A))
    if "--cruce" in sys.argv:
        x0=min(cycles[0][0])
        b=cycles[1]
        y=next(t for t in range(hi,hi+1000) if pr[t-x0] and t-x0 not in used)
        cycles[1]=(b[0],{y,y+b[3]},b[2],b[3],b[4])
    for i,(X,Y,p,h,A) in enumerate(cycles):
        for j,(U,V,q,l,B) in enumerate(cycles):
            if i==j:continue
            exigir(B-A,"etiquetas comparables",i,j)
            for x,y in product(X,V):
                exigir(not pr[y-x],"cruce con diferencia prima",i,j,y-x)
                exigir(any((y-x)%b==0 for b in B-A),"divisor testigo")
    points=set().union(*(X|Y for X,Y,p,h,A in cycles))
    exigir(len(points)==8*g,"extremos repetidos")
    low=min(points)
    top=max(points)
    first=3*n//10
    last=first+(m-4*g)-1
    exigir(1<=low and top<=n and 0<=last-first and last<=4*n//10,"intervalo")
    exigir(all(not first<=x<=last for x in points) and max(top-first,last-low)<=n//2,"aislados")
    edges={(x,y,y-x) for x,y in choose(sorted(points),2) if y-x>n//2 and pr[y-x]}
    exigir(len(edges)==8*g and {p for x,y,p in edges}==used,"grafo inducido")
    seen=set()
    for j,(p,a,b) in enumerate(groups):
        block=cycles[2*j:2*j+2]
        U=set().union(*(X|Y for X,Y,q,h,A in block))
        E=[t for t in edges if t[0] in U]
        exigir(len(E)==8,"tamaño")
        high={t[2] for t in E}
        exigir(not(seen&high),"primo reutilizado")
        seen.update(high)
        # Una unidad de media clase por arista.
        exigir(all(sum(i in (x,y) for x,y,z in E)==2 for i in U),"punto")
        exigir(all(sum(z==c for x,y,z in E)<=2 for c in high),"masa")
        opt=max(t for t in range(5) if any(
                len({j for x,y,z in M for j in (x,y)})==2*t and len({z for x,y,z in M})==t
                for M in choose(E,t)))
        exigir(opt==3,"óptimo entero")
    # Los colores restantes pueden destinarse en cualquier orden a puntos individuales.
    exigir(2*m-len(edges)==2*(m-4*g),"medias restantes")
    exigir(m>=5*g,"presupuesto")
    print("n",n,"primos",m,"ciclos",2*g,"entero",m+3*g,"fraccionario",m+4*g,"brecha",g)
if __name__=="__main__":
    for n,k in [(100000,4),(2000000,5),(30000000,6)]:
        construir(n,k)
    print("CONTROL_OK")

