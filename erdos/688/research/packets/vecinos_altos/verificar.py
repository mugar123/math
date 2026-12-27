"""B-271. Controles finitos independientes de las estimaciones asintóticas."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, lcm, perm
import sys


N = 257
P = (11, 13)
Q = (29, 31, 37, 41)
I = range(1, N + 1)
PAIRS = tuple(combinations(Q, 2))


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def meet(q, z, r, y):
    if z == 0 or y == 0:
        return 0
    j = (y - z) * pow(q, -1, r) % r
    return z + j * q if j <= (N - z) // q else 0


def options():
    rows = {(q, z): set(range(z, N + 1, q)) for q in Q for z in range(1, q + 1)}
    occupied = {x for x in I if any((x - 1) % p == 0 for p in P)}
    lists = {q: tuple(z for z in range(1, q + 1) if not rows[q, z] & occupied)
             for q in Q}
    checks = first = last = misses = 0
    for q, r in PAIRS:
        for z, y in product(range(1, q + 1), range(1, r + 1)):
            x = meet(q, z, r, y)
            direct = rows[q, z] & rows[r, y]
            check(direct == ({x} if x else set()) and x == meet(r, y, q, z),
                  "índice", q, z, r, y, direct, x)
            checks += 1
            first += x == 1
            last += x == N
            misses += x == 0
    check(first == last == len(PAIRS) and misses > 0, "extremos", first, last, misses)
    mult = Counter(x for q in Q for z in lists[q] for x in rows[q, z])
    for q in Q:
        rows[q, 0] = set()
    return lists, rows, mult, (checks, first, last, misses)


def quantifiers(lists, rows, mult, mutated):
    # Cada par no ordenado se cobra en un extremo. El precio depende
    # de la opción propia y de la etiqueta, nunca de la opción del vecino.
    def price(q, z, r):
        return int(q == 41 or
                   (q == 29 and (z, r) in ((4, 31), (26, 37))) or
                   (q == 37 and ((z == 17 and r == 29) or
                                 (z in (2, 28) and r == 31))))

    for q, r in PAIRS:
        for z, y in product(lists[q], lists[r]):
            check(price(q, z, r) + price(r, y, q) >= bool(meet(q, z, r, y)),
                  "precio por incidencia", q, z, r, y)
    dual = sum(max(sum(price(q, z, r) for r in Q if r != q) for z in lists[q])
               for q in Q)
    near = {}
    erased = {}
    for q in Q:
        scores = []
        robust = []
        for z in lists[q]:
            sites = {r: {meet(q, z, r, y) for y in lists[r]} - {0}
                     for r in Q if r != q}
            scores.append(sum(bool(points) for points in sites.values()))
            robust.append(min(sum(bool(points - {x}) for points in sites.values())
                              for x in rows[q, z]))
        near[q] = max(scores)
        erased[q] = max(robust)

    direct = reciprocal = min_deg = optima = choices = 0
    profile = None
    masked_max = 0
    clipped = Fraction()
    caps = tuple(Fraction(N, 3 * q) for q in Q)
    root = 113
    nonroot = 207 + 29 * 31
    for values in product(*(lists[q] for q in Q)):
        a = dict(zip(Q, values))
        degree = Counter(x for q in Q for x in rows[q, a[q]])
        score = sum(d * (d - 1) for d in degree.values())
        if score > direct:
            direct, optima, profile = score, 1, values
        elif score == direct:
            optima += 1

        # El mutante permite sustituir y por separado para cada par dirigido.
        projected = [sum(any(meet(q, a[q], r, y)
                             for y in (lists[r] if mutated else (a[r],)))
                         for r in Q if r != q) for q in Q]
        reciprocal = max(reciprocal, sum(projected))
        min_deg = max(min_deg, min(projected))
        clipped = max(clipped, sum(map(min, caps, projected)))

        def kept(x, q, r):
            if x in (91, 154) or x == max(rows[q, a[q]]) or x == max(rows[r, a[r]]):
                return False
            if not 2 <= mult[x] <= 3:
                return False
            return all((a[q] - t) % q or (a[r] - t) % r for t in (root, nonroot))

        selected = sum(bool(x) and kept(x, q, r) for q, r in PAIRS
                       for x in (meet(q, a[q], r, a[r]),))
        by_site = 0
        for x, d in degree.items():
            if d >= 2 and x not in (91, 154) and 2 <= mult[x] <= 3:
                colors = [q for q in Q if x in rows[q, a[q]] and x + q <= N]
                by_site += sum(all((x - t) % (q * r) for t in (root, nonroot))
                               for q, r in combinations(colors, 2))
        check(selected == by_site, "borrados y polinomios", values, selected, by_site)
        masked_max = max(masked_max, selected)
        choices += 1
    check(reciprocal == direct, "una clase común por compañero, sitios", direct,
          "máximos", reciprocal)
    check(2 * dual == direct < sum(near.values()) and min_deg < min(near.values()),
          "separación", direct, dual, near, min_deg)
    check(clipped < sum(caps) and all(near[q] >= c > 2 for q, c in zip(Q, caps)),
          "cuota común recortada", clipped, caps)
    return (choices, tuple(near.values()), tuple(erased.values()), direct, min_deg,
            dual, optima, profile, masked_max, str(clipped), str(sum(caps)))


def marks(lists, rows):
    choices = records = strict = 0
    for values in product(*((0,) + lists[q] for q in Q)):
        hits = Counter(x for q, z in zip(Q, values) for x in rows[q, z])
        loss = sum(d - 1 for d in hits.values())
        num = 0
        for flags in product((False, True), repeat=len(Q)):
            marked = set().union(*(rows[q, z] for q, z, flag in zip(Q, values, flags)
                                   if flag))
            cost = sum(d if x in marked else d * (d - 1) for x, d in hits.items())
            check(cost >= loss, "coste inferior de las marcas", values, flags)
            strict += cost > loss
            num += cost
            records += 1
        exact = sum((1 << (len(Q) - d)) * (d * ((1 << d) - 1) + d * (d - 1))
                    for d in hits.values())
        check(num == exact, "media de las marcas", values, num, exact)
        check(2 * num <= (1 << len(Q)) * (sum(hits.values()) + 4 * loss),
              "coste superior de las marcas", values, num)
        choices += 1
    return choices, records, strict


def linear(lists, mult):
    # Estimaciones con probabilidad 1/2, error 1/7 y cuota 1/3.
    # Todas las magnitudes están en unidades de 1/unit.
    unit = 3 * lcm(*Q)
    k = {q: N * unit // q for q in Q}
    options_q = tuple((q, z) for q in Q for z in lists[q])
    edges = {}
    for q, z in options_q:
        for r, y in options_q:
            x = meet(q, z, r, y) if q != r else 0
            edges[q, z, r, y] = (unit if x else 0,
                                  min(unit, 2 * unit // mult[x]) if x else 0)

    def degrees(table):
        return {(q, z): tuple(sum(edges[q, z, r, y][i] for r, y in table.items())
                              for i in range(2)) for q, z in options_q}

    trials = feasible = improved = checks = 0
    for t, u in product(lists[29], lists[37]):
        word = {29: t, 37: u}
        estimate = degrees(word)
        score = {v: 8 * (min(k[v[0]] // 3, 2 * d) - 2 * c)
                 for v, (d, c) in estimate.items()}
        allowed = {q: ((word[q],) if q in word else lists[q]) for q in Q}
        primal = []
        for y, h in product(lists[31], lists[41]):
            actual = {**word, 31: y, 41: h}
            data = degrees(actual)
            gap = {v: (8 * d + k[v[0]] - 14 * estimate[v][0],
                       14 * estimate[v][1] + k[v[0]] - 6 * c)
                   for v, (d, c) in data.items()}
            if all(min(slack) >= 0 for slack in gap.values()):
                primal.append((sum(score[v] for v in actual.items()), gap))
        best = sum(max(score[q, z] for z in allowed[q]) for q in Q)
        original = best
        # Un precio por una restricción de cada signo, por turnos.
        for q, z in options_q:
            for i in range(2):
                sign = 1 if i == 0 else -1
                constant = k[q] - sign * 14 * estimate[q, z][i]
                upper = constant + sum(
                    max(score[r, y] + (8 if i == 0 else -6) * edges[q, z, r, y][i]
                        for y in allowed[r]) for r in Q)
                for obj, gap in primal:
                    check(upper >= obj + gap[q, z][i] >= obj,
                          "precio de la estimación", word, q, z, i)
                    checks += 1
                best = min(upper, best)
        trials += 1
        feasible += len(primal)
        improved += bool(primal) and best < original
    check(checks > 0 and improved > 0 and feasible < 240, "ensayo lineal sin discriminación", checks)
    return trials, feasible, improved, checks


def samples(lists, rows):
    # En la primera familia adicional, 29 tiene compañeros disjuntos
    # en 91 y 236. La segunda alcanza los factoriales de orden ocho.
    extra = Q + (43, 47, 53, 59, 61)
    families = [tuple(rows[q, z] for q, z in zip(Q, values))
                for values in product(*(lists[q] for q in Q))]
    for centers in ((91, 236, 91, 91, 236, 236, 91, 91, 236), (91,) * len(extra)):
        families.append(tuple({x for x in I if (x - center) % q == 0}
                              for q, center in zip(extra, centers)))
    factorials = instances = independent = multiple = 0
    for family in families:
        k = len(family)
        total = 1 << k
        masks = {x: sum(1 << i for i, row in enumerate(family) if x in row)
                 for x in set().union(*family)}
        sizes = Counter(masks.values())
        for order in range(1, min(8, k)):
            moment = reference = without = higher = 0
            for mask, freq in sizes.items():
                d = mask.bit_count()
                reference += freq * perm(d, order)
                higher += freq * perm(d, order + 1)
                for sample in range(total):
                    h = (sample & mask).bit_count()
                    term = freq * (1 << order) * perm(h, order)
                    moment += term
                    without += term * (d - h)
            check(moment == total * reference and 2 * without == total * higher,
                  "factoriales de la muestra", k, order, moment, reference, without, higher)
            factorials += 1
        for i, row in enumerate(family):
            partners = [masks[x] ^ (1 << i) for x in row]
            check(sum(t.bit_count() for t in partners) ==
                  sum(bool(row & other) for j, other in enumerate(family) if j != i),
                  "compañero repetido", i)
            for order in range(2, min(k, 8)):
                useful = [t for t in partners if t.bit_count() >= order]
                if not useful:
                    continue
                multiple += len(useful) > 1
                direct = sum(1 << sum((t & trial).bit_count() >= order for t in useful)
                             for trial in range(total))
                predicted = Fraction(total)
                for t in useful:
                    d = t.bit_count()
                    predicted *= 1 + Fraction(sum(comb(d, j) for j in range(order, d + 1)),
                                              1 << d)
                check(predicted == direct, "independencia por sitio", i, order, direct, predicted)
                independent += 1
        instances += total
    check(multiple > 0, "ninguna fila con dos sitios útiles", multiple)
    return instances, factorials, independent, multiple


def balanced(rows):
    # Tres presupuestos, incluyendo coordenadas nulas y saturadas.
    family = tuple(rows[q, z] for q, z in zip(Q, (4, 19, 17, 9)))
    sites = {x: [i for i in range(len(Q)) if x in family[i]] for x in I}
    sites = {x: slots for x, slots in sites.items() if len(slots) >= 2}
    cases = ((20, (0, Fraction(527, 740), 1, 0)),
             (15, (Fraction(3683, 17205), 1, 1, 0)),
             (10, (1, 1, 1, Fraction(84993, 332630))))
    alpha = Fraction(1, 5)
    supports = choices = tested = strict = 0
    for denom, u in cases:
        sigma = sum(Fraction(y) / q for q, y in zip(Q, u))
        check(sigma * denom == 1 and all(0 <= y <= 1 for y in u), "masa", denom, sigma)
        load = {x: sum(Fraction(u[i]) for i in slots) for x, slots in sites.items()}
        energy = sum(y * y for y in load.values()) / N
        gradient = [Fraction(q, N) * sum(y for x, y in load.items() if x in family[i])
                    for i, q in enumerate(Q)]
        for i, j in product(range(len(Q)), repeat=2):
            if u[i] < 1 and u[j] > 0:
                check(gradient[i] >= gradient[j] and gradient[i] * sigma >= energy,
                      "transferencia", denom, i, j, gradient, energy)
                tested += 1
                strict += gradient[i] > gradient[j]
        mass = exposure = pair_mean = square = 0
        estimates = [0 for q in Q]
        for flags in product((False, True), repeat=len(Q)):
            prob = Fraction(1)
            for x, chosen in zip(u, flags):
                prob *= alpha * x if chosen else 1 - alpha * x
            mass += prob
            pairs = 0
            for slots in sites.values():
                hits = sum(flags[i] for i in slots)
                exposure += prob * (hits == 2)
                pairs += comb(hits, 2)
                for i in slots:
                    # Quitar la propia fila equivale a condicionar a su ausencia.
                    estimates[i] += prob * (hits - flags[i] == 2)
            pair_mean += prob * pairs
            square += prob * pairs * pairs
            choices += 1
        diag = sum(Fraction(u[i]) ** 2 for slots in sites.values() for i in slots)
        check(2 * pair_mean == alpha ** 2 * (energy * N - diag),
              "diagonal de la muestra", denom, pair_mean, diag)
        check(square - pair_mean ** 2 <= pair_mean + alpha ** 3 * len(Q) ** 3 and
              0 <= pair_mean - exposure <= 3 * alpha * pair_mean,
              "varianza y ternas", denom, square, pair_mean, exposure)
        check(mass == 1 and 2 * exposure <= alpha ** 2 * energy * N,
              "media de sitios", denom, mass, exposure, energy)
        for i in range(len(Q)):
            other = [load[x] - u[i] for x in sites if x in family[i]]
            lower = sum(max(0, v * v - v) for v in other) * alpha ** 2 / 4
            check(estimates[i] >= lower, "dos compañeros", i, estimates[i], lower)
            supports += lower > 0
    check(supports > 0 and strict > 0, "pesos degenerados", supports, strict)
    return choices, tested, strict, supports


def powers():
    out = []
    for b, cap in ((50200, 6400), (50120, 5975)):
        kappa = 2 * b - 100000
        sites = 2 * kappa - 2 * cap
        tail = 5350 - 6000 + kappa
        holder = 2 * 5350 + 3 * kappa + max(sites, -12000)
        check(tail < 0 and holder < 0 and b + 36900 < 100000,
              "pérdida de potencia", b, tail, holder)
        limit = (100000 - b - 1) // cap
        check(limit >= 7 and (b != 50120 or limit >= 8), "muestra común", b, limit)
        out.append((kappa, sites, tail, holder, limit))
    check(out[1][1] > -12000 and 2 * 5975 < 12000 and 5975 < 6100,
          "borrados adaptativos", out[1])
    for order in range(1, 8):
        count = 800 + 6600 * order
        length = 50200 - 2900
        variation = 75300 + 2900 * order + 400 * (order - 1)
        cost = 47350 + 50200 + 400 * (order - 1)
        check(max(count, length) < 47350 and max(variation, cost) < 100000,
              "palabras y momentos", order, count, length, variation, cost)
    return tuple(out), (count, length, variation, cost)


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    lists, rows, mult, crt = options()
    quotas = quantifiers(lists, rows, mult, bool(sys.argv[1:]))
    print("CONTROL_OK índices", crt, "cuotas", quotas, "marcas", marks(lists, rows),
          "precios", linear(lists, mult), "muestras", samples(lists, rows),
          "equilibrio", balanced(rows), "potencias", powers())


if __name__ == "__main__":
    main()
