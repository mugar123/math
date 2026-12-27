"""Revisor R108: holgura real int_{1/120}^1 (M_6 - Q - M_g6) dt frente a I_6>0.3986158 del informe,
y mínimo puntual de la holgura (debe ser >=0)."""
import numpy as np, math
from fuerza_bruta import M, u, b
def Q(t):
    j=np.arange(int(u/t)+2); return 2*b*np.maximum(0,u-(j+0.5)*t).sum()
tot=0; mn=1e9
for m in range(2,121):
    a,c=1/m,1/(m-1); per=2000
    ts=a+(np.arange(per)+0.5)*(c-a)/per
    s=np.array([M(t,6,False)-Q(t)-M(t,6,True) for t in ts])
    mn=min(mn,s.min()); tot+=s.mean()*(c-a)
print("holgura integrada",tot,"minimo puntual",mn)
