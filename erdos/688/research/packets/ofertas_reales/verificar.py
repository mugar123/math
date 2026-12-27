"""B-280. Contrastes enteros de distribución, listas y pares de filas."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def divisors(x):
    return [d for d in range(1, x + 1) if x % d == 0]


def factors(x):
    result = Counter()
    for p in range(2, x + 1):
        while x % p == 0:
            result[p] += 1
            x //= p
    return result


def vaughan():
    """Coeficientes de log p por separado en la identidad de convolución."""
    top = 216
    div = {x: divisors(x) for x in range(1, top + 1)}
    log = {x: factors(x) for x in div}
    mu = {x: (-1) ** len(f) if max(f.values(), default=0) <= 1 else 0
          for x, f in log.items()}
    lam = {x: Counter({next(iter(f)): 1}) if len(f) == 1 else Counter()
           for x, f in log.items()}
    terms = [0] * 4
    trials = 0
    for u, v in product((1, 3, 10, 83), (1, 4, 17, 100)):
        for x in div:
            actual = Counter()
            if x <= v:
                actual.update(lam[x])
                terms[0] += bool(lam[x])
            for d in div[x]:
                y = x // d
                if d <= u:
                    for p, k in log[y].items():
                        actual[p] += mu[d] * k
                        terms[1] += bool(mu[d])
                for e in div[y]:
                    if d <= u and e <= v:
                        sign, i = -1, 2
                    elif d > u and e > v:
                        sign, i = 1, 3
                    else:
                        continue
                    for p, k in lam[e].items():
                        actual[p] += sign * mu[d] * k
                        terms[i] += bool(mu[d])
            check(actual == lam[x], "convolución", u, v, x, actual, lam[x])
            trials += 1
    check(min(terms) > 0, "uso de los cuatro términos", terms)
    return trials, tuple(terms)


def inverses():
    """Cuarto momento completo, energía del intervalo e identidad factorizada."""
    full = short = energy = nonzero = 0
    for q in (23, 31, 47, 71, 101, 127):
        inv = {x: pow(x, -1, q) for x in range(1, q)}
        table = Counter(((x + y) % q, (ix + iy) % q)
                        for x, ix in inv.items() for y, iy in inv.items())
        fourth = sum(v * v for v in table.values())
        check(table[0, 0] == q - 1 and fourth <= 3 * q * q,
              "cuarto momento", q, fourth)
        for (s, t), count in table.items():
            if s:
                check(t and count <= 2, "suma no nula", q, s, t, count)
        full += fourth
        for d in range(1, isqrt(q) + 1):
            pairs = list(product(range(1, 2 * d + 1), repeat=2))
            hist = Counter()
            by_factor = Counter()
            for a, b in pairs:
                s = (inv[a] + inv[b]) % q
                check(s != 0, "suma inversa corta", q, a, b)
                c = inv[s]
                V = isqrt(q // d)
                v = min(range(1, V + 1), key=lambda h: min(h * c % q, -h * c % q))
                u = (v * c + q // 2) % q - q // 2
                check(0 < abs(u) <= 2 * isqrt(q * d), "palomar", q, d, u, v)
                j, rem = divmod(v * a * b - u * (a + b), q)
                rhs = u * u + v * j * q
                check(rem == 0 and rhs % q and (v * a - u) * (v * b - u) == rhs,
                      "producto", q, a, b, j, rem, rhs)
                check(j * j * q <= 144 * d ** 3, "tamaño del índice", q, d, j)
                hist[s] += 1
                by_factor[c] += 1
                nonzero += j != 0
                short += 1
            check(sum(k * k for k in hist.values()) ==
                  sum(k * k for k in by_factor.values()), "energía", q, d)
            energy += sum(k * k for k in hist.values())
    check(nonzero > 0, "índices no nulos", nonzero)
    return full, short, energy, nonzero


def row(n, q, z):
    return set(range(z % q or q, n + 1, q))


def subsets(values):
    seq = sorted(values)
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


GROUPS = ((17, 19), (23, 29), (31, 37), (41, 43))


def group_law(mutated):
    """Enumerar los centros, respetando la exclusión entre primos del grupo."""
    n = 127
    total = marks = 0
    for x in range(1, n + 1):
        odds = []
        counts = []
        for group in GROUPS:
            by_center = [sum((x + a) % q == 0 for q in group)
                         for a in range(1, n + 1)]
            check(max(by_center) <= 1, "dos primos del grupo", x, group)
            count = sum(by_center)
            counts.append((n - count, count))
            probs = [F((x + n) // q - x // q, n) for q in group]
            check(sum(probs) == F(count, n), "extremos del centro", x, group)
            # Supuesto falso del negativo: cada primo elige su propio centro.
            if mutated:
                odds.extend(probs)
            else:
                odds.append(sum(probs))
            marks += count
        direct = sum(prod(c[k] for k, c in zip(flags, counts))
                     for flags in product((0, 1), repeat=len(GROUPS))
                     if sum(flags) == 2)
        p2 = sum(odds[i] * odds[j] *
                 prod(1 - p for k, p in enumerate(odds) if k not in (i, j))
                 for i, j in combinations(range(len(odds)), 2))
        check(p2 == F(direct, n ** len(GROUPS)), "centros independientes", x,
              p2, F(direct, n ** len(GROUPS)))
        lower = (1 - sum(odds)) * (sum(odds) ** 2 - sum(p * p for p in odds)) / 2
        check(0 < lower <= p2, "cota de dos grupos", x, lower, p2)
        total += direct
    return n, marks, total


def reserve():
    """Controlar cada subpalabra y la varianza exacta de las aristas retenidas."""
    n = 127
    centers = (6, 7, 9, 2)
    labels = {q: a for group, a in zip(GROUPS, centers) for q in group}
    check(all(prime(q) for q in labels) and min(labels) ** 2 > 2 * n,
          "primos de la reserva", labels)
    check(all((a - b) % q for a, b in combinations(centers, 2) for q in labels),
          "diferencias en la reserva", labels)
    graph = {}
    for x in range(1, n + 1):
        pair = tuple(q for q, a in labels.items() if (x + a) % q == 0)
        if len(pair) == 2:
            q, r = pair
            check(labels[q] != labels[r] and pair not in graph.values(),
                  "arista simple", x, pair)
            graph[x] = pair
    check(len(graph) == 9 and n in graph, "reserva y borde", graph)
    banned = 0
    for a in range(-n, n + 1):
        for x, (q, r) in graph.items():
            direct = (x + a) % (q * r) == 0
            modular = (a - labels[q]) % q == (a - labels[r]) % r == 0
            check(direct == modular and (not direct or a not in centers),
                  "polinomio lineal", x, q, r, a)
            banned += direct
    check(banned >= len(graph), "prohibiciones no triviales", banned)
    graph.pop(22)
    graph.pop(28)
    rows = {q: row(n, q, -a) for q, a in labels.items()}
    rows[17].remove(28)
    word_count = 0
    p = F(1, 3)
    mean = second = mass = F(0)
    for word in subsets(labels):
        weight = p ** len(word) * (1 - p) ** (len(labels) - len(word))
        retained = 0
        for x, (q, r) in graph.items():
            double = sum(x in rows[u] for u in word) == 2
            check(double == (q in word and r in word), "arista inducida", x, word)
            retained += double
        mass += weight
        mean += retained * weight
        second += retained * retained * weight
        word_count += 1
    adjacent = sum(bool(set(i) & set(j)) for i, j in combinations(graph.values(), 2))
    variance = (len(graph) * (p ** 2 - p ** 4) + 2 * adjacent * (p ** 3 - p ** 4))
    check(mass == 1 and mean == p ** 2 * len(graph) and second - mean ** 2 == variance,
          "varianza de la reserva", mass, mean, second, variance)
    return banned, word_count, adjacent, str(mean), str(variance)


def centered():
    """Comprobar el doble recuento en (10d) y la factura por centro de (20)."""
    n = 251
    high = (37, 41, 43, 47, 53)
    labels = {11: 1, 13: 1, 17: 1, 19: 4, 23: 0}
    lower = {p: row(n, p, a) for p, a in labels.items()}
    union = set().union(*lower.values())
    loss = sum(map(len, lower.values())) - len(union)
    tests = paid = off = 0
    cache = {}
    for a in range(-2 * n, 2 * n + 1):
        per_prime = Counter()
        for q in high:
            upper = row(n, q, -a)
            incidences = 0
            for p, z in labels.items():
                if (a + z) % p == 0:
                    continue
                count = len(upper & lower[p])
                lo, hi = (1 + a + q - 1) // q, (n + a) // q
                target = (a + z) * pow(q, -1, p) % p
                first = lo + (target - lo) % p
                check(count == int(first <= hi), "doble inversión", a, q, p)
                tests += 1
                incidences += count
                per_prime[p] += count
            cache[a, q] = max(0, incidences - len(upper & union))
            off += a + 1 < 0 and incidences > 0
        check(sum(cache[a, q] for q in high) <= 2 * loss,
              "pérdida por centro", a, loss)
        for p, sites in lower.items():
            if (a + labels[p]) % p:
                direct = sum(sum((x + a) % q == 0 for q in high) for x in sites)
                check(direct == per_prime[p], "suma recíproca", a, p, direct)
    for block in product((-1, 0, 1, 42, 121, 299), repeat=len(high)):
        bill = sum(cache[a, q] for a, q in zip(block, high))
        check(bill <= 2 * len(set(block)) * loss, "tramos y centros", block, bill)
        paid += bill > 0
    check(off > 0 and paid > 0, "coste no trivial", off, paid)
    return tests, off, loss, paid


def geometry():
    n = 60000
    core = (1009, 1013, 1019, 1021, 1031, 1033)
    high = core + (1039, 1049, 1051, 1061, 1063, 1069, 1087, 1091, 1093, 1097)
    centered = (191, 223, 227, 229, 233, 239)
    fixed = (67, 71, 73, 79, 83, 89, 97, 101, 103, 107)
    check(all(prime(p) for p in high + centered + fixed) and
          min(high) * min(fixed) > n, "módulos", high, centered, fixed)
    a = core[0] ** 2 - 10000
    labels = {p: -a % p for p in centered}
    labels.update({p: (3 * p // 10 + 69) % p for p in fixed})
    low = set().union(*(row(n, p, z) for p, z in labels.items()))
    tests = off = zeros = 0
    for sign_a in (a, -a, -1, 0):
        for q in high:
            for p in centered:
                l0, l1 = (sign_a + p) // p, (sign_a + n) // p
                inv = pow(p, -1, q)
                congruences = {x % q for x in row(n, p, -sign_a)}
                for z in range(1, q + 1):
                    target = (z + sign_a) * inv % q
                    first = l0 + (target - l0) % q
                    check((first <= l1) == (z % q in congruences),
                          "inversión", sign_a, p, q, z, l0, l1, first)
                    tests += 1
                    off += (first <= l1 and first < 0)
                    zeros += (first <= l1 and first == 0)
    check(off > 0 and zeros > 0, "cocientes de borde", off, zeros)
    rho = F(7, 50)
    options = {}
    for q in high:
        counts = Counter(x % q for x in low)
        options[q] = {z for z in range(q) if counts[z] * q <= rho * n}
        if q in core:
            check(-a % q in options[q], "clase centrada", q)
            for p in centered:
                check(not row(n, p, -a) & row(n, q, -a), "exclusión", p, q)
        for z in range(q):
            check((z in options[q]) == (len(row(n, q, z) & low) * q <= rho * n),
                  "lista por unión", q, z)
    multiplicity = Counter()
    for q, allowed in options.items():
        for z in allowed:
            multiplicity.update(row(n, q, z))
    sites = {}
    for u, v in combinations(core, 2):
        x = u * v - a
        check(row(n, u, -a) & row(n, v, -a) == {x} and x not in sites,
              "producto y encuentro", u, v, x)
        degree = sum(x % q in options[q] for q in high)
        check(degree == multiplicity[x], "lista completa", x, degree)
        sites[x] = (u, v)
    good = {x: pair for x, pair in sites.items() if 8 <= multiplicity[x] <= 14}
    check(6 <= len(good) < len(sites), "cortes de multiplicidad", len(good))
    seen = 0
    best = None
    for removed in combinations(good, 2):
        blocked = {removed[0]}
        deleted = {q: set() for q in core}
        deleted[good[removed[1]][0]].add(removed[1])
        support = {x for x, (u, v) in good.items() if x not in blocked
                   and x not in deleted[u] and x not in deleted[v]}
        check(len(support) == len(good) - 2, "borrados", removed)
        for red in combinations(core, 2):
            f = {x: len(set(red) & set(good[x])) for x in support}
            check(sum(t * t for t in f.values()) <= 2 * sum(f.values()),
                  "segundo momento", removed, red)
            means = F()
            hits = 0
            for q in high:
                levels = Counter()
                for x, value in f.items():
                    levels[x % q] += value
                means += F(sum(t >= 2 for t in levels.values()), q)
                if q in core and q not in red:
                    common = sum(f[x] for x in support if q in good[x])
                    check(common == levels[-a % q], "grado azul", removed, red, q)
                    hits += common >= 2
            if hits and means:
                ratio = hits / means
                if best is None or ratio > best[0]:
                    best = (ratio, hits, means)
            seen += 1
    check(best is not None and best[0] > 100, "máximo frente a media", best)
    return (tests, off, zeros, sum(map(len, options.values())), len(sites), len(good),
            seen, best[1], str(best[2]))


def given_law():
    """Enumerar una clase o ninguna por primo, con borrados y pesos locales."""
    n = 127
    high = (17, 19, 23, 29, 31)
    options = {q: (72 % q, 111 % q) for q in high}
    laws = {q: (F(i + 1, 7), F(6 - i, 7)) for i, q in enumerate(high)}
    upper = {(q, i): row(n, q, z) for q in high for i, z in enumerate(options[q])}
    excluded = {2, 3}
    local = {key: sites - {min(sites)} for key, sites in upper.items()}
    lower = row(n, 3, 0) | row(n, 5, 1) | row(n, 7, 2)
    prices = {}
    alpha = F(1, 11)
    predicted = F(0)
    diagonal = F(0)
    cap = 5
    for x in sorted(lower - excluded):
        m = sum(x in sites for sites in upper.values())
        z = [sum(w for i, w in enumerate(laws[q]) if x in local[q, i]) for q in high]
        if m > cap or sum(z) < 1:
            continue
        prices[x] = F(1, 3) if x % 2 else F(1)
        diag = sum(p ** 2 for p in z)
        off = sum(z) ** 2 - diag
        check(diag <= sum(z) and off ==
              2 * sum(p * r for p, r in combinations(z, 2)), "diagonal por etiqueta", x)
        predicted += alpha ** 2 * prices[x] * off / 2
        diagonal += diag
    actual = exact = total = F(0)
    words = 0
    for word in product((-1, 0, 1), repeat=len(high)):
        mass = prod(1 - alpha if i < 0 else alpha * laws[q][i]
                    for q, i in zip(high, word))
        total += mass
        for x, price in prices.items():
            degree = sum(i >= 0 and x in local[q, i] for q, i in zip(high, word))
            actual += mass * price * (degree * (degree - 1) // 2)
            exact += mass * price * (degree == 2)
        words += 1
    check(total == 1 and diagonal > 0 and actual == predicted and
          actual > exact >= (1 - alpha * cap) * actual and len(set(prices.values())) == 2,
          "ley predeterminada", words, total, diagonal, actual, predicted, exact, prices)
    return words, len(prices), str(predicted), str(exact)


def exchange():
    """Maximización finita y cada cambio de (1g), incluido r=q."""
    n = 127
    blocks = ((17, 19, 23), (29, 31, 37, 41))
    lower = [row(n, p, a) for p, a in ((3, 0), (5, 1), (7, 2), (11, 0))]
    degree = {x: sum(x in cells for cells in lower) for x in range(1, n + 1)}
    cap = {x: 2 + int(d >= 2) for x, d in degree.items()}
    rows = {q: tuple(row(n, q, z) - {1, 2} for z in (72, 111))
            for block in blocks for q in block}
    choices = []
    for block in blocks:
        choices.append([tuple(zip(qs, bits))
                        for qs in combinations(block, len(block) // 2)
                        for bits in product((0, 1), repeat=len(qs))])
    data = {}
    for chunks in product(*choices):
        word = tuple(letter for part in chunks for letter in part)
        y = Counter(x for q, z in word for x in rows[q][z])
        value = sum(degree[x] * min(cap[x], k) for x, k in y.items())
        data[word] = (value, y)
    best = max(v for v, _ in data.values())
    tested = shared = nonzero = maxima = 0
    for word, (score, y) in data.items():
        if score != best:
            continue
        maxima += 1
        chosen = dict(word)
        left = F(0)
        right = F(0)
        for group in blocks:
            available = [r for r in group if r in chosen]
            factor = F(len(group), len(available))
            costs = {r: sum(degree[x] for x in rows[r][chosen[r]] if y[x] <= cap[x])
                     for r in available}
            right += factor * sum(costs.values())
            for q in group:
                gains = [sum(degree[x] for x in cells if y[x] < cap[x]) for cells in rows[q]]
                left += max(gains)
                for r in ([q] if q in chosen else available):
                    for z, gain in enumerate(gains):
                        replacement = tuple(sorted([(p, b) for p, b in word if p != r] +
                                                   [(q, z)]))
                        new_score = data[replacement][0]
                        check(gain - costs[r] <= new_score - score <= 0,
                              "intercambio", word, q, r, z, gain, costs[r])
                        shared += bool(rows[q][z] & rows[r][chosen[r]])
                        nonzero += gain > 0
                        tested += 1
        check(left <= right, "promedio por bloque", word, left, right)
    check(min(shared, nonzero, maxima) > 0, "casos del intercambio", shared, nonzero)
    return len(data), best, maxima, tested, shared, nonzero


def coins():
    """Reservar y luego interpolar las monedas de dos sitios en una fila."""
    n = 127
    test = 17
    sites = (12, 46)
    high = (19, 23, 29, 31, 37, 41, 43)
    labels = dict(zip(high, (sites[0],) * 3 + (sites[1],) * 4))
    degrees = (4, 9)
    rows = {q: row(n, q, z) for q, z in labels.items()}
    for q, cells in rows.items():
        check(cells & row(n, test, sites[0]) == {labels[q]}, "sitio de consulta", q)
    y = [sum(x in cells for cells in rows.values()) for x in sites]
    p0 = [F(d, k ** 2) for d, k in zip(degrees, y)]
    costs = [k * (k - 1) for k in y]
    start = sum(p * k for p, k in zip(p0, costs))
    top = sum(costs)
    target = F(12)
    factor = (target - start) / (top - start)
    check(start < target < top and 0 < factor < 1, "presupuesto de moneda", start, top)
    accept = [p + factor * (1 - p) for p in p0]
    check(sum(p * k for p, k in zip(accept, costs)) == target, "interpolación", accept)
    alpha = F(1, 10)
    outcomes = Counter()
    for word in subsets(high):
        mass = alpha ** len(word) * (1 - alpha) ** (len(high) - len(word))
        double = [sum(x in rows[q] for q in word) == 2 for x in sites]
        for flags in product((False, True), repeat=len(sites)):
            weight = prod(p if bit else 1 - p for p, bit in zip(accept, flags))
            outcomes[tuple(d and bit for d, bit in zip(double, flags))] += mass * weight
    marginals = [sum(m for bits, m in outcomes.items() if bits[j]) for j in (0, 1)]
    check(sum(outcomes.values()) == 1 and prod(marginals) == outcomes[True, True] > 0,
          "independencia de lugares", y, outcomes, marginals)
    lower = sum(F(d * (k - 1), k) for d, k in zip(degrees, y))
    check((1 - alpha) ** max(y) * alpha ** 2 * lower / 2 <= sum(marginals)
          <= target * alpha ** 2 / 2, "cotas de la moneda", marginals)
    return tuple(y), str(factor), str(outcomes[True, True])


def powers():
    """Comparaciones de exponentes en unidades de una millonésima."""
    scale = 10 ** 6
    a, b, low, cap = 501000, 502000, 499200, 64000
    k = scale - b
    u, eps = 110000, 975000
    type_one = 2 * u + 3 * scale // 4
    type_two = scale - min(u, scale // 4) // 4
    discrepancy = 5000 + b * eps // scale
    check(max(type_one, type_two) < eps and discrepancy < k,
          "intervalos y bilineal", type_one, type_two, discrepancy, k)
    dual = 980000
    max_p = 499800
    ext_ii = (4 * scale + 3 * 6000 - min(u, 500000 - 503000 // 2)) // 4
    gap = scale - (scale + dual) * max_p // scale
    dual_sum = 5000 + b - scale + max_p * dual // scale
    check(low * (scale + 6000) > b * scale and ext_ii < dual and
          dual_sum < b - max_p - 5000 and gap > max(2 * 2500 + 5000, 10000),
          "cota dual", ext_ii, dual_sum, gap)
    check(3 * a > 2 * b and 3 * 499500 > 2 * b and
          low + a > scale and 2 * a > scale,
          "número de factores", a, b, low)
    d = 10000
    check(0 < k - 2 * d and cap > 0 and F(2000, 2 * 502) > F(19, 10),
          "desviaciones y centros", k - 2 * d, cap)
    alpha = -k // 2
    word = b + alpha
    check(2 * k > max(880000, 2 * k - 61000) and 2 * word > b,
          "borrados y productos", word, k)
    h = scale + 2 * alpha - word
    thin = alpha + k - word
    red = thin + word
    freq = red - k
    mean = red + word - scale
    sieve = 2 * b - scale + mean - 2 * freq
    check(mean < freq and sieve < h < word and thin < 0 and mean < thin + alpha,
          "palabra reducida", thin, mean, freq, sieve, h, word)
    check(3 * word < 2 * b and k < b and alpha > -a,
          "varianza y exclusión polinómica", word, b, k)
    prefix = a + alpha
    check(3 * prefix < 2 * b and 2 * prefix > b and a + 2 * alpha > 0 and
          alpha + cap < 0 and a + alpha < b + alpha, "prefijo", prefix, a, b)
    delta = 1000
    bans = scale - a - delta + a + delta // 2 + 2 * alpha
    check(bans == b - delta // 2 and bans < b, "prohibiciones", bans, b)
    check(2 * 53500 + 3 * (2 * b - scale) < 120000 and
          53500 + 2 * b - scale < 57600 < 61000, "recorte del grado")
    return (prefix, bans, type_one, type_two, discrepancy, ext_ii, gap, dual_sum, k - 2 * d,
            word, h, thin, red, mean, sieve, word - sieve)


def main():
    args = sys.argv[1:]
    check(args in ([], ["--self-test"]), "argumentos", args)
    group_data = group_law(bool(args))
    print("CONTROL_OK", "grupos", group_data, "reserva", reserve(),
          "inversos", inverses(), "convolución", vaughan(), "centros", centered(),
          "listas", geometry(), "ley", given_law(), "intercambios", exchange(),
          "monedas", coins(), "potencias", powers())


if __name__ == "__main__":
    main()
