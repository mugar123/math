#!/usr/bin/env python3
"""B-294. Contrastes enteros de residuos, dos ramas y orden de elección."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import gcd, isqrt, lcm, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def first(residue, modulus):
    return residue % modulus or modulus


def combine(x, p, y, q):
    """Representante positivo del resto chino, para módulos coprimos."""
    return first(x + p * ((y - x) * pow(p, -1, q) % q), p * q)


def rows(n, classes):
    labels = defaultdict(list)
    for p, a in classes.items():
        for i in range(first(a, p), n + 1, p):
            labels[i].append(p)
    return {i: tuple(s) for i, s in labels.items() if len(s) >= 2}


def d(labels, x):
    return max(0, len(labels.get(x, ())) - 1)


def check_original(n, labels, primes):
    # La agrupación ignora el tamaño del salto, la enumeración lo recorta.
    total = sum(len(s) * (len(s) - 1) for s in labels.values())
    loss = sum(len(s) - 1 for s in labels.values())
    sampled = multiple = nrow = success = 0
    for p in primes:
        points = {x: len(s) - 1 for x, s in labels.items() if p in s}
        sampled += sum(points.values())
        multiple += len(points)
        for limit in (5, 7):
            rs = [r for r in range(n // (p * limit) + 1, 2 * n // (p * limit) + 1)
                  if prime(r)]
            check(rs and min(rs) > max(primes), "intervalo vacío o pequeño", p)
            for r in (rs[0], rs[len(rs) // 2], rs[-1]):
                by_residue = defaultdict(list)
                for x in points:
                    by_residue[x % r].append(x)
                count = sum(points[x] for group in by_residue.values()
                            if len(group) > 1 for x in group)
                by_steps = sum(weight for x, weight in points.items()
                               if any(x + k * p * r in points
                                      for k in range(-limit, limit + 1) if k))
                check(count == by_steps, "ambigüedad", p, r, count, by_steps)
                check(all(x + p * r <= n or x - p * r >= 1 for x in points),
                      "borde de una letra", p, r)
                nrow += 1
                success += count
    check(sampled == total and loss <= multiple <= 2 * loss,
          "ley de cruces", sampled, total, loss, multiple)
    return nrow, sampled, multiple, success


def check_joint(n, labels, r, b):
    # Numeradores de la ley mu, con denominador común para los cuadrados.
    letters = (-2, -1, 1, 2)
    denominator = lcm(*range(1, len(b) + 1))
    raw = kept = diag = same = different = square = both = 0
    for x, s in labels.items():
        dx = len(s) - 1
        factor = dx * (denominator // len(s))
        totals = []
        for p in s:
            weights = []
            for k in letters:
                y = x + p * r * b[p] * k
                dy = d(labels, y)
                if dy:
                    check(1 <= y <= n and set(s).intersection(labels[y]) == {p},
                          "se conserva algo más que p", p, x, y)
                raw += dx * dy
                weights.append(dy if dy <= dx else 0)
            totals.append(sum(weights))
            diag += factor * sum(a * a for a in weights)
            same += factor * sum(a * c for a, c in permutations(weights, 2))
        good = sum(a > 0 for a in totals)
        both += good >= 2
        check(sum(totals) ** 2 <= good * sum(a * a for a in totals),
              "Cauchy por etiquetas", x, r, totals)
        different += factor * sum(a * c for a, c in permutations(totals, 2))
        kept += dx * sum(totals)
        square += factor * sum(totals) ** 2
    check(kept <= raw <= 2 * kept, "involución", kept, raw)
    check(square == diag + same + different and diag <= denominator * kept,
          "segundo momento", square, diag, same, different)
    return raw, kept, both, int(same > 0)


def check_two_rows(n, classes, labels, r, b, omit_common):
    # Se cuentan directamente las dos llegadas, y por separado las congruencias
    # de las etiquetas t y u. Una coincidencia t = u es posible.
    totals = [0, 0]
    ordered = sorted(permutations(classes, 2), key=lambda pair: pair != (131, 113))
    for p, q in ordered:
        c = combine(classes[p], p, classes[q], q)
        others = [t for t in classes if t not in (p, q)]
        for k, ell in ((2, 1), (-1, 2), (1, 1)):
            m, h = k * b[p], ell * b[q]
            direct = sum(d(labels, x + m * p * r) * d(labels, x + h * q * r)
                         for x in range(c, n + 1, p * q))
            counts = [0, 0]
            for t, u in product(others, repeat=2):
                if omit_common and t == u:
                    continue
                # Con la primera llegada y ambas etiquetas del origen,
                # el sitio x es único por p q t > n.
                x = combine(c, p * q, classes[t] - m * p * r, t)
                if x > n or not (1 <= x + m * p * r <= n and 1 <= x + h * q * r <= n):
                    continue
                j = (x - c) // (p * q)
                check((q * j + m * r - (classes[t] - c) * pow(p, -1, t)) % t == 0,
                      "primera congruencia", x, t)
                if (p * j + h * r - (classes[u] - c) * pow(q, -1, u)) % u:
                    continue
                if t == u:
                    check((m * p - h * q) % t == 0, "etiqueta compartida", p, q, t)
                counts[int(t == u)] += 1
            check(direct == sum(counts), "dos ramas", p, q, r, k, ell,
                  "directo", direct, "por congruencias", counts)
            for idx, value in enumerate(counts):
                totals[idx] += value
    return totals


def central_steps(n, classes, labels):
    # Dos ramas de una misma letra. El recuento para pasos enteros descarta
    # etiquetas antiguas y repetidas, pues un paso puede ser múltiplo de ellas.
    lower = n // (32 * max(classes))
    upper = 2 * n // (32 * max(classes))
    primes = {v for v in range(lower + 1, upper + 1) if prime(v)}
    direct = [0, 0]
    via_crt = [0, 0]
    for p, q in permutations(classes, 2):
        c = combine(classes[p], p, classes[q], q)
        others = [t for t in classes if t not in (p, q)]
        for j in range((n + 4 * p * q - 1) // (4 * p * q), n // (2 * p * q) + 1):
            x = c + p * q * j
            check(x + max(p, q) * upper <= n, "borde central", x)
            for r in range(lower + 1, upper + 1):
                y = set(labels.get(x + p * r, ())) - {p, q}
                z = set(labels.get(x + q * r, ())) - {p, q}
                direct[int(r in primes)] += len(y) * len(z) - len(y & z)
            for t, u in permutations(others, 2):
                v = (classes[t] - c) * pow(p, -1, t) - q * j
                w = (classes[u] - c) * pow(q, -1, u) - p * j
                r0 = combine(v, t, w, u)
                for r in range(r0, upper + 1, t * u):
                    if r > lower:
                        via_crt[int(r in primes)] += 1
    check(direct == via_crt and min(direct) > 0, "pasos centrales", direct, via_crt)
    return direct


def integer_examples(omit_common):
    n = 1_000_003
    primes = (109, 113, 127, 131, 137, 139, 149, 151)
    upper = max(primes)
    rs = [r for r in range(n // (32 * upper) + 1, n // (16 * upper) + 1) if prime(r)]
    check(all(map(prime, primes)) and prod(primes[:3]) > n and min(rs) > upper,
          "tamaños del ejemplo")
    x, r0 = 333_331, rs[0]
    # Dos ramas de 131 y 113 con compañero común 2*131 - 113 = 149.
    planted = {109: x, 113: x, 127: x + 262 * r0, 131: x, 137: x + 113 * r0,
               139: x + 131 * r0, 149: x + 262 * r0, 151: x}
    assignments = [planted, dict.fromkeys(primes, 0), dict.fromkeys(primes, 1),
                   {p: p // 3 + j * j for j, p in enumerate(primes)}]
    out = [0] * 10
    for j, classes in enumerate(assignments):
        labels = rows(n, classes)
        b = {p: 1 + (j == 3 and p < 130) for p in primes}
        original = check_original(n, labels, primes)
        for i, val in enumerate(original):
            out[i] += val
        for r in (rs[0], rs[len(rs) // 2], rs[-1]):
            joint = check_joint(n, labels, r, b)
            two = check_two_rows(n, classes, labels, r, b, omit_common)
            for i, val in enumerate((*joint, *two), 4):
                out[i] += val
    check(all(out) and out[4] > out[5], "ejemplos sin discriminación", out)
    return out, central_steps(n, planted, rows(n, planted))


def check_frequencies():
    count = 0
    for p, q, t, u in ((11, 13, 17, 19), (11, 23, 13, 17), (23, 11, 19, 13)):
        for a, m, h in product((1, 2, 6, 10), (1, -2, 3), (-1, 2, 5)):
            seen = set()
            for f, g in product(range(t), range(u)):
                mod = t * u
                value = a * (m * f * u + h * g * t)
                v = (value + mod // 2) % mod - mod // 2
                seen.add(v)
                left = a * m * h * (q * f * u + p * g * t)
                right = (h * q - m * p) * v * pow(u, -1, t) * u + m * p * v
                check((left - right) % mod == 0 and ((v == 0) == (f == g == 0)),
                      "inversión de frecuencias", t, u, f, g, v)
                count += 1
            check(len(seen) == mod, "frecuencias repetidas", t, u)
    return count


def check_correlations():
    # Identidad completa de autocorrelación asociada a (8).
    m = 83
    qs = (11, 13, 17, 19)
    scale = prod(qs)
    f = [sum(i % q == j for j, q in enumerate(qs)) for i in range(m)]
    g = [scale * k - sum(scale // q for q in qs) for k in f]
    h = [int(k > 0) for k in f]

    def corr(a, b, v):
        return sum(a[i] * b[i + v] for i in range(max(-v, 0), min(m, m - v)))

    shifts = range(1 - m, m)
    left = sum(corr(g, h, v) ** 2 for v in shifts)
    right = sum(corr(g, g, v) * corr(h, h, v) for v in shifts)
    check(left == right > 0, "correlación", left, right)
    return left


def check_sieve():
    z = 25
    ps = [q for q in range(2, z + 1) if prime(q)]
    ds = [d for d in range(1, z + 1) if all(d % (q * q) for q in ps)]
    phi = {d: sum(gcd(i, d) == 1 for i in range(1, d + 1)) for d in ds}
    mob = {d: (-1) ** sum(d % p == 0 for p in ps) for d in ds}
    mass = sum(Fraction(1, phi[d]) for d in ds)
    y = {d: mob[d] / (phi[d] * mass) for d in ds}
    weights = {d: d * sum(y[t] * mob[t // d] for t in ds if t % d == 0) for d in ds}
    check(weights[1] == 1 and all(abs(weights[d]) <= d for d in ds),
          "pesos de criba")
    for a in ds:
        check(sum(weights[d] / d for d in ds if d % a == 0) == y[a],
              "inversión de la criba", a)
    pair = sum(weights[d] * weights[t] / lcm(d, t) for d, t in product(ds, repeat=2))
    check(pair * mass == 1, "principal de criba", pair)
    return mass.numerator, mass.denominator


def affine_examples():
    # En F_7^19 se recorren V1 y W2 y todas las cifras de los pasos.
    q = 7
    group = (1, 3, 4)
    letters = (-2, -1, 1, 2)
    digits = list(product(range(1, q), range(q)))

    def form(v, w):
        return sum(v[i] * w[i + 1] - v[i + 1] * w[i] for i in (0, 2, 4)) % q

    def labels(site):
        u, v, w, y, z = site
        found = set()
        for t in group:
            code = tuple((a + t * b + t * t * c) % q for a, b, c in zip(u, v, w))
            if (y + t * z - form(code, w)) % q == 0:
                found.add((t, code))
        return found

    def step(site, label, b, z, k):
        u, v, w, y, z0 = site
        t, code = label
        dv = (1, 0, 0, 0, 0, 0)
        dw = (0, b, 0, 0, 0, 0)
        du = (-t, -t * t * b, 0, 0, 0, 0)
        dz = t + z
        dy = form(code, dw) - t * dz

        def plus(a, delta):
            return tuple((i + k * j) % q for i, j in zip(a, delta))

        return plus(u, du), plus(v, dv), plus(w, dw), (y + k * dy) % q, (z0 + k * dz) % q

    tested = winners = pairs = 0
    by_digit = defaultdict(int)
    for v1, w2 in product(range(q), repeat=2):
        u = (1, 2, 3, 1, 5, 0)
        v = (v1, 3, 2, 4, 6, 5)
        w = (4, w2, 0, 3, 1, 2)
        site = (u, v, w, form(u, w), form(v, w))
        old = labels(site)
        check(len(old) == len(group), "raíz afín", site)
        prior = defaultdict(int)
        simultaneous = defaultdict(int)
        for b, z in digits:
            chosen = []
            seen = set()
            for label, k in product(old, letters):
                t = label[0]
                new = labels(step(site, label, b, z, k))
                check(old & new == {label}, "etiquetas antiguas", t, k, b, z)
                check(not (seen & (new - old)), "compañera repetida", t, k, b, z)
                seen.update(new - old)
                actual = len(new) > 1
                check(actual == (t == (b * (v1 + k) + w2 - z) % q),
                      "valor de t", b, z, t, k)
                tested += 1
                if actual:
                    winners += 1
                    chosen.append((t, k))
                    prior[t, k] += 1
                    by_digit[b, z, t, k] += 1
            for key in permutations(chosen, 2):
                simultaneous[key] += 1
                pairs += 1
        check(all(prior[t, k] == q - 1 for t, k in product(group, letters)),
              "elección previa", v1, w2)
        for (t, k), (a, ell) in permutations(product(group, letters), 2):
            check(simultaneous[(t, k), (a, ell)] == int(t != a and k != ell),
                  "dos éxitos afines", t, k, a, ell)
    check(all(by_digit[b, z, t, k] == q for (b, z), t, k in product(digits, group, letters)),
          "media en una consulta dada")
    return tested, winners, pairs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true",
                        help="Omitir al compañero común en las dos congruencias")
    args = parser.parse_args()
    integer = integer_examples(args.self_test)
    print("CONTROL_OK enteros", integer, "armónicos", check_frequencies(),
          "correlación", check_correlations(), "criba", check_sieve(),
          "afín", affine_examples())


if __name__ == "__main__":
    main()
