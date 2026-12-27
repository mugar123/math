"""Verificación alternativa. Calcula la envolvente para todos los inicios en malla 1/60."""
from fractions import Fraction as F
import numpy as np
from pathlib import Path
import json
from math import gcd

def check(file):
    W=json.loads(file.read_text())
    N=2*(len(W['1'])-1)
    assert N%6==0
    data=np.array([W[str(gcd(r,6))] for r in range(6)],dtype=np.int64)
    assert data.min()>=0 and data.max()<10**10
    smooth=F(int((data[:,1:]+data[:,:-1]).sum()),6*N)
    rough=sum(F(int((data[k,k*N//6:-1]+data[k,1+k*N//6:]).sum()),k*N) for k in [1,2])
    A=60
    mesh=sorted({x for x in range(N*A//6,N*A+1) if any(x*i%A==0 for i in range(1,6))})
    j,l=np.divmod(abs(np.arange(-N*A//2,N*A//2+1)),A)
    v=(A-l)*data[:,j]+l*data[:,np.minimum(j+1,N//2)]
    def val(t,K):
        # Todos los inicios posibles, incluidas las cadenas de longitud inferior a K.
        length=N*A
        r=np.arange(6)
        level=v.copy()
        best=level.max()
        for i in range(1,K):
            level=level[:,:length+1-i*t]+v[(r+i)%6,i*t:]
            best=max(best,level.max())
        return int(best)
    raw=0
    old=None
    for x,y in zip(mesh,mesh[1:]):
        K=(N*A-1)//x+1
        lo=val(x,K) if old!=K else hi
        hi=val(y,K)
        raw+=(lo+hi)*(y-x)
        old=K
    answer=(F(raw,2*N*A*A)-rough)/smooth
    print(file.name,answer,float(answer),flush=True)

    assert answer==F(1230338104,1079999993)

check(Path(__file__).parent.parent/'coste.json')
