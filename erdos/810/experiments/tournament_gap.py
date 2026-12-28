"""Finite checks for the spectral and cycle argument. Run from the project root.
python3 -B experiments/tournament_gap.py
Requires NumPy via tournament_cycles. All inequalities in forms() are exact.
"""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
import numpy as np
from tournament_cycles import chord_layouts, cross
from tournament_spectrum import data


def forms():
    rng = Random(810128043)
    n = 0
    for _ in range(12000):
        x, y = sorted([F(rng.randrange(200), rng.randrange(1, 21)) for _ in range(2)])
        u, v = [F(rng.randrange(-300, 301), rng.randrange(1, 21)) for _ in range(2)]
        a, b = x*u, y*v
        g = lambda z: z*z / (2*(1+z))
        t = (a+b)*(a/(1+x)+b/(1+y))
        l = t - (g(x)-g(y))*(u*u-v*v)
        assert l == ((x+y)*(x/(1+x)+y/(1+y))*(u+v)**2
                     +(x-y)*(x/(1+x)-y/(1+y))*(u-v)**2)/4
        assert l >= (a+b)**2/(2*(1+y)**2)
        if x < y:
            m = (x+y)/2
            assert (v*v-u*u)*(y*y-x*x) <= (a+b)**2
            assert 2*(g(m)-g(x))*(u*u-v*v) >= -(a+b)**2/m
            n += 1
    print("rational form tests", 12000, "boundary tests", n)


def orbits():
    # Build all diagrams with exactly two unshared positions per side and
    # check closure by the two actual generators, without a lag formula.
    for k in range(2, 9):
        n = 2*k
        sharp = exceptional = 0
        for chords in chord_layouts(k):
            if len(chords) != k-2:
                continue
            if any(cross(e, f) and any((x-y) % n in [1, n-1] for x, y in product(e, f))
                   for e, f in combinations(chords, 2)):
                exceptional += 1
                continue
            sharp += 1
            hit = {(i,(i+j) % n) for i in range(n) for j in [1, 2, n-1, n-2]}
            for e, f in product(chords, repeat=2):
                if e == f or cross(e, f):
                    for i, j in product([e[0], e[0]+1], [f[1], (f[1]+1) % n]):
                        hit.add((i, j))
                        hit.add((j, i))
            queue = sorted(hit)
            while queue:
                i, j = queue.pop()
                for z in range(2):
                    a, b = [(p+(1 if p % 2 == z else -1)) % n for p in (i, j)]
                    if (a,b) not in hit:
                        queue.append((a,b))
                        hit.add((a,b))
            assert hit == {(i,j) for i,j in product(range(n),repeat=2) if i != j}
        print("cycle", n, "all off-diagonal entries forced", sharp, "exceptional", exceptional)


def spectral(name, h, rounds):
    h = np.array(h, dtype=int)
    r, n = h.shape
    d = max(n, r)
    h = np.pad(h, ((0,d-r), (0,d-n)))
    u, s, vt = np.linalg.svd(h)
    tests = 0
    for m in [0.2, 1, 1.6, 2, 3, 5]:
        low = s <= m
        proj = u[:, ~low] @ u[:, ~low].T
        q = vt[~low].T @ vt[~low]
        f = low/(s+1)
        g = s*s / (2*(s+1))
        boundary = internal = discrepancy = pairing = 0.
        for y in rounds:
            w = np.zeros((d,d))
            w[y, np.arange(r)] = 1
            j = u.T @ np.diag((h@w).diagonal()) @ u
            b = vt @ w @ u
            a = s[:,None]*b
            assert np.max(abs(a+a.T-2*j)) < 1e-8
            pairing += ((a+a.T)*(f[:,None]*a+f[None,:]*a.T)).sum()
            gap = (g[:,None]-g[None,:])*(b*b-b.T*b.T)
            internal += gap[low][:,low].sum()
            boundary += 2*((m*m/(2*(1+m))-g[low,None])
                           *(b*b-b.T*b.T)[low][:,~low]).sum()
            discrepancy += 2*((g[low,None]-m*m/(2*(1+m)))
                              *(b*b-b.T*b.T)[low]).sum()
            cross_terms = (b*b+b.T*b.T)[low][:,~low].sum()
            assert abs(np.linalg.norm(w@proj-q@w)**2-cross_terms) < 1e-8
            tests += 1
        assert abs(internal-boundary-discrepancy) < 1e-8
        assert abs(pairing/len(rounds) - 4/n*(s*s*f).sum()) < 1e-8
    print(name, "spectral tests", tests, "absolute errors < 1e-8")


if __name__ == "__main__":
    forms()
    orbits()
    for example in data():
        spectral(*example)

