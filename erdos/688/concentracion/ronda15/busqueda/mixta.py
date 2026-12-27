"""B-106. Adaptive search for nonconcave polygonal weights."""
from pathlib import Path
import math,numpy as np,sys,json
from scipy.optimize import linprog
from scipy.sparse import hstack,vstack,csr_matrix,eye
import time
def rows(grid,t):
    # All extensions on the phase of a knot. Count half-open subintervals.
    J=len(grid)
    x=np.r_[grid,1-grid[-2::-1]]
    rows=np.zeros((len(t),J,J))
    for j,u in enumerate(grid):
        q=rows[:,j,:]
        for i in range(len(x)-1):
            a,b=x[i],x[i+1]
            m=np.ceil((a-u)/t-1e-10)
            r=np.ceil((b-u)/t-1e-10)-1
            if i==len(x)-2:r=np.floor((b-u)/t+1e-10)
            n=r+1-m
            v=n*((u-a)+t*((m+r)/2))/(b-a)
            q[:,min(i,len(x)-1-i)]+=n-v
            q[:,min(i+1,len(x)-2-i)]+=v
    return rows

def opt(grid,M,B,fineness,base,eps,loops=130):
    N=len(grid)
    # quasi logarithmic quadrature in m 
    m=np.arange(2,M+1)
    counts=np.ceil(fineness/m**1.5).astype(int)
    weights=np.repeat(1/(m*(m-1)*counts),counts)
    t=np.concatenate([1/d+(np.arange(c)+0.500026)/(d*(d-1)*c) for d,c in zip(m,counts)])
    K=len(t)
    print(N,M,B,len(t),flush=True)
    s=time.time()
    R=rows(grid,t)
    A=np.zeros(N);A[:-1]=np.diff(grid);A[1:]+=np.diff(grid)
    assert abs(sum(A)-1)<1e-10
    R=(R-(1/t)[:,None,None]*A[None,None,:])*weights[:,None,None]
    print('bases', time.time()-s,flush=True)
    group=np.unique(np.round(np.linspace(0,len(t),B+1)).astype(int))
    idx=group[:-1]
    bp=np.zeros(N);bp[0]=1/(2*(M-1))
    # penalize total variation of the slope including end and symmetry terms
    slope=np.diff(np.eye(N),axis=0)/np.diff(grid)[:,None]
    Tv=np.diff(np.vstack([np.zeros((1,N)),slope,np.zeros((1,N))]),axis=0)
    B0=csr_matrix(np.vstack([Tv,-Tv]))
    B1=csr_matrix((2*N,B))
    B2=-vstack([eye(N),eye(N)])
    T=hstack([B0,B1,B2])
    f=np.r_[bp,np.ones(B),np.ones(N)/(8*M*M)]
    def grad(w):
        scores=R@w
        z=np.argmax(scores,axis=1)
        vals=R[np.arange(len(t)),z,:]
        cuts=np.add.reduceat(vals,idx,axis=0)
        return w@bp+np.sum(cuts@w)+np.sum(abs(Tv@w))/(8*M*M),cuts
    w0=np.interp(grid,[0,.0015,.031,.045,.329,.384,.49,.5],[.067,.133,.255,.355,1.37,1.433,1.433,1.426])
    w0/=A@w0
    best,ci=grad(w0)
    hist=[T]
    for w in [w0]+[np.eye(N)[i] for i in range(N)]:
        _,cuts=grad(w)
        hist.append(hstack([csr_matrix(cuts),-eye(B),csr_matrix((B,N))]))
    for j in range(loops):
        U=vstack(hist,format='csr')
        r=linprog(f,U,np.zeros(U.shape[0]),[np.r_[A,np.zeros(B+N)]],[1],bounds=[(0,3)]*N+[(None,None)]*B+[(0,None)]*N,method='highs',options={'dual_feasibility_tolerance':1e-9, 'primal_feasibility_tolerance':1e-9})
        if not r.success:
            print(r.message);break
        w=r.x[:N]
        val,ci=grad(w)
        if val<best:
            ww=w.copy();best=val
            base.write_text(json.dumps(list(zip(grid.tolist(),ww.tolist())))+'\n')
        if j%5==0:print(j,round(time.time()-s,1),best,r.fun,val,flush=True)
        if best<r.fun+eps: break
        indices=np.flatnonzero(ci@w-r.x[N:N+B]>1e-10)
        if not len(indices):break
        hist.append(hstack([csr_matrix(ci[indices,:]),-eye(B,format='csr')[indices,:],csr_matrix((len(indices),N))]))
    print(best,ww.tolist(),flush=True)

if __name__=="__main__":
    f=Path(__file__).parent
    cut=int(sys.argv[1])
    grid=[0,.0015,.005,.01,.018,.024,.029,.035,.045,.05,.06,.115,.165,.22,.275,.315,.329,.34,.355,.375,.385,.40,.425,.445,.465,.48,.487,.491,.495,.5]
    if cut==1:grid=[0,.0015,.01,.029,.045,.33,.384,.44,.47,.49,.5]
    if cut==3:grid=np.arange(51)/100
    if cut==4:grid=np.unique(np.r_[grid,np.arange(51)/100])
    if cut>=5:grid=json.loads((f/('grid'+str(cut)+'.json')).read_text())
    opt(np.array(grid),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),f/('sol'+str(cut)+'.json'),float(sys.argv[5]))

