"""Pruebas finitas de B-94. Solo se usan enteros y fracciones en las decisiones."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import argparse


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def mirror(A, r, b, factor=2):
    f = Counter(y % r for y in A)
    loss = sum(m * f[(2*b-a) % r] for a, m in f.items()
               if f[(2*b-a) % r] >= 2)
    pairs = sum(m*(m-1) for m in f.values())
    check(loss <= factor*pairs, "espejo", sorted(A), r, b, loss, factor*pairs)
    return f, loss, pairs


def sample(L, primes, centers, mask, counts):
    rows = {p: [i for i in range(1, L+1) if i % p == b]
            for p, b in zip(primes, centers)}
    K = max(map(len, rows.values()))
    A = {y for row in rows.values() for y in row if (mask >> (y % 7)) & 1}
    count = {p: mirror(A, p, b) for p, b in zip(primes, centers)}
    check(sum(n for _, _, n in count.values()) <= len(A)*(len(A)-1), "pares")
    arms = defaultdict(list)
    # R = {-1,2}, R' = {1/2,2}. Exigimos las dos listas a cada brazo.
    for p, row in rows.items():
        for x in row:
            for a in range(2*p, L, 2*p):
                if {x-a, x, x+a//2, x+a, x+2*a} <= A:
                    arms[x].append((p, a))
    total = sum(map(len, arms.values()))
    same = bad = kept = 0
    fibers = defaultdict(list)
    for x, choices in arms.items():
        for (q, a), (r, b) in product(choices, repeat=2):
            if q == r:
                same += 1
                continue
            y, z, nu = x+a, x+b, x+a+b
            if count[r][0][(x-a) % r] >= 2 or count[q][0][(x-b) % q] >= 2:
                bad += 1
                continue
            kept += 1
            fibers[nu].append((x, a, b))
            check(nu == -(x-a) + 2*(x+b//2) and 2*nu == (x+2*a)+(x+2*b),
                  "identidad", x, a, b)
    check(total**2 <= len(A)*(same+bad+kept), "Cauchy")
    check(same <= len(primes)*K**3, "diagonal")
    check(bad <= 2*K*sum(m for _, m, _ in count.values()), "poda")
    check(bad <= 4*K*len(A)**2, "poda global")
    for nu, rows_nu in fibers.items():
        n = len(rows_nu)
        for key in (lambda x,a,b: a, lambda x,a,b: b,
                    lambda x,a,b: x+a, lambda x,a,b: x+b):
            check(len({key(*t) for t in rows_nu}) == n, "inyeccion", nu, rows_nu)
        check(n <= len(A), "fibra", nu)
        sizes = [len({x+t*a for x,a,b in rows_nu}) for t in (-1, 2)]
        check(n <= max(sizes)**2, "dos proyecciones")
        counts['fibra_max'] = max(counts['fibra_max'], n)
    check(kept**2 <= 4*len(A)**5, "suma de fibras")
    counts.update(casos=1, buenos=kept, descartados=bad)


def exponents():
    b = F(59696, 100000)
    for s in (F(4), F(26,5), F(6), F(8), F(10), F(15), F(18)):
        e = (2+b/s)/(4-b)
        check((1+s*e)*(4-b) == 2*s+4, "balance", s)
        check(e < F(2,3) and e > (1+1/s)/2 and e > F(59696828,10**8), "rango", s)
        if F(26,5) <= s <= 6:
            check(e > F(6169,10000) and (1+1/s)/2 < F(59696,100000), "intervalo", s)
        if s == F(26,5):
            check((2+1/(2*s))/F(7,2) > F(5989,10000), "elemental")
        if s == 6:
            check((1+s*e)/(1+s) > F(67166,100000), "longitud")
        print("s", s, "beta", e, "%.9f" % e, "margen KT %.9f" % (e-F(59696828,10**8)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    mirror({1, 6}, 5, 1, 0 if args.self_test else 2)
    tests = 0
    for mask in range(1 << 10):
        A = {i+1 for i in range(10) if (mask >> i) & 1}
        for p in (3, 5, 7):
            for b in range(p):
                mirror(A, p, b)
                tests += 1
    counts = Counter()
    for centers in product(range(4), repeat=3):
        for mask in (127, 126, 119, 111):
            sample(142, (11, 13, 17), centers, mask, counts)
    for b in range(100, 401, 3):
        sample(520, (23, 29, 31, 37, 41), tuple(b % p for p in (23, 29, 31, 37, 41)), 127, counts)
    check(counts['buenos'] and counts['descartados'] and counts['fibra_max'] > 1, "cobertura", counts)
    exponents()
    print("CONTROL_OK", tests, dict(counts))


if __name__ == "__main__":
    main()
