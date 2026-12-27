"""Intervalos racionales para la presión de pares del corte 9/25."""
from fractions import Fraction as F

def series(t,k=1):
    assert 0<=t<1
    v=sum(t**i/i**k for i in range(1,111))
    return v, v+t**111/(1-t)

def bracket(x,extended):
    c=F(9,25)
    # g=log(1/c)−1
    wl,wu=series(1-c)
    # Integral du/u log(A/u) = log(x/c)log(A/x)+log(x/c)^2/2
    l,L=series(1-c/x)
    A=(1+x)/2 if extended else F(1,2)
    a,b=series(1-x/A)
    v=l*a+l*l/2
    V=L*b+L*L/2
    if extended:
        i,I=series(c/(1+x),2)
        j,J=series(x/(1+x),2)
        v+=i-J
        V+=I-j
    return v-wu+1, V-wl+1

for ext,lo,hi in [(False,38777231,38777232),(True,38636002,38636003)]:
    lo,hi=F(lo,10**8),F(hi,10**8)
    assert bracket(lo,ext)[1]<0<bracket(hi,ext)[0]
    print(ext,float(2-3*hi),float(2-3*lo))
for x in [F(38637,10**5),F(3864,10**4),F(387,1000),F(388,1000)]:
    l,h=bracket(x,True)
    print(x,float(2-3*x),float(l),float(h))
    if x==F(3864,10**4):
        assert l>F(29,10**6)
