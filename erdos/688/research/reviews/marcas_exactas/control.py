"""Contrastes independientes de B-161, §§1–5. Solo enteros e intervalos racionales."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial, gcd, isqrt, lcm, prod

A, B, C = (5, 13, 29), (7, 17), (11, 23, 41)
SCALE = 10**10
counts = Counter()


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def joint_law(alter):
    # Menú unitario. Si X queda en el último período incompleto, volver a
    # sortear ese residuo. Cada margen es uniforme incluso con el X compartido.
    n = 349
    prefix = min(n - n % r for r in C)
    for r in C:
        law = [n % r] * r  # unidades de probabilidad 1/(nr)
        for x in range(1, n - n % r + 1):
            law[x % r] += r
        check(law == [n] * r, "margen uniforme", r)
    success = {tuple(x % r for r in C) for x in range(1, n + 1)}
    check(len(success) == n, "recuperación del centro")
    lower = Q(prefix, n)
    independent = Q(len(success), prod(C))
    check(lower > independent, "falta separación")
    if alter:
        check(lower <= independent, "márgenes tratados como independientes",
              "mínimo", lower, "supuesto máximo", independent)
    counts["centros"] = prefix


def atan_bounds(d):
    # Serie alterna de arctan(1/d) entre dos sumas parciales consecutivas.
    lo = sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(12))
    return lo, lo + Q(1, 25*d**25)


a0, a1 = atan_bounds(5)
b0, b1 = atan_bounds(239)
PI = (16*a0 - 4*b1, 16*a1 - 4*b0)


@cache
def sine(r, t):
    # t ya reducido a [0,r/2). Ambos argumentos están por debajo de pi/2.
    x, y = (v*t/r for v in PI)
    check(0 <= x <= y < PI[0]/2, "ángulo", r, t)

    def term(z, i):
        return (-1)**i * z**(2*i+1) / factorial(2*i+1)

    return sum(term(x, i) for i in range(10)), sum(term(y, i) for i in range(11))


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def dist(t, r):
    return min(t % r, -t % r)


@cache
def kernel(r):
    h = (r+9)//10
    k = [(SCALE, SCALE)]
    for t in range(1, r):
        d = dist(t, r)
        a, b = sine(r, dist(h*t, r))
        c, e = sine(r, d)
        lo, hi = (a/(h*e))**2, (b/(h*c))**2
        check(0 < lo <= hi <= 1 and hi*d*d <= 25, "núcleo", r, t)
        if d % 10 == 0:
            check(hi*r*r <= 250, "múltiplo de diez", r, t)
            counts["décimos"] += 1
        elif 20*d <= r:
            check(100*lo*d*d >= 1, "parte corta", r, t)
            counts["cortos"] += 1
        k.append((floor(SCALE*lo), ceil(SCALE*hi)))
    check(sum(v[0] for v in k)*h <= SCALE*r <= sum(v[1] for v in k)*h,
          "masa del núcleo", r)
    return k


@cache
def cosines(r):
    table = []
    for d in range(r):
        a, b = sine(r, dist(d, r))
        table.append((floor(SCALE*(1-2*b*b)), ceil(SCALE*(1-2*a*a))))
    return table


def envelopes(xs, r, by_ratio):
    steps = Counter()
    for p, q in xs:
        if (q*q-p*p) % r:
            h = p*pow(q, -1, r) - q*pow(p, -1, r) if by_ratio else p*q
            steps[h % r] += 1
    cap = 2*(1+2*max(A)*max(B)//r) if by_ratio else 1+max(A)*max(B)//r
    check(steps[0] == 0 and max(steps.values()) <= cap, "pasos no nulos")
    env = [sum(Q(v*r, 2*dist(h*j, r)) for h, v in steps.items()) for j in range(1, r)]
    mesh = sum(Q(r, 2*dist(h, r)) for h in range(1, r))
    check(sum(env) == sum(steps.values())*mesh, "media de mayorantes")
    check(max(env) <= max(steps.values())*mesh, "máximo de mayorantes")
    return env


def fourier(f, env):
    # Cuadrado de la transformada por autocorrelación y cosenos acotados.
    r, m = len(f), sum(f)
    c = cosines(r)
    corr = [sum(x*f[(i+d) % r] for i, x in enumerate(f)) for d in range(r)]
    lo = hi = top = 0
    for j in range(1, r):
        a = sum(x*c[d*j % r][0] for d, x in enumerate(corr))
        b = sum(x*c[d*j % r][1] for d, x in enumerate(corr))
        check(0 <= b <= SCALE*env[j-1]**2, "mayorante geométrico")
        lo += a
        hi += b
        top = max(top, b)
    target = r * sum(x*x for x in f) - m*m
    check(lo <= SCALE*target <= hi, "Parseval")
    check(target <= max(env)*sum(env), "máximo por media")
    bound = isqrt(top//SCALE) + 1
    # (3) con constante 4 para la masa y 2 para las frecuencias.
    for i in range(r):
        mass = 0
        for size in range(1, r+1):
            mass += f[(i+size-1) % r]
            check(r*mass <= 4*size*m + 2*r*bound, "intervalo cíclico")
            counts["intervalos"] += 1
    counts["proyecciones"] += 1


def intersections(n, b, first=A):
    return {(p, q): [x for x in range(1, n+1)
                     if (x-b[p]) % p == 0 and (x-b[q]) % q == 0]
            for p, q in product(first, B)}


def table_for(xs, r):
    # Primero z y después t. Resolver (z-x)(q²-p²) = t p² q².
    table = [[0]*r for _ in range(r)]
    omitted = 0
    for (p, q), row in xs.items():
        d = q*q-p*p
        if d % r == 0:
            omitted += len(row)
            continue
        for z, x in product(range(r), row):
            t = (z-x)*d * pow(p*q, -2, r) % r
            table[z][t] += 1
    return table, omitted


def projections(xs, b):
    mass = sum(map(len, xs.values()))
    shifts = list(range(1, min(C)))
    values = [[0, 0] for _ in shifts]
    center = bound = Q(0)
    for r in C:
        k = kernel(r)
        h = (r+9)//10
        matrix, omitted = table_for(xs, r)
        counts["omitidos"] += omitted
        m = mass - omitted
        by_product, by_ratio = (envelopes(xs, r, v) for v in (False, True))
        # Reconstrucción inversa. Se recorren los residuos de partida con
        # extremos enteros y se levanta la clase z en cada desplazamiento.
        for t in range(r):
            f = [0]*r
            for (p, q), row in xs.items():
                if (q*q-p*p) % r:
                    shift = t*(p*q)**2*pow(q*q-p*p, -1, r)
                    for x in row:
                        f[(x+shift) % r] += 1
            check(sum(f) == m and f == [row[t] for row in matrix], "trasposición")
            fourier(f, by_product)
        for row in matrix:
            check(sum(row) == m, "masa sin degeneraciones")
            fourier(row, by_ratio)
        hist = matrix[b[r] % r]
        hits = sum((x-b[r]) % r == 0 for row in xs.values() for x in row)
        check(hist[0] <= hits and hits-hist[0] <= len(xs), "diagonal")
        check(mass == sum(hist) + omitted, "restitución")
        center += Q(m, r)*(Q(r, h)-1)
        bound += (Q(r, h)-1)**2 * sum((Q(m, r)-x)**2 for x in hist[1:])
        for pair, lam in zip(values, shifts):
            for t in range(1, r):
                low, high = k[lam*t % r]
                pair[0] += hist[t]*low
                pair[1] += hist[t]*high
        counts["escalas"] += len(shifts)
    energy = sum(max(abs(Q(y, SCALE)-center) for y in pair)**2 for pair in values)
    check(energy <= len(C)*bound, "energía de las escalas comunes")


def cuts(xs, b):
    # Cada incidencia doble se duplica para que media masa sea entera.
    mass = Counter(x for row in xs.values() for x in row)
    m = sum(mass.values())
    if not m:
        return
    dc = {x: sum((x-b[r]) % r == 0 for r in C) for x in mass}
    diagonal = sum(mass[x]*dc[x] for x in mass)
    optimal = sum(sorted(d for x, d in dc.items() for _ in range(2*mass[x]))[:m])
    intervals = []
    for sign in (-1, 1):
        low = high = 0
        left = m
        selected = 0
        for x in sorted(mass, key=lambda x: (dc[x], sign*x)):
            take = min(2*mass[x], left)
            left -= take
            selected += take*dc[x]
            if take:
                for (p, q), row in xs.items():
                    if x in row:
                        for r in C:
                            t = (b[r]-x)*(pow(p, -2, r)-pow(q, -2, r)) % r
                            lo, hi = kernel(r)[t]
                            low += Q(take*lo, 2*mass[x])
                            high += Q(take*hi, 2*mass[x])
            if 0 < take < 2*mass[x]:
                counts["fracciones"] += 1
                counts["positivas"] += int(dc[x] > 0)
                check(m*dc[x] <= 2*diagonal, "grado del átomo frontera")
                # Aun t=0 puede provenir de Delta=0 en un r que no acierta.
                for r in C:
                    if (x-b[r]) % r:
                        residue = Counter((b[r]-x)*(pow(p, -2, r)-pow(q, -2, r)) % r
                                          for (p, q), row in xs.items() if x in row)
                        cap = 2*len(B)*(1 + max(A)//r)
                        check(max(residue.values()) <= cap, "coste local por residuo")
        check(left == 0 and selected == optimal, "mitad inferior")
        check(2*low >= SCALE*optimal, "dominación diagonal")
        intervals.append((low, high))
    counts["desempates"] += int(max(v[0] for v in intervals) > min(v[1] for v in intervals))
    counts["cortes"] += 2


def energy_check(n, b):
    # Alternativa exacta a estimar por separado los términos de la concordancia.
    def degree(primes, x):
        return sum((x-b[p]) % p == 0 for p in primes)

    triples = [tuple(degree(g, x) for g in (A, B, C)) for x in range(1, n+1)]
    w = sum(max(0, sum(t)-1) for t in triples)
    s = sum(Q(1, r) for r in C)
    bounds = []
    for i, g in enumerate((A, B)):
        a = sum(Q(1, p) for p in g) / s
        v = [1]*len(g) + [-a]*len(C)
        err = sum(abs(y) for y in v)**2
        upper = 2*w*max(a*a, 1) + err
        actual = sum((t[i]-a*t[2])**2 for t in triples if sum(t) >= 2)
        check(actual <= upper, "concordancia")
        bounds.append((upper, a))
    for threshold in (1, 2, 3, 4):
        pairs = sum(a*b0 for a, b0, c in triples if c < threshold)
        check(pairs**2 <= prod(2*bound + 4*w*threshold*a*a for bound, a in bounds),
              "masa de grado bajo")
        counts["umbrales"] += 1


def polynomials(xs):
    for (p, q), row in xs.items():
        d, a = q*q-p*p, (p*q)**2
        for t, x in product(range(-max(C), max(C)+1), row):
            if not t:
                continue
            y = Q(x*d+t*a, d)
            u, v = y.numerator, y.denominator
            check(v == abs(d)//gcd(d, t), "denominador reducido")
            # Constante, raíz entera, raíz racional exacta, contenido 11.
            for poly in ((11,), (-1, 1), (-u, v), (-22*u, 22*v-33*u, 33*v)):
                k = len(poly)-1
                exact = sum(g*(x*d+t*a)**i * d**(k-i) for i, g in enumerate(poly))
                if exact == 0:
                    check(k > 0 and poly[-1]*t % d == 0, "raíz racional")
                    counts["ceros"] += 1
                for r in C:
                    if d % r:
                        z = (x + t*a*pow(d, -1, r)) % r
                        value = sum(g*z**i for i, g in enumerate(poly))
                        check((exact - d**k*value) % r == 0, "evaluación modular")
                        counts["evaluaciones"] += 1


def simultaneous():
    # Una sola palabra comprimida por frecuencias. Sus símbolos codifican
    # las cuatro parejas de {5,13} x B, más el vacío. Cambia la fila de 29.
    n = 349
    first = A[:-1]
    b = dict.fromkeys(A+B+C, 1)
    common = intersections(n, b, first)
    period = lcm(*(p*q for p, q in common))
    check(sum(period//(p*q) for p, q in common) < period, "palabra")
    for r in C:
        empirical = [[0]*r for _ in range(r)]  # unidades 1/(period*n)
        for (p, q), row in common.items():
            d = q*q-p*p
            if d % r:
                for t in range(r):
                    z = [(x + t*(p*q)**2*pow(d, -1, r)) % r for x in row]
                    check(len(z) == len(set(z)), "símbolo no binario")
                    for i in z:
                        empirical[t][i] += (period//(p*q))*(p*q*r)
        ref, omitted = table_for(common, r)
        m0 = sum(map(len, common.values()))-omitted
        for t, row in enumerate(empirical):
            check(row == [period*r*f[t] for f in ref], "media de la palabra")
        for a in range(29):
            b[29] = a
            xs = intersections(n, b)
            f, omitted = table_for(xs, r)
            m = sum(map(len, xs.values()))-omitted
            check(4*abs(m-m0) <= n+m0, "transporte de centros")
            for t in range(r):
                values = [r*h[t] for h in f]  # Y en unidades 1/n
                check(sum(values) == m*r, "centro normalizado")
                for val, approx in zip(values, empirical[t]):
                    check(4*abs(period*val-approx) <= period*(n+val), "muestra común")
                    counts["consultas"] += 1
                dev = [abs(x-m) for x in values]
                dev0 = [abs(r*h[t]-m0) for h in ref]
                # Dos leyes, intercambiables según el pasado. Cada clase
                # tiene probabilidad condicional 1/r bajo cualquiera de ellas.
                laws = [[(z,) for z in range(r)], [tuple(range(r))] + [()]*(r-1)]
                for menus in laws:
                    avg = 0
                    for menu in menus:
                        z = max((dev[i] for i in menu), default=0)
                        z0 = max((dev0[i] for i in menu), default=0)
                        check(z <= 2*z0 + 2*(n+m0), "transporte del máximo")
                        avg += z
                    check(avg*avg <= r*sum(x*x for x in dev), "máximo condicional")
                    counts["leyes"] += 1


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    joint_law(parser.parse_args().self_test)
    for r in (*C, 101):
        kernel(r)
    for k in range(5):
        b = {p: 1 + k*(i*i+3) for i, p in enumerate(A+B+C)}
        xs = intersections(349, b)
        projections(xs, b)
        if k == 0:
            polynomials(xs)
        for n in (1, 69, 348, 349, 350, 384, 385, 386):
            energy_check(n, b)
            cuts(intersections(n, b), b)
    for n in (384, 385, 386):
        reps = len(range(1, n+1, 5*7*11))
        check(reps == 1 + (n > 385), "frontera triple", n)
    simultaneous()
    a, b, c, d = (Q(v, 10000) for v in (3693, 3696, 3700, 3696))
    delta, eps = a+b+c-1, Q(4, 10000)
    check(delta/2 == Q(5445, 100000) and c-2*delta == Q(1522, 10000)
          and Q(15, 100)+2*eps < c-2*delta and 2*delta+3*eps < d
          and 1-a-b == Q(2611, 10000) and a+b+delta < 1, "márgenes")
    kappa = Q(2605, 10000)
    check(1-2*c < kappa < 1-a-b and a+b+kappa == Q(9994, 10000),
          "cotas superiores holgadas")
    check(d-delta > delta and c-2*delta < 1-a-b < d, "extremo logarítmico")
    check(min(counts[x] for x in ("positivas", "omitidos", "ceros", "décimos", "desempates")) > 0,
          "faltan fronteras")
    print("CONTROL_OK", *(f"{k}={v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
