#!/usr/bin/env python3
"""B-235. Contraste exacto de las traslaciones, independiente de Lean y del autor."""

import argparse
from fractions import Fraction as Q
from itertools import combinations, permutations, product


class Violation(Exception):
    """Una identidad o una cota ha fallado en los datos indicados."""


def check(ok, *data):
    if not ok:
        raise Violation(*data)


def mass(primes, omit_diagonal=False):
    s = sum((Q(1, p) for p in primes), Q(0))
    return s * s - (0 if omit_diagonal else sum(Q(1, p * p) for p in primes))


def degree(a, m, j):
    return sum((r + j) % p == m % p for p, r in a.items())


def pairs(d):
    return d * max(0, d - 1)


def scores(a, weights, h):
    # Numeradores para pesos de denominador común.
    return [sum(w * pairs(degree(a, m, j)) for m, w in enumerate(weights, 1))
            for j in range(1, h + 1)]


def check_pick(values, total, kappa):
    peak = Q(max(values), total)
    check(peak >= kappa, f"máximo {peak} < κ = {kappa}")
    return 1 + values.index(max(values))


def uniform_example(omit_diagonal):
    a = {2: 0, 3: 0}
    h = 30
    values = scores(a, (1,) * 6, h)
    check(values == [2] * h, "cuenta sobre el período completo", values)
    kappa = mass(a, omit_diagonal) - Q(len(a) ** 2, h)
    check_pick(values, 6, kappa)
    check(Q(max(values), 12) < kappa, "no se distinguieron los pares sin orden")


def first_hit(a, m, p, q):
    # Cada clase de p en [1,pq] tiene q candidatos. Se filtra por q.
    start = (m - a[p] - 1) % p + 1
    found = [i for i in range(start, p*q + 1, p) if (m - a[q] - i) % q == 0]
    check(len(found) == 1, "clase doble", a, m, p, q, found)
    return found[0]


def check_site(a, m, hmax, ideal):
    ordered = list(permutations(a, 2))
    hits = [(p*q, first_hit(a, m, p, q)) for p, q in ordered]
    row = []
    cumulative = 0
    for j in range(1, hmax + 1):
        direct = {p for p, r in a.items() if (r + j) % p == m % p}
        swap = {p for p, r in a.items() if ((p-1)*r + m) % p == j % p}
        check(direct == swap, "representante", a, m, j)
        count = sum(p in direct and q in direct for p, q in ordered)
        check(count == pairs(len(swap)), "diagonal en los grados", a, m, j)
        cumulative += count
        crt = sum(j // mod + (first <= j % mod) for mod, first in hits)
        check(cumulative == crt, "extremos o clase doble", a, m, j, cumulative, crt)
        check(abs(cumulative - j * ideal) <= len(ordered), "redondeo", a, m, j)
        row.append(count)
    return row


def exhaustive():
    n, hmax = 5, 31
    vectors = [(v, sum(v)) for v in product(range(3), repeat=n) if any(v)]
    assignments = tests = positive = 0
    for size in range(4):
        for primes in combinations((2, 3, 5), size):
            ideal = mass(primes)
            check(ideal == sum(Q(1, p*q) for p, q in permutations(primes, 2)),
                  "diagonal en la masa recíproca", primes)
            # h κ = h A - |S|² en el umbral exacto. Los dos lados son
            # enteros tras multiplicar por el denominador de A y el del peso.
            den = ideal.denominator
            bounds = [h * ideal.numerator - size**2 * den for h in range(1, hmax+1)]
            for residues in product(*(range(p) for p in primes)):
                for lift in ((0, 10**20) if primes else (0,)):
                    a = {p: r + p * lift for p, r in zip(primes, residues)}
                    assignments += 1
                    rows = [check_site(a, m, hmax, ideal) for m in range(1, n+1)]
                    columns = list(zip(*rows))
                    for weights, total in vectors:
                        acc = peak = 0
                        for h, (column, bound) in enumerate(zip(columns, bounds), 1):
                            val = sum(w*c for w, c in zip(weights, column))
                            acc += val
                            peak = max(peak, val)
                            check(peak * h >= acc and acc * den >= total * bound,
                                  "máximo, media o cota", a, weights, h)
                            tests += 1
                            positive += bound > 0
    check((assignments, tests) == (143, 143*242*31), "barrido incompleto")
    return assignments, tests, positive


def boundaries():
    # m=1, p=3, a=5, j=2. Truncar m-a o invertir el signo pierde el acierto.
    check(degree({3: 5}, 1, 2) == 1 and max(0, 1-5) % 3 != 2 and (5-1) % 3 != 2,
          "signo o truncamiento")
    a = {2: 0, 3: 0}
    kappa = mass(a) - Q(4, 30)
    first, last = (scores(a, v, 30) for v in ((1, 0), (0, 1)))
    check_pick(first, 1, kappa)
    check_pick(last, 1, kappa)
    check(all(min(x, y) < kappa for x, y in zip(first, last)), "índice universal")
    check(Q(max(scores(a, (1,)*6, 30)), 12) < kappa, "masa total 1/2")
    signed = (-1, 0, -2, 0, -2, 0, 0, 0, -1, 0, 1, 0, 1, 0, 5)
    b = {2: 0, 3: 0, 5: 0}
    check(sum(signed) == 1 and mass(b) - Q(9, 14) == Q(1, 42), "datos con signo")
    check(scores(b, signed, 14) == [-2, 0, -2] + [0]*11, "pesos con signo")
    c = {2: 0, 4: 1}
    check(mass(c) - Q(4, 20) == Q(1, 20) and max(scores(c, (1,), 20)) == 0,
          "módulos no coprimos")
    example = scores({2: 8, 3: 8}, (1, 0, 0, 0, 1), 13)
    check(example == [2 if j in (3, 5, 9, 11) else 0 for j in range(1, 14)],
          "ejemplo del autor")


def bridge():
    # Un caso admisible para la interfaz de B-234 y el recorte de B-236.
    n, h = 200, 160
    a = {7: 721, 11: 4, 13: 0}
    old = {**a, 17: 33, 19: 23}
    new = {5: 7}
    full = {**old, **new}
    check(all(n**9 < p**25 and p <= n for p in a), "admisibilidad")
    v = tuple((m*m + 3*m + 1) % 11 for m in range(1, n+1))
    total = sum(v)
    cap = Q(max(v), total)
    kappa = mass(a) - Q(len(a)**2, h)
    check(kappa == Q(911, 160160), "κ de enlace", kappa)
    values = scores(a, v, h)
    j = check_pick(values, total, kappa)
    charge = Q(sum(w*max(0, degree(a, m, j)-1) for m, w in enumerate(v, 1)), total)
    check(kappa**2 <= charge * (cap*len(a)**3 + 2*kappa), "exceso", j)
    holes = {m for m in range(1, n+1) if degree(full, m, 0) == 0}
    moved = {m for m in range(1, n+1) if degree(full, m, j) == 0}
    check({m-j for m in moved if m > j} <= holes, "borde izquierdo", j)
    check(Q(sum(v[m-1] for m in moved), total) <= cap * (len(holes) + h),
          "peso de huecos trasladados", j)
    old_bound = 0
    moved_load = 0
    for p, r in full.items():
        prices = [sum(v[t-1::p]) for t in range(1, p+1)]
        actual = sum(w for m, w in enumerate(v, 1) if (r + j) % p == m % p)
        check(actual == prices[(r+j-1) % p] <= max(prices), "precio", p, j)
        moved_load += actual
        if p in old:
            old_bound += max(prices)
    new_bound = sum((n + p - 1) // p for p in new)
    check(old_bound < total, "precio de las antiguas")
    check(1 - cap*(len(holes) + j) + charge <= Q(moved_load, total)
          <= Q(old_bound, total) + cap*new_bound, "comparación a peso fijo")
    check(kappa**2 < cap * (len(holes) + h + new_bound) * (cap*len(a)**3 + 2*kappa),
          "cota finita con huecos")
    return j, charge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="omitir la diagonal recíproca")
    options = parser.parse_args()
    try:
        uniform_example(options.self_test)
        if options.self_test:
            print("Mutación sin detectar")
            return 11
        boundaries()
        j, charge = bridge()
        assignments, tests, positive = exhaustive()
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    print(f"CONTROL_OK asignaciones={assignments} casos={tests} κ_positivo={positive} "
          f"enlace_j={j} exceso={charge}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
