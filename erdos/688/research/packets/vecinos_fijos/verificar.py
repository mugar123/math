"""B-330. Comprobaciones finitas por enteros y fracciones, sin entradas externas."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, isqrt, prod


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def progression(n, p, a):
    return range(1 + (a - 1) % p, n + 1, p)


def row(n, P, z, p, a):
    r = z + P * ((a - z) * pow(P, -1, p) % p)
    return progression(n, P * p, r)


def index_row(m, P, z, p, a):
    return progression(m, p, 1 + (a - z) * pow(P, -1, p))


def powers():
    e0 = sum(Fraction(1, factorial(j)) for j in range(10))
    c, d = Fraction(367885, 1000000), Fraction(36791, 100000)
    require(1 / e0 < c < Fraction(5820, 15820) < d < Fraction(5821, 15821),
            "anclajes", e0, c, d)
    require(1 / (e0 - 1) < Fraction(5820, 10000), "exponente exterior", e0)
    # Exponentes en diezmilésimas. Para las pérdidas de (6) uso seis veces la unidad.
    a, b, l, eps, j, h = 5821, 5825, 1600, 2, 2523, 4171
    m = 10000
    delta = 2 * j - 3 * (b - h)
    margins = [
        3 * h - 2 * b, delta - 6 * (b - a + eps + eps),
        2 * m - 3 * b - j, 2 * a - m, 3 * a - b - m,
        3 * m - 5 * b, 7 * a - 4 * m, 8 * a - b - 4 * m,
        6680 - ((3 * m - 4 * a) + l + m - 2 * a),
        3 * m - 4 * b - 6680 - eps, a - (6680 + eps - (3 * m - 5 * b)),
        2 * (2 * m - 3 * b) - (m - 3 * a + 2 * b) - 400,
        2 * m - 3 * b - (3 * m - 5 * a) - l - 25,
        a - 2 * l - (2 * m - 3 * a),
        6 * (3 * l + 3 * m - 5 * b - (m - a)) - (2 * l + m - a),
        2 * (m - b) - (2 * b - a),
        200 - (b + 10 - (3 * l + 3 * m - 5 * b)),
    ]
    require(min(margins) > 0, "márgenes", margins)
    require(h + 2 * eps == m - b and delta == 84, "bloques", h, eps, delta)
    require(3 * m - 5 * a == 895 and a - 3 * l == 1021, "ternas", a, l)
    block, stride = 2 * b - m, 1000
    cells = block - stride
    require(0 < cells < block < m - b and 2 * block - cells == 2650,
            "muestra y obstrucción", block, cells)
    return tuple(margins)


def root_unity(order):
    r = 2 * order + 1
    while not prime(r):
        r += order
    factors = [p for p in range(2, order + 1) if order % p == 0 and prime(p)]
    for g in range(2, r):
        w = pow(g, (r - 1) // order, r)
        if all(pow(w, order // p, r) != 1 for p in factors):
            return r, w
    raise ArithmeticError("Falta raíz de la unidad")


def multiplicative():
    intervals = completed = norm_cases = 0
    for p in (7, 11, 13, 17, 19, 23, 29, 31):
        g = next(a for a in range(2, p) if len({pow(a, k, p) for k in range(p - 1)}) == p - 1)
        logg = {pow(g, k, p): k for k in range(p - 1)}
        r, w = root_unity(p * (p - 1))
        ep = [pow(w, (p - 1) * k, r) for k in range(p)]
        chars = [[0] + [pow(w, p * k * logg[x], r) for x in range(1, p)] for k in range(p - 1)]
        gauss = [sum(ep[x] * chi[x] for x in range(p)) % r for chi in chars]
        for k in range(1, p - 1):
            require(gauss[k] * gauss[-k] % r == chars[k][-1] * p % r,
                    "Gauss", p, k)
        for t0 in (-p + 2, -4, 0, 1, 4):
            for h in range(1, p):
                terms = [t % p for t in range(t0, t0 + h) if t % p]
                weight = Counter(x * y * z % p for x, y, z in product(terms, repeat=3))
                sixth = (p - 1) * sum(v * v for v in weight.values()) - len(terms) ** 6
                ft = [sum(chi[t] for t in terms) % r for chi in chars]
                moment = sum((ft[k] * ft[-k]) ** 3 for k in range(1, p - 1))
                require(sixth % r == moment % r, "sexto momento", p, t0, h, sixth)
                freq = [sum(ep[-(t * u % p)] for t in terms) % r for u in range(p)]
                for k in range(1, p - 1):
                    recon = gauss[k] * sum(freq[u] * chars[-k][u] for u in range(1, p))
                    require((p * ft[k] - recon) % r == 0, "completar", p, k, t0, h)
                    completed += 1
                for a in ([0] + [x % 3 - 1 for x in range(1, p)],
                          [0] + [1 + (x * x) % 4 for x in range(1, p)]):
                    conv = [0] * p
                    for x, t in product(range(1, p), terms):
                        conv[x * t % p] += a[x]
                    var = (p - 1) * sum(v * v for v in conv) - sum(conv) ** 2
                    coeff = sum(map(abs, a)) * sum(v * v for v in a)
                    require(var ** 3 <= (p - 1) ** 2 * coeff ** 2 * sixth,
                            "Hölder", p, t0, h, var, sixth)
                    norm_cases += 1
                intervals += 1
    return intervals, completed, norm_cases


def fixture():
    n = 1430
    anchors = ((7, 101 % 7), (7, 101 % 7), (11, 1000 % 11), (11, 1000 % 11))
    leaves = ((13, 101 % 13), (17, 101 % 17), (19, 1000 % 19), (23, 681 % 23))
    ys = [row(n, P, z, p, a) for (P, z), (p, a) in zip(anchors, leaves)]
    visitors = (29, 31, 37, 41, 43)
    return n, anchors, leaves, ys, visitors


def candidate_map(ys, q):
    dic = {}
    for i, segment in enumerate(ys):
        for x in segment:
            dic.setdefault(x % q, []).append((i, x))
    return dic


def clean_options(ys, q):
    return {z: tuple(pairs) for z, pairs in candidate_map(ys, q).items()
            if len(pairs) == 3 and len({x for _, x in pairs}) == 3}


def congruences(wrong):
    _, _, leaves, ys, qs = fixture()
    cases = terms = zeros = extra = repeated = 0
    factors = [q for q in qs if (1000 - 101) % q == 0]
    require(len(factors) == 2 and 101 in ys[0] and 1000 in ys[2],
            "divisores entre anclajes", factors)
    for count in (2, 3, 4):
        for idx in combinations(range(4), count):
            rows = [ys[i] for i in idx]
            steps = [v.step for v in rows]
            for q in qs:
                r, w = root_unity(q)
                require(max(map(len, rows)) < q and q < r and all(d % q for d in steps), "rango", q, r)
                dic = candidate_map(rows, q)
                full = [v for v in dic.values() if len(v) == count]
                exact = len(full)
                no_rep = sum(len({x for _, x in v}) == count for v in full)
                repeated += exact - no_rep
                coefs = [d % q if wrong else pow(d, -1, q) for d in steps]
                phase = [pow(w, k, r) for k in range(q)]
                transforms = [[sum(phase[(pow(d, -1, q) * u * x) % q] for x in segment) % r
                               for u in range(q)] for segment, d in zip(rows, steps)]
                total = 0
                invlast = pow(coefs[-1], -1, q)
                weights = [prod(steps) // d for d in steps]
                for front in product(range(q), repeat=count - 1):
                    last = -sum(a * u for a, u in zip(coefs, front)) * invlast % q
                    us = front + (last,)
                    total += prod(v[u] for v, u in zip(transforms, us))
                    centered = [u if 2 * u <= q else u - q for u in us]
                    numerator = sum(u * d for u, d in zip(centered, weights))
                    terms += 1
                    if numerator == 0 and any(centered):
                        require(all(u % leaves[i][0] == 0 for i, u in zip(idx, centered)),
                                "frecuencias nulas", q, idx, centered)
                        zeros += 1
                    if not wrong:
                        require(numerator % q == 0, "divisor de frecuencia", idx, q, numerator)
                answer = total * pow(q, 1 - count, r) % r
                require(answer == exact, "frecuencias de las filas", idx, q, answer, exact)
                cases += 1
                if count == 3:
                    clean = sum(tuple(i for i, _ in v) == idx for v in clean_options(ys, q).values())
                    extra += no_rep - clean
                    require(0 <= clean <= no_rep, "filas adicionales", q, idx, clean)
    require(zeros > 0 and extra > 0 and repeated > 0, "excepciones", zeros, extra, repeated)
    return cases, terms, zeros, extra, repeated


def endpoint_test():
    n, anchors, leaves, ys, qs = fixture()
    opt = {q: clean_options(ys, q) for q in qs}
    cases = variants = losses = 0
    for i in range(4):
        for j, k in combinations([u for u in range(4) if u != i], 2):
            idx = tuple(sorted((i, j, k)))
            p, r = leaves[j][0], leaves[k][0]
            direct = clean = 0
            for x in ys[i]:
                mats = []
                for v in (j, k):
                    P, z = anchors[v]
                    leaf = leaves[v][0]
                    visited = []
                    for q in qs:
                        xq = row(n, P, z, q, x)
                        raw = [y % leaf for y in range(1, n + 1) if (y - z) % P == (y - x) % q == 0]
                        require(list(xq) == [y for y in progression(n, q, x) if (y - z) % P == 0],
                                "intersección doble", v, x, q)
                        require(len(raw) == len(set(raw)) == len(xq), "retorno doble", v, x, q)
                        visited.append(set(raw))
                    mats.append(visited)
                A, B = mats
                values = [sum(a in left and b in right for left, right in zip(A, B))
                          for a in range(p) for b in range(r)]
                s1 = sum(len(c) * len(d) for c, d in zip(A, B))
                s2 = sum(len(c & cc) * len(d & dd) for c, d in zip(A, B) for cc, dd in zip(A, B))
                require(sum(values) == s1 and sum(t * t for t in values) == s2,
                        "momentos del sitio", idx, x, s1, s2)
                actual = values[leaves[j][1] * r + leaves[k][1]]
                direct += actual
                clean += sum(tuple(t for t, _ in opt[q].get(x % q, ())) == idx for q in qs)
                cases += 1
                variants += len(values)
            all_hits = sum(len(set.intersection(*[{x % q for x in ys[v]} for v in idx])) for q in qs)
            clean_hits = sum(tuple(t for t, _ in pairs) == idx for q in qs for pairs in opt[q].values())
            require((direct, clean) == (all_hits, clean_hits), "pérdida por sitios", idx, direct, clean)
            losses += direct - clean
    return cases, variants, losses


def occupancy():
    n, anchors, _, ys, qs = fixture()
    triples = tuple(combinations(range(4), 3))
    laws = {}
    for q in qs:
        allowed = clean_options(ys, q)
        law = Counter()
        for idx in triples:
            choices = [z for z, pairs in allowed.items() if tuple(i for i, _ in pairs) == idx]
            choices = choices or [None]
            for z in choices:
                law[z] += Fraction(1, len(triples) * len(choices))
        require(sum(law.values()) == 1, "normalización", q, law)
        laws[q] = law
    used = sorted(qs, key=lambda q: len(laws[q]), reverse=True)[:3]
    counts = []
    for P, z in [anchors[0], anchors[2], (7, 4), (11, 3), (1, 0)]:
        base = progression(n, P, z)
        visits = {}
        for q in used:
            for a in laws[q]:
                visits[q, a] = set() if a is None else set(index_row(len(base), P, base.start, q, a))
                check = {i for i, x in enumerate(base, 1) if x % q == a}
                require(visits[q, a] == check, "clase indexada", P, z, q, a)
        avg = Fraction()
        count = 0
        for places in product(*(laws[q] for q in used)):
            prob = prod(laws[q][a] for q, a in zip(used, places))
            cov = set.union(*(visits[q, a] for q, a in zip(used, places)))
            avg += prob * len(cov)
            count += 1
        sites = sum(1 - prod(1 - laws[q][x % q] for q in used) for x in base)
        require(avg == sites and avg > 0, "ocupación", P, z, avg, sites)
        counts.append(count)
    return tuple(counts)


def directed_paths():
    # Orientación en cada sitio y sitios distintos en los dos extremos.
    tests = turns = removed = surviving = 0
    M = 107
    ps = (11, 13, 17, 19, 23, 29, 31)
    for r in range(47):
        rows = {p: set(progression(M, p, (r * p // 5 + p // 3) % 7)) for p in ps}
        for t in (1, 2):
            alive = set(ps)
            while alive:
                adj = {x: sorted(p for p in alive if x in rows[p]) for x in range(1, M + 1)}
                bad = {p: [x for x in rows[p] if len(adj[x]) <= t] for p in alive}
                toss = [p for p in sorted(alive) if 9 * len(bad[p]) > 8 * len(rows[p])]
                if not toss:
                    break
                alive.remove(toss[0])
                removed += 1
            if not alive:
                continue
            edges = {}
            for x, row0 in adj.items():
                if len(row0) <= t:
                    continue
                for a, p in enumerate(row0):
                    for step in range(1, t + 1):
                        q = row0[(a + step) % len(row0)]
                        require((p, q) not in edges, "flecha repetida", x, p, q)
                        edges[p, q] = x
            for p in alive:
                out = {q for q in alive if (p, q) in edges}
                count = sum((a, q) in edges and edges[p, q] != edges[a, q]
                            for q in out for a in alive if a != p)
                target = sum(t * (len(rows[q]) - len(bad[q]) - 1) for q in out)
                require(len(out) == t * (len(rows[p]) - len(bad[p])) and count == target,
                        "caminos", r, p, t, count, target)
                turns += count
                surviving += 1
            tests += 1
    require(removed > 0 and turns > 0, "orientaciones vacías", removed, turns)
    return tests, turns, removed, surviving


def sumset_count(first, second):
    # Sumar con una fila completa da intervalos en el cociente, por cada resto.
    cells = {}
    for value in first:
        a, b = divmod(value, second.step)
        cells.setdefault(b, []).append(a)
    total = 0
    for cell in cells.values():
        u = sorted(cell)
        total += len(second) + sum(min(len(second), b - a) for a, b in zip(u, u[1:]))
    return total


def interval_test():
    count = 0
    for n in (33, 71, 253):
        for p, q in combinations((7, 11, 13, 17), 2):
            for a in (1, 4, p):
                second = progression(n, p, a)
                for k in (-2, -1, 1, 3):
                    first = {k * x for b in (1, 3, 5) for x in progression(n, q, b)}
                    direct = {x + y for x in first for y in second}
                    require(sumset_count(first, second) == len(direct), "unión de intervalos", n, p, q, a, k)
                    count += 1
    return count


def large_example():
    M = 2 ** 20
    n = 3203 * M
    P = (3203, 3203, 3209, 3209)
    b = (123, 123, 619, 619)
    ps = (3221, 3229, 3251, 3253)
    r = (29, 2014, 733, 1191)
    require(all(prime(p) for p in P + ps), "primos del ejemplo", P, ps)
    require(n ** 500 < min(P) ** 1359 and
            Fraction(1359, 500) < sum(Fraction(1, factorial(j)) for j in range(10)),
            "corte del ejemplo", n, min(P))
    Y = [row(n, *t) for t in zip(P, b, ps, r)]
    for i, segment in enumerate(Y):
        anchor = progression(n, P[i], b[i])
        indexed = index_row(len(anchor), P[i], b[i], ps[i], r[i])
        require([anchor[t - 1] for t in indexed] == list(segment), "fila real", i)
    require(sum(map(len, Y)) == len(set.union(*(set(v) for v in Y))), "sitio compartido inicial")
    Q = [q for q in range(3300, 18001) if prime(q)]
    choices, deg, triple, pair = {}, Counter(), Counter(), Counter()
    sites = {(i, j): [] for i, j in combinations(range(4), 2)}
    options = 0
    for q in Q:
        F = clean_options(Y, q)
        options += len(F)
        eligible = {z: t for z, t in F.items() if all(pair[i, j, x] < 5
                    for i, x in t for j, _ in t if i != j)}
        if not eligible:
            covered = {x % q for segment in Y for x in segment}
            choices[q] = next(z for z in range(q) if z not in covered)
            continue

        def rating(z):
            tr = eligible[z]
            counts = [deg[x] for i, x in tr]
            return min(counts), sum(counts), triple[tuple(i for i, x in tr)], z

        z = min(eligible, key=rating)
        choices[q] = z
        tr = eligible[z]
        triple[tuple(i for i, _ in tr)] += 1
        for i, x in tr:
            deg[x] += 1
        for (i, x), (j, y) in combinations(tr, 2):
            pair[i, j, x] += 1
            pair[j, i, y] += 1
            sites[i, j].append((q, x, y))
    # Recuento independiente por sitios de las clases efectivamente elegidas.
    direct = {q: tuple((i, x) for i, v in enumerate(Y) for x in v if x % q == z)
              for q, z in choices.items()}
    for q, hits in direct.items():
        require(len(hits) in (0, 3) and len({x for _, x in hits}) == len(hits),
                "visita adicional", q, hits)
    counter = Counter(tuple(i for i, _ in hits) for hits in direct.values() if hits)
    require(counter == triple and len(triple) == 4 and min(triple.values()) >= 270,
            "ternas realizadas", triple)
    require(Counter(x for hits in direct.values() for _, x in hits) == deg,
            "grado realizado", n)
    many = [sum(deg[x] >= 2 for x in v) for v in Y]
    require(all(5 * m >= 4 * len(v) for m, v in zip(many, Y)), "dos o más", many)
    require(max(pair.values()) <= 5, "reutilización", max(pair.values()))
    matches, sizes = [], []
    for (i, j), records in sites.items():
        pairs = [(q, dict(hits)[i], dict(hits)[j]) for q, hits in direct.items()
                 if i in dict(hits) and j in dict(hits)]
        require(pairs == records and len(pairs) > 540, "pares", i, j, len(pairs))
        dx, dy, match = set(), set(), []
        for q, x, y in records:
            require(x != y and (x - y) % q == 0, "dos sitios", i, j, q, x, y)
            if x not in dx and y not in dy:
                dx.add(x)
                dy.add(y)
                match.append(q)
        require(len(match) == len(dx) == len(dy) and len(records) <= 9 * len(match),
                "emparejamiento", i, j, len(match))
        matches.append(len(match))
        if P[i] != P[j]:
            continue
        base = progression(n, P[i], b[i])
        m = len(base)
        first = set()
        for q in match:
            first.update(index_row(m, P[i], b[i], q, choices[q]))
        require(20 * len(first) < m, "tamaño inicial", m, len(first))
        sums = []
        for k in (i, j):
            second = index_row(m, P[k], b[k], ps[k], r[k])
            total = sumset_count(first, second)
            require(10 * total > 18 * m, "expansión del ejemplo", k, m, total)
            sums.append(total)
        sizes.append((m, len(first), *sums))
    return n, len(Q), options, sum(triple.values()), many, matches, sizes


def sample_test():
    m, L = 113, 5
    ps = [p for p in range(11, 104) if prime(p)]
    groups = {p: i // L for i, p in enumerate(ps)}
    require(L * (L - 1) < len(ps) < L * L, "bloque incompleto", ps)
    ranks = [tuple((a * j * j + b * j + c) % L for j in range(L))
             for a, b, c in product(range(L), repeat=3)]
    for idx in combinations(range(L), 3):
        require(len({tuple(z[j] for j in idx) for z in ranks}) == L ** 3,
                "independencia triple", idx)
    samples = [{ps[i] for j, v in enumerate(z) if (i := L * j + v) < len(ps)}
               for z in ranks]
    tested = shared = losses = 0
    for offset in range(4):
        rows = {p: set(progression(m, p, 1 + (p * p // 17) % (1 + offset * 3)))
                for p in ps}
        total = sum(map(len, rows.values()))
        support = len(set.union(*rows.values()))
        for T in (1, 2, 4, 8):
            witness = {q: [] for q in ps}
            before = 0
            for x in range(1, m + 1):
                order = [p for p in reversed(ps) if x in rows[p]]
                for i, q in enumerate(order):
                    old = order[:min(T, i)]
                    before += len(old)
                    witness[q].append({p for p in old if groups[p] != groups[q]})
            require(2 * before >= 2 * T * total - T * (T + 1) * support,
                    "déficit de testigos", T, offset, before)
            sizes = {q: sum(map(len, witness[q])) for q in ps}
            require(0 <= before - sum(sizes.values()) <= L * len(ps),
                    "testigos del mismo bloque", offset, T)
            values, pairs = {q: [] for q in ps}, Counter()
            for S in samples:
                w = sum(len(rows[p]) for p in S) - len(set.union(*(rows[p] for p in S)))
                lower = 0
                for q in S:
                    a = [len(v & S) for v in witness[q]]
                    dup = sum(t * (t - 1) // 2 for t in a)
                    lower += sum(a) - dup
                    values[q].append(sum(a))
                    pairs[q] += dup
                    shared += dup
                require(w >= lower, "descuento con muestra", T, S, w, lower)
                tested += 1
                losses += w
            for q in ps:
                N = len(values[q])
                first = sum(values[q])
                second = sum(t * t for t in values[q])
                require(L * N == len(samples) and L * first == sizes[q] * N,
                        "media condicional", T, q, first)
                require(second * N - first * first <= first * N,
                        "varianza condicional", T, q, second)
                require(pairs[q] * L * L <= T * sizes[q] * N,
                        "dobles condicionales", T, q, pairs[q])
    require(shared > 0 and losses > 0, "muestra sin testigos", shared, losses)
    return len(ps), len(samples), tested, shared, losses


def separate_responses():
    m, L = 113, 5
    ps = [p for p in range(11, 104) if prime(p)]
    ranks = [tuple((a * j + b) % L for j in range(L)) for a, b in product(range(L), repeat=2)]
    for i, j in combinations(range(L), 2):
        require(len({(v[i], v[j]) for v in ranks}) == L ** 2, "independencia doble", i, j)
    samples = [{ps[i] for j, v in enumerate(z) if (i := L * j + v) < len(ps)}
               for z in ranks]
    tested = clips = differences = doubles = 0
    for offset in range(4):
        rows = {p: set(progression(m, p, 1 + (p * p // 17) % (1 + offset * 3)))
                for p in ps}
        for q in ps:
            response = []
            for S in samples:
                sites = {x for p in S if p > q for x in rows[p]}
                best = max(Counter(x % q for x in sites).values(), default=0)
                actual = len(rows[q] & sites)
                require(actual <= best, "máximo por fila", q, S, actual, best)
                if q in S and actual < best:
                    differences += 1
                response.append(best)
            for T in (1, 2, 4, 8):
                witnesses = [set([p for p in reversed(ps) if p > q and x in rows[p]][:T])
                             for x in rows[q]]
                e = sum(map(len, witnesses))
                first = second = duplicates = 0
                ceiling = T * ((m + q - 1) // q)
                for S, best in zip(samples, response):
                    a = [len(v & S) for v in witnesses]
                    z = sum(a)
                    r = sum(t * (t - 1) // 2 for t in a)
                    first += z
                    second += z * z
                    duplicates += r
                    capped = min(L * best, ceiling)
                    clips += int(capped < L * best)
                    require(e <= ceiling and capped >= e - abs(L * z - e) - L * r,
                            "recorte de respuestas", q, T, S, best, e, z, r)
                    tested += 1
                n = len(samples)
                require(L * first == e * n and n * second - first * first <= n * first,
                        "momentos sin condición", q, T)
                require(L * L * duplicates <= T * e * n, "testigos sin condición", q, T)
                doubles += duplicates
    require(min(clips, differences, doubles) > 0, "respuestas sin contraste")
    return tested, clips, differences, doubles


def clustered_transversal():
    M, L, D = 2 ** 20, 31, 210
    ps = [p for p in range(3301, 18001) if prime(p)][:L * L]
    require(len(ps) == L * L and ps[0] ** 2 > M, "bloques del ejemplo")
    blocks = [ps[j:j + L] for j in range(0, len(ps), L)]
    h = D * M // (3 * ps[-1])
    choices = {i: (block[0], 0) for i, block in enumerate(blocks)}
    earned = 0
    groups = []
    for c in range(ps[0] // h, ps[-1] // h + 1):
        inside = [i for i, block in enumerate(blocks) if block[0] // h == block[-1] // h == c]
        v = (c + 1) * h - 1
        counts = Counter(r for i in inside for r in sorted({p % D for p in blocks[i]}))
        if not counts:
            continue
        r = max(counts, key=counts.get)
        top = v * v + 1 + (r * r - v * v - 1) % D
        active = []
        for i in inside:
            possible = [p for p in blocks[i] if p % D == r]
            if possible:
                p = possible[0]
                z = top * pow(D, -1, p) % p
                choices[i] = p, z
                active.append((p, z))
        groups.append(len(active))
        unique = set()
        points = {p: [] for p, _ in active}
        for (q, b), (p, a) in combinations(active, 2):
            x, error = divmod(top - p * q, D)
            require(error == 0 and 1 <= x <= M and x % q == b and x % p == a,
                    "centro exterior", p, q, x)
            require(x not in unique, "sitio repetido", p, q, x)
            unique.add(x)
            points[q].append((p, x))
            earned += 1
        for q, pts in points.items():
            if len(pts) < 3:
                continue
            (p, x), (v, y) = pts[:2]
            require(all((z - x) * (v - p) == (w - p) * (y - x) for w, z in pts[2:]),
                    "predicción afín por dos sitios", q, pts)
    visits = Counter()
    for i, (p, z) in choices.items():
        require(p in blocks[i], "elección fuera de bloque", i, p)
        visits.update(progression(M, p, z))
    w = sum(t - 1 for t in visits.values())
    require(w >= earned > 10, "pérdida entre bloques", groups, earned, w)
    return groups, earned, w


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    exponents = powers()
    spectra = congruences(args.self_test)
    characters = multiplicative()
    endpoints = endpoint_test()
    model = occupancy()
    paths = directed_paths()
    intervals = interval_test()
    large = large_example()
    samples = sample_test()
    exterior = clustered_transversal()
    responses = separate_responses()
    print("CONTROL_OK holguras", exponents, "frecuencias", spectra,
          "caracteres", characters, "sitios", endpoints, "ocupación", model,
          "caminos", paths, "intervalos", intervals, "ejemplo", large,
          "muestras", samples, "exterior", exterior, "respuestas", responses)


if __name__ == "__main__":
    main()
