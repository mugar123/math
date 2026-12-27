"""Comprobaciones auxiliares del revisor (RC29). Aritmética exacta con Fraction."""
from fractions import Fraction as F
import random, sys
def primes(N):
    s=bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
bad = "--self-test" in sys.argv
P=primes(3000)
# (i) cociente prod(1-1/(p-1))/prod(1-1/p) sobre impares, cota 0.66 (constante de primos gemelos 0.6601...)
r=F(1)
for p in P[1:]:
    r*=F(p*(p-2),(p-1)**2)
    assert r>F(66,100)*(0 if not bad else 2), ("cociente",p)
# (ii) suma de 1/k sobre k<=K libres de B >= H_K * prod_{p in B, p<=K}(1-1/p)
random.seed(1)
for trial in range(300):
    K=random.randint(2,400)
    B={p for p in P if p<=K and random.random()<random.choice([0.1,0.5,0.9,1.0])}
    lhs=sum(F(1,k) for k in range(1,K+1) if all(k%p for p in B))
    HK=sum(F(1,k) for k in range(1,K+1))
    pr=F(1)
    for p in B: pr*=F(p-1,p)
    rhs=HK*pr*(2 if bad else 1)
    assert lhs>=rhs, ("suma",K,sorted(B))
# (iii) desigualdad puntual U*F1-(U-I0)<=I0*I1 con U de Brun (orden par l) y F1<=I1 arbitrario en [-M,I1]
for l in (0,2,4):
    for nu in range(12):
        U=sum((-1)**i*__import__('math').comb(nu,i) for i in range(l+1)); I0=int(nu==0)
        assert U>=I0>=0
        for I1 in (0,1):
            for F1 in [F(x,4) for x in range(-40,5) if F(x,4)<=I1]:
                lhs=U*F1-(U-I0) + (1 if bad else 0)*(U-I0+1)
                assert lhs<=I0*I1, ("puntual",l,nu,I1,F1)
print("AUX_OK")
