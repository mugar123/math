"""Contrastes exactos de B-295. Solo biblioteca estándar de Python."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import sys


class Violation(Exception):
    pass


def check(ok, *info):
    if not ok:
        raise Violation(" ".join(map(str, info)))


def scales(mutant):
    # La energía de (6) es global y la de (18) es por etiqueta.
    count = 0
    for s, H in product((F(1, 2), F(1, 369), F(4, 5)), (F(1, 101), F(1, 7))):
        weights = (s / 3, 2 * s / 3)
        cp = s * s / H
        check(sum(s * r for r in weights) == s**2 != s**3, "producto con F")
        for delta in (H, F(0), H / 2, 2 * H, F(1)):
            den = s**2 + delta * cp
            a = s / den
            lower = sum(r * (2 * s * a - den * a**2) for r in weights)
            old_a = s * a
            old = sum(r * (2 * s * old_a - den * old_a**2) for r in weights)
            check(lower > old and lower == s**3 / den, "cuadrado de (18)")
            h = s * H
            global_cost = s * h / (s * delta + h)
            local_cost = sum(r * H / (delta + H) for r in weights)
            check(lower == global_cost == local_cost, "ajuste de escala")
            proposed = s * H / ((s if mutant else 1) * delta + H)
            check(proposed == global_cost, "(20)", proposed, "!=", global_cost)
            count += 1
    # (23) sin redondeo, usando la fracción exacta de planos no concurrentes.
    for q in (101, 1009, 10007):
        k, v = (q + 1) // 2, q**7
        p = q * (v - 1) // (k - 1)
        s, theta = F(v, p), F(q**5 - 1, v - 1)
        H = (1 + theta * (k - 2)) / q
        cp = ((1 - theta) * (k - 1)**2 + theta * (k - 1)) / q
        cp += s**2 - 2 * s * (k - 1) / q
        check(abs(q * H - 1) < F(1, q) and abs(H * cp - s**2) < F(2, q),
              "momentos", q)
        # δ=H en las expresiones principales, sin redondear a la malla de rangos.
        lower = s**4 / (s**3 + H * s * cp)
        check(abs(lower - s / 2) < F(1, q) and s / (1 + s) - s / 2 > F(1, 13),
              "separación", q)
    return count


def miniature():
    # Cuatro letras, q=5, K propio, sin r. Una etiqueta se numera en base cinco.
    q, K, length = 5, (0, 1, 3), 4
    v = q**length
    pairs = bytearray(v * v)
    triples = set()
    blocks, multiple = [0] * v, [0] * v
    for level in range(1, length + 1):
        m = length - level
        suffixes = tuple(product(range(q), repeat=m))
        code = {u: j for j, u in enumerate(suffixes)}
        for d, b in product(range(1, q), range(q)):
            C = (d, b) + (0,) * (m - 2) if level < 3 else (0,) * m
            slopes = sorted((d * t + b) % q for t in K)
            # Misma geometría para todos los prefijos y sufijos de este bloque.
            sites = [tuple(t for t in slopes
                           if (y - t * x - (0 if level < 3 else t*t)) % q == 0)
                     for x, y in product(range(q), repeat=2)]
            check(sorted(pair for row in sites for pair in combinations(row, 2))
                  == list(combinations(slopes, 2)), "geometría de parejas", level)
            big = sum(len(row) == 3 for row in sites)
            check(big == int(level < 3), "concurrencia", level)
            counts = {sum(t in row and len(row) > 1 for row in sites) for t in slopes}
            check(len(counts) == 1, "multiplicidad por etiqueta", level)
            per_line = counts.pop()
            for V in suffixes:
                vectors = []
                for t in slopes:
                    shift = [(t * w + t*t * c) % q for w, c in zip(V, C)]
                    vectors.append([t * len(suffixes) + code[tuple(
                        (u + a) % q for u, a in zip(U, shift))] for U in suffixes])
                for base in range(0, v, q**(m + 1)):
                    for a, e, f in zip(*vectors):
                        i, j, k = base + a, base + e, base + f
                        for z in (i, j, k):
                            blocks[z] += 1
                            multiple[z] += per_line
                        pairs[i*v+j] += 1
                        pairs[i*v+k] += 1
                        pairs[j*v+k] += 1
                        if big:
                            triples.add((i*v+j)*v+k)
    check(pairs.count(6) == comb(v, 2) and sum(pairs) == 6 * comb(v, 2),
          "parejas incompletas")
    check(set(blocks) == {1872} and set(multiple) == {1944}, "filas")
    check(len(triples) == 375000, "terna repetida")
    return v, pairs.count(6), len(triples), q * blocks[0], multiple[0]


def seven_letters():
    # Se fijan dos etiquetas por nivel. Aquí sí se recorren los tres índices r.
    q, K = 5, (0, 1, 2, 4)
    first = (2, 0, 3, 1, 4, 1, 3)
    all_pairs = all_thirds = 0
    for a in range(7):
        second = first[:a] + tuple((j + 1) % q for j in first[a:])
        t, u = first[a], second[a]
        count, thirds = 0, set()
        for d, b in product(range(1, q), range(q)):
            slopes = {(d * x + b) % q for x in K}
            if not {t, u} <= slopes:
                continue
            for r in product(range(q), repeat=3):
                count += 1
                C = (d, b, *r) + (0,) * (1 - a) if a < 2 else (0,) * (6 - a)
                V = [((y-x)*pow(u-t, -1, q) - (t+u)*c) % q
                     for x, y, c in zip(first[a+1:], second[a+1:], C)]
                U = [(x-t*w-t*t*c) % q for x, w, c in zip(first[a+1:], V, C)]
                z, y = (0, 0) if a < 2 else (-t-u, -t*u)
                for w in slopes:
                    point = first[:a] + (w,) + tuple((l+w*j+w*w*c) % q
                                                      for l, j, c in zip(U, V, C))
                    if w in (t, u):
                        check(point in (first, second), "reconstrucción", a)
                    elif (y - w*z - (0 if a < 2 else w*w)) % q == 0:
                        check(a < 2 and point not in thirds, "tercera repetida", a)
                        thirds.add(point)
        check(count == 1500 and len(thirds) == (3000 if a < 2 else 0), "nivel", a)
        all_pairs += count
        all_thirds += len(thirds)
    return all_pairs, all_thirds


def gram():
    # Miniatura de (25) con F_25 = F_5[z]/(z²−2). Se recorren todas las formas.
    q, v, p = 5, 625, 1560
    field = tuple(product(range(q), repeat=2))

    def sub(a, b):
        return ((a[0]-b[0]) % q, (a[1]-b[1]) % q)

    def mul(a, b):
        return ((a[0]*b[0]+2*a[1]*b[1]) % q, (a[0]*b[1]+a[1]*b[0]) % q)

    def linear(form, x):
        return (form[0]*x[0] + form[1]*x[1]) % q

    def bucket(x):
        return (q*x[1] + x[0]) % 3

    tests = fail_without_zero = 0
    for level in range(1, 5):
        d, b = 3, 4
        slopes = sorted((d * x + b) % q for x in (0, 1, 3))
        m = 4 - level
        C = (d, b) + (0,) * (m-2) if level < 3 else (0,) * m

        def label(t):
            return (2,) * (level-1) + (t,) + tuple(
                (j+1 + (2*j+1)*t + c*t*t) % q for j, c in enumerate(C))

        def on_line(t, x, y):
            return (y - t*x - (0 if level < 3 else t*t)) % q == 0

        A = label(0)[2:]
        B = sub(label(1)[2:], A)
        if level >= 3:
            inverse = next(x for x in field if mul(x, B) == (1, 0))

        for t in slopes:
            item = label(t)
            coords = ((item[0], 0), (item[1], 0), item[2:])
            fixed = ((2, 1), (3, 4), (0, 2))

            def row(X):
                Y = tuple(sub(mul(h, X), z) for h, z in zip(coords, fixed))
                tag = tuple(sub(y, mul(h, X)) for h, y in zip(coords, Y))
                W = Y[level-1] if level < 3 else mul(sub(Y[2], mul(A, X)), inverse)
                return X, W, (tag, bucket(X))

            for X, X2 in combinations(((1, 3), (4, 0), (2, 1), (0, 2)), 2):
                first, second = row(X), row(X2)
                check(first[2] == second[2], "restos")
                total = partial = hits = 0
                for form in field:
                    dx, dy = linear(form, X), linear(form, first[1])
                    dx2, dy2 = linear(form, X2), linear(form, second[1])
                    for j, k in field:
                        x, y = j + dx, k + dy
                        x2, y2 = j + dx2, k + dy2
                        hit = on_line(t, x, y)
                        check(hit == on_line(t, x2, y2), "decisión por resto", level)
                        if hit:
                            hits += 1
                            g1 = p * (sum(on_line(r, x, y) for r in slopes) - 1) - v
                            g2 = p * (sum(on_line(r, x2, y2) for r in slopes) - 1) - v
                            total += g1 * g2
                            if form != (0, 0):
                                partial += g1 * g2
                check(hits == q**3 and total == hits, "producto medio", level, total)
                fail_without_zero += int(partial != hits - q)
                tests += 1
    check(fail_without_zero == tests, "sensibilidad a la ley de consultas")
    return tests, fail_without_zero


def covariance():
    # Cuadratura que integra exactamente polinomios gaussianos de grado ≤4.
    # B se ha multiplicado por seis para admitir pesos 1, 1/3 y 1/2.
    rows = ((0, 0, 0), (6, 2, 0), (0, 2, 3), (6, 0, 3))
    # k=2, fila fijada g=(√3,√3). Las demás entradas son √3 por un dígito
    # de pesos (1,4,1)/6 en (-1,0,1). Se integra la parte centrada por −2/3.
    tests = 0
    for x in range(len(rows)):
        other = rows[:x] + rows[x+1:]
        S = [[sum(r[i] * r[j] for r in other) for j in range(3)] for i in range(3)]
        trace = sum(S[i][i] for i in range(3))
        trace_sq = sum(u*u for row in S for u in row)
        second = fourth = scalar = mass = 0
        for digits in product((-1, 0, 1), repeat=6):
            w = 4**digits.count(0)
            v = [sum((digits[2*j] + digits[2*j+1]) * r[i]
                     for j, r in enumerate(other)) for i in range(3)]
            norm = sum(t*t for t in v)
            mass += w
            second += w * norm
            fourth += w * norm**2
            scalar += w * v[0]**2
            tests += 1
        check(mass == 6**6 and 3*second == 2*mass*trace, "traza")
        check(9*fourth == 4*mass*(trace**2 + 2*trace_sq), "cuarto momento")
        check(3*scalar == 2*mass*S[0][0], "producto escalar")
    return tests


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise Violation("argumentos")
    scale_count = scales(bool(sys.argv[1:]))
    print("CONTROL_OK", scale_count, miniature(), seven_letters(), gram(), covariance())


if __name__ == "__main__":
    try:
        main()
    except Violation as issue:
        print("VIOLATION:", issue)
        sys.exit(10)
