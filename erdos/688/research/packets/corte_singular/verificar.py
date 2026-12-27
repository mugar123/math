"""B-290. Contrastes enteros de las cotas, la proyección y las dos reparaciones."""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, lcm, prod


class Violation(Exception):
    """Fallo de una identidad o una cota en una prueba finita."""


def need(test, *args):
    if not test:
        raise Violation(" ".join(map(str, args)))


def exponents():
    a, az, r, rz, c, d, v, b, alpha, sigma, tau, zeta, shift = map(
        Q, (".3682", ".3692", ".374", ".377", ".38", ".39", ".370", ".372",
            ".998", ".1085", ".0007", ".010", ".04"))
    beta = alpha - 2 * b
    theta = 3 * v - 1
    e0 = sum(Q(1, factorial(i)) for i in range(10))
    need(1 / e0 < a < az < v < b < r < rz < c < d < alpha / 2 < Q(1, 2),
         "franjas", a, az)
    need(3 * az - 1 < sigma < theta and 4 * beta > 1, "presupuesto", beta, theta)
    need(Q(".49") - sigma - Q(".005") > az and beta + shift < a,
         "partición y muestras")
    need(az + tau < v and c + tau > b and r + tau > b, "modular")
    gamma = 2 * (v - tau)
    dim = 1 - alpha + 2 * shift
    waves = 1 - alpha + 2 * tau
    small = 2 * gamma / 5
    large = 3 * gamma / 5 + zeta
    saving = 1 - dim - large - 2 * shift - (1 - alpha) - rz
    need(small > Q(".29") and large + tau < Q(".46") and Q(".46") + b < alpha,
         "períodos", small, large)
    need(1 - alpha < Q(".003") < waves < dim and saving > 0, "rangos", saving)
    need(gamma + zeta + waves + max(2 * tau, 1 - alpha) < 1, "Gram")
    need(3 * a > 1 and 2 * d < 1 and zeta < 1 - 2 * d, "ternas y pasos")
    need(2 * az + rz - 1 == Q(".1154") and 2 * rz < 1,
         "resonancias")
    low = [(y - x) / y for x, y in ((a, az), (r, rz), (c, d))]
    high = [(y - x) / x for x, y in ((a, az), (r, rz), (c, d))]
    witness = low[0] * (low[1] + 2 * low[2]) / sum(high)
    need(witness > Q(1, 250) and sum(high) < Q(1, 10), "umbral", witness)
    need(1 - 2 * az == Q(".2616") and low[0] / 4 > Q(1, 2000)
         and (1 + high[0]) / 16 < Q(1, 2), "índice de Toeplitz")
    need(high[1] / 20 < Q(1, 1000), "compresión")
    for x, y, z in (low, high):
        bias = (x - z) / (x + y + z)
        need((1 - bias) * x - (1 + bias) * z - bias * y == 0,
             "testigo dual", bias)
        need((1 - bias) * x == x * (2 * z + y) / (x + y + z), "valor dual")
    return tuple(map(str, (waves, dim, saving, witness)))


def kink():
    """Una suma oscilante y una suma de términos positivos, por separado."""
    cases = 0
    for m in range(1, 161):
        lhs = -2 * sum(j * (1, 0, -1, 0)[j % 4] * comb(2 * m, m + j)
                       for j in range(1, m + 1))
        rhs = 0
        for u in range(1, m // 2 + 1):
            central = comb(2 * u - 2, u - 1)
            need(4 * u * central * central >= 16 ** (u - 1),
                 "coeficiente central", m, u)
            rhs += comb(m, 2 * u) * central * (2 ** (m - 2 * u + 2))
            cases += 1
        need(lhs == rhs, "salto de pendiente", m, lhs, rhs)
        if m > 1:
            need(64 * m * lhs * lhs >= 2 ** (4 * m), "cota inferior", m)
    return cases


def bit_sign(x, y):
    return 1 - 2 * ((x & y).bit_count() % 2)


def weight(c, high):
    q = Q(7, 10000) + Q(7386, 10000) * Q(c, 64) + Q(high, 100)
    return min(Q(1), max(Q(0), (Q(372, 1000) - q) * 500))


def binary_model():
    """Código concreto. Evalúa el operador en el grupo de los 64 síndromes."""
    rows = (595595751414591271, 9606456706894877637, 12370100157970740261,
            10939372155916369878, 7332782421316839294, 18440808730033612346)
    words = [0]
    for row in rows:
        words += [x ^ row for x in words]
    sizes = [x.bit_count() for x in words]
    need(len(set(words)) == 64 and 5 * min(sizes[1:]) >= 128
         and 5 * max(sizes) <= 192, "distancias del código")
    null = sum(all(bit_sign(w, r) == 1 for r in rows[:5]) for w in words[:32])
    need(null <= 4, "núcleo", null)
    for x in words[:32]:
        for y in words[:32]:
            left = ((x ^ y).bit_count() - x.bit_count()) % 4
            right = (y.bit_count() + 2 * ((x & y).bit_count() % 2)) % 4
            need(left == right, "fase de dos palabras", x, y)
    raw = [(1, 0, -1, 0)[(s - 32) % 4] for s in sizes[:32]]
    spectral = [weight(c, j >> 5) for j, c in enumerate(sizes)]
    start = sum(t * a for t, a in zip(raw, spectral[:32]))
    need(start > 0, "signo del testigo", start)
    # El testigo real es raw_transform / (2 sqrt(32)).
    raw_transform, g, kernel = [], [], []
    for x in range(64):
        f = sum(a * bit_sign(x, j) for j, a in enumerate(raw))
        v = Q(sum(bit_sign(x, j) for j in range(64)), 8)
        need(f * f <= 4 * 32 and v == (8 if x == 0 else 0), "amplitudes", x)
        raw_transform.append(f)
        g.append(v)
        kernel.append(sum(a * bit_sign(x, j) for j, a in enumerate(spectral)) / 64)
    out = [sum(kernel[x ^ y] * g[y] for y in range(64)) for x in range(64)]
    for j in range(64):
        actual = sum(bit_sign(x, j) * out[x] for x in range(64))
        need(actual == 8 * spectral[j], "proyección de frecuencia", j)
    pairing = sum(f * y for f, y in zip(raw_transform, out)) / 64
    need(8 * pairing == start, "producto con el testigo", pairing, start)
    energy = sum(x * x for x in out) / 64
    need(energy == sum(x * x for x in spectral) / 64, "energía", energy)
    return min(sizes[1:]), max(sizes), null, str(pairing), str(energy)


def residue_tests():
    primes = (3, 5, 7)
    masks = (0, 3, 5, 6)
    n = 4099
    signs = [[1 if (x + 1) % p <= p // 2 else -1 for x in range(p)]
             for p in primes]
    def character(code, x):
        return prod(signs[j][x % p] for j, p in enumerate(primes) if (code >> j) & 1)

    waves = {i: [character(i, x) for x in range(1, n + 1)] for i in masks}
    trials, bad = 0, 0
    for u in masks:
        for v in masks:
            index = u ^ v
            period = prod(p for j, p in enumerate(primes) if (index >> j) & 1)
            xy = [a * b for a, b in zip(waves[u], waves[v])]
            need(xy == waves[index] and xy[:-period] == xy[period:],
                 "producto y período", u, v)
            for p in (3, 5, 7, 11, 13, 17):
                table = [0] * p
                for pos, sign in enumerate(xy, 1):
                    table[pos % p] += sign
                err = max(abs(p * cnt - sum(xy)) for cnt in table)
                if gcd(period, p) == 1:
                    need(err <= p * period, "discrepancia coprima", p, period, err)
                    trials += 1
                elif err > p * period:
                    bad += 1
    need(bad > 0, "no se distinguieron los pasos no coprimos")
    translated = 0
    for d in (3, 5, 15, 21):
        for j in range(d):
            seen = set()
            for q in range(d, 90, d):
                for a in range(q):
                    if gcd(a, q) != 1:
                        continue
                    image = (Q(a, q) - Q(j, d)) % 1
                    need(q % image.denominator == 0 and image not in seen,
                         "restar una fracción", d, q, j, image)
                    seen.add(image)
                    translated += 1
    return trials, bad, translated


def rows_and_pairs(omit):
    """Se retiran ternas repetidas y se restituyen parejas y tamaños individuales."""
    n = 35011
    primes = (37, 41, 43, 47, 53, 59, 61, 67)
    pairs = list(combinations(primes, 2))
    original = {p: set(range(p, n + 1, p)) for p in primes}
    rows = {p: s.copy() for p, s in original.items()}
    supports = {1: (37, 41, 43), 2: (37, 41, 43), 3: (37, 41, 47, 53),
                4: (43, 47, 59, 61), 5: (37, 43, 53, 67), 6: (41, 47, 61, 67)}
    triples = Counter()
    for x, chosen in supports.items():
        for p in chosen:
            rows[p].add(x)
        triples.update(combinations(chosen, 3))
    rejected = {x for x, s in supports.items()
                if any(triples[t] > 1 for t in combinations(s, 3))}
    need(rejected == {1, 2}, "ternas repetidas", sorted(rejected))
    for x in rejected:
        for p in supports[x]:
            rows[p].discard(x)
    paid = 0
    for p, q in pairs:
        extra = len(rows[p] & rows[q]) - n // (p * q)
        slots = sorted(original[p] & original[q])
        need(0 <= extra <= len(slots), "reserva de parejas", p, q)
        if omit and (p, q) == pairs[0]:
            continue
        for x in slots[:extra]:
            rows[p].remove(x)
            rows[q].remove(x)
            paid += 1
    empty = iter(sorted(set(range(1, n + 1)) - set().union(*original.values())
                        - set(supports)))
    for p in primes:
        gap = n // p - len(rows[p])
        if gap < 0:
            candidates = original[p] - set().union(*(original[q] for q in primes if q != p))
            rows[p] -= set(sorted(candidates)[:-gap])
        else:
            rows[p].update(next(empty) for _ in range(gap))
        need(len(rows[p]) == n // p, "tamaño de fila", p, len(rows[p]))
    for p, q in pairs:
        got = len(rows[p] & rows[q])
        need(got == n // (p * q), "pareja sin restituir", p, q, got, n // (p * q))
    for p, q, r in combinations(primes, 3):
        need(len(rows[p] & rows[q] & rows[r]) <= 1, "repetición final", p, q, r)
    # Reconstrucción desde las marcas solas, sin usar la tabla de múltiplos.
    second = {p: {x for x, s in supports.items() if x not in rejected and p in s}
              for p in primes}
    supply = iter(range(max(supports) + 1, n + 1))
    for p, q in pairs:
        missing = n // (p * q) - len(second[p] & second[q])
        need(missing >= 0, "marca sobrada", p, q)
        for _ in range(missing):
            x = next(supply)
            second[p].add(x)
            second[q].add(x)
    for p in primes:
        second[p].update(next(supply) for _ in range(n // p - len(second[p])))
        need(len(second[p]) == n // p, "segunda fila", p)
    for p, q in pairs:
        need(len(second[p] & second[q]) == n // (p * q), "segunda pareja", p, q)
    for p, q, r in combinations(primes, 3):
        need(len(second[p] & second[q] & second[r]) <= 1, "segunda terna", p, q, r)
    degree_masks = [0] * (n + 1)
    for j, p in enumerate(primes):
        for x in rows[p]:
            degree_masks[x] |= 1 << j
    high = Counter(x for x in degree_masks if x.bit_count() >= 2)
    masks_second = Counter(sum((1 << j) for j, p in enumerate(primes) if x in second[p])
                           for x in range(1, n + 1))
    need(masks_second == Counter(degree_masks[1:]), "histogramas de las dos tablas")
    single_on_high = [sum(count for mask, count in high.items() if mask & (1 << j))
                      for j in range(8)]
    all_masks = range(256)
    sums = {}
    for u in all_masks:
        weights = [sum(count * (mask & u).bit_count() for mask, count in high.items()
                       if mask & (1 << j)) for j in range(8)]
        cols = []
        for j, p in enumerate(primes):
            recorded = sum(n // (p * q) if j != i else single_on_high[j]
                           for i, q in enumerate(primes) if u & (1 << i))
            need(recorded == weights[j], "matriz de parejas", u, p)
            cols.append(recorded)
        sums[u] = cols
    common = lcm(*primes)
    masses = [sum(common // p for j, p in enumerate(primes) if u & (1 << j))
              for u in all_masks]
    w = sum(count * (mask.bit_count() - 1) for mask, count in high.items())
    tol = (2 * w + len(primes) ** 2) * common ** 2 + n * sum(
        (common // p) ** 2 for p in primes)
    disjoint = 0
    sites = list(high)
    degrees = [[(mask & u).bit_count() for mask in sites] for u in all_masks]
    for u in all_masks:
        first = [x * high[s] for x, s in zip(degrees[u], sites)]
        for v in all_masks:
            value = sum(a * b for a, b in zip(first, degrees[v]))
            counted = sum(sums[u][j] for j in range(8) if (v >> j) & 1)
            need(value == counted, "subfamilias", u, v)
            need(abs(value * common ** 2 - n * masses[u] * masses[v]) <= tol,
                 "error cuadrático", u, v)
            if u and v and not (u & v):
                need(value > 0, "producto de masas", u, v)
                disjoint += 1
    return paid, len(high), sum(high.values()), w, disjoint


def resonances():
    """Compara dos polinomios en raíces de unidad, sin usar coma flotante."""
    p, q, r, z, n = 5, 7, 11, 4, 77
    d = p * q * r
    radius = d // n
    center = (n + 1) // 2
    need(radius * n == d and max(p * q, p * r, q * r) <= n, "ventana")
    inverses = [pow(d // m, -1, m) for m in (p, q, r)]
    direct, expanded = Counter(), Counter()

    def add(table, weight, phase, powers):
        # i^2 = -1 y 1 + X + ... + X^(m-1) = 0 en cada factor.
        if phase % 4 >= 2:
            weight = -weight
        axis = []
        for a, m in zip(powers, (p, q, r)):
            if a % m == m - 1:
                axis.append(range(m - 1))
                weight = -weight
            else:
                axis.append([a % m])
        for abc in product(*axis):
            table[abc, phase % 2] += weight

    def phase(m, i):
        return (i * i + m * i + 1) % 4 if i * 2 < m else -phase(m, m - i)

    centered = {}
    for i, l, j in product(range(1, p), range(1, q), range(1, r)):
        k = (i * q * r - l * p * r + j * p * q + d // 2) % d - d // 2
        need(k not in centered and gcd(k, d) == 1, "colisión", k)
        centered[k] = (i, l, j)
    count = 0
    for k in range(-(d // 2), 1 + d // 2):
        if gcd(k, d) != 1:
            need(k not in centered, "índice espurio", k)
            continue
        i, l, j = (k * inverses[0] % p, -k * inverses[1] % q, k * inverses[2] % r)
        need(centered.get(k) == (i, l, j), "orientación", k)
        if abs(k) < radius:
            count += 1
            h = k * center - j * p * q * z
            add(expanded, d * (radius - abs(k)), phase(p, i) - phase(q, l),
                [h * a for a in inverses])
    # Suma directa en el período d con el núcleo de Fejér de radio d/n.
    triangle = Counter(a - b for a in range(radius) for b in range(radius))
    for x in range(d):
        for h, freq in triangle.items():
            abc = [a * h * (x - center) for a in inverses]
            factor = freq * (r * (x % r == z) - 1)
            for i, l in product(range(1, p), range(1, q)):
                powers = (i * x + abc[0], -l * x + abc[1], abc[2])
                add(direct, factor, phase(p, i) - phase(q, l), powers)
    for i, l, j in product(range(1, p), range(1, p), range(r)):
        k = ((i - l) * q * r + j * p * q + d // 2) % d - d // 2
        need((abs(k) < radius) == (i == l and j == 0), "diagonal", i, l, j)
    norm = sum(abs(v) for v in direct.values())
    need(norm > 0 and direct == expanded, "suma resonante", norm)
    return len(centered), count, norm


def trace_removal():
    """Proyecciones de columnas sobre los subconjuntos de una base de signos."""
    m = 8
    gram = [[1 + sum((u * 17 + 3 * j + 4) % 13 for u in range(3)) if i == j
             else (i + j) % 3 for j in range(m)] for i in range(m)]
    residue = [[(i * j + 7 * i - j) % 5 - 2 for j in range(m)] for i in range(m)]
    perturb = [[gram[i][j] + residue[i][j] for j in range(m)] for i in range(m)]
    def inner(x, y):
        return sum(a * b for u, v in zip(x, y) for a, b in zip(u, v))

    def right(x, y):
        return [[sum(a * b for a, b in zip(u, v)) for v in y] for u in x]

    tests = 0
    for mask in range(1 << m):
        axes = [j for j in range(m) if (mask >> j) & 1]
        proj = [[sum(bit_sign(i, t) * bit_sign(j, t) for t in axes)
                 for j in range(m)] for i in range(m)]
        need(right(proj, proj) == [[m * e for e in row] for row in proj],
             "proyección", mask)
        pgram = right(gram, proj)
        removed = inner(perturb, pgram)
        rest = inner(perturb, gram) * m - removed
        need((removed - inner(gram, pgram)) ** 2 <= inner(residue, residue)
             * inner(pgram, pgram), "sustitución", mask)
        need(rest ** 2 <= inner(perturb, perturb) * (m * m * inner(gram, gram)
             - inner(pgram, pgram)), "resto de traza", mask)
        tests += 1
    return tests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    options = parser.parse_args()
    try:
        powers = exponents()
        identity = kink()
        code = binary_model()
        projection = residue_tests()
        three = resonances()
        traces = trace_removal()
        repair = rows_and_pairs(options.self_test)
    except Violation as issue:
        print("VIOLATION:", issue)
        return 10
    print("CONTROL_OK exponentes", powers, "pendiente", identity, "código", code,
          "residuos", projection, "resonancias", three, "trazas", traces, "filas", repair)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
