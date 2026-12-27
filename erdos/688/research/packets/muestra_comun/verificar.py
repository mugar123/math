"""B-276. Controles exactos de las identidades de la prueba escrita."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import sys


N = 257
Q = (17, 19, 23, 29, 31, 37)
X = range(1, N + 1)


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def row(q, x):
    return set(range((x - 1) % q + 1, N + 1, q))


def equilibrium():
    """Una opción de peso cero y una restricción de capacidad activa."""
    centers = (1, 18)
    rows = {q: tuple(sorted({(x - 1) % q + 1 for x in centers})) for q in Q}
    c = 21
    cap = F(3, 2)
    t = c * cap / N
    mass = {q: min(F(1), F(c, q * (2 if q == 17 else 1))) for q in Q}
    weights = {(q, z): mass[q] * (int(z == 1) if q == 23 else F(1, len(rows[q])))
               for q in Q for z in rows[q]}
    values = {x: sum(w for (q, z), w in weights.items() if x in row(q, z))
              for x in centers}
    check(min(values.values()) > cap and values[1] > values[18],
          "corte activo en dos sitios", values)
    prices = {x: min(cap, value) / value for x, value in values.items()}
    cost = sum(prices[x] * values[x] ** 2 for x in centers) / N
    active = sat = zero = 0
    gradient = {}
    for q in Q:
        check(sum(weights[q, z] for z in rows[q]) == mass[q], "masa", q)
        for z in rows[q]:
            p = F(q, N) * sum(min(values[x], cap) for x in centers if x in row(q, z))
            gradient[q, z] = p
            if mass[q] == 1:
                sat += 1
                check(mass[q] * p < t, "borde", q, z, p)
            elif weights[q, z] == 0:
                zero += 1
                check(mass[q] * p >= t, "opción sin peso", q, z, p)
            else:
                active += 1
                check(mass[q] * p == t, "derivada", q, z, p)
    by_rows = sum(weights[q, z] * gradient[q, z] / q for q, z in weights)
    check(cost == by_rows and min(sat, zero, active) > 0, "precio total", cost, by_rows)
    # Redondeo por primo. Se contrasta el coste de todas las palabras posibles.
    mean = Counter()
    total = avg_cost = trials = 0
    for chosen in product(*(rows[q] for q in Q)):
        choices = list(zip(Q, chosen))
        probability = prod(weights[key] / mass[key[0]] for key in choices)
        total += probability
        trials += probability > 0
        for x in centers:
            v = sum(mass[q] for q, z in choices if x in row(q, z))
            mean[x] += probability * v
            avg_cost += probability * prices[x] * v * v / N
    correction = 0
    for x in centers:
        for q in Q:
            p = sum(weights[q, z] / mass[q] for z in rows[q] if x in row(q, z))
            correction += prices[x] * mass[q] ** 2 * p * (1 - p) / N
    check(total == 1 and mean == values and avg_cost == cost + correction,
          "redondeo", total, mean, values, avg_cost, cost + correction)
    return active, zero, sat, trials, str(cost), str(correction)


def masks():
    for flags in product((False, True), repeat=len(Q)):
        yield {q for q, flag in zip(Q, flags) if flag}


def samples(mutated):
    labels = dict(zip(Q, (1, 1, 1, 18, 18, 35)))
    rows = {q: row(q, labels[q]) for q in Q}
    # W se obtiene por los encuentros reales, también los de fuera de los centros.
    support = {x: {q for q in Q if x in rows[q]} for x in X}
    support = {x: group for x, group in support.items() if len(group) >= 2}
    check({1, 18} <= support.keys() and max(map(len, support.values())) >= 3,
          "dos centros", support)
    u = {q: F(2 + q % 4, 6) for q in Q}
    alpha = F(3, 8)
    prob = {q: alpha * u[q] for q in Q}
    cap = F(3, 4)
    degree = {x: sum(u[q] for q in group) for x, group in support.items()}
    accept = {x: min(F(1), cap / v) for x, v in degree.items()}
    price = {x: (1 / v if v >= 1 else F(0)) for x, v in degree.items()}
    queries = [(q, z) for q in Q for z in sorted({labels[q], 1, 18}) if z <= q]
    footprints = {(q, z): row(q, z) & support.keys() for q, z in queries}
    total = score = triple = 0
    exact = Counter()
    cross = Counter()
    squares = Counter()
    max_load = 0
    for sample in masks():
        prob_t = prod(prob[q] if q in sample else 1 - prob[q] for q in Q)
        total += prob_t
        v = set()
        for x, group in support.items():
            hits = len(group & sample)
            pairs = hits * (hits - 1) // 2
            score += prob_t * accept[x] * pairs
            if hits == 2:
                v.add(x)
                load = sum(u[q] * price[x] for q in group - sample)
                max_load = max(max_load, load)
                check(load <= 1, "presupuesto de sitio", sample, x, load)
            if hits > 2:
                triple += prob_t * accept[x] * pairs
        for q, z in queries:
            # Mutación: hacer pasar un extremo de la pareja por un tercero.
            if q in sample and not mutated:
                continue
            paid = {x: accept[x] * price[x] * u[q] for x in v & footprints[q, z]}
            exact[q, z] += prob_t * sum(paid.values())
            for x, y in combinations(sorted(paid), 2):
                cross[q, z, x, y] += prob_t * paid[x] * paid[y]
            squares[q, z] += prob_t * sum(accept[x] * (price[x] * u[q]) ** 2
                                          for x in v & footprints[q, z])
    target = alpha ** 2 * sum(accept[x] * (degree[x] ** 2 - sum(u[q] ** 2 for q in group))
                              for x, group in support.items()) / 2
    check(total == 1 and score == target and 0 < triple <= score * alpha * len(Q),
          "diagonal y ternas", total, score, target, triple)
    independent = 0
    for q, z in queries:
        expected = {}
        for x in footprints[q, z]:
            rest = support[x] - {q}
            chance = sum(prob[r] * prob[s] * prod(1 - prob[j] for j in rest - {r, s})
                         for r, s in combinations(sorted(rest), 2))
            expected[x] = accept[x] * price[x] * u[q] * chance
        rhs = (1 - prob[q]) * sum(expected.values())
        check(exact[q, z] == rhs, "tercero ajeno a la muestra", q, z, exact[q, z], rhs)
        check(squares[q, z] <= alpha ** 2 * u[q] ** 2 * len(footprints[q, z]) / 2,
              "cuadrados", q, z)
        for x, y in combinations(sorted(footprints[q, z]), 2):
            check(not ((support[x] & support[y]) - {q}), "un solo encuentro", x, y, q)
            value = (1 - prob[q]) * expected[x] * expected[y]
            check(cross[q, z, x, y] == value, "independencia", q, z, x, y, value)
            independent += value > 0
    check(independent > 0 and max_load > 0, "contraste no nulo", independent, max_load)
    return len(support), len(queries), independent, str(score), str(triple), str(max_load)


def shared_deletions():
    """Activar o descartar sitios sin crear dobles retroactivamente."""
    labels = dict(zip(Q, (1, 1, 1, 18, 18, 35)))
    rows = {q: row(q, labels[q]) for q in Q}
    words = ({17, 19, 23, 29}, {17, 29, 31, 37}, {19, 23, 31, 37})
    trials = rejected_triples = retained = 0
    for flags in product((False, True), repeat=6):
        blocked = set()
        removed = {q: set() for q in Q}
        recorded = []
        for j, word in enumerate(words):
            visible = {x: {q for q in word if x in rows[q] - removed[q]}
                       for x in X if x not in blocked}
            wanted = {x for x, group in visible.items()
                      if len(group) == 2 and flags[2 * j + (x % 2)]}
            recorded.append((set(blocked), wanted))
            for x, group in visible.items():
                if len(group) >= 2 and x not in wanted:
                    rejected_triples += len(group) > 2
                    for q in group:
                        removed[q].add(x)
            blocked.update(wanted)
        for word, (prior, wanted) in zip(words, recorded):
            actual = {x for x in X if x not in prior
                      and sum(x in rows[q] and x not in removed[q] for q in word) == 2}
            check(actual == wanted, "borrado común", word, flags, actual, wanted)
            trials += 1
            retained += len(actual)
        for q in Q:
            check(len(removed[q]) <= sum(len(t) - 1 for t in words if q in t),
                  "presupuesto local", q, removed[q])
    check(rejected_triples > 0 and retained > 0, "casos de borde", retained)
    return trials, rejected_triples, retained


def two_sites():
    # q=13, n=75. En cada primo ajeno hay tres elecciones observables,
    # con multiplicidades reales 1, 1, p-2.
    primes = (11, 17, 19, 23, 29, 31, 37, 41)
    counts = [(2, 1, 1), (2, 1, 1)]
    for p in primes:
        check(1 % p != 14 % p and 13 * p > 75, "sitios distintos", p)
    first = second = both = total = 0
    for state in product((0, 1, 2), repeat=len(primes)):
        hits = [(state[:4].count(i), state[4:6].count(i), state[6:].count(i)) for i in (0, 1)]
        multiplicity = prod(p - 2 for p, side in zip(primes, state) if side == 2)
        total += multiplicity
        first += multiplicity * (hits[0] == counts[0])
        second += multiplicity * (hits[1] == counts[1])
        both += multiplicity * (hits == counts)
    direct = prod(sum(prod(primes[j] - 1 for j in block if j not in chosen)
                      for chosen in combinations(block, k))
                  for block, k in zip((range(4), range(4, 6), range(6, 8)), counts[0]))
    check(total == prod(primes) and first == second == direct, "marginales", first, direct)
    ratio = F(both * total, first * second)
    upper = prod(F(p, p - 1) for p in primes)
    check(0 < ratio < upper and ratio != 1, "dependencia exacta", ratio, upper)
    return both, str(ratio)


def colored_test():
    """Contraste exacto del recuento por colores y la media de la criba."""
    labels = dict(zip(Q, (91, 91, 91, 91, 236, 236)))
    rows = {q: row(q, labels[q]) for q in Q}
    offers = {q: rows[q] | row(q, 1) for q in Q}
    chosen = {q: (row(q, 1) if q == 31 else rows[q]) for q in Q}
    sites = {x for x in X if x != 1 and sum(x in offers[q] for q in Q) >= 3}
    pairs = []
    for x in sites:
        for q, r in combinations([q for q in Q if x in chosen[q]], 2):
            if x not in rows[q]:
                q, r = r, q
            check(x in rows[q], "extremo aleatorio", q, r, x)
            others = [j for j in Q if j not in {q, r} and x in rows[j]]
            pairs.append((x, q, r, others))
    expected = 0
    for _, _, _, others in pairs:
        m = len(others)
        hits = sum(comb(m, i) * 2 ** (m - i) for i in range(1, m + 1))
        expected += 3 ** (len(Q) - m - 2) * hits
    survived = 0
    for colors in product((0, 1, 2), repeat=len(Q)):
        color = dict(zip(Q, colors))
        for _, q, r, others in pairs:
            survived += color[q] == 0 and color[r] == 1 and any(color[j] == 2 for j in others)
    check(survived == expected and 0 < survived < len(pairs) * 3 ** len(Q),
          "coloración", survived, expected, pairs)
    # La media en un residuo y el máximo en los residuos no son equivalentes.
    # Se calcula la energía por histograma y por producto de dos posiciones.
    f = Counter(x for q in (17, 19, 23) for x in rows[q] if x in sites)
    total = sum(f.values())
    energy = max_gap = 0
    for q in (29, 31, 37):
        hist = [sum(f[x] for x in row(q, z)) for z in range(1, q + 1)]
        histogram = sum(F((q * h - total) ** 2, q) for h in hist)
        expanded = sum(f[x] * f[y] * (q * ((x - y) % q == 0) - 1) for x in f for y in f)
        check(histogram == expanded, "segundo momento", q, histogram, expanded)
        energy += histogram
        max_gap += q * max(hist) - sum(hist)
    check(max_gap > 0 and 0 < energy <= (max(Q) ** 2 + 13 * N) * sum(y*y for y in f.values()),
          "criba y máximo", energy, max_gap)
    return len(pairs), survived, energy.numerator, max_gap


def powers():
    # Millonésimas en los exponentes. Se duplican los que llevan una raíz.
    a, b, ell, cap, low = 501000, 502000, 64000, 57750, 57600
    one = 1000000
    k = 2 * b - one
    cuts = (53500 - low + k, low - cap, 2 * cap - 120000 + k,
            ell - 100000 + k, 2 * k - 2 * ell + 120000)
    alpha = -(one - b) // 2
    errors = (3 * (b + alpha) - 2 * b, alpha + ell, 140000 + b + alpha + 100000 - (one - b),
              880000 - b + alpha - 140000, b + alpha - a, 880000 - b + 2 * (b + alpha - a))
    gains = (alpha + b // 2, one + 2 * (b + alpha - a) - b, 2 * (b + alpha) - b)
    check(max(cuts) <= 0 and all(x < 0 for x in cuts[:-1]), "recortes", cuts)
    check(max(errors) < 0 and min(gains) > 0, "muestreo", errors, gains)
    return cuts, errors, gains


def main():
    check(sys.argv[1:] in ([], ["--self-test"]), "argumentos", sys.argv[1:])
    balance = equilibrium()
    sample = samples("--self-test" in sys.argv)
    print("CONTROL_OK equilibrio", balance, "muestras", sample, "borrados", shared_deletions(),
          "dos_sitios", two_sites(), "colores", colored_test(), "potencias", powers())


if __name__ == "__main__":
    main()
