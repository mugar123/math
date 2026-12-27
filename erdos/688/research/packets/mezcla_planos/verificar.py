"""Cuentas exactas de la mezcla de B-299. Python 3, solo biblioteca estándar."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb, gcd
import sys


class Violation(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Violation(" ".join(map(str, data)))


# En la parte de cuerpos se trabaja sobre F_3 con el primer coeficiente constante.
def add(x, y):
    return tuple((a + b) % 3 for a, b in zip(x, y, strict=True))


def sub(x, y):
    return tuple((a - b) % 3 for a, b in zip(x, y, strict=True))


def scale(a, x):
    return tuple(a * u % 3 for u in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True)) % 3


def remainder(poly, divisor):
    data = list(poly)
    while len(data) >= len(divisor):
        c = data.pop()
        for i, d in enumerate(reversed(divisor[:-1]), start=1):
            data[-i] = (data[-i] - c * d) % 3
    return tuple(data)


class Field:
    def __init__(self, poly):
        self.poly = tuple(poly)
        self.d = len(poly) - 1
        self.basis = tuple(tuple(int(i == j) for j in range(self.d))
                           for i in range(self.d))
        self.one = self.basis[0]
        self.zero = (0,) * self.d
        for deg in range(1, self.d // 2 + 1):
            for f in product(range(3), repeat=deg):
                check(any(remainder(poly, f + (1,))), "factor", poly, f)

    @lru_cache(maxsize=32768)
    def mul(self, x, y):
        c = [0] * (2 * self.d - 1)
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y):
                    c[i + j] = (c[i + j] + a * b) % 3
        return remainder(c, self.poly)

    @lru_cache(maxsize=8192)
    def power(self, x, n):
        out = self.one
        while n:
            if n % 2:
                out = self.mul(out, x)
            x = self.mul(x, x)
            n //= 2
        return out

    def inv(self, x):
        out = self.power(x, 3**self.d - 2)
        check(self.mul(x, out) == self.one, "inversa", x)
        return out

    @lru_cache(maxsize=8192)
    def linear(self, x):
        # Pareja bilineal L(xy) con L igual al término constante.
        return tuple(self.mul(x, e)[0] for e in self.basis)


def reduced(rows):
    # Forma escalonada reducida para comparar subespacios, también en rango uno.
    a = list(rows)
    h = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(h, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        a[h] = scale(a[h][j], a[h])
        for k in range(len(a)):
            if k != h and a[k][j]:
                a[k] = sub(a[k], scale(a[k][j], a[h]))
        h += 1
        if h == len(a):
            break
    return tuple(a[:h])


def maps(f, c, base, a, b, alpha, tau, omega=None):
    """Construye las dos filas sobre X,Y,Z sin usar el desplazamiento predicho."""
    mul = f.mul
    first = alpha + (0,) * (f.d - c)
    second = tau + (0,) * (f.d - c)
    if b == f.zero:
        h = f.power(a, 2)
        r1 = scale(-1, mul(first, h))
        r2 = sub(mul(omega, f.inv(a)), mul(second, h))
    else:
        h = f.power(b, 2)
        r1 = scale(-1, mul(first, h))
        diff = sub(f.power(a, 3), mul(h, a))
        r2 = sub(mul(first, mul(diff, f.inv(b))), mul(second, h))

    def compose(r, u, v):
        return add(mul(r, v), mul(u, f.power(v, 3)))

    dx = sub(compose(r2, second, a), compose(r1, first, base))
    dy = scale(-1, compose(r2, second, base))
    return (f.linear(dx) + f.linear(r1) + alpha,
            f.linear(dy) + f.linear(r2) + tau)


def restriction(f, c, forms, label, t):
    # Imagen directa de la base de la fibra, por las dos filas ya construidas.
    hits = []
    for X in f.basis:
        Y = f.mul(label, X)
        Z = f.linear(f.mul(f.power(label, 3), X))[:c]
        row = X + Y + Z
        u, v = (dot(h, row) for h in forms)
        check(v == t * u % 3, "cambio de acierto con resto fijo", label, t, X, u, v)
        hits.append(u)
    return tuple(hits)


def curved(f, c, bs, seeds, mutant=False):
    # Los dos puntos t=1,2 tienen etiquetas 1 y 2 para todas las curvaturas b.
    # Esto fuerza comparar subespacios de bloques distintos de la misma pareja.
    count = same_projection = 0
    seen = {seed: set() for seed in seeds if any(seed[0])}
    projected = {seed: set() for seed in seen}
    zero, one = f.zero, f.one
    for b in bs:
        base = scale(-1, b)
        diff = sub(one, f.power(b, 2))
        r = f.inv(b)
        check(any(diff), "curvatura no independiente", b)
        restrictions = []
        for alpha, tau in seeds:
            forms = maps(f, c, base, one, b, alpha, tau)
            if any(alpha):
                full = reduced(forms)
                proj = reduced(tuple(h[f.d:] for h in forms))
                check(len(proj) == 2, "rango en Y,Z", b, alpha, tau)
                check(full not in seen[alpha, tau], "mismo sistema de pareja", b)
                seen[alpha, tau].add(full)
                same_projection += int(proj in projected[alpha, tau])
                projected[alpha, tau].add(proj)
            u = alpha + (0,) * (f.d-c)
            v = tau + (0,) * (f.d-c)
            for t in range(3):
                label = add(add(base, scale(t, one)), scale(t*t, b))
                h = restriction(f, c, forms, label, t)
                target = f.mul(diff, add(v, f.mul(u, add(r, scale(t, one)))))
                check(h == f.linear(target), "lectura en la fibra", b, t, alpha, tau)
                if t == 1:
                    restrictions.append((alpha, tau, h))
                count += 1
        if f.d == 4:
            yield gram(f, c, restrictions, diff, r, mutant)
    yield count, same_projection


def gram(f, c, restrictions, diff, r, mutant):
    # En el plano concurrente de la miniatura, g=39(A-s) en la recta t=1.
    g = [39 * (sum((x-t*x) % 3 == 0 for t in range(3)) - 1) - 27
         for x in range(3)]
    mean2 = Fraction(sum(g), 3)**2
    var = Fraction(sum(x*x for x in g), 3) - mean2
    modes = [0, 0, 0]
    for dx in product(range(3), repeat=f.d):
        if not any(dx):
            continue
        w = f.mul(diff, dx)
        ortho = not any(f.linear(w)[:c])
        both = ortho and not any(f.linear(f.mul(r, w))[:c])
        modes[int(ortho) + int(both)] += 1
        if both:
            # Recuperación de los parámetros desde los dos productos en W.
            wr = f.mul(r, w)
            ratio = f.mul(wr, f.inv(w))
            b3 = f.mul(w, f.inv(f.mul(dx, sub(f.power(ratio, 3), ratio))))
            back = f.power(b3, 3**(f.d - 1))
            check(f.mul(ratio, back) == f.one and back == f.inv(r), "recuperación")
        for restricted in (False, True):
            values = Counter(dot(h, dx) for alpha, tau, h in restrictions
                             if (not restricted or any(alpha))
                             and (not mutant or any(alpha) or any(tau)))
            actual = Fraction(sum(values[d]*g[j]*g[(j+d) % 3]
                                  for d, j in product(range(3), repeat=2)),
                              3*sum(values.values()))
            coeff = int(both)
            if restricted and ortho and not both:
                coeff = Fraction(-1, 3**c - 1)
            expected = mean2 + coeff * var
            check(actual == expected, "covarianza", dx, actual, "!=", expected)
    return tuple(modes)


def affine(f):
    count = 0
    a, base = f.basis[1], f.basis[2]
    for omega in product(range(3), repeat=f.d):
        spaces = set()
        for d, b in product((1, 2), range(3)):
            forms = maps(f, 3, base, a, f.zero, (1, 0, d), (0, 1, b), omega)
            proj = reduced(tuple(h[f.d:] for h in forms))
            check(len(proj) == 2 and proj not in spaces, "grafo de J", d, b)
            spaces.add(proj)
            for t in range(3):
                h = restriction(f, 3, forms, add(base, scale(t, a)), t)
                check(h == f.linear(omega), "caso afín", omega, t)
                count += 1
    return count


def fields(mutant):
    f = Field((2, 1, 0, 0, 1))
    bs = [(0,) + row for row in product(range(3), repeat=3) if any(row)]
    us = list(product(range(3), repeat=2))
    parts = list(curved(f, 2, bs, list(product(us, repeat=2)), mutant))
    modes = tuple(map(sum, zip(*parts[:-1], strict=True)))
    check(min(modes) > 0 and parts[-1][1] > 0, "caso discriminante ausente", modes)
    big = Field((2, 0, 0, 0, 1, 0, 0, 0, 0, 1))
    bs9 = [scale(k, e) for e in big.basis[1:7] for k in (1, 2)]
    us9 = [(0,)*5] + [e[:5] for e in big.basis[:5]] + [(1, 0, 1, 2, 1)]
    large = list(curved(big, 5, bs9, list(product(us9, repeat=2))))
    return parts[-1], modes, affine(f), large[0]


def latin(q, k):
    # Tres letras, sin parámetro auxiliar r y concurrencia solo en nivel uno.
    v = q**3
    blocks, singles, multiples, pairs = [], Counter(), Counter(), Counter()
    for level in range(3):
        m = 2-level
        for pre in product(range(q), repeat=level):
            for d, b in product(range(1, q), range(q)):
                C = (d, b) if level == 0 else (0,) * m
                ts = sorted((d*i + b) % q for i in range(k))
                for data in product(range(q), repeat=2*m):
                    active = tuple(pre + (t,) + tuple(
                        (data[j]+data[m+j]*t+C[j]*t*t) % q for j in range(m))
                                   for t in ts)
                    blocks.append(active)
                    for i in active:
                        many = 1 if level == 0 else k-1
                        singles[i] += q-many
                        multiples[i] += many
                    pairs.update(combinations(active, 2))
    n = (k*q*q*(v-1)**2 + k-2) // (k-1)
    G, rem = divmod(n, q*q)
    check(len(blocks) == q**6-v <= G, "base de bloques")
    check(len(pairs) == comb(v, 2) and set(pairs.values()) == {k*(k-1)}, "tabla")
    check(set(multiples.values()) == {k*((q-1)*q*q+(q*q-1)*(k-1))}, "múltiples")
    check(all(singles[i]+multiples[i] == q*k*(v-1) for i in multiples), "filas")
    used = 0
    for size in {G, G+int(rem > 0)}:
        # Cada salida de j se permuta por un corrimiento. Probar omisiones en
        # los dos extremos del intervalo activo, en un bloque medio y en huecos.
        for j in {0, 1, len(blocks), len(blocks)//2, size-1}:
            targets = {(j+g) % size for g in range(G)}
            omitted = set(range(size)) - targets
            check(omitted == ({(j-1) % size} if size > G else set()), "columna")
            found = Counter(pair for t in targets if t < len(blocks)
                            for pair in combinations(blocks[t], 2))
            expected = pairs.copy()
            for h in omitted:
                if h < len(blocks):
                    expected.subtract(combinations(blocks[h], 2))
            check(found == expected, "parejas por consulta", size, j)
            used += 1
    return len(blocks), G, rem, len(pairs), used


def arithmetic():
    count = empty = 0
    H = 9
    for y in [(2, 3, 5, 7), (0, -6, 8, 3), (2, 4, -2, 6)]:
        for p, r in [(5, 7), (7, 11)]:
            m = p*r
            # Recuento directo y convolución de las cuatro distribuciones.
            vals = [sum(a*b for a, b in zip(row, y, strict=True))
                    for row in product(range(H), repeat=4)]
            table = Counter({0: 1})
            for a in y:
                tmp = Counter()
                for b in range(H):
                    for j, hits in table.items():
                        tmp[(j+a*b) % m] += hits
                table = tmp
            root = next(j for j in range(m) if j % p == 2 and j % r == 1)
            def hit(t):
                return t % p == 2 and t % r == 1
            for j in range(m):
                sites = [j+t for t in vals if hit(j+t)]
                check(len(sites) == table[(root-j) % m], "congruencias")
                if not sites:
                    empty += 1
                    continue
                check(all(hit(t+m) and not hit(t+m+1) for t in sites), "paso", j)
                count += 1
    check(0 < empty < count, "frontera de consultas sin aciertos", count, empty)
    return count, empty


def shifted_boxes():
    # Comparar directamente las masas de cada entero, con las dos cajas
    # de la envolvente común de todos los desplazamientos admisibles.
    H, Y = 29, 5
    radii = (1, 7, 18, H*Y)
    tested = even = boundary = 0
    for y in ((0, 0, 0, 0), (2, 0, 0, 0), (0, 2, -2, 0),
              (-4, 2, 2, 0), (-3, 4, -2, 1), (1, 1, 1, 1)):
        def box(lo, hi):
            c = Counter({0: 1})
            for a in y:
                tmp = Counter()
                for j, k in c.items():
                    for x in range(lo, hi):
                        tmp[j+x*a] += k
                c = tmp
            return c

        hits = box(0, H)
        g = gcd(*y)
        check(sum(hits.values()) == H**4, "volumen")
        if not g:
            check(hits == {0: H**4}, "semilla cero")
            continue
        if g == 2:
            check(all(t % 2 == 0 for t in hits), "paridad")
            even += 1
        height = max(map(abs, y))
        m = height // g
        check(max(hits.values())*m <= 8*H**3, "peso por sitio")
        k = next(i for i, a in enumerate(y) if abs(a) == height)
        rest = y[:k] + y[k+1:]
        for R in radii:
            width = (R + height-1)//height + 3*m
            if width <= H:
                outer = box(-width, H+width)
                inner = box(width, H-width)
            for d in range(-R, R+1):
                if d % g:
                    continue
                z = next(z for z in product(range(m), repeat=3)
                         if (d-sum(u*v for u,v in zip(z, rest))) % height == 0)
                final = (d-sum(u*v for u,v in zip(z, rest))) // y[k]
                check(abs(final) <= width, "radio de traslado", y, R, d)
                if width <= H:
                    for t in hits.keys() | {u+d for u in hits}:
                        check(abs(hits[t-d]-hits[t]) <= outer[t]-inner[t],
                              "envolvente", y, d, t)
                    boundary += 1
                tested += 1
    return tested, boundary, even


def moving_pairs():
    # Transporte en los enteros. Cada giro depende del grado a la llegada.
    residues = {p: (110 if p in (13, 17) else 80) for p in (3, 5, 7, 11, 13, 17, 19)}

    def pairs(site):
        return list(combinations([p for p, r in residues.items() if (site-r) % p == 0], 2))

    def options(edges, edge):
        disjoint = [e for e in edges if not set(e).intersection(edge)]
        return disjoint or [edge]

    def step(edge):
        return 2*edge[0]*edge[1]

    initial = Counter(76+2*(a-b+c) for a, b, c, _ in product(range(9), repeat=4))
    weights = {(t, e): Fraction(m) for t, m in initial.items() for e in pairs(t)}
    total, calls, changes = sum(weights.values()), 0, 0
    check(total > 0, "trayectorias vacías")
    for run in range(1, 4):
        following = Counter()
        for (t, e), w in weights.items():
            dest = t+step(e)
            edges = pairs(dest)
            check(e in edges, "la pareja no llegó", t, e)
            next_set = options(edges, e)
            changes += int(e not in next_set)
            for other in next_set:
                following[dest, other] += w/len(next_set)
        check(sum(following.values()) == total, "masa perdida", run)
        for (dest, edge), w in following.items():
            # Recorrer las preimágenes incluyendo las de masa inicial nula.
            edges = pairs(dest)
            col = value = Fraction(0)
            for e in edges:
                next_set = options(edges, e)
                prob = Fraction(int(edge in next_set), len(next_set))
                col += prob
                value += weights.get((dest-step(e), e), 0)*prob
            check(col == 1 and value == w, "columna de la transición", dest, edge)
            envelope = max((m for t, m in initial.items()
                            if 0 <= dest-t <= run*2*17*19 and (dest-t) % 2 == 0),
                           default=0)
            check(w <= envelope, "envolvente por estado", dest, w, envelope)
            calls += 1
        weights = following
    edges = pairs(80)
    incoming = Counter(options(edges, e)[0] for e in edges)
    check(changes > 0 and max(incoming.values()) > 1, "elección sin equilibrar")
    return calls, changes, max(incoming.values())


def two_paths():
    # Dos caminos de tres pasos distintos por su multiconjunto de sumandos.
    n, start = 100000, (47, 53)
    roots = {p: 1 for p in start}
    pivot = 1+start[0]*start[1]
    for a, b, c, d, fresh in [(61, 67, 73, 127, 79), (59, 101, 71, 113, 83)]:
        roots[a] = roots[b] = pivot
        roots[c] = roots[d] = roots[fresh] = pivot+2*a*b
    check(n < min(roots)**3 and all(all(p % j for j in range(2, p))
                                   for p in roots), "módulos del ensayo")
    paths = [(1, start, ())]
    for j in (1, 2, 3):
        following = []
        for t, e, steps in paths:
            check(all((t-roots[p]) % p == 0 for p in e), "camino inválido")
            move = j*e[0]*e[1]
            u = t+move
            check(u <= n and all((u-roots[p]) % p == 0 for p in e), "salida")
            labels = [p for p, r in roots.items() if (u-r) % p == 0]
            if j == 3:
                options = [e]
            elif len(labels) >= 5:
                options = list(combinations((p for p in labels if p not in e), 2))
            else:
                options = []
            following.extend((u, pair, steps+(move,)) for pair in options)
        paths = following
    endings = Counter(u for u, _, _ in paths)
    joint = max(endings, key=endings.get)
    families = {tuple(sorted(v)) for u, _, v in paths if u == joint}
    check(len(families) == endings[joint] >= 2, "pérdida de la colisión", joint)
    return joint, len(families)


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise Violation("argumentos")
    results = fields(bool(sys.argv[1:]))
    print("CONTROL_OK", results, latin(3, 3), latin(5, 4), arithmetic(),
          shifted_boxes(), moving_pairs(), two_paths())


if __name__ == "__main__":
    try:
        main()
    except Violation as issue:
        print("VIOLATION:", issue)
        sys.exit(10)
