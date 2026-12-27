"""Bracketing racional de tres versiones de la presión de pares."""
from fractions import Fraction as F

def series(t,k):
    assert 0<=t<1
    N=140
    base=sum(t**j/j**k for j in range(1,N+1))
    return base,base+t**(N+1)/((N+1)**k*(1-t))

def delta(X,slope):
    c=F(9,25)
    A=F(1,2)+slope*X
    a,b=series(1-c/X,1)
    f,g=series(1-X/A,1)
    j,k=series(slope*c/A,2)
    l,m=series(slope*X/A,2)
    y,z=series(1-c,1)
    return 1-z+a*f+a*a/2+j-m,1-y+b*g+b*b/2+k-l

for t in (F(0),F(1,2),F(1)):
    l,r=360000000000,399999999999
    while r-l>1:
        m=(l+r)//2
        a,b=delta(F(m,10**12),t)
        if b<0:l=m
        elif a>0:r=m
        else: raise ArithmeticError
    X,Y=F(l,10**12),F(r,10**12)
    assert delta(X,t)[1]<0<delta(Y,t)[0]
    print('Pendiente',t,'X',float(X),float(Y),'gamma',float(2-3*Y),float(2-3*X))
assert delta(F(3853,10000),F(1))[0]>F(6275,10**8)
assert delta(F(3864,10000),F(1,2))[0]>F(29,10**6)
