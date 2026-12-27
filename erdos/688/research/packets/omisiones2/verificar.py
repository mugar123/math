"""B-170. Comprobaciones finitas de las máscaras, las listas y el coste por omisión."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as T
from itertools import product, combinations
from math import comb, factorial, ceil, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def log_bound(y):
    z = (y-1)/(y+1)
    m = 28
    partial = sum(2*z**(2*i+1)/(2*i+1) for i in range(m))
    return partial, partial + 2*z**(2*m+1)/((2*m+1)*(1-z*z))


def exp_alt(t, m):
    return sum((-t)**i / factorial(i) for i in range(m+1))


def thresholds():
    lo, hi = log_bound(T(25, 9))
    x, y = T(21671685, 10**9), T(21671686, 10**9)
    check(x+1 > hi and lo > log_bound(T(2))[1], "signos")
    lhs = exp_alt(x, 10)*(1-lo+x)
    rhs = exp_alt(y, 11)*(1-hi+y)
    check(lhs < T(1, 50000) < rhs, "corte")
    return int(10**12*(T(1, 50000)-lhs)), int(10**12*(rhs-T(1, 50000)))


def survive(m, d, k):
    return T(comb(m-d, k), comb(m, k))


def blocks(count, fake):
    for l in (2, 3, 5, 7):
        a = T(1, l)
        profile = [(m, d, ceil(a*m)) for m in range(1, 6) for d in range(m+1)]
        for m, d, k in profile:
            misses = sum(all(j >= d for j in c)
                         for c in combinations(range(m), k))
            prob = survive(m, d, k)
            check(prob == T(misses, comb(m, k)) <= (1-a)**d, "hipergeométrica")
            count["bloques"] += 1
        for seq in product(profile, repeat=3):
            p, total, degree = T(1), T(), 0
            for m, d, k in seq:
                old = p
                p *= survive(m, d, k)
                total += d*(old if fake else p)
                degree += d
            check(total <= min(degree, 1/a), "tope con bloque actual", l, seq, total)
            count["prefijos"] += 1
    for k in (3, 4, 7, 11, 50, 200):
        peak = k*survive(k*k, k, k)
        check(T(k, 5) <= peak < T(k, 2), "precio del pico", k)
        count["picos"] += 1


def sample_trials(count):
    n = 160
    groups = ((13, 17, 19), (23, 29), (31, 37, 41))
    B = (43, 47, 53, 59, 61, 67, 71)
    C = sum(groups, ())
    check(min(C+B)**2 > n, "banda alta")
    a = T(1, 3)
    samples = [list(combinations(row, ceil(len(row)*a))) for row in groups]
    size = prod(map(len, samples))
    u = T(1, 200)
    masks = [set(range(1, n+1)), {i for i in range(1, n+1) if i % 11 != 3}]
    for k in range(4):
        b = {p: (1, 73, n, p//5+11)[k] % p for p in C+B}
        X = {p: set(range(b[p] or p, n+1, p)) for p in C+B}
        R = {k, k+4}
        for Y in masks:
            F = Counter(x for p in B for x in X[p] if x in Y-R)
            D = Counter(x for p in C for x in X[p] if x in Y)
            f = {x: max(0, min(w, 2)-(x % 7 == 0)) for x, w in F.items()}
            excess = {x: F[x]-f[x] for x in F}
            charges = []
            for chosen in product(*samples):
                allmarked = set.union(*(X[p] for p in sum(chosen, ())))
                g = {x: w for x, w in f.items() if x not in allmarked}
                m = T(sum(g.values()), n)
                target = int(m/u)*u
                blocked = set()
                cost = 0
                for rows, selected in zip(groups, chosen):
                    blocked |= set.union(*(X[p] for p in selected))
                    for p in rows:
                        cost += sum(excess.get(x, 0) for x in X[p]-blocked)
                        for z in range(p):
                            actual = sum(w for x, w in F.items() if x % p == z
                                         and x not in blocked)
                            base = sum(w for x, w in g.items() if x % p == z)
                            y, orig = T(p*actual, n), T(p*base, n)
                            check(orig <= y, "monotonía", p, z)
                            for sign in (-1, 0, 1):
                                approx = y + sign*u*(1+y)/20
                                bad = approx < target-2*u
                                if y < target-3*u:
                                    check(bad, "lista necesaria")
                                    count["necesarias"] += 1
                                if bad:
                                    check(orig < m-u, "lista excesiva")
                                    count["marcas"] += 1
                                count["consultas"] += 1
                charges.append(cost)
                count["muestras"] += 1
            right = sum(excess[x]*min(D[x], 1/a) for x in F)
            check(T(sum(charges), size) <= right, "omisiones", k)
            check(sum(excess[x] for x in F if not D[x])
                  + sum(excess[x] for x in F if D[x]) == sum(excess.values()), "partición")
            expected = sum(excess[x] * sum(
                sum(x in X[q] for q in rows) *
                prod(survive(len(gr), sum(x in X[q] for q in gr), ceil(len(gr)*a))
                     for gr in groups[:j+1])
                for j, rows in enumerate(groups)) for x in F)
            check(expected == T(sum(charges), size), "coste condicional")
    check(count["marcas"] > 0 and count["necesarias"] > 0, "ensayo vacío")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count = Counter()
    blocks(count, args.self_test)
    sample_trials(count)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in count.items()),
          "márgenes_1e-12", thresholds())


if __name__ == "__main__":
    main()
