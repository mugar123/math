"""Integrales inferiores de cuatro_fusiones.md. Aritmética racional."""
from fractions import Fraction as F

c = F(9,25)
b = F(1,5)
s = F(11,50)
t = (1-c)/(1+c)
budget = 2*sum(t**(2*i+1)/(2*i+1) for i in range(12))+2*t**25/(25*(1-t*t))-1
N = 5000
h = (F(14,25)-c)/N
IB = IS = F(0)
for i in range(N):
    l = c+i*h
    r = l+h
    v = min(l,1-r)
    tri = 1-(r/2+b)/v
    quad = (1-max(c,r/2+5*b/6)/v)/2
    IB += h/r * max(0,tri,quad)
    if r<=2*s:
        IS += h/r * (1-c/l)
    elif l>=2*s:
        IS += h/r * max(0,(1-c/((5*s+4*c)/3-r))/2)
print(float(IB),float(IS),float(budget))
assert IB-budget > F(35,100000)
assert IS-budget > F(22,100000)
