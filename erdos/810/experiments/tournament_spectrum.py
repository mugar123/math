"""Check the duplicate graph exactly and the singular value calculation numerically.

Usage: python3 -B experiments/tournament_spectrum.py
Requires NumPy. No SAT solver is used.
"""
from pathlib import Path
from itertools import combinations, product
from collections import defaultdict
import json
import numpy as np


def data():
    source = Path(__file__).resolve().parents[1] / "outputs/tournament6.json"
    raw = json.loads(source.read_text())
    w = raw["rounds"]
    words = sorted(g[0] for g in w)
    for r in range(3, 7):
        h = [[2 * ((y >> i) & 1)-1 for y in words] for i in range(r)]
        choices = [[words.index(g[i]) for i in range(r)] for g in w]
        yield f"witness-{r}", h, choices
    # A second balanced law from an independent uniform orientation of a
    # three-vertex tournament with a common independent bit on the loops.
    for r in [3]:
        h = np.array(list(product([-1, 1], repeat=r)), dtype=int).T
        choices = []
        for bits in product([0, 1], repeat=1+r*(r-1)//2):
            rows = [bits[0] << (r-1-i) for i in range(r)]
            for (i,j), b in zip(combinations(range(r), 2), bits[1:]):
                rows[i] |= b << (r-1-j)
                rows[j] |= (1-b) << (r-1-i)
            choices.append(rows)
        yield "all-3", h, choices


def check(name, h, choices):
    h = np.array(h, dtype=int)
    r,n = h.shape
    samples = np.eye(n, dtype=int)[choices].transpose(0,2,1)
    count = len(samples)
    assert np.all(n*samples.sum(axis=0) == count)
    pairs = defaultdict(list)
    for t,(m,ys) in enumerate(zip(samples, choices)):
        a = h @ m
        assert np.array_equal(a+a.T, 2*np.diag(a.diagonal()))
        assert max(m.sum(axis=1)) <= 2
        for i,j in combinations(range(r),2):
            if ys[i] == ys[j]:
                y = ys[i]
                assert set(ys).intersection(np.nonzero(h[i] != h[j])[0]) == {y}
                pairs[i,j].append((t, y))
    selected = defaultdict(set)
    edge_set = set()
    for pair, events in pairs.items():
        seen = set()
        for t,y in events:
            if y not in seen:
                assert (t,y) not in edge_set
                seen.add(y)
                selected[pair].add((t,y))
                edge_set.add((t,y))
    for matching in selected.values():
        for (t,y),(u,z) in combinations(matching,2):
            assert t != u and y != z
            assert (t,z) not in edge_set and (u,y) not in edge_set
    assert np.array_equal(n*sum(m@m.T for m in samples),count*r*np.eye(n,dtype=int))
    e = sum(m.T@m for m in samples)-count*np.eye(r,dtype=int)
    assert (e**2).sum() == 2*sum(len(xs)**2 for xs in pairs.values())
    u,s,vt = np.linalg.svd(h,full_matrices=True)
    err = 0.0
    tests = [0.5, 1.0, 1.75, 2.25, 3.0, 4.0, 5.0]
    for threshold in tests:
        k = int((s > threshold).sum())
        l = (u[:,:k] * s[:k]) @ vt[:k,:]
        normgap, diagtest = 0., 0.
        for m in samples:
            b = vt @ m @ u
            z12 = np.linalg.norm(b[:k,k:])
            z21 = np.linalg.norm(b[k:,:k])
            assert z12 <= z21 + 2*np.sqrt(k)/threshold + 1e-10
            normgap += z12**2 - z21**2
            f = l @ m
            f = (f+f.T)/2
            assert np.linalg.matrix_rank(f, tol=1e-8) <= 2*k
            assert np.linalg.norm(f,ord=2) <= 1+np.sqrt(2)*threshold+1e-10
            diagtest += (h @ m).diagonal() @ f.diagonal()
        expect = (r/n-1)*k-np.trace(u[:,:k].T@e@u[:,:k])/count
        err = max(err, abs(normgap/count-expect),abs(diagtest/count-(l*l).sum()/n))
    assert err < 1e-9
    print(name, "orders", r,n, "rounds",count, "duplicate labels",len(selected),
          "kept",len(edge_set), "max residual < 1e-9")

if __name__ == "__main__":
    for row in data():
        check(*row)
