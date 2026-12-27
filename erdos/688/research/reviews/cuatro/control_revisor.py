"""Control independiente del revisor (R87). Aritmética exacta."""
from fractions import Fraction as Q
from itertools import combinations, product
import math, random, sys
# Constantes
s = 1 + math.log(12/25)
assert 1 + 0.75 + 9/32 + 27/384 > 25/12 and 1/4 < s < 1/3, s
print('s', s, 'cota(1)', (4-1/s)/10, 'cota(2)', (4-1/s)/3)
def itin(n, T):  # tramos de T, T^2, T^3 por itinerario
    pieces=[]; maps=[list(range(n))]
    for _ in range(3): maps.append([T[y] for y in maps[-1]])
    cuts={0,n}
    for i in range(1,4):
        y=maps[i]
        for x in range(1,n):
            if x not in cuts and (x+1<n) and (y[x+1]-y[x])!=(y[x]-y[x-1]): cuts.add(x+1)
    return maps
def run(n,P,res,T,rng):
    L=len(P); t=sum(Q(1,p) for p in P); ps=min(P)
    rows=[{p for p,a in zip(P,res) if x%p==a} for x in range(n)]
    maps=[list(range(n))]
    for _ in range(3): maps.append([T[y] for y in maps[-1]])
    # partición común: x consecutivos con mismas diferencias en los cuatro mapas
    cuts=[0]
    for x in range(1,n):
        if x-cuts[-1]>=2 and any(m[x]-m[x-1]!=m[x-1]-m[x-2] for m in maps): cuts.append(x-1) if x-1>cuts[-1] else None
    # más simple: cortar donde cambia la pendiente local
    cuts=[0]
    slope=lambda m,x: m[x]-m[x-1]
    for x in range(2,n):
        if any(slope(m,x)!=slope(m,x-1) for m in maps): cuts.append(x)
    cuts=sorted(set(cuts))+[n]
    ints=list(zip(cuts,cuts[1:]))
    G=[[max(len(rows[m[x]])-1,0) for x in range(n)] for m in maps]
    for l,h in ints:
        I=range(l,h); H=h-l; R=H*t/ps+L*L
        for i in range(4):
            wi=sum(G[i][x] for x in I)
            for _ in range(5):
                A=set(rng.sample(P,rng.randint(1,L))); a=sum(Q(1,p) for p in A)
                F=[max(len(rows[maps[i][x]]&A)-1,0) for x in I]
                assert abs(sum(z*z for z in F)-H*a*a)<=R+wi
                assert sum((t*z-a*G[i][x])**2 for x,z in zip(I,F))<=4*t*t*(R+wi)
        for i,j in combinations(range(4),2):
            kk=[len(rows[maps[i][x]]&rows[maps[j][x]]) for x in I]
            roots=[x for x in I if maps[i][x]==maps[j][x]]
            assert len(roots)<=1
            assert all(k<=2 for x,k in zip(I,kk) if maps[i][x]!=maps[j][x])
            wi=sum(G[i][x] for x in I)
            assert sum(k*(k-1) for k in kk)<=2*wi+L*L
    return len(ints)
rng=random.Random(87)
tot=0
for n in (211,331,337):
    P=[7,11,13]; assert min(P)**3>n
    for trial in range(6):
        res=[rng.randrange(p) for p in P]
        # T: x -> d x + u mod n, d negativo o positivo, invertible
        d=rng.choice([-3,-2,2,3]); u=rng.randrange(n)
        if math.gcd(d,n)!=1: continue
        T=[(d*x+u)%n for x in range(n)]
        tot+=run(n,P,res,T,rng)
print('CONTROL_REVISOR_OK tramos',tot)
# Lápiz con q=17 y m=floor(s q)
def pencil(q,nr,c):
    # multiplicación por c+sqrt(nr): (x+y r)(c+r)=(cx+nr y)+(x+cy) r
    Tm=lambda x:((c*x[0]+nr*x[1])%q,(x[0]+c*x[1])%q)
    lines=[frozenset((i,0) for i in range(q))]
    for _ in range(q): lines.append(frozenset(map(Tm,lines[-1])))
    assert len(set(lines))==q+1 and frozenset(map(Tm,lines[-1]))==lines[0]
    m=math.floor(s*q); k=(q+1)//3; assert m<=k
    A=lines[:m]
    for j in (1,2,3):
        B=[lines[(i+j*k)%(q+1)] for i in range(m)]
        cost=sum(len(a&frozenset().union(*B)) for a in A)
        same=[len(A[i]&B[i]) for i in range(m)]
        print('q',q,'m',m,'paso',j,'coste',cost,'misma etiqueta',set(same))
def projord(q,nr,c):
    a,b=c%q,1; k=1
    while b%q!=0: a,b=(c*a+nr*b)%q,(a+c*b)%q; k+=1
    return k
for q,nr in ((17,3),(23,5)):
    assert pow(nr,(q-1)//2,q)==q-1
    c=next(c for c in range(q) if projord(q,nr,c)==q+1)
    pencil(q,nr,c)
