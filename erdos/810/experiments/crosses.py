"""Independent finite tests for #810. A zero is a hole. Run from the project root.

python3 experiments/crosses.py
Uses integer arithmetic except for the final illustrative eigenvalue table.
"""
from itertools import combinations
import random
import numpy as np


def partial_latin(n):
    rows = [0] * n
    cols = [0] * n
    grid = [[0] * n for _ in range(n)]
    def visit(k):
        if k == n*n:
            yield tuple(tuple(r) for r in grid)
            return
        i,j = divmod(k,n)
        grid[i][j] = 0
        yield from visit(k+1)
        for z in range(n):
            bit = 1 << z
            if (rows[i] | cols[j]) & bit:
                continue
            rows[i] |= bit
            cols[j] |= bit
            grid[i][j] = z+1
            yield from visit(k+1)
            rows[i] ^= bit
            cols[j] ^= bit
    yield from visit(0)


def direct(grid):
    """Count repeated diagonal pairs in full rectangles, twice if both repeat."""
    n=len(grid)
    q=0
    for i,j in combinations(range(n),2):
        for x,y in combinations(range(n),2):
            a,b,c,d=grid[i][x],grid[i][y],grid[j][x],grid[j][y]
            if a and b and c and d:
                assert a!=b and a!=c and b!=d and c!=d
                q+=(a==d)+(b==c)
    return q


def algebra(grid):
    g = np.array(grid,dtype=np.int64)
    n = len(g)
    a = (g>0).astype(np.int64)
    t = (g[:,:,None] == np.arange(1,n+1)).astype(np.int64)
    assert np.all(t.sum(axis=0)<=1) and np.all(t.sum(axis=1)<=1)
    # P[i,j] is A_i^T A_j, a partial permutation of the symbols.
    p = t[:,None].swapaxes(-2,-1) @ t[None,:]
    paths4 = (p@p).sum(axis=(-2,-1))
    w = int(np.triu(paths4,1).sum())
    m = t.transpose(2,0,1)
    k = (m @ a.T @ m).sum(axis=0)
    q = int((a*k).sum())
    # Check the enhanced support identity row by row.
    psi = (t[:,None] @ t[None,:].swapaxes(-2,-1) @ t[:,None]).sum(axis=0)
    lhs = (psi*a[:,:,None])
    assert np.all(lhs >= t)
    assert int(lhs.sum()) == q
    assert q == int(a.sum())+2*w
    return w


def exhaustive():
    for n in (1,2,3):
        total=ok=best=0
        for g in partial_latin(n):
            total+=1
            w=direct(g)
            assert algebra(g)==w
            if not w:
                ok+=1
                best=max(best,sum(bool(x) for r in g for x in r))
        print('order,proper,rainbow,max edges',n,total,ok,best)


def random_tests(seed=817,rep=100):
    rng = random.Random(seed)
    for n in (4,5,7,9,13):
        for _ in range(rep):
            grid = [[0]*n for _ in range(n)]
            pairs=list((x,y) for x in range(n) for y in range(n))
            rng.shuffle(pairs)
            for x,y in pairs[:rng.randrange(n*n+1)]:
                options=sorted(set(range(1,n+1))-set(grid[x])-{r[y] for r in grid})
                if options:grid[x][y]=rng.choice(options)
            assert algebra(grid)==direct(grid)
    print('random exact tests,seed',5*rep,seed)


def operator(g):
    n=len(g)
    a=np.array(g)
    mat=np.zeros((n*n,n*n),dtype=np.int64)
    for z in range(1,n+1):
        supp=list(zip(*np.where(a==z)))
        for i,j in supp:
            for k,l in supp:
                mat[n*i+l,n*k+j]+=1
    assert np.all(mat==mat.T)
    f=(a>0).reshape(-1).astype(np.int64)
    assert int(f@mat@f)==int(f.sum())+2*direct(g)
    return mat,f


def examples():
    # c(x,y)=1+(x+y mod n), supported on y-x in S.
    print('Numerical eigenvalues only. n, S, density, bad diagonals, lambda_min/n, lambda_max/n, centered Rayleigh/n')
    for n,s in ((5,{0,1}), (7,{0,1,3}), (11,{0,1,3,4}), (13,{0,1,3,9}), (15,{0,1,3,4}), (17,{0,1,3,4,9}), (17,set(range(17)))):
        g=[[(x+y)%n+1 if (y-x)%n in s else 0 for y in range(n)] for x in range(n)]
        mat,f=operator(g)
        vals=np.linalg.eigvalsh(mat.astype(float))/n
        h=f-f.mean()
        rq=(h@mat@h)/(h@h*n) if np.any(h) else None
        print(n,sorted(s),f.mean(),direct(g),round(vals[0],8),round(vals[-1],8),None if rq is None else round(rq,8))


if __name__=='__main__':
    exhaustive()
    random_tests()
    examples()
