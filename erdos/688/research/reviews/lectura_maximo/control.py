"""Revisión B-289. Controles finitos independientes con aritmética exacta."""
from bisect import bisect_left
from fractions import Fraction
from itertools import combinations, product
from math import isqrt
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


ANCHORS = (-3, -2, 2)


def cyclic_patterns():
    # CFZ (12)-(13). Las diferencias no tienen por qué ser todas unidades.
    checked = 0
    for m in (4, 5, 6, 8, 9, 10, 12, 15):
        fibres = [0] * (m*m)
        for xs in product(range(m), repeat=3):
            a = sum(i*x for i, x in zip(ANCHORS, xs)) % m
            d = -sum(xs) % m
            fibres[m*a+d] += 1
            for j in ANCHORS:
                psi = sum((i-j)*x for i, x in zip(ANCHORS, xs) if i != j)
                require((psi-a-j*d) % m == 0, "arista", m, xs, j)
            checked += 1
        require(set(fibres) == {m}, "fibras", m, min(fibres), max(fibres))

    # Al levantar un par no trivial tienen que coincidir los seis índices.
    lifted = 0
    missing = None
    for m in (144, 175, 216, 240):
        width = m // 24
        for a, d in product(range(m), repeat=2):
            if d == 0 or (a-3*d) % m >= width or (a+2*d) % m >= width:
                continue
            ys = [(a+j*d) % m for j in range(-3, 3)]
            if ys[1] >= width:
                if missing is None and a >= width:
                    missing = (m, a, d, tuple(ys))
                continue
            step = ys[1]-ys[0]
            require(step and max(ys) < width and
                    all(y == ys[0]+i*step for i, y in enumerate(ys)),
                    "vuelta cíclica", m, a, d, ys)
            lifted += 1
    require(lifted > 0 and missing is not None, "anclajes", lifted, missing)
    return checked, lifted, missing


def local_factors():
    # Doce formas en seis variables. Cada casilla registra el conjunto
    # exacto de índices que se anulan. Se suman luego todos los superconjuntos.
    forms = []
    for j in ANCHORS:
        i, k = (u for u in ANCHORS if u != j)
        for x, y in product((0, 1), repeat=2):
            forms.append((2*ANCHORS.index(i)+x, i-j, 2*ANCHORS.index(k)+y, k-j))
    h = len(forms)
    bad = dependent = 0
    for p in (5, 7):
        counts = [0] * (1 << h)
        for xs in product(range(p), repeat=6):
            mask = 0
            for r, (i, a, j, b) in enumerate(forms):
                if (31 + 6*(a*xs[i] + b*xs[j])) % p == 0:
                    mask |= 1 << r
            counts[mask] += 1
        direct = sum(t * 4**(h-z.bit_count()) for z, t in enumerate(counts))
        for i in range(h):
            for z in range(1 << h):
                if not (z >> i) & 1:
                    counts[z] += counts[z | (1 << i)]
        expanded = 0
        for z, t in enumerate(counts):
            d = z.bit_count()
            expanded += t * (-3)**d * 4**(h-d)
            if d == 1:
                require(t == p**5, "un cero", p, z, t)
            if p == 5 and d == 2 and t != p**4:
                bad += 1
            if p == 7 and d >= 2:
                require(t <= p**4 and (d > 2 or t == p**4), "menor", p, z, t)
                dependent += int(d == 3 and t > p**3)
        require(direct == expanded, "factor de Euler", p, direct, expanded)
    require(bad and dependent, "dependencias", bad, dependent)
    return 2 << h, bad, dependent


def directions():
    # La proyección de Fourier sobre una recta, incluido cero, se calcula
    # con promedios en fibras. No se evalúan raíces de la unidad.
    cases = points = 0
    for q in (3, 5, 7):
        lines = [(1, j) for j in range(q)] + [(0, 1)]
        coords = list(product(range(q), repeat=2))
        dots = [[(i*r+j*l) % q for r, l in lines] for i, j in coords]
        for positive in combinations(range(q+1), (q+1)//2):
            signs = [1 if k in positive else -1 for k in range(q+1)]
            values = [sum(s for s, d in zip(signs, row) if d == 0) for row in dots]
            fibres = [[0]*q for _ in lines]
            for f, row in zip(values, dots):
                for hist, d in zip(fibres, row):
                    hist[d] += f
            for z, (f, row) in enumerate(zip(values, dots)):
                projection = [hist[d] for hist, d in zip(fibres, row)]
                require(all(g == s*(q*int(d == 0)-1)
                            for g, s, d in zip(projection, signs, row)),
                        "fibras del plano", q, positive, coords[z])
                lhs = sum(projection[k] for k in positive)
                require(2*lhs == q*f+q*q*int(z == 0)-1, "modo cero", q, z, lhs)
                points += 1
            for omitted in range(q+1):
                retained = [k for k in positive if k != omitted]
                gain = Fraction(sum(fibres[k][0] for k in retained), q*q)
                require(gain == Fraction(len(retained)*(q-1), q*q),
                        "pareja sin dirección", q, positive, omitted, gain)
            cases += 1
    return cases, points

def triangle(ys, radius, length):
    prefix = [0]
    for y in ys:
        prefix.append(prefix[-1] + y)

    def evaluate(x):
        first = bisect_left(ys, x-radius+1)
        mid = bisect_left(ys, x)
        last = bisect_left(ys, x+radius)
        return ((radius-x)*(mid-first) + (radius+x)*(last-mid)
                + 2*prefix[mid] - prefix[first] - prefix[last])
    return [evaluate(x) for x in range(1, length+1)]


def contribution(ys, p, n, radius, total):
    classes = [[] for _ in range(p)]
    for y in ys:
        classes[y % p].append(y)
    # Suma directa en la clase. El término constante usa las sumas prefijas.
    result = [p*sum(max(0, radius-abs(x-y)) for y in classes[x % p])-total[x-1]
              for x in range(1, n+1)]
    # Segunda cuenta de (36), incluyendo las ventanas parciales de los extremos.
    freq = [0]*p
    count = squares = energy = 0
    active = set(ys)
    for start in range(2-radius, n+1):
        for x, change in ((start-1, -1), (start+radius-1, 1)):
            if x in active:
                squares += 2*change*freq[x % p]+1
                freq[x % p] += change
                count += change
        energy += p*squares-count**2
    exact = p*sum(len(c)**2 for c in classes)-len(ys)**2
    require(energy == sum(result[y-1] for y in ys)
            and (n+radius-1)*energy >= radius**2*exact,
            "ventanas de (36)", p, energy, exact)
    return result


def selection():
    # n=2^14, u=27/70, v=29/70, alfa=6/7.
    n, radius = 2**14, 2**12
    primes = [p for p in range(2, 64) if 2**27 < p**5 <= 2**29
              and all(p % j for j in range(2, isqrt(p)+1))]
    weights = [Fraction(1, p) for p in primes]
    choices = [a for k in range(len(primes)+1) for a in combinations(range(len(primes)), k)
               if abs(sum(weights[i] for i in a)-sum(weights)/2)**5 * 2**27 <= 1]
    require(len(choices) == 6 and all(choices), "mitades", primes, choices)
    table = []
    sizes = []
    for q in primes:
        ys = [y for y in range(radius, n+2-radius) if y % q == 0]
        sizes.append(len(ys))
        total = triangle(ys, radius, n)
        vals = [contribution(ys, p, n, radius, total) for p in primes]
        by_choice = []
        for a in choices:
            score = sum(abs(sum(row)) for row in zip(*(vals[i] for i in a)))
            by_choice.append(Fraction(score**2, n * len(ys) * radius**4))
        table.append(by_choice)
    before = min(map(max, zip(*table)))
    after = max(map(min, table))
    require(before > Fraction(19, 100)**2 and after < Fraction(3, 200)**2,
            "orden de elección", before, after)
    return tuple(sizes), before, after


def donor_halves():
    # Amplío el ejemplo del autor a todas las cardinalidades. Se reconstituye
    # la multiplicidad de cada donante resolviendo la ecuación de su pendiente.
    primes = []
    multiplicities = []
    for base in (100000159223, 100000265483, 100000342213):
        for d in (-24, -12, -6, 0, 6, 12, 24):
            p = base+d
            if any(p % u == 0 for u in range(2, isqrt(p)+1)):
                continue
            mult = sum(r*d + 12*l == 0 for r in (-2, -1, 1, 2) for l in range(-2, 3))
            require(mult > 0, "pendiente", base, d)
            primes.append(p)
            multiplicities.append(mult)
    require(len(primes) == 12 and sum(multiplicities) == 36,
            "donantes", primes, multiplicities)
    denominator = 1
    for p in primes:
        denominator *= p
    weights = [denominator//p for p in primes]
    counts = [0]*13
    best = [None]*13
    for k in range(13):
        for chosen in combinations(range(12), k):
            diff = abs(2*sum(weights[i] for i in chosen)-sum(weights))
            if diff <= 2*max(weights):
                score = sum(multiplicities[i] for i in chosen)
                counts[k] += 1
                if best[k] is None or score < best[k]:
                    best[k] = score
    require(counts == counts[::-1] and counts[5] > 0 and counts[6] == 924
            and best[5] < best[6] == 12 and not any(counts[:5]),
            "mitades por cardinalidad", counts, best)
    return tuple(counts[5:8]), tuple(best[5:8])


def mixture(linear):
    # Dos soportes, con exactamente un sitio solapado, de paridad par.
    cases = 0
    for k in (4, 8, 16, 32, 64):
        n = 4*k*k
        radius = k*k+1
        left = set()
        right = set()
        for b in range(k):
            start = radius+2*k*b
            left.update((start, start+1))
            right.update((start+2, start+1 if not b else start+3))
        require(len(left) == len(right) == 2*k and len(left & right) == 1
                and all(radius <= x <= n+1-radius for x in left | right),
                "soportes", k, len(left), len(right))
        # Tras la normalización desaparecen los denominadores comunes.
        for a, b in ((12, 5), (4, 3), (3, 4)):
            total = coefficient = raw = cross = 0
            for x in left | right:
                s, h = a*int(x in left), b*int(x in right)
                raw += (s+h)**2
                cross += (-1)**x*(s+h)**2
                mass = (s+h)**2 if linear else s*s+h*h
                total += mass
                coefficient += (-1)**x*mass
            value = Fraction(coefficient, total)
            direct = Fraction(2*a*b, 2*k*(a*a+b*b)+2*a*b)
            require(Fraction(cross, raw) == direct, "término cruzado", k, cross, raw)
            require(value == 0, "mezcla en frecuencia 1/2", k, (a, b), value)
            require(direct > value, "separación", k, direct, value)
            cases += 1
    return cases


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    print("CONTROL_OK mezcla", mixture(bool(sys.argv[1:])), "cíclico", *cyclic_patterns(),
          "factores", *local_factors(), "rectas", *directions(), "orden", *selection(),
          "donantes", *donor_halves())


if __name__ == "__main__":
    main()
