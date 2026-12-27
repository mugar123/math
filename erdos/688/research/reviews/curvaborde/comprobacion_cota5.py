import numpy as np, math, random
G=0.5772156649015329
A=0.0350599272913078; K=17.6351434925995
def mk(xs,ys):
    ys=np.array(ys,float); xs=np.array(xs,float)
    tot=np.trapezoid(ys,xs); ys=ys/tot
    return xs,ys
def M(t,xs,ys):
    cands=set()
    n=int(1/t)+2
    for j in range(n):
        for b in xs: cands.add((b-j*t)%t)
    best=0
    for y in cands:
        pts=y+t*np.arange(n); pts=pts[pts<=1]
        best=max(best,np.interp(pts,xs,ys,left=0,right=0).sum())
    return best
def J(xs,ys,N=6000):
    ts=np.concatenate([np.linspace(1e-3,0.05,N//3),np.linspace(0.05,1,N)])
    v=np.array([M(t,xs,ys)-1/t for t in ts])
    # tail (0,1e-3): bounded by variation*t; ignore (>=0) -> J lower estimate
    return np.trapezoid(v,ts)
def e(xs,ys):
    xx=np.linspace(0,1,200001); w=np.interp(xx,xs,ys)
    return np.trapezoid(np.maximum(w-1,0),xx)
random.seed(3)
worst=1e9
cases=[]
for h in (0.05,0.1,0.18,0.3,0.45):
    cases.append(([0,h,1-h,1],[0,1,1,0]))
cases.append(([0,1],[1,1]))
for _ in range(6):
    m=random.randint(3,7); xs=sorted([0,1]+[random.random() for _ in range(m)])
    cases.append((xs,[random.random()+0.3 for _ in xs]))
for xs,ys in cases:
    xs,ys=mk(xs,ys); j=J(xs,ys); ee=e(xs,ys)
    print(f"J={j:.4f} e={ee:.4f} bound={G-A-K*ee:.4f} slack={j-(G-A-K*ee):.4f}")
