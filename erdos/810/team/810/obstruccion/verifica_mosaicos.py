"""Verificador exacto de cargas y de cuadrados en mosaicos.md."""

from collections import Counter
from itertools import product, permutations, combinations
from math import perm

from verifica_giros_completos import EXAMPLES, conflicts, verify_proper


def tiling(n, X, Y, spare):
    k = len(X)
    active = {(a, (a+1) % k) for a in range(k)}
    selected = active | set(spare)
    selected |= {(b, a) for a, b in selected}
    assert len(selected) == 3*k
    support = {((x+i) % n, (y+i) % n): i for x, y in zip(X, Y) for i in range(n)}
    verify_proper(support)
    assert not conflicts(support)
    reference = None
    cover = Counter()
    marks = Counter()
    for i in range(n):
        pos = {(a, b): ((x+i) % n, (y+i) % n)
               for a, x in enumerate(X) for b, y in enumerate(Y)}
        assert len(set(pos.values())) == k*k
        for a in range(k):
            assert support[pos[a, a]] == i
            marks[pos[a, a]] += 1
        F = {ab for ab, z in pos.items() if z in support and ab[0] != ab[1]}
        assert all((b, a) not in F for a, b in F)
        if reference is None:
            reference = F
        assert F == reference and F & selected == active
        cover.update(pos[ab] for ab in selected)
    assert marks == Counter(support.keys())
    assert cover == Counter(product(range(n), repeat=2))
    print("Orden", n, "tamaño", k, "grupos", n,
          "arcos fuera de la selección", sorted(reference - active))


def exact_marginals(s, m, d):
    assert d in (2, 3) and (d == 2 or m == 4)
    pairs = list(combinations(range(s), 2))
    F = {(a, (a+1) % m) for a in range(m)}
    B = F | {(b, a) for a, b in F}
    for a, b in combinations(range(m), 2):
        if (a, b) not in B:
            if d == 2:
                F.add((a, b))
            else:
                B.update([(a, b), (b, a)])
    template = {(a, b): int((a, b) in F)-int((b, a) in F)
                for a, b in combinations(range(m), 2)}
    states = [-1, 1] + ([0] if d == 3 else [])
    checks = Counter()
    ok = 0
    for marks in product(states, repeat=len(pairs)):
        state = dict(zip(pairs, marks))
        state.update({(b, a): -v for (a, b), v in list(state.items())})
        for phi in permutations(range(s), m):
            if all(state[phi[a], phi[b]] == v
                   for (a, b), v in template.items()):
                ok += 1
                checks.update(phi)
                checks.update((phi[a], phi[b], state[phi[a], phi[b]]) for a, b in B)
    # P_F=1/d^(m choose 2) en los casos probados.
    free_pairs = len(pairs) - len(template)
    assert ok == perm(s, m)*d**free_pairs
    for a in range(s):
        assert checks[a] == m*perm(s-1, m-1)*d**free_pairs
    for a, b in permutations(range(s), 2):
        for v in states:
            # Cada uno de los d estados tiene m lugares ordenados de B.
            assert checks[a, b, v] == m*perm(s-2, m-2)*d**free_pairs
    print("Márgenes", (s, m, d), "orientaciones", d**len(pairs),
          "inyecciones que realizan el patrón", ok)


if __name__ == "__main__":
    for data in EXAMPLES:
        tiling(*data)
    for args in ((4, 3, 2), (5, 4, 2), (4, 4, 3)):
        exact_marginals(*args)
