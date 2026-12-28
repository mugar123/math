#!/usr/bin/env python3
"""B-343. Pruebas aritméticas y finitas de los pasos de la demostración."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, prod


class Violation(ValueError):
    """Fallo de una identidad o cota que se está comprobando."""


def check(condition, message):
    if not condition:
        raise Violation(message)


def primes(bound):
    table = [False, False] + [True] * (bound - 1)
    for p in range(2, isqrt(bound) + 1):
        if table[p]:
            for n in range(p * p, bound + 1, p):
                table[n] = False
    return [p for p in range(2, bound + 1) if table[p]]


def row(size, prime, centre):
    return set(range(1 + (centre - 1) % prime, size + 1, prime))


def log_bounds(q, depth=32):
    z = (q - 1) / (q + 1)
    value = sum(2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(depth))
    radius = 2 * abs(z) ** (2 * depth + 1) / ((2 * depth + 1) * (1 - z * z))
    return value - radius, value + radius


def constants():
    threshold = Q(1, 7)
    loss = (log_bounds(Q(10, 9))[0] / 7 + log_bounds(Q(35, 32))[0]
            + 9 * log_bounds(Q(15, 16))[0] / 7)
    margin = loss + 1 + log_bounds(Q(35999, 100000))[0]
    check(margin > Q(65, 10**7), "margen de la reducción condicional")
    s, upper = log_bounds(Q(3, 2))
    check(upper / 3 < threshold < 13 * s / 36, "tres centros y cota directa")
    check((4 * s - Q(3, 4)) / 6 > threshold, "altura 5/2")
    check(1 + 8 * s - Q(12, 7) > Q(2529, 1000), "altura admisible")
    penalty = (Q(19, 12) - 1) / 2 * (Q(3, 2) - Q(12, 11))
    check(penalty == Q(21, 176) and (s - penalty) / 2 > threshold,
          "dos formas de altura 19/12")
    base = Q(2, 3)
    six = (1 - base**6) / 6
    seven = (1 - base**7) / 7
    check(six == Q(665, 4374) and seven < threshold < six, "seis y siete")
    check(seven + base**7 / 7 == threshold, "déficit de mezcla")
    check(base**3 < (1 - 3 * threshold)**2, "tres opciones con pesos medios")
    cap = Q(14, 15)
    check((1 - (base / cap)**6) / 6 > threshold, "recorte alto")
    check(cap + Q(1, 30) < 1 - Q(1, 31), "exponente de la cola")
    check(Q(1, 100) + Q(1, 30) + Q(1, 200) < Q(1, 20), "marcas de grupos")
    check(Q(1, 20) + Q(1, 6) - Q(1, 4) == -Q(1, 30), "coste de listas")
    check(base < Q(5, 6)**2 and 1 - 1 / (1 + Q(1, 6)) == threshold,
          "margen de las bandas centrales")
    check(Q(2, 5) < s < upper < Q(41, 100), "masa de los cubos")
    check(Q(9, 20) * s > Q(9, 50) > threshold, "densidad de los menús")
    check(s - threshold / Q(9, 20) > Q(87, 1000), "masa fuera de ofertas")
    sieve = 10**6
    progression = 2 * 14 * 5 * 6
    check(progression == 840 and progression * 8**2 * 14 < sieve,
          "constante ponderada de (28)")
    check(32 * Q(3, 10**9) * sieve < Q(1, 10), "absorción en (32)")
    epsilon = Q(1, 128)
    rho = (1 - 3 * epsilon) / (1 + epsilon)
    rho2 = ((1 - epsilon) * rho - 2 * epsilon) / (1 + epsilon)
    check(rho == Q(125, 129) and rho2 == Q(15617, 16641)
          and Q(91, 100) < rho2 < rho**2, "ida y vuelta de (31)")
    check(Q(1, 3) + Q(1, 200) < Q(2, 5)
          and Q(2, 5) + Q(1, 6) - base == -Q(1, 10), "perfiles en §8.4")
    for a in map(Q, (0, "0.096", 1, 100000)):
        tau = 1 + 2 * a
        check((1 - a / tau) / (1 + tau) == 1 / (2 + 4 * a), "absorción en (32a)")
    price = Q(3, 10**9) * sieve
    check((1 - 32 * price) * 7 * (s - Q("0.001"))**2 - 2 * upper > Q("0.22"),
          "coste de las marcas tras el borrado en (35)")
    check(rho2**2 > Q("0.88") and 8 * price * 20 * upper / (9 * Q("0.47")**2)
          < Q("0.10"), "control de todos los borrados en (36)")
    u, limit = Q("0.019"), Q("0.406")
    check(upper < limit and 1 - log_bounds(base / Q(1, 4))[1] > u,
          "extremos para el corte 1/4")
    difference = (1 - limit) * u - Q("0.006")
    check(difference > 0 and difference**2 > price * limit * u
          and 4 * (1 - limit)**2 * u > price * limit,
          "margen y crecimiento en 1/4")
    u, limit, mass = Q("0.38378"), Q("0.40547"), Q("0.045")
    check(upper < limit and 1 - log_bounds(base / Q("0.35999"))[1] > u,
          "extremos para el corte 0.35999")
    difference = (1 - mass) * u - limit + mass - Q("0.0002")
    check(difference > 0 and difference**2 > price * mass / 4
          and 4 * (1 - u)**2 * mass > price / 4,
          "margen y crecimiento en 0.35999")
    for k in (2, 11, 61):
        labels = [base + Q(j, 3 * k) for j in range(k + 1)]
        for j in range(1, k):
            check(labels[-2] + labels[j] - 1 == labels[j - 1],
                  "escala de la palabra")


def three_centres():
    m = 64
    labels = [p for p in primes(m) if p > 16]
    centres = [1, 2, 11, 17, 32, 55, 64]
    examples = 0
    witnesses = 0
    for triple in combinations_with_replacement(centres, 3):
        i = 0 if triple[1] - triple[0] <= triple[2] - triple[1] else 1
        j = i + 1
        for offset in range(3):
            sets = [set(), set(), set()]
            for index, p in enumerate(labels):
                group = (index + offset) % 3
                a = triple[group]
                points = row(m, p, a) - {a}
                check(not sets[group] & points, "dos filas fuera del centro")
                sets[group] |= points
            u = set.union(*sets) | set(triple)
            a, b = triple[i], triple[j]
            pairs = {x: (2 * x - a, 2 * x - b) for x in range(1, m + 1)
                     if 1 <= 2 * x - a <= m and 1 <= 2 * x - b <= m}
            yset = {y for y, z in pairs.values()}
            zset = {z for y, z in pairs.values()}
            check(len(yset) == len(zset) == len(pairs), "inyección")
            check(abs(2 * len(pairs) - (m - b + a)) <= 2, "intervalo común")
            check(all((y - a) % 2 == 0 for y in yset), "paridad de Y")
            check(all((z - b) % 2 == 0 for z in zset), "paridad de Z")
            common = sets[i] & sets[j] & pairs.keys()
            for x in common:
                y, z = pairs[x]
                check(y in sets[i] and z in sets[j], "dilataciones")
                check(y - b == z - a and (y not in sets[j] or z not in sets[i]),
                      "simetría cruzada")
            bound = len(yset & (u - sets[j])) + len(zset & (u - sets[i]))
            check(len(common) <= bound, "desigualdad (3)")
            witnesses += len(common)
            examples += 1
    check(witnesses > 0, "ningún cruce activo")
    return examples, witnesses


def affine_forms():
    m = 512
    all_primes = primes(m)
    labels = [p for p in all_primes if p > 64]
    cases = [(prod(labels[:3]) - 13, 1), (-66, 6), (labels[0] * labels[1] - 21, 1),
             (6 * labels[0] * labels[3] - 30, 6)]
    largest = skipped = zeroes = 0
    for a, b in cases:
        hits = defaultdict(dict)
        for p in labels:
            points = row(m, p, -a * pow(b, -1, p))
            nz = {x for x in points if a + b * x}
            zeroes += len(points - nz)
            small = [q for q in all_primes if p * q <= m]
            for q in small:
                if b % q == 0:
                    skipped += 1
                    continue
                count = sum((a + b * x) % q == 0 for x in nz)
                check(abs(count - Q(m, p * q)) <= 2, "redondeo de (5)")
            for x in nz:
                hits[x][p] = prod(q for q in small if b % q and (a + b * x) % q == 0)
        height = max(abs(a + b), abs(a + b * m))
        for x, divisors in hits.items():
            r = len(divisors)
            largest = max(largest, r)
            for p, extra in divisors.items():
                check((a + b * x) % (prod(divisors) * extra) == 0,
                      "producto entero en (6)")
                if height**12 <= m**19 and p**12 > m**11:
                    check(r == 1, "etiqueta alta en dos formas")
            for t in (1, 2, 3):
                check((2 * t + 1) * r - r * r <= t * (t + 1), "tangente entera")
    check(largest >= 3 and skipped and zeroes, "casos frontera de (5) y (6)")
    return largest, skipped, zeroes


def conditional_peak(size, prime, exposure):
    fibres = defaultdict(Counter)
    for centre in range(1, size + 1):
        key = tuple(centre % q for q in exposure)
        fibres[key][centre % prime] += 1
    return max(Q(max(counts.values()), sum(counts.values())) for counts in fibres.values())


def group_condition(reveal_partner):
    """El mismo centro propone las clases en p y q. Ocultar solo p es incorrecto."""
    m, p, q = 512, 67, 71
    cap = Q(1, p) + Q(1, m)
    posterior = conditional_peak(m, p, (q,))
    check(posterior == Q(1, m // q) and posterior > cap, "el otro primo revela el centro")
    exposure = (q,) if reveal_partner else ()
    peak = conditional_peak(m, p, exposure)
    check(peak <= cap, f"condicionamiento en {exposure} del mismo grupo, {peak} > {cap}")
    return peak, posterior


def site_flux(active, chosen):
    """Integral en v de las contribuciones elegidas con factores comunes (1-v)."""
    answer = Q(0)
    for i, marked in enumerate(chosen):
        if not marked:
            continue
        coefficients = [1]
        for j, hit in enumerate(active):
            if j != i and hit:
                coefficients = [a - b for a, b in zip(coefficients + [0], [0] + coefficients)]
        answer += sum(Q(c, power + 1) for power, c in enumerate(coefficients))
    return answer


def potentials():
    m = 64
    points = range(1, m + 1)
    data = [[(17, 3), (19, 3), (23, 12)], [(17, 8), (29, 8)],
            [(23, 3), (31, 3), (37, 3)], [(19, 8), (37, 12)]]
    choice = {17: 0, 19: 3, 23: 2, 29: 1, 31: 2}
    indices = range(len(data))
    classes = [{p: row(m, p, z) for p, z in group} for group in data]
    subsets = list(product((0, 1), repeat=len(data)))
    trials = mixed = 0
    for alpha in (Q(1), Q(1, 2)):
        a = [sum(alpha / p for p in group) for group in classes]
        c = [sum((alpha / p for p in classes[i] if choice.get(p) == i), Q(0))
             for i in indices]
        d = [{x: alpha * sum(x in sites for sites in group.values()) for x in points}
             for group in classes]
        h = [{x: min(1, entry[x]) for x in points} for entry in d]
        chosen = [{x: min(1, alpha * sum(x in sites for p, sites in classes[i].items()
                                         if choice.get(p) == i)) for x in points}
                  for i in indices]
        excess = [sum(d[i][x] - h[i][x] for x in points) / m for i in indices]
        if alpha == 1:
            check(sum(excess) > 0, "ejemplo con exceso interno")
            for x in points:
                active = [entry[x] for entry in h]
                marked = [entry[x] for entry in chosen]
                r = int(sum(active))
                selected = int(sum(marked))
                value = site_flux(active, marked)
                check(value == (Q(selected, r) if r else 0), "flujo de (8b)")
                mixed += 0 < selected < r
        for node in (0, 1, 4):
            v = [Q(node, 5 + i) for i in indices]
            deriv = [1 - a[i] * v[i] for i in indices]
            for mask in (set(points), {x for x in points if x % 3 != 2}):
                functions = {
                    bits: {x: prod(1 - v[i] * h[i][x] for i in indices if not bits[i])
                           for x in mask}
                    for bits in subsets
                }

                def avg(values):
                    return Q(sum(values.values()), m)

                def deviation(i, test):
                    return sum(alpha * abs(Q(sum(test[x] for x in sites & mask), m)
                                           - avg(test) / p)
                               for p, sites in classes[i].items())

                full = functions[tuple(0 for _ in indices)]
                potential = avg(full)
                residuals = []
                errors = []
                derivative = Q(0)
                for i in indices:
                    test = functions[tuple(int(j == i) for j in indices)]
                    moment = Q(sum(h[i][x] * test[x] for x in mask), m)
                    kept = Q(sum(chosen[i][x] * test[x] for x in mask), m)
                    residual = a[i] * avg(test) - moment
                    error = deviation(i, test)
                    check(-error <= residual <= error + excess[i], "intervalo de R_i")
                    check(kept >= c[i] * avg(test) - excess[i] - error,
                          "cota de las ofertas elegidas")
                    check(potential == deriv[i] * avg(test) + v[i] * residual,
                          "factor al retirar un grupo")
                    check(all(0 <= test[x] - full[x] <= h[i][x] for x in mask),
                          "prueba común de (13)")
                    residuals.append(residual)
                    errors.append(error)
                    derivative -= deriv[i] * moment
                check(derivative == -sum(a) * potential + sum(residuals), "identidad (9)")
                tau = Q(1, 11)
                mean = Q(0)
                for bits in subsets:
                    weight = tau**sum(bits) * (1 - tau)**(len(data) - sum(bits))
                    mean += weight * sum(deviation(i, functions[bits]) for i in indices
                                         if bits[i])
                bound = sum(avg(entry) for entry in d) + sum(a)
                check(mean >= tau * sum(errors) - bound * tau**2, "retirada conjunta (16)")
                trials += 1
    check(mixed > 0, "faltan sitios mixtos")
    return trials, mixed


def abstract_model():
    labels = [67, 71, 73]
    length = len(labels)
    a = sum(Q(1, p) for p in labels)
    partitions = []
    cuts = {Q(0), Q(1), Q(1, length)}
    for first in labels:
        ends = []
        last = Q(0)
        for p in [first] + [q for q in labels if q != first]:
            last += 1 / (p * a)
            cuts.add(last)
            ends.append((last, p))
        check(last == 1, "longitud de la partición")
        partitions.append(ends)
    endpoints = sorted(cuts)
    index = range(length)
    rows = Counter()
    configurations = Counter()
    chosen_union = ideal = joint = Q(0)
    for bits in product((0, 1), repeat=length):
        mass = a**sum(bits) * (1 - a)**(length - sum(bits))
        for low, high in zip(endpoints, endpoints[1:]):
            middle = (low + high) / 2
            weight = mass * (high - low)
            selected = []
            for i in index:
                rest = bits[:i] + bits[i + 1:]
                configurations[i, rest] += weight
                if bits[i]:
                    p = next(q for end, q in partitions[i] if middle < end)
                    rows[i, rest, p] += weight
                    if p == labels[i]:
                        selected.append(i)
            chosen_union += weight * bool(selected)
            ideal += weight * (any(bits) and middle < Q(1, length))
            joint += weight * (0 in selected and 1 in selected)
    for (i, rest), weight in configurations.items():
        for p in labels:
            check(rows[i, rest, p] == weight / p, "independencia de los indicadores")
    check(ideal == (1 - (1 - a)**length) / length, "umbral común")
    error = sum(abs(Q(1, p) - a / length) for p in labels)
    check(0 < abs(ideal - chosen_union) <= error, "desplazamiento de umbrales")
    check(error <= length * (Q(1, min(labels)) - Q(1, max(labels))), "telescopaje")
    check(joint > Q(1, labels[0] * labels[1]), "dependencia entre designadas")
    return len(rows)


def incremental_law():
    """Comprueba la recurrencia para todos los sucesos de grado de un ejemplo."""
    m = 64
    old = [row(m, p, a) for p, a in [(17, 7), (19, 7), (23, 12)]]
    current = [(29, 7), (31, 7), (37, 12)]
    points = range(1, m + 1)
    u = {x: sum(x in sites for sites in old) for x in points}
    masks = list(product((0, 1), repeat=max(u.values()) + 1))
    trials = strict = 0
    for use in product((0, 1), repeat=len(current)):
        selected = [(p, a) for flag, (p, a) in zip(use, current) if flag]
        c = sum((Q(1, p) for p, a in selected), Q(0))
        v = {x: sum((x - a) % p == 0 for p, a in selected) for x in points}
        excess = Q(sum(max(0, v[x] - 1) for x in points), m)
        gap = max(abs(sum((v[x] - c for x in points if mask[u[x]]), Q(0)) / m)
                  for mask in masks)
        for event in product((0, 1), repeat=len(old) + len(current) + 1):
            actual = Q(sum(event[u[x] + v[x]] for x in points), m)
            trial = sum((1 - c) * event[u[x]] + c * event[u[x] + 1] for x in points) / m
            check(abs(actual - trial) <= 2 * excess + 2 * gap, "actualización de la ley")
            strict += abs(actual - trial) > 2 * excess + 2 * abs(Q(sum(v.values()), m) - c)
            trials += 1
    check(strict > 0, "este ejemplo no distingue la máscara constante")
    return trials, strict


def weighted_arcs():
    """Compara el recuento en el círculo con el de (28) mediante v=dl-ap."""
    m = 512
    labels = [p for p in primes(m) if 64 < p <= 251]
    tests = terms = 0
    regimes = set()
    for alpha in (Q(0), Q(1, 500), Q(7, 37), Q(11, 28), Q(101, 193),
                  Q(13, 53), Q(1, 3), Q(47, 101), Q(498, 499)):
        e, d, a = min((abs(alpha * d - a), d, a)
                      for d in range(1, isqrt(m) + 1)
                      for a in range(d + 1) if gcd(a, d) == 1)
        check(m * e**2 <= 4, "aproximación del arco")
        e = d * alpha - a
        scale = max(d, m * abs(e))
        regimes.add(scale == d)
        direct = {(p, l) for p in labels for l in range(1, p)
                  if min((alpha - Q(l, p)) % 1, (Q(l, p) - alpha) % 1) <= Q(1, m)}
        by_determinant = set()
        for start in (64, 128):
            groups = defaultdict(list)
            for p in labels:
                if not start < p <= 2 * start:
                    continue
                radius = (4 * scale * start) // m
                for v in range(-radius, radius + 1):
                    if not v or gcd(v, d) != 1 or (v + a * p) % d:
                        continue
                    if abs(v - p * e) > Q(d * p, m):
                        continue
                    l = (v + a * p) // d
                    check(l % p != 0 and abs(l - p * alpha) <= Q(p, m),
                          "levantamiento de la frecuencia")
                    by_determinant.add((p, l % p))
                    groups[v].append(p)
            for group in groups.values():
                check(len({p % d for p in group}) == 1
                      and (max(group) - min(group)) * scale <= 4 * d * start,
                      "clase e intervalo de denominadores")
        check(by_determinant == direct, "determinantes frente al círculo")
        terms += len(direct)
        tests += 1
    check(terms > 0 and len(regimes) == 2, "faltan regímenes del arco")
    return tests, terms


def representatives():
    """Probar con perfiles distintos ambas inclusiones necesarias para (30)."""
    m = 32**3
    labels = [p for p in primes(5000) if p > 32**2][:300]
    rows = {p: row(m, p, 13) for p in labels}
    profile = Counter(x for sites in rows.values() for x in sites)
    mean = Q(sum(profile.values()), m)
    eps = Q(1, 128)
    rho = (1 - 3 * eps) / (1 + eps)
    rho2 = ((1 - eps) * rho - 2 * eps) / (1 + eps)
    level = 8
    strong = changed = consults = 0
    for p in labels[:4]:
        # La palabra contiene una vez cada etiqueta del perfil real.
        # El representante suprime la última fila.
        totals = Counter()
        for x, multiplicity in profile.items():
            totals[x % p] += multiplicity
        removed = Counter(x % p for x in rows[labels[-1]])
        square = Q(0)
        marked = 0
        for z in range(p):
            own = len(rows[p]) if z == 13 else 0
            observed = Q(p * (totals[z] - own), m)
            alternate = observed - Q(p * removed[z], m)
            y = Q(p * sum(profile[x] - (x in rows[p]) for x in row(m, p, z)), m)
            check(y == observed and abs(observed - alternate) <= eps * (level + alternate),
                  "palabra y representante")
            full = Q(p * totals[z], m)
            square += (full - mean)**2
            if y > level:
                check(alternate > rho * level, "transmisión de la marca")
                strong += 1
            if alternate > rho * level:
                check(y > rho2 * level and full - mean > Q(level, 2),
                      "retorno de la marca al perfil común")
                marked += 1
            changed += alternate != y
            consults += 1
        check(square == Q(p**2 * sum(v*v for v in totals.values())
                          - p * sum(profile.values())**2, m**2), "centrado de (28)")
        check(marked * level**2 <= 4 * square, "pago de marcas en (30)")
    pairs = sum(sum(profile[x] - 1 for x in rows[p]) for p in labels)
    check(pairs == sum(v * (v - 1) for v in profile.values()) > 0, "diagonal de (32)")
    check(strong and changed, "no se distinguieron los perfiles")
    return consults, strong, changed, pairs


def shared_lists():
    m = 16**3
    d1, d2 = 64, 81
    labels = [p for p in primes(m) if p > 16**2 and p % d1 == 1][:9]
    check(d1 * d2 > m and gcd(d1, d2) == 1
          and len({p % d2 for p in labels}) == 9, "dos periodos")
    first = (113, 3208)
    candidates = set(range(1, m + 1))
    sizes = []
    for i, p in enumerate(labels):
        second = (3 + i*i, 155*i + 37)
        menu = {x % p for x in first + second}
        if i == 8:
            check(candidates == set(first) and {x % p for x in candidates} <= menu,
                  "predicción del menú noveno")
            break
        candidates &= set().union(*(row(m, p, z) for z in menu))
        sizes.append(len(candidates))
    check(sizes[1] > sizes[-1] == len(first), "candidato espurio al ver dos menús")
    return tuple(sizes)


def lower_masks():
    """Cuenta huecos y compara el coste cuadrático para cada máscara inferior."""
    m = 64
    low = (5, 7, 11)
    high = (17, 19, 23, 29)
    offered = {p: {3 % p, 16 % p} for p in high}
    classes = {(p, z): row(m, p, z) for p in high for z in (*offered[p], 1)}
    all_sites = set(range(1, m + 1))
    cases = positive = rounded = 0
    for initial in product((1, 4), repeat=len(low)):
        free = all_sites.difference(*(row(m, p, z) for p, z in zip(low, initial)))
        u = Q(len(free), m)
        costs = {(p, z): Q(p, m) * (len(free & sites) - u * len(sites))
                 for (p, z), sites in classes.items()}
        maximum = sum(max(costs[p, z]**2 for z in offered[p]) / p for p in high)
        for centres in product((1, 3, 16), repeat=len(high)):
            full = list(zip(high, centres))
            chosen = [(p, z) for p, z in full if z in offered[p]]
            mass = sum((Q(1, p) for p, z in chosen), Q(0))
            count = sum(len(classes[p, z]) for p, z in chosen)
            actual = sum(len(free & classes[p, z]) for p, z in chosen)
            error = sum((costs[p, z] / p for p, z in chosen), Q(0))
            energy = sum((costs[p, z]**2 / p for p, z in chosen), Q(0))
            check(error == (actual - u * count) / m, "centrado del grado en (34)")
            check(error**2 <= mass * energy <= mass * maximum, "cuadrado de (33)")
            holes = len(free.difference(*(classes[key] for key in full)))
            other = sum(len(classes[key]) for key in full if key not in chosen)
            check(holes >= len(free) - actual - other, "capacidad exterior")
            positive += error > 0
            rounded += count != m * mass
            cases += 1
    check(0 < positive < cases and 0 < rounded < cases,
          "faltan signos o redondeos en máscaras")
    return cases, positive, rounded


def erase_centre():
    m = 64**3
    labels = [p for p in primes(6000) if p > 64**2][:160]
    rows = {p: row(m, p, 13) for p in labels}
    degree = Counter(x for sites in rows.values() for x in sites)
    check(1000 * degree[13] <= m and degree[13] == len(labels),
          "presupuesto de borrado")
    marked = pairs = 0
    for p, sites in rows.items():
        hits = sum(degree[x] - 1 for x in sites)
        outside = sum(degree[x] - 1 for x in sites if x != 13)
        check(outside == 0 and p * hits > m, "consultas antes y después del borrado")
        level = 1
        while p * hits > m * level:
            marked += 1
            level *= 2
        pairs += hits
    check(pairs == sum(v * (v - 1) for v in degree.values())
          and marked > len(labels) > 0, "niveles y cruces en el centro")
    return degree[13], marked, pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="condicionar incorrectamente en el otro primo del grupo")
    args = parser.parse_args()
    try:
        constants()
        triples, hits = three_centres()
        degree, skipped, zeroes = affine_forms()
        nodes, mixed = potentials()
        atoms = abstract_model()
        steps, strict = incremental_law()
        arcs = weighted_arcs()
        words = representatives()
        predictions = shared_lists()
        masks = lower_masks()
        erasures = erase_centre()
        marginal, conditional = group_condition(args.self_test)
    except Violation as issue:
        print(f"VIOLATION: {issue}")
        return 10
    print(f"centros={triples} cruces={hits} grado={degree} excluidos={skipped} ceros={zeroes}")
    print(f"potenciales={nodes} mixtos={mixed} masas={atoms} transiciones={steps} "
          f"requieren_mascara={strict}")
    print(f"marginal={marginal} posterior={conditional}")
    print(f"arcos={arcs} palabras={words} candidatos={predictions}")
    print(f"mascaras={masks} borrado={erasures}")
    print("CONTROL_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
