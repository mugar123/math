#!/usr/bin/env python3
"""Control independiente de las tres notas sobre giros. Python estándar, sin azar."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, factorial, floor

LETTERS = "xyuvijl"
TRIPLES = ("xyj", "xvi", "uyi", "uvl")
ROLES = "xy xv uy uv xu vy uj vj ij xl yl il jl".split()
FREE = dict(zip(ROLES[4:-1], "yxyxxvuu"))
R = range


def check_dependencies():
    # A es el conjunto EXACTO de letras iguales en dos palabras.
    # En ninguna terna puede haber exactamente dos igualdades.
    masks = []
    for bits in product([0, 1], repeat=7):
        a = frozenset(l for l, b in zip(LETTERS, bits) if b)
        if all(len(a.intersection(t)) != 2 for t in TRIPLES):
            masks.append(a)

    def possibilities(keys):
        return {"".join(sorted(a)) for a in masks if a.issuperset(keys)}

    all_equal = "".join(sorted(LETTERS))
    counts = Counter()
    for r, s in combinations(ROLES, 2):
        bad = possibilities(r+s) - {all_equal}
        assert len(bad) <= 1
        counts[next(iter(bad), "total")] += 1
    assert counts == {"total": 63, "jlxy": 6, "jluv": 6, "ijl": 3}
    for r, c in FREE.items():
        assert possibilities(r+c) == {all_equal}
    for pair in combinations(LETTERS, 2):
        assert any(all(a.issuperset(r) for a in masks if a.issuperset(pair))
                   for r in ROLES)
    print("Máscaras de igualdad posibles por las ternas", len(masks),
          "clasificación de los 78 pares", sorted(counts.items()))


def proper(t):
    return all(len({(p[a], i) for p, i in t.items()}) == len(t) for a in (0, 1))


def conflicts(t, n):
    assert proper(t)
    failed = []
    for x, u in combinations(R(n), 2):
        for y, v in combinations(R(n), 2):
            box = list(product((x, u), (y, v)))
            if all(p in t for p in box) and len({t[p] for p in box}) < 4:
                failed.append(box)
    return failed


def turns(t):
    # Representación por las dos posiciones opuestas y el color.
    ans = []
    for ((x, v), i), ((u, y), j) in combinations(sorted(t.items()), 2):
        if i != j:
            continue
        a, b = (x, y), (u, v)
        assert x != u and y != v and not (a in t and b in t)
        ans.append((b, a, i) if b in t else (a, b, i))
    return ans


def ends(g):
    (x, y), (u, v), _ = g
    return (x, v), (u, y)


def dual(g):
    a, b, i = g
    return b, a, i


def aux(a, pi):
    return (pi[a[0]] + a[1]) % len(pi)


def roles(t, g, pi):
    a, b, i = g
    j, l = (-t[a]-1 if a in t else aux(a, pi)), aux(b, pi)
    word = dict(zip(LETTERS, (*a, *b, i, j, l)))
    return tuple((r, word[r[0]], word[r[1]]) for r in ROLES)


def all_three():
    # Orden fila por fila. Nombrar los colores por orden de primera aparición.
    t = {}

    def visit(pos, new):
        if pos == 9:
            yield t.copy()
            return
        x, y = divmod(pos, 3)
        yield from visit(pos+1, new)
        for i in R(new+1):
            if any(j == i and (x == u or y == v) for (u, v), j in t.items()):
                continue
            if any((u, y) in t and (x, v) in t and
                   len({i, j, t[u, y], t[x, v]}) < 4 for (u, v), j in t.items()):
                continue
            t[x, y] = i
            yield from visit(pos+1, max(new, i+1))
            del t[x, y]

    yield from visit(0, 0)


def test_three():
    nt = cases = pairs = 0
    for t in all_three():
        nt += 1
        assert not conflicts(t, 3)
        g0 = turns(t)
        pairs += len(g0)
        # Comprobar la linealidad incluso identificando las plazas de cada marca.
        vertices = [{("cruce", a), ("cruce", b), ("marca", e), ("marca", f)}
                    for a, b, i in g0 for e, f in [ends((a, b, i))]]
        assert all(len(a & b) <= 1 for a, b in combinations(vertices, 2))
        options = [(g,) if g[0] in t else (g, dual(g)) for g in g0]
        for gs in product(*options):
            for pi in permutations(R(3)):
                cases += 1
                incidences = [set(roles(t, g, pi)) for g in gs]
                for r in ROLES[4:-1]:
                    assert max(Counter(v for e in incidences for v in e
                                       if v[0] == r).values(), default=0) <= 3
                for a, b in combinations(incidences, 2):
                    same = a & b
                    if len(same) >= 2:
                        keys = set("".join(v[0] for v in same))
                        assert any(keys.issubset(s) for s in ("xyjl", "uvjl", "ijl"))
    assert nt == 3638
    print("Orden 3, tablas hasta renombrar colores", nt, "parejas", pairs,
          "casos con todos los órdenes de los huecos y todas las π", cases)


def triangular(n, shifts):
    # Tabla cíclica de diagonales completas con un color por desplazamiento.
    t = {(x, (x+d) % n): k for x in R(n) for k, d in enumerate(shifts)}
    assert not conflicts(t, n)
    return t


def check_permutation_law(n, seq, counts):
    # E Z, Var Z por las sumas de filas, columnas y cuadrados de B.
    # m2 = n² ||B0||_F² = n² ||B||² - n (sumas filas²+columnas²) + masa².
    b = Counter(seq)
    rows, cols = Counter(x for x, y in seq), Counter(y for x, y in seq)
    square = lambda c: sum(v*v for v in c.values())
    m = len(seq)
    m2 = n*n*square(b) - n*(square(rows) + square(cols)) + m*m
    for l in R(n):
        total, total2 = counts[l]
        assert total*n == factorial(n)*m
        assert (n*n*total2-factorial(n)*m*m)*(n-1) == factorial(n)*m2
        if m <= n and len(b) == m:
            assert total2 <= 3*factorial(n)


def moments(t, n, order):
    mixed = [g for g in turns(t) if g[0] in t]
    empty = [g for g in turns(t) if g[0] not in t]
    empty = [dual(g) if order(g) else g for g in empty]
    groups = defaultdict(list)
    for a, b, i in mixed:
        for key in (("j", t[a]), ("ij", i, t[a]), ("h", *a)):
            groups[key].append(b)
    seqs = {None: empty}
    for a, b, i in empty:
        seqs.setdefault(i, []).append((a, b, i))
    # Acumular con enteros los dos momentos, sin suponer independencia.
    totals = defaultdict(lambda: [0, 0])
    for pi in permutations(R(n)):
        samples = Counter()
        for a, b, i in mixed:
            l = aux(b, pi)
            for key in (("j", t[a]), ("ij", i, t[a]), ("h", *a)):
                samples[key, l] += 1
        for a, b, i in empty:
            j, l = aux(a, pi), aux(b, pi)
            samples[None, j, l] += 1
            samples[i, j, l] += 1
        for key, v in samples.items():
            z = totals[key]
            z[0] += v
            z[1] += v*v

    for key, seq in groups.items():
        if key[0] != "j":
            assert len(set(seq)) == len(seq) <= n
        check_permutation_law(n, seq, [totals[key, l] for l in R(n)])

    overlap = Counter()
    positive = 0
    for label, seq in seqs.items():
        m = len(seq)
        assert m <= (n**3 if label is None else n*n)
        for j, l in product(R(n), repeat=2):
            restrictions = []
            for (x, y), (u, v), i in seq:
                d = {x: (j-y) % n, u: (l-v) % n}
                if len(set(d.values())) == 2:
                    restrictions.append(d)
            first = len(restrictions)*factorial(n-2)
            second = 0
            for d in restrictions:
                nb = Counter()
                for e in restrictions:
                    both = d | e
                    r = len(both)
                    if len(set(both.values())) != r or not d.items() <= both.items():
                        continue
                    nb[r] += 1
                    second += factorial(n-r)
                assert nb[2] <= 2 and nb[3] <= (4*n if label is None else 4)
                positive += nb[4]
                overlap.update(nb)
            assert totals[label, j, l] == [first, second]
            var = F(second, factorial(n))-F(first, factorial(n))**2
            n2 = n*(n-1)
            n3 = n2*(n-2)
            n4 = n3*(n-3)
            assert 0 <= var <= (m*m*(F(1, n4)-F(1, n2*n2))
                               + F(4*m*(n if label is None else 1), n3)
                               + F(2*m, n2))
    assert positive
    print("Orden", n, "π", factorial(n), "mixtas", len(mixed), "dos huecos", len(empty),
          "pares compatibles por nº de filas", sorted(overlap.items()))


def example(n, X, Y, matching):
    # Buscar todas las selecciones exactas en un color antes de probar la propuesta.
    m = len(X)
    assert n == 3*m == 3*len(Y)
    t = {((X[a]+i) % n, (Y[a]+i) % n): i for a in R(m) for i in R(n)}
    assert len(t) == n*m and not conflicts(t, n)
    arcs = {(a, b) for a, b in permutations(R(m), 2) if (X[a], Y[b]) in t}
    holes = [e for e in combinations(R(m), 2) if e not in arcs and e[::-1] not in arcs]
    perfect = [p for p in permutations(R(m)) if all(e in arcs for e in enumerate(p))]
    doubles = [q for q in combinations(holes, m//2) if len(set(sum(q, ()))) == m]
    cycle = tuple((a+1) % m for a in R(m))
    assert cycle in perfect and matching in doubles
    if n == 18:
        assert set(arcs)-set(enumerate(cycle)) == {(2, 5), (3, 5)}
        assert perfect == [cycle] and doubles == [matching]
    fixed = dict(matching)
    fixed.update({b: a for a, b in matching})
    natural = (cycle, tuple(cycle.index(a) for a in R(m)), tuple(fixed[a] for a in R(m)))
    allowed = set().union(*(set(enumerate(p)) for p in natural))
    candidates = [p for p in permutations(R(m)) if set(enumerate(p)) <= allowed]
    factorizations = [layer for layer in combinations(candidates, 3)
                      if all(len({p[a] for p in layer}) == 3 for a in R(m))]
    old = [Counter((u[d], c) for u, c in t.items()) for d in (0, 1)]
    layers, failures = {}, {}
    for p in candidates:
        layer = {((x+i) % n, (Y[p[a]]+i) % n): i
                 for i in R(n) for a, x in enumerate(X)}
        assert len(layer) == n*m
        assert [Counter((u[d], c) for u, c in layer.items()) for d in (0, 1)] == old
        layers[p] = layer
        failures[p] = len(conflicts(layer, n))
    assert set(layers[cycle]) == set(t)
    union = {u: i for p in natural for u, i in layers[p].items()}
    assert len(union) == n*n
    good = []
    for layer in factorizations:
        assert {u: i for p in layer for u, i in layers[p].items()} == union
        if not any(failures[p] for p in layer):
            good.append(layer)
    counts = [failures[p] for p in natural]
    if n == 18:
        assert counts == [18, 0, 0]
        block = [layers[cycle][k] for k in product((17, 10), (6, 3))]
        assert block == [0, 3, 16, 0]
        assert len(factorizations) == 12 and len(good) == 4
        assert ((1, 5, 3, 4, 2, 0), (3, 0, 1, 2, 5, 4), (5, 2, 4, 0, 3, 1)) in good
    else:
        assert counts == [0, 0, 0]
    print("Orden", n, "por color, mixtas y huecos", (len(arcs), len(holes)),
          "selecciones perfectas", (len(perfect), len(doubles)),
          "rectángulos defectuosos", counts)
    print("  Repartos invariantes por traslación", len(factorizations),
          "de ellos arcoíris", len(good), "un testigo", good[0])
    return t


def check_weights(t, n, seed):
    # Instancias racionales, con 1/lambda entero o semientero. D irregular.
    board = list(product(R(n), repeat=2))
    denom = {z: F(4+(z[0]*z[1]+2*z[0]+3*z[1]+seed) % 6, 2)
             for z in board if (7*z[0]+4*z[1]+seed) % 11}
    marks = {e: i for e, i in t.items() if e in denom}
    ell = {e: denom[e]-2 for e in marks}
    # Sin diagonal y sobre parejas no ordenadas. Ámbitos de q, r, s y u disjuntos.
    gs = turns(marks)
    w = {g: F(1+(5*k+seed) % 9, 10) for k, g in enumerate(gs)}

    def loads(weights):
        q, tot, r, s, u = [Counter() for _ in R(5)]
        for g, v in weights.items():
            a, b, _ = g
            e, f = ends(g)
            for pair in (g, dual(g)):
                left, _ = ends(pair)
                q[pair[0]] += v
                tot[left] += v
                r[left] += v*(pair[0] in marks)
                s[left] += v*(pair[1] in marks)
            if a not in marks:
                u[e] += v
                u[f] += v
        assert all(tot[e] == r[e]+s[e]+u[e] for e in marks)
        assert sum(q.values()) == sum(tot.values()) == 2*sum(weights.values())
        common = sum(abs(q[z]-(z in denom)) for z in board)
        common += sum(abs(r[e]-1)+abs(s[e]-1) for e in marks)
        return (common+sum(abs(tot[e]-denom[e]) for e in marks),
                common+sum(abs(u[e]-ell[e]) for e in marks), (q, r, s, u))

    err0, _, _ = loads(w)
    outside = {g for g in gs if not all(z in denom for z in g[:2])}
    assert sum(w[g] for g in outside) <= err0
    remove = outside | {g for k, g in enumerate(gs) if (k+seed) % 13 == 0}
    lost = sum(w.pop(g) for g in sorted(remove))
    err1, err2, _ = loads(w)
    assert err1 <= err0+8*lost and err2 <= 2*err1

    bins = defaultdict(list)
    for g in w:
        a, b, _ = g
        e, f = ends(g)
        bins[0, a].append(g)
        bins[0, b].append(g)
        if a in marks:
            bins[1, e].append(g)
            bins[2, f].append(g)
        else:
            bins[3, e].append(g)
            bins[3, f].append(g)
    initial = sum(w.values())
    for i, z in sorted(bins, reverse=bool(seed % 2)):
        cap = ceil(ell[z]) if i == 3 else 1
        for g in bins[i, z]:
            w[g] = min(w[g], cap)
            cap -= w[g]
    assert initial-sum(w.values()) <= err2
    _, err3, (q, r, s, u) = loads(w)
    assert err3 <= 5*err2
    w = {g: v for g, v in w.items() if v}
    # Plazas por intersección exacta de intervalos de masa con [k,k+1].
    portions = defaultdict(list)
    for e in marks:
        start = F(0)
        for g in bins[3, e]:
            if g in w:
                end = start+w[g]
                for k in R(floor(start), ceil(end)):
                    portions[g, e].append((k, min(k+1, end)-max(k, start)))
                start = end
        assert start == u[e] <= ceil(ell[e])
    loads_by_slot = Counter()
    split = 0
    for g, v in w.items():
        a, b, _ = g
        if a in marks:
            continue
        e, f = ends(g)
        edge_mass = F(0)
        for (i, vi), (j, vj) in product(portions[g, e], portions[g, f]):
            mass = vi*vj/v
            edge_mass += mass
            loads_by_slot[e, i] += mass
            loads_by_slot[f, j] += mass
        assert edge_mass == v
        split += len(portions[g, e])*len(portions[g, f]) > 1
    deficit = sum(1-q[z] for z in denom)
    for e in marks:
        assert r[e] <= 1 and s[e] <= 1
        deficit += 2-r[e]-s[e]
        for k in R(ceil(ell[e])):
            load = loads_by_slot[e, k]
            assert load == max(0, min(1, u[e]-k))
            if k < floor(ell[e]):
                deficit += 1-load
    assert max(q.values(), default=0) <= 1 and 0 <= deficit <= err3
    return len(gs), len(w), split


def operator_and_merge(t, n):
    board = list(product(R(n), repeat=2))
    # Matriz (sin normalizar) de todos los pasos, incluidos los lazos.
    steps = defaultdict(list)
    for ((x, v), i), ((u, y), j) in product(t.items(), repeat=2):
        if i == j:
            steps[x, y].append((u, v))
    for a, reach in steps.items():
        assert len(set(reach)) == len(reach)
        assert all(a in steps[b] for b in reach)
    trace4 = sum(sum(z*z for z in Counter(c for b in steps[a] for c in steps[b]).values())
                 for a in board)
    patterns = Counter()
    for x, u, y, v in product(R(n), repeat=4):
        box = (x, y), (x, v), (u, y), (u, v)
        if all(z in t for z in box):
            patterns[tuple(t[z] for z in box)] += 1
    assert trace4 <= sum(z*z for z in patterns.values())
    largest = [0, 0, 0]
    for pi in (tuple(R(n)), tuple(reversed(R(n))), tuple(sorted(R(n), key=lambda x: x % 3))):
        latin = {z: aux(z, pi) for z in board}
        original = {z: -i-1 for z, i in t.items()}
        complete = latin | original
        assert proper(complete)
        p = {}
        for name, label in (("T", original), ("G", latin), ("T*", complete)):
            counts = Counter((a, label[b]) for a in board for b in steps[a] if b in label)
            d = sum(k*k for k in Counter(label.values()).values())
            assert sum(k*k for k in counts.values())**2 <= trace4*d
            p[name] = counts
        u, v, w = Counter(), Counter(), Counter()
        edges = []
        for g in turns(t):
            if g[0] not in t and (g[0][0]+g[1][1]) % 2:
                g = dual(g)
            a, b, i = g
            j, l = complete[a], complete[b]
            u[a, l] += 1
            v[b, j] += 1
            w[i, j, l] += 1
            e, f = ends(g)
            vertices = [("h", a), ("h", b), ("m", e), ("m", f)]
            vertices.extend(roles(t, g, pi)[4:])
            assert len(set(vertices)) == 13
            edges.append(vertices)
        assert u <= p["G"] and v <= p["T*"]
        assert all(v[b, j] <= p["T" if j < 0 else "G"][b, j] for b, j in v)
        bound = max([1, *u.values(), *v.values(), *w.values()])
        # Tipos de par de vértices según el número de papeles añadidos.
        c = [Counter() for _ in R(3)]
        for edge in edges:
            for a, b in combinations(R(13), 2):
                c[(a >= 4)+(b >= 4)][frozenset((edge[a], edge[b]))] += 1
        for k, limit in enumerate((1, 2*bound, bound)):
            m = max(c[k].values(), default=0)
            assert m <= limit
            largest[k] = max(largest[k], m)
    return largest


def regularize():
    # Mezclar papeles de cruces y de extremos, dividir sólo los 9 adicionales.
    # En esta prueba finita se eligen 2 copias y un grado objetivo con holgura.
    n = 4
    t = triangular(n, [0, 1])
    gs = turns(t)
    pi = (3, 0, 2, 1)
    count = Counter()
    edges = []
    for g in gs:
        a, b, _ = g
        e, f = ends(g)
        row = [("h", a), ("h", b), ("salida" if a in t else "plaza", e),
               ("entrada" if a in t else "plaza", f)]
        for v in roles(t, g, pi)[4:]:
            row.append((v, count[v] % 2))
            count[v] += 1
        assert len(set(row)) == 13
        edges.append(row)
    degree = Counter(v for row in edges for v in row)
    delta = max(degree.values())+1
    p = next(p for p in R(13*delta+14, 1000) if all(p % i for i in R(2, p)))
    old = Counter(frozenset(pair) for row in edges for pair in combinations(row, 2))
    # Cada grupo de aristas añadidas está dentro de las copias de un solo vértice.
    # Se enumeran todas las pendientes por cada posible déficit, sin multiplicar
    # la misma prueba por el nº de vértices que tienen ese déficit.
    for b in {delta-d for d in degree.values()}:
        seen, degrees = set(), Counter()
        for slope, offset in product(R(b), R(p)):
            line = [a*p+(slope*a+offset) % p for a in R(13)]
            degrees.update(line)
            for pair in combinations(line, 2):
                assert pair not in seen
                seen.add(pair)
        assert len(degrees) == 13*p and set(degrees.values()) == {b}
    size = 13*p*len(edges)+p*sum(delta-d for d in degree.values())
    assert 13*size == 13*p*len(degree)*delta
    print("Regularización de uniformidad 13, grado", delta, "primo", p,
          "vértices", 13*p*len(degree), "aristas", size,
          "codegrado máximo", max(old.values()))


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    check_dependencies()
    test_three()
    examples = []
    for n, shifts in ((4, (0, 1)), (5, (0, 1)), (6, (1, 2)),
                      (7, (0, 1, 3)), (8, (0, 1, 3))):
        t = triangular(n, shifts)
        examples.append((n, t))
        moments(t, n, lambda g: (g[0][0]+2*g[1][1]+g[2]) % 3 == 1)
    cases = [(12, (0, 3, 1, 10), (0, 5, 6, 1), ((0, 2), (1, 3))),
             (18, (0, 16, 12, 17, 10, 14), (0, 9, 16, 8, 6, 3),
              ((0, 3), (1, 5), (2, 4)))]
    for item in cases:
        examples.append((item[0], example(*item)))
    scores = [check_weights(t, n, k) for n, t in examples for k in R(24)]
    counts = tuple(map(sum, zip(*scores)))
    assert counts[-1] > 0
    print("Recortes racionales", len(scores), "parejas antes, después y partidas", counts)
    peak = [operator_and_merge(t, n) for n, t in examples]
    print("Codegrados máximos en 21 ensayos con 0, 1, 2 vértices añadidos", tuple(map(max, zip(*peak))))
    regularize()
    print("Todas las comprobaciones exactas pasaron.")


if __name__ == "__main__":
    main()
