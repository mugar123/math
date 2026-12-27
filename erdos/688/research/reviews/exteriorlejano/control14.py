"""Control independiente de (14): sum_{j<=K/2, G-liso} 1/j  frente a (log K/log Z) prod_G (1-1/p)^{-1}."""
from math import log, isqrt
import random
def primes(N):
    s=bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,isqrt(N)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
Z=3000; odd=[p for p in primes(Z) if p>2]
def ratio(G,K):
    Gs=set(G); M=K//2
    # j liso en G con j<=M
    tot=0.0
    for j in range(1,M+1):
        x=j
        for p in odd:
            if p*p>x: break
            if x%p==0:
                if p not in Gs: x=0;break
                while x%p==0: x//=p
        if x==0 or j%2==0: continue
        if x>1 and x not in Gs: continue
        tot+=1/j
    pr=1.0
    for p in G: pr/= (1-1/p)
    return tot/((log(K)/log(Z))*pr)
random.seed(1); worst=9
for K in (4,16,100,1000,3000):
    fams={"todos":odd,"grandes>K":[p for p in odd if p>K],"(K^1/4,K]":[p for p in odd if K**0.25<p<=K],
          "pequenos<=K^1/4":[p for p in odd if p<=K**0.25],"vacio":[]}
    for t in range(5): fams["azar%d"%t]=[p for p in odd if random.random()<random.random()]
    for nm,G in fams.items():
        r=ratio(G,K); worst=min(worst,r); print(K,nm,round(r,3))
print("minimo",round(worst,3))
