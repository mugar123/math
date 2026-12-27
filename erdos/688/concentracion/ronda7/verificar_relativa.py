"""Cota inferior racional en cuatro_relativa.md."""
from fractions import Fraction as F

c=F(9,25)
s=F(179,1000)
t=(1-c)/(1+c)
budget=2*sum(t**(2*i+1)/(2*i+1) for i in range(12))+2*t**25/(25*(1-t*t))-1
integral=F(0)
N=3000
h=(5*s-2*c)/N
for i in range(N):
    l=c+i*h
    r=l+h
    v=min(l,5*s-r)
    z=v/c
    # log(z) <= (z - 1/z)/2 cuando z>=1.
    integral += h/r * (1-(1+(z-1/z)/4)/z)
print(float(integral),float(budget),float(integral-budget))
assert integral-budget > F(3,10000)
