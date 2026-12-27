"""Verificación alternativa desde los desplazamientos con signo."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import json
records=json.loads((Path(__file__).parent.parent/'sexto.json').read_text())
N=120
K=F(1050567,10**6)
cash=K*N
a=defaultdict(F)
loads=defaultdict(F)
for mode,*params,amount in records:
    weight=F(amount,10**8)
    if mode in ('a','b'):
        cell,=params
        assert cell not in a and weight<=1
        a[cell]=weight
        cash+=weight*(2 if mode=='a' else 4)
        continue
    x,y,*more=params
    if mode=='mixed':
        d,i,j,r=more
        def points(p,h):
            return p,[(h,r),(h+d*p,'A'),(h-d*p,r+1)]
    elif mode=='odd4':
        i,j,d=more
        def points(p,h):
            return p,[(h,3),(h+2*p,'A'),(h-2*p,'A'),(h+d*p,2)]
    elif mode=='slot4':
        i,j,r,t=more
        def points(p,v):
            return p,[(2*p-2*v,5 if r==3 else 4),(-2*v,'B'),(p-2*v,r),(3*p-2*v,t)]
    elif mode=='slot5':
        i,j,z=more
        def points(p,h):
            return p,[(h,4 if z else 6),(h-2*p,7 if z else 5),(h-p,'A'),(p+h,'A')]
    elif mode=='side':
        j,d,r,t=more
        i,j=1,2*j
        def points(p,h):
            return p,[(h+d*p,r),(h-d*p,t)]
    elif mode=='free':
        i=j=1
        r,t=more
        def points(p,h):
            return p+h,[(-p,r),(h,t)]
    else:
        assert mode=='twice'
        i=j=1
        t,=more
        def points(v,h):
            return 2*v+h,[(-2*v,'B'),(h,t)]
    free=mode in ('free','twice')
    def coords(x,y):
        prime,ps=points(x,y)
        return [(prime,'P' if free else 'I')]+ps
    for u,v in [(11,17),(17,11)]:
        prime,ps=points(u,v)
        assert len({k%prime for k,m in ps})==1
    cash-=weight*(1 if free else len(ps))
    signs=[]
    for (lo,kind),(hi,_) in zip(coords(x,y),coords(x+i,y+j)):
        assert lo*hi>=0
        signs.append(1 if lo+hi>0 else -1)
        if kind=='B':
            assert lo%2==hi%2==0
            lo//=2
            hi//=2
        lo,hi=sorted([abs(lo),abs(hi)])
        assert lo<hi
        for c in range(N):
            if lo<=c<hi:
                loads[kind,c]+=weight/(hi-lo)
                if isinstance(kind,int) and kind>=4:
                    loads[2*(kind%2),c]+=weight/(hi-lo)
    for parity in [0,2]:
        limits={0:{parity*3},1:{1,5,7,11},2:{4,8} if not parity else {2,10},
                3:{3,9},4:{0},5:{4,8},6:{6},7:{2,10}}
        accepts=[]
        for u,v in product(range(12),repeat=2):
            row=[]
            for (p,kind),sign in zip(coords(u,v),signs):
                if kind=='B':p//=2
                row.append(p*sign%12)
                if row[-1] not in limits.get(kind,limits[1]):break
            else: accepts.append(row)
        assert accepts
        for (_,kind),projection in zip(coords(x,y),zip(*accepts)):
            assert set(projection)==limits.get(kind,limits[1])
            assert len(set(Counter(projection).values()))==1
for (kind,c),mass in loads.items():
    if kind=='P':assert c>=60 and mass<=1
    elif kind=='I':assert mass<=a[c]
    elif kind in ('A','B'):assert mass<=2*a[c] and (kind!='B' or c<30)
    else: assert c<60 and mass<=K*[2,4,4,2,1,2,1,2][kind]/6
cost=cash*F(21,20)/(K*N)
print(cost,F(1,2)-cost)
assert cost<F(1,2)-F(1,4000)
