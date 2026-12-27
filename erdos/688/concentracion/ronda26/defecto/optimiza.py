"""B-224. Optimización numérica del defecto, basada en el generador de B-107."""
from pathlib import Path
import sys,json,math,ctypes,time
import numpy as np
from scipy.optimize._highspy._core import _Highs
from array import array
N,L,steps=map(int,sys.argv[1:4])
H=N//2
left, right = (map(int,sys.argv[5:7]) if len(sys.argv)>5 else (N,N))
U=(right if left<N else H)
R=H+U-L
W=10**14
lp=_Highs()
for key,value in [('threads',1),('output_flag',True),('solver','ipm'),('simplex_strategy',1),('primal_feasibility_tolerance',1e-9),('dual_feasibility_tolerance',1e-10)]:
    lp.setOptionValue(key,value)
lp.addRows(R,np.full(R,-np.inf),np.r_[np.full(H,-math.log(N/L)),np.ones(U-L)],0,[],[],[])
rows=[]
seen=set()
def submit(cols,first=False):
    ix=array('i');val=array('d');ptr=array('i',[0])
    old=len(rows)
    if first:
        for i in range(H):
            ix.append(i);val.append(-1.);ptr.append(len(ix))
    for k,d,a,b in cols:
        if k<L or k+d>U or not 0<=a<=k or not 0<=a+b<=k+d:continue
        if k+d>H and k<left:continue
        if b<=0 and b%d==0:continue
        if (k,d,a,b) in seen: continue
        seen.add((k,d,a,b));rows.append((k,d,a,b))
        for i in range(k,k+d):
            ix.append(H+i-L);val.append(1.)
        if N>960 and k<250:
            x=np.arange(a,N,k)
            v=np.arange(len(x))*d+b
            y=np.minimum(N,x+v)
            q=(-0.5*d)/v
            diff=np.bincount(x,q,minlength=N+1)-np.bincount(y,q,minlength=N+1)
            dens=np.cumsum(diff[:N])
            folded=dens[:H]+dens[:H-1:-1]
            ids=np.flatnonzero(abs(folded)>1e-12)
            ix.extend(ids.tolist());val.extend(folded[ids].tolist());ptr.append(len(ix))
            continue
        delta={}
        for j in range((N-a-1)//k+1):
            x=a+j*k; y=min(N,x+b+j*d)
            q=-d/(2*abs(b+j*d))
            for i in range(min(x,y),max(x,y)):
                h=min(i,N-1-i)
                delta[h]=delta.get(h,0.)+q
        ix.extend(delta);val.extend(delta.values());ptr.append(len(ix))
    n=len(ptr)-1
    if n:
        c=np.zeros(n)
        if first:c[:H]=1/H
        for i,(k,d,a,b) in enumerate(rows[old:], n-len(rows)+old):
            if k>=H: c[i]=d/N
        lp.addCols(n,c,np.zeros(n),np.full(n,np.inf),len(ix),np.array(ptr),np.array(ix),np.array(val))
def initial():
    if len(sys.argv)>4 and sys.argv[4]!='-':
        n,l,paths=json.load(open(sys.argv[4]))
        if N%n:raise ValueError("resolución de entrada")
        r=N//n
        for k,d,a,b,z in paths:
            if k*r<L: continue
            for shift in range(1-r,r):
                x=r*a+shift
                if 0<=x<=k*r and 0<=x+b*r<=(k+d)*r:
                    yield (k*r,d*r,x,b*r)
            for i in range(r):
                x=a*r+i*b
                yield (k*r+d*i,d,x,b)
    for k in range(L,U):
        if k>=H:
            if k<left:continue
            for i in [3,5,7]:
                a=(N-k)*i//10
                if a+k+2<=N:yield k,1,a,1
                if a>=1 and a+k+1<=N:yield k,2,a,-1
            continue
        if N>960 and k<110:
            for a in {max(0,k//7-1),k//7, k//7+1}:
                yield k,1,a,1
                if a:yield k,2,a,-1
            if k<30:yield k,5,max(0,k//8-1),1
            continue
        for i in range(10 if N<=960 else 2):
            yield (k,1,k*i//10,1)
        if N>960 and k< N//18:
            for d in [2,3]:
                for b in (-1,1):
                    for a in range(max(0,-b,k//7-1),min(k,k//7+1)+1):
                        yield(k,d,a,b)
        if N>960 and k>N//4:continue
        for m in {N//k,N//k-1}:
            mid=(N-k*m)//2
            if m<=0:continue
            for b,d in [(1,1),(-1,2),(-(m//2*2+1),2)]:
                if k+d<=U and 0<=mid<=k and 0<=mid+b<=k+d:yield (k,d,mid,b)
def save(x):
    out=[]
    mass=[W]*N
    for (k,d,a,b),z in zip(rows,x[H:]):
        w=min(int(z*W),min(mass[k:k+d]))
        if w>0:
            out.append((k,d,a,b,w))
            for i in range(k,k+d):mass[i]-=w
    json.dump([N,L,out],open(f't{N}.json','w'),separators=(',',':'))
lib=ctypes.CDLL('./precio.so')
arr=np.empty((2*N,4),dtype=np.int32)
start=time.monotonic()
submit(initial(),True)
for it in range(steps):
    lp.run()
    lp.setOptionValue('simplex_strategy',4)
    lp.setOptionValue('solver','simplex')
    lp.setOptionValue('output_flag',False)
    sol=lp.getSolution()
    print(it,len(rows),lp.modelStatusToString(lp.getModelStatus()),sum(sol.col_value[:H])/H+sum(d*x/N for (k,d,a,b),x in zip(rows,sol.col_value[-len(rows):]) if k>=H),time.monotonic()-start,flush=True)
    save(sol.col_value)
    dual=-np.array(sol.row_dual)*N
    f=np.cumsum(np.r_[0.,dual[:H],dual[:H][::-1]])
    g=np.cumsum(np.r_[np.zeros(L+1),dual[H:]])
    g+=np.maximum(np.arange(U+1)-H,0.)
    g+=100.*np.maximum(np.minimum(np.arange(U+1),left)-H,0.)
    count=lib.price(N,L,U,*[ctypes.c_void_p(a.ctypes.data) for a in (f,g,arr)],(2 if it>=steps-2 else int(it>=steps//2)))
    if count==0 and it>=steps-2:break
    submit(arr[:count].tolist())
