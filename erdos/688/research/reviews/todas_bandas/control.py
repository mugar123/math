"""B-220. Revisión por puntos, elección independiente del dueño y centros."""

from argparse import ArgumentParser
from collections import namedtuple
from fractions import Fraction as F
from itertools import product


Profile = namedtuple("Profile", "rows hits repeated q budget holes w wt cross fee phi")


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def log_bounds(x, terms=120):
    """Para x > 1, usar -log(1-z) y mayorar la cola por una geométrica."""
    z = 1 - 1 / F(x)
    lower = sum(z**i / i for i in range(1, terms + 1))
    return lower, lower + z**(terms + 1) / ((terms + 1) * (1 - z))


def constants():
    lo, hi = log_bounds(2)
    m = 2048
    h = sum(F(1, i) for i in range(1, m + 1))
    # 1/(2m+2) < H_m - log(m) - gamma < 1/(2m).
    gl = h - 11 * hi - F(1, 2 * m)
    gu = h - 11 * lo - F(1, 2 * m + 2)
    check(F("0.577215") < gl < gu < F("0.577216"), "Euler")
    check(F("0.4227") < 1 - gu < 1 - gl < F(1, 2), "proporción")
    check(F("0.30685") < 1 - hi < 1 - lo < F("0.30686"), "bloque 1")
    check(2 * (1 - hi) > gu, "aporte al máximo")
    a, b = log_bounds(F(25, 9))
    dl, du = F("1.021651248") - b, F("1.021651248") - a
    check(F("4.68018e-10") < dl < du < F("4.68019e-10"), "margen")
    for spent, low, high in ((0, 1233, 1234), (F("4e-10"), 8486, 8487)):
        check(low * 10**6 < gl/(du-spent) < gu/(dl-spent) < high * 10**6,
              "solo términos principales", spent)
    l3, u3 = log_bounds(3)
    check(F(12, 5) < 2 * lo + l3 < 2 * hi + u3 < 3, "ejemplo 12")


def counts(n, residues):
    # La posición i+1 corresponde al bit i. Las incidencias se obtienen
    # directamente, sin generar progresiones de longitud predicha.
    rows = {p: 0 for p in residues}
    hits = []
    holes = w = wa = wt = cross = fee = repeated = 0
    for x in range(1, n + 1):
        primes = tuple(p for p, r in residues.items() if x % p == r)
        for p in primes:
            rows[p] |= 1 << (x - 1)
        hits.append(primes or (None,))
        d = len(primes)
        a = sum(p*p <= n for p in primes)
        t = d - a
        if d > 1:
            repeated |= 1 << (x - 1)
        holes += d == 0
        w += max(0, d - 1)
        wa += max(0, a - 1)
        wt += max(0, t - 1)
        cross += a > 0 and t > 0
        fee += t if a else 0
    q = {p: n // p for p in residues}
    total = sum(1 <= r <= n % p for p, r in residues.items())
    capacity = sum((n + p - 1) // p for p in residues)
    budget = n - sum(q.values())
    s = sum((F(1, p) for p in residues), F(0))
    phi = total - sum(F(n % p, p) for p in residues)
    for p, r in residues.items():
        check(rows[p].bit_count() == q[p] + (1 <= r <= n % p),
              "longitud", n, p, r)
    check(not residues or s.denominator > 1, "masa entera", residues)
    check(budget == total - w + holes, "presupuesto", n, residues)
    check(w - holes == n * (s - 1) + phi, "racional", n, residues)
    check(w - holes <= capacity - n, "techo", n, residues)
    check(w == wa + wt + cross and wa + fee <= w, "coste", n, residues)
    if all(r == 0 for p, r in residues.items() if p*p > n):
        check(wt == 0, "clases cero", n, residues)
    return Profile(rows, hits, repeated, q, budget, holes, w, wt, cross, fee, phi)


def exhaust(n, residues, mutate):
    rows, hits, repeated, q, budget, holes, *_ = counts(n, residues)
    low = sum(p*p <= n for p in rows)
    # Cada punto cubierto decide por separado, sin orden global de primos.
    number = 0
    for owners in product(*hits):
        number += 1
        size = {p: owners.count(p) for p in rows}
        deficit = sum(max(0, q[p] - size[p]) for p in rows)
        full = [p for p in rows if size[p] == q[p] + 1]
        check(len(full) == budget - holes + deficit, "reparto", n, residues, owners)
        upper = [rows[p] for p in full if p*p > n]
        # Mutación de (3). Exigir exclusividad antes de repartir los puntos.
        if mutate:
            upper = [row for row in upper if not row & repeated]
        needed = budget - holes - low
        for z in range(1 << n):
            outside = sum(1 for row in upper if not row & z)
            required = needed - z.bit_count()
            check(outside >= required, "centros", n, residues, owners, z,
                  "disponibles", outside, "exigidas", required)
    return number


def examples():
    # Cobertura crítica. La asignación de 1 decide qué clase es completa.
    data = counts(5, {2: 1, 3: 1, 5: 2})
    check((data.budget, data.holes, data.w, data.phi) == (1, 0, 1, F(5, 6)), "W y Phi")
    rows = data.rows
    long_high = sum(row.bit_count() > 5 // p for p, row in rows.items() if p*p > 5)
    check(long_high == 1 and long_high < data.w + F(2, 3), "banda alta")
    cost = counts(5, {2: 1, 3: 1, 5: 1})
    check((cost.cross, cost.fee) == (1, 2), "soporte y coste")
    # Dos centros indispensables, más cruces fuera de ellos.
    data = counts(17, {5: 3, 7: 1, 11: 3, 13: 1, 17: 3})
    rows = data.rows
    centers = (1 << 0) | (1 << 2)
    check(all(row & centers for row in rows.values()) and not rows[7] & rows[17],
          "dos centros")
    check(data.wt == 5 > len(rows) - 2, "pérdida de los centros")
    check(counts(12, {5: 1}).rows[5].bit_count() == 3, "techo y logaritmo")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    mutate = parser.parse_args().self_test
    cases = partitions = centers = 0
    for n in range(2, 10):
        primes = [p for p in (2, 3, 5, 7) if p <= n]
        for values in product(*(range(-1, p) for p in primes)):
            residues = {p: a for p, a in zip(primes, values) if a >= 0}
            count = exhaust(n, residues, mutate)
            cases += 1
            partitions += count
            centers += count * 2**n
    for a in range(7):
        counts(5, {7: a})
    examples()
    constants()
    print("CONTROL_OK", cases, "elecciones", partitions, "repartos",
          centers, "pares reparto-centros")


if __name__ == "__main__":
    main()
