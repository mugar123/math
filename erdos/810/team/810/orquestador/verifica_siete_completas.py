"""Recuento exacto de coincidencias de las dos etiquetas de hueco."""
from collections import Counter
from itertools import combinations, permutations,product
from math import factorial


def run(n, T):
    E=[(x,y,u,v,i) for ((x,v),i),((u,y),a) in combinations(T.items(),2)
       if i==a and (x,y) not in T and (u,v) not in T]
    assert E
    tests=0
    for fixed in [None]+sorted(set(T.values())):
        F=[t for t in E if fixed is None or t[-1]==fixed]
        if not F: continue
        moments=Counter()
        for perm in permutations(range(n)):
            counts=Counter(((perm[x]+y)%n,(perm[u]+v)%n) for x,y,u,v,i in F)
            for pair,c in counts.items():
                moments[pair,1]+=c
                moments[pair,2]+=c*c
        for j,l in product(range(n),repeat=2):
            req=[]
            for x,y,u,v,i in F:
                a,b=(j-y)%n,(l-v)%n
                if a!=b: req.append({x:a,u:b})
            assert moments[(j,l),1]==len(req)*factorial(n-2)
            hist=Counter()
            for a,b in product(req,repeat=2):
                c=a|b
                if c|a==c and len(c)==len(set(c.values())):
                    hist[len(c)]+=1
            assert hist[2]<=2*len(F)
            assert hist[3]<=4*len(F)*(1 if fixed is not None else n)
            assert moments[(j,l),2]==sum(m*factorial(n-r) for r,m in hist.items())
            tests+=1
    print("Orden",n,"parejas de dos huecos",len(E),"pruebas de momentos",tests)


for n in range(4,8):
    run(n,{(x,x):0 for x in range(n)}|{(x,(x+1)%n):1 for x in range(n)})
print("Todas las comprobaciones pasaron.")
