"""B-272. Controles exactos del cubo, las fases por primo y los cuantificadores."""
from fractions import Fraction
from itertools import accumulate, permutations, product
from math import factorial, gcd, isqrt, lcm, prod
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % j != 0 for j in range(2, isqrt(p) + 1))


def squarefree_divisors(bound, forbidden):
    result = {}
    for a in range(1, bound + 1):
        if gcd(a, forbidden) != 1:
            continue
        primes = tuple(p for p in range(2, a + 1) if a % p == 0 and prime(p))
        if prod(primes) == a:
            result[a] = primes
    return result


def sieve():
    # Fórmula de inversión de §4.2 y aplicación del cuadrado ANTES de redondear.
    total = checks = positive = 0
    for shifts in ((0, 2, 6), (0, 6, 30, 36, 60), (0, 4, 10, 12)):
        t = len(shifts)
        bad = prod(range(1, t + 1)) * prod(b - a for a in shifts for b in shifts if b > a)
        for limit in (11, 34, 79, 157):
            factors = squarefree_divisors(limit, bad)

            def main_term(a):
                return prod((Fraction(t, p) for p in factors[a]), start=Fraction(1))

            weights = {a: prod((Fraction(t, p-t) for p in ps), start=Fraction(1))
                       for a, ps in factors.items()}
            mass = sum(weights.values())
            lambdas = {a: ((-1)**len(ps) * sum(v for r, v in weights.items() if r % a == 0)
                           / (mass * main_term(a))) for a, ps in factors.items()}
            require(lambdas[1] == 1, "término central", shifts, limit)
            for a, v in lambdas.items():
                require(abs(v) <= a, "peso de criba", a, v)
                left = sum(lambdas[r] * main_term(r) for r in lambdas if r % a == 0)
                right = (-1)**len(factors[a]) * weights[a] / mass
                require(left == right, "inversión", a, left, right)
            form = sum(va * vb * Fraction(t ** len(set(factors[a] + factors[b])), lcm(a, b))
                       for a, va in lambdas.items() for b, vb in lambdas.items())
            require(form == 1 / mass, "forma principal", shifts, limit, form, mass)
            for q in range(201, 1401):
                n = prod(q + i for i in shifts)
                majorant = sum(v for a, v in lambdas.items() if n % a == 0)**2
                hits = int(all(prime(q + i) for i in shifts))
                require(majorant >= hits, "mayorante", q, shifts, majorant)
                positive += hits
                checks += 1
            total += 1
    require(positive > 0, "formas primas ausentes")
    return total, checks, positive


def cube():
    # Primos y compuestos exactos en [-2,2]^2, con numeradores altos y bajos.
    q, h1, h2 = 10_074_173, 6, 30
    shifts = {(x, y): h1*x + h2*y for x, y in product(range(-2, 3), repeat=2)}
    vertices = {b for b, s in shifts.items() if prime(q + s)}
    require(vertices == set(product((0, 1), repeat=2)), "vértices", sorted(vertices))
    require(len(set(shifts.values())) == len(shifts), "relación corta")
    denominators = prod(q+s for s in shifts.values())
    used = set()
    good = []
    skipped = collisions = comparisons = 0
    for a in range(1, 151):
        if gcd(a, denominators) != 1:
            skipped += 1
            continue
        frequencies = {a * (b0*q - s) % (q*q) for b0 in range(-2, 3)
                       for s in shifts.values() if (b0, s) != (0, 0)}
        require(0 not in frequencies and len(frequencies) == 124, "malla local", a)
        if used.intersection(frequencies):
            collisions += 1
            continue
        good.append(a)
        used.update(frequencies)
        for b, shift in shifts.items():
            ratio = Fraction(a, q + shift)
            linear = Fraction(a*(q - shift), q*q)
            require(prime(ratio.denominator) == (b in vertices), "reducción", a, b)
            distance = (ratio - linear) * q*q
            require(distance == Fraction(a*shift*shift, q + shift), "recíproco", b, a)
            require(0 <= distance < Fraction(1, 10), "distancia reescalada", b, a, distance)
            comparisons += 1
    require(len(good) > 10 and skipped > 0 and collisions > 0, "selección", good)
    oblique = (-1, 1)
    reduced = Fraction(7, q + shifts[oblique])
    require(oblique not in vertices and prime(reduced.denominator),
            "debe importar la coprimalidad", reduced)
    return len(good), skipped, collisions, len(used), comparisons, reduced.denominator


# Enteros gaussianos por pares. La fase j representa i elevado a j.
ROOT = ((1, 0), (0, 1), (-1, 0), (0, -1))


def add_all(values):
    real = imag = 0
    for a, b in values:
        real += a
        imag += b
    return real, imag


def turn(pair, j):
    a, b = pair
    c, d = ROOT[j % 4]
    return a*c - b*d, a*d + b*c


def length2(pair):
    a, b = pair
    return a*a + b*b


def carriers():
    # §11.5. Cuatro ejes de una variable. Se usan solo las condiciones
    # de coprimalidad requeridas en ellos, comprobadas denominador a denominador.
    q = 100_000_217_557
    shifts = (84, 252, 756, 2436)
    coeff = (3, 8, 9, 14)
    residues = [(-r*q) % 4 for r in coeff]
    require(sorted(residues) == list(range(4)), "restos", residues)
    observed = {q + h*b for h in shifts for b in range(-2, 3)}
    require({x for x in observed if prime(x)} == {q} | {q+h for h in shifts},
            "primos por eje")
    seen = set()
    comparisons = grouped = unitary = 0
    for a in (1, 9, 21, 29):
        require(a % 4 == 1 and gcd(a*prod(coeff), prod(observed)) == 1, "numeradores", a)
        for h, r, t in zip(shifts, coeff, residues):
            for b in range(-2, 3):
                p = q+h*b
                exact = Fraction(t*p+a*r, 4*p)
                require(0 < exact < 1 and exact.denominator == p, "reducción", a, r, p)
                linear = Fraction(t*q*q+a*r*(q-h*b), 4*q*q)
                difference = q*q*(exact-linear)
                require(difference == Fraction(a*r*(h*b)**2, 4*p)
                        and 0 <= difference < Fraction(1, 10), "curvatura", a, r, b)
                comparisons += 1
        frequencies = {}
        for i, j, b, c in product(range(4), range(4), range(-1, 2), range(-1, 2)):
            if (i, b) == (j, c):
                continue
            index = [0]*4
            index[i] += coeff[i]*b
            index[j] -= coeff[j]*c
            b0 = coeff[i] - coeff[j]
            term = b0*q - sum(x*y for x, y in zip(index, shifts))
            f = ((residues[i]-residues[j])*q*q + a*term) % (4*q*q)
            require(f and f not in seen, "choque entre bloques", a, f)
            if f in frequencies:
                require(frequencies[f] == (b0, index), "índices de un choque", f, a)
                grouped += 1
            frequencies[f] = b0, index
        seen.update(frequencies)
    for i, j in product(range(4), repeat=2):
        covariance = add_all(ROOT[((i-j)*t) % 4] for t in residues)
        require(covariance == (4*int(i == j), 0), "covarianza de celdas", i, j)
        unitary += 1
    require(grouped > 0, "faltan coincidencias dentro del bloque")
    return comparisons, len(seen), grouped, unitary


def torus():
    # Mallas finitas. Sin dividir por la raíz del número de vértices.
    tests = profiles = strict = nonzero = 0
    for k, phases in ((2, range(4)), (3, (0, 2))):
        vertices = list(product((0, 1), repeat=k))
        grid = list(product(range(4), repeat=k))
        table = [[sum(a*b for a, b in zip(row, point)) % 4 for row in vertices]
                 for point in grid]
        coherent = [add_all(ROOT[j] for j in row) for row in table]
        energy = [length2(x) for x in coherent]
        ordered = list(accumulate(sorted(energy, reverse=True)))
        require(ordered[-1] == len(grid) * len(vertices), "Parseval", k)
        for threshold in sorted(set(energy))[1:]:
            clipped = [x if v >= threshold else (0, 0) for x, v in zip(coherent, energy)]
            mass = sum(map(length2, clipped))
            for j in range(len(vertices)):
                coefficient = add_all(turn(x, -row[j]) for x, row in zip(clipped, table))
                require(coefficient[1] == 0 and coefficient[0] * len(vertices) == mass,
                        "coeficiente de la proyección", k, threshold, j, coefficient)
                tests += 1
            nonzero += int(any(add_all(turn(x, -j*point[0]) for point, x in zip(grid, clipped))
                               != (0, 0) for j in (2, 3)))
        for pattern in product(phases, repeat=len(vertices)):
            values = [add_all(ROOT[(w+z) % 4] for w, z in zip(pattern, row)) for row in table]
            current = list(accumulate(sorted(map(length2, values), reverse=True)))
            require(current[-1] == ordered[-1], "energía con fases", k, pattern)
            require(all(x <= y for x, y in zip(current, ordered)),
                    "sumas parciales de energías", k, pattern)
            profiles += 1
            strict += int(current != ordered)
    require(strict > 0 and nonzero > 0, "perfiles recortados", strict, nonzero)
    return tests, profiles, strict, nonzero


def phases_and_order(swap):
    # N² por los coeficientes del núcleo de B-270. n=170 y tres sitios interiores.
    n, size = 170, 53
    primes = (3, 5, 7)
    outputs = (80, 81, 82)
    positions = tuple(range(74, 82))
    require(all(size <= x <= n+1-size for x in outputs), "borde")
    kernels = [[[(size - abs(x-y))*((p if (x-y) % p == 0 else 0)-1)
                 for y in positions] for p in primes] for x in outputs]
    # Contrastar el adjunto con fases complejas usando solo productos de enteros.
    dual = 0
    for phases in product(range(4), repeat=len(primes)):
        kernel = [[add_all(turn((row[j], 0), s) for s, row in zip(phases, rows))
                   for j in range(len(positions))] for rows in kernels]
        adjoint = [[add_all(turn((row[j], 0), -s) for s, row in zip(phases, rows))
                    for rows in kernels] for j in range(len(positions))]
        for c in range(4):
            f = [(y*y+c*y+1) % 4 for y in positions]
            g = [(x*x+x*c+2) % 4 for x in outputs]
            left = add_all(turn(add_all(turn(value, fj) for value, fj in zip(row, f)), -gi)
                           for row, gi in zip(kernel, g))
            right = add_all(turn(add_all(turn(value, gi) for value, gi in zip(row, g)), -fj)
                            for row, fj in zip(adjoint, f))
            require(left == (right[0], -right[1]), "adjunto", phases, c)
            dual += 1

    signs = list(product((-1, 1), repeat=len(primes)))
    maxima = [0] * len(signs)
    best_fixed = moments = 0
    for f in product((-1, 1), repeat=len(positions)):
        rows = [[sum(a*b for a, b in zip(row, f)) for row in matrix] for matrix in kernels]
        sites = []
        for v in rows:
            squares = [sum(a*b for a, b in zip(v, beta))**2 for beta in signs]
            energy = sum(a*a for a in v)
            require(sum(squares) == len(signs)*energy, "segundo momento", f, v)
            fourth = len(signs)*(3*energy*energy - 2*sum(a**4 for a in v))
            require(sum(a*a for a in squares) == fourth, "cuarto momento", f, v)
            sites.append(squares)
            moments += 1
        chosen_site = [max(col) for col in zip(*sites)]
        best_fixed = max(best_fixed, sum(chosen_site))
        maxima = [max(v, w) for v, w in zip(maxima, chosen_site)]

    # Segunda cuenta sin enumerar las entradas. Cada fila cobra su norma uno.
    direct = [max(sum(abs(sum(a*b for a, b in zip(col, beta))) for col in zip(*matrix))**2
                  for matrix in kernels) for beta in signs]
    adaptive = best_fixed if swap else sum(maxima)
    require(adaptive == sum(direct), "máximo de entrada tras los signos", adaptive, sum(direct))
    require(maxima == direct and best_fixed < adaptive, "separación estricta", best_fixed, adaptive)
    return dual, moments, best_fixed, adaptive


def margins():
    # Acotar (38) por racionales sin convertir a coma flotante.
    def atan_sum(den, degree):
        return sum(Fraction((-1)**j, (2*j+1)*den**(2*j+1)) for j in range(degree+1))

    lo_pi, hi_pi = [4*(atan_sum(2, j)+atan_sum(3, j)) for j in (7, 8)]
    require(Fraction(314, 100) < lo_pi < hi_pi < Fraction(22, 7), "pi", lo_pi, hi_pi)
    x = Fraction(51, 20)
    lo, hi = [sum((-x*x/2)**j / factorial(j) for j in range(d+1)) for d in (21, 22)]
    require(0 < lo < hi and x*x < 2*21, "Taylor decreciente")
    mills = (8+9*x*x+x**4) / (15*x+10*x**3+x**5)
    early = (2+x*x) / (3*x+x**3)
    target = Fraction(540, 100000)
    require((hi*mills)**2 < 2*lo_pi*target**2, "cola normal superior")
    require((lo*early)**2 > 2*hi_pi*target**2, "el tercer término no basta")
    t = Fraction(1, 184)
    low = t-t*t/2
    high = low+t**3/3
    require(Fraction(542, 100000) < low < high < Fraction(5421, 1000000), "masa", low, high)
    lower = Fraction(546, 100000)
    require(lo*lo > 16*hi_pi*lower**2 and lower > Fraction(1007, 1000)*high,
            "margen de las listas", lower)
    x = Fraction(11, 5)
    shift = 4-x*x/2
    require(shift > 0 and (2*x*(1+shift+shift**2/2))**2 > 2*hi_pi*(1+x*x)**2,
            "cola para soporte real")
    return "540/100000", str(lower), str(Fraction(1007, 1000))


def rounding(matrix, cost, scale):
    # Ciclo bipartito de entradas fraccionarias con escala entera común.
    n = len(matrix)
    steps = 0
    while True:
        graph = [[] for _ in range(2*n)]
        for i, row in enumerate(matrix):
            for j, value in enumerate(row):
                if 0 < value < scale:
                    graph[i].append(n+j)
                    graph[n+j].append(i)
        active = [u for u, adj in enumerate(graph) if adj]
        if not active:
            return steps
        require(all(len(graph[u]) >= 2 for u in active), "grado residual", graph)
        u = active[0]
        path = []
        while u not in path:
            choices = [v for v in graph[u] if not path or v != path[-1]]
            path.append(u)
            u = choices[0]
        cycle = path[path.index(u):] + [u]
        edges = [(min(a, b), max(a, b)-n) for a, b in zip(cycle, cycle[1:])]
        require(len(edges) >= 4 and len(edges) % 2 == 0, "ciclo", edges)
        change = sum((-1)**k * cost[i][j] for k, (i, j) in enumerate(edges))
        sign = 1 if change >= 0 else -1
        moves = [(i, j, sign*(-1)**k) for k, (i, j) in enumerate(edges)]
        step = min(scale-matrix[i][j] if s > 0 else matrix[i][j] for i, j, s in moves)
        for i, j, s in moves:
            matrix[i][j] += s*step
        steps += 1
        require(steps <= n*n and step > 0, "fin del redondeo", steps, step)


def lists():
    # Contrastar con todas las permutaciones de siete sitios.
    n = 7
    trials = steps = better = 0
    for m in (1, 2, 4, 6):
        for c in range(3):
            values = [ROOT[(i*c+i*i) % 4] if i < m else ROOT[(i+2*c) % 4] for i in range(n)]
            vec = [((i*i+3*i*c) % 11-5, (i**3+c) % 7-3) for i in range(n)]
            cost = [[a*x+b*y for x, y in vec] for a, b in values]
            base = [sum(row[j] for row in cost[m:]) for j in range(n)]
            weight = [[0]*n for _ in range(n)]
            formula = m*sum(base)
            for i in range(m):
                choices = [(n-m)*cost[i][j]-base[j] for j in range(n)]
                selected = sorted(range(n), key=choices.__getitem__, reverse=True)[:m]
                formula += sum(choices[j] for j in selected)
                for j in selected:
                    weight[i][j] = n-m
            scale = m*(n-m)
            for j in range(n):
                slack = scale - sum(row[j] for row in weight[:m])
                require(slack >= 0 and slack % (n-m) == 0, "capacidad", slack)
                for i in range(m, n):
                    weight[i][j] = slack // (n-m)
            initial = sum(weight[i][j]*cost[i][j] for i in range(n) for j in range(n))
            require(initial == formula, "fórmula de cuotas", initial, formula)
            steps += rounding(weight, cost, scale)
            require(all(sum(row) == scale for row in weight)
                    and all(sum(col) == scale for col in zip(*weight))
                    and all(v in (0, scale) for row in weight for v in row), "permutación", weight)
            final = sum(weight[i][j]*cost[i][j] for i in range(n) for j in range(n))
            optimal = scale*max(sum(cost[i][j] for i, j in enumerate(perm))
                                for perm in permutations(range(n)))
            require(initial <= final <= optimal, "objetivo lineal", initial, final, optimal)
            trials += 1
            better += int(final > initial)
    require(better > 0, "debe haber una mejora por ciclos")
    return trials, steps, better


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    a = sieve()
    b = cube()
    z = carriers()
    c = torus()
    e = margins()
    r = lists()
    d = phases_and_order(bool(sys.argv[1:]))
    print("CONTROL_OK criba", *a, "cubo", *b, "portadoras", *z,
          "toro", *c, "signos", *d,
          "márgenes", *e, "listas", *r)


if __name__ == "__main__":
    main()
