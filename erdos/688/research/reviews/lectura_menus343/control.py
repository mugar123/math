#!/usr/bin/env python3
"""B-343. Control independiente con enteros y fracciones, sin muestreo aleatorio."""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import ceil, isqrt, prod


class Violation(ValueError):
    """Falló una prueba matemática finita."""


def check(ok, message):
    if not ok:
        raise Violation(message)


def prime(p):
    return p > 1 and all(p % q for q in range(2, isqrt(p) + 1))


def log_interval(x):
    """Serie positiva de -log(1-z), con mayorante geométrica de la cola."""
    if x < 1:
        lo, hi = log_interval(1 / x)
        return -hi, -lo
    z = 1 - 1 / x
    total, power = Q(0), z
    for j in range(1, 101):
        total += power / j
        power *= z
    return total, total + power / (101 * (1 - z))


EPS = Q(1, 128)
RHO = (1 - 3 * EPS) / (1 + EPS)
BACK = ((1 - EPS) * RHO - 2 * EPS) / (1 + EPS)
PRICE = Q(3, 10**9) * 10**6


def constants():
    # Agrupar los logaritmos de la reducción antes de encerrar el margen.
    c = Q(35999, 100000)
    factor = c * Q(35, 32) * Q(15, 16)
    rest = Q(10, 9) * Q(15, 16)**2
    margin = 1 + log_interval(factor)[0] + log_interval(rest)[0] / 7
    check(margin > Q("0.0000065366"), "extremo inferior del corte de B-336")
    s, upper = log_interval(Q(3, 2))
    check(Q("0.40546510810816") < s <= upper < Q("0.40546510810817"), "masa")
    check(13 * s / 36 > Q("0.14641") and upper / 3 < Q(1, 7), "tres centros")
    check(1 + 8*s - Q(12, 7) > Q("2.52943"), "altura de la forma")
    check((s - Q(7, 24) * (Q(3, 2) - Q(12, 11))) / 2 > Q("0.14307"),
          "dos formas")
    check((1 - Q(2, 3)**6) / 6 == Q(665, 4374)
          and (1 - Q(2, 3)**7) / 7 < Q(1, 7) < (1 - Q(5, 7)**6) / 6,
          "seis repartos con recorte y siete sin él")
    check(Q(2, 3)**3 < Q(4, 7)**2 and Q(2, 3) < Q(5, 6)**2, "raíces en (14) y (19)")
    check(Q(1, 100) + Q(1, 30) + Q(1, 200) < Q(1, 20)
          and Q(1, 20) + Q(1, 6) - Q(1, 4) == -Q(1, 30)
          and Q(2, 5) + Q(1, 6) - Q(2, 3) == -Q(1, 10), "presupuestos de B-324")
    pi_upper = 4 * sum(Q((-1)**i, 2*i+1) for i in range(11))
    check(1 + 4*pi_upper < 14 and 2*14*5*6*8*8*14 < 10**6, "arcos de (28)")
    check(BACK == Q(15617, 16641) and RHO**2 - BACK == Q(8, 16641),
          "segunda transmisión")
    check(32*PRICE < Q(1, 10) and 9*s/20 > Q(9, 50)
          and s - Q(20, 63) > Q("0.088"), "absorción y masa exterior")
    for cut, u, a, r, goal in (
        (Q(1, 4), Q("0.019"), Q("0.406"), None, Q("0.006475")),
        (c, Q("0.38378"), Q("0.40547"), Q("0.045"), Q("0.0002304")),
    ):
        check(1 - log_interval(Q(2, 3) / cut)[1] > u and upper < a, "cotas de (34)")
        if r is None:
            variable, slope, square, offset = u, 1-a, PRICE*a, 0
        else:
            variable, slope, square, offset = r, 1-u, PRICE/4, u-a
        gap = offset + slope * variable - goal
        check(gap > 0 and gap**2 > square * variable and 4*slope**2*variable > square,
              "margen o derivada de (34)")
    check(BACK**2 > Q("0.88") and BACK - upper > Q("0.53"), "separación de la media")
    check((1 - 32*PRICE)*7*(s-Q("0.001"))**2 - 2*upper > Q("0.22428")
          and 8*PRICE*(20*upper/9)/Q("0.47")**2 < Q("0.0979"), "borrados (35) y (36)")
    coeff = 2 - 4*PRICE / Q("0.53")**2
    check((5*coeff-2)*(s-Q("0.001")) - 6*coeff/7 - 2*upper > Q("0.6607")
          and 4*PRICE*(20*upper/9)/Q("0.47")**2 < Q("0.049"),
          "control por el último nivel")
    # Una longitud es legal por separado, sin que necesariamente quepan siete iguales.
    sizes = Counter(x % 257 for x in range(1, 513))
    check(Counter(sizes.values()) == {1: 2, 2: 255}, "opciones cortas de §6")


def indices_and_centres():
    """Reconstruir el completado, y las dos divisibilidades con sus excepciones."""
    trials, self_missing = 0, 0
    for n, p in ((130, 7), (360, 13)):
        check(n**9 < p**25 and p**16 <= n**7, "anclaje fuera de rango")
        for first in range(1, p+1):
            m = len(range(first, n+1, p))
            labels = [q for q in range(2, m+1) if prime(q) and m*m < q**3]
            missing = [q for q in labels if q <= p]
            previous = set()
            for q in labels:
                if q <= p:
                    continue
                z = (n + 3*p) % q
                lifted = {i for i in range(1, m+1) if (first+(i-1)*p) % q == z}
                index = 1 + (z-first)*pow(p, -1, q)
                check(lifted == {i for i in range(1, m+1) if (i-index) % q == 0},
                      "clase de índices de un primo anterior")
                previous.update(lifted)
            uncovered = 0
            for choices in product(*(range(q) for q in missing)):
                fixed = previous.copy()
                for q, z in zip(missing, choices):
                    fixed.update(range(z or q, m+1, q))
                uncovered += m-len(fixed)
                trials += 1
            check(uncovered == (m-len(previous))*prod(q-1 for q in missing),
                  "producto del completado de una fila")
            if p**5 <= n*n and p in missing:
                self_missing += 1
    check(self_missing == 3, "la frontera 2/5 también puede necesitar el propio primo")

    m = 512
    labels = [p for p in range(65, m+1) if prime(p)]
    divides = {d: [p for p in labels if d % p == 0] for d in range(1, m)}
    check(max(map(len, divides.values())) == 1, "divisor grande de una diferencia")
    # x=147, A=80, B=293. Un mismo 79 tendría que asignarse a los dos grupos.
    x, a, b = 147, 80, 293
    y, z = 2*x-a, 2*x-b
    check(divides[x-a] == [67] and divides[b-x] == [73]
          and divides[y-a] == [67] and divides[b-z] == [73]
          and b-y == a-z and divides[b-y] == [79], "doble destino de (3)")

    # Forma no primitiva. La clase de 67 es libre y el cero no está en ella.
    scale = 2*3*67
    hits = Counter()
    excluded = 0
    for p in labels:
        row = [x for x in range(4 if p == 67 else 22, m+1, p) if x != 22]
        for x in row:
            check(scale*(x-22) % p == 0, "origen racional")
            hits[x] += 1
        for ell in range(2, m//p+1):
            if prime(ell):
                count = sum(scale*(x-22) % ell == 0 for x in row)
                error = abs(count - Q(m, p*ell))
                if scale % ell == 0:
                    excluded += error > 2
                else:
                    check(error <= 2, "redondeo después de quitar el cero de la forma")
    check(excluded and max(hits.values()) == 2, "faltan divisores excluidos o cruces")
    return trials, self_missing, excluded


def conditional_tail():
    """Misma marginal de grupo, dos leyes. Cada primo está en dos grupos."""
    labels = [p for p in range(5003, 5108) if prime(p)]
    g = len(labels)
    check(g == 14 and min(labels) > 32**2, "ciclo de grupos")
    common = prod(labels)
    masses = [common // p for p in labels]
    maximum = masses[0] + masses[1]
    # En unidades de 1/common, beta=max(p)^2/(4M) y r=3w.
    threshold = 3*maximum + sum(Q(w*labels[-1]**2, 2*p*p)
                                for p, w in zip(labels, masses))
    size = 1 << g
    total = 2 * 8**g
    # Mezcla a partes iguales entre todos cero y bits independientes de media 1/8.
    mass = [7**(g-i.bit_count()) + (8**g if i == 0 else 0) for i in range(size)]
    check(sum(mass) == total, "normalización de la mezcla")
    all_hits = 0
    for i in range(g):
        bit = 1 << i
        check(16*sum(w for j, w in enumerate(mass) if j & bit) == total,
              "marginal de un grupo")
        check(all(7*mass[j | bit] <= w for j, w in enumerate(mass) if not j & bit),
              "cota dada toda la información exterior")
    costs = [0] * size
    for j in range(1, size):
        first = j & -j
        costs[j] = costs[j - first] + masses[first.bit_length() - 1]
    for j, weight in enumerate(mass):
        # El grupo i ofrece cero en las etiquetas i e i+1, o no ofrece nada.
        touched = j | ((j << 1) % size) | (j >> (g-1))
        if costs[touched] > threshold:
            all_hits += weight
    # 8/3 < e < 3. La otra ley da todos unos con probabilidad 1/16.
    check(0 < all_hits*27 < total and costs[-1] > threshold > 0
          and Q(3, 8)**3 < Q(1, 16), "marginales frente a (29)")
    return size, Q(all_hits, total)


def sieve_kernel():
    """Certificar una norma para TODAS las señales de 64 sitios por la matriz al cuadrado."""
    m = 64
    labels = [p for p in range(17, m+1) if prime(p)]
    den = prod(labels)**3
    # El lado izquierdo de (28) es f^t B f / (m*den).
    kernel = [sum((den//p if d % p == 0 else 0) - den//(p*p) for p in labels)
              for d in range(m)]
    matrix = [[kernel[abs(x-y)] for y in range(m)] for x in range(m)]

    def dot(left, right):
        return sum(a*b for a, b in zip(left, right))

    bound = max(sum(abs(dot(row, other)) for other in matrix) for row in matrix)
    check(400*bound < 361*den**2, "norma mayor o igual que 19/20")
    vector = [0]*m
    for start, count, sign in ((1, 7, 1), (19, 9, -1), (37, 9, 1), (56, 8, 1)):
        for j in range(count):
            vector[start+j] = sign*(-1)**j
    image = [dot(row, vector) for row in matrix]
    direct = 0
    for p in labels:
        parts = [sum(vector[z::p]) for z in range(p)]
        direct += den//(p**3) * sum((p*x-sum(vector))**2 for x in parts)
    check(direct == dot(vector, image), "cuadrado centrado de (28)")
    check(5 * dot(vector, image) > 3 * den * dot(vector, vector),
          "falta un testigo para el extremo inferior 3/5")
    check(sum(map(sum, matrix)) > 0, "la señal constante tiene error de redondeo")
    return len(labels), m


def flux():
    """Integración exacta por debajo de v(1) en (8) para grupos de igual masa."""
    m = 4096
    primes = (257, 263, 269, 271, 277)
    rows = [[set(range(a, m+1, p)) for p in primes] for a in (1, 7, 13)]
    packed = [[sum(1 << x for x in row) for row in group] for group in rows]
    labels = range(len(primes))
    groups = range(3)
    cases = positive = mixed = 0
    for unit in (True, False):
        alpha = [Q(1)]*5 if unit else [Q(1), Q(1, 2), Q(2, 3), Q(0), Q(1, 3)]
        a = sum(alpha[i]/p for i, p in enumerate(primes))
        b = 3*a
        v = 1 - a/2
        fields = []
        excess = Q(0)
        active = Counter()
        for group in rows:
            field = Counter()
            for row, w in zip(group, alpha):
                for x in row:
                    field[x] += w
            for x in field:
                excess += max(0, field[x]-1)
                field[x] = min(1, field[x])
                if field[x]:
                    active[x] += 1
            fields.append(field)
        check(excess > 0 and max(active.values()) == 3, "recorte y sitios triples")
        by_degree = [sum(1 << x for x, d in active.items() if d == j) for j in range(4)]
        for parity in (False, True):
            keep = sum(1 << x for x in range(1, m+1) if not parity or x % 2 == 0)
            coverage = Q(keep.bit_count(), m)
            lower = Q(0)
            for i in groups:
                s, t = (fields[j] for j in groups if i != j)
                integral = {}
                for x in active:
                    if not parity or x % 2 == 0:
                        integral[x] = v - v*v*(s[x]+t[x])/2 + v**3*s[x]*t[x]/3
                whole = v*keep.bit_count() + sum(z-v for z in integral.values())
                for j, p in enumerate(primes):
                    part = sum(integral.get(x, 0) for x in rows[i][j])
                    lower += alpha[j] * abs(part-whole/p) / m
            for choice in product((-1, 0, 1, 2), repeat=len(primes)):
                chosen = [0]*3
                cost = [Q(0)]*3
                for j in labels:
                    i = choice[j]
                    if i >= 0:
                        chosen[i] |= packed[i][j] & keep
                        cost[i] += alpha[j]/primes[j]
                union = chosen[0] | chosen[1] | chosen[2]
                d = Q(union.bit_count(), m)
                c, peak = sum(cost), max(cost)
                upper_bound = (coverage*c*(1-b/2+b*b/6) - (1+peak/2)*excess/m
                               - (1+c+peak)*lower)
                if unit and not parity:
                    loss = d - sum(Q((u & by_degree[r]).bit_count(), r*m)
                                   for u in chosen for r in (1, 2, 3))
                    check(loss >= 0, "recuento de grupos sin acierto")
                    upper_bound += (1-a+a*a/2)*loss
                    mixed += loss > 0
                check(d >= upper_bound, "falló la cota integrada de (8)")
                positive += upper_bound > 0
                cases += 1
    check(positive > cases//2 and mixed, "faltan controles no triviales en (8)")
    return cases, positive, mixed


def lower_masks():
    """Medir (33) para clases reales, guardando los redondeos por separado."""
    m = 64
    universe = (1 << m) - 1

    def bits(p, a):
        return sum(1 << x for x in range((a-1) % p, m, p))

    upper = [17, 19, 23, 29]
    denominator = prod(upper)
    classes = {(p, a): bits(p, a) for p in upper for a in (1, 7, 13, 0)}
    rest = [bits(p, 1) for p in range(31, 65) if prime(p)]
    final = sum(y.bit_count() for y in rest)
    assignments = list(product((1, 7, 13, 0), repeat=len(upper)))
    trials = wrong = 0
    for low in product(range(3), range(5), range(7)):
        free = universe & ~bits(11, 1) & ~bits(13, 7)
        for p, a in zip((3, 5, 7), low):
            free &= ~bits(p, a)
        count = free.bit_count()
        remainder = free
        for other in rest:
            remainder &= ~other
        for choice in assignments:
            left = remainder
            mass = cross = energy = mistaken = paid = 0
            outside = final
            for p, a in zip(upper, choice):
                row = classes[p, a]
                left &= ~row
                if a in (1, 7):
                    hits = (free & row).bit_count()
                    term = m*hits - count*row.bit_count()
                    mass += denominator//p
                    cross += term
                    energy += p*term**2
                    mistaken += (denominator//p)*(m*(p*hits-count))**2
                    paid += hits
                else:
                    outside += row.bit_count()
            check(cross**2*denominator <= mass*energy, "cuadrado centrado de la máscara")
            check(left.bit_count() >= count-paid-outside, "huecos de (34)")
            wrong += cross**2*denominator**2 > mass*mistaken
            trials += 1
    check(0 < wrong < trials, "faltan máscaras que distingan los dos centrados")
    return trials, wrong


def erasures():
    """Encerrar el coste para todas las listas entre las dos inclusiones de (31)."""
    m = 32**3
    rows = {}
    for p in range(8800, 10000):
        if prime(p) and prime(p+6) and p not in rows:
            c = 1 if len(rows) < 28 else 13
            rows[p] = range(c+6, m+1, p)
            rows[p+6] = range(c, m+1, p+6)
            if len(rows) == 56:
                break
    full = Counter(x for row in rows.values() for x in row)
    check(Counter(full.values()) == {14: 4, 2: 28, 1: 112}, "geometría de los centros")
    sites = (1, 7, 13, 19, 8838, 9752, 17669)
    check([full[x] for x in sites] == [14]*4 + [2, 2, 1], "sitios a borrar")
    s = sum(Q(1, p) for p in rows)
    b = Q(3, 10**9)
    gap = Q(53, 100)
    cases = optional = diagonal = 0
    uncut = {}
    gap_again = Q(47, 100)
    for p, row in rows.items():
        by_z = Counter()
        for x, d in full.items():
            by_z[x % p] += d
        centered = p*p*sum(n*n for n in by_z.values()) - p*sum(full.values())**2
        by_z[row.start] -= len(row)
        levels = [1 << j for j in range(len(rows).bit_length())]
        count = sum(2*t for t in levels for n in by_z.values()
                    if n*p*BACK.denominator**2 > m*t*BACK.numerator**2)
        check(count*m*m*gap_again**2 <= 2*centered, "suma después del segundo retorno")
        uncut[p] = p*by_z[row.start]
    for mask in product((False, True), repeat=len(sites)):
        removed = {x for x, use in zip(sites, mask) if use}
        if 1000*sum(full[x] for x in removed) > m:
            continue
        degree = {x: n for x, n in full.items() if x not in removed}
        total = sum(degree.values())
        second = sum(n*n for n in degree.values())
        counted = 0
        charge = penalty = energy = Q(0)
        for p, row in rows.items():
            hist = Counter()
            for x, n in degree.items():
                hist[x % p] += n
            # m² por la suma de desviaciones cuadráticas, incluidos los restos vacíos.
            centered = p*p*sum(n*n for n in hist.values()) - p*total*total
            energy += Q(centered, m*p**3)
            own = row.start
            size = sum(x not in removed for x in row)
            hist[own] -= size
            counted += hist[own]
            hit = p*hist[own]
            needed = possible = 0
            level = 1
            while level <= len(rows):
                if hit > m*level:
                    needed += 2*level
                elif hit*BACK.denominator > m*level*BACK.numerator:
                    optional += 1
                if hit <= m*level*BACK and hit + p*size > m*level:
                    diagonal += 1
                if hit*BACK.denominator > m*level*BACK.numerator:
                    check(uncut[p] > m*level*BACK, "retorno a la consulta sin borrar")
                cost = m*level*BACK.numerator
                possible += 2*level*sum(n*p*BACK.denominator > cost for n in hist.values())
                level *= 2
            check(needed*m >= 2*(hit-m), "acumulación de los niveles superados")
            check(possible*m*m*gap*gap <= 2*centered, "coste conjunto de todas las marcas")
            charge += Q(needed, p)
            penalty += Q(possible*m, p**3)
        check(counted == second-total, "parejas ordenadas fuera del borrado")
        check(energy <= 10**6*Q(second, m), "criba en el perfil borrado")
        lower = charge - 2*b*penalty
        check(lower >= 2*Q(counted, m) - 2*s - 4*b*energy/gap**2,
              "extremo inferior del intervalo para (35)")
        cases += 1
    check(cases > 60 and optional and diagonal, "faltan incidencias de frontera")
    return cases, optional, diagonal


def shared_word(mutate):
    """Una misma palabra admisible para dos perfiles distintos en la consulta de 1129."""
    m, p, t = 32**3, 1129, 8
    labels = [q for q in range(10949, 13044) if prime(q)]
    n0 = 1 + len(labels)
    check(prime(p) and p > 32**2 and n0 == 226, "etiquetas de la palabra")
    # Con L=1024 el tamaño de la palabra de §8.3 se conoce sin logaritmos flotantes.
    lengths = [ceil(100*128**2*(1024//t)*16*z) for z in log_interval(Q(2))]
    check(lengths[0] == lengths[1] == 2325815994, "techo de la longitud")
    n = lengths[0]
    copies, padding = divmod(n, 452)
    actual = [0]*p
    representative = [0]*p
    observed = [0]*p
    length = 9*copies + padding  # La fila consultada se registra, pero aporta cero.
    for i, q in enumerate(labels):
        start = 1 if i < 218 else i-216
        weight = (2 + int(i < 7))*copies if i < 218 else 0
        length += weight
        for x in range(start, m+1, q):
            actual[x % p] += 1
        for x in range(1, m+1, q):
            representative[x % p] += 1
            observed[x % p] += weight
    check(length == n and n0*p <= m*1024, "coste de cada símbolo")
    for profile in (actual, representative):
        for count, value in zip(profile, observed):
            check(128*p*abs(n0*value - n*count) <= n*(m*t + p*count),
                  "la palabra no aproxima todas las consultas")
    ratio = RHO**2 if mutate else BACK
    failures = 0
    for z, (count, candidate) in enumerate(zip(actual, representative)):
        y = Q(p*count, m*t)
        yp = Q(p*candidate, m*t)
        check(y <= 1 or yp > RHO, "ida de la marca")
        failures += yp > RHO and y <= RHO**2
        check(yp <= RHO or y > ratio,
              f"retorno de (31), p={p}, z={z}, y/t={y} <= {ratio}")
    check(failures == 1 and actual[1] == 218 and representative[1] == 225,
          "faltó separar rho² del umbral de retorno")
    return p, n, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="sustituir el umbral de retorno por el cuadrado de la ida")
    args = parser.parse_args()
    try:
        constants()
        indices = indices_and_centres()
        tail = conditional_tail()
        sieve = sieve_kernel()
        integrals = flux()
        masks = lower_masks()
        erased = erasures()
        word = shared_word(args.self_test)
    except Violation as issue:
        print(f"VIOLATION: {issue}")
        return 10
    print(f"filas={indices}")
    print(f"historias={tail[0]} cola={tail[1]} criba={sieve}")
    print(f"integrales={integrals} mascaras={masks}")
    print(f"borrados={erased} palabra={word}")
    print("CONTROL_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
