"""B-171. Traslaciones y listas fijas, en aritmética exacta."""
from argparse import ArgumentParser
from fractions import Fraction as T
from itertools import combinations, product
from math import comb, factorial
from collections import Counter


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def surplus(d):
    return comb(d, 2) - max(0, d - 1)


def exp_sum(x, k):
    return sum(x**j / factorial(j) for j in range(k + 1))


def thresholds():
    z, s = T(25, 173), T(291, 1000)
    check(s < 2*z + 2*z**3/3 + 2*z**5/5, "log extremo inferior")
    check(2*z + 2*z**3/(3*(1-z*z)) < T(3, 10), "log extremo superior")
    check(s*s/2 - T(1, 24) > T(6738, 10**7), "24")
    w = T(219323, 10**7)
    check(s*s/2 - T(1, 49) > w, "49")
    check(exp_sum(1+w, 10) > T(10000, 3599), "exponente 0,3599")
    check(exp_sum(1+T(21651248, 10**9), 15) > T(25, 9), "0,36")
    check(T(21651248, 10**9) + T(1, 50000) < w, "huecos")
    check(s*s/2 - s**3/6 - T(99, 74*82) > T(219, 10000), "relleno")
    check(T(99, 74*82) > T(1, 64), "parte")
    check(T(4, 275) - T(1, 70) == T(1, 3850), "lineal")
    check(T(2*99, 200) - 1 == -3*T(1, 300), "exponente del error")
    check(5*T(1, 300) < T(37, 100), "varianza")


def parity(fake):
    outcomes = [(i, j, i ^ j) for i, j in product(range(2), repeat=2)]
    for i, j in combinations(range(3), 2):
        check(sum(t[i]*t[j] for t in outcomes) == 1, "pareja", i, j)
    got = T(sum(i*j*k for i, j, k in outcomes), 4)
    check(got == (T(1, 8) if fake else 0), "independencia de tres éxitos", got)


def anchors(count):
    for d in range(14):
        check(surplus(d) == comb(max(d-1, 0), 2), "ancla en grado", d)
        for mask in range(1 << d):
            k = mask.bit_count()
            first = mask & 1
            check(first*comb(k-first, 2) <= surplus(k), "ternas", d, mask)
            check(max(k-1, 0) <= k-first, "pérdida", d, mask)
            count["máscaras"] += 1


def field(n, primes, profile):
    rows = [[] for _ in range(n+1)]
    for p in primes:
        for x in range(profile[p] or p, n+1, p):
            rows[x].append(p)
    return rows


def trial(n, H, primes, profile, menus, a, count):
    # Se evalúan los grados de entrada y salida por procedimientos distintos.
    rows = field(n, primes, profile)
    N, Q = len(primes), max(primes)
    check(0 < H < n and Q**2 < n < primes[0]*primes[1]*primes[2], "escala")
    theta = {p: T(len(menus[p]), p) for p in primes}
    check(all(len(menus[p]) == int(a*p) for p in primes), "recorte")
    edges = {}
    for y, hits in enumerate(rows):
        if not hits:
            continue
        for q, r in combinations(hits[1:], 2):
            t = (hits[0], q, r)
            check(t not in edges, "terna repetida", t, y)
            edges[t] = y
    check(sum(surplus(len(h)) for h in rows) == len(edges), "extracción")
    kept = [t for t, y in edges.items() if y <= n-H]
    s = sum(T(1, p) for p in primes)
    check(len(edges)-len(kept) <= H*s*s/2 + N*N, "cola")
    count["ternas"] += len(edges)
    count["interiores"] += len(kept)
    success = {p: sum(1 << h for h in range(H)
                      if (profile[p]+h) % p in menus[p]) for p in primes}
    received = sum((success[p] & success[q] & success[r]).bit_count()
                   for p, q, r in kept)
    gram = 1+T(3*Q**2, H)
    var = sum(theta[p]*(1-theta[p])/p**2 for p in primes)
    target = sum(theta[p]/p for p in primes)
    deviation, total, charged = T(), 0, 0
    for h in range(H):
        A = {p for p in primes if success[p] & (1 << h)}
        deviation += (sum(T(1, p) for p in A)-target)**2
        good = sum(p in A and q in A and r in A for p, q, r in kept)
        charged += good
        positions = Counter(x for p in A for x in range((profile[p]+h) % p or p, n+1, p))
        gain = sum(surplus(d) for d in positions.values())
        check(gain >= good, "cobro simultáneo", h, A)
        check(sum(comb(d, 2) for d in positions.values())
              <= n*sum(T(1, p) for p in A)**2/2 + comb(len(A), 2), "pares", h)
        total += gain
        count["traslaciones"] += 1
    check(received == charged <= total, "suma en h")
    check(deviation <= H*gram*var, "masa en media cuadrática")
    # Criba dual en los demás primos para el producto de cada pareja.
    err, norm = {}, T()
    for p, q in combinations(primes, 2):
        hits = success[p] & success[q]
        e = T(hits.bit_count(), H)
        check(abs(e-theta[p]*theta[q]) <= T(len(menus[p])*len(menus[q]), H),
              "redondeo CRT", p, q)
        cost = T()
        for r in primes:
            if r == p or r == q:
                continue
            d = T((hits & success[r]).bit_count(), H) - e*theta[r]
            err[p, q, r] = d
            cost += d*d
            count["discrepancias"] += 1
        check(cost <= gram*a*e, "criba dual", p, q)
        norm += cost
    check(sum(abs(err[t]) for t in kept)**2 <= len(kept)*norm, "Cauchy")
    check(abs(T(received, H)-sum(theta[p]*theta[q]*theta[r] for p, q, r in kept))
          <= sum(abs(err[t]) for t in kept)+len(kept)*a**3*Q**2/H, "promedio")


def adaptive(count):
    # La renovación se hace en función de la historia pasada. La trampa usa h actual.
    for p in (13, 19, 41):
        m = p//2
        remaining = list(range(p))
        missing = 0
        for h in range(p):
            first = {i % p for i in range(m)}
            if h in first:
                continue
            new = {(h+i*i+i) % p for i in range(m)}
            check(len(new) == m, "renovación", p, h)
            for k in remaining:
                missing += int(k not in new)
                cheating = {(k+j+1) % p for j in range(m)}
                check(k not in cheating, "orden de información", p, k)
                count["renovaciones"] += 1
        check(missing == (p-m)**2, "supervivencia", p)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    parity(args.self_test)
    thresholds()
    count = Counter()
    anchors(count)
    primes = (13, 17, 19, 23, 29, 31, 37, 41, 43)
    n = 3107
    a = T(3, 5)
    for k in range(4):
        b = {p: (1, n, p//3, 5*p*p//7+11)[k] % p for p in primes}
        menus = {p: {(i*(1 if k < 2 else p//2) + k**2 + p//3) % p
                     for i in range(int(a*p))} for p in primes}
        trial(n, (1921, 563, 709, 1327)[k], primes, b, menus, a, count)
    adaptive(count)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in count.items()))


if __name__ == "__main__":
    main()
