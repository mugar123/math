"""B-232. Revisión independiente de poblaciones, proyecciones y conflictos."""
import sys
from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(lo, hi):
    sieve = bytearray([1]) * (hi + 1)
    for p in range(2, isqrt(hi) + 1):
        if sieve[p]:
            for j in range(p * p, hi + 1, p):
                sieve[j] = 0
    return tuple(i for i in range(lo + 1, hi + 1) if sieve[i])


N, P = 4**19, 4**7
K = (N + P**2 - 1) // P**2
BAND = primes(P, 3 * P // 2)
E = ((18433, 19763), (19051, 21067), (18839, 22751), (18947, 22481))
Y = (174859877851, 192646776091, 205730938171, 204454818811)
R, T = 16411, 480


def spaced(labels):
    return all(2 * K * abs(p - q) > 81 * P for p, q in combinations(labels, 2))


def first(e, classes):
    p, q = e
    x = classes[p] + p * ((classes[q] - classes[p]) * pow(p, -1, q) % q)
    return x or p * q


def assignment(rows, sites, thirds, extras=()):
    classes = {}
    for y, e, r in zip(sites, rows, thirds, strict=True):
        for p in (*e, r):
            check(classes.setdefault(p, y % p) == y % p, "dos clases", p)
    for p, i in extras:
        check(classes.setdefault(p, sites[i] % p) == sites[i] % p, "extra", p)
    for p in BAND:
        if p not in classes:
            forbidden = {y % p for y in sites}
            classes[p] = next(j for j in range(len(sites) + 1) if j not in forbidden)
    check(set(classes) == set(BAND), "banda")
    return classes


def labels(y, classes):
    return {p for p in BAND if y % p == classes[p]}


def project(e, theta, r):
    return prod(p + theta for p in e) % r


def group(rows, sites, r, t, theta, classes):
    # Reconstrucción desde las clases con ambas coordenadas y dirección única.
    hits = [labels(y, classes) for y in sites]
    data = []
    for y, e, L in zip(sites, rows, hits, strict=True):
        z, m = first(e, classes), prod(e)
        check(N <= 2 * y <= 2 * N and 1 <= z <= m and y == z + t * m,
              "fila", e, t)
        check(L == {r, *e} and spaced(L), "sitio", y, L)
        check((m // P**2, 4 * z // (9 * P**2)) == (1, 0), "celda", e)
        data.append((m % r, z % r))
    check(all(a & b == {r} for a, b in combinations(hits, 2)), "intersección")
    check(data[0] == data[1] and data[2] == data[3] and data[0][0] != data[2][0],
          "multiplicidades", data)
    e, f = rows[0], rows[2]
    common = [h for h in range(P) if project(e, h, r) == project(f, h, r)]
    check(common == [theta], "dirección", common)
    values = {(project(x, theta, r), (first(x, classes) - t * theta * sum(x)) % r)
              for x in (e, f)}
    check(len(values) == 1, "segunda coordenada", values)
    return values.pop()


def two_directions():
    check((len(BAND), K) == (825, 1024) and P**3 > N, "escalas")
    simple = assignment(E, Y, (R,) * 4)
    check(group(E, Y, R, T, 411, simple) == (14452, 222), "autor")
    # Las mismas parejas raíz reaparecen con otro tercero e índice.
    r2 = 16603
    extra = (E[0], (17341, 22549), E[2], (17389, 23869))
    sites = (182145705431, 195511120431, 214303059951, 207529035951)
    classes = assignment(E + extra, Y + sites, (R,) * 4 + (r2,) * 4)
    check((classes[R], classes[r2]) == (0, 3481), "terceros")
    a = group(E, Y, R, T, 411, classes)
    b = group(extra, sites, r2, 500, 10568, classes)
    check(a == (14452, 222) and b == (2391, 13819), "repetición", a, b)
    return a, b

def profiles(fail):
    # Recuento exhaustivo con r,t,celda y residuo dados, ventanas de prueba.
    pool = defaultdict(list)
    for p, q in combinations(BAND, 2):
        residue = p * q % R
        if residue in (1, 2, 13333) and p * q // P**2 == 1 and spaced((R, p, q)):
            pool[residue].append((p, q))

    def original(rows, sites, residue, extras=()):
        classes = assignment(rows, sites, (R,) * len(rows), extras)
        result = {}
        for e in pool[residue]:
            z = first(e, classes)
            y = z + T * prod(e)
            if 4 * z >= 9 * P**2 or not (N <= 2 * y <= 2 * N) or y % R:
                continue
            L = labels(y, classes)
            if 3 <= len(L) <= 5 and spaced(L):
                result[e] = y, L
        required = {e: y for e, y in zip(rows, sites, strict=True) if prod(e) % R == residue}
        check({e: y for e, (y, _) in result.items()} == required, "población", result)
        return result

    # Diagonal de dos parejas disjuntas en un sitio de cinco etiquetas.
    diag = original(((20521, 23909), (21221, 23159)), (235899427170,) * 2, 13333)
    counts = Counter(y for y, _ in diag.values())
    check(sum(v * (v - 1) for v in counts.values()) == 2, "diagonal")
    # El segundo sitio recibe un extremo ajeno, o recibe un primo inactivo.
    a = original(E, (Y[0], 192698060466, *Y[2:]), 1)
    b = original(E, (Y[0], 192795919259, *Y[2:]), 1, [(17077, 0)])
    for pop, shared, active in ((a, 19763, True), (b, 17077, False)):
        x, y = (pop[e][1] for e in E[:2])
        check(x & y == {R, shared} and bool(set(E[0]) & y) == active, "cruce", shared)
    # Entre listas, ese mismo primo inactivo sí crea un conflicto.
    sy = (*Y[:2], 205967699668, Y[3])
    left, right = (original(E, sy, k, [(17077, 0)]) for k in (1, 2))
    check(left[E[0]][1] & right[E[2]][1] == {R, 17077}, "conflicto inactivo")
    check(project(E[0], 411, R) == project(E[2], 411, R), "dirección de conflicto")

    more = original(E + ((17239, 24121),), Y + (199594537051,), 1,
                    [(17891, 4), (18541, 4)])
    narrow = [e for e, (_, L) in more.items() if len(L) <= 4]
    check(sorted(len(L) for _, L in more.values()) == [3, 3, 5], "grados")
    nu = len(narrow) if fail else len(more)
    accepted = [len(narrow) * (len(narrow) - 1) if lo <= nu <= hi else 0
                for lo, hi in ((2, 2), (3, 3), (2, 3))]
    check(accepted == [0, 2, 2], "multiplicidad", nu, accepted)
    return sum(map(len, pool.values())), len(diag), accepted

def incidence():
    # Todas las configuraciones en cuatro sitios, ignorando etiquetas externas.
    own = [1 << (2*i) | 1 << (2*i+1) for i in range(4)]
    options = []
    for i, mask in enumerate(own):
        choices = [(0, 1 << (2*j), 1 << (2*j+1)) for j in range(4) if j != i]
        options.append([mask | sum(v) for v in product(*choices)])
    stats = Counter()
    edges = list(combinations(range(4), 2))
    for sets in product(*options):
        if any((sets[i] & sets[j]).bit_count() > 1 for i, j in edges):
            continue
        d = [v.bit_count() for v in sets]
        size = sum(bool(sets[i] & own[j] or sets[j] & own[i]) for i, j in edges)
        check(sum(v*(v-1) for v in d) <= 8*7 and size <= sum(d)-8, "incidencias")
        stats[size] += 1
    check(max(stats) == 6, "falta un grafo completo", stats)

    # Un caso con h inicial mayor que 49ℓ². Rectas de pendiente a por (a,b).
    q = 23
    adj = [set() for _ in range(q*q)]
    for i in range(q*q):
        a, b = divmod(i, q)
        for x in range(q):
            j = x*q + (a*(x-a) + b) % q
            if j != i:
                adj[i].add(j)
                adj[j].add(i)
    sizes = []
    for ell in (2, 3):
        live = set(range(q*q))
        total = 0
        while len(live) >= 49*ell*ell:
            pool = live.copy()
            chosen = []
            for _ in range(ell):
                check(pool, "sin conjunto independiente", ell)
                i = min(pool, key=lambda x: len(adj[x] & pool))
                chosen.append(i)
                pool.difference_update(adj[i] | {i})
            check(all(j not in adj[i] for i, j in combinations(chosen, 2)), "lista")
            live.difference_update(chosen)
            total += ell
        check(total + len(live) == q*q, "restos")
        sizes.append((ell, total // ell, len(live)))
    return sum(stats.values()), stats[6], sizes


def model():
    # (20) en el origen y en otro punto con v=0 e índice máximo.
    q = 11
    cases = 0
    for A in combinations(range(1, q), 5):
        for top in (False, True):
            w = 3 if top else 0
            W = (q-1-w, q-1, q-1, q-1, q-1) if top else (0,) * 5

            def label(a):
                return (a, *(a*a*x % q for x in W),
                        a*a*(w + (a not in A)*W[0]) % q)

            counts = Counter()
            third = label(next(x for x in range(1, q) if x not in A))
            for a, b in combinations(A, 2):
                e, f = label(a), label(b)
                w0 = (f[6]*pow(b, -1, q) - e[6]*pow(a, -1, q))*pow(b-a, -1, q) % q
                v0 = (e[6]*pow(a, -1, q) - a*w0) % q
                index = ((W[0] + w0) % q, *W[1:])
                check(v0 == 0 and index == ((q-1)*top,) * 5, "índice del modelo")
                check(third[6] == third[0]**2 * index[0] % q, "tercero")
                counts.update((e, f))
            check(len(counts) == 5 and set(counts.values()) == {4}, "emparejamiento")
            cases += 1
    return cases

def projections():
    # Clases sintéticas de raíces. No se asignan sitios a estos datos.
    width = 100
    band = primes(width, 199)
    cycle = prod(band)
    offset = sum(-j*(cycle//r)*pow(cycle//r, -1, r) for j, r in enumerate(band)) % cycle
    bases = (0, offset + 10**120*cycle, offset - 10**120*cycle)
    weights, variances, clashes = {}, {}, {}
    total_pairs = total_conflicts = 0
    for r in band:
        roots = [e for e in combinations(band, 2) if r not in e and prod(e) % 7 <= 4+r%3]
        tags = {e: {*e, prod(e) % 13} for e in roots}
        G = weights[r] = len(roots)
        predicted = Counter()
        repeated = 0
        for e, f in combinations(roots, 2):
            total_pairs += 2
            conflict = bool(tags[e] & tags[f])
            total_conflicts += 2 * conflict
            delta = (sum(e)-sum(f)) % r
            if delta == 0:
                check((prod(e)-prod(f)) % r, "raíces repetidas")
                repeated += 2
            elif conflict:
                predicted[(prod(f)-prod(e))*pow(delta, -1, r) % r] += 2
        energy = 0
        for h in range(r):
            cells = defaultdict(list)
            for e in roots:
                cells[project(e, h, r)].append(e)
            var_scaled = (r - len(cells)) * G**2
            count = 0
            for members in cells.values():
                g = len(members)
                var_scaled += (r*g-G)**2
                if 2*r*g < G or r*g > 2*G:
                    check(r*G*g <= 2*(r*g-G)**2, "cola", r, h)
                if h:
                    check(len({prod(e) % r for e in members}) == g, "raíz", r, h)
                count += 2 * sum(bool(tags[e] & tags[f]) for e, f in combinations(members, 2))
            check(count == predicted[h], "conflictos de proyección", r, h)
            clashes[r, h] = count
            variances[r, h] = var_scaled // r  # r veces la varianza
            check(var_scaled % r == 0, "integralidad")
            energy += var_scaled
        check(energy == r*r*((r-1)*G - repeated), "energía", r, energy)
    total = sum(weights.values())
    result = []
    for base in bases:
        zeros = Counter()
        variance = conflicts = 0
        for j in range(width):
            for r in band:
                h = (base + j) % r
                if h == 0:
                    zeros[j] += weights[r]
                variance += variances[r, h] * (cycle // r)
                conflicts += clashes[r, h]
        check(sum(zeros.values()) == total and len(zeros) == (len(band) if base else 1),
              "intervalo", base)
        check(variance <= max(band)*total*cycle and conflicts <= total_conflicts, "coste")
        result.append((len(zeros), max(zeros.values()), conflicts))
    return len(band), total, total_pairs, total_conflicts, result


def main():
    check(sys.argv[1:] in ([], ["--self-test"]), "opción")
    cases = profiles(len(sys.argv) > 1)
    print("CONTROL_OK", "grupos", two_directions(), "filtros", cases,
          "grafos", incidence(), "modelo", model(), "direcciones", projections())


if __name__ == "__main__":
    main()
