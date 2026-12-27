"""Cálculos exactos de las fibras reducidas, su contraste y las filas de B-279."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd
import sys


class Violation(Exception):
    pass


def check(ok, *msg):
    if not ok:
        raise Violation(*msg)


@lru_cache(None)
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(None)
def moebius(n):
    if n == 1:
        return 1
    return -sum(moebius(d) for d in divisors(n) if d < n)


def prime(p):
    return len(divisors(p)) == 2


def ramanujan(d, k):
    return sum(a * moebius(d // a) for a in divisors(gcd(d, k)))


def reduce_poly(a, b):
    """División exacta por un polinomio mónico, coeficientes ascendentes."""
    a = list(a)
    out = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b):
        i = len(a) - len(b)
        w = a[-1]
        out[i] = w
        if w:
            for j, v in enumerate(b):
                a[i + j] -= w * v
        check(a.pop() == 0, "división", i)
    return out, a


@lru_cache(None)
def cyclotomic(n):
    a = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            a, r = reduce_poly(a, cyclotomic(d))
            check(not any(r), "ciclotómica", d, n)
    return a


def zero_at_root(a):
    return not any(reduce_poly(a, cyclotomic(len(a)))[1])


def scale_mass(n, t):
    """Valores enteros de n^(t+1) veces la probabilidad de (6)."""
    return [sum((n // d) ** t * ramanujan(d, x) for d in divisors(n))
            for x in range(n)]


def twist():
    cases = pushes = roots = 0
    for length in (1, 2, 4, 6, 8, 9, 12, 15, 20, 24, 27, 30, 36):
        for t in (0, 1, 2):
            nu = scale_mass(length, t)
            mult = length ** (t + 1)
            check(min(nu) >= 0 and sum(nu) == mult, "masa", length, t)
            for q in divisors(length):
                step = length // q
                v = scale_mass(q, t)
                for y in range(q):
                    check(sum(nu[y::q]) == step ** (t + 1) * v[y],
                          "proyección", length, t, q, y)
                    pushes += 1
                for a in range(min(7, length)):
                    for y in range(q):
                        # Igualdad en la raíz e(1/length) de las dos fórmulas
                        # para la masa compleja del núcleo trasladado.
                        coeff = [0] * length
                        for z in range(y, length, q):
                            coeff[(-a * z) % length] += nu[z]
                        for i in range(q):
                            den = length // gcd(length, a + i * step)
                            coeff[(i * step * y) % length] -= (
                                step * (length // den) ** t)
                        check(zero_at_root(coeff), "fase", length, t, q, y, a)
                        roots += 1
                    cases += 1
    return cases, pushes, roots


def dist(a, b, mod=1):
    z = (a - b) % mod
    return min(z, mod - z)


def geometry():
    points = ties = omissions = folds = 0
    for d in (3, 5, 7, 9):
        centres = {F(a, q) for q in range(1, d + 1) for a in range(q)}
        for q in (1, 2, 3, 5, 7, 11):
            proj = sorted({q * z % 1 for z in centres})
            mid = [((a + b) / 2) % 1 for a, b in
                   zip(proj, proj[1:] + [proj[0] + 1])]
            for theta in mid + [F(i, 13) for i in range(13)]:
                best = min(dist(theta, r) for r in proj)
                near = [r for r in proj if dist(theta, r) == best]
                ties += int(len(near) >= 2)
                r = near[0]
                delta = ((theta - r + F(1, 2)) % 1 - F(1, 2)) / q
                lam = theta / q - delta
                for j in range(q):
                    z = (lam + F(j, q)) % 1
                    x = (theta + j) / q
                    check((z in centres) == (z.denominator <= d),
                          "centro exacto", d, q, z)
                    omissions += z not in centres
                    for y in centres:
                        gap = dist(x, y)
                        check((gap == abs(delta) if y == z else
                               2 * q * d * d * gap >= 1),
                              "separación", d, q, x, y, z)
                    points += 1
            if prime(q) and d < q * q:
                keep = {q * z % 1 for z in centres if z.denominator % q}
                check(keep == {z for z in centres if z.denominator % q},
                      "permutación", d, q)
                for r in centres:
                    if r.denominator * q > d:
                        continue
                    shifts = [(r + i) / q for i in range(q)]
                    removed = [i for i, z in enumerate(shifts)
                               if z.denominator != r.denominator * q]
                    check(len(removed) == 1, "réplica omitida", r, q)
                    folds += 1
    return points, ties, omissions, folds


def contrast():
    scalars = samples = filters = 0
    for n in range(1, 20):
        for b in (n, n + 1, 3 * n, 4 * n + 1):
            # Diferencias de los dos segmentos, contadas sin fórmula de sumas.
            u = Counter(a - d for a in range(n) for d in range(n))
            v = Counter(a - d for a in range(b) for d in range(b))
            num = sum(w * v[k] for k, w in u.items())
            check(F(num, n * n * b) == 1 - F(n * n - 1, 3 * n * b),
                  "dos anchos", n, b)
            scalars += 1
    for p, b in ((3, 41), (7, 89), (12, 173), (16, 233)):
        primes = [q for q in range(p + 1, 2 * p + 1) if prime(q)]
        count = sum(q - 1 for q in primes)
        coeff = {}
        for k in range(1 - b, b):
            direct = 0
            for q in primes:
                arr = [0] * q
                for a in range(1, q):
                    arr[k * a % q] += 1
                _, rest = reduce_poly(arr, cyclotomic(q))
                check(not any(rest[1:]), "suma no racional", k, q)
                direct += rest[0]
            check(direct == sum(q * (k % q == 0) - 1 for q in primes),
                  "Ramanujan", k, p)
            coeff[k] = (b - abs(k)) * direct
            samples += 1
        check(coeff.pop(0) == b * count, "masa inicial", p)
        for q in (2, 5, 9, 17, 37, 89):
            # Integral de correlación en todas las traslaciones j/q.
            # Elimina las frecuencias distintas antes de aplicar la transformada.
            by_rem = [sum(w * w for k, w in coeff.items() if k % q == y)
                      for y in range(q)]
            corr = [[0] * q for _ in range(q)]
            for j in range(q):
                for k, w in coeff.items():
                    corr[j][k * j % q] += w * coeff[-k]
            for y in range(q):
                polynomial = [0] * q
                for j, row in enumerate(corr):
                    for i, v in enumerate(row):
                        polynomial[(i - j * y) % q] += v
                polynomial[0] -= q * by_rem[y]
                check(zero_at_root(polynomial), "Parseval de fibras", p, q, y)
                filters += 1
    return scalars, samples, filters


def aliases(mutant):
    trials = relations = exceptions = ok = 0
    for ps in ((11, 13, 17, 19), (17, 19, 23, 29, 31),
               (43, 47, 53, 59, 61, 67, 71, 73, 79, 83)):
        check(all(prime(p) for p in ps), "primos", ps)
        rs = [F(p // 2, p) for p in ps]
        for q in range(3, 201):
            if q in ps or not prime(q):
                continue
            ls = []
            for r in rs:
                # Elegimos el residuo sin aritmética de coma flotante.
                z = next(i for i in range(q)
                         if (r.numerator + i * r.denominator) % q == 0)
                if mutant:
                    z = -z % q
                centre = (r + z) / q
                check(centre.denominator == r.denominator,
                      "signo de la proyección", r, q, z, centre)
                ls.append(z)
            if len(set(ls)) < len(ls):
                exceptions += 1
                continue
            fibres = {}
            for i, j in product(range(len(ps)), repeat=2):
                fibres.setdefault((ls[i] + ls[j]) % q, []).append((i, j))
            energy = sum(len(v) ** 2 for v in fibres.values())
            nontrivial = 0
            for v in fibres.values():
                for (i, j), (a, b) in product(v, repeat=2):
                    if sorted((i, j)) == sorted((a, b)):
                        continue
                    x = rs[i] + rs[j] - rs[a] - rs[b]
                    check(x != 0 and x.numerator % q == 0,
                          "relación racional", q, x)
                    nontrivial += 1
            k = len(ps)
            check(energy == 2 * k ** 2 - k + nontrivial, "diagonal", k, q)
            ok += energy <= 3 * k ** 2
            relations += nontrivial
            trials += 1
    check(0 < ok < trials and relations > 0, "rango de cuarta potencia")
    return trials, relations, exceptions, ok


def row():
    # Portadora theta=1/2. Tabla (1) con peso uno para 1<=d<=D.
    # El signo alternante quita la fase compleja en esta fila.
    results = []
    for d, q, n in ((9, 11, 101), (31, 37, 1100), (77, 83, 6031)):
        kernel = {}
        for h in range(1 - n, n):
            value = sum(z * sum(moebius(k) for k in range(1, d // z + 1))
                        for z in range(1, d + 1) if h % z == 0)
            kernel[h] = (n - abs(h)) * value
            if h % 173 == 0:
                check(value == sum(ramanujan(a, h) for a in range(1, d + 1)),
                      "núcleo", h, value)
        folded = [sum((-1 if j % 2 else 1) * kernel.get(j * q - r, 0)
                      for j in range(-n // q - 2, n // q + 3))
                  for r in range(q)]
        signs = [0] + [int(v > 0) - int(v < 0) for v in folded[1:]]
        total = sum(abs(v) for v in folded[1:])
        for j in range(n // q + 1, n // q + 4):
            value = 0
            for h, coef in kernel.items():
                a, r = divmod(j * q - h, q)
                value += coef * signs[r] * (-1 if a % 2 else 1)
            check(value == (-1 if j % 2 else 1) * total, "fila", q, n, j)
        results.append(F(total, n ** 2))
    check(results[0] < 1 and results[2] > F(13, 10), "amplitudes", results)
    return ",".join(map(str, results))


def common():
    # W(q) racional positivo en 1..D, con los mismos soportes que en (35).
    # Este cálculo comprueba cancelación, signos y multiplicidades.
    tests = terms = exclusions = repeats = zeros = 0
    for d, n, rows in ((40, 6617, (83, 89)), (64, 28329, (131, 137)),
                       (89, 62323, (179, 181, 191))):
        check((F(d, 2)) ** 3 > n, "tres factores", d)
        ps = [q for q in range(d // 2 + 1, 3 * d // 4 + 1) if prime(q)]
        qs = [q for q in range(d + 1, 2 * d + 1) if prime(q)]
        check(len(qs) >= len(ps) > 0, "parejas", d)
        weight = [d + 1 - a for a in range(d + 1)]

        @lru_cache(None)
        def poly(h):
            return sum(weight[a] * ramanujan(a, h) for a in range(1, d + 1))

        values = Counter()
        refs = Counter()
        rhs = 0
        for p, q in zip(ps, qs):
            for j in range(1, n // (5 * d) + 1):
                if not j % p or any(not j % r for r in rows):
                    exclusions += 1
                    continue
                x, y = p * j, q * j
                for h, s in ((x, 1), (y, -1)):
                    values[h] += s * F(n, 4 * (n - h))
                    refs[h] += 1
                check(poly(x) - poly(y) == p * weight[p],
                      "diferencia", p, q, j)
                rhs += p * weight[p]
                terms += 1
        check(max(refs.values()) <= 2 and max(map(abs, values.values())) <= 1,
              "reutilización", d)
        repeats += sum(a == 2 for a in refs.values())
        for r in rows:
            check(not any(h % r == 0 for h in values), "cero prescrito", r)
            zeros += 1
        lhs = sum(F(n - h, n ** 2) * poly(h) * v for h, v in values.items())
        check(lhs == F(rhs, 4 * n) > 0, "símbolo", d, lhs, rhs)
        tests += 1
    check(exclusions > 0 and repeats > 0, "fronteras", exclusions, repeats)
    return tests, terms, exclusions, repeats, zeros


def trim():
    # En (37) se descartan contribuciones de grado pequeño por separado.
    count = high = 0
    for t in (64, 80, 119):
        thresholds = [F(t, 4 * 2 ** j) for j in range(3)]
        for ds in product(range(0, 96, 3), repeat=3):
            degree = sum(ds)
            if degree <= t:
                continue
            large = 0
            for b, a in zip(thresholds, ds):
                if a > b:
                    large += a
                    high += 1
                    k = int(b) + 1
                    check(a * a * b <= 4 * a * (a - 1) * min(a - 2, 2 * k),
                          "recorte", b, a, k)
            check(degree <= 2 * large, "grados", t, ds, large)
            count += 1
    return count, high


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    try:
        a = aliases(len(sys.argv) > 1)
        print("CONTROL_OK fases", twist(), "fibras", geometry(),
              "contraste", contrast(), "cuartas", a, "filas", row(),
              "común", common(), "cola", trim())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
