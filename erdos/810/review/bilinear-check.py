"""Comprobaciones independientes y exactas de las tres notas bilineales.

Python estándar, sin archivos intermedios. El cálculo del autor sólo se invoca
al final para cotejar su salida publicada. Las pruebas asintóticas son aparte.
"""
from collections import Counter
from fractions import Fraction
from functools import cache, reduce
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from operator import xor
from pathlib import Path
from random import Random
import subprocess
import sys


def dim(s):
    n = len(s)
    assert n and not (n & (n - 1))
    return n.bit_length() - 1


def sign(x, y):
    return 1 - 2 * ((x & y).bit_count() % 2)


def plus(a, b):
    return frozenset(x ^ y for x in a for y in b)


@cache
def spaces(n):
    """Generar los subespacios por uniones de dos clases laterales."""
    data = [frozenset({0})]
    known = set(data)
    for sub in data:
        for x in range(1, 2**n):
            if x not in sub:
                big = sub | frozenset(x ^ y for y in sub)
                if big not in known:
                    known.add(big)
                    data.append(big)
    return tuple(data)


def forms(n):
    """Cada forma es la lista completa x -> a(x, .) en el dual."""
    data = [bytes(2**n)]
    for i, j in combinations(range(n), 2):
        elem = bytes(((x >> i) % 2) * 2**j + ((x >> j) % 2) * 2**i
                     for x in range(2**n))
        data.extend([bytes(u ^ v for u, v in zip(row, elem)) for row in data])
    return data


def cover_mask(vectors):
    return sum(1 << x for x in vectors if x)


def exterior(n):
    data = forms(n)
    support = [frozenset(f) for f in data]
    ranks = list(map(dim, support))
    counts = Counter(ranks)
    masks = list(map(cover_mask, support))
    assert set(counts) == set(range(0, n + 1, 2))
    assert counts[2] == (2**n - 1) * (2**n - 2) // 6
    # L generado por planos coordenados disjuntos, para todos los E.
    coord = [i for i, (x, y) in enumerate(combinations(range(n), 2))
             if x % 2 == 0 and y == x + 1]
    planes = [i for i, r in enumerate(ranks) if r == 2]
    coord_mask = sum(1 << i for i in coord)
    axis = [a for a in range(len(data)) if a & ~coord_mask == 0]
    # Restricción literal al anulador. En seis dimensiones tomar sólo L.
    selected = range(len(data)) if n <= 5 else axis
    test = 0
    chars = [sum(1 << y for y in range(2**n) if sign(x, y) < 0)
             for x in range(2**n)]
    for e in spaces(n):
        f = [x for x in range(2**n) if all(sign(x, y) > 0 for y in e)]
        assert dim(e) + dim(f) == n
        mask, emask = cover_mask(f), cover_mask(e)
        for a in selected:
            row = data[a]
            loss = ranks[a] - dim({chars[row[x]] & mask for x in f})
            assert 0 <= loss <= 2 * dim(e) and loss % 2 == 0
            assert bool(loss) == bool(masks[a] & emask)
            test += 1
        ker = [a for a in axis if all(data[a][x] in e for x in f)]
        assert dim(ker) <= dim(e)
    # Descomposiciones de una forma de rango 4 o 6 en bloques 2 + r.
    split = []
    for r in range(2, n - 1, 2):
        right = [i for i, k in enumerate(ranks) if k == r]
        multiplicity = [0] * len(data)
        for a in planes:
            ma = masks[a]
            for b in right:
                c = a ^ b
                independent = (ma & masks[b]) == 0
                assert independent == (ranks[c] == r + 2)
                if independent:
                    multiplicity[c] += 1
        expected = (2**(r+2) - 1) * 2**(r+1) // 6
        assert set(multiplicity) == {0, expected}
        assert sum(multiplicity) == counts[r+2] * expected
        split.append((2, r, expected))
    print("exterior", n, "rangos", sorted(counts.items()), "proyecciones", test,
          "espacios E", len(spaces(n)), "descomposiciones", split)
    if n == 4:
        # Disjuntos dos a dos, suma nula y ninguna intersección por pares.
        spreads = [c for c in combinations(planes, 5)
                   if sum(masks[a] for a in c) == (1 << 16) - 2
                   and len(frozenset.union(*(support[a] for a in c))) == 16]
        assert len(spreads) == 56
        assert all(reduce(xor, c) == 0 for c in spreads)
        candidates = Counter()
        for c in spreads:
            for p in spaces(4):
                if dim(p) and sum(dim(support[a] & p) for a in c) >= 2 * dim(p):
                    candidates[dim(p)] += 1
                    parts = [support[a] & p for a in c]
                    assert all(reduce(plus, rest) == p for rest in combinations(parts, 3))
        assert candidates == {3: 56 * 15, 4: 56}
        print("relaciones de cinco planos", len(spreads), "subespacios para (8)",
              sorted(candidates.items()))


def entropy_den(counts):
    return prod(t**t for t in counts if t)


def shifts():
    # z_x = w_x^2 / N. Elevar 2 a ambos lados elimina logaritmos y raíces.
    bases = [b for b in combinations(range(1, 8), 3) if reduce(xor, b)]
    assert len(bases) == 28
    tests = 0
    for w in product(range(3), repeat=8):
        counts = [t * t for t in w]
        total = sum(counts)
        if not total:
            continue
        corr = [sum(w[x] * w[x ^ j] for x in range(8))**2 for j in range(8)]
        left = entropy_den(counts)**(2 * total)
        right = total**(2 * total**2)
        for b in bases:
            assert left << sum(corr[j] for j in b) <= right
            tests += 1
    print("desplazamientos, leyes y bases", tests)


def edge_information():
    # Cada expresión representa 2^(N veces la cantidad de información en bits).
    # En K4 las leyes de paridad tienen independencia por pares y dependencia conjunta.
    edges = list(combinations(range(4), 2))
    incident = [sum(1 << k for k, e in enumerate(edges) if i in e) for i in range(4)]
    all_edges = (1 << len(edges)) - 1
    tests = 0
    for w in ([1] * 64, [int(s.bit_count() % 2 == 0) for s in range(64)],
              [1 + (s.bit_count() % 2) for s in range(64)],
              [1 + (s**2 + s // 3) % 5 for s in range(64)]):
        total = sum(w)
        for parity in range(1, 64):
            law = {x | ((x & parity).bit_count() % 2) * 64: v
                   for x, v in enumerate(w) if v}

            @cache
            def h(mask):
                values = Counter()
                for x, v in law.items():
                    values[x & mask] += v
                return Fraction(total**total, entropy_den(values.values()))

            def mi(a, b, t=0):
                return h(a | t) * h(b | t) / (h(t) * h(a | b | t))

            gap = prod(h(m) for m in incident) / h(all_edges)**2
            assert gap >= 1
            independent = prod(h(1 << j) for j in range(6)) / h(all_edges)
            joint = conditional = 1
            for j, (u, v) in enumerate(edges):
                e = 1 << j
                rest = all_edges ^ e
                joint *= mi(e, rest)
                conditional *= mi(64, e, rest)
                assert mi(e, rest) <= gap**2
                # Las dos listas incidentes omiten e. Añadir una paridad común.
                a, b = (incident[k] for k in range(4) if k not in (u, v))
                a, b = a | 64, b | 64
                t = rest & 21
                assert mi(a, b, t) >= h((a & b) | t) / h(t) >= (
                    h((a & b) | t | e) / h(t | e))
                assert mi(a | b, e, t) * mi(a, b, t) == (
                    mi(a, e, t) * mi(b, e, t) * mi(a, b, t | e))
                tests += 1
            assert 1 <= independent <= joint
            assert mi(64, all_edges) <= joint * conditional
    print("información de aristas y regla del pegado", tests)


def residual():
    """Un patrón minimal P de dimensión tres, procedente de los cinco planos."""
    lattice = spaces(3)
    whole = frozenset(range(8))
    parts = [frozenset(range(4))] + [frozenset({0, x}) for x in range(4, 8)]
    defect = {q: sum(dim(q & r) for r in parts) - 2*dim(q) for q in lattice}
    assert defect[whole] == 0
    assert all(defect[q] < 0 for q in lattice if 0 < dim(q) < 3)
    maps = [(0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c)
            for a, b, c in permutations(range(1, 8), 3) if a ^ b ^ c]
    assert len(maps) == 168
    tests = steps = 0
    for z in range(8):
        for variant in range(3):
            def den(q):
                counts = Counter()
                for u in maps:
                    weight = (1, 1 + (u[3] % 2), 1 + (u[3] + 2*u[6]) % 4)[variant]
                    counts[(u[z], tuple(u[x] for x in sorted(q)))] += weight
                return entropy_den(counts.values())

            # h es 2^(N H(Y|_Q dado Z)). Las potencias sextas eliminan
            # las tres posibles diferencias positivas de dimensión.
            base = den(())
            h = {q: Fraction(base, den(q)) for q in lattice}
            for q, r in product(lattice, repeat=2):
                assert h[q] * h[r] >= h[q & r] * h[plus(q, r)]
                tests += 1
            q = frozenset({0})
            slopes = []
            lower = 1
            while q != whole:
                ratio, r = min((((h[r]/h[q])**(6 // (dim(r)-dim(q)))), r)
                               for r in lattice if q < r)
                assert ratio >= 1 and (not slopes or slopes[-1] <= ratio)
                slopes.append(ratio)
                lower *= ratio**(defect[r] - defect[q])
                for piece in parts:
                    assert (h[piece & r]/h[piece & q])**6 >= (
                        ratio**(dim(piece & r) - dim(piece & q)))
                q = r
                steps += 1
            gap = (prod(h[p] for p in parts) / h[whole]**2)**6
            assert gap >= lower >= slopes[-1] / slopes[0]
    print("submodularidad condicional", tests, "pasos de pendientes", steps)


def phase():
    """Comparar la traza por multiplicación con la expansión por caracteres."""
    v = range(8)
    laws = [[int(bool(mask & (1 << x))) for x in v] for mask in range(1, 256)]
    laws += [[1 + (3*x*x + k*x) % 7 for x in v] for k in range(7)]
    traces = spectra = end = 0
    for row in forms(3)[1:]:
        h = set(row)
        sub = [q for q in spaces(3) if q <= h]
        for w in laws:
            total = sum(w)
            k = [[sign(row[i], j)*w[j] for j in v] for i in v]
            square = [[sum(k[i][x]*k[x][j] for x in v) for j in v] for i in v]
            trace = sum(square[i][j]*square[j][i] for i in v for j in v)
            spec = {z: sum(w[x]*sign(z, x) for x in v) for z in h}
            assert trace == sum(w[i]*w[j]*spec[row[i]^row[j]]**2 for i in v for j in v)
            # Umbral sqrt(traza normalizada)/2, al menos tan alto como lambda²/2.
            s0 = {z for z in h if 4*total**2 * spec[z]**2 >= trace}
            p = sum(w[i]*w[j] for i in v for j in v if row[i]^row[j] in s0)
            atom = max(sum(w[i] for i in v if row[i] == z) for z in h)
            assert 3 * trace <= 4 * total**2 * p and p <= len(s0) * total * atom
            traces += 1
            for t in range(1, 5):
                s = [z for z in h if 4*abs(spec[z]) >= total*t]
                pairs = sum(32*abs(spec[a ^ b]) >= total*t*t for a in s for b in s)
                assert 32*pairs >= t*t * len(s)**2
                spectra += 1
            for q in sub:
                multiplicities = Counter()
                for y in v:
                    multiplicities[tuple(sign(y, z) for z in q)] += w[y]
                bound = sum(t*t for t in multiplicities.values())
                for a in h:
                    assert sum(spec[z ^ a]**2 for z in q) <= len(q) * bound
                    end += 1
    print("fases, trazas", traces, "pasos de espectro", spectra,
          "promedios sobre clases laterales", end)


def restrictions():
    """Todas las B sobreyectivas en la exterior de 3 bits con salida de 2 bits."""
    v, u = range(8), range(4)
    data = forms(3)
    domains = [tuple(x for x in u if mask & (1 << x)) for mask in range(16)]
    op = restrictions = affine = improved = 0
    for a, b in permutations(range(1, 8), 2):
        rows = [data[j] for j in (0, a, b, a ^ b)]
        table = [[(1-sign(data[a][i], j))//2 + (1-sign(data[b][i], j))
                  for j in v] for i in v]
        assert set().union(*map(set, table)) == set(u)
        for d in domains:
            for i, j in product(v, repeat=2):
                for c in u:
                    assert sum(sign(c, x ^ table[i][j]) for x in d) == (
                        sign(rows[c][i], j) * sum(sign(c, x) for x in d))
                    op += 1
        for f in spaces(3):
            out = {table[x][y] for x in f for y in f}
            assert plus(out, out) == out
            annihilator = {y for y in v if all(sign(y, x) > 0 for x in f)}
            classes = {}
            for c in u:
                classes.setdefault(tuple(sign(c, x) for x in out), []).append(c)
            ranks = [dim({tuple(sign(row[x], y) for y in f) for x in f}) for row in rows]
            assert len(classes) == len(out)
            assert ranks.count(0) * len(out) == 4
            meet = [bool(set(row) & (annihilator - {0})) for row in rows]
            assert meet == [r < dim(set(row)) for r, row in zip(ranks, rows)]
            for base in v:
                for x, y in product(f, repeat=2):
                    assert table[base^x][base^y] == (
                        table[x][y] ^ table[base][x] ^ table[base][y])
                    affine += 1
            for d in domains:
                numerators = [sum(sign(c, x) for x in d)**2 for c in u]
                # Energías multiplicadas por 2^2 |U|^2, sin redondeo.
                old = [p * (4 >> dim(set(rows[c]))) for c, p in enumerate(numerators)]
                inc = sum(x for c, x in enumerate(old) if meet[c])
                new = 0
                for extensions in classes.values():
                    c = extensions[-1]
                    ss = sum(sum(sign(c, y) for y in out if y ^ z in d)**2 for z in u)
                    v2 = sum(numerators[j] for j in extensions)
                    assert 4*ss == len(out)**2 * v2
                    new += v2 * (4 >> ranks[c])
                    restrictions += 1
                assert new >= sum(old) + inc
                improved += new > sum(old) + inc
    print("42 formas, términos del operador", op, "traslaciones de filas", affine,
          "energías", restrictions, "ganancias estrictas", improved)


def sampled_instances():
    """Repetir sólo la generación de instancias. Contar la energía en el espacio
    físico mediante autocorrelaciones, sin formar las restricciones de Fourier.
    """
    rng = Random(8101228)
    count = kernels = directions = strict = 0
    for n, k, _ in product(range(3, 7), range(1, 4), range(7)):
        v, u = list(range(2**n)), list(range(2**k))
        pairs = list(combinations(range(n), 2))
        while True:
            gen = [rng.randrange(len(u)) for _ in pairs]
            if all(any(sign(c, a) < 0 for a in gen) for c in u[1:]):
                break
        chosen = sorted(rng.sample(v, rng.randrange(2, len(v) + 1)))
        ds = [{x for x in u if rng.randrange(2)} for _ in chosen]
        e = rng.sample(v[1:], rng.randrange(1, n))
        f = [x for x in v if all(sign(x, y) > 0 for y in e)]
        quadratic = [reduce(xor, (a for (s, t), a in zip(pairs, gen)
                                  if x >> s & x >> t & 1), 0) for x in v]
        table = [[quadratic[x] ^ quadratic[y] ^ quadratic[x^y] for y in v] for x in v]
        corr = [sum(t ^ z in d for d in ds for t in d) for z in u]

        def direct(t):
            return Fraction(sum(corr[table[x][y]] for x in t for y in t), len(u)*len(t)**2)

        before = after = inc = Fraction()
        projected = set()
        fmask = cover_mask(f)
        for c in u:
            full = [sum(1 << y for y in v if sign(c, table[x][y]) < 0) for x in v]
            small = tuple(full[x] & fmask for x in f)
            projected.add(small)
            wt = Fraction(sum(sign(c, z) * corr[z] for z in u), len(u)**2)
            assert wt >= 0
            before += wt / len(set(full))
            after += wt / len(set(small))
            if any(row and not row & fmask for row in full):
                inc += wt / len(set(full))
        assert direct(v) == before and direct(f) == after >= before + inc
        count += 1
        kernels += len(projected) < len(u)
        directions += len(projected) * len(ds)
        strict += after > before + inc
    print("semilla 8101228, autocorrelación", count, kernels, directions, strict)
    return (f"restriction instances={count} nontrivial kernels={kernels}"
            f" restricted Fourier energies={directions} strict improvements={strict}")


def binary_cost():
    # eta = 1/1024 y b = 1/64. Para cada p se usa la menor codimensión s
    # con p > 2^(-eta*s). Así se cubren también todas las s mayores.
    tests = 0
    for n in list(range(1, 65)) + [128, 256, 257]:
        for k in range(1, n + 1):
            s = (n**1024 // k**1024).bit_length()
            assert k**1024 << (s-1) <= n**1024 < k**1024 << s
            assert n**(64*n) <= (k**k * (n-k)**(n-k))**64 << (s*k)
            tests += 1
    print("costes de la tercera operación", tests)


def coordinate_moments():
    # Añadir un signo por paso, sin usar la ley binomial del total.
    raw = [1] + [0] * 6
    expected = []
    for n in range(1, 257):
        raw = [sum(comb(i, j) * raw[i-j] for j in range(0, i+1, 2)) for i in range(7)]
        fourth, sixth = Fraction(raw[4], n**2), Fraction(raw[6], n**3)
        assert fourth == 3 - Fraction(2, n)
        assert sixth == 15 - Fraction(30, n) + Fraction(16, n*n)
        assert raw[2] == n
        square = Fraction(raw[4] - 2*n*raw[2] + n*n, n*n)
        assert square == Fraction(2*(n-1), n)
        if n in (1, 2, 4, 8, 16, 64, 256):
            expected.append(f"{n} {fourth} {sixth} {square}")
    print("momentos de signos y norma de la componente de rango cuatro, 1 a 256")
    return expected


def wick():
    # Tres listas distintas con signos. Cada columna de una lista representa
    # un plano. L puede ser el subespacio par de los planos coordenados.
    weights = {"a": (1, 2, -1), "b": (2, -1, 1), "c": (1, -2, 1)}

    @cache
    def values(n, group):
        # Coeficientes de la estrella por asignaciones inyectivas.
        coeff = {0: 1}
        for letter in group:
            new = Counter()
            for mask, coefficient in coeff.items():
                for j, v in enumerate(n * weights[letter]):
                    if not (mask >> j) & 1:
                        new[mask | (1 << j)] += v * coefficient
            coeff = new
        assert all(m.bit_count() == len(group) for m in coeff)
        out = [coeff.get(i, 0) for i in range(1 << (3*n))]
        # Todas las evaluaciones Fourier mediante sumas y diferencias.
        gap = 1
        while gap < len(out):
            for i in range(0, len(out), 2*gap):
                for j in range(i, i + gap):
                    out[j], out[j+gap] = out[j]+out[j+gap], out[j]-out[j+gap]
            gap *= 2
        assert sum(x*x for x in out) == len(out) * sum(v*v for v in coeff.values())
        return out

    @cache
    def gaussian(blocks):
        if not blocks:
            return 1
        first, rest = blocks[0], blocks[1:]
        return sum(sum(x*y for x, y in zip(weights[first[1]], weights[other[1]]))
                   * gaussian(rest[:j] + rest[j+1:])
                   for j, other in enumerate(rest) if other[0] != first[0])

    cases = ("a a", "a b", "aa aa", "ab bc", "ab ac bc", "abc abc", "aa bb cc",
             "aa bc a c", "abc a ab bc", "aa bc ac cc", "aaaa bb cc", "aaaa a b",
             "aaa bb aab", "a a b b c c b a", "a ab bb", "aabb aabb")
    leading = []
    for case in cases:
        groups = case.split()
        slots = tuple((j, letter) for j, group in enumerate(groups) for letter in group)
        d = len(slots) // 2
        moments = []
        for n in range(d + 2):
            raw = sum(map(prod, zip(*(values(n, g) for g in groups))))
            assert raw % (1 << (3*n)) == 0
            moments.append(raw >> (3*n))
        # Si hay 2d factores, los momentos sin normalizar son polinomios
        # de grado <= d. Extraer el coeficiente de n^d por diferencias.
        for _ in range(d):
            moments = [y-x for x, y in zip(moments, moments[1:])]
        leading.append(gaussian(slots))
        assert moments == [factorial(d) * leading[-1]] * 2
    print("productos de Wick, coeficientes dominantes", leading)


def groups():
    def compose(p, q):
        return tuple(p[j] for j in q)

    square = [p for p in permutations(range(4))
              if all((p[x]-p[x-1]) % 2 for x in range(4))]
    assert len(square) == 8
    # Dos cuadrados independientes sobre el producto y sólo el primero
    # sobre una copia separada. Hay estabilizadores centrales distintos.
    double = [tuple(4*p[i] + q[j] for i, j in product(range(4), repeat=2))
              + tuple(16 + p[i] for i in range(4)) for p, q in product(square, repeat=2)]
    for g in (square, double):
        x, idx = range(len(g[0])), range(len(g))
        inv = [tuple(p.index(y) for y in x) for p in g]
        mult = [[g.index(compose(p, q)) for q in g] for p in g]
        comm = [[g.index(compose(compose(inv[i], inv[j]), g[mult[i][j]]))
                 for j in idx] for i in idx]
        center = {i for i in idx if all(mult[i][j] == mult[j][i] for j in idx)}
        derived = set().union(*map(set, comm))
        assert {mult[i][i] for i in idx} | derived <= center
        assert all(mult[i][j] in derived for i in derived for j in derived)
        for i, j, k in product(idx, repeat=3):
            assert comm[mult[i][j]][k] == mult[comm[i][k]][comm[j][k]]
            assert comm[i][mult[j][k]] == mult[comm[i][j]][comm[i][k]]
        orbits = {frozenset(g[i][t] for i in derived) for t in x}
        for orb in orbits:
            reps = {g[j][min(orb)]: j for j in derived}
            for i in derived:
                for t in orb:
                    assert g[i][t] == g[mult[i][reps[t]]][min(orb)]
        for i, j in product(idx, repeat=2):
            c = g[comm[i][j]]
            for s, t in product(x, repeat=2):
                assert (g[i][t] == g[j][s]) == (inv[i][s] == c[inv[j][t]])
        print("grupo", len(g), "centro", len(center), "órbitas del derivado",
              sorted(map(len, orbits)), "pares de marcas", len(g)**2 * len(x)**2)
        if g is square:
            count = ok = 0
            for i, j, a, b in product(idx, idx, range(16), range(16)):
                direct = {g[i][t] for t in x if b >> t & 1}.isdisjoint(
                    g[j][t] for t in x if a >> t & 1)
                e = {inv[i][t] for t in x if a >> t & 1}
                f = {inv[j][t] for t in x if b >> t & 1}
                assert direct == e.isdisjoint(g[comm[i][j]][t] for t in f)
                count += 1
                ok += direct
            assert count == 16384 and ok == 64 * 3**4
            print("cuadrado, pares con dominios", count, "admisibles", ok)


def graph_codes():
    pairs = list(combinations(range(4), 2))
    vertices = range(16)
    cliques = [sum(1 << j for j, (s, t) in enumerate(pairs) if (x >> s) & (x >> t) & 1)
               for x in vertices]
    tests = clashes = 0
    for i, j in product(vertices, repeat=2):
        shift = sum(1 << k for k, (s, t) in enumerate(pairs)
                    if ((i >> s & j >> t) ^ (i >> t & j >> s)) & 1)
        for a, b in product(range(64), repeat=2):
            direct = i != j and a ^ b == shift
            diff = (a ^ cliques[i]) ^ (b ^ cliques[j])
            assert direct == (i ^ j != 0 and diff == cliques[i^j])
            tests += 1
            clashes += direct
    assert clashes == 1024 * 15
    print("códigos de grafos, pares", tests, "diferencias prohibidas", clashes)


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    for n in (4, 5, 6):
        exterior(n)
    shifts()
    edge_information()
    residual()
    phase()
    restrictions()
    first = sampled_instances()
    binary_cost()
    expected = coordinate_moments()
    wick()
    groups()
    graph_codes()
    root = Path(__file__).resolve().parents[1]
    result = subprocess.check_output([sys.executable, "-B", "experiments/bilinear_crossings.py"],
                                     cwd=root)
    assert result == (root / "outputs/bilinear-crossings.txt").read_bytes()
    assert result.decode().splitlines()[0] == first
    assert result.decode().splitlines()[3:10] == expected
    print("salida original reproducida byte a byte")


if __name__ == "__main__":
    main()
