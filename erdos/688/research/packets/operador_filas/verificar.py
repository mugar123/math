#!/usr/bin/env python3
"""B-266. Selección de una clase, frecuencias reducidas y cuentas en dos filas."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd


class Fallo(Exception):
    pass


def check(ok, *msg):
    if not ok:
        raise Fallo(" ".join(map(str, msg)))


def peak():
    # Cada subconjunto de 4 sitios lleva el valor 2. La norma cuadrática es 1.
    n, primes = 16, (3, 5, 7)
    s = sum(Q(1, p) for p in primes)
    interval = range(1, n+1)
    profiles = 0
    ties = 0
    floor = Q(1)
    for points in combinations(interval, 4):
        rows = {p: [2*sum(x % p == a for x in points)
                    for a in range(p)] for p in primes}
        selected = {p: u.index(max(u)) for p, u in rows.items()}
        opt = Q(sum(max(u) for u in rows.values()), n)
        best = max(sum(rows[p][i] for p, i in zip(primes, z))
                   for z in product(*(range(p) for p in primes)))
        check(opt == Q(best, n), "elección")
        d = [sum(x % p == selected[p] for p in primes) for x in interval]
        g = [max(i-1, 0) for i in d]
        l = sum((a-s*2*(x in points))**2 for x, a in zip(interval, g))
        w = Q(sum(g), n)
        eu = Q(sum(2*(d[x-1] > 0) for x in points), n)
        moment = Q(sum(a*(a-1) for a in d), n)
        check(l/n+w-2*s*eu == s*s+moment-2*s*opt, "identidad (2)")
        mean = Q(sum(max(p*rows[p][x % p] for p in primes)
                     for x in interval), n*n)
        cap = sum(p*rows[p][selected[p]]*
                  sum(x % p == selected[p] and d[x-1] == 1 for x in interval)
                  for p in primes)
        check(mean >= Q(cap, n*n), "sitios propios")
        floor = min(floor, mean/opt)
        ties += any(u.count(max(u)) > 1 for u in rows.values())
        profiles += 1
    return profiles, ties, str(floor)


def arcs():
    # Recuento de coeficientes absolutos. Para p solo reaparece un 1/q por pareja.
    primes = (5, 7, 11, 13, 17)
    actual = Counter()
    expect = Counter()
    for p, q in combinations(primes, 2):
        m = p*q
        for j in range(1, m):
            actual[Q(j, m)] += Q(1, m)
        for j in range(1, m):
            if gcd(j, m) == 1:
                expect[Q(j, m)] += Q(1, m)
        for r in (p, q):
            for j in range(1, r):
                expect[Q(j, r)] += Q(1, r)*Q(1, m//r)
    check(actual == expect, "réplicas de fracciones de denominador propio")
    # Para dos arcos de anchura < 1/(4 max(p)^2) la separación excluye dos primos.
    grid = sorted(Q(j, p) for p in primes for j in range(1, p))
    gap = min(y-x for x, y in zip(grid, grid[1:]))
    check(gap >= Q(1, max(primes)**2), "separación")
    return len(actual), str(actual[Q(1, 7)]), str(gap)


def convolute(a, b):
    out = Counter()
    for x, u in a.items():
        for y, v in b.items():
            out[x+y] += u*v
    return {t: c for t, c in out.items() if c}


def raw(factors):
    out = Counter()
    for row in product(*(f.items() for f in factors)):
        weight = 1
        for _, u in row:
            weight *= u
        out[sum(x for x, _ in row)] += weight
    return {t: c for t, c in out.items() if c}


def exercise():
    n = 71
    sites = range(1, n+1)
    a, b = (5, 7, 11), (13, 17, 19, 23)
    count = reverse = overlaps = checks = 0
    for slope in range(6):
        rel = {p: (1+slope*(p//3)) % p for p in a+b}
        rows = {p: {x for x in sites if x % p == rel[p]} for p in a+b}
        da = {x: sum(x in rows[p] for p in a) for x in sites}
        db = {x: sum(x in rows[p] for p in b) for x in sites}
        actual = sum(Q(da[x]*(da[x]-1), n*(1+db[x])) for x in sites)
        right = Q(0)
        for p, q in product(a, repeat=2):
            if p == q:
                continue
            inter = rows[p] & rows[q]
            right += Q(1, p*q)*Q(p*q, n)*sum(Q(1, 1+db[x]) for x in inter)
            for marked in (0, 1, 2):
                def weight(x, k):
                    if marked == 2:
                        return max(db[x]-1, 0)*(da[x]+db[x] <= 5)
                    if marked:
                        return db[x]*((x*(k+1)+slope) % 3-1)
                    return db[x]
                group = [{x: weight(x, k) for x in rows[r] if weight(x, k)}
                         for k, r in enumerate((p, p, q, q))]
                first = convolute(*group[:2])
                last = convolute(*group[2:])
                exact = raw(group)
                check(exact == convolute(first, last), "sumas ordenadas")
                three = raw(group[:3])
                pair = lambda data, r, t: Q(r*data.get(t, 0), n)
                for d in range(4, 4*n+1):
                    selected = [t for t in first if (t-2*rel[p]) % p == 0
                                and (t-d+2*rel[q]) % q == 0]
                    check(Q(p*p*q*q*exact.get(d, 0), n**3)
                          == Q(p*q, n)*sum(pair(first, p, t)*pair(last, q, d-t)
                                           for t in selected), "(18)", p, q, d)
                    checks += 1
                    if d > 3*n:
                        continue
                    lhs = Q(p*p*q*three.get(d, 0), n*n)
                    rhs = Q(p*q, n)*sum(pair(first, p, d-z)*group[2].get(z, 0)
                                        for z in inter)
                    if (d-3*rel[p]) % p == 0:
                        check(lhs == rhs, "(19)", p, q, d)
                        reverse += 1
                    elif lhs != rhs:
                        overlaps += 1
                count += 1
        check(actual == right, "(20) identidades")
    check(overlaps > 0, "ningún objetivo incompatible")
    return count, reverse, overlaps, checks


def deletion(mutant):
    # Configuración aritmética. Todas las clases pasan por 1.
    n, p, q = 4401, 59, 61
    band = (29, 31, 37, 41, 43, 47, 53)
    row = {x: sum((x-1) % r == 0 for r in band)
           for x in range(1, n+1, p)}
    c = convolute(row, row)
    energy = [0]*q
    total = 0
    for t in range(2, 2*n+1, p):
        # Error al comparar los pares con la ley triangular, por (n s_B²).
        sb = sum(Q(1, r) for r in band)
        w = (p*c.get(t, 0)-sb*sb*min(t-1, 2*n+1-t))**2
        energy[t % q] += w
        total += w
    check(total == sum(energy), "residuos")
    costly = energy.index(max(energy))
    ratio = max(energy)*q/total
    check(ratio > 2, "falta una fila extrema")
    budget = total/q if mutant else max(energy)
    for j in range(q):
        check(energy[j] <= budget, "el promedio no controla (5)", p, q, j,
              "máximo en", costly, "razón", str(ratio))
    aligned = range(1, n+1, p*q)
    d = max((x+1 for x in c if 5*n <= 4*(x+1) <= 7*n), key=lambda x: c[x-1])
    spike = c[d-1]*len(band)
    all_terms = sum(c.get(d-z, 0)*row[z] for z in aligned)
    check(0 < spike <= all_terms, "foco común")
    return costly, str(ratio), d, spike, all_terms


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        scores, gaps, rows = peak(), arcs(), exercise()
        contrast = deletion(args.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    if args.self_test:
        print("Mutación no detectada")
        return 1
    print("CONTROL_OK", scores, gaps, rows, contrast)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
