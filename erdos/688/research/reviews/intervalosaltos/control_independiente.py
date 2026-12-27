# Comprobación independiente de (6),(9),(10)-(11) y la cota f<=2^k l^{s-r}; código del revisor.
from fractions import Fraction as Fr
from itertools import product, combinations
import random
random.seed(95)
def vp(x,p):
    v=0
    while x%p==0: x//=p; v+=1
    return v
def f(p,C,v):
    k=len(C); r=max(v); s=sum(v); mod=p**(r+1)
    cnt=sum(1 for x in range(mod) if all((x-c)%p**vi==0 and (x-c)%p**(vi+1)!=0 for c,vi in zip(C,v)))
    return Fr(p**s*cnt,mod)/Fr(p-1,p)**k
bad=0; n=0
for _ in range(400):
    p=random.choice([2,3,5]); k=random.choice([1,2,3])
    C=random.sample(range(0,200),k)
    top=1+max([vp(a-b,p) for a,b in combinations(C,2)] or [0])
    R=top+1
    vals={v:f(p,C,v) for v in product(range(R+1),repeat=k)}
    # (9) truncado: la masa restante es geométrica; se completa con la cola exacta
    # comprobar: f estabiliza (f(v)=f(v+e_i) si v_i>=top+? ) y E f=1 via probabilidades x-ádicas exactas
    # Suma directa de prob(x) exacta: sum_v P(vals exactas)=1 sobre x mod p^(R+1) con valoraciones <=R, resto cola
    tot=Fr(0)
    for v,fv in vals.items():
        w=1
        for a in v: w*=Fr(p-1,p)*Fr(1,p**a)
        tot+=w*fv
    tail=1-tot
    # cola acotada por k p^{-(R+1)} (truncado antes de R+1)
    if not (0<=tail<=Fr(k,p**(R+1))): bad+=1; print("cola",p,C,tail)
    for v,fv in vals.items():
        r=max(v); s=sum(v)
        if fv> 2**k*p**(s-r): bad+=1; print("cota f",p,C,v,fv)
        h=sum((-1)**sum(u)*(vals[tuple(a-b for a,b in zip(v,u))] if all(a>=b for a,b in zip(v,u)) else 0) for u in product((0,1),repeat=k))
        if abs(h)>4**k*p**(s-r): bad+=1; print("h",p,C,v,h)
    n+=1
print("casos",n,"fallos",bad)
