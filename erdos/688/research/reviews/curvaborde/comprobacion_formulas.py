import mpmath as mp, random, math
mp.mp.dps=30
g=mp.euler
def Jform(h):
    a=1-h;u=a-h
    return g-mp.mpf(3)/2+1/a+(a*a*mp.log(a)+h*h*mp.log(h)-u*u*mp.log(u))/(2*a*h)
def Rform(h):
    a=1-h;u=a-h
    return (1-((1-u*u)/2-2*u*(1-u)-u*u*mp.log(u))/(4*h))/a
h=mp.mpf(9)/50
print("gap 9/50", 1-(Jform(h)-g)-Rform(h))
print("J(1/3)-g", Jform(mp.mpf(1)/3)-g, -mp.log(1.5))
A=mp.mpf(1)/41+sum(mp.mpf(1)/j for j in range(1,41))/401
K=sum(mp.log(mp.mpf(401)/(j+1))/j for j in range(1,41))
print("A",A,"K",K,"e_min",(mp.mpf('0.1111')-A)/K, 1/mp.mpf(240))
print("0.369 log2/18",0.369*mp.log(2)/18)
# best h scan
best=max(((1-(Jform(mp.mpf(k)/1000)-g)-Rform(mp.mpf(k)/1000)),k) for k in range(5,500))
print("best h scan",best)
# brute force M for w_h, float, random irrational t
def w(x,h):
    a=1-h
    return max(0.0,min(x,h,1-x))/(a*h) if 0<=x<=1 else 0.0
def Mbrute(t,h,N=4000):
    best=0
    # piecewise linear: breakpoints of phase where some x+jt hits 0,h,a,1
    cands=set()
    for j in range(0,int(1/t)+2):
        for b in (0,h,1-h,1):
            y=(b-j*t)%t; cands.add(y)
    for y in cands:
        s=sum(w(y+j*t,h) for j in range(int(1/t)+2))
        best=max(best,s)
    return best
def frac(x): return x-math.floor(x)
random.seed(1)
mx=0
for _ in range(3000):
    hh=random.uniform(0.01,0.49); t=random.uniform(0.003,1)
    a=1-hh;p=frac(a/t);z=frac(hh/t)
    pred=1/t+t/(a*hh)*(min(p,z)-p*z)
    mx=max(mx,abs(Mbrute(t,hh)-pred))
print("max |M-formula|",mx)
# numeric J for h=9/50 by quadrature of formula (3)
hf=0.18;a=1-hf
f=lambda t: t/(a*hf)*(min(frac(a/t),frac(hf/t))-frac(a/t)*frac(hf/t))
import numpy as np
ts=np.linspace(1e-7,1,2_000_001); vals=np.array([0.0]*len(ts))
vals=np.array([f(t) for t in ts[::20]]); 
print("J-g numeric ~", np.trapz(vals,ts[::20])+0.0, float(Jform(mp.mpf(hf))-g))
