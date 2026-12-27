"""B-283. Controles exactos del punto fijo, del recorte y de la entrada común."""
import argparse
from fractions import Fraction as F
from itertools import product
from math import factorial, prod


class Violation(Exception):
    """Un cálculo no reprodujo la identidad que se ensaya."""


def need(ok, *info):
    if not ok:
        raise Violation(" ".join(map(str, info)))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def quad(mat, v):
    return dot(v, [dot(row, v) for row in mat])


def gram(rows):
    return [[dot(a, b) for b in rows] for a in rows]


def traceprod(a, b):
    return sum(dot(x, y) for x, y in zip(a, b, strict=True))


def powers():
    u, v, b, c, d, alpha, r, s = [F(i, 1000) for i in
                                  (368, 370, 372, 380, 390, 998, 374, 377)]
    need(u * sum(F(1, factorial(j)) for j in range(8)) > 1, "1/e", u)
    need(u < v < b < r < s < c < d < alpha / 2 < F(1, 2), "bandas")
    beta, theta = alpha - 2 * b, 3 * v - 1
    rho = min(2 * min(u, r), alpha, 1 + alpha - 2 * (v + max(d, s)))
    k, eps = F(9, 1000), F(1, 1000)
    need(theta > 0 and v < F(3, 8) and rho > s, "margen", rho)
    need(k - r + theta <= -beta - eps, "presupuesto", k, beta, theta)
    need(2 * theta < min(2 * r, alpha) and 2 * s < alpha, "cola", theta)
    return tuple(str(x) for x in (beta, theta, rho, r - beta - theta))


def fixed_data(n, rows, sets, cap, vectors, mutate):
    """Comprueba exactamente la condición variacional por una diagonal."""
    dim = len(vectors)
    cov = gram(vectors)
    q = [quad(cov, row) for row in rows]
    masses = {p: F(p, n) * sum(min(q[x], cap) for x in idx)
              for p, idx in sets.items()}
    w = []
    for x, v in enumerate(q):
        lam = F(1) if v <= cap else F(cap, v)
        if mutate:
            lam = F(1)
        w.append(lam * sum(F(1, n) / (1 + masses[p])
                           for p, idx in sets.items() if x in idx))
    mat = [[sum(z * row[i] * row[j] for z, row in zip(w, rows, strict=True))
            for j in range(dim)] for i in range(dim)]
    diagonal = [dot(cov[i], mat[i]) for i in range(dim)]
    total = sum(diagonal)
    tested = strict = 0
    for v in product(range(-2, 3), repeat=dim):
        upper = dot(diagonal, [x * x for x in v])
        cost = quad(mat, v)
        need(cost <= upper, "diagonal del punto fijo", v, cost, upper)
        strict += cost < upper
        tested += 1
    counted = sum(h / (p * (1 + h)) for p, h in masses.items())
    need(total == counted == traceprod(mat, cov), "traza normalizada", total, counted)
    # Todo subconjunto se contrasta con su propio grado, incluidas las colisiones.
    removed = [x for x, v in enumerate(q) if v > cap]
    count = 0
    for mask in product((0, 1), repeat=len(sets)):
        selected = [p for p, bit in zip(sets, mask, strict=True) if bit]
        bound = max((masses[p] for p in selected), default=0)
        degree = [sum(x in sets[p] for p in selected) for x in range(len(rows))]
        need(cap * sum(degree[x] for x in removed) <= n * bound,
             "sitios retirados", selected)
        for v in product((-1, 0, 1), repeat=dim):
            out = [dot(row, v) ** 2 for row in rows]
            left = sum(degree[x] * y for x, y in enumerate(out) if x not in removed)
            right = n * (1 + bound) * dot(diagonal, [x * x for x in v])
            need(left <= right, "certificado", selected, v)
            per = sum(F(1, n) * sum(min(out[x], cap) for x in sets[p]) for p in selected)
            need(n * per == dot(degree, [min(y, cap) for y in out]), "multiplicidad")
            need(n * per <= right + cap * sum(degree[x] for x in removed),
                 "dirección de regreso")
            count += 1
    return q, masses, (tested, strict, count)


def tests_gram(mutate):
    # Dos direcciones opuestas en los términos no diagonales.
    rows = [(F(1), F(1)), (F(2, 3), F(-2, 3))]
    vectors = [(1, 0), (0, 1)]
    first = fixed_data(8, rows, {3: (0,), 2: (1,)}, 1, vectors, mutate)[2]
    # Gram de rango dos. Las tres diferencias tienen cuadrado 3.
    a = F(1, 2)
    vectors = [(1, 0, 0, 0), (-a, a, a, a), (-a, -a, -a, -a)]
    rows = [(1, -1, 0), (0, 1, -1), (-1, 0, 1), (a, a, a)]
    sets = {2: range(4), 3: range(4)}
    totals = [0, 0, 0]
    rounded = [0, 0, 0, 0]
    for cap in (1, 2, 3, 4):
        q, masses, checks = fixed_data(8, rows, sets, cap, vectors, False)
        need(q == [3, 3, 3, 0], "energías del triángulo", q)
        totals = [x + y for x, y in zip(totals, checks, strict=True)]
        # Parte determinista del redondeo, sin sustituir una gaussiana por la malla.
        t, scale = F(1, 2), 2
        for g in product((-3, -1, 0, 1, 3), repeat=4):
            raw = [dot(v, g) for v in vectors]
            bounded = [max(-scale, min(scale, x)) for x in raw]
            values = [dot(row, raw) for row in rows]
            projected = [dot(row, bounded) for row in rows]
            for p, idx in sets.items():
                score = masses[p]
                bad = F(p, 8) * sum(min(q[i], cap) for i in idx
                                    if values[i] ** 2 < t * t * q[i])
                err = F(p, 8) * sum((values[i] - projected[i]) ** 2 *
                                     (1 if q[i] <= cap else F(cap, q[i])) for i in idx)
                if score < 1:
                    rounded[0] += 1
                elif 2 * bad > score:
                    rounded[1] += 1
                elif 64 * err > t * t * (1 + score):
                    rounded[2] += 1
                else:
                    rounded[3] += 1
                    result = F(p, 8) * sum(min(projected[i] ** 2, scale ** 2 * cap)
                                           for i in idx)
                    need(4 * result >= t * t * score, "redondeo", g, cap, p)
    need(min(rounded) > 0, "ramas sin observar", rounded)
    return first, tuple(totals), tuple(rounded)


def divisors(q):
    return [d for d in range(1, q + 1) if q % d == 0]


def kernels(radius, limit):
    div = {q: divisors(q) for q in range(1, limit + 1)}
    mob = {1: 1}
    for q in range(2, limit + 1):
        mob[q] = -sum(mob[d] for d in div[q] if d < q)
    weight = {q: min(limit - q, 4) for q in div}
    coeff = {d: d * sum(mob[l] * weight[l * d] for l in range(1, limit // d + 1))
             for d in div}
    kernel = {}
    for h in range(1 - radius, radius):
        ram = {}
        for q in div:
            ram[q] = (q if h % q == 0 else 0) - sum(ram[d] for d in div[q] if d < q)
        first = sum(ram[q] * weight[q] for q in div)
        second = sum(c for d, c in coeff.items() if h % d == 0)
        need(first == second, "Ramanujan", h, first, second)
        kernel[h] = (radius - abs(h)) * first
    return kernel


def rows_kernel():
    n, radius = 1507, 136
    kernel = kernels(radius, 12)
    masses = {h: val * val for h, val in kernel.items() if h}
    total = sum(masses.values())
    need(total > 0 and kernel[0] != 0, "diagonal del núcleo")
    low = {7: 2, 11: 4}
    high = {13: 0, 17: 8}
    rset = {19: 1, 23: 2, 29: 5}
    classes = low | high | rset
    def hits(x, group):
        return sum(x % p == z for p, z in group.items())
    sites = range(1, n + 1)
    simple = [y for y in sites if hits(y, low) and hits(y, classes) == 1]
    central = range(radius, n + 2 - radius)
    targets = [x for x in central if hits(x, rset)]
    matrix = [[kernel.get(x - y, 0) for y in simple] for x in targets]
    good = overlap = 0
    # Dos evaluaciones, por sitio y por denominador de cada pareja.
    labels = [(p, q, next(x for x in range(p * q)
                         if x % p == low[p] and x % q == z))
              for p in low for q, z in classes.items() if p != q]
    def residue_sum(q, value):
        return sum(masses.get(h, 0) for h in range(value % q - radius // q * q - q,
                                                   radius, q))
    for x, row in zip(targets, matrix, strict=True):
        direct = sum(m * hits(x - h, low) * (2 - hits(x - h, classes))
                     for h, m in masses.items())
        crt = sum(residue_sum(p, x - z) for p, z in low.items()) - sum(
            residue_sum(p * q, x - z) for p, q, z in labels)
        need(direct == crt and direct <= dot(row, row), "simples y parejas", x)
        need(dot(row, row) == sum(masses[x - y] for y in simple if x - y in masses),
             "energía local", x)
        overlap += hits(x, rset) > 1
        good += 8 * dot(row, row) >= total
    need(0 < good < len(targets) and overlap > 0, "casos del núcleo", good, overlap)
    # La misma variable de un sitio compartido interviene en las dos filas.
    amplitudes = [1 + (x % 5) for x in targets]
    table = gram(matrix)
    checks = strict = 0
    limit = 8
    for turn in range(9):
        signs = [(x * x + 7 * turn * x + 3 * turn) % (2 * limit + 1) - limit
                 for x in targets]
        desired = [a * z for a, z in zip(amplitudes, signs, strict=True)]
        adj = [dot(col, desired) for col in zip(*matrix, strict=True)]
        for i, row in enumerate(matrix):
            out = dot(row, adj)
            need(out == dot(table[i], desired), "adjunto", i)
            slope = table[i][i] * amplitudes[i]
            offset = out - slope * signs[i]
            threshold = total // 4
            short = sum(abs(offset + h * slope) < threshold
                        for h in range(-limit, limit + 1))
            need(slope > 0 and short * slope <= 2 * threshold + slope,
                 "intervalo condicional", targets[i], short, slope)
            strict += 0 < short < 2 * limit + 1
            checks += 1
    need(strict > 0, "ausencia de intervalos intermedios")
    return len(simple), len(targets), overlap, good, checks, strict


def covariance():
    # Promedio sobre todas las tablas de tres clases por CRT.
    primes = (3, 5, 7)
    size = prod(primes)
    points = range(size)
    table = [int((z % 3 == 0) + (z % 5 == 0) == 1 and z % 7 != 0) for z in points]
    count = sum(table)
    supports = [tuple(p for p, bit in zip(primes, mask, strict=True) if bit)
                for mask in product((0, 1), repeat=3)]
    def coefficient(active):
        # Un cero entre las dos coordenadas bajas, las otras dos no nulas.
        return sum(prod((-1 if p in active else p - 1) for p in primes if p != low)
                   for low in (3, 5))
    coeff = {ss: coefficient(ss) for ss in supports}
    norm = sum(c * c * prod(p - 1 for p in ss) for ss, c in coeff.items())
    need(coeff[()] == count and norm == size * count, "masa y Parseval", count, norm)
    cov = []
    for h in points:
        direct = size * sum(table[z] * table[(z + h) % size] for z in points) - count ** 2
        spectral = sum(c * c * prod(p * (h % p == 0) - 1 for p in ss)
                       for ss, c in coeff.items() if ss)
        need(direct == spectral, "covarianza por lista", h, direct, spectral)
        cov.append(spectral)
    need(sum(cov) == 0 and max(cov) > 0, "centrado", cov[0])
    radius, n = 16, 317
    kernel = kernels(radius, 8)
    def degree(x):
        return (x % 11 == 1) + (x % 13 == 3)
    weighted = tested = doubles = 0
    for x in range(radius, n + 2 - radius):
        if not degree(x):
            continue
        row = [(y, kernel[x - y] * ((5 * y + 3) % 7 - 3))
               for y in range(x - radius + 1, x + radius) if not degree(y)]
        energy = sum(sum(a * (size * table[(y - z) % size] - count) for y, a in row) ** 2
                     for z in points)
        spectral = sum(a * b * cov[(y - t) % size] for y, a in row for t, b in row)
        need(energy == size * spectral, "energía tras modular", x)
        weighted += degree(x) * energy
        doubles += degree(x) == 2
        tested += 1
    need(weighted > 0 and doubles > 0, "energía ponderada", weighted, doubles)
    return count, len(cov), len(supports) - 1, tested, doubles


def masks():
    # Promedio exhaustivo de perturbaciones binarias de los simples de A.
    radius, n = 11, 59
    kernel = kernels(radius, 6)
    classes = {5: 1, 7: 2, 11: 3, 13: 4}
    def active(x):
        return [p for p, z in classes.items() if x % p == z]
    low = [x for x in range(1, n + 1) if active(x) == [5]]
    high = [x for x in range(1, n + 1) if active(x) == [7]]
    targets = [x for x in range(radius, n + 2 - radius)
               if 11 in active(x) or 13 in active(x)]
    den = 4
    keep = [1 + x % 3 for x in low]
    normalizer = den ** len(low)
    moments = [[0, 0] for x in targets]
    count = seen = 0
    for bits in product((0, 1), repeat=len(low)):
        w = 1
        for bit, k in zip(bits, keep, strict=True):
            w *= k if bit else den - k
        seen += w
        for i, x in enumerate(targets):
            out = 5 * sum(kernel.get(x - y, 0) * bit
                          for y, bit in zip(low, bits, strict=True)) - 7 * sum(
                              kernel.get(x - y, 0) for y in high)
            moments[i][0] += w * out
            moments[i][1] += w * out * out
        count += 1
    need(seen == normalizer, "ley de las máscaras", seen)
    for x, (m1, m2) in zip(targets, moments, strict=True):
        v = [5 * kernel.get(x - y, 0) for y in low]
        mean = dot(v, keep) - den * 7 * sum(kernel.get(x - y, 0) for y in high)
        var = sum(a * a * k * (den - k) for a, k in zip(v, keep, strict=True))
        need(den * m1 == normalizer * mean, "esperanza de la máscara", x)
        need(den ** 2 * m2 == normalizer * (mean ** 2 + var), "varianza de la máscara", x)
    return len(low), len(high), len(targets), count


def partitions():
    # Promedio exhaustivo de (26), con diagonal de entrada variable.
    primes = {3: 1, 5: 4, 7: 0}
    radius, n = 15, 75
    kernel = kernels(radius, 7)
    sites = (19, 28, 34, 35, 39, 43, 49)
    labels = [(p, x) for p, r in primes.items() for x in sites if x % p == r]
    inputs = [y for y in range(1, n + 1) if all(y % p != r for p, r in primes.items())]
    coeff = {(x, t): sum((6 // (y % 3 + 1)) * kernel.get(x - y, 0) *
                         kernel.get(t - y, 0) for y in inputs)
             for x in sites for t in sites}
    coverage = {(p, x, q, t): 0 for p, x in labels for q, t in labels}
    trials = strict = 0
    for marks in product((0, 1), repeat=len(primes) + len(sites)):
        first = dict(zip(primes, marks[:len(primes)], strict=True))
        before = dict(zip(sites, marks[len(primes):], strict=True))
        rows = [(p, x) for p, x in labels if first[p] and before[x]]
        cols = [(p, x) for p, x in labels if not first[p] and not before[x]]
        total = 0
        for p, x in rows:
            for q, t in cols:
                coverage[p, x, q, t] += 1
                total += coeff[x, t] ** 2
        dl = {x: sum(first[p] for p, r in primes.items() if x % p == r) for x in sites}
        dr = {x: sum(1 - first[p] for p, r in primes.items() if x % p == r) for x in sites}
        compressed = sum(dl[x] * dr[t] * coeff[x, t] ** 2 for x in sites if before[x]
                         for t in sites if not before[t])
        need(total == compressed, "compresión por sitios", marks)
        strict += total > 0
        trials += 1
    same_prime = same_site = disjoint = 0
    for (p, x, q, t), seen in coverage.items():
        need(16 * seen == trials * (p != q and x != t),
             "partición simultánea", p, x, q, t, seen)
        if p == q:
            same_prime += 1
        elif x == t:
            same_site += 1
        else:
            disjoint += 1
    need(min(strict, same_prime, same_site, disjoint) > 0, "partición degenerada")
    return trials, strict, same_prime, same_site, disjoint


def trace_words():
    # Matrices simétricas no conmutativas, con productos ordenados.
    data = [(j - 2, j % 3 - 1, j % 3 - 1, 1 - j % 4) for j in range(6)]
    def multiply(left, right):
        a, b, c, d = left
        w, x, y, z = right
        return (a*w + b*y, a*x + b*z, c*w + d*y, c*x + d*z)
    def sixth(row):
        sq = multiply(row, row)
        cube = multiply(sq, row)
        result = multiply(cube, cube)
        return result[0] + result[3]
    words = [0] * 7
    absolute = [0] * 7
    for indices in product(range(len(data)), repeat=6):
        result = (1, 0, 0, 1)
        for i in indices:
            result = multiply(result, data[i])
        value = result[0] + result[3]
        words[len(set(indices))] += value
        absolute[len(set(indices))] += abs(value)
    need(absolute[6] > abs(words[6]) > 0, "signos de las sextuplas", words, absolute)
    checked = 0
    for j in range(7):
        total = 0
        for bits in product((0, 1), repeat=6):
            row = tuple(dot(coeff, bits) for coeff in zip(*data, strict=True))
            total += sixth(row) * j ** sum(bits) * (6 - j) ** (6 - sum(bits))
        expected = sum(a * j ** k * 6 ** (6 - k) for k, a in enumerate(words))
        need(total == expected, "interpolación en selectores", j, total, expected)
        checked += 1
    return checked, words[6], absolute[6], sum(words)


def center():
    primes = (11, 13, 17, 19, 23)
    n, origin = 2301, 1151
    need(n < primes[0] ** 3 * 2, "tamaño del ensayo")
    degrees = [sum((x - origin) % p == 0 for p in primes) for x in range(1, n + 1)]
    need(degrees[origin - 1] == len(primes) and max(
        d for x, d in enumerate(degrees, 1) if x != origin) == 2, "centro único")
    pairs = sum(d * (d - 1) for d in degrees)
    counted = sum(1 + (n - origin) // (p * q) + (origin - 1) // (p * q)
                  for p in primes for q in primes if p != q)
    need(pairs == counted, "centro y recuento por parejas")
    return len(primes), pairs, sum(d == 2 for d in degrees)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        exponents = powers()
        data = tests_gram(args.self_test)
        other = covariance(), rows_kernel(), masks(), center(), partitions(), trace_words()
    except Violation as exc:
        print("VIOLATION:", exc)
        return 10
    print("CONTROL_OK exponentes", exponents, "Gram", data, "covarianza, núcleo, máscaras, centro, cortes, trazas", other)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
