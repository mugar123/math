"""B-287. Control independiente con datos públicos separados de las respuestas."""

from collections import Counter
from fractions import Fraction as R
from itertools import combinations, product
from math import comb, lcm, prod
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def quadratic(n, primes, vector):
    """n² por el momento de las proyecciones centradas de un vector entero."""
    total = sum(vector.values())
    result = 0
    for p in primes:
        bins = [0] * p
        for x, value in vector.items():
            bins[x % p] += value
        require(sum(bins) == total and len(vector) <= n, "proyección")
        result += p * sum(t * t for t in bins) - total * total
    return result


def noise():
    """Dos cálculos de la esperanza de (6) con β=1/3."""
    n = 143
    primes = (2, 3, 5, 7, 11)
    table = {13: 1, 17: 1, 19: 1, 23: 66, 29: 66,
             31: 57, 37: 57, 41: 57, 43: 1, 47: 1}
    tags = {x: sum(1 << i for i, (q, a) in enumerate(table.items())
                   if (x - a) % q == 0) for x in range(1, n + 1)}
    degree = {x: b.bit_count() for x, b in tags.items()}
    require(min(table) ** 2 > n and max(degree.values()) > 4, "tope")
    results = []
    for j in (1, 2):
        active = [x for x, d in degree.items() if j < d <= 4]
        fixed = {x: -4 * d for x, d in degree.items() if 0 < d <= j}
        # Cada realización de N-D se multiplica por 4 para que sea entera.
        centered, variance = {}, {}
        for d in range(j + 1, 5):
            prob = R(comb(d - 1, j) * 2 ** (d - 1 - j), 3 ** (d - 1))
            mean = second = 0
            for k in range(d + 1):
                count = (d - k) * (k == j) + k * (k == j + 1)
                val = 4 * (count / prob - d)
                require(val.denominator == 1, "escala", j, d, k)
                centered[d, k] = int(val)
                weight = comb(d, k) * 2 ** (d - k)
                mean += weight * int(val)
                second += weight * int(val) ** 2
            require(mean == 0, "media", d, j)
            variance[d] = R(second, 3 ** d)

        def kernel(x, y):
            return sum(p * ((x - y) % p == 0) - 1 for p in primes)

        independent = shared = 0
        target = quadratic(n, primes, fixed)
        target += sum(kernel(x, x) * variance[degree[x]] for x in active)
        for x, y in combinations(active, 2):
            common = (tags[x] & tags[y]).bit_count()
            require(common <= 1, "dos etiquetas", x, y)
            if common:
                shared += 1
                # (4) con beta=1/3 y escala cuadrática 16.
                cov = 8 * (3 * j + 1 - degree[x]) * (3 * j + 1 - degree[y])
                target += 2 * kernel(x, y) * cov
            else:
                independent += 1
        require(shared and independent, "falta un tipo de pareja", j)
        actual = 0
        for mask in range(1 << len(table)):
            random_part = {x: centered[degree[x], (tags[x] & mask).bit_count()]
                           for x in active}
            actual += (2 ** (len(table) - mask.bit_count())
                       * quadratic(n, primes, fixed | random_part))
        require(actual == 3 ** len(table) * target, "momento", j, actual, target)
        results.append((j, shared, independent, str(target / (16 * n * n))))
    return results


def cell_partition(n, anchors, primes):
    """Palabra finita que realiza la distribución de las dos listas sin redondeo."""
    counts = {p: prod(anchors) // p for p in anchors}
    mass = sum(R(1, p) for p in anchors)
    size = sum(counts.values())
    degree = Counter()
    sites = range(1, n + 1)
    for p in anchors:
        degree.update(range(1, n + 1, p))
    # Todas las anclas toman 1. Comprobamos (18) con error cero y
    # la condición de parada en ese vértice, sin afirmar que sea la trayectoria.
    weight = Counter()
    gradient = Counter()
    for p, h in combinations(anchors, 2):
        coeff = 2 * counts[p] * counts[h] * mass ** 2 * p * h / size ** 2
        require(coeff == 2, "ley de las listas", p, h, coeff)
        for x in range(1, n + 1, p * h):
            weight[x] += coeff
            for t in anchors:
                if t not in (p, h):
                    gradient[t, x % t] += coeff / degree[x]
    excess = {x: max(0, degree[x] - 1) for x in sites}
    require(all(weight[x] == degree[x] * excess[x] for x in sites), "factorial")
    prices = {(p, z): p * sum(excess[x] for x in range(z or p, n + 1, p))
              for p in primes for z in range(p)}
    for t in anchors:
        for b in range(t):
            require(gradient[t, b] <= gradient[t, 1]
                    and t * gradient[t, b] <= prices[t, b], "derivada", t, b)
    cells = {key: set() for key in prices}
    for x in sites:
        keys = [(p, x % p) for p in primes]
        best = min(keys, key=lambda a: (-prices[a], a))
        cells[best].add(x)
    return cells, size


def score(n, cells, scale, chosen, k):
    """Únicamente datos públicos y filas de la palabra. η=1/8."""
    answers = {}
    for (p, z), cell in cells.items():
        charge = sum(max(q, scale) * len(row & cell) for q, row in chosen.items()
                     if p * q <= n * k)
        answers[p, z] = min(8 * n * scale,
                            max(0, 8 * p * (scale * len(cell) - charge) - n * scale))
    return answers


def hidden_profiles():
    n = 540
    anchors = (11, 13, 17, 19)
    hidden = (7, 23)
    primes = tuple(sorted(anchors + hidden))
    cells, size = cell_partition(n, anchors, primes)
    high = {29: 1, 31: 1, 37: 2, 43: 4, 47: 1, 53: 5}
    rows = {q: set(range(a, n + 1, q)) for q, a in high.items()}
    cases = good = checks = 0
    # Se varían los dos residuos invisibles tras fijar todas las salidas.
    completions = []
    for x, y in product(range(7), range(23)):
        true = dict.fromkeys(anchors, 1) | {7: x, 23: y}
        used = set().union(*(cells[a] for a in true.items()))
        completions.append((true, used))
    for k in (1, 2, 3):
        scale = 17 * k
        flexible = [q for q in rows if q > scale]
        available = {p: [q for q in rows if p * q <= n * k] for p in primes}
        union = {p: set().union(*(rows[q] for q in available[p])) for p in primes}
        full_cost = {(p, z): sum(len(cell & rows[q]) for q in available[p])
                     for (p, z), cell in cells.items()}
        for mask in range(1 << len(flexible)):
            selected = {q for i, q in enumerate(flexible) if mask & (1 << i)}
            chosen = {q: row for q, row in rows.items() if q <= scale or q in selected}
            result = score(n, cells, scale, chosen, k)
            den = 8 * n * scale
            cases += 1
            success = True
            for (p, z), cell in cells.items():
                samples = sum(max(q, scale) * len(cell & chosen[q])
                              for q in available[p] if q in chosen)
                target = full_cost[p, z]
                if abs(min(2 * den, 8 * p * samples)
                       - min(2 * den, 8 * p * scale * target)) > den // 8:
                    success = False
            if not success:
                continue
            good += 1
            unit = lcm(*primes)
            costs = {}
            for (p, z), cell in cells.items():
                c = result[p, z]
                missing = max(0, n - p * len(cell))
                require(c <= 8 * scale * max(0, p * (len(cell) - full_cost[p, z])),
                        "cargo de visitas", k, p, z)
                require(den - c <= 8 * scale * (missing + p * full_cost[p, z]) + den // 4,
                        "déficit", k, p, z)
                costs[p, z] = c * (unit // p)
            by_prime = {p: sum(costs[p, z] for z in range(p)) for p in primes}
            for true, used in completions:
                paid = false = 0
                for p in primes:
                    paid += full_cost[p, true[p]]
                    false += by_prime[p] - costs[p, true[p]]
                    free = n - len(used | union[p])
                    require(false <= 8 * scale * unit * free, "presupuesto", k, p)
                    checks += 1
                require(paid <= sum(len(row & used) for row in rows.values()), "solapamiento")
    require(0 < good < cases and checks == good * 161 * len(primes), "cobertura")
    return size, cases, good, checks


def maximum_cost(mutate):
    """En la variante por máximos la visita doble solo ocupa un sitio."""
    n, p = 119, 7
    cell = set(range(1, n + 1, p))
    rows = [set(range(1, n + 1, q)) for q in (19, 23, 29, 31, 37, 41, 43)]
    degree = Counter(x for row in rows for x in cell & row)
    # K=n, todas las probabilidades son 1 y L_0=79 da η=1/3.
    require((2 * n) ** 10 <= 2 ** 79 and (2 * n) ** 10 > 2 ** 78, "precisión")
    empirical = sum(max((1 for row in rows if x in row), default=0) for x in cell)
    c = R(p, n) * (len(cell) - empirical) - R(1, 3)
    visits = sum(degree.values())
    sites = len(degree)
    # Mutación deliberada del mayorante para el coste por máximos.
    charge = visits if mutate else sites
    bound = max(0, R(p, n) * (len(cell) - charge))
    require(c <= bound, "máximo por sitio", c, ">", bound)
    require(c > R(p, n) * (len(cell) - visits), "testigo insuficiente")
    return visits, sites, str(c), str(bound)


def log_interval(a, b):
    """Integramos 1/(1-x) entre 0 y 1-b/a, con resto geométrico."""
    require(a >= b > 0, "dominio de log")
    x = R(a - b, a)
    power = x
    lower = R()
    for i in range(1, 49):
        lower += power / i
        power *= x
    return lower, lower + power / (49 * (1 - x))


def margins():
    threshold = R(999999, 1000000)
    out = []
    for t, kappa, k, goal in ((4990, 520, 2, 273), (4990, 2500, 1, 596),
                              (3690, 3679, 1, 5944)):
        end = 10000 + kappa - t
        s, upper_s = log_interval(t, 3680)
        lower, tau = log_interval(10000, end)
        fraction = 1 - tau / (k * threshold * s)
        upper = 1 - lower / (k * threshold * upper_s)
        digit = int(10 ** 8 * fraction)
        require(fraction > R(goal, 10000) and upper * 10 ** 8 < digit + 1,
                "cuota", goal, digit)
        require(k * threshold * end > t, "prefijos", kappa)
        if k == 2:
            require(k * threshold - (k + 1) * tau > R(22, 100), "cola")
        out.append(digit)
    budget = 1 - log_interval(4999, 3679)[0] - log_interval(553, 500)[0]
    fixed = 1 - budget / (2 * threshold * log_interval(499, 368)[0])
    require(budget < R(592654, 10 ** 6) and fixed > R(269, 10000), "fijas")
    return *out, int(10 ** 8 * fixed)


def dyadic():
    """Comprueba la cota doble de §6.1 para todo subconjunto de 12 primos."""
    labels = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
    unit = 128 * prod(labels)
    for mask in range(1 << len(labels)):
        errors = [p for i, p in enumerate(labels) if mask & (1 << i)]
        amount = sum(sum(p <= end for p in errors) * (unit // end)
                     for end in (32, 64, 128))
        require(amount <= 2 * sum(unit // p for p in errors), "diádicos", mask)
    return 1 << len(labels)


def tail_pairs():
    """Paso de las visitas con un dueño a parejas de sitios distintos."""
    n, p = 101, 5
    high = (11, 13, 17, 19, 23, 29)
    tau = sum(R(1, q) for q in high)
    positive = negative = strong = shared = 0
    for labels in product((1, 4), repeat=len(high)):
        rows = {q: set(range(a, n + 1, q)) for q, a in zip(high, labels)}
        for z in range(p):
            cell = set(range(z or p, n + 1, p))
            owned = set()
            scale = R(p, n)
            b = scale * len(cell)
            kernel = diag = R()
            for q in high:
                single = rows[q] & cell
                new = scale * len(single - owned)
                owned |= single
                diag += (new - b / q) ** 2
                for r in high:
                    if r == q:
                        continue
                    other = rows[r] & cell
                    distinct = sum(x != y for x in single for y in other)
                    kernel += (scale ** 2 * distinct + b ** 2 / (q * r)
                               - b * scale * (R(len(single), r) + R(len(other), q)))
            repeated = sum(len(row & cell) for row in rows.values()) - len(owned)
            lower = (scale * len(owned) - tau * b) ** 2 - diag
            lower -= 2 * tau * b * scale * repeated
            require(kernel >= lower, "parejas distintas", labels, z)
            shared += repeated > 0
            strong += kernel > lower
            positive += kernel > 0
            negative += kernel < 0
    require(min(shared, strong, positive, negative) > 0, "casos del ensayo")
    return positive, negative, shared, strong


def main():
    args = sys.argv[1:]
    require(args in ([], ["--self-test"]), "argumentos")
    variant = maximum_cost(bool(args))
    print("CONTROL_OK", "momentos", noise(), "palabra", hidden_profiles(),
          "máximo", variant, "cuotas", margins(), "diádicos", dyadic(),
          "cola", tail_pairs())


if __name__ == "__main__":
    main()
