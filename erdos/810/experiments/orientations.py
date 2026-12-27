"""Finite tests of notes/orientations.md. Run from the project root.

python3 -B experiments/orientations.py
The number of vertices is small so each subset is stored as a bit mask.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from crosses import partial_latin, direct

def forward(grid, m):
    r, s = len(grid), len(grid[0])
    rounds = [[0 for _ in range(r)] for _ in range(m+s)]
    for y in range(s):
        block = sum(1<<i for i in range(r) if grid[i][y])
        for i in range(r):
            t = grid[i][y]-1 if grid[i][y] else m+y
            rounds[t][i] = block
    return rounds

def pairs(row):
    return sum(bool(row[i]>>j&1 and row[j]>>i&1)
               for i,j in combinations(range(len(row)), 2))

def distribution(rounds):
    marginals = [Counter(row) for row in zip(*rounds)]
    assert all(c == marginals[0] for c in marginals)
    return {s: Fraction(k,len(rounds)) for s,k in marginals[0].items()}

def check_atoms(dist, r):
    assert sum(dist.values())==1
    for s in range(1,1<<r):
        assert s.bit_count()*sum(p for t,p in dist.items() if s&t==s)<=1

def backward(sequence, columns):
    grid=[]
    for i, blockseq in enumerate(zip(*sequence)):
        row=[next((j+1 for j,t in enumerate(blockseq) if s==t and t>>i&1),0)
             for s in columns]
        grid.append(row)
    for row in grid+list(zip(*grid)):
        assert sum(bool(x) for x in row)==len(set(row)-{0})
    for a,b in combinations(grid,2):
        for j,k in combinations(range(len(a)),2):
            if a[j] and b[k] and a[k] and b[j]:
                assert a[j]!=b[k] and a[k]!=b[j]
    return sum(bool(a) for row in grid for a in row)

def backtest(rounds, trials):
    assert all(pairs(row)==0 for row in rounds)
    dist=distribution(rounds)
    check_atoms(dist,len(rounds[0]))
    cols = list(set(dist)-{0})
    exact = sum(s.bit_count()*(1-(1-p)**trials) for s,p in dist.items())
    total = sum(backward(seq,cols) for seq in product(rounds, repeat=trials))
    assert exact==Fraction(total,len(rounds)**trials)
    print("vertices rounds trials sequences expected",len(rounds[0]),
          len(rounds),trials,len(rounds)**trials,exact)

def tournaments(r):
    # Fair orientations on each unordered pair and fair independent loops.
    for bits in product(range(2),repeat=r*(r+1)//2):
        row=[bits[i]<<i for i in range(r)]
        for t,(i,j) in enumerate(combinations(range(r),2),r):
            if bits[t]: row[i]|=1<<j
            else: row[j]|=1<<i
        yield row

if __name__=="__main__":
    for r in (1,2,3):
        count=valid=0
        for grid in partial_latin(r):
            count+=1
            rounds=forward(grid,r)
            dist=distribution(rounds)
            assert sum(s.bit_count()*p for s,p in dist.items())==Fraction(
                sum(bool(z) for row in grid for z in row),2*r)
            assert sum(pairs(row) for row in rounds)==direct(grid)
            if not direct(grid):
                valid+=1
                check_atoms(dist,r)
        print("vertices tables valid",r,count,valid)
    backtest(forward(((1,2,0),(0,1,2),(2,0,1)),2),3)
    backtest(forward(tuple(tuple((y-2*x)%7+1 if (y-x)%7 in {0,1,2,4}
                                 else 0 for y in range(7)) for x in range(7)),7),3)
    backtest(list(tournaments(3)),2)
    for r in (2,3,4):
        rounds=list(tournaments(r))
        dist=distribution(rounds)
        assert len(dist)==2**r and set(dist.values())=={Fraction(1,2**r)}
        assert all(not pairs(g) for g in rounds)
        print("unrestricted example vertices rounds support",r,len(rounds),len(dist))
