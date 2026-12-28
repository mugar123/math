"""Comprobaciones independientes de las tres notas para cinco letras.

Desde la raíz del proyecto: python3 -B review/five-check.py
Sólo enteros. Las fases se representan por listas de coeficientes o exponentes.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod


def gauge():
    """Se recorren las tres permutaciones sin exigir que la fila base sea 1."""
    group = list(permutations(range(5)))
    ind = {g: i for i, g in enumerate(group)}
    mult = [[ind[tuple(g[j] for j in h)] for h in group] for g in group]
    inv = [row.index(0) for row in mult]
    even = {ind[g] for g in group if sum(i > j for i, j in combinations(g, 2)) % 2 == 0}
    count = Counter()
    changed = 0
    for o, i, j in product(range(120), repeat=3):
        x, y = mult[inv[o]][i], mult[inv[o]][j]
        old = mult[inv[i]][j]
        new = mult[inv[y]][mult[old][x]]
        assert mult[j][x] == mult[i][mult[y][new]]
        assert new in even
        count[new] += 1
        changed += new != old
    assert set(count) == even
    print("S5 triples, even image size, changed transition:", sum(count.values()), len(count), changed)


# F4 = F2[w]/(w²+w+1), representada por 0,1,w,w+1.
def fourth(a, b):
    return 0 if not a or not b else 1 + (a + b - 2) % 3


def add(x, y, q):
    return x ^ y if q == 4 else (x + y) % q


def scalar(x, j, q):
    return fourth(1 + j % 3, x) if q == 4 else (-1 if j % 2 else 1) * x % q


def affine(qs):
    """Tabla, núcleo de traslaciones y todos los subgrupos, sin bibliotecas de grupos."""
    order = 3 if qs[0] == 4 else 2
    X = list(product(*(range(q) for q in qs)))
    G = list(product(X, range(order)))
    ind = {g: i for i, g in enumerate(G)}

    def act(g, x):
        v, j = G[g]
        return tuple(add(a, scalar(b, j, q), q) for a, b, q in zip(v, x, qs))

    ids = range(len(G))
    mul = [[ind[act(g, x), (G[g][1] + j) % order] for x, j in G] for g in ids]
    inv = [row.index(0) for row in mul]
    subgroups = {frozenset([0])}
    todo = list(subgroups)
    while todo:
        H = todo.pop()
        visited = set(H)
        for g in ids:
            if g in visited:
                continue
            visited.update(mul[g][h] for h in H)
            # Cualquier miembro de gH junto con H genera el mismo subgrupo.
            B = set(H)
            new = [g]
            while new:
                h = new.pop()
                if h in B:
                    continue
                B.add(h)
                new.extend(mul[h][t] for t in (H | {g}) if mul[h][t] not in B)
            A = frozenset(B)
            if A not in subgroups:
                subgroups.add(A)
                todo.append(A)
    onto = 0
    for H in subgroups:
        assert all(mul[a][b] in H for a in H for b in H)
        normal = {G[h][0] for h in H if G[h][1] == 0}
        if len(normal) == len(H):
            continue
        onto += 1
        g = next(h for h in H if G[h][1] == 1)
        fixed = [x for x in X if act(g, x) == x]
        assert len(fixed) == 1
        v = ind[fixed[0], 0]
        after = {G[mul[inv[v]][mul[h][v]]] for h in H}
        assert after == set(product(normal, range(order)))
        # Un complemento estable de N se busca entre las coordenadas originales.
        for mask in range(1 << len(qs)):
            comp = {x for x in X if all(not a or mask >> i & 1 for i, a in enumerate(x))}
            if len(comp) * len(normal) == len(X) and len(comp & normal) == 1:
                break
        else:
            raise AssertionError((qs, normal))
        for x in comp - {X[0]}:
            orbit = {act(ind[X[0], i], x) for i in range(order)}
            assert orbit <= comp and len(orbit) == order
    fibres = 0
    for a in ids:
        if not G[a][1]:
            continue
        comm = [G[mul[inv[mul[b][a]]][mul[a][b]]] for b in ids]
        assert all(j == 0 for x, j in comm)
        for t, q in enumerate(qs):
            for exponent in ([1, 2] if q == 4 else [1]):
                classes = {}
                for b, (x, j) in enumerate(comm):
                    key = x[t] if exponent == 1 else fourth(x[t], x[t])
                    classes.setdefault(key, set()).add(b)
                # La fibra sobre cero es el centralizador en el cociente, levantado.
                C = classes[0]
                assert len(classes) == q and frozenset(C) in subgroups and len(C) < len(G)
                for A in classes.values():
                    b = min(A)
                    assert A == {mul[c][b] for c in C}
                    assert frozenset(mul[inv[b]][x] for x in A) in subgroups
                    fibres += 1
    print("affine", qs, "order, subgroups, onto, projected commutator fibres:",
          len(G), len(subgroups), onto, fibres)


def rref_subspaces(p, d):
    """Todas las bases reducidas, exactamente una por subespacio."""
    for rank in range(d + 1):
        for piv in combinations(range(d), rank):
            free = [(i, j) for i, a in enumerate(piv) for j in range(a + 1, d) if j not in piv]
            for vals in product(range(p), repeat=len(free)):
                rows = [[int(a == j) for j in range(d)] for a in piv]
                for (i, j), val in zip(free, vals):
                    rows[i][j] = val
                yield rows, piv


def span(rows, p, d):
    S = {(0,) * d}
    for row in rows:
        S = {tuple((x[i] + a * row[i]) % p for i in range(d)) for x in S for a in range(p)}
    return S


def ternary_forms():
    """Todas las formas alternantes sobre F3^4, sin suponer descomposición previa."""
    pairs = list(combinations(range(4), 2))
    lines = [tuple(rows[0]) for rows, piv in rref_subspaces(3, 4) if len(piv) == 1]
    tests = []
    for v in lines:
        # Proyección al cociente por v, evaluando en una base de su anulador.
        a = v.index(1)
        basis = []
        for i in range(4):
            if i != a:
                w = [0]*4
                w[i], w[a] = 1, -v[i] % 3
                basis.append(w)
        tests.append([[x[i]*y[j]-x[j]*y[i] for i, j in pairs]
                      for x, y in combinations(basis, 2)])
    rank, planes = {}, {}
    drops = 0
    for c in product(range(3), repeat=6):
        M = [[0]*4 for _ in range(4)]
        for (i, j), val in zip(pairs, c):
            M[i][j], M[j][i] = val, -val % 3
        # Construir el espacio de filas por extensión de una base.
        U = {(0,)*4}
        r = 0
        for row in M:
            if tuple(row) not in U:
                r += 1
                U = {tuple((x+a*y) % 3 for x, y in zip(v, row)) for v in U for a in range(3)}
        rank[c] = r
        if r == 2:
            planes[c] = U
        for v, coords in zip(lines, tests):
            # Una forma alternante no nula en dimensión tres tiene rango dos.
            after = 2*int(any(sum(a*b for a, b in zip(row, c)) % 3 for row in coords))
            assert r-after == 2*int(v in U)
            drops += r != after
    count = Counter()
    for a, b in product(planes, repeat=2):
        c = tuple((x+y) % 3 for x, y in zip(a, b))
        assert (rank[c] == 4) == (len(planes[a] & planes[b]) == 1)
        if rank[c] == 4:
            count[c] += 1
    assert set(count.values()) == {90}
    assert len(count) == sum(r == 4 for r in rank.values())
    print("ternary forms, line tests, drops, full rank forms, direct sums per form:",
          len(rank), len(lines)*len(rank), drops, len(count), min(count.values()))


def stabilizers(q):
    """Busca un subespacio no coordenado con estabilizador sin pruebas forzadas."""
    p, e, ell = (2, 2, 3) if q == 4 else (q, 1, 2)

    def words(z):
        return tuple(z[i] + (2 * z[i + 1] if e == 2 else 0) for i in range(0, 3*e, e))

    A = list(product(range(ell), repeat=3))
    simple = unary = paired = inverse_only = 0
    for rows, piv in rref_subspaces(p, 3*e):
        W = {words(x) for x in span(rows, p, 3*e)}
        basis = [words(x) for x in rows]
        S = [a for a in A if all(tuple(scalar(x, j, q) for x, j in zip(z, a)) in W for z in basis)]
        if len(S) == len(A):
            projections = [set(x[t] for x in W) for t in range(3)]
            assert W == set(product(*projections))
            assert all(len(R) in (1, q) for R in projections)
            simple += 1
        elif any(all(a[t] == 0 for a in S) for t in range(3)):
            unary += 1
        else:
            links = {b for i, j in combinations(range(3), 2) for b in range(1, ell)
                     if all((a[i] - b * a[j]) % ell == 0 for a in S)}
            assert links
            paired += 1
            inverse_only += 1 not in links
    assert simple == 8
    print("stabilizers F%d^3, coordinate, unary, pair, inverse only:" % q,
          simple, unary, paired, inverse_only)


def energies():
    """Fusión con una órbita de tamaño dos y con traslaciones en dos primos."""
    J = 3 * 4**2 + 1
    old = 7 * J                         # t=1, d=1, M=2
    scale = 1 << (2 * old)

    def weight(data, h, k):
        # Descomposición ortogonal por filas y columnas. Se devuelve la energía
        # multiplicada por scale y por el cuadrado del número de estados.
        n, m = len(data), len(data[0])
        total = sum(map(sum, data))
        mean = total**2
        row = n * sum(sum(x)**2 for x in data) - mean
        col = m * sum(sum(x)**2 for x in zip(*data)) - mean
        both = n*m*total - mean - row - col
        assert min(row, col, both) >= 0
        return mean*scale + row*(scale >> h) + col*(scale >> k) + both*(scale >> (h+k))

    trials = bad_branch = 0
    for bits in range(1 << 9):
        f = [[bits >> (3*i+j) & 1 for j in range(3)] for i in range(3)]
        before = weight(f, old, old)
        const = bits.bit_count()**2 * scale
        for a, c in product((1, 2), range(3)):
            # Traslaciones (v,av), escalar común; la diferencia y-ax-c
            # cambia de signo. La órbita {1,2} introduce un carácter de rango 2.
            rows = [[f[x][(a*x+c+d) % 3] for d in range(3)] for x in range(3)]
            fixed = weight([r[:1] for r in rows], 2*J, 0)
            pair = weight([r[1:] for r in rows], 2*J, 2)
            # 81 * ((1/3)fixed/9 + (2/3)pair/36)
            assert 6*fixed + 3*pair >= 2*(2*before - const)
            bad_branch += 9*fixed < before or 9*pair < 4*before
            trials += 1
    print("F3 x F3, weighted mergers, some branch decreases:", trials, bad_branch)
    for bits in range(1 << 15):
        f = [[bits >> (5*i+j) & 1 for j in range(5)] for i in range(3)]
        before = weight(f, old, old)
        total = bits.bit_count()
        const = total**2 * scale
        after = const + (15*total - total**2) * (scale >> (3*J))
        assert after >= 2*before - const
    print("F3 x F5, weighted mergers:", 1 << 15)


def exterior(p, blocks):
    """Primer plano antiguo, los demás nuevos. E puede mezclar todos los planos."""
    d = 2*blocks
    count = mixed = probes = 0
    for basis, piv in rref_subspaces(p, d):
        count += 1
        E = span(basis, p, d)
        F = []
        for j in range(d):
            if j in piv:
                continue
            row = [int(i == j) for i in range(d)]
            for i, a in enumerate(piv):
                row[a] = -basis[i][j] % p
            F.append(row)
        # Las evaluaciones de los generadores de la imagen de (10) en F=E^perp.
        evals = [[(x[i]*y[i+1] - y[i]*x[i+1]) % p for i in range(0, d, 2)]
                 for x, y in combinations(F, 2)]
        # Un vector de E se codifica por el conjunto de planos en que vive.
        hits = {sum(1 << i for i in range(blocks) if any(x[2*i:2*i+2])) for x in E} - {0}
        detect = 0
        for mask in sorted(hits):
            if mask & 1 == 0 and not mask & detect:
                detect |= mask & -mask
        assert detect.bit_count() <= len(piv)
        used = kernel = 0
        cancellation = False
        for coeff in product(range(p), repeat=blocks):
            probes += 1
            support = sum(1 << i for i, x in enumerate(coeff) if x)
            if any(not (mask & ~support) for mask in hits):
                assert (support & 1 and any(x & 1 for x in hits)) or (support & detect)
            if all(sum(a*b for a, b in zip(row, coeff)) % p == 0 for row in evals):
                assert support.bit_count() <= len(piv)
                kernel += 1
                used |= support & ~1
                if any(a*b for row in evals for a, b in zip(row, coeff)):
                    cancellation = True
        assert used.bit_count() <= 2 * len(piv)
        assert kernel <= p ** (int(1 in hits) + used.bit_count())
        mixed += cancellation
    print("exterior F%d^%d, subspaces, cancellations, probes:" % (p, d), count, mixed, probes)


def partitions(n, block=()):
    if len(block) == n:
        yield block
    else:
        for k in range(2 + max(block, default=-1)):
            yield from partitions(n, block + (k,))


def labels(q, d, cap):
    """Todas las igualdades de dos funciones, incluyendo codominios de más de dos valores."""
    rows = list(product(range(q), repeat=d))
    full = (1 << len(rows)) - 1
    unary, tests = [], {}
    for i in range(d):
        masks = {sum(1 << t for t, x in enumerate(rows) if bits >> x[i] & 1)
                 for bits in range(1, (1 << q) - 1)}
        unary.append(masks)
        tests[1 << i] = masks
    for i, j in combinations(range(d), 2):
        tests[(1 << i) | (1 << j)] = {
            sum(1 << t for t, x in enumerate(rows) if f[x[i]] == f[q + x[j]])
            for f in partitions(2*q)} - {0, full}

    def lists(axes, used):
        if not axes:
            yield used
            return
        low = axes & -axes
        yield from lists(axes ^ low, used)
        for coords, bits in tests.items():
            if coords & low and coords & axes == coords:
                for bit in bits:
                    yield from lists(axes ^ coords, used + (bit,))

    choices = list(lists((1 << d)-1, ()))[1:]
    @lru_cache(None)
    def families(A):
        return Counter(bit for masks in unary for bit in {b & A for b in masks} - {0, A})

    checked = rule4 = rule5 = 0
    for A in range(1, full+1):
        if A.bit_count() > cap and A != full:
            continue
        bits = families(A)
        checked += 1
        mx = max(bits.values(), default=0)
        for B, copies in bits.items():
            assert bits.total() - families(B).total() >= copies
            assert bits.total() - families(A ^ B).total() >= copies
            rule4 += 1
        for ls in choices:
            B = A
            for test in ls:
                B &= test
                if not B or test & A == A:
                    break
            else:
                # Incluso la cota más fuerte con la multiplicidad máxima real.
                assert 2*mx*(len(bits) - len(families(B))) >= len(ls)
                rule5 += 1
    print("labels", (q, d), "supports, incidence checks, proper lists:", checked, rule4, rule5)


def anchors():
    """Todas las coberturas minimales de dos etiquetas cuaternarias y tablas en C3."""
    pairs = list(product(range(4), repeat=2))
    sets = []
    for m in range(4, 7):
        for chosen in combinations(range(16), m):
            x, y = map(Counter, zip(*(pairs[i] for i in chosen)))
            if len(x) == len(y) == 4 and all(x[i] == 1 or y[j] == 1 for i, j in map(pairs.__getitem__, chosen)):
                sets.append(chosen)
    tables = []
    for a in product(range(3), repeat=3):
        if any(a):
            h = [[0]*4 for _ in range(4)]
            for (i, j), val in zip(combinations(range(1, 4), 2), a):
                h[i][j], h[j][i] = val, -val % 3
            tables.append(h)
    cases = linked = no_base = 0
    for f, g in product(tables, repeat=2):
        # La lista de g incluye también cada inversa. Una igualdad de cocientes
        # sucesivos pide diferencia constante en las anclas para cada columna.
        dif = [[(f[x][u] - g[y][v]) % 3 for u, v in pairs] for x, y in pairs]
        agree = [[sum(1 << j for j in range(16) if a[j] == b[j]) for b in dif] for a in dif]
        for A in sets:
            cases += 1
            feasible = 65535
            for i in A[1:]:
                feasible &= agree[A[0]][i]
            if not (feasible & 1 and all(feasible >> i & 1 for i in A)):
                continue
            # Toda lista posible de filas está contenida en esta máxima.
            rows = [i for i in range(16) if feasible >> i & 1]
            assert all(dif[i][j] == 0 for i in rows for j in rows)
            linked += 1
            no_base += 0 not in A
    print("C3 anchor covers, cases, links, links without base anchor:",
          len(sets), cases, linked, no_base)


def cyclotomic(a):
    """Resto módulo Phi_30 = X^8+X^7-X^5-X^4-X^3+X+1."""
    x = a.copy()
    for i in reversed(range(8, len(x))):
        for j in (0, 1, 7):
            x[i-8+j] -= x[i]
        for j in (3, 4, 5):
            x[i-8+j] += x[i]
    return tuple(x[:8])


def operator():
    """Un núcleo de fases mixtas con un factor afín no conmutativo."""
    # Z/30 = F2 x F3 x F5. Hay dos entradas de base y una de salida.
    inputs = [(0, 0), (1, 0), (2, 1), (4, 8), (17, 7), (9, 28), (21, 2), (1, 0)]
    labs = [0, 1, 2, 3, 1, 2, 3, 3]
    w = [1, 5, 2, 8, 3, 7, 4, 2]
    I = range(len(w))
    B = [[(a*d - b*c) % 30 for c, d in inputs] for a, b in inputs]

    def inverse(g):
        v, k = g
        return scalar(v, -k, 4), -k % 3

    def active(x, y):
        if x > y:
            return inverse(active(y, x))
        return {(1, 2): (1, 0), (1, 3): (0, 1), (2, 3): (2, 2)}.get((x, y), (0, 0))

    R = [[active(x, y) for y in labs] for x in labs]
    states = list(product(range(30), range(4)))
    f = [{(x, y): int((x*x+3*x*y+11*i*x+17*y+i*i) % 19 < 4) for x, y in states} for i in I]
    h = []
    for i in I:
        row = Counter()
        for j in I:
            v, k = R[i][j]
            for x, y in states:
                row[x, y] += w[j] * f[j][(x+B[i][j]) % 30, v ^ scalar(y, k, 4)]
        h.append(row)

    def tr(a, b):
        return 15*int(fourth(a, b) >= 2)

    def ft(row, c, u):
        z = [0]*30
        for (x, y), val in row.items():
            z[(-c*x+tr(u, y)) % 30] += val
        return z

    F = [{(c, u): ft(row, c, u) for c, u in states} for row in f]
    wrong_sign = wrong_active = 0
    for i in I:
        for c, u in states:
            direct = ft(h[i], c, u)
            for kcase in range(3):
                result = [0]*30
                for j in I:
                    v, k = inverse(R[i][j]) if kcase == 2 else R[i][j]
                    a = scalar(u, -k, 4)
                    offset = (1-2*(kcase == 1))*c*B[i][j] + tr(a, v)
                    for l, val in enumerate(F[j][c, a]):
                        result[(l+offset) % 30] += w[j]*val
                if kcase == 0:
                    assert direct == result
                elif cyclotomic(direct) != cyclotomic(result):
                    wrong_sign += kcase == 1
                    wrong_active += kcase == 2
    assert min(wrong_sign, wrong_active) > 0
    print("mixed operator, coefficients, errors with opposite phase, inverse affine:",
          len(w)*len(states), wrong_sign, wrong_active)

    # Traza de K^4 frente a la expresión en diferencias para cada carácter.
    failures = 0
    for c in range(30):
        cycle, spectrum, plus = [[0]*30 for _ in range(3)]
        for i, j, k, l in product(I, repeat=4):
            a, b = inputs[i]
            x, y = inputs[k]
            r, s = inputs[j]
            u, v = inputs[l]
            wt = w[i]*w[j]*w[k]*w[l]
            cycle[c*(B[i][j] + B[j][k] + B[k][l] + B[l][i]) % 30] += wt
            spectrum[c*((a-x)*(s-v) - (b-y)*(r-u)) % 30] += wt
            plus[c*((a+x)*(s-v) - (b+y)*(r-u)) % 30] += wt
        assert spectrum == cycle
        failures += cyclotomic(plus) != cyclotomic(cycle)
    print("trace tests, errors with sums:", 30, failures)


def moments():
    # Un plano por primo en cada bloque. Las frecuencias A,B,C son de rango
    # cuatro, suman cero y cada pareja comparte exactamente un plano.
    # Un término (u,j) codifica la frecuencia u mod 30 con coeficiente i^j.
    terms = [(15+10, 1), (6-10, 0), (15-6, 1)]
    terms += [(-u, -j) for u, j in terms]
    assert all(sum(u % p != 0 for p in (2, 3, 5)) == 2 for u, j in terms)
    d = Counter({(0, 0): 1})
    local = [1]
    for _ in range(6):
        t = Counter()
        for (u, a), val in d.items():
            for v, b in terms:
                t[(u+v) % 30, (a+b) % 4] += val
        d = t
        assert d[0, 1] == d[0, 3]
        local.append(d[0, 0] - d[0, 2])
    assert local[1] == 0 and local[2] == 6 and local[3] != 0
    wrong = sum((-1)**(a % 2) for _, a in terms)
    assert wrong != local[2]
    print("mixed local moments 1..6, wrong pairing:", *local[1:], wrong)
    sums = [[1] + [0]*6]
    for k in range(1, 9):
        sums.append([sum(comb(m, j)*local[j]*sums[-1][m-j] for j in range(m+1)) for m in range(7)])
        # Cuadrado de la suma de k copias menos su varianza y su producto estrella.
        # El producto estrella retiene exactamente los pares de bloques distintos.
        coeff = Counter()
        for (a, (u, j)), (b, (v, t)) in product(product(range(k), terms), repeat=2):
            if a == b:
                coeff[a if (u+v) % 30 else -1, (u+v) % 30, (j+t) % 4] += 1
        coeff[-1, 0, 0] -= local[2]*k
        error = sum((coeff[a, u, 0]-coeff[a, u, 2])**2 + (coeff[a, u, 1]-coeff[a, u, 3])**2
                    for a, u in {(a, u) for a, u, j in coeff})
        assert error == (local[4] - local[2]**2)*k
        assert sums[k][3] == k*local[3]
    # Diferencias finitas de los momentos de las sumas sin normalizar.
    leading = []
    for m in (2, 4, 6):
        dif = [x[m] for x in sums]
        for _ in range(m//2):
            dif = [b-a for a, b in zip(dif, dif[1:])]
        fac = prod(range(1, m//2+1))
        target = prod(range(1, m, 2)) * local[2]**(m//2)
        assert set(dif) == {fac*target}
        leading.append(target)
    print("leading even coefficients, k times normalized squared Wick error:",
          *leading, local[4] - local[2]**2)


if __name__ == "__main__":
    gauge()
    ternary_forms()
    for qs in ((3, 3), (3, 5), (4, 4)):
        affine(qs)
    for q in (3, 4, 5):
        stabilizers(q)
    energies()
    for args in ((2, 3), (3, 2), (5, 2)):
        exterior(*args)
    for args in ((2, 3, 8), (3, 2, 9), (2, 4, 4)):
        labels(*args)
    anchors()
    operator()
    moments()
