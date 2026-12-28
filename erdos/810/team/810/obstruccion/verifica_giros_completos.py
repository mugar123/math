"""Comprobaciones enteras y racionales de giros_completos.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import floor, ceil
from random import Random

SEED = 8102846
rng = Random(SEED)
# Cada fila de datos guarda n, X, Y y las aristas sobre dos huecos.
EXAMPLES = [
    (12, [0, 3, 1, 10], [0, 5, 6, 1], [(0, 2), (1, 3)]),
    (18, [0, 16, 12, 17, 10, 14], [0, 9, 16, 8, 6, 3],
     [(0, 3), (1, 5), (2, 4)]),
]


def cross(e, f):
    return e[0], f[1]


def verify_proper(t):
    assert len({(x, i) for (x, y), i in t.items()}) == len(t)
    assert len({(y, i) for (x, y), i in t.items()}) == len(t)


def conflicts(t):
    return [(e, f) for e, f in combinations(t, 2) if t[e] == t[f]
            and cross(e, f) in t and cross(f, e) in t]


def certify(n, X, Y, extra):
    k = len(X)
    assert 3*k == n
    assert len(set(X)) == len(set(Y)) == k
    t, layer = {}, [dict() for _ in range(3)]
    incidences = Counter()
    for i in range(n):
        positions = [((a+i) % n, (b+i) % n) for a, b in zip(X, Y)]
        t.update(dict.fromkeys(positions, i))
        pairs = [(j, (j+1) % k) for j in range(k)] + extra
        assert len({tuple(sorted(p)) for p in pairs}) == len(pairs)
        for a, b in pairs:
            e, f = positions[a], positions[b]
            h, g = cross(e, f), cross(f, e)
            incidences.update((e, f))
            if (a, b) in extra:
                layer[2][h] = layer[2][g] = i
            else:
                layer[0][h] = layer[1][g] = i
    verify_proper(t)
    assert len(t) == n*k and not conflicts(t)
    assert set(layer[0]) == set(t)
    assert len(set.union(*(set(z) for z in layer))) == n*n
    assert set(incidences.values()) == {3}
    for z in layer:
        verify_proper(z)
        assert len(z) == len(t)
        for j in (0, 1):
            assert {(e[j], i) for e, i in z.items()} == {
                (e[j], i) for e, i in t.items()}
    bad = [conflicts(z) for z in layer]
    print("Orden", n, "marcas", len(t), "cruces", n*n,
          "conflictos de cada capa", [len(u) for u in bad])
    if bad[0]:
        e, f = bad[0][0]
        print("  Recoloración mixta, primer conflicto", e, f,
              "color", layer[0][e], "cruces", cross(e, f), cross(f, e))
    return t


def random_test(n, t):
    # Recortes, pesos simétricos arbitrarios y tres clases de plazas.
    A = {z: i for z, i in t.items() if rng.randrange(6)}
    D = set(A) | {z for z in product(range(n), repeat=2) if rng.randrange(4)}
    level = {z: Fr(1, 2)/rng.choice([Fr(1), Fr(7, 4), Fr(2)])
             for z in A}
    ell = {z: 1/level[z]-2 for z in A}
    limit = {('Q', z): 1 for z in D}
    for e in A:
        limit['R', e] = limit['S', e] = 1
        limit['U', e] = ceil(ell[e])
    target = {v: (ell[z] if r == 'U' else 1)
              for v in limit for r, z in [v]}
    edges, weights, load = {}, {}, Counter()
    for e, f in combinations(A, 2):
        if A[e] != A[f]:
            continue
        h, g = cross(e, f), cross(f, e)
        if h not in D or g not in D:
            continue
        if h in A:
            arms = ('R', e), ('S', f)
        elif g in A:
            arms = ('R', f), ('S', e)
        else:
            arms = ('U', e), ('U', f)
        pair = e, f
        edges[pair] = (('Q', h), ('Q', g), *arms)
        weights[pair] = Fr(rng.randrange(1, 14), 14)
        for vertex in edges[pair]:
            load[vertex] += weights[pair]
    all_pairs = [frozenset(z) for edge in edges.values()
                 for z in combinations(edge, 2)]
    assert len(set(all_pairs)) == len(all_pairs)
    # Contrastar las fórmulas orientadas con la carga no ordenada.
    sums = Counter()
    for (e, f), w in weights.items():
        for a, b in [(e, f), (f, e)]:
            h, g = cross(a, b), cross(b, a)
            sums['Q', h] += w
            sums['T', a] += w
            sums['R', a] += w * (h in A)
            sums['S', a] += w * (g in A)
    for (r, z) in limit:
        assert load[r, z] == (sums[r, z] if r != 'U' else
                              sums['T', z]-sums['R', z]-sums['S', z])
    err = sum(abs(load[v]-target[v]) for v in limit)
    loss = 0
    for v in limit:
        for p, vs in edges.items():
            if load[v] <= limit[v]:
                break
            if v not in vs:
                continue
            d = min(load[v]-limit[v], weights[p])
            weights[p] -= d
            loss += d
            for z in vs:
                load[z] -= d
    assert loss <= err and all(0 <= load[v] <= limit[v] for v in limit)
    assert sum(abs(load[v]-target[v]) for v in limit) <= 5*err
    # Reparto entre copias y acoplamiento producto por pareja.
    abstract_load = Counter()
    split = defaultdict(dict)
    for p, vs in edges.items():
        if weights[p] == 0:
            continue
        for v in vs:
            mass = weights[p]
            options = {}
            for j in range(limit[v]):
                d = min(mass, 1-abstract_load[v, j])
                abstract_load[v, j] += d
                if d:
                    options[v, j] = d
                    mass -= d
            assert not mass
            split[p][v] = options
    coupled = Counter()
    for p, parts in split.items():
        m = weights[p]
        assert len(parts) == 4
        for res in product(*(a.items() for a in parts.values())):
            prob = Fr(1)
            for _, value in res:
                prob *= value/m
            for v, _ in res:
                coupled[v] += m*prob
    assert abstract_load == coupled
    deficit = sum(1-coupled[v, j] for v in limit for j in range(floor(target[v])))
    assert deficit <= 5*err
    return len(edges), len(split)


if __name__ == "__main__":
    print("Semilla", SEED)
    for data in EXAMPLES:
        table = certify(*data)
        res = [random_test(data[0], table) for _ in range(40)]
        print("  Recortes", len(res), "parejas", sum(a for a, b in res),
              "de peso positivo tras el ajuste", sum(b for a, b in res))
