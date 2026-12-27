"""Intervalos racionales para los exponentes límite de presión."""
from fractions import Fraction as F

def series(t,k):
    assert 0<=t<1
    v=sum(t**i/i**k for i in range(1,111))
    return v, v+t**111/(111**k*(1-t))

def log(x):
    return series(1-1/x,1)

def cross(a,b,z):
    i,I=log((z-b)/a)
    j,J=log(z/b)
    l,L=series(a/z,2)
    m,M=series(1-b/z,2)
    return i*j+l-M,I*J+L-m

c=F(9,25)
cost=log(1/c)
def margin(x,m,A,B,C,b,U):
    l,L=log(x/c)
    g,G=log(F(1,2)/x)
    r,R=cross(c,b,x+F(1,2))
    return A*l*l/2+B*l*g+C*r+1-cost[1]-U,A*L*L/2+B*L*G+C*R+1-cost[0]-U

for U in [F(0),F(2,100000)]:
 for m,A,B,C,b in [(0,F(1),F(1),F(1),F(1,2)),(4,F(1,3),F(2,3),F(1,4),F(1,2)),
                   (5,F(1,3),F(1,2),F(1,5),F(1,2)),(6,F(3,10),F(2,5),F(1,6),F(1,2)),
                   (7,F(2,7),F(2,7),F(1,7),F(1,2))]+[(-1,F(0),F(0),F(1),F(i,100)) for i in (50,53,54)]:
    lo,hi=int((c+b-F(1,2))*10**10),5*10**9
    while lo+1<hi:
        mid=(lo+hi)//2
        l,h=margin(F(mid,10**10),m,A,B,C,b,U)
        if l>0:hi=mid
        elif h<0:lo=mid
        else: raise ArithmeticError
    x,y=F(lo,10**10),F(hi,10**10)
    assert margin(x,m,A,B,C,b,U)[1]<0<margin(y,m,A,B,C,b,U)[0]
    assert (A-B)*log(y/c)[1]+B*log(F(1,2)/y)[0]>=0
    print(U,m,b,float(x),float(y),float(2-3*y),float(2-3*x))
