"""Controles independientes de las cuatro notas de intercambios, sin aleatoriedad.

Desde la raíz del proyecto, ejecutar python3 -B review/two-swaps-check.py
Requiere Python >= 3.10 con aserciones habilitadas. Solo biblioteca estándar.
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import lcm, prod


def parity(p):
    return (-1)**sum(a > b for a, b in combinations(p, 2))


def det(rows):
    return sum(parity(p)*prod(rows[i][j] for i, j in enumerate(p))
               for p in permutations(range(len(rows))))


def check_finiteness():
    # Cada suma de z^q-z desaparece en F_q. Su derivada es -1.
    slope = (-1, 1, -1, 1)
    jac = [slope] + [[slope[j] - (j == i) for j in range(4)] for i in range(3)]
    assert abs(det(jac)) == 1
    for q in (3, 5, 7, 11, 17):
        fibres = Counter()
        start = (0, 1, 2, 0)
        for word in product(range(q), repeat=4):
            a, b, c, d = start
            for z in word:
                a, b, c, d = (z-b) % q, (z-a) % q, (z-d) % q, (z-c) % q
            t = sum(u*v for u, v in zip(slope, word))
            shifts = [0] + [pow(z, q, q)-z for z in word[:3]]
            assert tuple((s+t+h) % q for s, h in zip(start, shifts)) == (a, b, c, d)
            fibres[a, b, c, d] += 1
        assert len(fibres) == q and set(fibres.values()) == {q**3}
        print(f"Finitud q={q}: {len(fibres)} destinos por origen, {q**3} caminos por destino")


def integer_certificate():
    # Diferencias centradas exactas. Cada variable tiene grado a lo sumo tres.
    starts = (-2, -1, -1, 0)
    word = (0, -1, 0, 1)

    def evaluate(i, j, delta):
        a, b = starts[i], 1
        for k, z in enumerate(word):
            z += delta*(k == j)
            if (i+k) % 2:
                a, b = b - z*z*(a-z*b), a-z*b
            else:
                a, b = b + z*(a+z*z*b), a+z*z*b
        return a, b

    rows = []
    for i in range(4):
        a, b = evaluate(i, 0, 0)
        row = []
        for j in range(4):
            value = 0
            for h, weight in ((-2, 1), (-1, -8), (1, 8), (2, -1)):
                x, y = evaluate(i, j, h)
                value += weight*(b*x-a*y)
            assert value % 12 == 0
            row.append(value//12)
        rows.append(row)
    assert rows == [[-4, 6, -1, 1], [-1, 2, 0, -1], [-1, 1, -1, -1], [-1, 1, -1, -2]]
    assert det(rows) == -1
    print("Jacobiano por interpolación:", rows, "det =", det(rows))


def polymul(p, f, u, v):
    """Producto en F_p[t] módulo t^d + sum_j f[j]t^j, en base de potencias."""
    n = len(f)
    c = [0]*(2*n-1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            c[i+j] += x*y
    for a in range(n-2, -1, -1):
        for j, coeff in enumerate(f):
            c[a+j] -= c[a+n]*coeff
    return tuple(x % p for x in c[:n])


class Field:
    def __init__(self, p, f=(0,)):
        n, q = len(f), p**len(f)
        self.p, self.q = p, q
        self.el = range(q)
        coords = [tuple(x//p**j % p for j in range(n)) for x in self.el]
        encode = dict(zip(coords, self.el))
        self.add = [[encode[tuple((a+b) % p for a, b in zip(x, y))]
                     for y in coords] for x in coords]
        self.mul = [[encode[polymul(p, f, x, y)] for y in coords] for x in coords]
        assert all(len(set(row)) == q for row in self.mul[1:])
        self.neg = [row.index(0) for row in self.add]
        self.inv = [None] + [row.index(1) for row in self.mul[1:]]
        self.sq = [self.mul[a][a] for a in self.el]


def retained(F):
    plus, times, sq, inv, neg = F.add, F.mul, F.sq, F.inv, F.neg
    q, el = F.q, F.el
    maps = [{} for _ in el]
    board = {}
    seen = defaultdict(list)
    for x, z in product(el, repeat=2):
        a = plus[x][sq[z]]
        if a == 0:
            continue
        y = plus[z][inv[a]]
        seen[x, y].append(z)
        roots = [w for w in el if times[a][plus[x][sq[w]]] == plus[z][w]]
        if F.p == 2:
            b = times[a][sq[a]]
            trace = 0
            for _ in range(q.bit_length()-1):
                trace = plus[trace][b]
                b = sq[b]
            assert trace in (0, 1) and (trace == 1) == (not roots)
        else:
            c = times[2][times[a][z]]
            discr = plus[sq[plus[c][1]]][neg[times[sq[2]][times[a][sq[a]]]]]
            assert (discr in sq) == bool(roots)
        if not roots:
            assert (x, y) not in board and y not in maps[z].values()
            maps[z][x], board[x, y] = y, z
    assert all(seen[cell] == [z] for cell, z in board.items())
    size = len(board)
    if F.p == 2:
        # S^2 = q(1 + gcd(3,q-1) * (-1)^n), q=2^n.
        assert size % q == 0
        assert (q-2*(size//q))**2 == (0 if q.bit_length() % 2 == 0 else 4*q)
    else:
        assert size == q*(q-1)//2
    return maps


def invertible(F, rows):
    plus, times, neg, inv = F.add, F.mul, F.neg, F.inv
    a = [list(row) for row in rows]
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if a[i][j]), None)
        if pivot is None:
            return False
        a[j], a[pivot] = a[pivot], a[j]
        for i in range(j+1, len(rows)):
            factor = neg[times[a[i][j]][inv[a[j][j]]]]
            for k in range(j+1, len(rows)):
                a[i][k] = plus[a[i][k]][times[factor][a[j][k]]]
    return True


def rational_paths(F, maps):
    # Derivadas afines por regla de la cadena, sin coordenadas homogéneas.
    q, el = F.q, F.el
    plus, times, neg, sq, inv = F.add, F.mul, F.neg, F.sq, F.inv
    inverse = [{v: u for u, v in m.items()} for m in maps]

    def tracks(is_column, word):
        result = []
        for start in el:
            t, g = start, []
            for j, z in enumerate(word):
                twice = plus[z][z]
                if (is_column+j) % 2:
                    if t not in inverse[z]:
                        break
                    dt = neg[sq[inv[plus[t][neg[z]]]]]
                    dz = plus[neg[dt]][neg[twice]]
                    t = inverse[z][t]
                else:
                    if t not in maps[z]:
                        break
                    dt = neg[sq[inv[plus[t][sq[z]]]]]
                    dz = plus[1][times[twice][dt]]
                    t = maps[z][t]
                g = [times[dt][a] for a in g] + [dz]
            else:
                result.append((start, t, g))
        return result

    # Filas iguales o columnas iguales son siempre singulares. En las demás
    # basta ordenar cada eje. Cada fibra representa cuatro fibras ordenadas.
    fibres = defaultdict(lambda: [0, 0])
    count = 0
    for word in product(el, repeat=4):
        X, Y = (tracks(i, word) for i in (0, 1))
        count += (len(X)*len(Y))**2
        for (u, v), (w, t) in product(combinations(X, 2), combinations(Y, 2)):
            cs = (u, w, v, t)
            key = tuple(r[:2] for r in cs)
            regular = invertible(F, [r[2] for r in cs])
            fibres[key][regular] += 1
    good = 4*sum(b for a, b in fibres.values())
    carried = 4*sum(b for a, b in fibres.values() if a)
    max_size = max((b for a, b in fibres.values()), default=0)
    assert max_size <= 12**4 and carried <= good <= count
    print(f"Caminos q={q}: total={count}, singulares={count-good}, "
          f"regulares con algún singular={carried}, máximo de regulares={max_size}")


def root_lifts(p, u, cyclotomic=False):
    """Frobenius en las raíces ordenadas de t³-t-u o de t³-u con raíz cúbica dada."""
    if cyclotomic:
        # Aquí u es la raíz dada, no su cubo.
        f = (1, 1)
    else:
        roots = [r for r in range(p) if (r**3-r-u) % p == 0]
        if len(roots) == 1:
            r = roots[0]
            f = (r*r-1, r)
        elif len(roots) == 3:
            f = (0,)
        else:
            assert not roots
            f = (-u, -1, 0)
    d = len(f)
    basis = [tuple(int(i == j) for j in range(d)) for i in range(d)]
    one = basis[0]
    zero = (0,)*d

    def scalar(a):
        return (a % p,) + (0,)*(d-1)

    def mul(a, b):
        return polymul(p, f, a, b)

    def power(a, n):
        if n == 0:
            return one
        if n == 1:
            return a
        t = power(a, n//2)
        return mul(mul(t, t), a) if n % 2 else mul(t, t)

    def combine(weights, arr):
        return tuple(sum(w*a[i] for w, a in zip(weights, arr)) % p for i in range(d))

    def frob(a):
        return power(a, p)

    if cyclotomic:
        a, b = scalar(u), basis[1]
        alpha = (a, mul(a, b), mul(a, mul(b, b)))
        assert all(power(t, 3) == scalar(u**3) for t in alpha)
        orderings = [alpha[j:]+alpha[:j] for j in range(3)]
    else:
        if d == 1:
            alpha = tuple(map(scalar, roots))
        elif d == 2:
            alpha = (scalar(r), basis[1], frob(basis[1]))
        else:
            alpha = tuple(power(basis[1], p**j) for j in range(3))
        assert all(combine((1, -1), (power(a, 3), a)) == scalar(u) for a in alpha)
        orderings = list(permutations(alpha))
    assert len(set(alpha)) == 3

    labels = []
    for alpha in orderings:
        pi = tuple(alpha.index(frob(a)) for a in alpha)
        labels.append(pi)
        # Comprobar A^[p] = pi A, A beta = alpha, det A != 0.
        matrix = [[zero]*3 for _ in range(3)]
        beta = [None]*3
        for i in range(3):
            if pi[i] == i:
                matrix[i][i] = one
                beta[i] = alpha[i][0]
        moving = [i for i in range(3) if pi[i] != i]
        if moving:
            assert len(moving) == d
            i = moving[0]
            for j, coord in zip(moving, alpha[i]):
                beta[j] = coord
            for k in range(d):
                for j, e in zip(moving, basis):
                    matrix[i][j] = power(e, p**k)
                i = pi[i]
        for j in range(3):
            assert [frob(a) for a in matrix[j]] == matrix[pi[j]]
            assert combine(beta, matrix[j]) == alpha[j]
        terms = []
        signs = []
        for perm in permutations(range(3)):
            a, b, c = [matrix[i][perm[i]] for i in range(3)]
            terms.append(mul(a, mul(b, c)))
            signs.append(parity(perm))
        assert combine(signs, terms) != zero
    return labels


def galois_covers():
    for p in (5, 7, 11, 13, 23, 47, 101):
        counts, fixed = Counter(), Counter()
        for u in range(p):
            if (4-27*u*u) % p == 0:
                continue
            labels = root_lifts(p, u)
            counts.update(labels)
            fixed[labels[0]] += 1
            g = labels[0]
            assert Counter(labels) == Counter(
                tuple(h.index(g[h[i]]) for i in range(3)) for h in permutations(range(3)))
        census = [counts[perm] for perm in permutations(range(3))]
        assert sum(census) == 6*sum(fixed.values())
        print(f"Ordenaciones S3 q={p}: {census}, etiquetas con la primera elección={len(fixed)}")
        if p % 3 == 2:
            for a in range(1, p):
                labels = root_lifts(p, a, cyclotomic=True)
                assert len(set(labels)) == 3 and all(parity(g) == -1 for g in labels)
            print(f"Clase lateral de C3 q={p}: {p-1} apariciones de cada transposición")


def compatible(j, k, h):
    # Bits 1, 2 indican si los signos elegidos deben ser iguales o distintos.
    return any(j & (1 << a) and k & (1 << b) and h & (1 << (a ^ b))
               for a, b in product((0, 1), repeat=2))


def signed_cut(rows):
    # Máximo sin normalizar. Se fija un signo por la simetría global.
    return max(sum(abs(sum(r*b for r, b in zip((1,)+signs, row))) for row in rows)
               for signs in product((-1, 1), repeat=len(rows)-1))


def triangle(p):
    # Los vértices son los cuadrados no nulos, indizados por raíces 1,...,n.
    # Cambiar de hoja altera las dos pruebas en una pareja.
    n = (p-1)//2
    roots = range(1, n+1)
    sq = {a*a % p for a in range(p)}

    def colour(a, b):
        if abs(a) == abs(b):
            return 0
        return int((a+b) % p in sq) + 2*int((a-b) % p in sq)

    def indicator(a, b, t):
        return 2*int((a*a+t*b*b) % p in sq)-1

    predicted = {js: int(bool(compatible(*js))) for js in product(range(4), repeat=3)}
    changes = frustrated = accepted = missed = eligible = 0
    support = [[0]*n for _ in roots]
    signs = [[0]*n for _ in roots]
    scaled = structure = 0
    for a, b, c in product(roots, repeat=3):
        if len({a, b, c}) != 3:
            continue
        eligible += 1
        assignments = [(u, v, w) for u, v, w in product((a, -a), (b, -b), (c, -c))]
        direct = any(all((x+y) % p in sq for x, y in combinations(t, 2)) for t in assignments)
        j = (colour(a, b), colour(a, c), colour(b, c))
        frustrated += int(all(j) and not direct)
        missed += int(direct and not all((h & 1) for h in j))
        for u, v, w in assignments:
            labels = (colour(u, v), colour(u, w), colour(v, w))
            assert predicted[labels] == direct
            changes += labels != j
        if not direct:
            continue
        accepted += 1
        # F requiere además que x+y+z sea cuadrado (se acepta el cero).
        # Se toma F0=1/2 en cada triple compatible. El divisor x+y+z=0
        # se incluye tal cual en el residuo, de valor 2D=1 sobre él.
        d = 2*int((a*a+b*b+c*c) % p in sq)-1
        support[a-1][b-1] |= 1 << (c-1)
        if d < 0:
            signs[a-1][b-1] |= 1 << (c-1)
        weight = indicator(a, b, 2)*indicator(a, c, 3)*indicator(b, c, 5)
        scaled += weight*d
        structure += weight
    moment = 0
    for i, j, k, l in product(range(n), repeat=4):
        mask = support[i][k] & support[i][l] & support[j][k] & support[j][l]
        minus = signs[i][k] ^ signs[i][l] ^ signs[j][k] ^ signs[j][l]
        moment += (mask.bit_count()-2*(minus & mask).bit_count())**2
    assert scaled**8 <= moment*n**18
    print(f"Triángulos q={p}: compatibles={accepted}/{eligible}, cambios={changes}, "
          f"fallos por hojas fijas={missed}, fallos de compatibilidad global={frustrated}, "
          f"suma de cajas de 2D={moment}")
    if p == 13:
        # Todas las secciones de los ejes x,y. Las de z se absorben en los pesos.
        ratio = sum(predicted.values())
        cases = 0
        for sect in product((-1, 1), repeat=2*n):
            matrices = [[[0]*n for _ in roots] for _ in range(4)]
            for a, b in product(roots, repeat=2):
                j = colour(a*sect[a-1], b*sect[n+b-1])
                matrices[j][a-1][b-1] = indicator(a, b, 2)
            norm = max(map(signed_cut, matrices))
            assert abs(structure) <= ratio*n*norm
            cases += 1
        print(f"Secciones de los dos primeros ejes con corte exacto: {cases}")


def partial_latin(q):
    board = [-1]*(q*q)
    rows, cols = [set() for _ in range(q)], [set() for _ in range(q)]

    def fill(t):
        if t == len(board):
            yield tuple(board)
            return
        i, j = divmod(t, q)
        yield from fill(t+1)
        for z in range(q):
            if z in rows[i] or z in cols[j]:
                continue
            rows[i].add(z)
            cols[j].add(z)
            board[t] = z
            yield from fill(t+1)
            rows[i].remove(z)
            cols[j].remove(z)
            board[t] = -1

    yield from fill(0)


def operators(q):
    el = range(q)
    cells = list(product(el, repeat=2))
    n = q*q
    pos = [(q*x+y, q*x+b, q*a+y, q*a+b) for (x, y), (a, b) in product(cells, repeat=2)]

    def box(weights):
        return [weights[i]*weights[j]*weights[k]*weights[l] for i, j, k, l in pos]

    def count(board, B, C, D, E):
        # Cálculo por símbolos del numerador de Lambda y de la caja.
        numer = direct = 0
        for z in el:
            data = [(x, y) for x, y in cells if board[q*x+y] == z]
            arr = [[B[q*x+t]*C[q*u+y] for u, t in data] for x, y in data]
            numer += sum(arr[i][j]*D[q*x+z]*E[q*u+z]
                         for i, (x, _) in enumerate(data) for j, (u, _) in enumerate(data))
            direct += sum(sum(a*b for a, b in zip(row, other))**2
                          for row, other in product(arr, repeat=2))
        return numer, direct

    total = ordinary = best = 0
    for code, board in enumerate(partial_latin(q)):
        # R_z y S_z se enumeran buscando directamente las dos diagonales.
        adjacency = [[] for _ in pos]
        for z in el:
            pairs = [(q*x+y, q*u+t) for (x, y), (u, t) in product(cells, repeat=2)
                     if board[q*x+t] == board[q*u+y] == z]
            assert all((j, i) in pairs for i, j in pairs)
            assert len(dict(pairs)) == len(pairs)
            for (i, j), (k, l) in product(pairs, repeat=2):
                adjacency[n*i+k].append(n*j+l)
        nz = [(i, js) for i, js in enumerate(adjacency) if js]
        A, one = [int(x >= 0) for x in board], [1]*n
        signed = [[1-2*((code*m >> j) & 1) for j in range(n)] for m in (1, 13, 37, 97)]
        for test, (B, C, D, E) in enumerate(((A, A, one, one), signed)):
            numer, direct = count(board, B, C, D, E)
            b, c = box(B), box(C)
            cross = sum(b[i]*sum(c[j] for j in js) for i, js in nz)
            assert numer**4 <= direct*q**7 and direct == cross
            for _ in range(4):
                step = [0]*len(b)
                for i, js in nz:
                    step[i] = sum(b[j] for j in js)
                b = step
            assert cross**8 <= sum(t*t for t in b)*q**28
            if test == 0:
                matches = 0
                for x, u in combinations(el, 2):
                    for y, t in combinations(el, 2):
                        a, b0, c0, d = (board[q*i+j] for i, j in product((x, u), (y, t)))
                        if min(a, b0, c0, d) >= 0:
                            matches += (a == d) + (b0 == c0)
                assert numer == sum(A)+2*matches
                if not matches:
                    ordinary += 1
                    best = max(best, sum(A))
        total += 1
    print(f"Operadores q={q}: tablas={total}, ensayos={2*total}, "
          f"tablas arcoíris={ordinary}, máximo={best}")


def lifted_masks():
    # Símbolo i-y en F_3. Cada vértice tiene dos hojas arbitrarias.
    el = range(3)
    scale = lcm(*range(1, 10))
    sets = [el] + [tuple(x for x in el if x != i) for i in el]
    cases = losses = 0

    def symbol(i, y):
        return (i-y) % 3

    def move(i, y, z):
        return (z+y) % 3, (i-z) % 3

    for labels in product(range(2), repeat=6):
        def mask(i, y):
            return labels[i] ^ labels[3+y] ^ ((i*y % 3) & 1)

        for rows, cols, value in product(sets, sets, (0, 1)):
            R = set(product(rows, cols))
            W = sorted((i, y) for i, y in R if mask(i, y) == value)
            if not W:
                continue
            # Q divide cada eje por el cero. P retiene el rectángulo R completo.
            blocks = defaultdict(set)
            for i, y in W:
                blocks[i == 0, y == 0].add((i, y))
            for bits in range(1, 1 << len(W)):
                D = {w for j, w in enumerate(W) if (bits >> j) & 1}
                a = scale*len(D)//len(W)
                b = {cell: scale*len(D & part)//len(part)
                     for part in blocks.values() for cell in part}
                gap = sum((b[c]-a)**2 for c in W)
                assert gap == sum(b[c]**2 for c in W)-len(W)*a*a
                U = {c for c in W if 2*b[c]*len(R) < scale*len(D)}
                assert len(U)*(scale*len(D))**2 <= 4*gap*len(R)**2
                encoded = []
                for (i, y), (j, t) in product(D, repeat=2):
                    z = symbol(i, y)
                    if z == symbol(j, t) and mask(i, t) == mask(j, y) == value:
                        encoded.append((i, t, z))
                        assert move(i, t, z) == (j, y)
                assert len(set(encoded)) == len(encoded)
                assert len(encoded) >= len(D)
                bad = sum((i, t) in U or move(i, t, z) in U for i, t, z in encoded)
                assert bad <= 2*sum(move(i, t, z) in R for (i, t), z in product(U, el))
                losses += bad
                cases += 1
    assert losses > 0
    print(f"Máscaras en dos hojas: 64 secciones, {cases} casos, {losses} pares descartados")


def main():
    if not __debug__:
        raise RuntimeError("Hacen falta las aserciones")
    check_finiteness()
    integer_certificate()
    sizes = {}
    for F in (Field(2), Field(3), Field(2, (1, 1)), Field(5), Field(7),
              Field(2, (1, 1, 0)), Field(3, (1, 0)), Field(11), Field(13),
              Field(2, (1, 1, 0, 0)), Field(17), Field(19), Field(23),
              Field(5, (2, 0)), Field(3, (1, 2, 0)), Field(29), Field(31),
              Field(2, (1, 0, 1, 0, 0)), Field(7, (1, 0)),
              Field(2, (1, 1, 0, 0, 0, 0))):
        maps = retained(F)
        sizes[F.q] = sum(map(len, maps))
        if F.q <= 13:
            rational_paths(F, maps)
    print("Celdas retenidas por orden:", sizes)
    galois_covers()
    for p in (13, 17, 29, 41, 53, 61):
        triangle(p)
    for q in (2, 3):
        operators(q)
    lifted_masks()


if __name__ == "__main__":
    main()
