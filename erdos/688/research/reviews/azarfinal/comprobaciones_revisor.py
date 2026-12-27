"""Comprobaciones independientes del revisor (R109). Aritmética exacta. Uso: python3 -I comprobaciones_revisor.py"""
from fractions import Fraction as F
from itertools import product, combinations
import random, math, sys

def primes(n): return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]

# 1. Ejemplo n=81, por cálculo propio (emparejamiento arco-iris por fuerza bruta sobre aristas)
n=81; H={20,2,81,63,7,1,80,74,23,24,25,26,29,30}
P=[p for p in primes(n) if 2*p>n]
edges=[(x,x+p,p) for p in P for x in H if x+p in H]
print("primos mitad superior",len(P),P)
print("aristas",sorted(edges,key=lambda e:e[2]))
# máximo conjunto de aristas sin vértices ni colores repetidos
best=0
for r in range(len(edges)+1):
    for S in combinations(edges,r):
        vs=[v for e in S for v in e[:2]]; cs=[e[2] for e in S]
        if len(set(vs))==len(vs) and len(set(cs))==len(cs): best=max(best,r)
print("nu",best,"capacidad entera",len(P)+best,"|H|",len(H))
# cobertura entera exacta por fuerza bruta directa: cada primo elige una clase (solo importan clases que tocan H)
opts={p:sorted({frozenset(x for x in H if (x-a)%p==0) for a in range(p)}-{frozenset()},key=len,reverse=True) for p in P}
maxcov=0
def rec(i,cov):
    global maxcov
    if i==len(P): maxcov=max(maxcov,len(cov)); return
    if len(cov)+2*(len(P)-i)<=maxcov: return
    for A in opts[P[i]]: rec(i+1,cov|A)
rec(0,frozenset())
print("máximo cubrible por fuerza bruta",maxcov)
# LP fraccionario exacto: comprobar la solución de medias unidades
load={x:F(0) for x in H}; budget={p:F(0) for p in P}
for (a,b,p) in edges: load[a]+=F(1,2); load[b]+=F(1,2); budget[p]+=F(1,2)
iso=sorted(H-{v for e in edges for v in e[:2]})
need=[x for x in iso for _ in range(2)]
for p in P:
    while budget[p]<1:
        x=need.pop(); budget[p]+=F(1,2); load[x]+=F(1,2)
        # la clase de x para p no debe contener otro punto de H (si lo contiene, mejor aún)
print("fraccionaria: carga mínima",min(load.values()),"presupuesto máximo",max(budget.values()),"pendientes",len(need))

# 2. Constantes
g=0.5772156649015329
print("log10-g",math.log(10)-g,"log10-3g",math.log(10)-3*g,"log10-0.9-g",math.log(10)-.9-g)
print("H_N-logN, N=1e4",sum(1/j for j in range(1,10001))-math.log(10000))

# 3. Ventanas/residuos con parte positiva y asignaciones arbitrarias (no voraces), n aleatorio mayor
random.seed(109)
def test_windows(n,trials):
    P=[p for p in primes(n) if 4*p>n]; c={p:-(-n//p) for p in P}
    worst=None
    for _ in range(trials):
        cls={p:random.randrange(p) for p in P}
        row={p:{m for m in range(1,n+1) if m%p==cls[p]%p} for p in P}
        cov=set().union(*row.values())
        H=set(x for x in cov if random.random()<0.97)  # retiradas opcionales
        # asignación aleatoria de cada punto a un primo que lo cubre
        W={p:set() for p in P}
        for x in H: W[random.choice([p for p in P if x in row[p]])].add(x)
        S=sum(c.values())-len(H)
        for Bsz in range(1,len(P)+1):
            B=sorted(P)[:Bsz]; M=sum(c[p] for p in B)
            assert sum(len(W[p]) for p in B)>=M-S
            for k in (1,2,3,4,5):
                runs=[(a,p) for p in B for a in W[p] if all(a+j*p in W[p] for j in range(k))]
                assert len(runs)>=M-(k-1)*len(B)-k*S
                for q in (2,3,4,5,6):
                    if any(math.gcd(q,p)>1 for p in B): continue
                    defs=0
                    for r in range(q):
                        z=sum(a%q==r for a,p in runs)
                        tgt=sum(max(0,c[p]-k+1)//q for p in B)
                        defs+=max(0,tgt-z)
                    assert defs<=k*S, (n,k,q)
    return True
for n in (30,47,60,97):
    test_windows(n,300)
print("ventanas/residuos con (.)_+ y suma de déficits: OK en n=30,47,60,97")

# 4. Lema de redondeo: una ronda, hipergrafos aleatorios pequeños, exacto por enumeración
def one_round(E,w,V,alpha):
    s=1-alpha
    pr=[alpha*t for t in w]
    for v in V:
        prodv=F(1)
        for p,e in zip(pr[:len(E)],E):
            if v in e: prodv*=1-p
        pr.append(1-s/prodv)
    ev=E+[(v,) for v in V]
    lost=[F(0)]*len(V); surv=[F(0)]*len(V)
    for bits in product((0,1),repeat=len(ev)):
        m=F(1)
        for p,b in zip(pr,bits): m*= p if b else 1-p
        hits=[sum(b for b,e in zip(bits,ev) if v in e) for v in V]
        for v in V:
            surv[v]+=m*(hits[v]==0)
            got=any(b and v in e and all(hits[u]==1 for u in e) for b,e in zip(bits[:len(E)],E))
            lost[v]+=m*(hits[v]>0 and not got)
    return surv,lost
random.seed(7)
for trial in range(25):
    V=list(range(5)); R=3
    E=[tuple(sorted(random.sample(V,random.choice((2,3))))) for _ in range(4)]
    w=[F(random.randint(1,6),10) for _ in E]
    deg=[sum(t for t,e in zip(w,E) if v in e) for v in V]
    if max(deg)>1: continue
    alpha=F(1,random.choice((3,5,8)))
    surv,lost=one_round(E,w,V,alpha)
    for v in V:
        assert surv[v]==1-alpha
        assert lost[v]<=alpha*(1-deg[v])+R*alpha**2,(E,w,v)
print("ronda de redondeo: supervivencia exacta y pérdida <= alpha(1-d)+R alpha^2 en ensayos aleatorios: OK")
print("REVISOR_OK")
