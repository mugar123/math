"""B-260. Controles enteros de fases, momentos, intervalos y una raíz real."""

from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def square(weights):
    return sum(a * a for a in weights.values())


def reduce_mod(weights, modulus):
    values = Counter()
    for i, a in weights.items():
        values[i % modulus] += a
    return values


def convolve(left, right, modulus):
    result = Counter()
    for i, a in left.items():
        for j, b in right.items():
            result[(i * j) % modulus] += a * b
    return result


def energies(weights, p, q):
    """Cuadrados espectrales no normalizados por ortogonalidad exacta."""
    m = p * q
    total = sum(weights.values()) ** 2
    em = square(reduce_mod(weights, m))
    ep = square(reduce_mod(weights, p))
    eq = square(reduce_mod(weights, q))
    phi = (p - 1) * (q - 1)
    primitive = phi * em - (p - 1) * ep - (q - 1) * eq + total
    additive = m * em - p * ep - q * eq + total
    check(0 <= primitive <= additive, "proyección", p, q, primitive, additive)
    check(additive - primitive == (p + q - 1) * em - ep - eq,
          "diferencia de energías", p, q)
    return primitive, phi * em - primitive, additive


def spectral_control():
    cases = 0
    strict = 0
    repeated = 0
    for p, q in combinations((7, 11, 13, 17, 19, 23), 2):
        m = p * q
        phi = (p - 1) * (q - 1)
        for length in (2, p // 2, p - 1):
            segment = Counter(range(1, length + 1))
            fifth = Counter({1: 1})
            for _ in range(5):
                fifth = convolve(fifth, segment, m)
            check(sum(fifth.values()) == length ** 5, "quinto producto", m, length)
            moment, _, additive = energies(fifth, p, q)
            strict += moment < additive
            # Rehacer el mismo momento como convolución de cinco cocientes.
            inverse = Counter(pow(t, -1, m) for t in segment)
            ratio = convolve(segment, inverse, m)
            correlation = Counter({1: 1})
            for _ in range(5):
                correlation = convolve(correlation, ratio, m)
            check(correlation[1] == square(fifth), "cocientes", m, length)
            prim_again = sum(a * ((p - 1) * (t % p == 1) - 1)
                             * ((q - 1) * (t % q == 1) - 1)
                             for t, a in correlation.items())
            check(moment == prim_again, "décimo momento", m, length)
            for d in (1, 2, 5):
                weights = Counter(j % m for j in range(1, d * m, 3)
                                  if gcd(j, m) == 1)
                repeated += max(weights.values()) > 1
                conv = convolve(weights, segment, m)
                pr, imp, _ = energies(conv, p, q)
                # Hölder elevado a cinco, denominadores eliminados.
                bound = phi ** 4 * sum(weights.values()) ** 2 * square(weights) ** 4
                check(pr ** 5 <= bound * moment, "Hölder", m, length, d)
                check(imp <= sum(weights.values()) ** 2 * (p + q - 2) * length,
                      "conductor primo", m, length, d)
                cases += 1
    return cases, strict, repeated


def rows(n, classes):
    hits = defaultdict(list)
    for p, center in classes.items():
        for x in range((center - 1) % p + 1, n + 1, p):
            hits[x].append(p)
    sites = defaultdict(list)
    for x, primes in sorted(hits.items()):
        for e in combinations(sorted(primes), 2):
            sites[e].append(x)
    for e, xs in sites.items():
        step = prod(e)
        reference = [t for t in range(1, step + 1)
                     if all((t - classes[p]) % p == 0 for p in e)]
        check(len(reference) == 1 and xs == list(range(reference[0], n + 1, step)),
              "progresión completa", e)
    return hits, sites


def local_matches(hits):
    edges = []
    remaining = 0
    for x, primes in sorted(hits.items()):
        if len(primes) < 2:
            continue
        pending = set(combinations(sorted(primes), 2))
        left = []
        while pending:
            e = min(pending)
            pending.remove(e)
            choices = [b for b in pending if set(e).isdisjoint(b)]
            if choices:
                b = min(choices)
                pending.remove(b)
                edges.append((x, e, b))
            else:
                left.append(e)
        check(all(set(e).intersection(b) for e, b in combinations(left, 2))
              and len(left) <= len(primes) - 1 + (len(primes) == 3),
              "sobrantes", x, len(left))
        remaining += len(left)
    check(2 * len(edges) + remaining == sum(len(s) * (len(s) - 1) // 2
                                             for s in hits.values()), "balance")
    return edges


def phase_control(mutant):
    primes = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
    n = 4800
    cases = terms = gaps = negative = same_second = 0
    for centers in ((1999,) * 10, (0,) * 10,
                    (701, 701, 701, 701, 1024, 1024, 1347, 1347, 1670, 1670)):
        hits, sites = rows(n, dict(zip(primes, centers)))
        edges = local_matches(hits)
        by_second = defaultdict(list)
        for x, e, b in edges:
            by_second[b].append((x, e))
            by_second[e].append((x, b))
        for b, links in by_second.items():
            m = prod(b)
            check(len(set(x for x, _ in links)) == len(links), "capacidad", b)
            check(len(set(e for _, e in links)) == len(links), "raíz única", b)
            same_second += len(links) > 1
            floor_step = min(prod(e) for _, e in links)
            limit = n // floor_step
            check(0 < limit < min(primes), "escala", b, floor_step)
            weights = Counter(prod(e) % m for _, e in links)
            residues = convolve(weights, Counter(range(1, limit + 1)), m)
            upper = Counter(residues)
            upper.update({(-c) % m: a for c, a in residues.items()})
            check(sum(upper.values()) == 2 * limit * len(links), "dos signos", b)
            for k, ell in ((1, 0), (1, -1), (-1, 0), (-3, 2), (2, -3)):
                raw = Counter()
                seen = Counter()
                cb = sites[b][0]
                offset = (k + ell + 1 - int(mutant)) * cb
                for x, e in links:
                    for y in sites[e]:
                        if y == x:
                            continue
                        t, rem = divmod(y - x, prod(e))
                        check(rem == 0 and 0 < abs(t) <= limit, "índice", x, e, y)
                        c = t * prod(e) % m
                        raw[c] += 1
                        negative += t < 0
                        for z in sites[b]:
                            v = k * y + ell * x + z
                            observed = v % m
                            proposed = (offset + k * c) % m
                            check(observed == proposed, "fase", x, e, b,
                                  k, ell, y, z, observed, proposed)
                            terms += 1
                        seen[observed] += 1
                check(square(raw) == square(seen), "norma de (7)", k, ell, b)
                check(all(a <= upper[c] for c, a in raw.items()),
                      "mayorante de (9)", b)
                gaps += sum(upper.values()) - sum(raw.values())
                cases += 1
    check(same_second > 0 and negative > 0 and gaps > 0, "cobertura de fases",
          same_second, negative, gaps)
    return cases, terms, negative, gaps, same_second


def discrepancy(n, left, right, scale, k, shift, sums):
    """Máximo de n*scale veces el déficit de (14) por prefijos."""
    denom = len(right[1])
    selected = set(right[0])
    best = 0
    for y in left[0]:
        total = lo = 0
        for z in range(1, n + 1):
            total += n * (scale // denom) * (z in selected)
            total -= scale * (k * y + shift + z in sums)
            best = max(best, total - lo)
            lo = min(lo, total)
    return best


def smooth_control():
    cases = positive = strict = delayed = 0
    for n in (31, 44, 53):
        for a, b in ((1, 1), (2, 3), (3, 2)):
            row_y = tuple(range(1, n + 1, a))
            row_u = tuple(range(2 if b > 1 else 1, n + 1, b))
            y0 = tuple(y for y in row_y if y % 7 not in (0, 2))
            u0 = tuple(z for z in row_u if z % 11 not in (0, 4))
            Y, U = (y0, row_y), (u0, row_u)
            den = len(row_y) * len(row_u)
            for k in (-3, -1, 1, 2, 4):
                shift = -n // 3
                sums = {k * t + shift + s for t in y0 for s in u0}
                sums.update(k * s + shift + t for t in y0 for s in u0)
                err = max(discrepancy(n, Y, U, den, k, shift, sums),
                          discrepancy(n, U, Y, den, k, shift, sums))
                for size in (n // 2, n):
                    for left, right in ((Y, U), (U, Y)):
                        rad = 1
                        width = abs(k)
                        rho = err + den * width * (rad + 1)
                        # Escala común L*den. Todas las cantidades son enteras.
                        Q = {k * (t + j) + r for t in left[0]
                             for j in range(-rad, rad + 1) for r in range(width)}
                        thick = {t + j for t in left[0] for j in range(-rad, rad + 1)}
                        check(len(Q) == width * len(thick), "dilatación", k)
                        f = Counter(z - j for z in right[0] for j in range(size))
                        f = {z: m * n * (den // len(right[1])) for z, m in f.items()}
                        g = Counter(w - j for w in sums for j in range(size))
                        check(sum(g.values()) == size * len(sums), "masa alisada")
                        check(sum(f.values()) * len(right[1]) ==
                              size * den * n * len(right[0]), "masa de la fila")
                        levels = {z: v - rho for z, v in f.items() if v > rho}
                        for z, v in levels.items():
                            check(min(g[shift + t + z] for t in Q) * den >= v,
                                  "niveles de (15)", k, z)
                        low = (len(Q) - 1) * max(levels.values(), default=0) + sum(levels.values())
                        check(size * den * len(sums) >= low, "integración de (16)", k)
                        positive += low > 0
                        strict += 0 < low < size * den * len(sums)
                        delayed += err > 0
                        cases += 1
    check(positive > 0 and delayed > 0, "cobertura de niveles", positive, delayed)
    return cases, positive, strict, delayed


def single_root():
    p0 = 2400
    n = 3 * p0 * p0
    x = 1 << ((n // 2).bit_length() - 1)
    pool = [p for p in range(p0 + 1, isqrt(n) + 1)
            if all(p % m for m in range(2, isqrt(p) + 1))]
    roots = pool[:6]
    rays = {}
    for pair in combinations(roots, 2):
        m = prod(pair)
        rays[pair] = [t for t in range((x - 1) % m + 1, n + 1, m) if t != x]
    other = sorted({t for ray in rays.values() for t in ray})
    check(len(other) == sum(map(len, rays.values())), "repetición en los ejes")
    opposite = [t + u - x for a, b in combinations(rays, 2) if set(a).isdisjoint(b)
                for t in rays[a] for u in rays[b] if 1 <= t + u - x <= n]
    check(opposite and set(other + [x]).isdisjoint(opposite), "suma en otro eje")
    centers = {p: x for p in roots}
    slots = [t for t in other for _ in roots]
    check(len(pool) >= len(roots) + len(slots), "reserva de primos")
    centers.update(zip(pool[len(roots):], slots))
    degree = bytearray(n + 1)
    for p in pool:
        for t in range((centers.get(p, 0) - 1) % p + 1, n + 1, p):
            degree[t] += 1
    low_ray = min(degree[t] for t in other)
    high_ray = max(degree[t] for t in other)
    high_opp = max(degree[t] for t in opposite)
    check(degree[x] == len(roots) and low_ray >= len(roots) + 2,
          "grados de la estrella", degree[x], low_ray)
    check(high_opp < len(roots), "vértice opuesto alto", high_opp)
    for t in other + [x]:
        degree[t] = 0
    outside = max(degree)
    check(outside < len(roots), "grado fuera de los ejes", outside)
    return n, x, len(pool), len(other), len(opposite), low_ray, high_ray, high_opp, outside


def powers():
    # Unidades de 1/10000 para u,v y de 1/10000 para los dos productos.
    count = 0
    worst = None
    for u in range(3680, 3684):
        for v in range(u + 1, 3685):
            delta5 = 70000 - 19 * v
            check(5 * (10000 - 2 * u) < 4 * u and 2 * v < 3 * u,
                  "quinto producto o denominadores", u, v)
            check(0 < delta5 < 20 * (3 * u - 10000), "margen de criba", u, v)
            for xi in range(2 * u, 2 * v + 1):
                for eta in range(2 * u, 2 * v + 1):
                    cost10 = 14 * eta + 5 * xi + 4 * max(0, xi - eta) - 140000
                    check(cost10 <= -2 * delta5, "mezcla de escalas", xi, eta)
                    worst = max(worst, cost10) if worst is not None else cost10
                    count += 1
    return count, worst


def leftover_control():
    cases = intersecting = 0
    bounds = []
    for d in range(2, 7):
        labels = [frozenset(pair) for pair in combinations(range(d), 2)]
        bound = 0
        for mask in range(1 << len(labels)):
            family = [e for i, e in enumerate(labels) if (mask >> i) & 1]
            cases += 1
            if any(e.isdisjoint(b) for e, b in combinations(family, 2)):
                continue
            intersecting += 1
            bound = max(bound, len(family))
        check(bound == d - 1 + (d == 3), "familia que se corta", d, bound)
        bounds.append(bound)
    return cases, intersecting, tuple(bounds)


def sparse_control():
    """Un representante por bloque y primera dirección reutilizada en (18)."""
    trials = empty = incomplete = deleted = 0
    step = 5
    row = list(range(3, 48, step))
    for q in (2, 3, 4):
        complete = len(row) // q
        rad = q * step
        for mask in range(1 << len(row)):
            high = {y for j, y in enumerate(row) if (mask >> j) & 1}
            groups = [high.intersection(row[j * q:(j + 1) * q]) for j in range(complete)]
            for choose in (min, max):
                choices = {j: choose(block) for j, block in enumerate(groups) if block}
                for excluded in [None, *choices]:
                    active = {j: y for j, y in choices.items() if j != excluded}
                    missing = complete - len(active)
                    check(q * missing <= len(row) - len(high) + q * (excluded is not None),
                          "bloques sin representante", q, mask, excluded)
                    thick = {y + d for y in active.values() for d in range(-rad, rad + 1)}
                    covered = {row[j * q] + d for j in active for d in range(rad)}
                    check(covered <= thick and len(covered) == rad * len(active),
                          "vecindad insuficiente", q, mask, excluded)
                    trials += 1
                    empty += len(choices) < complete
                    incomplete += len(row) % q > 0
                    deleted += excluded is not None
    # En una raíz de grado nueve, una misma primera pareja admite 21 segundas.
    labels = range(9)
    e = set((0, 1))
    targets = [b for b in combinations(labels, 2) if e.isdisjoint(b)]
    check(len(set(targets)) == 21 and 36 - len(targets) == 2 * len(labels) - 3,
          "capacidad dirigida")
    return trials, empty, incomplete, deleted, len(targets)


def free_steps():
    n = 10240
    step_range = range(129, 257)
    odd = [e for e in step_range if e % 2]
    rays = {e: list(range(1, n + 1, e)) for e in odd}
    sums = set()
    triples = 0
    for b in step_range:
        if b % 2:
            continue
        compatible = [e for e in odd if gcd(e, b) == 1]
        for x in range(b, n + 1, b):
            e = next((e for e in compatible if (x - 1) % e == 0), None)
            if e is None:
                continue
            check(b * e > n, "unicidad con pasos libres")
            triples += 1
            row = rays[e]
            picks = [row[j + 1] for j in range(0, len(row) - 3, 4)]
            sums.update(y + z for y in picks for z in range(b, n + 1, b)
                        if x != y and x != z)
    check(triples >= n // 100 and 0 < len(sums) <= n and not any(s % 2 for s in sums),
          "obstrucción de paridad", triples, len(sums))
    return n, triples, len(sums)


def main(args):
    if args not in ([], ["--self-test"]):
        raise SystemExit("Uso: verificar.py [--self-test]")
    phases = phase_control(bool(args))
    print("CONTROL_OK fases", phases, "espectro", spectral_control(),
          "niveles", smooth_control(), "raíz", single_root(), "potencias", powers(),
          "sobrantes", leftover_control(), "bloques", sparse_control(),
          "libres", free_steps())


if __name__ == "__main__":
    main(sys.argv[1:])
