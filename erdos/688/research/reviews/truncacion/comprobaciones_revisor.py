"""Comprobaciones independientes del revisor para B-114 (R114).

No importa nada del paquete. Usa scipy (HiGHS) en coma flotante con
tolerancia 1e-7 para los programas lineales y enumeración/MILP para los
enteros. Uso: python3 -I comprobaciones_revisor.py [--self-test]
"""
import sys, random
from math import ceil
from itertools import combinations
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

TOL = 1e-7


def fail(*a):
    print("VIOLATION:", *a)
    sys.exit(10)


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p**.5) + 1))]


def hyper(H, P):
    Hs = set(H)
    E = [(x, p, x + p) for x in H for p in P if x + p in Hs]
    V = [("h", x) for x in H] + [("p", p) for p in P]
    idx = {v: i for i, v in enumerate(V)}
    A = np.zeros((len(V), len(E)))
    for j, (x, p, y) in enumerate(E):
        A[idx[("h", x)], j] = A[idx[("p", p)], j] = A[idx[("h", y)], j] = 1
    return E, V, A


def frac(A, cap=None):
    m = A.shape[1]
    if m == 0:
        return 0.0, np.zeros(0), np.zeros(A.shape[0])
    ub = 1.0 if cap is None else cap
    r = linprog(-np.ones(m), A_ub=A, b_ub=np.ones(A.shape[0]), bounds=[(0, ub)] * m, method="highs")
    assert r.status == 0
    return -r.fun, r.x, -r.ineqlin.marginals  # u_v >= 0


def integral(A):
    m = A.shape[1]
    if m == 0:
        return 0
    r = milp(-np.ones(m), constraints=LinearConstraint(A, -np.inf, 1), integrality=np.ones(m), bounds=Bounds(0, 1))
    return round(-r.fun)


def cover_I(H, P):
    # máximo de puntos cubiertos con una clase por primo: MILP directo sobre clases
    cls = []
    for pi, p in enumerate(P):
        for r in sorted({x % p for x in H}):
            cls.append((pi, frozenset(x for x in H if x % p == r)))
    return cover_lp(H, P, cls, True), cover_lp(H, P, cls, False)


def cover_lp(H, P, cls, integer):
    h, c = len(H), len(cls)
    if h == 0:
        return 0
    # variables: z_x (h), y_class (c); max sum z; z_x <= sum y; sum_p y <= 1; z<=1
    rows, lo, hi = [], [], []
    for i, x in enumerate(H):
        row = np.zeros(h + c); row[i] = 1
        for j, (_, S) in enumerate(cls):
            if x in S:
                row[h + j] = -1
        rows.append(row); lo.append(-np.inf); hi.append(0)
    for pi in range(len(P)):
        row = np.zeros(h + c)
        for j, (q, _) in enumerate(cls):
            if q == pi:
                row[h + j] = 1
        rows.append(row); lo.append(-np.inf); hi.append(1)
    obj = -np.r_[np.ones(h), np.zeros(c)]
    integ = np.r_[np.zeros(h), np.ones(c)] if integer else np.zeros(h + c)
    r = milp(obj, constraints=LinearConstraint(np.array(rows), lo, hi), integrality=integ,
             bounds=Bounds(0, 1))
    assert r.status == 0, r
    return -r.fun


def extraction(H, P, cap, mutate=False):
    E, V, A = hyper(H, P)
    W, w, _ = frac(A)
    T, q, u = frac(A, cap)
    if T >= W - TOL:
        return None
    d = (W - T) / W
    K = ceil(4 / d)
    price = {v: u[i] for i, v in enumerate(V)}
    c = [price[("h", x)] + price[("p", p)] + price[("h", y)] for x, p, y in E]
    # holgura complementaria: c_e < 1 => q_e = cap (con q óptimo del truncado)
    for j in range(len(E)):
        if c[j] < 1 - 1e-6 and abs(q[j] - cap) > 1e-6:
            fail("saturacion", H, P, E[j], c[j], q[j])
    cheap = [j for j in range(len(E)) if c[j] < 1 - d / 2]
    if sum(w[j] for j in cheap) < d * W / 2 - TOL:
        fail("masa barata", H, P)
    boxes = {}
    for j in cheap:
        x, p, y = E[j]
        key = (int(K * price[("h", x)] + 1e-12), int(K * price[("p", p)] + 1e-12))
        boxes.setdefault(key, []).append(j)
    best = max(boxes.values(), key=lambda B: sum(w[j] for j in B))
    M = []
    used = set()
    for j in best:
        if not used & set(E[j]):
            M.append(E[j]); used |= set(E[j])
    L = len(M)
    if L < d * W / (6 * K * K) - TOL:
        fail("caja", H, P)
    xs, ps, ys = [e[0] for e in M], [e[1] for e in M], [e[2] for e in M]
    cross = [(i, jj, k) for i in range(L) for jj in range(L) for k in range(L)
             if xs[i] + ps[jj] == ys[k] and not i == jj == k]
    for (i, jj, k) in cross:
        if len({i, jj, k}) != 3:
            fail("cruce con indices repetidos", M, (i, jj, k))
        cc = price[("h", xs[i])] + price[("p", ps[jj])] + price[("h", ys[k])]
        if cc >= 1 - 1e-9:
            fail("cruce no barato", cc)
    if (L + len(cross)) * cap > L + 1e-9:
        fail("inducido", L, len(cross), cap)
    # extracción determinista (greedy) para comprobar que el resultado no tiene cruces
    S = set(range(L))
    for (i, jj, k) in cross:
        if {i, jj, k} <= S:
            S.discard(i)
    if mutate:
        S = set(range(L))
    for (i, jj, k) in cross:
        if {i, jj, k} <= S:
            fail("familia con cruce", M, (i, jj, k))
    return L, len(cross), len(S)


def main():
    selftest = "--self-test" in sys.argv
    rng = random.Random(114)
    stats = dict(inst=0, branch=0, gap=0)
    # 1) identidad (1) en instancias aleatorias con pasos primos altos y enteros altos
    for trial in range(400):
        n = rng.randint(8, 40)
        steps = [p for p in primes_upto(n) if 2 * p > n] if trial % 2 else list(range(n // 2 + 1, n + 1))
        P = tuple(sorted(rng.sample(steps, rng.randint(1, len(steps)))))
        H = tuple(sorted(rng.sample(range(1, n + 1), rng.randint(1, n))))
        E, V, A = hyper(H, P)
        W, _, _ = frac(A)
        nu = integral(A)
        I, F = cover_I(H, P)
        h, m = len(H), len(P)
        if abs(I - min(h, m + nu)) > TOL:
            fail("I", H, P, I, nu)
        tgt = min(h, m + (nu if (selftest and trial == 0) else W))
        if abs(F - tgt) > 1e-6:
            fail("F", H, P, F, tgt)
        stats["inst"] += 1
        stats["gap"] += F - I > 1e-6
    # 1b) ejemplo de 81: (I,F,nu,W) y control negativo F con nu
    H81 = (20, 2, 81, 63, 7, 1, 80, 74, 23, 24, 25, 26, 29, 30)
    P81 = (41, 43, 47, 53, 59, 61, 67, 71, 73, 79)
    E, V, A = hyper(H81, P81)
    W, _, _ = frac(A); nu = integral(A); I, F = cover_I(H81, P81)
    if abs(F - min(len(H81), len(P81) + (nu if selftest else W))) > 1e-6:
        fail("F81", I, F, nu, W)
    print("81:", I, round(F, 6), nu, round(W, 6))
    # 2) rama truncada: ¿cuántas instancias pequeñas (n<=6) la ejercitan con tope 1/4?
    small = 0
    for n in range(1, 7):
        for k in range(n + 1):
            for H in combinations(range(1, n + 1), k):
                for kk in range(n - n // 2 + 1):
                    for P in combinations(range(n // 2 + 1, n + 1), kk):
                        E, V, A = hyper(H, P)
                        W, _, _ = frac(A)
                        T, _, _ = frac(A, 0.25)
                        small += T < W - TOL
    print("n<=6: instancias con T<W (tope 1/4):", small)
    # 3) extracción en instancias aleatorias con brecha fraccionaria
    examples = [((20, 2, 81, 63, 7, 1, 80, 74, 23, 24, 25, 26, 29, 30), (41, 43, 47, 53, 59, 61, 67, 71, 73, 79))]
    for trial in range(3000):
        n = rng.randint(10, 60)
        steps = [p for p in primes_upto(n) if 2 * p > n] if trial % 3 else list(range(n // 2 + 1, n + 1))
        P = tuple(sorted(rng.sample(steps, rng.randint(1, len(steps)))))
        H = tuple(sorted(rng.sample(range(1, n + 1), rng.randint(2, n))))
        examples.append((H, P))
    for H, P in examples:
        for cap in (0.25, 1 / 3, 0.2):
            res = extraction(H, P, cap, mutate=selftest)
            if res:
                stats["branch"] += 1
    print("CONTROL_OK", stats)


if __name__ == "__main__":
    main()
