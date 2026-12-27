"""Comprobación independiente del revisor (constantes y empaquetamiento continuo discretizado)."""
from math import log, sqrt
from fractions import Fraction as F
g=0.5772156649015329
H=lambda z:-z*log(z)-(1-z)*log(1-z)
A=lambda z:1-g+H(z)-log(2); B=lambda z:2*H(z)-1-log(2)
a=(5-sqrt(2))/12
print("a*",a,"A(a*)",A(a),"A(1/2)",A(0.5),"A(1/4)",A(0.25),"B(a*)",B(a))
# (7): suma de (3) y (4) en z=a,1-a menos pi(n)+pi(n/2): coeficientes de D/L y 1/L
for z in (0.2,0.3,0.45):
    cD=0.5*(z*(1-g-log(z)-log(2))+(1-z)*(1-g-log(1-z)-log(2)))
    c1=z*(1-log(z))+(1-z)*(1-log(1-z))-(1+0.5*(1-log(0.5)))
    assert abs(2*cD-A(z))<1e-12 and abs(2*c1-B(z))<1e-12
# Empaquetamiento: masa M=1/4 de extremos en densidad g_d; coste mínimo = llenar desde el borde (rejilla fina, exacto en racionales)
def mincost(dens, M, N=6000):
    # dens(z) en [0,1/2]; coloca masa M lo más cerca de 0
    cost=F(0); m=F(0); h=F(1,2*N)
    for i in range(N):
        z=F(2*i+1,2*N)/2 ; w=dens(F(i,N)/2+h/2)*h
        take=min(w,M-m); cost+=take*(F(i,N)/2); m+=take
        if m==M: break
    return cost
for d in [F(0),F(1,40),F(1,20),F(1,10),F(3,20)]:
    left=mincost(lambda z:F(1,2)+(1 if z<d else 0),F(1,4))
    pred=F(1,16)-d/2+F(3,2)*d*d
    print("d",float(d),"izq",float(left),"pred",float(pred))
right=mincost(lambda z:F(3,2),F(1,4)); print("der",float(right),"pred",1/48)
r=(2-sqrt(2))/12; print("raiz",r,72*r*r-24*r+1,"1/4+raiz",0.25+r)
