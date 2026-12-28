"""Comprobación de la ley alternante. Requiere NumPy. Una sola hebra."""
import os
for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from itertools import product
from math import exp

q = 7
S = [0, 1, 3]
assert all(a == b == c for a, b, c in product(S, repeat=3) if (a+b-2*c) % q == 0)


def invertible(A):
    B = A.copy()
    for i in range(len(B)):
        pivots = np.flatnonzero(B[i:, i] % q)
        if not len(pivots):
            return False
        j = i + int(pivots[0])
        B[[i, j]] = B[[j, i]]
        B[i] = (B[i] * pow(int(B[i, i]), -1, q)) % q
        B[i+1:] = (B[i+1:] - B[i+1:, i:i+1] * B[i]) % q
    return True


def alternating(rng, d):
    while True:
        A = rng.integers(q, size=(d, d), dtype=np.int64)
        L = (A-A.T) % q
        if invertible(L):
            assert not np.any((L + L.T) % q)
            return L


def enumerate_conditions():
    """Imágenes de tres puntos afínmente independientes en dimensión cuatro."""
    # Los seis coeficientes determinan toda la matriz alternante.
    values = np.array(list(product(range(q), repeat=6)), dtype=np.int64)
    a, b, c, d, e, f = values.T
    ok = (a*f-b*e+c*d) % q != 0
    assert np.count_nonzero(ok) == q*q*(q-1)*(q**3-1)
    # u es el primer vector coordenado y x el segundo.
    table = np.bincount((-a[ok]) % q)
    assert table[0] * (q**3-1) == np.count_nonzero(ok)*(q*q-1)
    assert all(t * (q**3-1) == np.count_nonzero(ok)*q*q for t in table[1:])
    # Prescribir L e1, L e2 deja libre sólo f.
    pre = np.array([q**i for i in reversed(range(5))])
    assert np.bincount(values[ok, :5] @ pre).max() <= q
    print("d=4 invertible", np.count_nonzero(ok), "of", len(ok),
          "bilinear_counts", table.tolist())


def test_table(seed, d):
    rng = np.random.default_rng(seed)
    n = q**d
    coords = np.array(list(product(range(q), repeat=d)), dtype=np.int64)
    pre = np.array([q**i for i in reversed(range(d))])
    assert np.array_equal(coords @ pre, np.arange(n))
    occupied = np.zeros((n, n), dtype=bool)
    domains = []
    for _ in range(n):
        L = alternating(rng, d)
        v = rng.integers(q, size=d)
        t = rng.choice(S)
        x = np.flatnonzero((coords @ v) % q == t)
        y = ((coords[x] @ L.T + v) % q) @ pre
        keep = ~occupied[x, y]
        x, y = x[keep], y[keep]
        occupied[x, y] = True
        assert np.all(np.sum(coords[x] * coords[y], axis=1) % q == t)
        assert len(y) == len(np.unique(y))
        domains.append((x, y))
    p = (1 - exp(-1 / len(S))) * len(S) / q
    all_pairs = success = singles = 0
    for x, y in domains:
        crossed = occupied[x[:, None], y]
        all_pairs += len(x)**2
        success += int(np.count_nonzero(crossed & crossed.T))
        singles += int(np.count_nonzero(crossed))
    assert occupied.sum() == sum(len(x) for x, _ in domains)
    centered = (success - 2*p*singles + p*p*all_pairs) / n**3
    print(f"seed={seed} d={d} n={n} occupied={occupied.sum()} "
          f"pairs={all_pairs} successes={success} singles={singles}")
    print(f"density={occupied.mean():.9f} Lambda(A,A)={success/n**3:.9f} "
          f"Lambda(A-p,A-p)={centered:.9f}")


if __name__ == "__main__":
    print("NumPy", np.__version__)
    enumerate_conditions()
    for dim in [2, 4]:
        test_table(810, dim)
    s = len(S)
    alpha = 1 - exp(-1 / s)
    c = s / (2*q*q) * (1 - exp(-2/s))
    print(f"limits density={alpha*s/q:.9f} Lambda(A,A)={c*alpha**2/q:.9f} "
          f"Lambda(A-p,A-p)={c*alpha**2*(1/q-s*s/q**2):.9f}")
