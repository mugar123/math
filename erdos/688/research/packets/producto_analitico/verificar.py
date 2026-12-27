"""Proyecciones de productos finitos y lecturas de clases en B-282."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import sys


class Violation(Exception):
    pass


def check(ok, *msg):
    if not ok:
        raise Violation(*msg)


@dataclass(frozen=True)
class Z:
    """Racionales de Gauss. La aritmética de las componentes es exacta."""
    x: F = F(0)
    y: F = F(0)

    def __add__(self, a):
        return Z(self.x + a.x, self.y + a.y)

    def __sub__(self, a):
        return Z(self.x - a.x, self.y - a.y)

    def __mul__(self, a):
        return Z(self.x * a.x - self.y * a.y, self.y * a.x + self.x * a.y)

    def cnj(self):
        return Z(self.x, -self.y)

    def norm2(self):
        return self.x ** 2 + self.y ** 2

    def __truediv__(self, a):
        d = a.norm2()
        check(d != 0, "denominador")
        v = self * a.cnj()
        return Z(F(v.x, d), F(v.y, d))


ONE = Z(F(1))


def eval_zero(x, j, t):
    return Z(x - j) / Z(x - j, t)


def matrix_energy(holes, extra, t):
    """Ecuación (2) por eliminación hermítica. Aquí t=2h."""
    values = []
    for y in holes:
        v = ONE
        for j in extra:
            v = v * eval_zero(y, j, t)
        values.append(v - ONE)
    mat = [[Z(0, t) / Z(y - x, t) for x in holes] + [v]
           for y, v in zip(holes, values)]
    mat.append([v.cnj() for v in values] + [Z(len(extra))])
    while len(mat) > 1:
        row = mat[0]
        check(row[0].y == 0 and row[0].x > 0, "pivote")
        mat = [[b - line[0] * a / row[0] for a, b in zip(row[1:], line[1:])]
               for line in mat[1:]]
    check(mat[0][0].y == 0, "imaginaria")
    return mat[0][0].x


def pole_energy(holes, extra, t):
    """Retirar un cero repetido por vez. Polos inferiores solo en huecos."""
    coeff = {}
    for y in holes:
        z = Z(0, -t)
        for x in holes:
            if x != y:
                z = z * Z(y - x, -t) / Z(y - x)
        coeff[y] = z
    out = F(0)
    for j in extra:
        v = ONE
        for y in holes:
            v = v + coeff[y] / Z(j - y, t)
            coeff[y] = coeff[y] * Z(y - j) / Z(y - j, -t)
        out += v.norm2()
    return out


def energies(mut):
    cases = repeated = full = reverse = 0
    for ds in product(range(4), repeat=4):
        holes = [x for x, d in enumerate(ds) if not d]
        extra = [x for x, d in enumerate(ds) for _ in range(max(d - 1, 0))]
        for t in (F(1), F(2, 5), F(9, 4)):
            e1 = matrix_energy(holes, extra, t)
            seq = list(dict.fromkeys(extra)) if mut else extra
            e2 = pole_energy(holes, seq, t)
            check(e1 == e2, "multiplicidad", ds, t, e1, e2)
            check((e1 > 0) == bool(extra) and 0 <= e1 <= len(extra),
                  "cotas", ds, t)
            check((e1 == len(extra)) == (not holes or not extra),
                  "caso de igualdad", ds, t)
            if extra != list(reversed(extra)):
                e3 = pole_energy(holes, reversed(extra), t)
                check(e1 == e3, "orden de ceros", ds, t)
                reverse += 1
            cases += 1
            repeated += int(len(extra) > len(set(extra)))
            full += int(not holes)
    return cases, repeated, full, reverse


def root(i):
    return [ONE, Z(0, -1), Z(-1), Z(0, 1)][i % 4]


def harmonics():
    """Coeficiente de e(-(m+a/4)x) tras extraer r^(m+a/4).
    Comparamos la convolución y los residuos. Guardamos el término
    constante y el coeficiente de 1/(2 pi) por separado.
    """
    pairs = diagonal = removed = 0
    for t in (F(1, 2), F(1), F(11, 4)):
        for j, k in product(range(-4, 5), repeat=2):
            d = j - k
            for a in range(5):
                phase_j = root(a * j)
                phase_k = root(a * k)
                base = None
                for m in (0, 1, 2, 5):
                    s = Z(m + F(a, 4))
                    # En frecuencia cortamos en cero y s.
                    left = phase_k / Z(t, -d)
                    right = phase_j / Z(t, d)
                    if d:
                        value = Z()
                        coeff = left + right + (phase_j - phase_k) / Z(0, -d)
                        # Evaluación en los polos j-ih y k-ih.
                        res = (Z(t) * phase_j / Z(d * d, -t * d)
                               + Z(t) * phase_k / Z(d * d, t * d))
                        const = Z()
                    else:
                        value = s * phase_k
                        coeff = left + right
                        # Residuo en un polo doble.
                        const = phase_j * s
                        res = Z(2) * phase_j / Z(t)
                    check((value, coeff) == (const, res), "residuos", t, j, k, a, m)
                    if not m:
                        base = value, coeff
                        continue
                    check(value - base[0] == Z(m * (j == k)) * phase_j
                          and coeff == base[1], "cancelación", j, k, a, m)
                    pairs += 1
                    diagonal += int(j == k)
                    removed += int(j != k)
    return pairs, diagonal, removed


def all_classes(n, primes, labels):
    return [sum(int(x % p == z) for p, z in zip(primes, labels))
            for x in range(1, n + 1)]


def readings(n, qs, g):
    """Acumular fases inversas como polinomios módulo 1 + ... + z^(q-1)."""
    scores = {}
    for q in qs:
        accum = [0] * q
        for j, x in enumerate(g, 1):
            accum[j % q] += x
        freqs = []
        for l in range(1, q):
            a = [0] * q
            for i, t in enumerate(accum):
                a[(-l * i) % q] += t
            freqs.append(a)
        for b in range(q):
            a = [0] * q
            for l, poly in enumerate(freqs, 1):
                for i, t in enumerate(poly):
                    a[(i + b * l) % q] += t
            score = a[0] - a[-1]
            check(all(x == a[-1] for x in a[1:]), "raíces", n, q, b)
            direct = q * sum(g[j - 1] for j in range(1, n + 1) if j % q == b)
            check(score + sum(g) == direct, "lectura", n, q, b)
            scores[q, b] = score
    return scores


def rows():
    seen = distinct = options = labels = whole = 0
    for n, ps, qs in ((137, (2, 3), (5, 7)), (210, (2, 3), (5, 7)),
                      (154, (2, 7), (3, 5)), (499, (3, 5), (7, 11))):
        fractions = sorted(F(l, q) for q in qs for l in range(1, q))
        check(min(b - a for a, b in zip(fractions, fractions[1:])) >= F(1, n),
              "separación", n)
        extensions = [(ls, all_classes(n, qs, ls))
                      for ls in product(*(range(q) for q in qs))]
        for initial in product(*(range(p) for p in ps)):
            d = all_classes(n, ps, initial)
            g = [max(0, j - 1) for j in d]
            u = [j - k for j, k in zip(d, g)]
            scores = readings(n, qs, g)
            best = sum(max(F(scores[q, b], q) for b in range(q)) for q in qs)
            opts = []
            labels += len(scores)
            for ls, dq in extensions:
                eg = sum(a * b for a, b in zip(g, dq))
                val = sum(F(scores[q, b], q) for q, b in zip(qs, ls))
                opts.append(val)
                check(eg == val + sum(F(sum(g), q) for q in qs),
                      "opciones", n, initial, ls)
                pay = sum(j * k for j, k in zip(u, dq))
                check(sum(j * k for j, k in zip(d, dq)) - eg == pay,
                      "cruces", n, initial, ls)
                overlap = sum(max(j + k - 1, 0) for j, k in zip(d, dq))
                reps = sum(max(j - 1, 0) for j in dq)
                check(pay <= overlap - sum(g) <= pay + reps,
                      "unión", n, initial, ls)
                if n == 210:
                    check(sum(j * k for j, k in zip(d, dq))
                          == n * sum(F(1, p) for p in ps)
                          * sum(F(1, q) for q in qs), "período", initial, ls)
                    whole += 1
                seen += 1
                distinct += int(pay < overlap - sum(g))
            check(max(opts) == best, "máximo", n, initial)
            options += 1
    check(distinct > 0 and whole > 0, "extremos")
    return seen, distinct, options, labels, whole


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    try:
        cases = energies(len(sys.argv) > 1)
        print("CONTROL_OK proyecciones", cases, "polos", harmonics(),
              "lectura", rows())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
