"""Exact finite checks for the box decomposition, Python 3 and NumPy."""
from collections import Counter
from itertools import product
from random import Random
import numpy as np


rng = Random(81028113)
count = Counter()


def s4(A):
    G = A.T @ A
    return sum(x * x for x in G.flat)


def tr4(A, B, C, D):
    return int(np.trace(A @ B.T @ C @ D.T))


def checks(n):
    rows, cols, labels = (rng.sample(range(n), n) for _ in range(3))
    T = [[labels[(a + b) % n] if rng.randrange(5) else -1
          for b in cols] for a in rows]
    P = [np.array([[int(v == y) for v in r] for r in T], dtype=object)
         for y in range(n)]
    rect = Counter()
    for u, v, i, j in product(range(n), repeat=4):
        pattern = (T[u][i], T[v][i], T[v][j], T[u][j])
        if min(pattern) >= 0:
            rect[pattern] += 1
    omega = sum(c * c for c in rect.values())
    assert omega == s4(sum(np.kron(A, A) for A in P))
    count["octahedra"] += 1

    # W divided by w is a Householder reflection restricted to n columns.
    V = np.array([rng.choice([-2, -1, 1, 2]) for _ in range(2*n)], dtype=object)
    w = V @ V
    W = (w * np.eye(2*n, dtype=object) - 2*np.outer(V, V))[:, :n]
    assert np.array_equal(W.T @ W, w*w*np.eye(n, dtype=object))
    D = W[:n, :]
    # The actual row weights are h/4. The test matrix is D/w.
    h = np.array([rng.choice([0, -4, -2, -1, 1, 2, 4]) for _ in range(n)], dtype=object)
    Q = [sum(W[x, y] * h[y] * P[y] for y in range(n)) for x in range(2*n)]
    K = sum(np.kron(A, A) for A in Q)
    assert np.array_equal(K, w*w*sum(h[y]**2*np.kron(P[y], P[y]) for y in range(n)))
    assert sum(s4(A)**2 for A in Q) <= s4(K) <= w**8*max(abs(v) for v in h)**8*omega
    count["orthogonal sums"] += 1

    lhs = sum(s4(A) for A in Q[:n])
    rhs = sum(c*sum(D[x,a]*D[x,b]*D[x,e]*D[x,f] for x in range(n))
              *h[a]*h[b]*h[e]*h[f] for (a,b,e,f), c in rect.items())
    assert lhs == rhs
    count["rectangular expansions"] += 1

    bands = sorted({abs(k) for k in h if k})
    parts = {b: [y for y in range(n) if abs(h[y]) == b] for b in bands}
    R = {b: [sum(D[x, y]*h[y]*P[y] for y in parts[b])
             for x in range(n)] for b in bands}
    for l in product(bands, repeat=4):
        a,b,c,d = sorted(l)
        val = sum(abs(tr4(*(R[k][x] for k in l))) for x in range(n))
        # Eq. (8) with exact band amplitudes, factor 4 unnecessary.
        # E_x |tr| / (4wn)^4 <= ab/(cd) * p_c * p_d.
        assert val * c * d <= a*b*c*c*d*d*len(parts[c])*len(parts[d])*w**4*n**3
        count["mixed dyadic terms"] += 1


for n in range(2, 8):
    for _ in range(6):
        checks(n)
for name, value in count.items():
    print(name, value)
print("All integer equalities and inequalities passed.")
