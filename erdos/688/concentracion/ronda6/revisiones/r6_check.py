"""Verificación alternativa sin dilogaritmo, productos de series alternadas."""
from fractions import Fraction as F
from math import comb

def loglo(x):
    assert x>=1
    t=(x-1)/(x+1)
    return sum(2*t**k/k for k in range(1,63,2))

def cross(a,b,z):
    h=z-b-a
    assert 0<h<min(a,b)
    # x=a+ht, t in [0,1]
    # inverse 1/(1+ht/a) truncated at odd degree
    # log(1+h(1-t)/b) truncated at even degree
    p=[(-h/a)**i for i in range(24)]
    q=[-(-h/b)**j/j for j in range(1,25)]
    return h/a*sum(u*v/((1+i+j)*comb(i+j,i))
                   for i,u in enumerate(p) for j,v in enumerate(q,1))

c=F(9,25);half=F(1,2)
w=loglo(1/c)+F(1,10**16)-1
t=(1-c)/(1+c)
assert 2*t**63/(63*(1-t*t))<F(1,10**16)
for a,b,z,d in [(360000,500000,955000,100),(360000,530000,988000,167),
                (360000,540000,999000,195),(400000,500000,999950,37)]:
    v=cross(F(a,10**6),F(b,10**6),F(z,10**6))-w
    print('cuadros',float(v)); assert v>F(d,10**6)
for m,x,A,B in [(4,4102,F(1,3),F(2,3)),(5,4334,F(1,3),half),
                (6,4656,F(3,10),F(2,5)),(7,4990,F(2,7),F(2,7))]:
    x=F(x,10000)
    assert max(A*comb(j,2)+B*j*(s-j)-s+1 for s in range(1,m+1) for j in range(s+1))<=0
    v=loglo(x/c)*(A*loglo(x/c)/2+B*loglo(half/x))+cross(c,half,x+half)/m-w
    print('bajos',float(v)); assert v>F(21,10**6)
z=F(99995,10**5)
for k,a in enumerate((430,410,395,383,372,363),3):
    a=F(a,1000)
    v=loglo(z/(2*a))**2/(k-1)+cross(a,z/2,z)/(k-2)-w
    print('pares',float(v)); assert v>F(53,10**6)
