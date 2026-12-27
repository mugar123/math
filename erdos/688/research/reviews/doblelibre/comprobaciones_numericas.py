import math
from fractions import Fraction as Fr
g=0.5772156649015329
H=lambda z:-z*math.log(z)-(1-z)*math.log(1-z)
a=(5-math.sqrt(2))/12
A=1-g+H(a)-math.log(2); B=2*H(a)-1-math.log(2)
print("a*",a,"A(a*)",A,"A/2",A/2,"B(a*)",B,"A(1/2)",1-g+H(.5)-math.log(2))
d=a-0.25; print("72d^2-24d+1 =",72*d*d-24*d+1)
# exact integrals with fractions at rational d
def left(d,N=200000):
    up=0.5-2*d; s=0; h=up/N
    for i in range(N):
        r=(i+.5)*h; s+=(0.25-r/2-min(r,d))*h
    return s
for dd in [0.0,0.03,0.05,0.1,0.16]:
    print("d",dd,"num",left(dd),"formula",1/16-dd/2+1.5*dd*dd)
# F0,f0 DDE on grid
h=1e-4; N=int(12/h)
s=[i*h for i in range(N+1)]
F=[0.0]*(N+1); f=[0.0]*(N+1)
for i in range(1,N+1):
    if s[i]<=2+1e-12: F[i]=1/s[i]; f[i]=0.0
i2=int(round(2/h)); k=int(round(1/h))
sF=[s[i]*F[i] for i in range(N+1)]; sf=[s[i]*f[i] for i in range(N+1)]
for i in range(i2+1,N+1):
    sF[i]=sF[i-1]+h*0.5*(f[i-k]+f[i-1-k]); sf[i]=sf[i-1]+h*0.5*(F[i-k]+F[i-1-k])
    F[i]=sF[i]/s[i]; f[i]=sf[i]/s[i]
ell=(F[N]+f[N])/2
print("F(12),f(12)",F[N],f[N],"2ell",2*ell,"e^-g",math.exp(-g))
lam=301/200; worst=1e9
for i in range(0,int(10/h)):
    x=i*h; j=i+k
    B0=(x+1)*(F[j]+f[j])
    worst=min(worst,B0-2*ell*(x+lam/2))
print("min B0-2ell(x+lam/2) on [0,10]:",worst)
# truncated exp relative error
C=3.0
for J in [3,5,8,12]:
    dl=sum(C**(j-1)/math.factorial(j) for j in range(J+1,60))
    print("J",J,"delta_J",dl)
