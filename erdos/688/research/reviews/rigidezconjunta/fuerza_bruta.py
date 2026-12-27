"""Revisor R108: comprobación independiente (coma flotante) del coste del perfil corregido g_r=f-r-T.
No usa el código del autor. M_g(t) exacto en cada t: máximo en fases donde un punto toca un nudo o un extremo."""
import numpy as np, math, sys
X=np.array([0,1,2,3,4,5,6,33,38,50])/100; Y=np.array([120,183,240,292,338,380,417,1372,1432,1432.])
u=41/4000; b=600.0; B=b*u*u
def f(x):
    y=np.minimum(x,1-x); return np.interp(y,X,Y)
def T(x): return b*np.maximum(0,u-np.abs(x-0.5))
A=np.trapezoid(Y,X)*2
knots=np.unique(np.concatenate([X,1-X,[0.5-u,0.5,0.5+u,0,1]]))
def M(t,r,tent):
    m=int(math.floor(1/t))+1
    ph=np.mod(knots,t)
    ph=np.unique(np.concatenate([ph,[0.0]]))
    j=np.arange(m+1)
    P=ph[:,None]+j[None,:]*t
    ok=(P<=1+1e-15)
    P=np.clip(P,0,1)
    v=f(P)-r-(T(P) if tent else 0)
    return (v*ok).sum(1).max()
def cost(r,tent,Mmax=820,per=300):
    G=A-r-(B if tent else 0)
    tot=0.0
    for m in range(2,Mmax+1):
        a,c=1/m,1/(m-1)
        # punto medio en cada celda
        ts=a+(np.arange(per)+0.5)*(c-a)/per
        vals=np.array([M(t,r,tent)-G/t for t in ts])
        tot+=vals.mean()*(c-a)
    return tot,G
if __name__=="__main__":
    print("A",A,"B",B)
    for r,tent in ((0,False),(6,False),(0,True),(6,True)):
        tot,G=cost(r,tent,int(sys.argv[1]) if len(sys.argv)>1 else 820, int(sys.argv[2]) if len(sys.argv)>2 else 300)
        print(r,tent,"integral[1/M,1]",tot,"normalizado",tot/G,flush=True)
