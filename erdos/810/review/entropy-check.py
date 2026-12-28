"""Revisión independiente de las notas del cubo. Sólo biblioteca estándar.

Desde la raíz del proyecto:
OPENBLAS_NUM_THREADS=1 python3 -B review/entropy-check.py

Se usan enteros y fracciones, sin logaritmos ni tolerancias numéricas.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod
from random import Random


def project(law, axes):
    out = Counter()
    for atom, count in law.items():
        out[tuple(atom[j] for j in axes)] += count
    return out


def entropy(law):
    """Devuelve 2^(N H(·|·)), siendo N la masa entera de la tabla."""
    @cache
    def power(axes):
        sizes = Counter(project(law, axes).values())
        return prod(a ** (a * num) for a, num in sizes.items())

    def h(given, *targets):
        return Q(power(tuple(sorted(given))), power(tuple(sorted(given + targets))))
    return h


def five(law):
    # Las columnas son A, B, C, D. Se contrasta también la identidad de la nota.
    h = entropy(law)

    def mutual(x, y, *g):
        return h(g, x) / h(g + (y,), x)

    a, b, c, d = range(4)
    terms = [mutual(c, d, a)]
    terms.extend(mutual(y, z, x) for x, y in ((a, b), (b, a)) for z in (c, d))
    hidden = h((c, d), a)
    lhs = mutual(a, b) / mutual(a, b, c) / mutual(a, b, d) / mutual(c, d)
    assert lhs == h((b,), a) / hidden / terms[0] / terms[3] / terms[4]
    return terms, hidden


def special_distributions():
    n = 4
    for pos in range(5):
        law = Counter()
        for w, x, r in product(range(1 << n), range(n), range(1 << n)):
            v = w ^ (1 << x)
            c, d = ((r, r ^ w), (v, 0), (0, v), (w, 0), (0, w))[pos]
            law[w, v, c, d] += 1
        N = law.total()
        terms, hidden = five(law)
        expected = [1] * 5
        expected[pos] = ((1 << n) if pos == 0 else n) ** N
        assert terms == expected and hidden == (n if pos in (1, 2) else 1) ** N
    for shifts, private in [((0, 1, 3), False), ((0, 1, 2, 4), False),
                            ((0, 1, 2, 4), True)]:
        # Parametrización por color i y desplazamiento z.
        n = 7
        law = Counter()
        for i, z in product(range(n), shifts):
            x, y = (z - i) % n, (2*z - i) % n
            left = {(y - j) % n for j in shifts}
            right = {(j - i) % n for j in shifts if not private or (2*j - z) % n in shifts}
            if private or len(shifts) == 3:
                assert left & right == {x}
            for w in range(1 << n):
                c = (y, tuple(0 if k in left else w >> k & 1 for k in range(n)))
                # La máscara de D depende de X. Se rellenan con ceros las posiciones
                # ocultas, sin adjuntar los índices de esas posiciones al mensaje.
                d = (i, tuple(0 if k in right else w >> k & 1 for k in range(n)))
                law[w, w ^ (1 << x), c, d] += 1
        N = law.total()
        terms, hidden = five(law)
        small = Q(n, len(shifts)) ** N
        large = Q(7**N, 2**(5*N//16) * 3**(3*N//16)) if private else small
        assert terms == [large, small, large, small, large]
        assert hidden == 2**(N if private or len(shifts) == 3 else 5*N//2)
    print("Cinco hipótesis por separado y tres leyes cíclicas de orden 7, identidad exacta.")


def subsets(seq):
    seq = tuple(seq)
    for k in range(len(seq) + 1):
        for s in combinations(seq, k):
            yield frozenset(s)


def cover_solver(weights):
    """Mínimo de borrado entero. Se fija lo conservado entre las dos primeras partes."""
    a, b, c = weights

    @cache
    def cut(kept, xs, ys):
        # En un solo vértice z, se eligen los vecinos x conservados.
        return min(sum(a[x] for x in xs - s)
                   + sum(b[y] for y in ys if any((x, y) in kept for x in s))
                   for s in subsets(xs))

    def solve(support):
        xy = frozenset((x, y) for x, y, _ in support)
        xs = [frozenset(x for x, _, j in support if j == z) for z in range(len(c))]
        ys = [frozenset(y for _, y, j in support if j == z) for z in range(len(c))]
        tri = sum(c[z] * a[x] * b[y] for z in range(len(c))
                  for x, y in xy if x in xs[z] and y in ys[z])
        best = min(sum(a[x] * b[y] for x, y in xy - kept)
                   + sum(w * cut(kept, xs[z], ys[z]) for z, w in enumerate(c))
                   for kept in subsets(xy))
        return tri, best
    return solve


def weighted_removal():
    # Preimágenes de los dos átomos en cada parte. La eliminación entre réplicas
    # puede borrar sólo algunas de las copias de una pareja.
    copies = ((0, 0, 1), (0, 1, 1), (1, 0, 0))
    weights = tuple(tuple(a.count(j) for j in range(2)) for a in copies)
    base = cover_solver(weights)
    lift = cover_solver(((1, 1, 1),) * 3)
    count = mixed = 0
    for support in subsets(product(range(2), repeat=3)):
        expanded = {v for v in product(range(3), repeat=3)
                    if tuple(t[j] for t, j in zip(copies, v)) in support}
        tri, cost = base(support)
        assert (tri, cost) == lift(expanded)
        mixed += tri > len(expanded)
        if support:
            ratios = []
            for i, j in combinations(range(3), 2):
                pairs = Counter((s[i], s[j]) for s in support)
                ratios += [Q(v, weights[i][x] * weights[j][y]) for (x, y), v in pairs.items()]
            assert cost * max(ratios) >= len(support)
        count += 1
    assert mixed > 0
    print(f"Eliminación mínima ponderada y con réplicas en {count} soportes, {mixed} con triángulos nuevos.")


def triangle_test(n, law, L, scale, filter_cd):
    # Columnas W, V, X, C, D. Se admite Pr(X=x)=0 y scale=2^h no diádica.
    W, V, X, C, D = range(5)
    total = law.total()
    unit = total // (1 << n)
    assert all(project(law, (t,)) == Counter({(w,): unit for w in range(1 << n)})
               for t in (W, V))
    wx = project(law, (W, X))
    px = project(law, (X,))
    assert all(wx[w, x] * (1 << n) == px[x,] for w in range(1 << n) for x in range(n))
    cd, wcd = (project(law, indices) for indices in ((C, D), (W, C, D)))
    left = [project(law, (W, j)) for j in (C, D)]
    right = [project(law, (V, j)) for j in (C, D)]
    details = [project(law, (W, X, j)) for j in (C, D)]
    selected = defaultdict(set)
    for w, v, x, c, d in law:
        assert v == w ^ (1 << x)
        if wcd[w, c, d] * scale < cd[c, d]:
            continue
        if filter_cd and wcd[w, c, d] * unit > L * left[0][w, c] * left[1][w, d]:
            continue
        if all(z * wx[w, x] <= unit * details[j][w, x, y] * L
               and unit * details[j][w, x, y] <= L * z * wx[w, x]
               for j, y in enumerate((c, d)) for z in (left[j][w, y], right[j][v, y])):
            selected[w].add((x, c, d))
    families = defaultdict(list)
    mixed = 0
    for w, triples in selected.items():
        axes = [set(t[j] for t in triples) for j in range(3)]
        for x, c, d in product(*axes):
            if not all(any(t[i] == u and t[j] == z for t in triples)
                       for i, j, u, z in ((0, 1, x, c), (0, 2, x, d), (1, 2, c, d))):
                continue
            v = w ^ (1 << x)
            l = left[0][w, c] * left[1][w, d]
            r = right[0][v, c] * right[1][v, d]
            assert l <= L**4 * r and wcd[w, c, d] * scale >= cd[c, d]
            if filter_cd:
                # Dominar las proyecciones con la medida uniforme en las direcciones.
                for j, y in enumerate((c, d)):
                    assert details[j][w, x, y] * total <= max(px.values()) * L * left[j][w, y]
            families[c, d].append((w, v, l, r))
            mixed += (x, c, d) not in triples
    # Contrastamos (6a) por capas de peso, sin ejecutar la poda del candidato.
    k = scale.bit_length()  # 1+floor(log2(scale))
    mass = 0
    for edges in families.values():
        assert len({w for w, *_ in edges}) <= scale
        for level in {e[2] for e in edges}:
            active = [(w, v) for w, v, l, _ in edges if l >= level]
            assert len(active) <= k * (len({w for w, _ in active}) + len({v for _, v in active}))
        mass += sum(e[2] for e in edges)
    assert mass <= (1 + L**4) * k * unit * total
    return mixed, mass > 0 and n > (1 + L**4) * k


def neighbors(rng):
    cases = mixed = strict = 0
    for weights in ((1, 1, 1), (1, 0, 3), (3, 1, 2, 1)):
        n = len(weights)
        for _ in range(4):
            law = Counter()
            for w, x in product(range(1 << n), range(n)):
                for j in range(5 * weights[x]):
                    law[w, w ^ (1 << x), x, rng.randrange(3), rng.randrange(3)] += 1
            for L, scale, flag in product((1, 2, 4), (1, 3, 7, 16), (True, False)):
                a, b = triangle_test(n, law, L, scale, flag)
                cases += 1
                mixed += a
                strict += b
    n = 4
    law = Counter((w, w ^ (1 << x), x, c, w ^ c)
                  for w, x, c in product(range(1 << n), range(n), range(1 << n)))
    a, b = triangle_test(n, law, 1, 1, False)
    assert b and mixed > 0
    print(f"Capas de peso para (6a) en {cases+1} ensayos, {mixed+a} triángulos nuevos.")
    print(f"Hay masa positiva y cota menor que uno en {strict+b} de ellos.")


def zero_forests():
    # Completar una orientación parcial y extender las predicciones no quita
    # aristas de coste cero. Se recorre cada torneo con cada bit relevante.
    n = 4
    count = 0
    for states in product(range(4), repeat=6):
        forbidden = [0] * n
        pattern = [0] * n
        for (i, j), state in zip(combinations(range(n), 2), states):
            if state >= 2:
                i, j = j, i
            forbidden[i] |= 1 << j
            pattern[i] |= (state & 1) << j
        components = list(range(1 << n))
        for x in range(n):
            for w in range(1 << n):
                if w >> x & 1 or w & forbidden[x] != pattern[x]:
                    continue
                a, b = components[w], components[w | (1 << x)]
                assert a != b
                components = [a if label == b else label for label in components]
        count += 1
    print(f"Bosques en dimensión 4 por componentes conexas, {count} torneos con predicción.")


def masks(rng, n, directions):
    free = {x: 1 << x for x in directions}
    for x, y in combinations(directions, 2):
        side = rng.choice((None, x, y))
        if side is not None:
            free[side] |= 1 << (x + y - side)
    for x in directions:
        for y in set(range(n)) - set(directions):
            free[x] |= rng.randrange(2) << y
    return free


def compression(rng):
    def counts(vertices):
        scores = {}
        for x, mask in free.items():
            costs = [((w ^ words[x]) & ~mask).bit_count()
                     for w in vertices if w ^ (1 << x) in vertices and not (w >> x & 1)]
            scores[x] = [sum(b <= s for b in costs) for s in range(n)]
        return scores

    checks = 0
    for n in range(4, 10):
        for trial in range(15):
            directions = rng.sample(range(n), rng.randrange(1, n + 1))
            free = masks(rng, n, directions)
            words = {x: rng.randrange(1 << n) for x in free}
            U = {w for w in range(1 << n) if rng.randrange(5) < trial % 6}
            size = max(0, len(U)-1)
            initial = prev = counts(U)
            total = 0
            for s in range(n):
                active = sum(row[s] for row in initial.values())
                assert active <= (2*s + 1) * size
                total += active
                # Coeficiente de (1-t)^(-2) por la suma de pesos del lema.
                assert total <= ((s+1)*(s+2)//2) * size
            for j in rng.sample(range(n), n):
                bit = 1 << j
                # Unión abajo e intersección arriba.
                low = {w for w in U if not w & bit}
                high = {w - bit for w in U if w & bit}
                U = (low | high) | {w + bit for w in low & high}
                words = {x: w & ~bit for x, w in words.items()}
                after = counts(U)
                for x in free:
                    assert all(a <= b for a, b in zip(prev[x], after[x]))
                    checks += n
                prev = after
            assert not U or 0 in U
    print(f"Compresiones por dirección y umbral, {checks} comparaciones y 90 familias de coeficientes.")


def geometric(N, B):
    """2^(N H(Geom(B/N))), incluida la media nula."""
    return Q((N+B)**(N+B), N**N * B**B)


def channel(rng, n, common, noise, labels):
    # Tuplas I,W,V,X,D,T,J. La multiplicidad de cada átomo es entera.
    I, W, V, X, D, T, J = range(7)
    free, shift = {}, {}
    law = Counter()
    B = s = 0
    for i in range(labels):
        S = tuple(range(n - i))
        free[i] = masks(rng, n, S)
        shift[i] = {x: 0 if common else rng.randrange(1 << n) for x in S}
        for x in S:
            weight = 1 if not i else 1 + x % 2
            mask = free[i][x]
            for w, coin in product(range(1 << n), range(3)):
                v = w ^ (1 << x)
                pred = (w & ~mask) | (rng.randrange(1 << n) & mask)
                if noise and coin == 0 and w % 3 == 0:
                    pred ^= 1 << rng.randrange(n)
                d = pred ^ shift[i][x]
                b = ((pred ^ w) & ~mask).bit_count()
                B += weight * b
                s = max(s, b)
                j = (pred ^ w) >> x & 1
                law[i, w, v, x, d, w if j else v, j] += weight
    N = law.total()
    assert not noise or B > 0
    h = entropy(law)
    hx = h((I,), X)
    hww = h((I, W), D)
    hvv = h((I, V), D)
    hcond = h((I, W, X), D)
    assert hcond == h((I, V, X), D) and hcond > 1
    assert h((I, W), X) == h((I, V), X) == hx
    # La suma de informaciones de (4) se toma condicionando X directamente.
    info = hx**2 / h((I, W, D), X) / h((I, V, D), X)
    assert info == hww * hvv / hcond**2
    positive = 0
    for penalty in ((2*s+1)**N, geometric(N, B)):
        assert hww * hvv * 2**N * penalty >= hx * hcond
        assert info * 4**N * penalty >= hx
        positive += 4**N * penalty < hx
    if common:
        # Se comprueban las listas y el paso por la palabra elegida con J.
        posterior = defaultdict(set)
        for i, w, v, x, d, t, j in law:
            assert (t ^ d) >> x & 1
            posterior[i, d, t, j].add(x)
        for (i, d, t, j), xs in posterior.items():
            costs = sorted(((t ^ d) & ~free[i][x]).bit_count() for x in xs)
            assert all(k <= 2*b for k, b in enumerate(costs))
        assert h((I,), T, J) <= 2**N * h((I, X), T, J)
        assert hww * hvv >= h((I, T, J), D)
        assert h((I, T, J, D), X) <= min((2*s+1)**N, geometric(N, 2*B))
        assert hww * hvv * min((2*s+1)**N, geometric(N, 2*B)) * 2**N >= hx
    # (5) se controla aun en aristas no realizadas por el canal.
    m, p = project(law, (I, W, D)), project(law, (I, V, D))
    ci, cix = project(law, (I,)), project(law, (I, X))
    actual = project(law, (I, W, X, D))
    minsum = Counter()
    tilted = Counter()
    maximum = Counter()
    for (i, w, d), l in m.items():
        for x, mask in free[i].items():
            r = p[i, w ^ (1 << x), d]
            b = ((w ^ d ^ shift[i][x]) & ~mask).bit_count()
            minsum[i] += min(l, r) * (b <= s)
            tilted[i] += min(l, r) * B**b * (N+B)**(n-b)
            if actual[i, w, x, d]:
                maximum[i] += cix[i, x] * max(l, r)
    for (i,), mass in ci.items():
        assert minsum[i] <= 2 * (2*s+1) * mass
        assert N * tilted[i] <= 2 * (N+B)**(n+1) * mass
        assert maximum[i] <= 2 * mass**2
    return positive


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O ni PYTHONOPTIMIZE.")
    rng = Random(81027)
    special_distributions()
    weighted_removal()
    neighbors(rng)
    zero_forests()
    compression(rng)
    positive = total = 0
    for n, common, noise, labels in product((5, 6), (False, True), (False, True), (1, 2)):
        positive += channel(rng, n, common, noise, labels)
        total += 1
    assert positive
    print(f"Entropías, listas y pesos de {total} canales aleatorios, {positive} cotas estrictamente positivas en (4).")


if __name__ == "__main__":
    main()
