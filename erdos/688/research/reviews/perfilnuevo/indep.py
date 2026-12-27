import numpy as np, sys
from fractions import Fraction as F
sys.path.insert(0,'/workspace/Erdos688/.jobs/revision_perfilnuevo/paquete')
import verificar as V
R=100000
t=V.DATA
xx=np.array([x for x,y in t]+[R-x for x,y in t[-2::-1]],float)
yy=np.array([y for x,y in t]+[y for x,y in t[-2::-1]],float)
A2=np.sum(np.diff(xx)*(yy[:-1]+yy[1:])); A=A2/(2*R)  # A = int f over [0,1]
def g(X):
    X=np.asarray(X); v=np.interp(X,xx,yy); v[(X<0)|(X>R)]=0; return v
def S_phase(T,phases):
    K=int(R//T)+2
    ks=np.arange(-K,K+1)
    P=phases[:,None]+ks[None,:]*T
    return g(P).sum(1)
def Mf_anchor(T):
    return S_phase(T,xx).max()
def Mf_dense(T,n=20000):
    ph=np.linspace(0,T,n,endpoint=False)
    return S_phase(T,ph).max()
rng=np.random.default_rng(1)
worst=0
for _ in range(300):
    T=R/rng.uniform(1,60)
    a,b=Mf_anchor(T),Mf_dense(T)
    worst=max(worst,b-a)
print("max(dense - anchor)/A over 300 T:",worst/A)
# E>=0 and bounded
Es=[]
for s in np.linspace(1.001,200,3000):
    T=R/s; Es.append(Mf_anchor(T)/A - s)
print("E range on t in [1/200,1]:",min(Es),max(Es))
# midpoint quadrature of int_{1/M}^1 E dt for M=50, compare with exact cert pieces
M=50
N=400000
ts=np.linspace(1/M,1,N+1); mid=(ts[:-1]+ts[1:])/2; h=ts[1]-ts[0]
tot=0
for tt in mid: tot+=Mf_anchor(R*tt)/A
I=tot*h
print("quad int_{1/50}^1 M_f/A =",I," minus log:",I-np.log(M))
