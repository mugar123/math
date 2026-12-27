"""Pruebas exactas en periodos de longitud 4 y en cúmulos de polos de B-285."""
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def add(*polys):
    c = [0] * max(map(len, polys))
    for p in polys:
        for i, x in enumerate(p):
            c[i] += x
    return tuple(c)


def scale(p, a):
    return tuple(a * x for x in p)


def mul(p, q):
    c = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            c[i + j] += x * y
    return tuple(c)


def rem(p, q):
    """Representante de grado < deg(q) en Q[Y]/(q)."""
    d = len(q) - 1
    r = list(p) + [0] * max(0, d - len(p))
    while len(r) > d:
        a = F(r.pop(), q[d])
        for j in range(d):
            r[len(r) - d + j] -= a * q[j]
    return tuple(r)


def solve(a, b):
    """Eliminación sobre los racionales."""
    n = len(b)
    rows = [list(map(F, u)) + [F(v)] for u, v in zip(a, b)]
    for k in range(n):
        pos = [i for i in range(k, n) if rows[i][k]]
        check(pos, "matriz singular", a, b)
        i = pos[0]
        rows[i], rows[k] = rows[k], rows[i]
        rows[k] = [x / rows[k][k] for x in rows[k]]
        for j in range(n):
            if k != j:
                rows[j] = [x - y * rows[j][k]
                           for x, y in zip(rows[j], rows[k])]
    return tuple(v[n] for v in rows)


def functional(q, b):
    """Devuelve p ↦ tr(p/b) en el cociente, sin localizar las raíces."""
    n = len(q) - 1
    check(n > 0 and q[n], "grado del nivel")
    trace = [sum(rem((0,) * (i + j) + (1,), q)[j] for j in range(n))
             for i in range(n)]
    matrix = [rem((0,) * i + b, q) for i in range(n)]
    weights = solve(matrix, trace)

    def evaluate(p):
        return sum(x * y for x, y in zip(weights, rem(p, q)))

    check(evaluate(b) == n, "masa del funcional", b)
    return evaluate


H = (0, -4, 0, 4)
ONE = (1, 0)
# T = H * cot(pi*(x-b)/d)/d, con Y = cot(pi*x/4)
T = {
    ONE: (1, 0, -6, 0, 1),
    (2, 0): (1, 0, -2, 0, 1),
    (2, 1): (0, 0, -4),
    (4, 0): (0, 0, -1, 0, 1),
    (4, 1): (0, -1, -2, -1),
    (4, 2): (1, 0, -1),
    (4, 3): (0, 1, -2, 1),
}
# U = H / (d * sin(pi*(x-b)/d))
U = {ONE: (1, 0, 2, 0, 1), (2, 0): (-1, 0, 0, 0, 1),
     (2, 1): (0, -2, 0, -2)}


def cmul(z, w):
    a, b = z
    c, d = w
    return add(mul(a, c), scale(mul(b, d), -1)), add(mul(a, d), mul(b, c))


def conj(z):
    return z[0], scale(z[1], -1)


def cut(label, j, q, inv):
    """H Z de (24) por multiplicación de la fase, θ=j/4."""
    d, b = label
    count = j * d // 4
    z = (T[label], scale(H, -F(1, d)))
    step = (rem(mul((-1, 0, 1), inv), q), rem(mul((0, -2), inv), q))
    for _ in range((4 // d) * count):
        z = tuple(rem(p, q) for p in cmul(z, step))
    for _ in range((4 * b // d * count) % 4):
        z = scale(z[1], -1), z[0]
    return z


def periods(bad):
    samples = [
        ((4, 0), (4, 1), (4, 2), (4, 3)),
        ((2, 0), (2, 1)), (ONE,), (ONE, ONE, ONE),
        ((2, 0), (4, 1), (4, 3), (2, 1), (2, 1)),
        (ONE, (2, 1), (4, 2), (4, 1), (4, 3)),
        (ONE, (2, 1), (2, 0), (4, 0), (4, 1), (4, 2), (4, 3)),
        (ONE, (2, 1), (2, 1), (4, 1), (4, 1), (4, 2)),
    ]
    nlev = ncot = nsin = ncut = 0
    for labels in samples:
        sites = [[i for i, (d, b) in enumerate(labels) if (x - b) % d == 0]
                 for x in range(4)]
        check(all(sites), "polo ausente")
        s = sum(F(1, d) for d, _ in labels)
        excess = F(sum(len(a) - 1 for a in sites), 4)
        check(excess == s - 1, "cobertura")
        den = add(*(mul(T[p], T[p]) for p in labels),
                  scale(mul(H, H), sum(F(1, d * d) for d, _ in labels)))
        # Columna nueva con denominador intacto. Los índices repetidos
        # conservan su individualidad al formar los pesos en cada sitio.
        extended = labels + (ONE,)
        for y in (F(0), F(2, 7), F(-6), s):
            q = add(*(T[p] for p in labels), scale(H, -y))
            ev = functional(q, den)
            inv = solve(tuple(zip(*(rem((0,) * i + (1, 0, 1), q)
                                    for i in range(4)))), (1, 0, 0, 0))
            check(rem(mul(inv, (1, 0, 1)), q) == (1, 0, 0, 0), "inversa")
            zz = [{p: cut(p, j, q, inv) for p in set(extended)} for j in range(4)]
            off = diag = 0
            nlev += 1
            for i, k in combinations_with_replacement(range(len(extended)), 2):
                p, r = extended[i], extended[k]
                d, a = p
                e, b = r
                common = [(x, len(g)) for x, g in enumerate(sites)
                          if (x - a) % d == 0 and (x - b) % e == 0]
                target = sum(F(1, 1 if bad else size) for x, size in common)
                if k < len(labels):
                    val = ev(mul(T[p], T[r])) + 4 * s / ((s * s + y * y) * d * e)
                    check(val == target, "peso 1/D", labels, y, i, k, val, target)
                    ncot += 1
                    if i != k:
                        off += 2 * target
                    else:
                        diag += target
                    if p in U and r in U:
                        sign = sum(F((-1) ** (((x - a) // d - (x - b) // e) % 2), z)
                                   for x, z in common)
                        check(ev(mul(U[p], U[r])) == sign, "fase 1/2", labels, y, p, r)
                        nsin += 1
                for j, zs in enumerate(zz):
                    re, im = cmul(zs[p], conj(zs[r]))
                    check((ev(re), ev(im)) == (target, 0), "corte", y, p, r, j)
                    ncut += 1
            check(off == 4 * excess and diag == 4, "fuera de la diagonal", y)
    return nlev, ncot, nsin, ncut


def jumps():
    pairs = count = 0
    for d in range(2, 10):
        for hs in (tuple(range(d)), tuple(i ** 3 - 3 * i + 2 * d * i for i in range(d))):
            terms = []
            for h in hs:
                v = (1,)
                for k in hs:
                    if h != k:
                        v = mul(v, (-k, 1))
                terms.append(v)
            q = add(*terms)
            ev = functional(q, add(*(mul(v, v) for v in terms)))
            mass = trace = 0
            for i, k in product(range(d), repeat=2):
                got = ev(mul(terms[i], terms[k]))
                check(got == int(i == k) - F(1, d), "salto", hs, i, k, got)
                if i == k:
                    trace += got
                else:
                    mass += abs(got)
                pairs += 1
            check(mass == trace == d - 1, "masa del salto", hs)
            count += 1
    return count, pairs


def blocks():
    trials = 0
    for ms in product(range(4), repeat=6):
        if not sum(ms):
            continue
        singles = [(i, u, sum(ms[:i + 1])) for i, u in enumerate(ms) if u]
        charge = sum(a * b * (F(1, 2 ** (j - i) * sa) + F(1, sb))
                     for i, a, sa in singles for j, b, sb in singles if i <= j)
        check(charge <= 3 * sum(ms), "cobro por distancias", ms)
        trials += 1
    return trials


def colors():
    n = 0
    for k in (6, 12, 24, 48, 96):
        d = k ** 4 + 1
        masses = F(1, 2), F(1, 3), F(1, 6)
        r = d // (k * k)
        counts = [int(x * k) for x in masses]
        rest = [int((d - r) * x) for x in masses]
        rest[0] += d - r - sum(rest)
        check(sum(rest) + r == d and sum(counts) == k, "celdas")
        check(F(1, 2 * k) < F(r * (k - 1), d) < F(1, k), "pérdida")
        for a, b in product(range(3), repeat=2):
            mean = F(rest[a] + r * counts[a], d)
            second = F(r * counts[a] * (counts[b] - int(a == b)), d)
            check(abs(mean - masses[a]) <= F(2, k), "primer momento")
            check(abs(second - masses[a] * masses[b]) <= F(2, k), "parejas")
            n += 1
    return n


def main():
    args = sys.argv[1:]
    check(args in ([], ["--self-test"]), "argumentos")
    out = periods(bool(args))
    if args:
        raise SystemExit("ERROR: mutación no detectada")
    print("CONTROL_OK niveles, cot, csc, cortes", out, "saltos", jumps(), "bloques", blocks(),
          "colores", colors())


if __name__ == "__main__":
    main()
