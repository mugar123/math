"""Verificación alternativa por vértices del politopo. Ejecutar sin -O."""
from pathlib import Path
from itertools import combinations_with_replacement, combinations, product
from decimal import Decimal as D, getcontext
from runpy import run_path
W=run_path(str(Path(__file__).parent.parent/'bandas.py'))['W']
P=(360,390,410,440,500)
profiles=vertices=0
for d in range(2,6):
    for T in combinations_with_replacement(range(4),d):
        if sum(P[t] for t in T)>2005:continue
        profiles+=1
        V=set()
        for i in range(d):
            for x in product(*(P[t:t+2] if j!=i else (0,) for j,t in enumerate(T))):
                for v in {*P[T[i]:T[i]+2],2005-sum(x)}:
                    if P[T[i]]<=v<=P[T[i]+1] and sum(x)+v<=2005: V.add(x[:i]+(v,)+x[i+1:])
        assert V
        vertices+=len(V)
        for x in V:
            total=0
            for i,j in combinations(range(d),2):
                a,b,c=W.get((T[i],T[j]),(0,0,0))
                total+=2000*a+((b+c)*(x[i]+x[j]) if T[i]==T[j] else 2*(b*x[i]+c*x[j]))
            assert total<=200000*2005*(d-1)
print(profiles,vertices)
getcontext().prec=60
M=[(D(r)/l).ln() for l,r in zip(P,P[1:])]
U=[(r-l)/D(1000) for l,r in zip(P,P[1:])]
V=sum((a*M[i]*M[j]+b*U[i]*M[j]+c*M[i]*U[j])/(1+(i==j)) for (i,j),(a,b,c) in W.items())/200500
margin=V+1-(D(25)/9).ln()
print(V,margin,margin-D('.002')*sum(M)/D('2.005'))
