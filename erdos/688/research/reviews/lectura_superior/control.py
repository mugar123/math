#!/usr/bin/env python3
"""B-238. Intervalos y clases enteras, sin importar el control en revisión."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, lcm


def require(test, *message):
    if not test:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def scale(x, a):
    require(x >= 0, "escala", x)
    return x * a[0], x * a[1]


def digits(name, interval, expected):
    unit = Q(1, 10 ** len(expected.split(".")[1]))
    a, b = interval
    require(Q(expected) < a <= b < Q(expected) + unit, name, expected, a // unit, b // unit)


def critical():
    # Serie positiva de e. Desde el término 25, cada cociente es <= 1/26.
    lower = sum(Q(1, factorial(j)) for j in range(25))
    upper = lower + Q(26, 25 * factorial(25))
    result = 1 / upper, 1 / lower
    require(Q("0.367") < result[0] < result[1] < Q("0.368"), "corte")
    return result


@cache
def log_bounds(x):
    # Serie de -log(1-t), evaluada por Horner. Se elige t no negativo.
    x = Q(x)
    require(x > 0, "logaritmo", x)
    t = 1 - min(x, 1 / x)
    m = 115
    s = Q(0)
    for j in range(m, 0, -1):
        s = t * (s + Q(1, j))
    end = s + t ** (m + 1) / ((m + 1) * (1 - t))
    return (s, end) if x >= 1 else (-end, -s)


def primitive(y, ratio=Q(1)):
    """Integral en [0,y] de log(1+ratio*t)/(1-t)."""
    require(0 <= y < 1 and 0 < ratio <= 1, "dominio de la integral")
    m = 40
    a = s = Q(0)
    for j in range(1, m + 1):
        a += (-1) ** (j + 1) * ratio ** j / j
        require(0 < a <= 1, "coeficiente alternado", j)
        s += a * y ** (j + 1) / (j + 1)
    return s, s + y ** (m + 2) / ((m + 2) * (1 - y))


def rectangle(log_cut):
    """Los extremos de la bisección inicial son comunes a los dos problemas."""
    def value(x):
        a = sub(log_bounds(x), log_cut)
        b = log_bounds(2 - 2 * x)
        require(min(a[0], b[0]) > 0, "rectángulo degenerado")
        derivative = sub(scale(1 - x, b), scale(x, a))
        return a, b, derivative

    l, r = Q("0.4"), Q("0.46")
    require(value(l)[2][0] > 0 > value(r)[2][1], "signos iniciales")
    for _ in range(55):
        x = (l + r) / 2
        g, h = value(x)[2]
        require(g > 0 or h < 0, "signo sin certificar")
        if g > 0:
            l = x
        else:
            r = x
    a, b, left = value(l)
    c, d, right = value(r)
    require(left[0] > 0 > right[1], "signos finales")
    return (l, r), (a[0] * d[0], c[1] * b[1])


def lower_mass(z):
    x, y = log_bounds(z)
    require(1 + x > 0, "extremo bajo")
    return (1 + x) ** 2 / 2, (1 + y) ** 2 / 2


def constants():
    c, d = critical()
    # Auditoría de los decimales intermedios del informe original.
    # Esta suma no se usa en la evaluación de la integral.
    def dilog(t):
        return sum(t ** i / (i * i) for i in range(1, 31))

    digits("serie auxiliar de la línea 61",
           (dilog(c), dilog(d) + d ** 31 / (31 ** 2 * (1 - d))), "0.408754287348")
    require(d ** 11 / (121 * (1 - d)) < Q(1, 10**6), "cola tras diez términos")
    trial = Q("0.4353")
    a0, a1 = log_bounds(trial)
    b0, b1 = log_bounds(2 - 2 * trial)
    digits("ensayo de la línea 67", ((1 + a0) * b0, (1 + a1) * b1), "0.020477427927")
    critical_mass = primitive(1 - 2 * d)[0], primitive(1 - 2 * c)[1]
    short = sub(critical_mass, primitive(Q(1, 5)))
    internal = lower_mass(Q(1, 2))
    common = add(critical_mass, internal)
    theta = Q(9, 25)
    budget = sub((-1, -1), log_bounds(theta))
    full = primitive(1 - 2 * theta)
    x, box1 = rectangle((-1, -1))
    y, box2 = rectangle(log_bounds(theta))
    for label, interval, value in (
        ("S", critical_mass, "0.039207927525"),
        ("S(0.1)", short, "0.017494156065"),
        ("pares bajos", internal, "0.047079326399"),
        ("centro", common, "0.086287253924"),
        ("x crítico", x, "0.43331873752619"),
        ("x a 0.36", y, "0.42925631387468"),
        ("rectángulo crítico", box1, "0.020495712948"),
        ("rectángulo a 0.36", box2, "0.023283860770"),
        ("presupuesto", budget, "0.021651247531"),
        ("triángulo a 0.36", full, "0.044419408702"),
        ("margen de la mitad", sub(scale(Q(1, 2), full), budget), "0.000558456819"),
    ):
        digits(label, interval, value)
    require(box1[1] < budget[0] <= budget[1] < box2[0], "rectángulos y presupuesto")
    require(box2[1] < critical_mass[0] and critical_mass[1] < 2 * budget[0],
            "media unidad en el corte crítico")
    require(2 * budget[1] < full[0], "media unidad en el corte 0.36")
    require(short[0] ** 2 > 2 * Q("0.053") ** 3, "potencia de W")
    require(log_bounds(Q(429, 361))[0] * log_bounds(Q(570, 501))[0] > Q("0.02226"),
            "rectángulo interior")
    # Cambio de signo para la masa de pares (k=1) y para el factor de W (k=2).
    for k, point in [(1, "0.486085211508"), (2, "0.439321070617")]:
        def gap(z):
            return sub(sub(critical_mass, primitive(1 - 2 * z)), scale(k, lower_mass(z)))
        left = Q(point)
        right = left + Q(1, 10**12)
        require(gap(Q("0.4"))[0] > 0 > gap(Q("0.49"))[1], "comparación", k)
        require(gap(left)[0] > 0 > gap(right)[1], "frontera", k)
    # Región estricta de r6_tres_altos, por el mismo cambio de variable.
    b, z = Q("0.5005"), Q("0.999")
    old = primitive(1 - theta / (z - b), (z - b) / b)
    digits("margen de ronda 6", sub(old, scale(2, budget)), "0.000217207046")


def primes(n, first):
    sieve = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for t in range(p * p, n + 1, p):
                sieve[t] = 0
    ordered = [p for p in range(2, n + 1) if sieve[p]]
    i = ordered.index(first)
    require(i > 0 and ordered[i - 1] ** 1000 < n ** 367 < n ** 368 < first ** 1000,
            "frontera crítica", n)
    return ordered[i:]


def row(n, p, a):
    return set(range(1 + (a - 1) % p, n + 1, p))


def assignments():
    # 7 está abajo cuando n=49 y 7*11 entra en el triángulo para n=77.
    require([p for p in primes(49, 5) if p * p <= 49] == [5, 7], "raíz entera")
    n = 77
    ps = primes(n, 5)
    a, b = [p for p in ps if p * p <= n], [q for q in ps if q * q > n]
    allowed = [(p, q) for p in a for q in b if p * q <= n]
    require(allowed == [(5, 11), (5, 13), (7, 11)], "producto en la frontera")
    active = (5, 7, 11, 13)
    classes = {p: row(n, p, 1) for p in ps}
    count = different = 0
    for residues in product(*(range(p) for p in active)):
        classes.update({p: row(n, p, r) for p, r in zip(active, residues)})
        d, e = [0] * (n + 1), [0] * (n + 1)
        for p, points in classes.items():
            degree = d if p in a else e
            for x in points:
                degree[x] += 1
        w = sum(max(0, i + j - 1) for i, j in zip(d, e))
        hits = sum(j for i, j in zip(d, e) if i)
        mixed = sum(i * j for i, j in zip(d, e))
        mu = max(min(i, j) for i, j in zip(d, e))
        controlled = 0
        for p, q in allowed:
            total = len(classes[p] & classes[q])
            require(total >= 1 and abs(total * p * q - n) < p * q, "redondeo", p, q)
            controlled += total
        require(hits <= w and controlled <= mixed <= mu * w, "contabilidad", residues)
        different += int(controlled < mixed)
        count += 1
    require(count == 5005 and different > 0, "enumeración", count, different)
    return count


def common_center(n, ps, center):
    degrees = [0] * (n + 1)
    for p in ps:
        for x in row(n, p, center):
            degrees[x] += 1
    degrees.pop(0)
    h = sum(k >= 2 for k in degrees)
    w = sum(max(0, k - 1) for k in degrees)
    holes = degrees.count(0)
    floor_sum = 0
    low = [p for p in ps if p * p <= n]
    for p in low:
        for q in ps:
            if q > n // p:
                break
            if q > p:
                floor_sum += (center - 1) // (p * q) + (n - center) // (p * q)
    require(w == len(ps) - 1 + floor_sum and h == floor_sum + 1, "centro", center)
    require(w - holes == sum(degrees) - n, "presupuesto", center)
    return h, w, holes


def center_mass(n, low, classes, labels, sample):
    # Se escala por el mcm para comprobar todas las subfamilias con enteros.
    unit = lcm(*low)
    weights = {p: unit // p for p in low}
    masks = {p: sum(1 << i for i, t in enumerate(sample) if p in labels(t)) for p in low}
    sizes = [sum(weights[p] for p in labels(t)) for t in sample]
    total = sum(weights.values())
    square = sum(w * w for w in weights.values())
    # Se cobra una sola vez cada pareja aunque pase por muchos centros.
    # El corte auxiliar (59,n^(9/20)] distingue los pares de la cola.
    pairs = [(masks[p] & masks[q], len(classes[p] & classes[q]), p > 59)
             for p, q in combinations(low, 2)]
    prefix = sum(count for _, count, tail in pairs if not tail)
    suffix = [sum(weights[p] for p in labels(t) if p > 59) for t in sample]
    for selected in range(1, 1 << len(sample)):
        active = [s for i, s in enumerate(sizes) if selected >> i & 1]
        j = len(active)
        excess = sum(max(0, (v & selected).bit_count() - 1) ** 2 for v in masks.values())
        require(excess <= 2 * j * (j - 1), "primos compartidos", selected)
        require(max(0, sum(active) - total) ** 2 <= square * excess, "Cauchy", selected)
        require(sum(s * s for s in active) <= 2 * total * max(active) + 2 * j * square,
                "suma de cuadrados", selected)
        counted = sum(count for mask, count, _ in pairs if mask & selected)
        tail_bound = sum(s * s for i, s in enumerate(suffix) if selected >> i & 1)
        require((counted - prefix) * unit ** 2 <= n * tail_bound, "recorte", selected)
    return (1 << len(sample)) - 1


def upper_maximum(n, a, u, center):
    # Se maximiza primero la suma en una selección fija de parejas.
    rows = {p: row(n, p, center) for p in a}
    pairs = [rows[p] & rows[r] for p, r in combinations(a, 2)]
    sites = set.union(*pairs)
    d = {x: sum(x in points for points in rows.values()) for x in sites}
    unit = lcm(*range(1, len(a)))
    best = attained = 0
    for mask in range(1 << len(pairs)):
        selected = [points for i, points in enumerate(pairs) if mask >> i & 1]
        weights = {x: sum(x in points for points in selected) * (2 * unit // (d[x] - 1))
                   for x in sites}
        value = -3 * unit * sum(map(len, selected))
        chosen = {}
        for q in u:
            scores = [0] * q
            for x, weight in weights.items():
                scores[x % q] += weight
            value += max(scores)
            chosen[q] = scores.index(max(scores))
        e = {x: sum(x % q == residue for q, residue in chosen.items()) for x in sites}
        actual = sum(max(0, sum(2 * unit * e[x] // (d[x] - 1) for x in pts)
                         - 3 * unit * len(pts)) for pts in pairs)
        require(value <= actual, "máximo por residuos", center, mask)
        best = max(best, value)
        attained = max(attained, actual)
    require(best == attained, "falta un testigo del máximo", center)
    return Q(best, unit)


def pair_pressure(n, ps):
    # A=(.368,.4], U=(.51,.59]. La holgura de los productos es estricta.
    require(59 ** 2 * 23 ** 3 > 51 ** 2 * 25 ** 3, "margen de las masas")
    a = [p for p in ps if p ** 125 > n ** 46 and p ** 5 <= n ** 2]
    u = [q for q in ps if n ** 51 < q ** 100 <= n ** 59]
    require(a == [47, 53, 59, 61] and len(u) == 43, "bandas del ensayo")
    lo, hi = log_bounds(Q(25, 23))
    x, y = log_bounds(Q(59, 51))
    require(upper_maximum(n, a, u, 1) == 56 < n * lo * (x - 3 * hi / 2),
            "máximo con origen 1")
    require(upper_maximum(n, a, u, 0) == 59 > n * hi * (y - 3 * lo / 2),
            "máximo con origen 0")
    lower = {p: row(n, p, 1) for p in a}
    x0 = 1 + a[0] * a[1]
    d, e = [0] * (n + 1), [0] * (n + 1)
    for points in lower.values():
        for x in points:
            d[x] += 1
    for q in u:
        for x in row(n, q, x0):
            e[x] += 1
    mixed = sum(i * j for i, j in zip(d, e))
    one = sum(j for i, j in zip(d, e) if i == 1)
    charge = remainder = Q(0)
    cost = 0
    for p, r in combinations(a, 2):
        pts = lower[p] & lower[r]
        mass = sum(Q(2 * e[x], d[x] - 1) for x in pts)
        if (p, r) == (47, 53):
            require(d[x0] == 2 and mass >= 86 > 3 * len(pts) == 42, "tope individual")
        charge += mass
        cost += len(pts)
        remainder += max(0, mass - 3 * len(pts))
    require(mixed == one + charge and charge <= 3 * cost + remainder, "reparto por parejas")


def centers(mutation):
    n = 2 ** 15
    ps = primes(n, 47)
    pair_pressure(n, ps)
    require(sum(n // p for p in ps) == 30055 < n < 33553 == sum((n - 1) // p + 1 for p in ps),
            "longitudes prefijadas")
    for x in (1, n // 2, n):
        expected = (1133, 4629, 6213) if x == n // 2 else (1958, 5454, 4669)
        require(common_center(n, ps, x) == expected, "datos del centro", x)

    # Todas las clases pasan por 1. La subbanda local tiene δ=1/20.
    low = [p for p in ps if p ** 20 <= n ** 9]
    require(len(low) == 14 and low[-1] == 107, "banda del centro")
    classes = {p: row(n, p, 1) for p in low}
    off = set()
    for p, q in combinations(low, 2):
        pts = (classes[p] & classes[q]) - {1}
        require(pts.isdisjoint(off) and (len(pts) + 2) * p * q >= n, "disjunción", p, q)
        off.update(pts)

    def labels(x):
        return {p for p in low if x in classes[p]}

    m, k = 47 * 53, 59 * 61
    family = [1 + j * m for j in range(1, 14)]
    require(family[-1] <= n and all(labels(t) == {47, 53} for t in family),
            "trece centros con el mismo par")
    repeated = [row(n, m, t) - {t} for t in family]
    require(sum(map(len, repeated)) == 169 and len(set.union(*repeated)) == 14,
            "repetición de una pareja")
    require(gcd(m, k) == 1 and labels(k + 1) == {59, 61}, "coprimalidad")
    first = row(n, m, m + 1) - {m + 1}
    second = row(n, k, k + 1) - {k + 1}
    require(first & second == {1}, "solapamiento entre centros")

    sample = family + [k + 1, 1, 48]
    masses = [sum(Q(1, p) for p in labels(t)) for t in sample]
    checks = center_mass(n, low, classes, labels, sample)
    require(checks == 65535, "subfamilias")
    for t, mass in zip(sample, masses):
        local = labels(t)
        diagonal = sum(Q(1, p * p) for p in local)
        off_count = sum(len(classes[p] & classes[q]) - 1 for p, q in combinations(local, 2))
        require(2 * off_count >= n * (mass ** 2 - diagonal) - 4 * comb(len(local), 2),
                "cota finita del centro", t)
    # El término cuadrático local del lema 5 debe quitar la diagonal.
    # El mutante la conserva como si también enumerase parejas distintas.
    x = 48
    group = labels(x)
    require(group == {47}, "centro de grado uno")
    pair_sum = sum(Q(2, p * q) for p, q in combinations(group, 2))
    diagonal = sum(Q(1, p * p) for p in group)
    computed = masses[-1] ** 2 - (0 if mutation else diagonal)
    require(computed == pair_sum, "diagonal local", "x=48", "calculado", computed, "real", pair_sum)
    return checks


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="omitir la diagonal en el lema 5")
    args = parser.parse_args()
    constants()
    number = assignments()
    checks = centers(args.self_test)
    if args.self_test:
        raise SystemExit(1)
    print("CONTROL_OK B-238 intervalos, fronteras,", number, "asignaciones,", checks, "subfamilias")
