"""Cálculo racional del margen para tres etiquetas altas."""
from fractions import Fraction as F

a,b,z=F(9,25),F(1001,2000),F(999,1000)
def series(t,k):
    assert 0<=t<1
    v=sum(t**i/i**k for i in range(1,151))
    return v, v+t**151/(151**k*(1-t))

lower=(series(1-a/(z-b),1)[0]*series(1-b/z,1)[0]
       +series(a/z,2)[0]-series(1-b/z,2)[1]
       -2*(series(1-a,1)[1]-1))
assert lower>F(217,10**6)
print(float(lower))
