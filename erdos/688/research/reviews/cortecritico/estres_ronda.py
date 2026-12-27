"""Prueba de estrés exacta (revisor) de las desigualdades de una ronda del §6 en hipergrafos aleatorios pequeños.
Comprueba: 0<=P(A sobrevive)-s^|A|<=alpha*sum_f w_f*C(|A∩f|,2); pérdida<=alpha(1-d)+K alpha^2; d<=E Y_v."""
import random, sys
from fractions import Fraction as F
from itertools import combinations
from math import prod, comb
def check(seed, alpha):
    rnd=random.Random(seed)
    nv=rnd.randint(2,5); xs=list(range(nv))
    edges=[]
    for _ in range(rnd.randint(1,4)):
        e=frozenset(rnd.sample(xs,rnd.randint(1,nv))); edges.append([e,F(rnd.randint(1,6),12)])
    # escalar para grado<=1
    for i in xs:
        d=sum(w for e,w in edges if i in e)
        if d>1:
            for ed in edges:
                if i in ed[0]: ed[1]/=d
    s=1-alpha; K=max(len(e) for e,w in edges)
    d={i:sum(w for e,w in edges if i in e) for i in xs}
    act=[(e,alpha*w) for e,w in edges]+[(frozenset([i]),1-s/prod(1-alpha*w for e,w in edges if i in e)) for i in xs]
    assert all(0<=v<=1 for e,v in act)
    surv={}; lost={i:0 for i in xs}; Y={i:0 for i in xs}
    for mask in range(1<<len(act)):
        pr=prod(v if mask>>j&1 else 1-v for j,(e,v) in enumerate(act))
        if pr==0: continue
        B=[j for j in range(len(act)) if mask>>j&1]
        hit=set().union(*[act[j][0] for j in B]) if B else set()
        rem=frozenset(xs)-hit
        surv[rem]=surv.get(rem,0)+pr
        won=set()
        for j in B:
            if j<len(edges) and all(j==k or not(act[j][0]&act[k][0]) for k in B): won|=act[j][0]
        for i in hit-won: lost[i]+=pr
        for e,w in edges:
            for i in e:
                if e-{i}<=rem: Y[i]+=pr*w*s**(1-len(e))
    for r in range(nv+1):
        for A in combinations(xs,r):
            A=set(A); P=sum(v for R_,v in surv.items() if A<=R_)
            bnd=alpha*sum(w*comb(len(A&e),2) for e,w in edges)
            bnd2=alpha*sum(w*max(len(A&e)-1,0) for e,w in edges)
            if not(0<=P-s**len(A)<=bnd2<=bnd): return ("producto",seed,A)
    for i in xs:
        if not lost[i]<=alpha*(1-d[i])+K*alpha**2: return ("perdida",seed,i)
        if not Y[i]>=d[i]: return ("Y",seed,i)
    return None
bad=0
for seed in range(int(sys.argv[1]) if len(sys.argv)>1 else 300):
    for alpha in (F(1,2),F(1,7),F(1,50)):
        r=check(seed,alpha)
        if r: print("FALLO",r,alpha); bad+=1
print("ESTRES_OK" if not bad else f"FALLOS {bad}")
