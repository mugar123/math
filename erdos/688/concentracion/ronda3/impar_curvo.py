"""Cota exacta para todos los centros con un peso impar cóncavo."""
from fractions import Fraction as F

c=F(31,80)
s=F(41,8)
assert 0<c<F(1,2) and s*(F(1,2)-c)<=1
media=1-s*(F(1,2)-c)**2
M=40000
base=10**16

def valor(h,t):
    # Suma de (-1)^i (it-c)_+ para 1<=i<=h
    def parcial(m):
        return (m//2)*t if m%2==0 else c-((m+1)//2)*t
    l=min(h,c//t)
    return (-1)**h-2*s*(parcial(h)-parcial(l))

def trapecio(x,y,a,b):
    if a<=0 and b<=0:
        return F()
    if a>=0 and b>=0:
        return (y-x)*(a+b)/2
    return (y-x)*max(a,b)**2/(2*abs(a-b))

suma=0
for h in range(1,M):
    x=F(1,2*h+2)
    y=F(1,2*h)
    i=c//y+1
    assert (i+1)*x>c
    z=min(y,c/i)
    a,b,d=valor(h,x),valor(h,z),valor(h,y)
    area=trapecio(x,z,a,b)+trapecio(z,y,b,d)
    suma-=-((area*base).numerator)//(area*base).denominator
cota=(1+1/F(M)+2*F(suma,base))/media
print('media',media,'cota',cota,float(cota))
assert cota<F('1.2401')
