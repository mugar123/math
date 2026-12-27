"""Generate Rosen's greedy sequence with integer pair counts, up to cutoff."""
import sys
import numpy as np
def rosen(N):
    R=np.zeros(N+1,dtype=np.int64)
    A=np.empty(2*int(np.sqrt(N))+4,dtype=np.int64)
    A[0]=0
    j=1; total=0
    while j<len(A):
        end=min(total+1,N)
        total+=int(R[last+1:end+1].sum()) if j>1 else 0
        while total>=end and end<N:
            nxt=min(total+1,N)
            total+=int(R[end+1:nxt+1].sum());end=nxt
        if total>=end:break
        assert total==end-1
        A[j]=last=end
        ii=np.searchsorted(A[:j+1],N-last,side='right')
        R[last+A[:ii]]+=1
        total+=1;j+=1
    assert j<len(A)
    return A[:j],np.cumsum(R)-np.arange(N+1)
if __name__=='__main__':
    A,E=rosen(int(sys.argv[1]) if len(sys.argv)>1 else 1000000)
    print(A[:65]); print(np.diff(A)[:120]);print(E[:100])
    for n in [10**i for i in range(2,10) if 10**i<len(E)]:
        k=int(np.searchsorted(A,n,side='right'));m=np.diff(A[:k])
        print(n,k-1,max(m),max(E[:n+1]),np.average(E[:n+1]),np.sum(m<=2),np.sum(m<=10),np.median(m))
