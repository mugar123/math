"""Control exacto de los parámetros y de piezas finitas de la criba en C-20."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import prod
import sys

def need(ok,*parts):
    if not ok:
        print("VIOLATION:",*parts)
        raise SystemExit(10)

def interval(x,k=18):
    need(x>1,"argumento",x)
    z=(x-1)/(x+1)
    lo=2*sum(z**(2*i+1)/(2*i+1) for i in range(k))
    return lo,lo+2*z**(2*k+1)/((2*k+1)*(1-z*z))

s=F(251,1000); z0=F(1,6); w=F(3,500); delta=F(21,500)
d0=delta-w; A=F(1,2)+2*w/3
need(68*w+14*delta==F(249,250)<1 and d0==F(9,250) and A==F(63,125),"parametros")
need(2*s<F(499,1000)+delta and (F(499,1000)-s)/2>2*d0 and delta<z0,"niveles")
upper=F(57,100)*interval((z0+delta)/(3*d0))[1]+interval(F(4,3))[1]
need(upper<F(2,3),"densidad",upper)
lower=2*interval(F(2))[0]-interval(s*(A-z0)/(z0*(A-s)))[1]/A
need(lower>F(3,1000),"margen",lower)
print("cota de perdida por millon, al alza",-(-10**6*upper//1))
print("margen por millon, a la baja",10**6*lower//1)

# Primos con multiplicidad. El subconjunto se genera de dos formas.
def factors(x):
    r=[]
    for p in range(2,x+1):
        while x%p==0:
            r.append(p)
            x//=p
        if x==1:
            break
    return r
def smooth(x,y):
    return max(factors(x),default=1)<=y
def crossing(n,y,p,h):
    # Para ensayar el corte se usa j>h y celdas iguales a un solo primo.
    seen={}
    cut=1
    while cut**2<n: cut+=1
    K=F(cut)
    while K<cut*y:
        for a in range(int(K),int(K*F(11,10))+1):
            if a<K or a>=K*F(11,10) or a%p: continue
            fs=factors(a//p)
            if not fs or fs[-1]>y or fs[0]<=h or (a//fs[0])**2>=n: continue
            for k in range(1,int(n/(4*K))+1):
                if 8*K*k<n or not smooth(k,fs[0]-1): continue
                need(3*a*k<=n and a*k not in seen,"caja",n,p,a,k)
                seen[a*k]=a,k
        K*=F(11,10)
    total=excluded=0
    for m in range(1,n//(5*p)+1):
        if 6*m*p<n or not smooth(m,y): continue
        fs=factors(m); a=p
        while a*a<n:
            j=fs.pop()
            a*=j
        if j<=h or (fs and fs[-1]==j):
            excluded+=1
            need(p*m not in seen,"doble",n,p,m)
        else:
            need(seen.get(p*m)==(a,prod(fs)),"cruce",n,p,m,a,fs)
        total+=1
    return total,excluded,len(seen)
totals=[crossing(n,7,p,h) for n in (10000,30000,74000,201101)
        for p in (11,13,17,19,23,29) for h in (1,2,3)]
print("cruces, exclusiones y productos en las cajas",*map(sum,zip(*totals)))

# Los logaritmos se miden en milesimas. Un producto libre de cuadrados
# corresponde a una mascara y el mcm a la union de esas mascaras.
def weights(b):
    ans=[0]
    for v in b: ans += [x+v for x in ans]
    return ans
def divisors(i):
    j=i
    while j:
        yield j
        j=(j-1)&i
    yield 0
def gap(i,b):
    acc=peak=0
    for j,wj in enumerate(b):
        if i>>j&1:
            peak=max(peak,wj-acc)
            acc+=wj
    return peak
def actual(i,wt):
    points=sorted(wt[j] for j in divisors(i))
    return max((y-x for x,y in zip(points,points[1:])),default=0)
pairs=extra=above=cross=closed=total=0
for b in [(2,4,9,13,21,32,39,45,71,93,136,157),
          (2,3,7,16,24,34,41,57,72,97,162),
          (3,6,9,12,16,21,24,39,51,67,81)]:
    wt=weights(b)
    missing=[gap(i,b) for i in range(len(wt))]
    for i,peak in enumerate(missing):
        need(peak==actual(i,wt),"saltos",i)
        if peak>36:
            need(any(j!=i and all(x>wt[j]+36 for k,x in enumerate(b) if ((i^j)>>k)&1)
                     for j in divisors(i)),"factorizacion",i)
        total+=1
    for v in (167,187,209,228,251):
        H=499
        family=set(i for i,wi in enumerate(wt) if 2*wi<=H-v)
        for i,wi in enumerate(wt):
            if H-v<2*wi<=H-v+12 and missing[i]<=36:
                extra+=1
                family.update(divisors(i))
        for i in family:
            need(all(j in family for j in divisors(i)),"cierre",i)
            if 2*wt[i]>H-v:
                closed+=1
                need(missing[i]<=42,"cierre ampliado",i)
        for i,j in combinations_with_replacement(sorted(family),2):
            pairs+=1
            k=i|j
            need(v+wt[k]<=H+12,"nivel",i,j,v)
            if v+wt[k]>H:
                above+=1
                need(max(missing[k],v-wt[k])<=42,"densidad modulo final",i,j,v)
                if wt[i]!=wt[j]:cross+=1
need(extra and above and cross and closed>=extra,"no vacuidad",extra,above,cross,closed)
print("mascaras, cuadrados, ampliaciones, tras cierre, sobre nivel, desiguales",total,pairs,extra,closed,above,cross)

# La resta restaura el indicador de supervivencia en todo el intervalo.
words=0
for xs in product((0,1),repeat=9):
    for cut in range(10):
        prefix=1-int(any(xs[:cut]))
        start=cut if "--self-test" not in sys.argv else cut+1
        val=prefix-sum(xs[j]*(not any(xs[:j])) for j in range(start,len(xs)))
        need(val==int(not any(xs)),"primer acierto omitido",xs,cut)
        words+=1
print("primeros aciertos",words)
print("CONTROL_OK")
