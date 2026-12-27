"""Small exact checks for the block transfer and triangular square notes.

Uses only the Python standard library. The spectral checks use matrices
with integer entries. All trace comparisons are done before rounding.
"""
from itertools import product, permutations
from collections import Counter
from fractions import Fraction
from random import Random


def cross_matrix(table, mask, signs=None):
    n = len(table)
    out = [[0] * (n*n) for _ in range(n*n)]
    for x, y in product(range(n),repeat=2):
        if not (mask >> (x*n+y)) & 1:
            continue
        for xp, yp in product(range(n), repeat=2):
            if (mask >> (xp*n+yp)) & 1 and table[x][y] == table[xp][yp]:
                sign = 1 if signs is None else signs[x][y]*signs[xp][yp]
                out[x*n+yp][xp*n+y] += sign
    return out


def sixth(matrix):
    # For symmetric integer M the trace of M^6 equals ||M^3||_F^2.
    size = len(matrix)
    assert all(matrix[i][j]==matrix[j][i] for i,j in product(range(size), repeat=2))
    nbrs = [[(j,w) for j,w in enumerate(row) if w] for row in matrix]
    ans = 0
    for i in range(size):
        row = Counter()
        for j,w in nbrs[i]:
            for k,v in nbrs[j]:
                for t,r in nbrs[k]:
                    row[t] += w*v*r
        ans += sum(u*u for u in row.values())
    return ans


def full_trace(table):
    m = len(table)
    return Fraction(sixth(cross_matrix(table,(1<<(m*m))-1)), m**6)


def extend(tab, bits):
    n = len(tab)
    lifted = [[2*tab[i//2][j//2]+((i^j^bits[i//2][j//2])&1)
               for j in range(2*n)] for i in range(2*n)]
    for line in list(lifted)+list(zip(*lifted)):
        assert sorted(line) == list(range(2*n))
    return lifted


def verify_lifts():
    rng = Random(810)
    tab = [[0]]
    for m in (1,2,4,8):
        trace = full_trace(tab)
        total = 0
        count = (2**(m*m) if m<4 else 20 if m==4 else 4)
        for t in range(count):
            bits = [[t>>(i*m+j)&1 if m<4 else rng.randrange(2)
                      for j in range(m)] for i in range(m)]
            lift = extend(tab,bits)
            signs = [[1-2*q for q in row] for row in bits]
            trace_block = Fraction(sixth(cross_matrix(tab,(1<<(m*m))-1,signs)),m**6)
            new_trace = full_trace(lift)
            assert trace+trace_block == new_trace
            mask = rng.getrandbits(4*m*m)
            assert Fraction(sixth(cross_matrix(lift,mask)),(2*m)**6) <= new_trace
            total += trace_block
        print("base",m,"lifts",count,"base trace",trace,"mean increment",total/count)
        tab = lift
    for n in (1,2,4,8):
        addition = [[i^j for j in range(n)] for i in range(n)]
        assert full_trace(addition)==n
    print("binary group full traces",1,2,4,8)


def neighbours(matrix):
    return [sum((1<<v) for v,c in enumerate(row) if c) for row in matrix]


def shadow(mask, nbrs):
    return sum((1<<x) for x,row in enumerate(nbrs) if row & mask)


def direct(table, occupied, other, loops):
    n = len(table)
    result = 0
    for x,y,xp,yp in product(range(n),repeat=4):
        if not loops and x==xp and y==yp:
            continue
        if not (occupied>>(x*n+y))&1 or not (occupied>>(xp*n+yp))&1:
            continue
        if table[x][y] == table[xp][yp] and (other>>(x*n+yp))&1:
            result |= 1<<(xp*n+y)
    return result


def verify_transfers():
    for n in (2,3):
        table = [[(i+j)%n for j in range(n)] for i in range(n)]
        counts = Counter()
        for d in range(1<<(n*n)):
            offdiag = direct(table,d,d,False)
            if d & offdiag:
                continue
            nbrs = neighbours(cross_matrix(table,d))
            assert shadow(d,nbrs)==(d|offdiag)
            counts['valid'] += 1
            for u in range(1<<(n*n)):
                v = ((1<<(n*n))-1)^shadow(u,nbrs)
                assert direct(table,d,u,True) & v == 0
                assert not d & u & v
                a = d&u
                assert not direct(table,a,a,False) & (v|a)
                counts['tested'] += 1
                if u&d == d:
                    assert not (v&d or v&offdiag)
                    counts['complete'] += 1
                # Check the averaging inequality in 2-by-2 subrectangles.
                # Here the trial enhancement is an arbitrary superset of d.
                h = d | (u ^ v)
                for k in range(n-1):
                    block = 3<<(k*(n+1)) | 3<<(k*(n+1)+n)
                    assert ((h&block).bit_count() >= (v&block).bit_count()
                            + (a&block).bit_count() - (v&~h&block).bit_count())
        print("level",n,dict(counts))


if __name__ == "__main__":
    verify_lifts()
    verify_transfers()
