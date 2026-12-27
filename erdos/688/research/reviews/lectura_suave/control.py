"""Ensayos exactos e independientes de B-279. Solo biblioteca estándar."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
import sys


class Violation(Exception):
    """Una comparación matemática ha fallado."""


def check(ok, *msg):
    if not ok:
        raise Violation(*msg)


def primes(a, b):
    return [p for p in range(max(2, a + 1), b + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


@lru_cache(None)
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(None)
def trace(n, h):
    # Suma de las potencias h de las raíces primitivas de orden n.
    # Primero se cuentan todas las raíces, luego se quitan las de orden menor.
    return n * int(h % n == 0) - sum(
        trace(d, h % d) for d in divisors(n) if d < n)


def vanishes(v):
    # Traza del módulo al cuadrado. Cero equivale a anulación en la raíz.
    n = len(v)
    return sum(a * b * trace(n, (i - j) % n)
               for i, a in enumerate(v) if a
               for j, b in enumerate(v) if b) == 0


@lru_cache(None)
def dot_distribution(n, t):
    # Histograma de la suma de t productos independientes módulo n.
    if not t:
        return [1] + [0] * (n - 1)
    pairs = Counter(a * b % n for a, b in product(range(n), repeat=2))
    old = dot_distribution(n, t - 1)
    return [sum(c * old[(y - j) % n] for j, c in pairs.items())
            for y in range(n)]


def measures():
    mass = phases = strict = 0
    for n in (1, 4, 6, 8, 9, 12, 15, 18, 20, 24):
        for t in (0, 1, 2, 3):
            hist = dot_distribution(n, t)
            total = n ** (2 * t)
            check(sum(hist) == total, "masa de productos", n, t)
            for q in divisors(n):
                b = n // q
                for y in range(q):
                    v = sum(hist[y::q])
                    check(v == b ** (2 * t) * dot_distribution(q, t)[y],
                          "proyección de probabilidades", n, q, y, t)
                    mass += 1
                    for a in range(n):
                        err = [0] * n
                        for z in range(y, n, q):
                            err[-a * z % n] += q * hist[z]
                        strict += sum(bool(x) for x in err) > 1
                        for j in range(q):
                            den = n // gcd(n, a + j * b)
                            err[j * y * b % n] -= total // den ** t
                        check(vanishes(err), "fase levantada", n, t, q, y, a)
                        phases += 1
    check(strict > 0, "faltan fases distintas")
    return mass, phases, strict


def contrast():
    # Malla que integra exactamente los productos. Los valores se construyen
    # directamente sumando las parejas de índices del cuadrado de Dirichlet.
    modulus = 60
    phi = trace(modulus, 0)
    grid = range(modulus)

    def peak_table(n, weights):
        centres = Counter()
        for d, w in weights.items():
            for a in range(d):
                if gcd(a, d) == 1:
                    centres[a * (modulus // d)] += w
        base = [Counter((i - j) * z % modulus for i in range(n)
                        for j in range(n)) for z in grid]
        return [[sum(w * base[(x - c) % modulus][h]
                     for c, w in centres.items()) for h in grid] for x in grid]

    def cross(a, b):
        return sum(x * y for x, y in zip(a, b))

    def moments(n, weights):
        return {k: (n - abs(k)) * sum(w * trace(d, k % d)
                                       for d, w in weights.items())
                for k in range(1 - n, n)}

    count = pos = neg = projected = 0
    for n, b, w in [(23, 31, {1: -1, 2: 1, 3: 2, 4: 1, 5: -2}),
                    (27, 29, {1: 1, 2: -1, 3: -2, 4: 0, 5: 1})]:
        check(n + b - 2 < modulus and b >= n, "alias", n, b)
        psi = {3: 1, 5: 1}
        m = peak_table(n, w)
        p = peak_table(b, psi)
        a, c = moments(n, w), moments(b, psi)
        # Tr(zeta^i * Psi(x)) para i en la malla, sin reducir polinomios.
        tp = [[sum(p[x][j] * trace(modulus, (i + j) % modulus)
                   for j in grid) for i in grid] for x in grid]
        joint = sum(cross(m[x], tp[x]) for x in grid)
        predicted = sum(v * c[-h] for h, v in a.items())
        check(joint == phi * modulus * predicted, "producto", n, b)
        for q in divisors(modulus):
            s = modulus // q
            correction = sum(cross(m[x], tp[(x + j * s) % modulus])
                             for x in grid for j in range(q))
            known = sum(v * c[-h] for h, v in a.items() if h % q)
            val = q * joint - correction
            check(val == q * phi * modulus * known,
                  "contraste con media de fibra", n, b, q, val, known)
            count += 1
            pos += val > 0
            neg += val < 0
            projected += correction != q * phi * modulus * a[0] * c[0]
    check(pos and neg and projected, "contraste sin diversidad", pos, neg)
    return count, pos, neg, projected


def replicas():
    # Incluimos Q|h, fuera del rango de (26) y dentro del anexo B.
    removed = complete = 0
    for q in primes(1, 17):
        for h in range(1, 2 * q + 1):
            for a in range(h):
                if gcd(a, h) != 1:
                    continue
                actual = [i for i in range(q) if gcd(a + i * h, q * h) == 1]
                absent = None if h % q == 0 else -a * pow(h, -1, q) % q
                check(actual == [i for i in range(q) if i != absent],
                      "réplica", q, h, a, actual, absent)
                complete += absent is None
                removed += absent is not None
    check(complete and removed, "faltan casos de réplicas")
    return removed, complete


def fourth():
    # Se suman diferencias módulo Q. En otra cuenta se agrupan cuádruplas
    # por numerador neto y se distribuyen sus divisores primos.
    p = 50
    ds = primes(p, 2 * p)
    k = len(ds)
    qs = primes(2 * p, 16 * p)
    energies = {}
    for q in qs:
        indices = [-(d // 2) * pow(d, -1, q) % q for d in ds]
        check(len(set(indices)) == k, "dos índices iguales", q)
        pairs = Counter((i - j) % q for i in indices for j in indices)
        energies[q] = sum(v * v for v in pairs.values())
    diff = Counter()
    twofold = 0
    for a, b, c, d in product(ds, repeat=4):
        if sorted([a, b]) == sorted([c, d]):
            continue
        den = prod(set((a, b, c, d)))
        net = sum((x // 2) * (den // x) for x in (a, b))
        net -= sum((x // 2) * (den // x) for x in (c, d))
        check(net != 0, "suma racional imprevista", a, b, c, d)
        twofold += (a == b or c == d)
        diff[abs(net)] += 1
    bad = extra = 0
    for q in qs:
        cost = sum(v for u, v in diff.items() if u % q == 0)
        check(energies[q] == 2 * k ** 2 - k + cost, "relaciones", q, cost)
        bad += energies[q] > 3 * k ** 2
        extra += cost
    check(0 < bad < len(qs) and bad * k * k < extra and twofold,
          "excepciones", bad, extra)
    return len(qs), bad, extra, twofold


def ramanujan_sum(d, h):
    # Perfil de prueba entero, con valor cero en el último denominador.
    return sum(min(d - j, d // 2) * trace(j, h % j) for j in range(1, d + 1))


def centre(mutant):
    used = forbidden = hits = occupied = 0
    for d, n in [(47, 9611), (119, 194000)]:
        check(8 * n < d ** 3, "tres primos", d, n)
        rows = primes(2 * d, 2 * d + 30)
        small, large = primes(d // 2, 3 * d // 4), primes(d, 2 * d)
        check(len(large) >= len(small) > 0 and rows, "primos auxiliares", d)
        support = Counter()
        mult = Counter()
        predicted = 0
        for p, r in zip(small, large):
            for j in range(1, n // (5 * d) + 1):
                if any(j % q == 0 for q in rows):
                    hits += 1
                    continue
                x, y = p * j, r * j
                gap = ramanujan_sum(d, x) - ramanujan_sum(d, y)
                if j % p == 0 and not mutant:
                    check(gap == 0, "retardo descartado", p, r, j)
                    forbidden += 1
                    continue
                want = p * (d - p)
                check(gap == want, "diferencia (35)", d, p, r, j, gap, want)
                support[x] += 1
                support[y] -= 1
                mult.update([x, y])
                predicted += want
                used += 1
        check(max(mult.values()) <= 2, "multiplicidad", d)
        occupied += sum(v == 2 for v in mult.values())
        total = Fraction()
        for h, v in support.items():
            f = Fraction(n * v, 4 * (n - h))
            check(abs(f) <= 1 and all(h % q for q in rows), "soporte", h)
            total += f * Fraction((n - h) * ramanujan_sum(d, h), n * n)
        check(4 * n * total == predicted, "pico central", d)
    check(forbidden and hits and occupied, "faltan descartes")
    return used, forbidden, hits, occupied


def masked_rows(start):
    # Anexo C. El adjunto sobre una clase alternante determina una entrada
    # distinta por primo. Se borran las mismas clases en todas las entradas.
    d, n = 19, 479
    size = 17 * n + 4
    h_range = range(1 - n, n)

    def coefficient(h):
        return sum(min(d - j, d // 2) * trace(j, h % j) for j in range(start, d + 1))

    kernel = [(n - abs(h)) * coefficient(h) for h in h_range]
    rows = {23: 0, 29: 8, 31: 30, 37: 30, 41: 2}
    left, right = 2 * n - 1, size + 2 - 2 * n
    allowed = [x for x in range(left, right + 1)
               if all((x - z) % q for q, z in rows.items())]
    inputs = []
    partial = retained = repeated = 0
    for q, z in rows.items():
        first = n + (z - n) % q
        sites = list(range(first, size + 2 - n, q))
        folded = [0] * q
        for h, v in zip(h_range, kernel):
            r = -h % q
            folded[r] += (-1 if ((h + r) // q) % 2 else 1) * v
        f = [0] * (size + 1)
        available = Counter()
        for x in allowed:
            k, r = divmod(x - z, q)
            v = folded[r]
            f[x] = (-1 if k % 2 else 1) * ((v > 0) - (v < 0))
            available[r] += 1
        for r in range(1, q):
            count = (right - left + 1) // q
            lost = sum((right - left + 1) // (q * p) + 1
                       for p in rows if p != q)
            check(available[r] >= count - lost > 0, "cuota CRT", q, r)
        for p, t in rows.items():
            check(not any(f[t::p]), "cero simultáneo", q, p)
        inputs.append(tuple(f))
        direct = [sum(v * f[x - h] for h, v in zip(h_range, kernel))
                  for x in sites]
        dual = sum(v if (x - z) // q % 2 == 0 else -v
                   for x, v in zip(sites, direct))
        expected = sum(abs(v) * available[r] for r, v in enumerate(folded))
        check(dual == expected > 0, "adjunto de la fila", q, dual, expected)
        sq = sum(v * v for v in direct)
        peak = sum((2 * len(sites) * v) ** 2 if 2 * len(sites) * abs(v) < dual
                   else dual ** 2 for v in direct)
        keep = sum(2 * len(sites) * abs(v) >= dual for v in direct)
        check(4 * keep * sq >= dual ** 2 and peak >= keep * dual ** 2,
              "media recortada", q)
        partial += len(sites) - keep
        retained += keep
        repeated += sum(sum((x - t) % p == 0 for p, t in rows.items()) > 1
                        for x in sites)
    check(len(set(inputs)) == (2 if start == 1 else len(rows)) and partial and repeated,
          "faltan extremos en filas recortadas")
    return len(set(inputs)), len(allowed), retained, partial, repeated


def witness():
    # Tres franjas. Comprobar la cancelación en H por análisis de los pares,
    # también si se toma solo una subfamilia de la tercera franja.
    size = 8121
    a, c, r = (17, 19, 23), (41, 43), (29, 31, 37)
    ps = a + c + r
    comparisons = duplicate = cancellation = 0

    def mass(u):
        return sum(Fraction(1, p) for p in u)

    for z in ({p: 0 for p in ps}, {p: 4000 % p for p in ps},
              {p: (p // 3 + 5) % p for p in ps}):
        rows = {p: set(range(z[p] or p, size + 1, p)) for p in ps}
        deg = Counter(x for p in ps for x in rows[p])
        high = {x for x in deg if deg[x] >= 2}
        lost = sum(deg[x] - 1 for x in high)
        check(sum(deg[x] for x in high) <= 2 * lost, "exceso")
        for p in ps:
            for q in ps:
                if p < q:
                    check(abs(p * q * len(rows[p] & rows[q]) - size) < p * q,
                          "redondeo", p, q)
        da = Counter(x for p in a for x in rows[p])
        for bits in range(8):
            b = tuple(p for i, p in enumerate(r) if bits >> i & 1) if bits else c
            db = Counter(x for p in b for x in rows[p])
            sa, sb = mass(a), mass(b)
            weights = {p: 1 / sa if p in a else -1 / sb for p in a + b}
            check(sum(weights[p] / p for p in weights) == 0, "onda constante")
            costs = sum((da[x] / sa - db[x] / sb) ** 2 for x in high)
            expansion = Fraction()
            for p in weights:
                for q in weights:
                    num = len(rows[p] & rows[q] & high)
                    expansion += weights[p] * weights[q] * (num - Fraction(size, p * q))
            check(costs == expansion, "equilibrio", bits)
            uncovered = sum(da[x] ** 2 for x in high if not db[x])
            check(uncovered / sa ** 2 <= costs, "fuera de la unión", bits)
            if bits:
                energy = {x: min(da[x], 2) ** 2 for x in high if db[x]}
                row_sum = sum(sum(energy.get(x, 0) for x in rows[p]) for p in b)
                check(row_sum == sum(v * db[x] for x, v in energy.items())
                      and row_sum >= sum(energy.values()), "unión", bits)
                duplicate += row_sum > sum(energy.values())
            else:
                check(all(not da[x] and not db[x]
                          for p in r for x in rows[p] - high), "ceros en R")
                cancellation += sum(da[x] and db[x] and deg[x] >= 3 for x in high)
            comparisons += 1
    check(duplicate and cancellation, "faltan intersecciones triples")
    return comparisons, duplicate, cancellation


def trim():
    # Bloques diádicos de primos auténticos. Un bloque se corta por abajo.
    size = 1170002
    data = {}
    counts = []
    total = discarded = clipped = boundary = 0
    for i, p0 in enumerate((384, 192)):
        ps = primes(max(213, p0), 2 * p0)
        k = (size + p0 ** 2 - 1) // p0 ** 2
        t = 8 >> i
        check(4 <= t <= k and size < p0 ** 3, "rango de grado", p0, k)
        boundary += t == k
        for j, p in enumerate(ps):
            centre_x = (size // 2 if j % 4 else 12345) % p
            for x in range(centre_x or p, size + 1, p):
                data.setdefault(x, [0, 0])[i] += 1
        marks = sq = 0
        for v in data.values():
            a = v[i]
            w = a * (a - 1) * min(max(a - 2, 0), 2 * k)
            marks += w
            clipped += a > 2 * k + 2
            if a > t:
                sq += a * a
                check(t * a * a <= 4 * w, "precio del descarte", t, a, k)
        check(marks ** 2 <= 24 ** 2 * len(ps) ** 5 * k and t * sq <= 4 * marks,
              "B-253", p0, k, marks)
        counts.append(sq)
    for a, b in data.values():
        degree = a + b
        if degree > 32:
            total += degree ** 2
            discarded += (degree - 32) ** 2
            check(degree <= 2 * (a * int(a > 8) + b * int(b > 4)),
                  "dos bloques", a, b)
    check(total <= 8 * sum(counts) and 0 < discarded < total and clipped and boundary,
          "cola global", total, counts, clipped, boundary)
    return len(data), total, discarded, clipped, boundary


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    try:
        c = centre(len(sys.argv) > 1)
        print("CONTROL_OK medidas", measures(), "contrastes", contrast(),
              "réplicas", replicas(), "cuartas", fourth(), "centro", c,
              "filas", masked_rows(1), masked_rows(10),
              "uniones", witness(), "recorte", trim())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
