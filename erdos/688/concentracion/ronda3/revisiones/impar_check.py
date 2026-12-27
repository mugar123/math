"""Verificación alternativa con cadenas y suma de sus pesos en las dos paridades."""
from fractions import Fraction as F
cap=F(31,80)
slope=F(41,8)
M=40000
base=10**16
def chain(h,y,odd):
    # Índices de las distancias, impares si odd y pares en otro caso.
    last=h-((h-odd)%2)
    if last<1:
        return F(1-odd)
    first=max(1,cap//y+1)
    first+=(odd-first)%2
    count=max(0,(last-first)//2+1)
    excess=count*((last+first)*y/2-cap)
    return 1-odd+2*((last+1)//2-slope*excess)
whole=0
for h in range(1,M):
    l,r=F(1,2*(h+1)),F(1,2*h)
    pts=[l]+[cap/i for i in range(1+cap//r,1+cap//l) if l<cap/i<r]+[r]
    values=[chain(h,y,0)-chain(h,y,1) for y in pts]
    area=F()
    for x,y,a,b in zip(pts,pts[1:],values,values[1:]):
        if a*b<0:
            z=x+(y-x)*a/(a-b)
            area+=((z-x)*max(0,a)+(y-z)*max(0,b))/2
        else:
            area+=(y-x)*(max(0,a)+max(0,b))/2
    whole+=-((-base*area)//1)
mu=2*cap+(F(1,2)-cap)*(2-slope*(F(1,2)-cap))
bound=(1+F(1,M)+2*F(whole,base))/mu
print(mu,bound)
assert bound==F(5798247454746351,4675683593750000)<F('1.2401')
