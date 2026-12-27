"""B-288. Comprobaciones finitas exactas, sin importar la producción."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod
import sys


class Violation(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Violation(*data)


def split_orders(signal, factors):
    """B veces cada proyección. Separación por un árbol de medias locales."""
    b = len(signal)
    check(prod(p**a for p, a in factors) == b, "factorización")
    parts = {1: signal}
    for p, a in factors:
        m = p**a
        stride = b // m
        check(gcd(stride, m) == 1, "coordenada", p)
        new = {}
        for order, v in parts.items():
            previous = [0] * b
            for j in range(a + 1):
                # Igual residuo módulo p^j y las demás coordenadas fijas.
                step = stride * p**j
                sums = [p**j * sum(v[y::step]) for y in range(step)]
                current = sums * (b // step)
                piece = [x - y for x, y in zip(current, previous)]
                if any(piece):
                    new[order * p**j] = piece
                previous = current
        parts = new
    check(all(sum(terms) == b * y for y, terms in zip(signal, zip(*parts.values()))),
          "recomposición")
    return parts


def sign(z, size):
    return int(z < size // 2) - int(z >= size - size // 2)


def hamming(boundary, mutant=False):
    """Sondas de todas las alturas. El segundo modelo es el del anexo."""
    primes = (5, 7, 11) if boundary else (3, 5, 7)
    a, e = (1, 3) if boundary else (2, 2)
    carrier_order = 2**e
    b = carrier_order * prod(primes)**a
    factors = [(2, e)] + [(p, a) for p in primes]
    low = [b // (p**a) for p in primes]
    high = [p * d for p, d in zip(primes, low)]
    expected = {order: [] for order in set(low + high)}
    entries = []
    sites = []
    tables = []
    for p in primes:
        table = []
        for y in range(p**a):
            digit = y % p
            bit = int(2 * digit < p)
            if boundary:
                start = 0 if bit else (p + 1) // 2
                s = sign(digit - start, p // 2 + bit)
            else:
                s = sign(y // p, p)
            table.append((bit, s))
        for bit in (0, 1):
            values = [s for c, s in table if c == bit]
            check(sum(values) == 0 and any(values), "condición", p, bit)
        tables.append(table)

    for x in range(b):
        carrier = sign(x % carrier_order, carrier_order)
        bits, signs = zip(*(t[x % len(t)] for t in tables))
        syn = bits[0] ^ (2 * bits[1]) ^ (3 * bits[2])
        if syn == 0:
            sites.append(x)
        row = dict.fromkeys(expected, 0)
        value = 0
        for i, p in enumerate(primes):
            label = i + 1
            base = syn ^ (label * bits[i])
            size = sum((base ^ (label * int(2 * y < p))) == label for y in range(p))
            other = carrier * prod(s for j, s in enumerate(signs) if i != j)
            value += other * int(syn == label)
            projected = other * size * (b // p)
            if mutant and i == 0:
                # Confundir orden p_i con orden 1 en la primera coordenada.
                projected = other * b * int(syn == label)
            row[low[i]] += projected
            row[high[i]] += other * b * int(syn == label) - projected
        entries.append(value)
        for key in expected:
            expected[key].append(row[key])
    check(max(map(abs, entries)) == 1 and all(entries[i] == 0 for i in sites), "entrada")
    if boundary:
        check(b // 2 <= 2500 < b and max(low) < 2500 < min(high), "borde")
        check(all(entries[i] == -entries[i + b // 2] for i in range(b // 2)),
              "antiperíodo")
    parts = split_orders(entries, factors)
    check(parts.keys() == expected.keys(), "soporte", sorted(parts))
    for key in sorted(expected):
        for i, (actual, wanted) in enumerate(zip(parts[key], expected[key])):
            check(actual == wanted, "orden", key, "sitio", i, actual, wanted)
    for i, d in enumerate(low):
        for h in low[:i]:
            check(sum(parts[d][x] * parts[h][x] for x in sites) == 0, "producto", d, h)

    def energy(weight):
        total = sum(sum(weight(d) * v[x] for d, v in parts.items())**2 for x in sites)
        return Fraction(total, b**3)

    mass = energy(lambda d: int(d <= max(low)))
    check(0 < mass < Fraction(1, 4), "masa", mass)
    if not boundary:
        check((b, len(sites), mass) == (44100, 12600, Fraction(856, 8575)), "escalón", mass)
        irregular = energy(lambda d: (d*d + 5*d + 11) % 29)
        check(irregular == Fraction(112136, 25725), "tabla", irregular)
    return b, len(sites), sorted(parts), str(mass)


def ramanujan(p, j, y):
    """Suma de caracteres de orden p^j mediante los dos grupos anidados."""
    if j == 0:
        return 1
    d = p**j
    return d * int(y % d == 0) - (d // p) * int(y % (d // p) == 0)


def mixed_tables():
    """Compara núcleos completos, sin sus fases comunes de módulo uno."""
    factors = ((2, 3), (3, 2), (5, 1))
    q = prod(p**a for p, a in factors)
    indexes = range(len(factors))
    levels = list(product(*(range(a + 1) for p, a in factors)))
    # Pasos enteros de una tabla polinómica. Se usan también órdenes
    # auténticos para las traslaciones y para la prueba den^{-1}.
    steps = (2, 3, 5)
    scale = 64
    bound = [scale**4, 4*scale**3, 12*scale**2, 24*scale]
    prime_powers = {v: prod(p**j for (p, a), j in zip(factors, v)) for v in levels}
    ram = [[prod(ramanujan(p, j, y) for (p, a), j in zip(factors, v))
            for v in levels] for y in range(q)]
    major = [0] * q
    cones = {}
    thresholds = {}
    for v in levels:
        chosen = [i for i in indexes if v[i] < factors[i][1]]
        # En las no usadas se exige y=0 localmente.
        d = prime_powers[v]
        cones[v] = [d * int(y % d == 0) for y in range(q)]
        thresholds[v] = bound[len(chosen)] * prod(steps[i] for i in chosen)
        for y in range(q):
            major[y] += thresholds[v] * cones[v][y]
    check(sum(major) == q * sum(thresholds.values()), "masa del mayorante")
    denominator_base = [sum(z * (q // prime_powers[v]) for v, z in zip(levels, row))
                        for row in ram]
    check(min(denominator_base) >= 0 and sum(denominator_base) == q*q, "probabilidad")
    count = 0
    for active in product((False, True), repeat=len(factors)):
        inactive = prod(p**(a + 1) for i, (p, a) in enumerate(factors) if not active[i])
        offset = 7 + sum((a+1)*steps[i] for i, (p, a) in enumerate(factors) if not active[i])
        weight = {}
        order = {}
        for v in levels:
            height = offset + sum(j * steps[i] for i, j in enumerate(v) if active[i])
            check(0 <= height <= scale, "argumento")
            weight[v] = (scale - height)**4
            order[v] = 7 * inactive * prod(factors[i][0]**j for i, j in enumerate(v)
                                         if active[i])
        # Invertir el orden parcial de la retícula por eliminación, sin
        # calcular por esquinas las diferencias de la producción.
        coefficients = {}
        for v in reversed(levels):
            d = prime_powers[v]
            coef = weight[v] - sum(c for w, c in coefficients.items() if prime_powers[w] % d == 0)
            coefficients[v] = coef
            check(abs(coef) <= thresholds[v], "derivadas", active, v)
        for y, row in enumerate(ram):
            direct = sum(z * weight[v] for v, z in zip(levels, row))
            cone_sum = sum(c * cones[v][y] for v, c in coefficients.items())
            check(direct == cone_sum and abs(direct) <= major[y], "núcleo", active, y)
            # q por el núcleo sin fase del multiplicador den^{-1}.
            scale_d = 7 * inactive * q
            actual = sum(z * (scale_d // order[v]) for v, z in zip(levels, row))
            check(abs(actual) <= denominator_base[y] * (7 * inactive), "dominación", active, y)
        for shift in (0, 1, 145, 359):
            carrier = Fraction(1, 7*inactive) + Fraction(shift, q)
            for j in range(q):
                v = tuple(a - next(k for k in range(a, -1, -1) if (shift + j) % p**k == 0)
                          for p, a in factors)
                check((carrier + Fraction(j, q)).denominator == order[v],
                      "portadora", active, shift, j)
                count += 1
    return q, count, sum(major) // q


def mesh():
    """Incluye los extremos abiertos, los empates y las mallas vacías."""
    bound, qmax = 17, 12
    radius_den = 4 * qmax * bound**2
    circle = 4 * lcm(radius_den, *range(1, bound + 1))
    r = circle // radius_den
    centers = sorted({circle * j // d for d in range(1, bound + 1) for j in range(d)})

    def closest(sorted_points, x, length):
        i = bisect_left(sorted_points, x)
        a = sorted_points[i - 1] if i else sorted_points[-1] - length
        b = sorted_points[i] if i < len(sorted_points) else sorted_points[0] + length
        return (a if x - a <= b - x else b), x - a == b - x

    tests = missing = edges = ties = empty = 0
    for q in range(1, qmax + 1):
        width = circle // q
        projected = sorted({c % width for c in centers})
        probes = set()
        for u, v in zip(projected, projected[1:] + [projected[0] + width]):
            check(v - u >= 4*r, "separación", q, u, v)
            for a in (u-r, u+r, u, (u+v)//2):
                probes.update((a+j) % width for j in (-1, 0, 1))
        for x in sorted(probes):
            key, tie = closest(projected, x, width)
            delta = x - key
            ties += tie
            edges += abs(delta) == r
            empty += abs(delta) >= r
            for j in range(q):
                z = x + j*width
                near, _ = closest(centers, z, circle)
                den = circle // gcd(key + j*width, circle)
                got = (z-near, circle // gcd(near, circle)) if abs(z-near) < r else None
                want = (delta, den) if abs(delta) < r and den <= bound else None
                check(got == want, "radio", q, x, j, got, want)
                missing += den > bound and abs(delta) < r
                tests += 1
    check(min(missing, edges, ties, empty) > 0, "casos frontera")
    return tests, missing, edges, ties, empty


def classes():
    """Una clase por primo. Núcleo de (3) multiplicado por N²."""
    n, radius = 79, 12
    primes = (5, 7, 11)
    weights = (35, 35, -132)
    check(sum(Fraction(w, p) for p, w in zip(primes, weights)) == 0, "centrado")
    kernel = {}
    for y in range(-radius, radius+1):
        a = ramanujan(2, 1, y)
        b = ramanujan(3, 1, y)
        # Todos los denominadores 1 a 7, incluido 6.
        value = 1 + a + b + ramanujan(2, 2, y) + ramanujan(5, 1, y) + a*b + ramanujan(7, 1, y)
        kernel[y] = (radius + 1 - abs(y)) * value
    folded = [[sum(z for y, z in kernel.items() if y % p == j)
               for j in range(p)] for p in primes]
    interior = range(radius, n-radius)
    row_tests = interval_tests = edge_fail = 0
    for residues in product(*(range(p) for p in primes)):
        indicators = [tuple(int((x-z) % p == 0) for z, p in zip(residues, primes))
                      for x in range(n)]
        raw = [sum(w*t for w, t in zip(weights, u)) for u in indicators]
        multiple = [sum(u) >= 2 for u in indicators]
        loss = sum(max(0, sum(u)-1) for u in indicators)
        clipped = [0 if h else y for h, y in zip(multiple, raw)]
        check(max(map(abs, clipped)) <= 132, "recorte")
        for sl in (range(n), interior, range(1, 21)):
            for coeffs, mass in ((weights, 0), ((35, 35, 0), 12)):
                actual = sum(sum(c*t for c, t in zip(coeffs, indicators[x]))**2
                             for x in sl if multiple[x])
                error = 2*loss*max(map(abs, coeffs))**2
                error += len(sl)*sum(Fraction(c, p)**2 for c, p in zip(coeffs, primes))
                error += sum(abs(c*d) for i, c in enumerate(coeffs)
                             for j, d in enumerate(coeffs) if i != j)
                check(abs(actual-len(sl)*mass**2) <= error, "momento", residues, sl)
        for x in range(n):
            zero = sum(v*clipped[x-y] for y, v in kernel.items() if 0 <= x-y < n)
            cyclic = sum(v*clipped[(x-y) % n] for y, v in kernel.items())
            if x in interior:
                ext = sum(w*t[(x-z) % p]
                          for w, t, z, p in zip(weights, folded, residues, primes))
                lost = sum(v*raw[x-y] for y, v in kernel.items() if multiple[x-y])
                check(cyclic == zero == ext-lost, "interior", residues, x)
                interval_tests += 1
            else:
                edge_fail += cyclic != zero
        for sl in (range(35), range(35, n)):
            for q in range(1, 5):
                for v in range(q):
                    value = sum(sum(indicators[x][:2])**2 for x in sl if x % q == v)
                    # s_A=12/35. Dos diagonales y dos cruces ordenados.
                    upper = len(sl)*(12*35+12**2) + 4*q*35**2
                    check(value*q*35**2 <= upper, "tramo", residues, sl, q, v)
                    row_tests += 1
    check(edge_fail > 0, "el borde importa")
    return interval_tests, edge_fail, row_tests


def hadamard():
    total = rectangles = exact = 0
    for root in (2, 4, 8):
        d = root**2
        signs = [[(-1)**((i & j).bit_count() + i + (j >> 1)) for j in range(d)]
                 for i in range(d)]
        for i, s in enumerate(signs):
            for j, t in enumerate(signs):
                check(sum(x*y for x, y in zip(s, t)) == d * int(i == j), "ortogonal", i, j)
        # El ensayo supone un símbolo de error <=1/16. Se construye
        # una tabla abstracta para verificar el cálculo, sin atribuirla a (3).
        band = [[15 if x > 0 else 1 for x in row] for row in signs]
        sums = [sum(signs[i][j]*band[i][j] for i in range(d)) for j in range(d)]
        lower = Fraction(1, 2) - Fraction(1, 2*root) - Fraction(1, 16)
        check(Fraction(sum(sums), 16*d*d) >= lower, "constante", d)
        check(Fraction(sum(x*x for x in sums), 16**2*d**3) >= lower**2, "rango", d)
        # Anexo C. Etiquetas racionales sobre una malla auxiliar. La
        # perturbación 0,...,6 se mide en unidades de 1/period, sin redondeo.
        unit = 2**12
        period = unit*13*d
        labels = [[(2*i-3*j)*unit + (i*i+i*j+j*j) % 7 for j in range(d)]
                  for i in range(d)]
        orders = [[period // gcd(period, x) for x in row] for row in labels]
        for k in range(d):
            cols = [j for j in range(d) if signs[k][j] > 0]
            max_sum = consistent = 0
            for i in range(d):
                common = [j for j in cols if signs[i][j] > 0]
                if not common:
                    continue
                diffs = {j: labels[i][j]-labels[k][j] for j in common}
                a, hits = Counter(diffs.values()).most_common(1)[0]
                max_sum += hits
                check(all(abs(a+labels[k][j]-(2*i-3*j)*unit) <= 18 for j in cols),
                      "ajuste", d, i, k)
                for j in common:
                    for l in common:
                        err = diffs[j]-diffs[l]
                        rectangles += 1
                        if err == 0:
                            consistent += 1
                        else:
                            multiple = lcm(orders[i][j], orders[k][j], orders[i][l], orders[k][l])
                            check(multiple*abs(err) >= period and abs(err) <= 24,
                                  "rectángulo", d, i, k, j, l)
            check(consistent <= d*max_sum, "mayoría", d, k)
            exact += consistent
        total += d*d
    check(0 < exact < rectangles, "rectángulos distintos")
    return total, exact, rectangles


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    try:
        model = hamming(False, len(sys.argv) > 1)
        print("CONTROL_OK", "órdenes", model, "borde", hamming(True),
              "tablas", mixed_tables(), "mallas", mesh(),
              "clases", classes(), "Hadamard", hadamard())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
