#!/usr/bin/env python3
"""B-376. Controles enteros de las ventanas, las proyecciones y las relaciones."""

import argparse
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import comb, gcd, isqrt


class Violation(ValueError):
    pass


def check(ok, label):
    if not ok:
        raise Violation(label)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def orders(r, fault=None):
    """Crea las aristas restando conjuntos de ventanas de verdad."""
    first = [*range(r), *range(2*r, 3*r), *range(r, 2*r)]
    other = [*range(0, 2*r, 2), *range(2*r, 3*r), *range(1, 2*r, 2)]
    if fault == "repetir":
        other = first[:]
    edges = [set() for _ in first]
    for order in [first, other]:
        check(sorted(order) == list(range(3*r)), "permutación")
        old = set(order[:r])
        for i in range(1, 2*r+1):
            new = set(order[i:i+r])
            check(len(old ^ new) == 2, "tamaño")
            a, b = old ^ new
            edges[a].add(b)
            edges[b].add(a)
            old = new
    bound = 2*(r-1).bit_length()+2
    if fault == "diámetro":
        bound = 1
    diam = 0
    for start in range(3*r):
        dist = {start: 0}
        queue = deque([start])
        while queue:
            x = queue.popleft()
            for y in edges[x]:
                if y not in dist:
                    dist[y] = dist[x]+1
                    queue.append(y)
        check(len(dist) == 3*r, "conexión")
        diam = max(diam, max(dist.values()))
        check(diam <= bound, "diámetro")
    return diam


def separated(fault=None):
    # La desigualdad es discreta. La malla de este contraste es deliberadamente pequeña.
    M, P, Y = 2473, 83, 4
    primes = [p for p in range(50, P+1) if prime(p)]
    count, maximum = 0, 0
    for p in primes:
        mod = p*(2180//p)
        for h in range(1, mod//2+1):
            if h*M <= mod*Y or h % (mod//p) == 0:
                continue
            close = []
            for q in primes:
                if q == p:
                    continue
                j = (2*q*h+mod)//(2*mod)
                if abs(q*h-j*mod)*M <= q*Y*mod:
                    if fault == "cero":
                        j = 0
                    check(0 < j < q and gcd(j, q) == 1, "fracción")
                    close.append((j, q))
            close.sort(key=lambda t: Fraction(*t))
            for (j, q), (k, r) in zip(close, close[1:]):
                check((k*q-j*r)*P**2 >= q*r, "separación")
            check((len(close)-1)*M <= 2*P*P*Y, "arco")
            count += len(close)
            maximum = max(maximum, len(close))
    check(maximum >= 2, "control no vacío")
    return count, maximum


def exponents(fault=None):
    H, Y = Fraction(49, 100), Fraction(12, 25)
    if fault == "núcleo":
        Y = Fraction(1, 3)
    check(Y-Fraction(2, 6) > Fraction(1, 7), "núcleo")
    check(Y < H and Y+Fraction(1, 6)-1 < -Fraction(1, 4), "particiones")
    check(H-2 < -Fraction(3, 2) and 2*H-1 == -Fraction(1, 50), "energía")
    check(28*Fraction(1, 7) == 4 and 12*Fraction(1, 4) == 3, "potencias")
    return H, Y


def projected(p, counts, R, fault=None):
    """Parseval por ortogonalidad aditiva frente a las diferencias en cada clase."""
    N = p*R
    nu = Counter()
    for x, w in counts.items():
        nu[x % N] += w
    check(sum(nu.values()) == sum(counts.values()), "masa")
    total = sum(nu.values())
    rows, occupied = Counter(), Counter()
    for x, w in nu.items():
        if w:
            rows[x % p] += w
            occupied[x % p] += 1
    discrepancies = [R*nu[x]-rows[x % p] for x in range(N)]
    if fault == "proyección":
        discrepancies[0] += 1
    defect = sum(abs(z) for z in discrepancies)
    check(sum(rows[c]*(R-occupied[c]) for c in rows) <= defect, "soporte")
    # Suma de caracteres en todo el grupo menos la suma sobre sus múltiplos de R.
    energy = sum(u*v*(N*int((x-y) % N == 0)-p*int((x-y) % p == 0))
                 for x, u in counts.items() for y, v in counts.items())
    check(energy*R**2 == N*sum(z*z for z in discrepancies), "proyección")
    check(defect**2 <= energy*R**2, "Cauchy")
    return total, energy


def law(fault=None):
    M, p, R, T, s = 251, 17, 10, 3, 2
    count, tests = 0, []
    for c in (1, 5, p):
        weights = Counter()
        for i in range(R):
            for aux in product(range(T), repeat=s):
                x = c+p*(i+sum(aux))
                if fault == "borde":
                    x += 2*p
                check(1 <= x <= M and (x-c) % p == 0, "borde")
                weights[x] += 1
        check(max(weights) > p*R, "sin pliegue")
        if fault == "fase":
            weights[c+1] += 1
        size, err = projected(p, weights, R, fault)
        check(err == 0 and size == R*T**s, "fase")
        for y in range(M-p*R+1, p*R+1):
            check([z for z in range(1, M+1) if (z-y) % (p*R) == 0] == [y], "interior")
        weights[c+1] += 1
        tests.append(projected(p, weights, R))
        check(tests[-1][1] > 0, "perturbación")
        count += size
    return count, tuple(tests)


def cube(fault=None):
    # Dieciséis primos en dimensión cuatro. Las pruebas usan extremos enteros.
    p0, hs = 1009361, (2310, 1050, 1020, 6042)
    M, k, shift = 200000000, 162, 9000000
    schedule = (0, 1, k, k+1)
    if fault == "extremo":
        schedule = (0, 1, k, k+2)
    coefficients = [Counter() for _ in range(3)]
    vertices, sites = set(), set()
    size = 0
    for bits in product(range(2), repeat=4):
        p = p0+sum(h*t for h, t in zip(hs, bits))
        check(p > isqrt(M) and prime(p) and p not in vertices, "etiquetas")
        vertices.add(p)
        x = shift-sum(h*t*b for h, t, b in zip(hs, bits, schedule))
        c = (x-1) % p+1
        L = 1+(M-c)//p
        sites.update(range(c, M+1, p))
        offset = (x-c)//p
        check(offset >= 0 and offset+k+2 <= L, "cabida")
        sign = (-1)**sum(bits)
        if fault == "signo" and sum(bits) == 1:
            sign = 1
        size += L-2
        for d in range(3):
            for i in range(k):
                for j in range(d+1):
                    coefficients[d][x+(i+j)*p] += sign*(-1)**j*comb(d, j)
    check(all(not any(v.values()) for v in coefficients[1:]), "cancelación")
    check(any(coefficients[0].values()), "orden cero")
    check(len(sites) >= size+2*len(vertices)-comb(len(vertices), 2), "unión")
    check(5*k*len(vertices) > 4*size, "proporción")
    return len(vertices), len(sites), k*len(vertices), size


def self_test():
    seen = []
    for label, func in (
        ("conexión", lambda: orders(4, "repetir")),
        ("diámetro", lambda: orders(5, "diámetro")),
        ("fracción", lambda: separated("cero")),
        ("núcleo", lambda: exponents("núcleo")),
        ("proyección", lambda: law("proyección")),
        ("borde", lambda: law("borde")),
        ("fase", lambda: law("fase")),
        ("cancelación", lambda: cube("signo")),
        ("cancelación", lambda: cube("extremo")),
    ):
        try:
            func()
        except Violation as exc:
            if str(exc) != label:
                raise RuntimeError(label) from exc
            seen.append(label)
        else:
            raise RuntimeError("no se detectó " + label)
    raise Violation(", ".join(seen))


def run():
    radii = [*range(1, 38), 63, 64, 65, 103]
    diameters = [orders(r) for r in radii]
    print("B-376 OK", (len(radii), max(diameters)), separated(), exponents(), law(), cube())


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    args = cli.parse_args()
    try:
        if args.self_test:
            self_test()
        run()
    except Violation as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10) from exc
