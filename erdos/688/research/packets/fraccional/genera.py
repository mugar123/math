import sys,json,math,ctypes,time
import numpy as np
from scipy.optimize._highspy._core import _Highs
from array import array
N,L,steps=map(int,sys.argv[1:4])
U=N*77//100
H=N//2
R=H+U-L+1
W=10**14
lp=_Highs()
for key,value in [('threads',1),('output_flag',True),('solver','ipm'),('simplex_strategy',1),('primal_feasibility_tolerance',1e-9),('dual_feasibility_tolerance',1e-7),('presolve','off'),('run_crossover','off'),('ipm_optimality_tolerance',1e-8)]:
    lp.setOptionValue(key,value)
lp.addRows(R,np.full(R,-np.inf),np.r_[np.zeros(H),np.ones(U-L),N-U],0,[],[],[])
rows=[]
seen=set()
def submit(cols,first=False):
    ix=array('i');val=array('d');ptr=array('i',[0])
    if first:
        ix.extend(range(H));val.extend([1.]*H);ptr.append(len(ix))
        for i in range(H):
            ix.extend([i,R-1]);val.extend([-0.5,1.]);ptr.append(len(ix))
        for k in range(L,U):
            ix.extend([H+k-L,R-1]);val.extend([1.,-1.]);ptr.append(len(ix))
    for k,d,a,b in cols:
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
        if first:c[0]=-1
        lp.addCols(n,c,np.zeros(n),np.full(n,np.inf),len(ix),np.array(ptr),np.array(ix),np.array(val))
def initial():
    if len(sys.argv)>4:
        n,l,paths,_=json.load(open(sys.argv[4]))
        for k,d,a,b,z in paths:
            if z>=10**10:
                yield k,d,a,b
        return
    n,l,paths,_=json.load(open('base.json'))
    for k,d,a,b,z in paths:
        yield (k,d,a,b)
        if k>=110:
            for t in [-1,1]:
                if 0<=a+t<=k and 0<=a+t+b<=k+d:yield k,d,a+t,b
    for k in range(L,U):
        if k<110:
            for a in {max(0,k//10-1),k//11,k//5}:
                yield k,1,a,1
                if a:yield k,2,a,-1
            if k<30:yield k,7,max(0,k//8-1),1
        if k<110 or k>1100:continue
        for m in {N//k,N//k-1}:
            mid=(N-k*m)//2
            if m<=0:continue
            for b,d in [(1,1),(-1,2),(-(m//2*2+1),2)]:
                if k+d<=U and 0<=mid<=k and 0<=mid+b<=k+d:yield (k,d,mid,b)
def save(x):
    out=[]
    mass=[W]*N
    for (k,d,a,b),z in zip(rows,x[R:]):
        w=min(int(z*W),min(mass[k:k+d]))
        if w>0:
            out.append((k,d,a,b,w))
            for i in range(k,k+d):mass[i]-=w
    avail=sum(mass[L:])
    left=[int(max(z,0)*W) for z in x[1:H+1]]
    if sum(left)>avail:
        tot=sum(left)
        left=[w*avail//tot for w in left]
    json.dump([N,L,out,left],open(('extra' if len(sys.argv)>4 else 'ip')+str(it)+'.json','w'),separators=(',',':'))
lib=ctypes.CDLL('./precio.so')
arr=np.empty((2*N,4),dtype=np.int32)
start=time.monotonic()
submit(initial(),True)
for it in range(steps):
    lp.run()
    lp.setOptionValue('simplex_strategy',4)
    lp.setOptionValue('solver','ipm')
    lp.setOptionValue('output_flag',True)
    sol=lp.getSolution()
    print(it,len(rows),lp.modelStatusToString(lp.getModelStatus()),sol.col_value[0]-math.log(N/L),time.monotonic()-start,flush=True)
    save(sol.col_value)
    dual=-np.array(sol.row_dual)*N
    f=np.cumsum(np.r_[0.,dual[:H],dual[:H][::-1]])
    g=np.cumsum(np.r_[np.zeros(L+1),dual[H:-1]])
    count=lib.price(N,L,U,*[ctypes.c_void_p(a.ctypes.data) for a in (f,g,arr)],2 if len(sys.argv)>5 else 1)
    if count==0 and it>=steps//2:break
    if it+1<steps:submit(arr[:count].tolist())
