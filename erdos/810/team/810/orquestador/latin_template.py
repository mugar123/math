"""Search full Latin squares L with L(i,D_j) disjoint L(j,D_i), |D_i|=2."""
import sys

def solve(n, cycles=None, budget=100000):
    if cycles is None:
        cycles=[n]
    assert sum(cycles)==n and min(cycles)>=2
    shift=[]
    for k in cycles:
        h=len(shift)
        shift.extend(h+(i+1)%k for i in range(k))
    dom=[(i,shift[i]) for i in range(n)]
    adj=[set() for _ in range(n*n)]
    for i in range(n):
        for j in range(n):
            v=i*n+j
            for k in range(n):
                adj[v].add(i*n+k); adj[v].add(k*n+j)
            adj[v].remove(v)
            if i!=j:
                for x in dom[j]:
                    for y in dom[i]:
                        adj[i*n+x].add(j*n+y)
    allcolors=(1<<n)-1
    avail=[allcolors]*(n*n)
    out=[-1]*(n*n)
    def step(v,code):
        out[v]=code.bit_length()-1
        old=[]
        for w in adj[v]:
            if avail[w]&code and out[w]==-1:
                old.append(w); avail[w]^=code
        return old
    for i in range(n): step(i,1<<i)
    visits=0
    def rec(k):
        nonlocal visits
        if k==n*n:return True
        visits+=1
        if visits>budget: raise TimeoutError
        v=min((i for i in range(n,n*n) if out[i]==-1), key=lambda x:avail[x].bit_count())
        a=avail[v]
        while a:
            b=a&-a;a-=b
            old=step(v,b)
            if rec(k+1):return True
            for w in old:avail[w]|=b
            out[v]=-1
        return False
    try: result=rec(n)
    except TimeoutError: result=None
    print(n,cycles,visits,result,flush=True)
    if result:
        M=[out[i*n:(i+1)*n] for i in range(n)]
        assert all(sorted(row)==list(range(n)) for row in M)
        assert all(sorted(row)==list(range(n)) for row in zip(*M))
        assert all(not {M[i][x] for x in dom[j]}&{M[j][y] for y in dom[i]} for i in range(n) for j in range(n) if i!=j)
        print(*M,sep='\n',flush=True)
        return M

if __name__=='__main__':
    for n in range(4,17):
        for c in [[n]]+([[2]*(n//2)] if n%2==0 else [[2]*(n//2-1)+[3]]):
            if solve(n,c):sys.exit()
