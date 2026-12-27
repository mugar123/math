"""Control racional independiente de B-282 y del anexo de lectura_analitica."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial
import sys


class Violation(Exception):
    pass


def check(ok, *message):
    if not ok:
        raise Violation(*message)


@dataclass(frozen=True)
class Gaussian:
    real: F = F(0)
    imag: F = F(0)

    def bar(self):
        return Gaussian(self.real, -self.imag)

    def size(self):
        return self.real**2 + self.imag**2

    def __add__(self, other):
        return Gaussian(self.real + other.real, self.imag + other.imag)

    def __neg__(self):
        return Gaussian(-self.real, -self.imag)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        a, b = self.real, self.imag
        c, d = other.real, other.imag
        return Gaussian(a*c - b*d, a*d + b*c)

    def __truediv__(self, other):
        sq = other.size()
        check(sq > 0, "denominador nulo")
        z = self * other.bar()
        return Gaussian(F(z.real, sq), F(z.imag, sq))

    def power(self, k):
        z = ONE
        for _ in range(k):
            z = z * self
        return z


ZERO, ONE, I = Gaussian(), Gaussian(1), Gaussian(0, 1)


def det(rows):
    total = ZERO
    for order in permutations(range(len(rows))):
        inv = sum(b < a for j, a in enumerate(order) for b in order[j+1:])
        term = Gaussian((-1)**inv)
        for row, i in zip(rows, order):
            term = term * row[i]
        total = total + term
    return total


def schur(holes, g, t):
    """Cociente de dos determinantes por permutaciones. t = 2h."""
    mat, v = [], []
    for y in holes:
        mat.append([Gaussian(0, t) / Gaussian(y-x, t) for x in holes])
        val = ONE
        for x, mult in g.items():
            val = val * (Gaussian(y-x) / Gaussian(y-x, t)).power(mult)
        v.append(val - ONE)
    den = det(mat)
    check(den.imag == 0 and den.real > 0, "Gram", holes, t)
    aug = [row + [z] for row, z in zip(mat, v)]
    aug.append([z.bar() for z in v] + [Gaussian(sum(g.values()))])
    return det(aug) / den


def polar_part(holes, g, t):
    """Coeficientes de Laurent de F en cada j+ih por división local de series."""
    coefs = {}
    for j, m in g.items():
        # Expandir (z-j-ih)^m F(z) a orden m-1.
        top, bottom = [ONE] + [ZERO]*(m-1), [ONE] + [ZERO]*(m-1)

        def factor(poly, value):
            # Multiplica por value + (z-j-ih).
            for a in range(m-1, -1, -1):
                poly[a] = poly[a]*value + (poly[a-1] if a else ZERO)

        for y in holes:
            factor(top, Gaussian(j-y))
            factor(bottom, Gaussian(j-y, t))
        for x, k in g.items():
            for _ in range(k):
                factor(top, Gaussian(j-x, t))
                if j != x:
                    factor(bottom, Gaussian(j-x))
        quotient = []
        for a in range(m):
            rest = sum((quotient[b]*bottom[a-b] for b in range(a)), ZERO)
            quotient.append((top[a] - rest) / bottom[0])
            coefs[j, m-a] = quotient[-1]
    return coefs


def laurent_energy(holes, g, t):
    # Cerrar N(z) conjugado(N(conjugado z)) arriba para la parte polar superior N.
    total = ZERO
    coefs = polar_part(holes, g, t)
    for (j, m), a in coefs.items():
        for (k, l), b in coefs.items():
            scale = (-1)**(m-1) * comb(m+l-2, m-1)
            total = total + a*b.bar()*Gaussian(scale)/Gaussian(j-k, t).power(m+l-1)
    return I*total/Gaussian(t)


def projections():
    cases = repeated = holes_and_repeated = 0
    for degrees in product((0, 1, 2, 4), repeat=3):
        data = dict(zip((-3, -2, 5), degrees))
        holes = [x for x in data if data[x] == 0]
        g = {x: d-1 for x, d in data.items() if d >= 2}
        for t in (F(1), F(4, 3), F(10, 7)):
            energy = laurent_energy(holes, g, t)
            check(energy == schur(holes, g, t), "(2)", degrees, t, energy)
            check(energy.imag == 0 and 0 <= energy.real <= sum(g.values()),
                  "(1)", degrees, t)
            check((energy.real == 0) == (not g), "nulidad", degrees, t)
            check((energy.real == sum(g.values())) == (not g or not holes),
                  "igualdad", degrees, t)
            cases += 1
            repeated += int(4 in degrees)
            holes_and_repeated += int(4 in degrees and bool(holes))
    return cases, repeated, holes_and_repeated


def discrete_four(values, k):
    return sum((Gaussian(d)*I.power((-j*k) % 4) for j, d in enumerate(values)), ZERO)


def periodic():
    """Cuadrado de la fase periodizada a paso 4. a = exp(-2 pi h/4)."""
    count = 0
    for data in ((1, 1, 1, 1), (2, 0, 3, 5), (0, 0, 0, 9), (3, 2, 1, 0)):
        ft = [discrete_four(data, l) for l in range(4)]
        for a in (F(1, 2), F(3, 4)):
            def coefficient(p):
                # Convolución de a^|l| ft[l]/4 consigo misma, sin truncar las colas.
                middle = sum((ft[l % 4]*ft[(p-l) % 4] for l in range(p+1)), ZERO)
                tail = sum((ft[-l % 4]*ft[(p+l) % 4]*Gaussian(a**(2*l))
                            for l in range(1, 5)), ZERO)
                return (middle + Gaussian(2)*tail/Gaussian(1-a**8))*Gaussian(a**p/16)
            for k, m in product(range(5), (1, 2, 7)):
                delta = coefficient(k+4*m) - Gaussian(a**(4*m))*coefficient(k)
                direct = discrete_four([d*d for d in data], k)*Gaussian(m*a**(k+4*m)/4)
                check(delta == direct, "(27) con origen móvil", data, a, k, m)
                count += 1
    return count


def sampling(mut):
    """Errores coherentes de 1/(q-1) en cada frecuencia no nula."""
    total_norm = total_score = F(0)
    count = 0
    for q in (3, 5, 11, 23, 101):
        err = F(1, q-1)
        # En b=0 suman uno. Las otras filas se evalúan por la suma de las raíces.
        rows = [F(1)] + [-err]*(q-1)
        divisor = q*q if mut else q
        measured = sum(x*x for x in rows) / divisor
        wanted = (q-1)*err**2
        check(measured == wanted, "(38) Parseval", q, "divisor", divisor, measured, wanted)
        actual = [F(0)]*q
        actual[1] = F(1, 2)
        corrupted = [a+b for a, b in zip(actual, rows)]
        check(actual.index(max(actual)) == 1 and corrupted.index(max(corrupted)) == 0,
              "ganador", q)
        total_norm += measured
        total_score += max(rows)/q
        count += q
    check(total_score**2 <= total_norm*total_score, "Cauchy ponderado")
    # Con el mismo b para ambos grupos, la suma de signos opuestos vale cero.
    signs = ((1, -1), (-1, 1))
    check(max(map(sum, zip(*signs))) == 0 and sum(map(max, signs)) == 2, "orden")
    return count, str(total_score), str(total_norm)


def degree(n, family, choices):
    return [sum(int(j % p == b) for p, b in zip(family, choices))
            for j in range(1, n+1)]


def options():
    cases = roots = empty = ties = 0
    for n, ps, qs in ((121, (2, 3, 7), (5, 11)), (127, (3, 5), (2, 7)),
                      (60, (2, 3), ()), (210, (2, 3), (5, 7))):
        s, t = (sum((F(1, p) for p in family), F(0)) for family in (ps, qs))
        alpha = t/s
        extensions = [(ls, degree(n, qs, ls)) for ls in product(*(range(q) for q in qs))]
        freqs = sorted(F(l, q) for q in qs for l in range(1, q))
        check(all((b-a)*n >= 1 for a, b in zip(freqs, freqs[1:])), "separación", n)
        for choices in product(*(range(p) for p in ps)):
            d = degree(n, ps, choices)
            g = [max(x-1, 0) for x in d]
            u = [int(x > 0) for x in d]
            w = F(sum(g), n)
            res_a = F(sum(x*(x-1) for x in d), n) - s*s
            scores = {q: [F(q*sum(g[(b-1) % q::q]), n) - w for b in range(q)]
                      for q in qs}
            each_best = sum((max(row)/q for q, row in scores.items()), F(0))
            joint = []
            for labels, other in extensions:
                price = sum((scores[q][b]/q for q, b in zip(qs, labels)), F(0))
                joint.append(price)
                x = [max(y-1, 0) for y in other]
                wx = F(sum(x), n)
                union = F(sum(max(a+b-1, 0) for a, b in zip(d, other)), n)
                mix = F(sum(a*b for a, b in zip(d, other)), n) - s*t
                res_b = F(sum(y*(y-1) for y in other), n) - t*t
                check(abs(mix)*n <= len(ps)*len(qs), "CRT", n, choices, labels)
                cost = F(sum(a*b for a, b in zip(u, other)), n)
                check(cost == s*t+mix-price-w*t, "lectura sin cero", n, choices, labels)
                check(cost <= union-w <= cost+wx, "soporte", n, choices, labels)
                lost = F(sum(a for a, b in zip(g, other) if b), n)
                direct = F(sum((a*alpha.numerator-b*alpha.denominator)**2
                               for a, b in zip(g, x)), n*alpha.denominator**2)
                identity = (2*alpha*(cost-mix+lost) - wx - alpha**2*w
                            + res_b + alpha**2*res_a)
                check(identity == direct, "estabilidad", n, choices, labels)
                check((s*t+mix-cost-lost)**2 <= (s*s+res_a-w)*(t*t+res_b-wx),
                      "Cauchy con restos", n, choices, labels)
                cases += 1
                roots += int(any(q*q == n for q in qs))
                empty += int(not qs)
            check(max(joint) == each_best, "(40)", n, choices)
            ties += int(joint.count(each_best) > 1)
    check(min(roots, empty, ties) > 0, "fronteras")
    return cases, roots, empty, ties


def beta(t):
    if abs(t) >= 1:
        return ZERO
    return Gaussian(1-abs(t)) / Gaussian(1-abs(t), t)


def interpolation():
    count = groups = 0
    for q in range(2, 43):
        for l in range(q+1):
            t = F(l, q)
            a, b = beta(t), beta(t-1)
            check(a+b == ONE and a.size()+b.size() == 1, "réplicas", l, q)
            check(beta(-t) == a.bar(), "perfil real", l, q)
            count += 1
    for data in ((2, 0, 4, 1), (0, 1, 0, 9), (3, 2, 1, 0)):
        series = {l: discrete_four(data, l)*beta(F(l, 4))/Gaussian(4) for l in range(-3, 4)}
        for j in range(4):
            value = sum((z*I.power((j*l) % 4) for l, z in series.items()), ZERO)
            check(value == Gaussian(data[j]), "interpolación", data, j)
        norm = sum(z.size() for z in series.values())
        check(norm == F(sum(x*x for x in data), 4), "isometría", data)
        # Un único modo portador traslada el espectro a frecuencias positivas.
        for other in (tuple(2*x for x in data), (0, 3, 1, 0)):
            second = {l: discrete_four(other, l)*beta(F(l, 4))/Gaussian(4) for l in series}
            target = Gaussian(F(sum(x*y for x, y in zip(data, other)), 4))
            diff = sum((second[l] - Gaussian(2)*series[l]).size() for l in series)
            for mask in range(64):
                pieces = [[]]
                for i, l in enumerate(series):
                    if i and mask & (1 << (i-1)):
                        pieces.append([])
                    pieces[-1].append(l)
                corr, loss = ZERO, F(0)
                for piece in pieces:
                    energy = sum(series[l].size() for l in piece)
                    v = sum((series[l]*second[l].bar() for l in piece), ZERO)
                    corr = corr + v
                    if energy:
                        loss += (v - Gaussian(2*energy)).size()/energy
                    else:
                        check(v == ZERO, "grupo vacío")
                check(corr == target and loss <= diff, "alineación", data, other, mask)
                groups += 1
    return count, groups


def numbers():
    a, terms = F(8, 17), 25
    lo = 2*sum(a**(2*j+1)/(2*j+1) for j in range(terms))-1
    hi = lo + 2*a**(2*terms+1)/((2*terms+1)*(1-a*a))
    check(F("0.02165124753198") < lo < hi < F("0.021651248"), "logaritmo")
    u = F("0.368")
    check(u*sum(F(1, factorial(i)) for i in range(10)) > 1, "corte")
    for v in (F("0.370"), F(3, 8), F(3, 7)):
        exponent = (3*v-1)/2
        check(exponent+u-v > 0 and exponent <= 1-2*v, "potencia", v)
    check((3*F(43, 100)-1)/2 > 1-2*F(43, 100), "fuera del rango")
    return "umbral y exponentes"


def main(args):
    if args not in ([], ["--self-test"]):
        return 2
    try:
        sample = sampling(bool(args))
        print("CONTROL_OK", "Laurent", projections(), "fase", periodic(),
              "errores", sample, "opciones", options(), "grupos", interpolation(), numbers())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
