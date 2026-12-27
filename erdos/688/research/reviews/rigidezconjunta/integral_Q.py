"""Revisor R108: comprobación de int_0^1 (Q-B/t) = B(log 4u + gamma - 3/2) por integración exacta por tramos."""
from mpmath import mp, mpf, log, euler
mp.dps=30
u=mpf(41)/4000; b=600; B=b*u*u
# En t in (u/(s+1/2), u/(s-1/2)) hay s términos positivos: Q=2b(s u - t s^2/2)
def tramo(s,a,c):  # integral de Q en [a,c] con s términos
    return 2*b*(s*u*(c-a)-s*s*(c*c-a*a)/4)
for S in (10**3,10**5,10**7):
    eps=u/(S+mpf(1)/2)
    I=0
    for s in range(1,S+1):
        a=u/(s+mpf(1)/2); c=min(u/(s-mpf(1)/2),mpf(1))
        I+=tramo(s,a,c)
    print(S, I-B*log(1/eps), B*(log(4*u)+euler-mpf(3)/2))
