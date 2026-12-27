"""B-272. Ensayos independientes con enteros y racionales, sin datos externos."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, lcm, prod
import sys


def check(ok, *why):
    if not ok:
        print("VIOLATION:", *why)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p) + 1))


def square(xy):
    x, y = xy
    return x*x + y*y


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]


def sum2(pairs):
    x = y = 0
    for a, b in pairs:
        x += a
        y += b
    return x, y


def margins():
    # Identidad de Machin. El último término tomado es negativo o positivo.
    def atan(n, m):
        return sum(Q((-1)**j, n**(2*j+1)*(2*j+1)) for j in range(m+1))

    lo = 16*atan(5, 15) - 4*atan(239, 16)
    hi = 16*atan(5, 16) - 4*atan(239, 15)
    check(3 < lo < hi < Q(22, 7), "intervalo de pi")

    def radical(x):
        r = 10**17
        h = isqrt(x.numerator*r*r // x.denominator)
        return Q(h, r), Q(h+1, r)

    def series(t, n, integrated=False):
        return sum((-t)**j / (factorial(j)*(2*j+1 if integrated else 1))
                   for j in range(n+1))

    # Integración término a término en [0,x]. El resto tiene el signo siguiente.
    def tail(x):
        t = x*x/2
        a = x*series(t, 25, True)
        b = x*series(t, 26, True)
        return Q(1, 2)-b/radical(2*lo)[0], Q(1, 2)-a/radical(2*hi)[1]

    x = Q(51, 20)
    p0, p1 = tail(x)
    cost0 = series(x*x/2, 25)/(4*radical(hi)[1])
    cost1 = series(x*x/2, 26)/(4*radical(lo)[0])
    check(Q(5386, 10**6) < p0 < p1 < Q(5387, 10**6), "cola de celda")
    check(Q(5462, 10**6) < cost0 < cost1 < Q(5463, 10**6), "densidad")
    s0 = sum(Q(2, (2*j+1)*369**(2*j+1)) for j in range(3))
    s1 = s0 + Q(2, 369**7)/(1-Q(1, 369**2))
    check(Q(542, 10**5) < s0 < s1 < Q(5421, 10**6)
          and Q(1007, 1000)*s1 < Q(546, 10**5), "masa de la banda")
    check(s1 < series(Q(4), 25) < series(Q(4), 26) < 2*tail(Q(11, 5))[0],
          "soporte real")
    log2lo = 2*sum(Q(1, (2*j+1)*3**(2*j+1)) for j in range(4))
    check(1-log2lo < 1/hi and 3*(1-log2lo)**2*hi**2 < 4, "umbrales básicos")
    # Chebyshev y Cauchy para el coste de completar la lista en (40).
    bad = (Q(1, 10**5)**-2+3**2)/10**24
    eps = Q(1, 10**5)
    check(Q(540, 10**5)-p1 > eps and bad/2 < Q(1, 10**7)**2
          and (1-eps)*(1-2*eps)*(cost0-Q(1, 10**7)) > Q(546, 10**5),
          "pérdidas de celda")
    return "5386..5387", "5462..5463"


def sieve():
    # Construcción de la matriz por enumeración de raíces, sin suponer g([a,b]).
    shifts = (0, 24, 216, 240, 432)
    t = len(shifts)
    bad = factorial(t)*prod(v-u for u, v in combinations(shifts, 2))
    basis = (7, 11, 13, 19)
    check(gcd(prod(basis), bad) == 1, "criba, primos prohibidos")
    factors = {prod(b): b for k in range(5) for b in combinations(basis, k)}
    indices = sorted(d for d in factors if d <= 170)
    gram = {}
    for d, ps in factors.items():
        count = sum(prod(x+s for s in shifts) % d == 0 for x in range(d))
        check(count == t**len(ps), "raíces", d, count)
        gram[d] = Q(count, d)
    check(len({s % 5 for s in shifts}) < t, "raíz repetida")
    j = {d: prod((Q(t, p-t) for p in factors[d]), start=Q(1)) for d in indices}
    total = sum(j.values())
    # Sustitución hacia atrás en vez de calcular pesos por una fórmula cerrada.
    weights = {}
    for r in reversed(indices):
        rhs = (-1)**len(factors[r])*j[r]/total
        rest = sum(gram[d]*v for d, v in weights.items() if d % r == 0)
        weights[r] = (rhs-rest)/gram[r]
    check(weights[1] == 1, "peso 1")
    for d in indices:
        row = sum(gram[lcm(d, a)]*w for a, w in weights.items())
        check(row == int(d == 1)/total, "ecuaciones de mínimo", d, row)
    check(max(lcm(a, b) for a, b in combinations(indices, 2)) > 170,
          "faltan mínimos comunes fuera del corte")
    return len(indices), len(gram)


def carriers(mutant):
    # L=M=2. Cubo entero de dos direcciones y congruencia (ML)!.
    q, h, size = 1_000_255_657, (24, 216), 2**60
    points = tuple(product(range(-2, 3), repeat=2))
    den = {b: q + dot(b, h) for b in points}
    verts = set(product((0, 1), repeat=2))
    check({b for b, p in den.items() if prime(p)} == verts, "patrón primo")
    check(len(set(den.values())) == 25 and
          all(p % factorial(4) == q % factorial(4) and gcd(p, 24) == 1
              for p in den.values()), "congruencias")
    check(all(dot(b, h) != 0 for b in product(range(-8, 9), repeat=2) if b != (0, 0)),
          "relación corta")
    r_all = prod(den.values())
    r_prime = prod(den[b] for b in verts)
    # Error deliberado del modo negativo: solo asegurar la coprimalidad en vértices.
    forbidden = r_prime if mutant else r_all
    t, c = (0, 1), (2, 3)
    check(all((t[j]*q+c[j]) % 2 == 0 for j in (0, 1)), "restos")
    kept = []
    used = set()
    seen = set()
    curvatures = removed = collisions = 0
    # El 77 se ensaya primero para aislar el fallo del mutante.
    for a in [77] + [m for m in range(51, 100, 2) if m != 77]:
        if gcd(a, forbidden) > 1:
            removed += 1
            continue
        mesh = {a*(i*q-j*h[0]-k*h[1]) % (q*q)
                for i, j, k in product(range(-4, 5), repeat=3) if (i, j, k) != (0, 0, 0)}
        check(0 not in mesh and len(mesh) == 9**3-1, "malla local", a)
        if mesh & used:
            collisions += 1
            continue
        kept.append(a)
        used.update(mesh)
        for j in (0, 1):
            for m in range(-2, 3):
                b = (m, 0) if j == 0 else (0, m)
                p = den[b]
                exact = Q(t[j]*p + a*c[j], 2*p)
                lin = Q(t[j]*q*q + a*c[j]*(q-m*h[j]), 2*q*q)
                diff = exact - lin
                check(0 < exact < 1 and diff == Q(a*c[j]*(m*h[j])**2, 2*q*q*p)
                      and 0 <= size*diff < Q(1, 20), "curvatura", a, j, m)
                check(prime(exact.denominator) == (b in verts),
                      "portadora", a, b, p, "se reduce a", exact.denominator)
                check(exact.denominator == p, "fracción reducible", a, b)
                curvatures += 1
        for b, p in den.items():
            error = Q(a, p) - Q(a*(q-dot(b, h)), q*q)
            check(0 <= size*error < Q(1, 20), "cubo", a, b)
        # Truncación de productos a grado uno, la de (43) con B_n=4.
        for i, j in product(range(2), repeat=2):
            for m, n in product(range(-1, 2), repeat=2):
                if i == j and ((m, n)[1-i] or (m, n) == (0, 0)):
                    continue
                b = (c[0]*m, c[1]*n)
                residue = ((t[i]-t[j])*q*q + a*((c[i]-c[j])*q-dot(b, h))) % (2*q*q)
                check(residue not in seen and residue % (q*q) in mesh,
                      "choque de portadoras", a, i, j, b)
                seen.add(residue)
    bad = den[0, 2]
    fraction = Q(bad+77*3, 2*bad)
    check(not prime(bad) and prime(fraction.denominator)
          and (2**66)**3 < fraction.denominator**8 and max(den.values()) < 2**30
          and gcd(77, r_prime) == 1, "no se distinguieron los compuestos")
    check(kept == [51, 59, 61, 71, 79, 97] and collisions > 0, "selección", kept)
    return len(kept), removed, collisions, len(used), len(seen), curvatures, fraction.denominator


def band():
    # u=37/100, v=4/9, alfa=2v.
    n, size = 651, 316
    primes = tuple(p for p in range(2, n+1)
                   if p**100 > n**37 and p**9 <= n**4 and prime(p))
    check(primes == (11, 13, 17) and size**9 <= n**8 < (size+1)**9, "banda")
    return n, size, primes


def square_function():
    # Bloque de N enteros. Todos los coeficientes están multiplicados por N².
    _, size, primes = band()
    support = range(-size, 2*size)
    f = [((y*y+5*y) % 17-8, (y**3-y+2) % 13-6) for y in support]
    energies = list(map(square, f))
    mod = prod(primes)
    bound = 7*size + 88*len(support)
    prev = None
    maxima = [[0]*p for p in primes]
    outputs = []
    first = variation = total = strict = 0

    def scaled_energy(rows):
        return sum(mod//p*sum(map(square, row)) for p, row in zip(primes, rows))

    for x in range(size):
        weights = [max(0, size-abs(x-y)) for y in support]
        rows = []
        for p in primes:
            a = [0]*p
            b = [0]*p
            for y, w, (u, v) in zip(support, weights, f):
                a[y % p] += w*u
                b[y % p] += w*v
            u, v = sum(a), sum(b)
            rows.append([(p*i-u, p*j-v) for i, j in zip(a, b)])
        for row, maximum in zip(rows, maxima):
            for j, z in enumerate(row):
                maximum[j] = max(maximum[j], square(z))
        energy = scaled_energy(rows)
        check(7*energy <= mod*bound*sum(w*w*e for w, e in zip(weights, energies)),
              "separación", x)
        if prev is None:
            first = energy
        else:
            delta = [[(i-l, j-m) for (i, j), (l, m) in zip(r, s)]
                     for r, s in zip(rows, prev)]
            d = scaled_energy(delta)
            variation += d
            check(7*d <= mod*bound*sum((w-v)**2*e
                                       for w, v, e in zip(weights, old, energies)),
                  "derivada", x)
        old, prev = weights, rows
        vals = [row[x % p] for p, row in zip(primes, rows)]
        outputs.append(list(map(square, vals)))
        s = sum(outputs[-1])
        moment = s**2 + 4*sum(dot(a, b)**2 for a, b in combinations(vals, 2))
        sample = [square(sum2((sgn*i, sgn*j) for sgn, (i, j) in zip(signs, vals)))
                  for signs in product((-1, 1), repeat=len(primes))]
        check(sum(sample) == len(sample)*s
              and sum(v**2 for v in sample) == len(sample)*moment
              and moment <= 3*s**2, "cuarto momento complejo", x)
        strict += int(moment < 3*s**2-2*sum(v*v for v in outputs[-1]))
        total += 1
    energy_max = sum(mod//p*sum(row) for p, row in zip(primes, maxima))
    check(energy_max <= 2*(first+size*variation), "supremo tras derivar")
    for i, j in combinations(range(len(primes)), 2):
        pq = primes[i]*primes[j]
        cross = sum(row[i]*row[j] for row in outputs)
        check(cross*pq <= (size+pq)*sum(maxima[i])*sum(maxima[j]), "pares", i, j)
    check(strict > 0, "una fase real no distingue la fórmula")
    return total, strict


def classes():
    n, size, primes = band()
    interior = range(size, n+2-size)
    # Plegado de diferencias de dos enteros de [0,N).
    rows = {(p, b): tuple(range(b or p, n+1, p)) for p in primes for b in range(p)}
    hist = {}
    for p in primes:
        counts = [len(range(i, size, p)) for i in range(p)]
        hist[p] = [sum(counts[i]*counts[(i-r) % p] for i in range(p)) for r in range(p)]
        for r, z in enumerate(hist[p]):
            check(4*abs(p*z-size**2) <= p*p, "residuo triangular", p, r)
    bound = sum(max(v)**2 for v in hist.values())
    trials = sites = active3 = empty = 0
    for residues in product(*(range(p) for p in primes)):
        trials += 1
        data = tuple(zip(primes, residues))
        deg = [0]*(n+1)
        for key in data:
            for y in rows[key]:
                deg[y] += 1
        excess = sum(d-1 for d in deg if d >= 2)
        loss = sum(d for d in deg if d >= 2)
        pairs = sum(d*(d-1) for d in deg)
        check(loss <= 2*excess, "exceso", data)
        shared = {key: tuple(y for y in rows[key] if deg[y] > 1) for key in data}
        affected = e_deg = e_deg2 = 0
        for x in interior:
            sites += 1
            d = deg[x]
            if d >= 2:
                e_deg += d
                e_deg2 += d*d
            active3 += int(d == 3)
            empty += int(d == 0)
            signal = omitted = 0
            energy = 0
            for p, b in data:
                congruent = (x-b) % p == 0
                factor = p*int(congruent)-1
                direct = sum(max(size-abs(x-y), 0) for y in rows[p, b])
                check(direct == hist[p][(x-b) % p], "interior triangular", x, p, b)
                removed = sum(max(size-abs(x-y), 0) for y in shared[p, b])
                value = factor*(direct-removed)
                check((0 <= value <= size**2) if congruent else (value <= 0),
                      "signo o amplitud", x, p, b)
                signal += value
                energy += value**2
                omitted += factor*removed
            affected += omitted**2
            check(max(signal, 0)**2 <= d*energy and energy <= d*size**4+bound,
                  "desigualdades de (49)", x, data)
        check(affected <= 9*size**4*loss and e_deg2 <= pairs-2*excess+3*e_deg,
              "recorte o pérdida", residues)
    check(active3 == len(interior) and empty > 0, "faltan triples o huecos")
    return trials, sites, active3, empty


def order():
    # Una sola clase por primo. Se distinguen las matrices T_p F_q y su diagonal.
    n, size, primes = band()
    x = 320
    check(x in range(size, n+2-size), "sitio interior")
    slots = [tuple(y for y in range(1, n+1)
                   if (y-x) % q == 0 and sum((y-x) % p == 0 for p in primes) == 1)
             for q in primes]
    matrix = [[sum(max(0, size-abs(x-y))*(p*int((x-y) % p == 0)-1) for y in row)
               for row in slots] for p in primes]
    diag = sum(matrix[i][i]**2 for i in range(len(primes)))
    hs = sum(z*z for row in matrix for z in row)
    trace = sum(matrix[i][i] for i in range(len(primes)))
    signs = list(product((-1, 1), repeat=len(primes)))
    qs = []
    adapted = []
    for s in signs:
        v = tuple(sum(a*b for a, b in zip(row, s)) for row in matrix)
        qs.append(sum(a*a for a in v))
        fixed = [sum(a*b for a, b in zip(v, beta)) for beta in signs]
        check(sum(a**4 for a in fixed) <= 3*len(signs)*qs[-1]**2,
              "momento con entrada fija", s)
        adapted.append(sum(a*b for a, b in zip(v, s)))
    check(sum(qs) == len(signs)*hs and hs >= diag
          and sum(a*a for a in qs) >= len(signs)*diag**2, "Jensen en (49)")
    check(sum(adapted) == len(signs)*trace and
          sum(a**4 for a in adapted) > 3*sum(a*a for a in qs),
          "no se distinguió la adaptación")
    return trace, sum(a**4 for a in adapted), 3*sum(a*a for a in qs)


def permutations_test():
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    # La comparación del toro no se puede invocar en toda malla finita.
    stop = [sum(max(0, dot(a, z)) for z in roots) for a in ((5, 0), (3, 4))]
    check(stop == [5, 7], "pérdida de invariancia angular")
    phases = list(product(range(4), repeat=4))
    cells = {t: tuple(sum2(roots[(e+i*l) % 4] for i, e in enumerate(t)) for l in range(4))
             for t in phases}
    for l, j in product(range(4), repeat=2):
        covariance = sum2((dot(y[l], y[j]), y[l][1]*y[j][0]-y[l][0]*y[j][1])
                          for y in cells.values())
        pseudo = sum2((y[l][0]*y[j][0]-y[l][1]*y[j][1],
                       y[l][0]*y[j][1]+y[l][1]*y[j][0]) for y in cells.values())
        check(covariance == (4*len(phases)*int(l == j), 0) and pseudo == (0, 0),
              "covarianza", l, j)
    mixed = sum(square(y[0])*square(y[1]) for y in cells.values())
    check(mixed == 12*len(phases) < 16*len(phases), "dependencia sin correlación")
    tested = strict = contractions = 0
    for m in (1, 2, 3):
        for values in (roots, (roots[0], roots[0], roots[2], roots[2])):
            assignments = tuple(permutations(values))
            costs = [0]*len(assignments)
            adapted = 0
            for t, y in cells.items():
                scores = [sum(dot(a, b) for a, b in zip(row, y)) for row in assignments]
                costs = [a+b for a, b in zip(costs, scores)]
                best = max(scores)
                adapted += best
                baseline = [sum(dot(a, b) for a in values[m:]) for b in y]
                quota = m*sum(baseline)
                for a in values[:m]:
                    ranked = sorted(((4-m)*dot(a, b)-v for b, v in zip(y, baseline)),
                                    reverse=True)
                    quota += sum(ranked[:m])
                check(quota <= best*m*(4-m), "cuotas", m, t)
                strict += int(quota < best*m*(4-m))
                tested += 1
                # Contracción de una coordenada a la mitad con probabilidad 3/4,1/4.
                other = cells[(t[0], (t[1]+2) % 4)+t[2:]]
                alt = [sum(dot(a, b) for a, b in zip(row, other)) for row in assignments]
                left = max(3*r+s for r, s in zip(scores, alt))
                right = 3*best+max(alt)
                check(left <= right, "contracción", t)
                contractions += int(left < right)
            check(max(costs) == 0 < adapted, "permutación tras las fases")
    check(strict > 0 and contractions > 0, "redondeo o contracción trivial")
    return tested, strict, contractions, mixed//len(phases)


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    costs = margins()
    gram = sieve()
    mesh = carriers(bool(sys.argv[1:]))
    local = square_function()
    sign = order()
    crt = classes()
    cells = permutations_test()
    print("CONTROL_OK intervalos", *costs, "criba", *gram, "portadoras", *mesh,
          "momento", *local, "orden", *sign, "clases", *crt, "celdas", *cells)


if __name__ == "__main__":
    main()
