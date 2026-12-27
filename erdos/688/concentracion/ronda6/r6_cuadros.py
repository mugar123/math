"""Verificación de las constantes de r6_cuadros.md por intervalos racionales."""
from fractions import Fraction as F

def series(t,k):
    assert 0<=t<1
    v=sum(t**i/i**k for i in range(1,151))
    return v, v+t**151/(151**k*(1-t))

def delta(a,b,z):
    c=F(9,25)
    l,L=series(1-a/(z-b),1)
    u,U=series(1-b/z,1)
    i,I=series(a/z,2)
    j,J=series(1-b/z,2)
    w,W=series(1-c,1)
    return l*u+i-J-W+1,L*U+I-j-w+1

for x,y,z,d in [('0.36','0.5','0.955',100),('0.36','0.53','0.988',167),
                ('0.36','0.54','0.999',195),('0.4','0.5','0.99995',37)]:
    lo,hi=delta(F(x),F(y),F(z))
    print(x,y,z,float(lo),float(hi))
    assert lo>F(d,10**6)
