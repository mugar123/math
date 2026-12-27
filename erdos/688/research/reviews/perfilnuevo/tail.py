import numpy as np, math, sys
exec(open('indep.py').read().split('rng=')[0])
sl=np.concatenate([[0],np.diff(yy)/np.diff(xx),[0]]); tv=np.abs(np.diff(sl)).sum()
worst=-1e9
for s in np.concatenate([np.linspace(1550.01,1560,200),np.random.default_rng(2).uniform(1550,8000,300)]):
    T=R/s; E=Mf_anchor(T)/A - s
    bound=(yy[0]*(math.ceil(s)-s)+ (1/s)*R*tv/16)/A
    worst=max(worst,E-bound)
print("max(E - pointwise tail bound):",worst)
