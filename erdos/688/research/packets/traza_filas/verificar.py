"""B-286. Pruebas exactas de modulaciones, pesos, cortes y trazas con signo."""
import argparse
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial, gcd, isqrt, prod


class Violation(Exception):
    """Una prueba matemática finita ha fallado."""


def need(condition, *message):
    if not condition:
        raise Violation(" ".join(map(str, message)))


def powers():
    u, v, b, c, d, alpha, r, s = map(
        Q, (".368", ".370", ".372", ".38", ".39", ".998", ".374", ".377"))
    beta, theta = alpha - 2 * b, 3 * v - 1
    a, z, h, k, sigma = map(Q, (".36790", ".36792", ".00401", ".00403", ".106"))
    lower_e = sum(Q(1, factorial(i)) for i in range(10))
    upper_e = lower_e + Q(11, 10 * factorial(10))
    need(3 / upper_e + Q(1, 4) > Q(4, 3) and 2 / upper_e + Q(1, 4) > Q(".985"),
         "margen de frecuencias")
    need(Q(3, 8) - 1 / upper_e < Q(".008") and (1 - 1 / upper_e) / 2 < Q(".317"),
         "extremos universales")
    need(1 / lower_e < a < z < u < v < b < r < s < c < d < alpha / 2 < Q(1, 2),
         "franjas", a, u)
    need(Q(1, 4) < beta and 3 * z - 1 < sigma < theta, "recorte", beta, theta)
    need(Q(".49") - sigma - Q(".005") > z, "partición uniforme")
    need(0 < h < k and v < a + h < z + k < b, "modular la entrada")
    need(b + d + k < alpha and 2 * z + 2 * k < alpha, "separación")
    rank = 1 - alpha + 2 * h
    need(Q(".010") < rank < 1 - beta - 2 / lower_e, "índice", rank)
    left, right, t, t1, clip = map(Q, (".3682", ".3692", ".0006", ".0008", ".1085"))
    need(u < left < right and 0 < t < t1 and right + t1 <= v, "perfil uno")
    need(3 * right - 1 < clip < theta and Q(".49") - clip - Q(".005") > right,
         "recorte sin grados")
    need(Q(".003") < 1 - alpha + 2 * t < 1 - beta - 2 * u, "índice sin grados")
    constant = 1 / (2 * (right / (right - left) + d / (d - c)))
    need(constant > Q(1, 1000), "constante sin grados", constant)
    x, y, j, l = map(Q, (".31304", ".31309", ".05880", ".05885"))
    need(Q(1, 4) < x < y < Q(1, 3) and 2 * x + r > 1, "centro")
    need(0 < j < l and v < x + j < y + l < b, "banda auxiliar")
    need(b - j < 2 * x and b - u < x, "divisores")
    err = 2 * (b - j) + 4 * y + 1 - 3 * alpha
    need(err < 0 and err + Q(".11") < 0, "error de la proyección", err)
    bulk = 1 - alpha + 2 * j
    need(Q(".119") < bulk < r - beta, "traza", bulk)
    chi, width = Q(".0001"), Q(".00001")
    q0 = (1 - r) / 2
    slices = (s - r) / width
    need(slices.denominator == 1 and width < chi / 5, "partición en intervalos")
    for row in (r, s):
        q = (1 - row) / 2
        lo, hi = q - 2 * width, q + 7 * width / 2
        aux = 2 * q0 - q + 2 * chi + 4 * width
        y1, y2 = aux / 2, aux / 2 + 4 * width / 3
        dmax, height = q + chi, 2 * q0 + 2 * chi + 10 * width
        need(Q(1, 8) < y1 < y2 < Q(1, 4) < lo < hi < Q(1, 3), "cuatro bandas")
        need(v < b - chi - 2 * width < b - chi + 5 * width < b, "perfil positivo")
        need(hi + y2 + s < 1 and lo + aux + r > 1, "ternas y soporte")
        need(dmax < aux and hi + y1 + width / 3 + y2 < height, "factores indivisibles")
        need(2 * dmax + 2 * height + 1 - 3 * alpha < 0, "proyección")
        need(1 - alpha + 2 * (b - chi - q) > Q(".119"), "rango positivo")
    need(Q(".009") + beta + theta - r <= Q("-.001"), "saturación")
    return tuple(map(str, (beta, theta, rank, bulk, err, constant)))


def fractions_shift(mutate):
    """Restar a/t a todos los centros de denominador múltiplo de t."""
    cutoff = 59
    rows = [0, 0, 0, 0]
    for t in (3, 5, 7, 11, 59):
        for a in range(1, t):
            for d in range(1, cutoff // t + 1):
                q = t * d
                images = {(h - a * d) % q for h in range(q) if gcd(h, q) == 1}
                low = {Q(h, q) for h in images if (q // gcd(h, q)) % t}
                other = {Q(h, q) for h in images if (q // gcd(h, q)) % t == 0}
                expected = {Q(h, d) for h in range(d) if gcd(h, d) == 1}
                if not mutate and d % t == 0:
                    expected = set()
                need(low == expected, "centros tras restar", Q(a, t),
                     "q", q, "denominador bajo", d, "hallados", len(low),
                     "esperados", len(expected))
                need(all(x.denominator == q for x in other), "múltiplo alto", q)
                need(len(images) == len(low) + len(other), "partición", q)
                rows[0] += 1
                rows[1] += len(low)
                rows[2] += len(other)
                rows[3] += d % t == 0
    return tuple(rows)


def mu(n):
    answer, d = 1, 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            answer = -answer
        d += 1
    return -answer if n > 1 else answer


def ramanujan(q, h):
    return sum(d * mu(q // d) for d in range(1, q + 1) if h % d == q % d == 0)


def low_signal(band, high, size):
    """Perfil unitario en los centros de denominador a lo sumo 59."""
    t = 59 if high else 3
    ds = [d for d in range(1, 59 // t + 1) if d % t]
    pairs = list(permutations(band, 2))
    sb = sum(Q(1, p) for p in band)
    c = sum(Q(1, p * q) for p, q in pairs)
    c_d = {d: sum(Q(1, p * q) for p, q in pairs if p * q % d == 0)
           for d in ds}
    scale = prod(band) ** 2
    need(all((scale * x).denominator == 1 for x in c_d.values()),
         "denominadores del perfil")
    need(all((2 * scale * (sb - Q(1, p))).denominator == 1 for p in band),
         "coeficientes enteros")
    tab = {d: [int(scale * c_d[d]) * ramanujan(d, h) for h in range(d)]
           for d in ds if c_d[d]}
    expected = [int(2 * scale * (sb - Q(1, p))) for p in band]
    values = []
    for h in range(1, size + 1):
        signal = sum(vec[h % d] for d, vec in tab.items())
        check = c * scale if high else sum(a for p, a in zip(band, expected, strict=True)
                                            if h % p == 0) - c * scale
        need(signal == check, "perfil por divisores", t, h, signal, check)
        values.append(signal)
    return values, ds, scale


def finite_convolution(band, ds, values, scale):
    """Separa en el intervalo los divisores resonantes y el resto."""
    radius = 211
    pairs = [p * q for p, q in permutations(band, 2)]
    coeff = {h: {d: (radius - abs(h)) * ramanujan(d, h) for d in ds}
             for h in range(1 - radius, radius)}
    total, nonzero = 0, 0
    for x in (1, 11, 53, 144, 187, 221, 1309, 2431):
        raw = resonant = rest = main = 0
        for h, row in coeff.items():
            f = sum(1 for m in pairs if x != h and (x - h) % m == 0)
            raw += f * sum(row.values())
        for m in pairs:
            count = 0
            for h, row in coeff.items():
                if x != h and (x - h) % m == 0:
                    count += radius - abs(h)
                    rest += sum(c for d, c in row.items() if m % d)
            match = sum(ramanujan(d, x) for d in ds if m % d == 0)
            resonant += count * match
            main += (scale // m) * match
            need(abs(count * m - radius ** 2) <= 3 * radius * m,
                 "extremos de progresión", m, x)
        need(raw == resonant + rest and main == values[x - 1],
             "convolución, principal y resto", x, raw, resonant, rest)
        nonzero += rest != 0
        total += raw
    return len(pairs), nonzero, total


def center():
    """Cuenta las dos mitades simétricas excepto el propio centro."""
    band = (11, 13, 17, 19)
    primes = (23, 29, 31, 37, 41, 43)
    length = band[0] * band[1] * primes[0] - 1
    xs = range(1, length + 1)
    b = [sum(x % p == 0 for p in band) for x in xs]
    r = [sum(x % p == 0 for p in primes) for x in xs]
    need(max(r) == 2 and max(b) == 3, "grados fuera del centro")
    need(all(i < 2 or not j for i, j in zip(b, r, strict=True)), "ceros de R")
    need(sum(v * (v - 1) for v in b) ==
         sum(length // (p * q) for p, q in permutations(band, 2)),
         "coincidencias de B")
    low, ds, scale = low_signal(band, False, length)
    high, _, _ = low_signal(band, True, length)
    need(len(set(high)) == 1 and high[0] > 0, "prueba constante")
    conv = finite_convolution(band, ds, low, scale)
    # Ordenar los grados cero por el daño de retirar cada sitio.
    squares = [a * a for a in low]
    clock = prod(primes)
    n = 2 * length
    totals = [0, 0]
    gap = Q(1)
    for bits in product((False, True), repeat=len(primes)):
        subset = [p for p, yes in zip(primes, bits, strict=True) if yes]
        mass = sum(clock // p for p in subset)
        if 25 * mass < 2 * clock:
            continue
        totals[0] += 1
        counts = [sum(x % p == 0 for p in subset) for x in xs]
        zeros = sorted([s for d, s in zip(counts, squares, strict=True) if d == 0] * 2,
                       reverse=True)
        lower_high = ((2 * sum(counts) - 6) * clock - mass * n) * scale ** 2
        upper_low = 2 * sum((clock * d - mass) * s
                            for d, s in zip(counts, squares, strict=True))
        unit = n * mass * scale ** 2
        best = max(lower_high, -upper_low)
        for i, z in enumerate([0] + zeros):
            if i:
                lower_high += mass * scale ** 2
                upper_low += mass * z
            best = min(best, max(lower_high, -upper_low))
            totals[1] += 1
        need(2000 * best > unit, "retirada de ceros e incidencias", subset, best)
        gap = min(gap, Q(best, unit))
    return n + 1, sum(x >= 2 for x in b) * 2, conv, tuple(totals), str(gap)


def positive():
    """Comprueba la combinación de cuatro franjas del refuerzo positivo."""
    low, high, aux = (29, 31), (53, 59), (11, 13)
    primes = (61, 67, 71, 73, 79, 83)
    half = low[0] * high[0] * primes[0] - 1
    need(prod(low) * primes[-1] <= half, "parejas bajas y tercer primo")
    need(prod(aux) * low[0] * primes[0] > half, "soporte sin R")
    # El peso es uno hasta 177 y se toma t=3. Solo se ven 1 y factores simples.
    ds = [d for d in range(1, 60) if d % 3]
    coeff = {d: Q(0) for d in ds}
    scale = sum(low) * sum(high)
    a, b = prod(low) * sum(high), prod(high) * sum(low)
    for pair, sign in ((low, 1), (high, -1)):
        mass = sum(Q(1, p) for p in pair)
        for p in pair:
            saw = [d for d in ds if p * prod(aux) % d == 0]
            need(sorted(saw) == [1, *aux, p], "divisores vistos", p, saw)
            for d in saw:
                coeff[d] += sign / (mass * p)
    need(all(coeff[d] == 0 for d in (1, *aux)), "desaparecen las auxiliares")
    profiles = {d: [scale * v * ramanujan(d, h) for h in range(d)]
                for d, v in coeff.items() if v}
    need(set(profiles) == set(low + high), "quedan cuatro factores")
    for x in range(1, 1200):
        s = sum(tab[x % p] for p, tab in profiles.items())
        need(s == a * sum(x % p == 0 for p in low) - b * sum(x % p == 0 for p in high),
             "normalización de las dos franjas", x, s)
    g2, support = [], 0
    for x in range(1, half + 1):
        m, n = int(x % 29 == 0) + (x % 31 == 0), int(x % 53 == 0) + (x % 59 == 0)
        if (m or n) and x % prod(aux) == 0:
            need(all(x % r for r in primes), "ceros del nuevo ensayo", x)
            support += 2
        g2.append((a * m - b * n) ** 2)
    total = sum(g2)
    cov = [Q(p * sum(g2[p - 1::p]) - total, half * scale ** 2) for p in primes]
    least = min(cov)
    cost = Q(max(max(g2[p - 1::p]) for p in primes), scale ** 2)
    # Se admite toda S con masa >= 1/20 y cuatro borrados de incidencia.
    remain = least - 4 * cost * 20 / (2 * half)
    need(least > Q(39, 100) and remain > Q(1, 100), "covarianza positiva", cov)
    return 2 * half + 1, support, str(least), str(remain)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cuts(periodic=False):
    """Comprueba el corte de una forma y la media exacta por bloques."""
    n, radius = 81, 10
    size = isqrt(n)
    inputs = [y for y in range(n) if (y - 1) % 7 and (y - 4) % 11]
    points = [x for x in range(radius - 1, n - radius + 1)
              if (x - 1) % 7 == 0 or (x - 4) % 11 == 0]
    kernel = [max(0, radius - h) * sum(ramanujan(d, h) for d in range(1, 4))
              for h in range(n)]
    # Entradas enteras, con pesos inversos 1 y 1/4 y cociente común 2.
    count = 5 if periodic else (n + size - 1) // size
    groups = {x: x % count if periodic else x // size for x in points}
    vectors = [[sum((x + 1) * kernel[abs(x - y)] * (1 + y % 2)
                    for x in points if groups[x] == j) for y in inputs]
               for j in range(count)]
    full = [sum(row) for row in zip(*vectors, strict=True)]
    diag = sum(dot(vec, vec) for vec in vectors)
    gram = [[dot(a, b) for b in vectors] for a in vectors]
    average, plus, minus = 0, 0, 0
    for signs in product((-1, 1), repeat=len(vectors)):
        cross = sum(gram[j][k] for j, a in enumerate(signs)
                    for k, b in enumerate(signs) if a > 0 > b)
        signed = [dot(row, signs) for row in zip(*vectors, strict=True)]
        value = dot(signed, signed)
        average += value
        need(dot(full, full) - value == 4 * cross, "corte de la forma", signs)
        plus += cross > 0
        minus += cross < 0
    need(average == 2 ** len(vectors) * diag and min(plus, minus) > 0,
         "media por bloques y ambos signos", plus, minus)
    return len(points), 2 ** len(vectors), plus, minus, diag


def mul(a, b):
    x, y, z, w = a
    r, s, t, u = b
    return x * r + y * t, x * s + y * u, z * r + w * t, z * s + w * u


def traces():
    """Extrae las palabras sin repetición por la diferencia de orden seis."""
    primes = (5, 7, 11, 13, 17, 19)
    rows = [((x % 3) - 1, (x % 5) - 2) for x in range(1, 98)]
    common = prod(primes)
    out = []
    for project in (False, True):
        labels = []
        for p in primes:
            v = [((x % p == 0) * p - 1) * (common // p)
                 for x in range(1, len(rows) + 1)]
            a, b, c = [sum(v[i] * r[k] * r[l] for i, r in enumerate(rows))
                       for k, l in ((0, 0), (0, 1), (1, 1))]
            labels.append((a, 0, 0, 0) if project else (a, b, b, c))
        distinct = difference = 0
        for word in permutations(labels):
            h = (1, 0, 0, 1)
            for letter in word:
                h = mul(h, letter)
            distinct += h[0] + h[3]
        for j in range(7):
            total = 0
            for bits in product((0, 1), repeat=6):
                b = tuple(dot(row, bits) for row in zip(*labels, strict=True))
                cube = mul(mul(b, b), b)
                h = mul(cube, cube)
                total += (h[0] + h[3]) * j ** sum(bits) * (6 - j) ** (6 - sum(bits))
            difference += (-1) ** (6 - j) * comb(6, j) * total
        need(distinct != 0 and difference == factorial(6) * distinct,
             "sexta diferencia", project, distinct, difference)
        out.append(str(Q(distinct, common ** 6)))
    need(out[0] != out[1], "efecto de la compresión", out)
    return tuple(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        p = powers()
        shifts = fractions_shift(args.self_test)
        examples = center(), positive(), cuts(), cuts(True), traces()
    except Violation as exc:
        print("VIOLATION:", exc)
        return 10
    print("CONTROL_OK exponentes", p, "modulaciones", shifts,
          "centro, positivas, bloques, diferencias", examples)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
