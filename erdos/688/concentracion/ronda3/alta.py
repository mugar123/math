"""Certificado de pesos para alta.md. Solo requiere Python 3."""
from fractions import Fraction as F
from itertools import product
P=(360,396,424,450,640)
D=5005
C=100000
# Peso (a+b*u+c*v)/C. u y v son logaritmos en base n.
W={(0,0):(-567153,0,817349),
   (0,1):(-252470,197416,225646),
   (1,1):(-73749,0,195220),
   (0,2):(-54463,53697,251042),
   (1,2):(23917,37113,110428),
   (2,2):(56863,0,74706),
   (0,3):(144239,-48681,216772),
   (1,3):(114881,8873,88736),
   (2,3):(77772,-16044,28240)}
for (i,j),(a,b,c) in W.items():
    for x,y in product(P[i:i+2],P[j:j+2]):
        w=1000*a+b*x+c*y
        assert abs(w)<=4*C*1000
        if j==3: assert w>=0
nt=0
for T in product(*(range(1+D//p) for p in P[:-1])):
    d=sum(T)
    L=D-sum(t*p for t,p in zip(T,P))
    if L<0 or d<2:continue
    nt+=1
    val=0
    slopes=[0]*4
    for (i,j),(a,b,c) in W.items():
        cnt=T[i]*(T[j]-int(i==j))
        # Todo en unidades 2*C*1000, para simetrizar las diagonales.
        if i==j:
            val+=cnt*(1000*a+(b+c)*P[i])
            slopes[i]+=(T[i]-1)*(b+c)
        else:
            val+=2*cnt*(1000*a+b*P[i]+c*P[j])
            slopes[i]+=2*T[j]*b
            slopes[j]+=2*T[i]*c
    for i in sorted(range(4),key=slopes.__getitem__,reverse=True):
        if slopes[i]<=0:break
        take=min(L,T[i]*(P[i+1]-P[i]))
        L-=take
        val+=take*slopes[i]
    assert val<=2*C*D*(d-1),(T,val)
print(nt,"perfiles certificados")
# Intervalos racionales cerrados.
class Interval:
    def __init__(self,l,r=None):
        self.l=l;self.r=l if r is None else r
    def __add__(self,B):
        if not isinstance(B,Interval):B=Interval(B)
        return Interval(self.l+B.l,self.r+B.r)
    __radd__=__add__
    def __neg__(self):return Interval(-self.r,-self.l)
    def __sub__(self,B):return self+(-B)
    def __rsub__(self,B):return B+(-self)
    def __mul__(self,B):
        if not isinstance(B,Interval):B=Interval(B)
        corners=[x*y for x in (self.l,self.r) for y in (B.l,B.r)]
        return Interval(min(corners),max(corners))
    __rmul__=__mul__
def series(z,k):
    assert 0<z<1
    s=sum(z**j/j**k for j in range(1,90))
    return Interval(s,s+z**90/(1-z))
def log(x):return -series(1-x,1)
def li2(x):return series(x,2)
def pref(x):return -(1-x)*log(1-x)+(1-x)
total=Interval(0)
for (i,j),(a,b,c) in W.items():
    l,r,s,t=[F(P[k],1000) for k in (i,i+1,j,j+1)]
    M=log(r)-log(l)
    if j<3:
        N=log(t)-log(s)
        val=a*M*N+b*(r-l)*N+c*(t-s)*M
        if i==j:val*=F(1,2)
    else:
        val=a*(li2(l)-li2(r)-log(s)*M)
        val+=b*(pref(r)-pref(l)-(r-l)*log(s))
        val+=c*((1-s)*M-(r-l))
    total+=val*F(1,C)
margin=total*F(1000,D)+log(F(9,25))+1
print("Margen en millonésimas entre",margin.l*10**6//1, "y",margin.r*10**6//1+1)
assert margin.l > F(31,10**6) and margin.r < F(32,10**6)
