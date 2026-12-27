"""Verifica con aritmética exacta las cadenas de hasta seis puntos."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import sys,json

N=int(sys.argv[1]) if len(sys.argv)>1 else 84
K=F(sys.argv[2]) if len(sys.argv)>2 else F('1.116112')
kappa=F(sys.argv[3]) if len(sys.argv)>3 else F('1.116')
assert N%12==0 and 1<kappa<K
M,L,H=N//6,N//4,N//2
data=json.loads(Path(__file__).with_name(f'cad{N}.json').read_text())
scale=10**10
prob=defaultdict(F)
used=defaultdict(F)
totals=defaultdict(F)
cost=K
chain={'A3':range(-1,2),'A4':range(-2,2),'B5':range(-2,3),'B6':range(-3,3)}
bounds={'I':(M,H),'A':(M,H),'B':(M,L),'P':(H,N)}

def residues(t):
    if isinstance(t,str):
        assert t in bounds
        return {r for r in range(30) if gcd(r,30)==1}
    par,a,b=t
    assert {par,a,b}<={0,1}
    return {r for r in range(30) if (r%2,int(r%3==0),int(r%5==0))==(par,a,b)}

def tag(t):
    return t if isinstance(t,str) else tuple(t)

def check(forms,x,y,i,j,mass):
    for (a,b,_),(c,d,_) in combinations(forms,2):
        assert 1<=abs(a*d-b*c)<=5
    targets=[]
    for a,b,t in forms:
        assert gcd(a,b)==1
        lo,hi=sorted([a*x+b*y,a*(x+i)+b*(y+j)])
        left,right=bounds.get(t,(0,H))
        assert left<=lo<hi<=right
        for z in range(lo,hi):used[t,z]+=mass/(hi-lo)
        targets.append(residues(t))
    choices=[]
    for u,v in product(range(30),repeat=2):
        rs=[(a*u+b*v)%30 for a,b,_ in forms]
        if all(r in z for r,z in zip(rs,targets)):
            choices.append(rs)
    assert choices
    for vals,tgt in zip(zip(*choices),targets):
        assert set(vals)==tgt and len(set(Counter(vals).values()))==1

for kind,*args,z in data:
    assert isinstance(z,int) and z>0
    mass=F(z,scale)
    totals[kind]+=mass/N
    if kind=='a':
        x,=args
        assert M<=x<H
        prob[x]+=mass
        cost+=mass*(4 if x<L else 2)/N
    elif kind=='F':
        x,y,a,b=args
        a,b=tag(a),tag(b)
        assert a=='B' or (isinstance(a,tuple) and a[0]==0)
        assert b=='A' or (isinstance(b,tuple) and b[0]==1)
        check([(1,0,a),(0,1,b),(2 if a=='B' else 1,1,'P')],x,y,1,1,mass)
        cost-=mass/N
    else:
        p,h,i,j,types=args
        assert (M<=p<p+i<=L if kind[0]=='B' else L<=p<p+i<=H)
        assert 0<=h<=p and 0<=h+j<=p+i
        shifts=chain[kind]
        assert len(types)==len(shifts)
        forms=[(1,0,'I')]
        for v,t in zip(shifts,types):
            t=tag(t)
            assert t=='A' or isinstance(t,tuple)
            sgn=1 if v>=0 else -1
            forms.append((sgn*v,sgn,t))
        check(forms,p,h,i,j,mass)
        cost-=mass*len(types)/N

for z in range(M,H):
    assert 0<=prob[z]<=1
    assert used['I',z]<=prob[z] and used['A',z]<=2*prob[z]
    if z<L:assert used['B',z]<=2*prob[z]
for z in range(H,N):assert used['P',z]<=1
for t,z in used:
    if isinstance(t,tuple):assert used[t,z]<=K*len(residues(t))/15
print('Registros',len(data),'masas',{k:float(v) for k,v in totals.items()})
gap=F(1,2)-cost*kappa/K
print('K',K,'kappa',kappa,'margen',gap,float(gap))
assert gap>F(1,50000)
