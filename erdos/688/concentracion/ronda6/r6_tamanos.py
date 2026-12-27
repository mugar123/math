"""Verifica los márgenes de r6_tamanos con fracciones."""
from fractions import Fraction as F

def series(t,k):
    assert 0<=t<1
    v=sum(t**i/i**k for i in range(1,151))
    return v, v+t**151/(151**k*(1-t))

def loglo(x):
    return series(1-1/x,1)[0]

def cross(a,b,z):
    return (loglo((z-b)/a)*loglo(z/b)
            +series(a/z,2)[0]-series(1-b/z,2)[1])

c=F(9,25)
cost=series(1-c,1)[1]-1
for m,cut,A,B in [(4,4102,F(1,3),F(2,3)),(5,4334,F(1,3),F(1,2)),
                  (6,4656,F(3,10),F(2,5)),(7,4990,F(2,7),F(2,7))]:
    X=F(cut,10000)
    for j in range(m+1):
        for k in range(m+1-j):
            assert A*j*(j-1)/2+B*j*k<=max(0,j+k-1)
    l=loglo(X/c)
    d=A*l*l/2+B*l*loglo(F(1,2)/X)+cross(c,F(1,2),F(1,2)+X)/m-cost
    print(m+1,'bajos',float(X),float(2-3*X),float(d))
    assert d>F(21,10**6)

z=F(99995,10**5)
for k,cut in enumerate([430,410,395,383,372,363],3):
    a=F(cut,1000)
    d=loglo(z/(2*a))**2/(k-1)+cross(a,z/2,z)/(k-2)-cost
    print(k,'todos los pares',float(a),float(d))
    assert d>F(53,10**6)
