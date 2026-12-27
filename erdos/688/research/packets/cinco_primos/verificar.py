"""B-232. Controles finitos independientes de cualquier conclusión asintótica."""
import sys
from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt


def demand(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p) + 1))


def root_value(e, h, r):
    p, q = e
    return (p + h) * (q + h) % r


def variance(r, pairs):
    """Compara (12) en dos cuentas enteras. Sumas repetidas restan colisiones."""
    g = len(pairs)
    sums = Counter((p + q) % r for p, q in pairs)
    repeated = sum(v * (v - 1) for v in sums.values())
    sigma = 0
    for theta in range(r):
        cells = Counter(root_value(e, theta, r) for e in pairs)
        sigma += sum((r * cells[x] - g) ** 2 for x in range(r))
    demand(sigma == r * r * ((r - 1) * g - repeated),
           "varianza", r, g, sigma, repeated)
    return sigma // (r * r)


def projections(fail):
    if fail:
        # Distintos como enteros, iguales módulo 7. La hipótesis se necesita.
        variance(7, [(1, 2), (8, 2)])
        demand(False, "la mutación escapó")
    trials = directions = 0
    for r in (3, 5, 7):
        universe = list(combinations(range(1, r), 2))
        for mask in range(1 << len(universe)):
            variance(r, [e for i, e in enumerate(universe) if mask >> i & 1])
            trials += 1
        for e, f in combinations(universe, 2):
            common = [a for a in range(r)
                      if root_value(e, a, r) == root_value(f, a, r)]
            demand(len(common) == int((sum(e) - sum(f)) % r != 0),
                   "pendiente", e, f, common)
            if common and common[0]:
                demand(root_value(e, 0, r) != root_value(f, 0, r),
                       "productos", e, f)
            directions += len(common)
    exceptional = [r for r in (11, 13, 17) if any(t % r == 0 for t in range(85, 95))]
    demand(len(exceptional) == 3, "intervalo lejano", exceptional)
    return trials, directions, exceptional


def finite_geometry():
    """Etiquetas auxiliares y extremas en las rectas de un plano afín."""
    sizes = []
    for q in (3, 5, 7, 11):
        points = [(a, b) for a in range(q) for b in range(q)]
        fixed = []
        sites = []
        incidences = 0
        for a, b in points:
            e = ((a, b), ("extra", a, b))
            # y = a*(x-a)+b. Cada recta lleva su punto designado.
            labels = {(x, (a * (x - a) + b) % q) for x in range(q)}
            labels.add(e[1])
            fixed.append(e)
            sites.append(labels)
            incidences += len(labels)
        h = len(points)
        demand(all(len(s & t) <= 1 for s, t in combinations(sites, 2)),
               "dos sitios comparten más de una etiqueta secundaria", q)
        demand(sum(len(s) * (len(s) - 1) for s in sites) <= 2*h*(2*h-1),
               "recuento de (10)", q)
        demand(incidences == h * (1 + q) and (incidences - h) ** 2 <= 4*h**3,
               "incidencias de (10)", q)
        edges = [(i, j) for i, j in combinations(range(h), 2)
                 if set(fixed[i]) & sites[j] or set(fixed[j]) & sites[i]]
        demand(len(edges) <= incidences, "aristas de (10)", q)
        sizes.append((q, h, incidences, len(edges)))
    # Adaptación de (20) de B-218 en el origen con cinco parámetros en A.
    q = 11
    zero = (0,) * 6
    labels = [(a, zero) for a in range(1, q)]
    rows = list(combinations(labels[:5], 2))
    hits = Counter(x for e in rows for x in e)
    demand(max(hits.values()) == 4 and len(rows) == 10, "modelo (20)")
    return sizes, max(hits.values())


def actual_lists():
    """Construye dos listas de dos parejas, con primos efectivos y y=z+tpq."""
    # n=4^19, u=7/19, b=3/2. Medidas de espaciado exactas.
    n, P, K = 4**19, 4**7, 4**5
    gap = 81 * P // (2 * K)
    band = [p for p in range(P + 1, 3 * P // 2 + 1) if prime(p)]
    r = band[0]
    t = 480
    pool = [p for p in band if 9 * P <= 8 * p and 16 * p <= 23 * P]
    candidates = defaultdict(list)
    for p, q in combinations(pool, 2):
        if min(q - p, p - r) > gap:
            candidates[p * q % r].append((p, q))
    by_residue = [(v, rows[:2]) for v, rows in sorted(candidates.items())
                  if len(rows) >= 2]
    selected = None
    for (a0, rows0), (a1, rows1) in combinations(by_residue, 2):
        rows = rows0 + rows1
        if len(set(p for e in rows for p in e)) != 8:
            continue
        diff = (sum(rows0[0]) - sum(rows1[0])) % r
        if diff == 0:
            continue
        theta = ((a1 - a0) * pow(diff, -1, r)) % r
        if theta < P:
            selected = rows, theta
            break
    demand(selected is not None, "no hay ejemplo")
    rows, theta = selected
    y = []
    z = []
    for p, q in rows:
        center = t * p * q
        for h in range(1, 100):
            value = (center // r + h) * r
            if (value <= center + p * q and n <= 2 * value <= 2 * n
                    and all((value - w) % e for w in y for row in rows for e in row)):
                z.append(value - center)
                y.append(value)
                break
        else:
            demand(False, "selección de sitios", p, q)
    active = {r: 0}
    for e, w in zip(rows, y):
        active.update({p: w % p for p in e})
    for p in band:
        if p not in active:
            available = set(w % p for w in y)
            active[p] = next(j for j in range(5) if j not in available)
    sites = [{p for p in band if w % p == active[p]} for w in y]
    for i, ((p, q), w) in enumerate(zip(rows, y)):
        demand(sites[i] == {r, p, q}, "etiquetas", i, sites[i])
        demand((p*q)//(P*P) == 1 and 4*z[i] < 9*P*P, "celda")
        demand((w - 1)//(p * q) == t and w == z[i] + t * p * q,
               "índice", i, w)
        demand(all(abs(a - b) > gap for a, b in combinations(sites[i], 2)),
               "filtro de cercanía")
    demand(all(a & b == {r} for a, b in combinations(sites, 2)),
           "conflicto")
    for j in (0, 2):
        demand((rows[j][0]*rows[j][1] - rows[j+1][0]*rows[j+1][1]) % r == 0
               and (z[j] - z[j+1]) % r == 0, "producto original", j)
    demand(theta and len({root_value(e, 0, r) for e in rows}) == 2,
           "dirección original")
    demand(root_value(rows[0], theta, r) == root_value(rows[2], theta, r)
           and (z[0] - z[2] - t*theta*(sum(rows[0]) - sum(rows[2]))) % r == 0,
           "segunda dirección")
    return n, P, K, len(band), r, t, theta, tuple(rows), tuple(y)


def graph_checks():
    # r=11. Etiquetas auxiliares comunes a algunos pares de listas.
    roots = list(combinations(range(1, 11), 2))
    tags = [{(a + j) % 17 for j in (0, 1, 5)} for a in range(len(roots))]
    bad = [(i, j) for i, j in combinations(range(len(roots)), 2) if tags[i] & tags[j]]
    cost = kept = 0
    for h in range(11):
        fibers = defaultdict(list)
        for i, e in enumerate(roots):
            fibers[root_value(e, h, 11)].append(i)
        for members in fibers.values():
            cost += sum(1 for i, j in combinations(members, 2) if tags[i] & tags[j])
            colors = {}
            bound = 1 + max(sum(1 for j in members if i != j and tags[i] & tags[j])
                            for i in members)
            for i in members:
                occupied = {c for j, c in colors.items() if tags[i] & tags[j]}
                colors[i] = next(k for k in range(bound) if k not in occupied)
            demand(all(colors[i] != colors[j] or not (tags[i] & tags[j])
                       for i, j in combinations(members, 2)), "coloración")
            kept += sum(v for v in Counter(colors.values()).values() if v >= 2)
    demand(cost <= len(bad) and kept > 0, "presupuesto de conflictos", cost, kept)
    return len(bad), cost, kept


def main():
    demand(sys.argv[1:] in ([], ["--self-test"]), "opción")
    print("CONTROL_OK", "proyecciones", projections(len(sys.argv) > 1),
          "incidencias", finite_geometry(), "conflictos", graph_checks(),
          "sitios", actual_lists())


if __name__ == "__main__":
    main()
