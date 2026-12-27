"""Pruebas exactas de los segundos momentos y de una miniatura por planos."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
import sys


class Violation(Exception):
    pass


def require(ok, *data):
    if not ok:
        raise Violation(" ".join(map(str, data)))


def autocorrelation(values):
    out = Counter()
    for i, a in values.items():
        for j, b in values.items():
            out[i - j] += a * b
    return out


def fejer(z, size):
    # Coeficientes enteros de un producto de cuatro polinomios de Laurent.
    result = Counter({0: 1})
    for d in z:
        tmp = Counter()
        for power, a in result.items():
            for i, j in product(range(size), repeat=2):
                tmp[power + d * (i - j)] += a
        result = tmp
    return result


def arithmetic(mutant):
    n, h, size = 173, 14, 3
    primes = (5, 7, 11, 13)
    b = (0, 3, 5, 6)
    den = prod(primes)
    sn = sum(den // p for p in primes)
    pad = 4 * h * size
    origin = (0, 0, 0, 0)
    pairs = [(origin, origin),
             (origin, (5, 0, 0, 0)),
             ((1, 0, 6, 10), (6, 10, 1, 10)),
             ((1, 2, 0, 6), (8, 2, 7, 13)),
             ((1, 13, 11, 0), (12, 2, 0, 11)),
             ((13, 0, 13, 0), (0, 13, 0, 13)),
             (origin, (1, 0, 2, 3)),
             ((13, 13, 13, 13), (13, 13, 13, 13))]
    def hit(t):
        return tuple(i for i, p in enumerate(primes) if (t - b[i]) % p == 0)
    deg = [0] + [len(hit(t)) for t in range(1, n + 1)]
    gs = [[0] * (n + 1) for _ in primes]
    for t in range(1, n + 1):
        for i in hit(t):
            gs[i][t] = den * (deg[t] - 1) - sn
    c = sum(sum(a * a for a in gp) for gp in gs)
    autos = [autocorrelation({(t - b[i]) // primes[i]: a
                              for t, a in enumerate(gp) if a})
             for i, gp in enumerate(gs)]
    ys = [(y, prod(size - abs(a) for a in y))
          for y in product(range(1 - size, size), repeat=4)]
    require(sum(w for _, w in ys) == size ** 8, "ley")
    direct_values = []
    for row, other in pairs:
        diff = tuple(bb - aa for aa, bb in zip(row, other))
        common = [i for i, p in enumerate(primes)
                  if all(d % p == 0 for d in diff)]
        total = 0
        if common:
            for y, count in ys:
                first = sum(a * x for a, x in zip(y, row))
                second = sum(a * x for a, x in zip(y, other))
                lo = max(1 - pad, 1 - first, 1 - second)
                hi = min(n + pad, n - first, n - second)
                for i in common:
                    gp = gs[i]
                    total += count * sum(gp[j + first] * gp[j + second]
                                         for j in range(lo, hi + 1))
        fourier = 0
        for i in common:
            z = tuple(d // primes[i] for d in diff)
            coeffs = fejer(z, size)
            if mutant and row != other:
                coeffs[0] -= 1
            fourier += sum(a * autos[i][-d] for d, a in coeffs.items())
        require(total == fourier, "Fejer", diff, total, fourier)
        require(total >= 0, "signo", diff)
        if row == other:
            require(total == c * size**8, "diagonal")
        direct_values.append(total)
    # Posibles signos y coordenadas nulas en (12), con el factor primitivo.
    m0 = F(0)
    for z in product(range(-3, 4), repeat=4):
        if not any(z):
            continue
        m = max(map(abs, z)) // gcd(*z)
        fraction = F(fejer(z, 3)[0] * m, 3**7)
        require(fraction <= 27, "primitivo", z)
        m0 = max(fraction, m0)
    require(frozenset(i for t in range(1, n + 1) for i in hit(t))
            == frozenset(range(4)) and max(deg) >= 3, "muestra escasa")
    return len(pairs), sum(direct_values), str(m0), tuple(Counter(deg[1:]).items())


def parameters():
    # Milésimas o centésimas de milésima, siempre con denominador explícito.
    u, v, h, y = 3680, 3690, 4800, 4600
    beta = (3 * v - 10000) // 2
    upper = 4 * h - 580
    op = v + 4 * (h - u)
    norm = v + 580
    margins = (10000 - h - y - beta,
               10000 + y - 2 * v - 3 * h + 2 * u,
               4 * h - 5 * v - beta,
               upper - op, upper - op - norm,
               19 * beta - 10000, 19 * u - 7 * 10000,
               19 * v - 7 * 10000)
    require(margins == (65, 180, 215, 10450, 6180, 165, -80, 110),
            "exponentes", margins)
    for s in (F(1, 369), F(1, 3), F(37, 39)):
        for t in range(27):
            for d in (F(1, 79), F(1, 3), F(1)):
                lam = F(t, 11) / d
                a = s / (s + lam)
                require(a*a*(1+lam) <= 1, "radio", s, t)
                require((1-a)**2 * s + a*a*lam == s*lam / (s+lam),
                        "coste", s, t)
                require(lam/(1+lam)**2 <= F(1, 4), "por etiqueta", s, t)
                if lam:
                    loss = lam * d
                    require(s**4 / (s**3 + d * s**4 / loss)
                            == s * loss / (s*d + loss), "coincidencia", s, t)
    return margins


def planes():
    # Miniatura. Cuatro letras, sin el parámetro r. k=q=3.
    q, k, length = 3, 3, 4
    labels = set(product(range(q), repeat=length))
    points, singles, blocks = Counter(), Counter(), Counter()
    pairs, triples = Counter(), Counter()
    for level in range(1, length + 1):
        m = length - level
        for prefix in product(range(q), repeat=level - 1):
            for d, b in product(range(1, q), range(q)):
                c = (d, b) + (0,) * (m-2) if level < 3 else (0,) * m
                for uv in product(range(q), repeat=2*m):
                    blocks[level] += 1
                    active = {}
                    for pre in range(k):
                        t = (d * pre + b) % q
                        suffix = tuple((uv[j] + uv[m+j]*t + c[j]*t*t) % q
                                       for j in range(m))
                        active[t] = prefix + (t,) + suffix
                    for y1, y2 in product(range(q), repeat=2):
                        hits = sorted(label for t, label in active.items()
                                      if (y2-t*y1-(0 if level < 3 else t*t)) % q == 0)
                        points.update(hits)
                        if len(hits) == 1:
                            singles.update(hits)
                        pairs.update(combinations(hits, 2))
                        triples.update(combinations(hits, 3))
    require(tuple(blocks.values()) == (4374, 1458, 486, 162),
            "bloques", blocks)
    require(set(points) == labels and set(points.values()) == {720},
            "tamaño", len(points), set(points.values()))
    require(set(singles.values()) == {456}, "simples", set(singles.values()))
    require(len(pairs) == 3240 and set(pairs.values()) == {6}, "parejas")
    require(len(triples) == 5832 and set(triples.values()) == {1}, "ternas")
    n, p0 = 86400, 120
    require(n == 6*p0*p0 and n >= q*q*sum(blocks.values()), "capacidad")
    return len(points), len(pairs), len(triples), sum(singles.values())


def active_centres():
    cnt = 0
    for q, k in ((3, 3), (5, 3), (7, 5), (11, 6)):
        v = q**7
        # En las dos elecciones de orden, la diferencia media es -1/P0.
        p0 = F(q * (v-1), k-1)
        s = F(v, p0)
        for t in range(k):
            for ruled in (True, False):
                def multiplicity(x):
                    y = t*x + (0 if ruled else t*t)
                    return sum((y - a*x - (0 if ruled else a*a)) % q == 0
                               for a in range(k))
                row = [multiplicity(x)-1-s for x in range(q)]
                avg = sum(row[x] * row[(x+h) % q]
                          for x in range(q) for h in range(q)) / (q*q)
                require(sum(row)/q == -1/p0 and avg == 1/(p0*p0),
                        "correlación", q, k, t, ruled)
                cnt += 1
    return cnt


def add(a, b):
    return ((a[0]+b[0]) % 3, (a[1]+b[1]) % 3)


def mul(a, b):
    # F_9, con z²=-1.
    return ((a[0]*b[0]-a[1]*b[1]) % 3, (a[0]*b[1]+a[1]*b[0]) % 3)


def tag_test():
    field = tuple(product(range(3), repeat=2))
    zero = (0, 0)
    inv = {b: next(x for x in field if mul(b, x) == (1, 0))
           for b in field if b != zero}
    cnt = 0
    for dx in field:
        if dx == zero:
            continue
        shifts = Counter((i*dx[0]+j*dx[1]) % 3 for i, j in field)
        require(shifts == Counter({0: 3, 1: 3, 2: 3}), "formas", dx)
        for a in field:
            for b in inv:
                for t in range(3):
                    tag = add(a, mul(b, (t, 0)))
                    dy = mul(tag, dx)
                    dw = mul(add(dy, mul((2, 0), mul(a, dx))), inv[b])
                    require(dw == mul((t, 0), dx), "traslación", dx, a, b, t)
                    cnt += 1
    return cnt


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise Violation("argumentos")
    out = arithmetic(bool(sys.argv[1:]))
    print("CONTROL_OK", out, parameters(), planes(), active_centres(), tag_test())


if __name__ == "__main__":
    try:
        main()
    except Violation as issue:
        print("VIOLATION:", issue)
        sys.exit(10)
