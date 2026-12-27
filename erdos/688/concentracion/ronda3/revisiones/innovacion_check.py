"""Contraste independiente de firmas, residuos y capacidades del certificado."""
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
import json
from itertools import product

rows=json.loads((Path(__file__).parent.parent/'innovacion.json').read_text())
a={i:Q(v) for kind,i,*_,v in rows if kind=='a'}
res=[[0],[1,5],[2,4],[3]]
U=[1,5]
counts=defaultdict(Q)
T=F=Q(0)
for k,*args,v in rows:
    mass=Q(v)
    if k=='a':continue
    for sign in (-1,1):
        if k=='mixed':
            p,h,d,i,j,r=args
            pairs=[(b,c) for b,c in product(U,res[r]) if (b+d*c)%6 in U]
            assert pairs
            for b,c in pairs:
                assert (b-d*c)%6 in res[r+1]
                for role,s,x,z,w in [('I',0,p,i,b),('A',sign*d,p+d*h,i+d*j,b+d*c),('S',sign,h,j,c),('S',-sign*d,p-d*h,i-d*j,b-d*c)]:
                    assert z!=0
                    for y in range(min(x,x+z),max(x,x+z)):
                        counts[role,s,y,w%6]+=mass/(2*len(pairs)*abs(z))
            T+=mass/80
        else:
            assert k=='free'
            i,j,r,t=args
            pairs=[(b,c) for b,c in product(res[r],U if t=='A' else res[t]) if (b+c)%6 in U]
            assert pairs
            for b,c in pairs:
                amt=mass/(2*len(pairs))
                counts['S',-sign,i,b]+=amt
                counts['A' if t=='A' else 'S',sign,j,c]+=amt
                for off in (0,1):
                    counts['P',0,i+j+off,(b+c)%6]+=amt/2
            F+=mass/80
for (r,s,i,b),m in counts.items():
    if r=='S': assert 0<=i<20 and m<=Q(1,6)
    if r in ('A','I'): assert b in U and m<=a[i]/2<=Q(1,2)
    if r=='P': assert 20<=i<40 and b in U and m<=Q(1,2)
assert T==sum(a.values())/40 and T+F==Q(1,2)
print(len(counts),T,F)
for l in (5,7,11,13,17,19,23,29,31):
    for k in ('mixed','freeA'):
        n=4 if k=='mixed' else 3
        vals=[defaultdict(Q) for _ in range(n)]
        for p,q in product(range(1,l),repeat=2):
            xs=(p,q,(q-p)%l,(2*p-q)%l) if n==4 else (p,q,(p-q)%l)
            w=Q(1,(l-1)**2)
            if n==4: w*=Q((l-1)*(l-2),l*(l-3))*Q(l-3,l-2)**xs.count(0)
            else: w*=Q((l-1)**2,l*(l-2))*Q(l-2,l-1)**xs.count(0)
            for x,row in zip(xs,vals):row[x]+=w
        for i,row in enumerate(vals):
            assert sum(row.values())==1
            assert set(row.values())=={Q(1,l-(i<2))}
