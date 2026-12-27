"""Certificado de cuatro_indice.md."""
from fractions import Fraction as F

c=F(9,25)
b=F(219,1000)
t=(1-c)/(1+c)
budget=2*sum(t**(2*i+1)/(2*i+1) for i in range(12))+2*t**25/(25*(1-t*t))-1
integral=F(0)
N=5000
h=(F(56,100)-c)/N
for i in range(N):
    l=c+i*h
    r=l+h
    v=min(l,1-r)
    a=max(c,(5*b+r)/4,r/2+3*b/4)
    if a<v:
        z=v/a
        integral += h/r * (1-(1+(z-1/z)/4)/z)
print(float(integral),float(budget),float(integral-budget))
assert integral-budget > F(2,10000)
