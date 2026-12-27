"""Comprobaciones independientes del revisor (aritmética exacta y asintótica numérica)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log, exp, prod, ceil, sqrt
import random, sys

# 1. Fórmula (2) en una criba distinta a la del paquete: n=60, bajos {7,11,13}, altos >= 31 (q > |j| y p*p'>n).
def check2(n=60, low=(7,11,13), high=(31,37,41,43,47,53,59)):
    X=range(1,n+1)
    avoid=[{x for x in X if all(x%q!=v for q,v in zip(low,a))} for a in product(*(range(q) for q in low))]
    bad=0; tested=0
    for p in high:
        for c in range(p):
            cl=[x for x in X if x%p==c]
            for k in range(1,len(cl)+1):
                for S in combinations(cl,k):
                    S=set(S); tested+=1
                    h=F(sum(S<=D for D in avoid),len(avoid))
                    if h!=prod(1-F(len(S),q) for q in low): bad+=1
    return tested,bad
t,b=check2()
print("formula(2): subconjuntos",t,"fallos",b)
# control negativo: con un primo bajo <= |j| la fórmula debe fallar
t,b=check2(n=60,low=(2,3),high=(13,17))
print("control negativo q<=|j|: fallos",b,"(debe ser >0)")
assert b>0

# 2. Exponentes asintóticos (L = log n grande)
for L in (1e3,1e5,1e8,1e12):
    l=log(L); T=L/l
    C=3.0; r=C*l/L
    k=ceil(9*T)
    ex=k*log(e:=exp(1)*(L**1.5+1)*r/k)/L  # exponente / L de la cola de intermedios
    d=0.05; eps=0.05; R=(1-eps)*T
    r0=(log(T)+0.5)/L
    print(f"L={L:.0e}: cola intermedios exp/L={ex:.3f} (->-4.5); r0^-R exp/L={R*log(1/r0)/L:.3f} (->1-eps=0.95); V^-R exp/L (a=0.3)={R*log(1/0.3)/L:.4f} (->0)")
# 3. Ejemplo 1: sigma*Lr -> lambda
lam=2.0; c=0.3
for L in (1e3,1e6,1e12,1e30):
    l=log(L); T=L/l; sigma=-log(1-lam/l); Lr=log(T)+c
    print(f"L={L:.0e}: sigma*Lr={sigma*Lr:.4f} (->{lam}), Lr*|e^-s-1+s|={Lr*abs(exp(-sigma)-1+sigma):.4f} (->0)")
# 4. Coherencia: 1-s <= e^{-s}
assert all(1-s/100<=exp(-s/100) for s in range(0,500))
print("OK")
