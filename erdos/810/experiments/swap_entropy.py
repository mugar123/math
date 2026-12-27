"""Finite checks for swap-entropy.md and signed-rotations.md. Standard library only."""
import itertools as it
import math
from fractions import Fraction
from random import Random


def swap_indices(p):
    n = len(p)
    inv = [p.index(y) for y in range(n)]
    return tuple(n * inv[y] + p[x] for x in range(n) for y in range(n))


def energy_checks():
    # Compare complete enumeration of words to the mean operator.
    # Scores are integers representing fixed multiples of 1/7.
    rng = Random(810)
    counts = [0, 0]
    for n in (2, 3, 4):
        for trial in range(8):
            f = [rng.randrange(-7, 8) for _ in range(n*n)]
            ps = [rng.sample(range(n), n) for _ in range(3)]
            swaps = [swap_indices(p) for p in ps]
            for p, r in zip(ps, swaps):
                assert all(r[r[u]] == u for u in range(n*n))
                assert [u for u in range(n*n) if r[u] == u] == [n*x+p[x] for x in range(n)]
            one = sum((f[u] + f[r[u]])**2 for u in range(n*n) for r in swaps)
            l1 = sum(abs(f[u] + f[r[u]]) for u in range(n*n) for r in swaps)
            vec = f[:]
            for ell in range(1, 7):
                vec = [sum(vec[r[u]] for r in swaps) for u in range(n*n)]
                actual_l1, actual_l2 = 0, 0
                for word in it.product(swaps, repeat=ell):
                    image = list(range(n*n))
                    for r in word:
                        image = [r[u] for u in image]
                    d = [f[i]-(-1)**ell*f[u] for i,u in enumerate(image)]
                    actual_l1 += sum(abs(b) for b in d)
                    actual_l2 += sum(b**2 for b in d)
                    counts[0] += 1
                assert actual_l2 == 2*sum(u*(3**ell*u-(-1)**ell*v) for u,v in zip(f,vec))
                assert actual_l2 <= ell * 3**(ell-1) * one
                assert actual_l1 <= ell * 3**(ell-1) * l1
                counts[1] += 1
    print("word products", counts[0], "energy comparisons", counts[1])


def signature_check():
    # Midpoints of 14 equal subintervals of [-1,1] integrate the tests
    # exactly for scores in {j/7 : -7 <= j <= 7}.
    rng = Random(810)
    checked = 0
    for n in range(2, 9):
        for trial in range(5):
            f = [[rng.randrange(-7,8) for _ in range(n)] for _ in range(n)]
            u,v = (rng.sample(range(n),n) for _ in range(2))
            error = sum(abs(f[u[x]][v[y]]-f[x][y]) for x,y in it.product(range(n),repeat=2))
            wrong_rows = wrong_columns = 0
            for b,t in it.product(range(n),range(-7,7)):
                wrong_rows += sum((f[u[x]][b]>t) != (f[x][v.index(b)]>t) for x in range(n))
                wrong_columns += sum((f[b][v[y]]>t) != (f[u.index(b)][y]>t) for y in range(n))
                checked += 2*n
            assert wrong_rows == wrong_columns == error
    print("threshold comparisons", checked)


def rotation_checks():
    for q in (3, 5, 7, 11, 13):
        lines = list(it.product(range(q),repeat=2))
        matchings = 0
        for t,s in lines:
            fixed_pairs = set()
            for a,b in lines:
                c,d = (t-a)%q, (s-b)%q
                assert ((a+c)%q, (b+d)%q) == (t,s)
                fixed = []
                for x in range(q):
                    v = (a*x+b)%q
                    w = (x*x+t*x+s-v)%q
                    assert w == (x*x+c*x+d)%q
                    if v == w:
                        fixed.append((x,v))
                assert len(fixed) <= 2
                if len(fixed) == 2:
                    assert tuple(fixed) not in fixed_pairs
                    fixed_pairs.add(tuple(fixed))
            assert len(fixed_pairs) == math.comb(q,2)
            matchings += 1
        print("plane q",q,"maps",matchings,"two-point matches per map",len(fixed_pairs))


def bit(word, i):
    return word >> i & 1


def lifted_checks():
    for n in (2, 4, 6):
        k = 1 << n
        n_big = n*k
        def slot(x,y):
            if x == n-1 or y == n-1:
                return min(x,y)
            return ((x+y)*(n//2))%(n-1)
        def score(row,col):
            x,s = divmod(row,k)
            y,t = divmod(col,k)
            return 1 if bit(s,y)==bit(t,x) else -1
        all_edges = set()
        bad = pairs = 0
        for i,v in it.product(range(n),range(k//2)):
            p = [(x+i)%n for x in range(n)]
            mapping = []
            for x,s in it.product(range(n),range(k)):
                t = 0
                for xp in range(n):
                    d = 0 if x == xp else (x>xp)^bit(v,slot(x,xp))
                    t |= (bit(s,p[xp])^d)<<xp
                mapping.append(p[x]*k+t)
            assert len(set(mapping)) == n_big
            for r,c in enumerate(mapping):
                assert (r,c) not in all_edges
                all_edges.add((r,c))
                assert score(r,c)==1
            if n <= 4 or (i,v) in ((0,0),(1,3)):
                for r,rp in it.product(range(n_big), repeat=2):
                    a,b = score(r,mapping[rp]), score(rp,mapping[r])
                    assert (a*b==1) == (r//k==rp//k)
                    if r//k==rp//k:
                        x = r//k
                        assert (a==b==1) == (bit(r%k,p[x])==bit(rp%k,p[x]))
                    bad += abs(a+b)
                    pairs += 1
        assert len(all_edges) == n_big**2//2
        assert Fraction(bad,pairs) == Fraction(2,n)
        print("lift base",n,"size",n_big,"marked",len(all_edges),"cross pairs",pairs,"error",Fraction(bad,pairs))


if __name__ == "__main__":
    energy_checks()
    signature_check()
    rotation_checks()
    lifted_checks()
