#!/usr/bin/env python3
"""B-356. Pruebas finitas de las filas y certificados racionales de los cortes."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, isqrt, prod


class Violation(ValueError):
    pass


def require(ok, label):
    if not ok:
        raise Violation(label)


@lru_cache(maxsize=None)
def primes(n):
    return tuple(p for p in range(2, n + 1) if all(p % k for k in range(2, isqrt(p) + 1)))


@lru_cache(maxsize=None)
def band(n, a, b=Q(1)):
    """Comparaciones enteras de potencias, válidas aquí para 0 ≤ a ≤ b ≤ 1."""
    require(0 <= a <= b <= 1, "dominio de los exponentes")
    return tuple(p for p in primes(n) if p**a.denominator > n**a.numerator
                 and p**b.denominator <= n**b.numerator)


def row(n, p, z):
    return set(range(1 + (z[p] - 1) % p, n + 1, p))


def sites(n, P, z):
    return set().union(*(row(n, p, z) for p in P))


def choices(P):
    for t in product(*(range(p) for p in P)):
        yield dict(zip(P, t))


def loss(n, P, z, fault=None):
    """Grados por sitio frente a filas que ven algún acierto anterior."""
    excess = sum(max(0, sum(x % p == z[p] % p for p in P) - 1) for x in range(1, n + 1))
    seen = set()
    paid = 0
    for p in sorted(P, reverse=True):
        R = row(n, p, z)
        if fault == "propio":
            seen.update(R)
        if fault == "parejas":
            paid += sum(len(R & row(n, q, z)) for q in P if p < q)
        else:
            paid += len(R & seen)
        seen.update(R)
    require(paid == excess, "cobro")
    nominal = sum((n + p - 1) // p for p in P)
    require(n + excess <= nominal + (n - len(seen)), "capacidad")
    return excess


def cuts(fault=None):
    n = 21
    small = band(n, Q(9, 25))
    real = band(n, Q(11, 30))
    require(set(small) - set(real) == {3}, "primo de borde")
    z = dict.fromkeys(small, 0)
    w = loss(n, small if fault == "corte" else real, z)
    require(w == 0 and loss(n, small, z) == 2, "corte")


def transfer(n, p, Qs, P, z, fault=None):
    """El punto sobrante se descuenta una sola vez en la unión."""
    M, r = n // p + 1, 1 + (z[p] - 1) % p
    require(all(p < q <= M and q in P for q in Qs), "socios")
    y = {q: (1 + (z[q] - r) * pow(p, -1, q)) % q for q in Qs}
    U = sites(M, Qs, y)
    mapped = {r + p * (i - 1) for i in U if i < M}
    paid = row(n, p, z) & sites(n, (q for q in P if q > p), z)
    require(mapped <= paid and len(mapped) == len(U - {M}), "inyección")
    expected = {i for i in range(1, M + 1)
                if any((r + p * (i - 1) - z[q]) % q == 0 for q in Qs)}
    require(U == expected, "clases inducidas")
    require(len(U) <= len(paid) + (fault != "último"), "último")
    return int(M in U and r + p * (M - 1) > n)


def rows():
    P = band(13, Q(3, 8))
    require(P == (3, 5, 7, 11, 13), "familia de ensayo")
    count = end = 0
    for z in choices(P):
        loss(13, P, z)
        end += transfer(13, 3, band(5, Q(3, 4)), P, z)
        count += 1
    require(count == prod(P) and end > 0, "enumeración")
    require(5 not in band(25, Q(1, 2)) and 5 in band(25, Q(1, 3), Q(1, 2)),
            "fronteras enteras")
    first = tail = 0
    for n in (27, 59, 125, 287, 1000, 1020, 1331):
        for a, b, c in ((Q(1, 2), Q(9, 10), Q(1, 4)),
                        (Q(2, 3), Q(1), Q(11, 30)),
                        (Q(3, 4), Q(99, 100), Q(3, 8))):
            v = a / (1 + a)
            P = band(n, c)
            for k in (0, 1, 19):
                z = {p: k * (n + 1) + p**2 for p in P}
                for p in band(n, c, v):
                    M = n // p + 1
                    require(p**a.denominator <= M**a.numerator, "escala")
                    transfer(n, p, band(M, a, b), P, z)
                    first += 1
                for p in band(n, v, Q(1, 2)):
                    transfer(n, p, tuple(q for q in primes(n // p + 1) if p < q), P, z)
                    tail += 1
    require(first > 0 and tail > 0, "tramos")
    return count, end, first, tail


def completion(fault=None):
    """Cota por la fracción media de huecos, recorriendo todas las clases."""
    count = 0
    for M in range(5, 14):
        P = band(M, Q(2, 3))
        minimum = min(len(sites(M, P, z)) for z in choices(P))
        for p in P:
            rest = tuple(q for q in P if q > p)
            factor = prod(Q(q - 1, q) for q in P if q <= p)
            if fault == "producto":
                factor = 1
            for z in choices(rest):
                holes = M - len(sites(M, rest, z))
                require(holes * factor <= M - minimum, "producto")
                count += 1
    return count


def blocks(fault=None):
    """Traslado exacto y coste de retirar el borde bajo en cada bloque."""
    count = 0
    for m in (8, 16, 27, 32, 64):
        for M in (2*m, 3*m + 5, 5*m - 1):
            for a, b in ((Q(1, 2), Q(1)), (Q(2, 3), Q(1)), (Q(7, 12), Q(3, 5))):
                local, large = set(band(m, a, b)), set(band(M, a, b))
                common = local & large
                cost = sum((m + p - 1) // p for p in local - common)
                z = {p: M + p**2 for p in local | large}
                used = set()
                for x in range(0, M - m + 1, m):
                    y = {p: (z[p] - (0 if fault == "traslado" else x)) % p for p in local}
                    U = sites(m, common, y)
                    V = {x + i for i in U}
                    require(V == sites(M, common, z) & set(range(x + 1, x + m + 1)), "traslado")
                    require(used.isdisjoint(V), "bloques")
                    require(len(sites(m, local, y)) <= len(U) + cost, "retirada")
                    used.update(V)
                    count += 1
                require(used <= sites(M, large, z), "inclusión de bloques")
    return count


def log_bounds(x, terms=24):
    """Serie de logaritmo para x ≥ 1, con resto mayorado por una geométrica."""
    require(x >= 1, "dominio de log")
    y = (x - 1) / (x + 1)
    lo = sum(2 * y**j / j for j in range(1, 2*terms, 2))
    return lo, lo + 2 * y**(2*terms + 1) / ((2*terms + 1) * (1 - y*y))


def margin(a, d, c, fault=None):
    v, s = a / (1 + a), a / (1 + a - d)
    require(c < v < s <= Q(1, 2), "orden de exponentes")
    if fault == "cola":
        s = v
    x, y, z, h = (log_bounds(r) for r in (v/c, s/v, (1-v)/(1-s), 1/c))
    return tuple(1 + d*x[i] + y[i] - (1-d)/a*z[1-i] - h[1-i] for i in (0, 1))


def numbers(fault=None):
    """Reproducir los cuatro redondeos de Lean y ensayar el corte vecino."""
    results = []
    for a, d, c, near_d, near_c, terms, constants in (
        ("3/4", "0.10504", "0.36", "0.10503", "0.36", 13,
         (174353387, 61899720, 49076535, 1021651248)),
        ("3/4", "1/8", "0.35798", "1/8", "0.3579799", 14,
         (179980299, 74107972, 59423421, 1027278161)),
        ("2/3", "1/7", "0.359986", "1/7", "0.359985", 14,
         (105399405, 89612158, 64538522, 1021690138)),
    ):
        a, d, c = Q(a), Q(d), Q(c)
        v, s = a / (1 + a), a / (1 + a - d)
        x, y, z, h = (Q(k, 10**9) for k in constants)
        require(x < log_bounds(v/c, 4)[0] and y < log_bounds(s/v, 4)[0], "log inferior")
        for r, k, t in (((1-v)/(1-s), z, 6), (1/c, h, terms)):
            require(r < sum(k**i / factorial(i) for i in range(t)), "log superior")
        certificate = 1 + d*x + y - (1-d)/a*z - h
        lo, hi = margin(a, d, c, fault)
        require(0 < certificate <= lo <= hi, "cola")
        require(margin(a, Q(near_d), Q(near_c))[1] < 0, "corte vecino")
        results.append(int(10**12 * lo))
    return tuple(results)


def self_test():
    P = band(13, Q(3, 8))
    z = dict.fromkeys(P, 0)
    rejected = []
    for fault, label, check in (
        ("propio", "cobro", lambda f: loss(13, P, z, f)),
        ("parejas", "cobro", lambda f: loss(13, P, dict.fromkeys(P, 1), f)),
        ("corte", "corte", cuts),
        ("último", "último", lambda f: transfer(13, 3, band(5, Q(3, 4)), P, z, f)),
        ("producto", "producto", completion),
        ("traslado", "traslado", blocks),
        ("cola", "cola", numbers),
    ):
        try:
            check(fault)
        except Violation as exc:
            if str(exc) != label:
                raise
            rejected.append(fault)
        else:
            raise RuntimeError(f"mutación sin detectar {fault}")
    print("VIOLATION:", ", ".join(rejected))
    return 10


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    if parser.parse_args().self_test:
        return self_test()
    cuts()
    print("CONTROL_OK", *rows(), completion(), blocks(), *numbers())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
