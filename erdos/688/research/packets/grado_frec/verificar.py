"""Control finito de B-288. Proyecciones cíclicas, saltos y recorte común."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, prod
import sys


class Violation(Exception):
    pass


def check(ok, *msg):
    if not ok:
        raise Violation(*msg)


@lru_cache(None)
def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


@lru_cache(None)
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


def project(x, weight):
    """B por la salida. Promedio sobre cada clase módulo d e inversión."""
    n = len(x)
    out = [0] * n
    ds = divisors(n)
    for d in ds:
        delta = sum(mobius(m // d) * weight(m) for m in ds if m % d == 0)
        if not delta:
            continue
        sums = [d * delta * sum(x[y::d]) for y in range(d)]
        for y in range(n):
            out[y] += sums[y % d]
    return out


def hamming(change):
    # B=44100. Las tres coordenadas binarias tienen etiquetas 1,2,3.
    primes = (3, 5, 7)
    b = 4 * prod(primes) ** 2
    orders = [b // (p * p) for p in primes]
    threshold = max(orders)
    check(threshold < min(t * p for t, p in zip(orders, primes)),
          "umbral", threshold)
    x = []
    data = []
    for y in range(b):
        high = [(y // p) % p for p in primes]
        signs = [(1 if z < p // 2 else -1 if z < p - 1 else 0)
                 for z, p in zip(high, primes)]
        low = [int(y % p <= p // 2) for p in primes]
        s = low[0] ^ (2 * low[1]) ^ (3 * low[2])
        carrier = 1 if y % 4 < 2 else -1
        chars = [carrier * prod(signs[j] for j in range(3) if j != i)
                 for i in range(3)]
        v = (0 if s == 0 else chars[s - 1])
        x.append(v)
        data.append((low, s, chars))
    check(max(map(abs, x)) == 1, "contracción")
    size = sum(s == 0 for _, s, _ in data)
    check(0 < size < b, "soporte", size)
    results = []
    for kind in range(4):
        def weight(t):
            if kind == 0:
                return int(t <= threshold)
            if kind == 1:
                return int(t > threshold)
            if kind == 2:
                return int(min(orders) <= t <= threshold)
            return (t * t + 5 * t + 11) % 29

        out = project(x, weight)
        energy = 0
        for y, (bits, s, chars) in enumerate(data):
            predicted = 0
            for i, p in enumerate(primes):
                # Si el síndrome es 0, se llega a i+1 invirtiendo el bit.
                # Si es i+1, se conserva. En otro caso no se llega.
                d = orders[i]
                lo = weight(d)
                hi = weight(p * d)
                if change and i == 0:
                    lo = hi
                if s in (0, i + 1):
                    wanted = bits[i] ^ int(s == 0)
                    multiplicity = p // 2 + wanted
                    avg = (b // p) * multiplicity
                    predicted += chars[i] * (
                        hi * b * int(s == i + 1) + (lo - hi) * avg)
            check(predicted == out[y], "altura", kind, y, predicted, out[y])
            if s == 0:
                energy += out[y] ** 2
        # Segundo cálculo solo sobre dígitos bajos. Ortogonalidad condicional.
        diag = F(0)
        for low in product(*(range(p) for p in primes)):
            bits = [int(z <= p // 2) for z, p in zip(low, primes)]
            s = bits[0] ^ (2 * bits[1]) ^ (3 * bits[2])
            if s:
                continue
            for i, p in enumerate(primes):
                d = orders[i]
                delta = weight(d) - weight(d * p)
                avg = F(p // 2 + 1 - bits[i], p)
                d2 = prod(F(q - 1, q) for q in primes if q != p)
                diag += (avg * delta) ** 2 * d2 / prod(primes)
        check(diag == F(energy, b**3), "ortogonalidad", kind, diag, energy)
        if kind == 0:
            check(0 < diag < F(1, 4), "energía", diag)
        if kind in (1, 2):
            check(str(diag) == results[0], "saltos", kind, results[0], diag)
        results.append(str(diag))
    return b, size, results


def syndrome():
    total = 0
    for r in range(2, 11):
        k = (1 << r) - 1
        counts = [1] + [0] * k
        for label in range(1, k + 1):
            counts = [counts[s] + counts[s ^ label] for s in range(k + 1)]
        check(len(set(counts)) == 1 and sum(counts) == 1 << k,
              "síndromes", r)
        good = sum(counts[s] for s in range(k + 1)
                   for i in range(1, k + 1) if s == 0 and s ^ i == i)
        check(F(good, 4 << k) == F(k, 4 * (k + 1)), "energía ideal", k)
        total += k * (k + 1)
    return total, k, str(F(good, 4 << k))

def mixed():
    # Variaciones de una tabla por órdenes, sin usar la inversión de project.
    # Perfiles no monótonos y traslaciones en la malla de cada coordenada.
    dims = ((2, 3), (3, 2), (5, 1))
    moduli = [p**a for p, a in dims]
    n = prod(moduli)
    triples = [tuple(x % m for m in moduli) for x in range(n)]
    check(len(set(triples)) == n, "restos")
    count = 0
    for active, shift in product(range(8), (0, 7, 101)):
        def val(J):
            order = prod(p ** j for (p, _), j in zip(dims, J))
            return (order * order + order + 41) % 131

        def evaluate(J):
            return val([j if active >> i & 1 else a + 1
                        for i, (j, (_, a)) in enumerate(zip(J, dims))])

        grid = list(product(*(range(a + 1) for _, a in dims)))
        coefficients = []
        for v in grid:
            step = [range(2) if j < a else range(1)
                    for j, (_, a) in zip(v, dims)]
            delta = sum((-1) ** sum(e) * evaluate(
                [z + dz for z, dz in zip(v, e)]) for e in product(*step))
            if delta:
                coefficients.append((v, delta))
        for x in range(n):
            orders = []
            for p, a in dims:
                m = p**a
                d = m // gcd(x + shift, m)
                orders.append(next(j for j in range(a + 1) if p**j == d))
            value = sum(c for v, c in coefficients
                        if all(i <= j for i, j in zip(orders, v)))
            check(value == evaluate(orders), "diferencia", active, shift, x)
            count += 1
    return count


def cut():
    # Todas las fracciones hasta D, modulación común en cada período Q.
    d, qmax = 13, 11
    radius = F(1, 4 * qmax * d**2)
    centers = sorted({F(a, q) for q in range(1, d + 1) for a in range(q)})
    visited = 0
    absent = 0
    for q in range(1, qmax + 1):
        keys = sorted({(c * q) % 1 for c in centers})
        gaps = [b - a for a, b in zip(keys, keys[1:] + [keys[0] + 1])]
        check(min(gaps) >= F(1, d**2), "separación", q)
        entries = {(c, e): ((c + e) % 1) for c in centers
                   for e in (-radius / 2, F(0), radius / 2)}
        table = {z: c.denominator for (c, e), z in entries.items()}
        check(len(table) == len(entries), "centros", q)
        for (c, e), z in entries.items():
            for j in range(q):
                order = (c + F(j, q)).denominator
                actual = table.get((z + F(j, q)) % 1, 0)
                check(actual == (order if order <= d else 0),
                      "fibra", q, c, e, j, actual)
                absent += actual == 0
                visited += 1
    return len(centers), visited, absent


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    try:
        table = hamming(len(sys.argv) > 1)
        print("CONTROL_OK Hamming", table, "síndromes", syndrome(),
              "diferencias", mixed(), "recorte", cut())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
