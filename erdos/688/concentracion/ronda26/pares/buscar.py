"""B-222. Exploración opcional, conjeturar perfiles. No alimenta al verificador."""
from pathlib import Path
import math,sys,json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import hstack,vstack,csr_matrix,eye
import time, importlib.util
def load_rows():
    f=Path(__file__).resolve().parents[3]/'concentracion/ronda15/busqueda/mixta.py'
    module=importlib.util.spec_from_file_location('mixta',f)
    obj=importlib.util.module_from_spec(module)
    module.loader.exec_module(obj)
    return obj.rows

def opt(grid,M,B,fineness,base,eps,loops=130,xi=0,lo=.5,hi=1,hmax=3,price=1):
    N=len(grid)
    m=np.arange(2,M+1)
    counts=np.ceil(fineness/m**1.5).astype(int)
    weights=np.repeat(1/(m*(m-1)*counts),counts)
    t=np.concatenate([1/d+(np.arange(c)+0.500026)/(d*(d-1)*c) for d,c in zip(m,counts)])
    K=len(t)
    print(N,M,B,len(t),flush=True)
    s=time.time()
    R=load_rows()(grid,t)
    A=np.zeros(N);A[:-1]=np.diff(grid);A[1:]+=np.diff(grid)
    if abs(sum(A)-1)>=1e-10: raise ValueError("masa total")
    R=(R-(1/t)[:,None,None]*A[None,None,:])*weights[:,None,None]
    print('bases', time.time()-s,flush=True)
    group=np.unique(np.round(np.linspace(0,len(t),B+1)).astype(int))
    idx=group[:-1]
    bp=-xi*A;bp[0]+=1/(2*(M-1))
    slope=np.diff(np.eye(N),axis=0)/np.diff(grid)[:,None]
    Tv=np.diff(np.vstack([np.zeros((1,N)),slope,np.zeros((1,N))]),axis=0)
    B0=csr_matrix(np.vstack([Tv,-Tv]))
    B1=csr_matrix((2*N,B))
    B2=-vstack([eye(N),eye(N)])
    T=hstack([B0,B1,B2])
    f=np.r_[bp,np.ones(B),np.ones(N)/(8*M*M)]
    x=(t>lo)&(t<=hi)
    single=(np.eye(N)[None,:,:]-1/t[x,None,None]*A[None,None,:])*weights[x,None,None]
    def grad(w):
        scores=R@w
        z=np.argmax(scores,axis=1)
        vals=R[np.arange(len(t)),z,:]
        new=single[:,np.argmax(w),:]
        sub=np.where(new@w>vals[x]@w-price*weights[x])[0]
        penalty=np.zeros_like(t);penalty[x]=price*weights[x]
        ix=np.where(x)[0][sub]
        vals[ix]=new[sub]
        penalty[ix]=0
        cuts=np.add.reduceat(vals,idx,axis=0)
        costs=np.add.reduceat(penalty,idx)
        return w@bp+np.sum(cuts@w-costs)+np.sum(abs(Tv@w))/(8*M*M),cuts,costs
    w0=np.interp(grid,[0,.0015,.031,.045,.18,.384,.45,.5],[.13,.19,.413,.556,1,1,1,.92])
    best,ci,cc=grad(w0)
    ww=w0.copy()
    hist=[T]
    rhs=[np.zeros(2*N)]
    for w in [w0]+[np.eye(N)[i]*hmax for i in range(N)]:
        _,cuts,costs=grad(w)
        hist.append(hstack([csr_matrix(cuts),-eye(B),csr_matrix((B,N))]))
        rhs.append(costs)
    for j in range(loops):
        U=vstack(hist,format='csr')
        r=linprog(f,U,np.concatenate(rhs),bounds=[(0,hmax)]*N+[(None,None)]*B+[(0,None)]*N,method='highs',options={'dual_feasibility_tolerance':1e-9, 'primal_feasibility_tolerance':1e-9})
        if not r.success:
            print(r.message);break
        w=r.x[:N]
        val,ci,cc=grad(w)
        if val<best:
            ww=w.copy();best=val
            base.write_text(json.dumps(list(zip(grid.tolist(),ww.tolist())))+'\n')
        if j%5==0:print(j,round(time.time()-s,1),best,r.fun,val,max(w),flush=True)
        if best<r.fun+eps: break
        indices=np.flatnonzero(ci@w-r.x[N:N+B]-cc>1e-10)
        if not len(indices):break
        hist.append(hstack([csr_matrix(ci[indices,:]),-eye(B,format='csr')[indices,:],csr_matrix((len(indices),N))]))
        rhs.append(cc[indices])
    print("RESULT",best,max(ww),np.dot(A,ww),flush=True)
if __name__=="__main__":
    path=Path(sys.argv[1])
    grid=np.array(json.loads(Path(sys.argv[2]).read_text()))
    m,b,f,xi,lo,hi,hmax,price=map(float,sys.argv[3:])
    opt(grid,int(m),int(b),int(f),path,1e-8,130,xi,lo,hi,hmax,price)
