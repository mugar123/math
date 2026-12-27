"""Certificado de pesos para bandas.md. Solo requiere Python 3."""
from fractions import Fraction as F
from itertools import product
P=(360,390,410,440,500)
D=2005
C=100000
# Peso (a+b*u+c*v)/C. u y v son logaritmos en base n.
W={(0,0):(-430110,0,1256790),
   (0,1):(-626188,789232,936425),
   (1,1):(-480873,0,1338443),
   (0,2):(-176131,145125,426479),
   (1,2):(-85249,345554,27507),
   (2,2):(61194,0,13753),
   (0,3):(-63932,-72563,455191),
   (1,3):(239607,-300174,32150),
   (2,3):(153451,-13754,-32151)}
for (i,j),(a,b,c) in W.items():
    for x,y in product(P[i:i+2],P[j:j+2]):
        w=1000*a+b*x+c*y
        assert abs(w)<=2*C*1000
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
total=Interval(0)
for (i,j),(a,b,c) in W.items():
    l,r,s,t=[F(P[k],1000) for k in (i,i+1,j,j+1)]
    M=log(r)-log(l)
    N=log(t)-log(s)
    val=a*M*N+b*(r-l)*N+c*(t-s)*M
    if i==j:val*=F(1,2)
    total+=val*F(1,C)
margin=total*F(1000,D)+log(F(9,25))+1
print("Margen en millonésimas entre",margin.l*10**6//1, "y",margin.r*10**6//1+1)
assert margin.l>F(380,10**6)
c=F(9,25)
lam=log(F(1,2))-log(c)
omega=-log(c)-1
u=F(1,100000)
assert (2*(omega+u)).r<F(4333,100000)
assert (lam*F(132,1000)-2*(omega+u)).l>0
for x,loss,r in [(F(412,1000),2,4343),(F(3,7),24,4352),(F(42,100),14,4354)]:
    assert (lam*(log(x)-log(c))*F(100-loss,100)).l>F(r,100000)
a=F(37,100)
d0=log(1-a)-log(c)-a*F(100,63)
assert d0.r<0 and (a*(log(1-a)-log(c))-F(1,100)*d0).r<F(21,100)
def pref(x):return -(1-x)*log(1-x)+(1-x)-x*log(c)
for x,d,mu,r in [(45,2,8,4513),(52,3,24,7014),(64,4,7,8823)]:
    v=F(r,100000)
    assert (pref(F(x,100))-pref(c)).l>v
    assert (v-F(21*mu,100000)-(d+F(2,1000))*(omega+u)).l>0
print("Cotas de las franjas verificadas")
