"""B-74. Calibración racional de la monotonía, del promedio, del muestreo y las colisiones."""
from fractions import Fraction as R
from itertools import combinations, product
import sys

def need(b,reason):
    if not b:
        print("VIOLATION:", reason)
        raise SystemExit(10)

def series(x,m=24):
    z=(x-1)/(x+1)
    need(0<=z<1,'rango')
    v=2*sum(z**(2*i+1)/(2*i+1) for i in range(m))
    return v, v+2*z**(2*m+1)/((2*m+1)*(1-z*z))

def limits():
    lo,hi=series(R(25,9))
    half,_=series(R(2))
    t=R(22,1000)
    target=R(21672,10**6)
    need(lo-1>R(21651,10**6) and hi-1+R(2,50000)<t,'primera cota')
    need(hi-1+1/(50000*(1-t))<target<R(313,10**4)*half,'segunda cota y porcentaje')
    return target

def subsets(L):
    for k in range(len(L)+1):
        yield from combinations(L,k)

def g(b,d):
    return sum((1-b)**j for j in range(d))

def distros(neg):
    seq=[R(1,11),R(1,5),R(1,4),R(2,3),R(1)]
    if neg:
        seq[1],seq[2]=seq[2],seq[1]
    for d in range(31):
        prev=d
        for b in seq:
            val=g(b,d)
            need((d>0)<=val<=prev,'concatenación al cambiar de escala, d='+str(d))
            need(b*val==1-(1-b)**d,'identidad geométrica')
            prev=val
    return seq

def samples(seq):
    segments=[set(range(a,a+m*q,q)) for a,m,q in [(1,4,2),(2,5,3),(4,3,5),(2,3,7),(3,2,2)]]
    masks=[{x for x in range(1,18) if x%5!=a and x%7!=b} for a,b in product(range(5),range(7))]
    ds={x:sum(x in h for h in segments) for x in range(1,18)}
    n=0
    for b in seq:
        sam=[(b**len(T)*(1-b)**(len(segments)-len(T)),set().union(*T)) for T in subsets(segments)]
        for W in masks:
            expect=sum(w*len(W&z) for w,z in sam)
            pred=b*sum(g(b,ds[x]) for x in W)
            need(expect==pred,'promedio de segmentos en una máscara')
            n+=1
    return n

def block():
    n=19
    I=set(range(1,n+1))
    primes=[5,7,11]
    rows={p:[{x for x in I if x%p==a} for a in range(p)] for p in primes}
    tries=0
    for c in product(*(rows[p] for p in primes)):
        for chosen in subsets([0,1,2]):
            full=set().union(*(c[i] for i in chosen))
            D={x:sum(x in c[i] for i in chosen) for x in I}
            for h in range(3):
                if h in chosen:
                    continue
                total={x:sum(x in c[i] for i in range(3) if i!=h) for x in I}
                for R0 in rows[primes[h]]:
                    raw=sum(D[x] for x in R0)
                    loss=sum(max(D[x]-1,0) for x in R0)
                    need(len(R0&full)==raw-loss,'unión e incidencias')
                    need(loss<=sum(max(total[x]-1,0) for x in R0),'monotonía de colisiones')
                    tries+=1
            rest=[p for j,p in enumerate(primes) if j not in chosen]
            H=I-full
            target=len(H)*sum(R(1,p) for p in rest)
            totals=[sum(len(H&rows[p][t%p]) for p in rest) for t in I]
            cover=[len(H&set().union(*(rows[p][t%p] for p in rest))) for t in I]
            need(all(a-b<=len(rest) for a,b in zip(totals,cover)),'intersección en el centro')
            need(max(cover)>=target-2*len(rest),'media de centros')
    return tries

def second_moments():
    count=0
    for X in subsets(range(1,10)):
        sq=0
        for p in (5,7):
            counts=[sum(x%p==b for x in X) for b in range(p)]
            total=sum((v-R(len(X),p))**2 for v in counts)
            agree=sum((x-y)%p==0 for x,y in product(X,repeat=2))
            need(p*total==p*agree-len(X)**2,'segundo momento por pares')
            sq+=p*total
        need(sq<=(4*4**2+12*9)*len(X),'criba en rango pequeño')
        count+=1
    return count

if __name__=='__main__':
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    s=distros(bool(sys.argv[1:]))
    print('cota',limits(),'muestras',samples(s),'momentos',second_moments())
    print('CONTROL_OK elecciones adaptativas y filas',block())
