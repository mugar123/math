#!/usr/bin/env python3
"""B-268. Contrastes enteros de las subfilas y las cuatro posiciones."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, lcm


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def indices(n, d, z):
    return range(z or d, n + 1, d)


def degrees(n, classes):
    return [sum((x - a) % p == 0 for p, a in classes.items()) for x in range(n + 1)]


def centering(table, col):
    # Se conservan enteros multiplicando por el tamaño exacto de la columna.
    total = [sum(table[x][k] for x in col) for k in range(len(table[0]))]
    result = {x: tuple(len(col) * v - s for v, s in zip(table[x], total))
              for x in col}
    check(all(sum(row) == 0 for row in zip(*result.values())), "media", col)
    return result


def contraction(vals, labels):
    # La suma directa restringe las parejas de etiquetas antes de ver los sitios.
    good = [(i, j) for i, e in enumerate(labels)
            for j, f in enumerate(labels) if not e & f]
    sites = range(len(vals))
    mat = [[sum(vals[x][i] * vals[y][j] for i, j in good)
            for y in sites] for x in sites]
    tot = sum(map(sum, vals))
    local = [sum(map(abs, row)) for row in vals]
    by_label = [sum(abs(row[i]) for row in vals for i, e in enumerate(labels) if r in e)
                for r in set.union(*labels)]
    defect = sum(map(sum, mat)) - tot ** 2
    check(abs(defect) <= sum(u*u for u in by_label), "etiquetas", defect, by_label)
    rows = [sum(mat[x]) - mat[x][x] for x in sites]
    for x in sites:
        limit = local[x] * (abs(tot) + len(labels[0]) * max(by_label) + local[x])
        check(abs(rows[x]) <= limit, "contracción", x, rows[x], limit)
    return mat, rows, defect


def check_rows(mutate):
    n = 397
    small = (5, 7, 11, 13)
    large = (17, 19)
    pairs = [set(e) for e in combinations(small, 2)]
    singles = [{p} for p in large]
    scale = lcm(*range(1, len(small)))
    stats = Counter()
    for trial in range(5):
        phase = {p: (1 + trial * (i*i + 3*i + trial)) % p
                 for i, p in enumerate(small + large)}
        a, b = [], []
        for x in range(n + 1):
            hits = {p for p, v in phase.items() if x % p == v}
            d = len(hits.intersection(small))
            cap = 1 + trial % 3
            wt = 2 * scale * min(d-1, cap) // (d-1) if d >= 2 else 0
            active = d >= 2 + trial % 2 and (x + trial) % 31 != 0
            a.append([wt * int(active and e <= hits) for e in pairs])
            check(sum(a[-1]) == scale * d * min(d-1, cap) * active, "ancla", x)
            clear = len(hits.intersection(large)) == 1
            b.append([int(clear and e <= hits) for e in singles])
            stats["topes"] += int(active and d-1 > cap)
        for t in (1, 2, 3):
            for r in range(t):
                col = indices(n, t, r)
                ac, bc = centering(a, col), centering(b, col)
                for q in (31, 37, 41):
                    bins = Counter()
                    for i, x in enumerate(col):
                        bins[(i % q, x % q)] += sum(ac[x])
                    check(len({z for _, z in bins}) == len(bins), "columnas", q, t)
                    for z in range(r, q*t, t):
                        row = list(indices(n, q*t, z))
                        aa = [ac[x] for x in row]
                        bb = [bc[x] for x in row]
                        check(sum(map(sum, aa)) == bins[(col.index(row[0]) % q, z % q)],
                              "índice", t, q, z)
                        ma, ra, da = contraction(aa, pairs)
                        mb, rb, db = contraction(bb, singles)
                        sites = range(len(row))
                        mixed = sum(c*d for c, d in zip(ra, rb))
                        both = sum(ma[i][j]*mb[i][j] for i in sites for j in sites if i != j)
                        reduced = sum(ra)*sum(rb) - 4*mixed
                        if not mutate:
                            reduced += 2*both
                        direct = sum(ma[i][j]*mb[k][l]
                                     for i, j, k, l in permutations(sites, 4))
                        check(direct == reduced, "doble coincidencia", trial, q, t, z,
                              "directa", direct, "fórmula", reduced, "corrección", 2*both)
                        stats["filas"] += 1
                        stats["doble"] += int(both != 0)
                        stats["negativas"] += int(direct < 0)
                        stats["etiquetas"] += int(da != 0 and db != 0)
                        stats["cortas"] += int(len(row) < 4)
    check(min(stats.values()) > 0, "cobertura del ensayo", stats)
    return tuple(stats[k] for k in ("filas", "doble", "negativas", "etiquetas",
                                    "cortas", "topes"))


def check_gcd():
    n = 61
    primes = (11, 13, 17, 19)
    by_rows = Counter()
    by_divisors = Counter()
    for q in primes:
        for t in range(1, 4):
            for z in range(q*t):
                for quad in combinations(indices(n, q*t, z), 4):
                    by_rows[q, t, quad] += 1
    for quad in combinations(range(1, n+1), 4):
        x, y, z, v = quad
        g = gcd(y-x, z-x, v-x)
        qs = [q for q in primes if g % q == 0]
        check(len(qs) <= 1, "mcd", quad, qs)
        for q in qs:
            for t in range(1, 4):
                if (g // q) % t == 0:
                    by_divisors[q, t, quad] += 1
    check(by_rows == by_divisors, "mcd frente a clases", len(by_rows), len(by_divisors))
    # Una segunda escala distingue g=q de g múltiplo propio de q.
    n, q = 397, 31
    samples = Counter()
    for t in (1, 2, 3):
        for z in range(q*t):
            for x, y, u, v in combinations(indices(n, q*t, z), 4):
                g = gcd(y-x, u-x, v-x)
                check(g % (q*t) == 0, "subfila", q, t, z, g)
                samples[t, g > q*t] += 1
    check(samples[1, True] > 0 and samples[2, False] > 0, "múltiplos", samples)
    return len(by_rows), samples[1, True], samples[2, False], samples[3, False]


def check_mass():
    tests = strict = 0
    for ds in product(range(7), repeat=5):
        for cap in (1, 2, 6):
            vals = [d for d in ds if d >= 2]
            mass = sum(vals)
            scored = sum(d*min(d-1, cap) for d in vals)
            delta = 2*scored*(cap*len(vals) + mass) - cap*mass**2
            check(delta >= 0, "Cauchy", ds, cap, delta)
            strict += int(delta > 0)
            tests += 1
    return tests, strict


def check_examples():
    n = 9973
    ps = (61, 67, 71, 73, 79, 83, 89, 97)
    qs = (503, 509, 521)
    taken = set()
    for q in qs:
        z = next(a for a in range(1, q+1) if taken.isdisjoint(indices(n, q, a)))
        taken.update(indices(n, q, z))
    restricted = {p: next(a for a in range(p) if a not in {x % p for x in taken})
                  for p in ps}
    d = degrees(n, restricted)
    check(sum(d[x] for x in taken) == 0, "evasión", restricted)
    loss = sum(max(0, v-1) for v in d[1:])
    check(loss > 0, "pérdida inferior", restricted, loss)
    q = 1009
    row = list(indices(n, q, 5))
    centers = row[::4]
    assigned = {p: centers[i % len(centers)] % p for i, p in enumerate(ps)}
    e = degrees(n, assigned)
    counts = tuple(sum(fn(e[x]) for x in row) for fn in
                   (lambda a: a, lambda a: a > 0, lambda a: a == 1))
    check(counts == (len(ps), len(centers), 0), "parejas, sitios y únicos", counts)
    return len(taken), loss, counts


def check_subrows():
    # Cada clase de q se reparte entre t columnas. Recuento de los divisores
    # y de las diagonales que realmente desaparecen a la nueva escala.
    n = 9973
    small = (23, 29, 31, 37, 41)
    large = (61, 67, 71, 73, 79, 83, 89, 97)
    qlist = (179, 181, 191)
    mult = (3, 5, 7)
    d = degrees(n, {p: i*i for i, p in enumerate(small)})
    initial = residual = crossed = visits = 0
    for q in qlist:
        for origin in range(q):
            row = indices(n, q, origin)
            initial += sum(len(row) - len({x % p for x in row}) for p in small)
            total = sum(d[x] for x in row)
            for t in mult:
                masses = []
                for z in range(origin, q*t, q):
                    sites = indices(n, q*t, z)
                    masses.append(sum(d[x] for x in sites))
                    visits += 1
                    residual += sum(len(sites)-len({x % p for x in sites})
                                    for p in small + large)
                check(sum(masses) == total, "subfilas", origin, q, t)
                crossed += sum((t*m-total)**2 for m in masses)
    check(residual == 0 and initial > 0 and crossed > 0, "pasos", residual, initial)
    return initial, visits, residual, crossed


def check_crossings():
    # Las coincidencias de dos filas elegidas son únicas, aunque varias
    # subfilas del mismo q participen en un sitio. Pesos en sextos.
    n, primes = 301, (29, 31, 37)
    low = [int(x % 17 == 1) for x in range(n+1)]
    weights = {q: [0]*(n+1) for q in primes}
    erased = 0
    for q in primes:
        for z in range(q):
            if any(low[x] for x in indices(n, q, z)):
                continue
            for t in (2, 3):
                for w in range(z, q*t, q):
                    lifted = list(indices(n, q*t, w))
                    check(not any(low[x] for x in lifted), "evasión", q, t, w)
                    check(any(low[x] for x in indices(n, t, w % t)), "columna", t, w)
                    del lifted[(q+z+3*w) % len(lifted)]
                    erased += 1
                    for x in lifted:
                        weights[q][x] += 6//t
    sites = range(2, n+1, 10)
    edges = Counter()
    groups = Counter()
    single = Counter()
    for q, p in permutations(primes, 2):
        for x in sites:
            edge = q, x % q, p, x % p
            check(edge not in edges, "unicidad de la intersección", edge)
            value = weights[q][x] * weights[p][x]
            edges[edge] = value
            groups[q, x % q, p] = max(groups[q, x % q, p], value)
            single[q, p] = max(single[q, p], value)
    bound = sum(max(sum(groups[q, z, p] for p in primes if p != q)
                    for z in range(q)) for q in primes)
    best = trials = 0
    for residues in product(*(range(q) for q in primes)):
        selected = tuple(zip(primes, residues))
        via_edges = sum(edges[q, z, p, w] for (q, z), (p, w) in permutations(selected, 2))
        via_sites = 0
        for x in sites:
            values = [weights[q][x] for q, z in selected if x % q == z]
            via_sites += sum(values)**2 - sum(v*v for v in values)
        check(via_sites == via_edges <= bound, "parejas", residues, via_edges, via_sites)
        best = max(best, via_edges)
        trials += 1
    check(0 < best < bound < sum(single.values()) < sum(edges.values()), "máximos")
    return trials, erased, best, bound, sum(single.values()), sum(edges.values())


def check_exponents():
    # Milésimas de exponente. Se duplican las correspondientes a las ternas.
    s0, s1, q0, q1, cutoff, removed = 368, 369, 501, 502, 60, 880
    third2 = 3*s1 - 1000
    trim2 = third2 + 2*(2*q1-1000-cutoff)
    holder6 = removed + (2000+third2) + 6*q1 - 6000
    check(max(trim2, holder6) < 0, "recorte", trim2, holder6)
    out = []
    for mode in ("primos", "adaptativo", "unidad"):
        if mode == "primos":
            t0, t1, l = 141, 143, cutoff
            r = q1+t1
            energy, count = 2*q1+t1-1000, q1
            check(2*t1 < 1000-q1 and cutoff < t0 and 2*s1+t1 < 1000,
                  "criba en la fila", t0, t1)
            check(q0+t0+360 > 1000 and q0+4*t0 > 1000,
                  "divisores", t0, q0)
        else:
            r, l = (631, 20) if mode == "adaptativo" else (502, cutoff)
            energy, count = 2*r-1000, r
            check(r+s1 <= 1000, "fila compatible", r)
        theta = max(0, r+s1-1000)
        eps = r-1000
        # Primer término del coste de etiquetas compartidas de S.
        label = l+max(-s0, eps)
        row = l+theta
        delta_a = max(label+row, eps+cutoff+l+row)
        fa = max(energy+2*l, count+2*max(label, eps+cutoff+l))
        fb = max(energy, count+2*eps)
        # Exponentes dobles para admitir la raíz del producto.
        bounds = (2*(delta_a+energy), 2*(eps+energy+2*l),
                  2*(count+delta_a+eps), 2*(eps+row)+fa+fb,
                  2*(count+2*(eps+row)))
        check(max(bounds) < 0, "errores", mode, bounds)
        out.append(max(bounds))
    return trim2, holder6, tuple(out)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    rows = check_rows(args.self_test)
    print("CONTROL_OK filas", rows, "mcd", check_gcd(), "masa", check_mass(),
          "ejemplos", check_examples(), "subfilas", check_subrows(),
          "cruces", check_crossings(), "potencias", check_exponents())


if __name__ == "__main__":
    main()
