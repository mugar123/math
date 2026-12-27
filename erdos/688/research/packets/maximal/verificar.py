"""B-81. Controles exactos de las dos reducciones, sin paquetes externos."""
from collections import Counter
from itertools import product
from math import gcd, isqrt
import argparse


def check(ok, *case):
    if not ok:
        print("VIOLATION:", *case)
        raise SystemExit(10)


def primes(lo, hi):
    return [p for p in range(lo + 1, hi + 1)
            if all(p % i for i in range(2, isqrt(p) + 1))]


def multiply(a, k):
    b = Counter({1: 1})
    for _ in range(k):
        c = Counter()
        for x, u in b.items():
            for y, v in a.items():
                c[x*y] += u*v
        b = c
    return b


def moment(b, p):
    masses = [0]*p
    for x, v in b.items():
        masses[x % p] += v
    check(masses[0] == 0, "producto no invertible", p)
    return (p-1)*sum(v*v for v in masses)-sum(masses)**2


def character_checks(plant):
    cases = 0
    for h, P in [(3, 7), (8, 17), (31, 67), (127, 257)]:
        for k in (1, 2, 3) if h < 32 else (1, 2):
            for mode in range(3):
                a = {x: 1 if mode == 0 else (-1)**x if mode == 1
                     else int(x <= h//2) for x in range(1, h+1)}
                b = multiply(a, k)
                total = 0
                for p in primes(P, 2*P):
                    squares = {i*i % p for i in range(1, p)}
                    s = sum(v*(1 if x in squares else -1) for x, v in a.items())
                    m = moment(b, p)
                    check(s**(2*k) <= m, "momento", h, k, p)
                    total += m
                    cases += 1
                check(total <= (4*P*P+13*h**k)*sum(v*v for v in b.values()),
                      "criba", h, P, k)
    # La energía centrada de g sobre las unidades se multiplica por la
    # mayor potencia espectral. Se mayora esta por la suma no principal.
    tested = 0
    for p in (5, 7):
        for f in product((-1, 0, 1), repeat=p):
            if sum(f):
                continue
            g = [(p-1)*v+f[0] for v in f]
            for weights in product((-1, 1), repeat=3):
                for t in (-1, 0, 1):
                    a = {j+t: w for j, w in enumerate(weights) if j+t}
                    m = moment(a, p)
                    lhs = sum(sum(w*g[d*x % p] for x, w in a.items())**2
                              for d in range(1, p))
                    rhs = m*sum(v*v for v in g[1:])
                    check(lhs <= (0 if plant else rhs),
                          "energía de dilataciones", p, f, weights, t, lhs, rhs)
                    tested += 1
    print("momentos", cases, "dilataciones", tested)


def crt_checks():
    count = 0
    for p, r in [(5, 7), (7, 11), (11, 13)]:
        for a, b in product(range(3), repeat=2):
            def dot(d, e):
                return sum((((a+j*d) % p)-(p-1)//2) *
                           (((b+(j-1)*e) % r)-(r-1)//2) for j in range(4))
            direct = sum(dot(q, q)**2 for q in range(p*r) if gcd(q, p*r) == 1)
            split = sum(dot(d, e)**2 for d in range(1, p) for e in range(1, r))
            check(direct == split, "CRT", p, r, a, b)
            count += 1
    print("pares CRT", count)


def packing(X, ps, menus, t, B):
    R = len(ps)
    K = max(map(len, menus.values()))
    rich = [x for x in X if sum(x % p in menus[p] for p in ps) >= t]
    mass = Counter((p, x % p) for x in rich for p in ps if x % p in menus[p])
    U = sum(mass.values())
    N = len(rich)
    check(U*U <= R*K*(U+B*N*(N-1)), "colisiones", R, K, N)
    if t*t >= 2*B*R*K:
        check(N*t <= 2*R*K, "lista", R, K, N, t)
    return rich


def anchor_checks():
    cases = 0
    for ps, size, B in [([5, 7, 11, 13, 17], 35, 1),
                        (primes(20, 100), 9000, 2)]:
        for k in range(1, 4):
            menus = {p: {(i*i+2*i+1) % p for i in range(k)} for p in ps}
            for t in range(1, len(ps)+1):
                packing(range(size), ps, menus, t, B)
                cases += 1
    ps = primes(100, 1900)
    qs = primes(1900, 3800)
    n = 5700
    centers = [1, 2004, 4007]
    menus = {p: {x % p for x in centers} for p in ps}
    R = len(ps)
    rows = {q: list(range(1+(centers[i % 3]-1) % q, n+1, q))
            for i, q in enumerate(qs)}
    T = max(map(len, rows.values()))
    check((R//(2*T))**2 >= 2*R*len(centers), "umbral de la maqueta")
    rich = set(packing(range(1, n+1), ps, menus, R//(2*T), 1))
    multi = [q for q, row in rows.items() if len(rich.intersection(row)) >= 2]
    check(len(multi) <= len(rich)*(len(rich)-1)//2, "excepciones", multi)
    counts = Counter()
    for q, row in rows.items():
        hits = rich.intersection(row)
        check(hits, "sin centro", q)
        if q not in multi:
            x, = hits
            check(2*sum(x % p in menus[p] for p in ps) >= R, "densidad", q)
            counts.update(y for y in row if y != x)
    check(max(counts.values()) <= len(rich), "carga fuera del centro")
    print("listas", cases, "filas", len(rows), "centros", sorted(rich),
          "excepciones", len(multi), "carga", max(counts.values()))
    for i in (89, 90, 95, 99):
        margin = 36 - 2*(100-i)
        check(margin > 0 and 2*36 < i, "exponentes", i)
        print("b", i/100, "umbral del exponente de K", margin/100)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    character_checks(args.self_test)
    crt_checks()
    anchor_checks()
    print("CONTROL_OK")
