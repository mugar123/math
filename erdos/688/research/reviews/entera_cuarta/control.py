"""B-204. Controles exactos de las cotas y de los modelos de particiones."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, isqrt, prod
import sys


def require(ok, *data):
    if not ok:
        print('VIOLATION:', *data)
        raise SystemExit(10)


def log_bounds(a, b):
    t = Q(a-b, a+b)
    require(0 < t < 1, 'serie', t)
    m = 22
    lo = 2*sum(t**i/i for i in range(1, 2*m, 2))
    return lo, lo + 2*t**(2*m+1)/((2*m+1)*(1-t*t))


def limits():
    s, S = log_bounds(390, 368)
    b, B = log_bounds(499, 390)
    c, C = s+4*b, S+4*B
    require(sum(Q(1, factorial(i)) for i in range(9))*368 > 1000, 'corte')
    require(3*(1-log_bounds(2, 1)[0]) < Q('0.92056') and S+3*B < Q('0.79745'), 'tres')
    require(4*B < 1 < c and C < Q('1.044') and 3*b > Q('0.7'), 'cuatro')
    require((17*S)**2 < 1+(c-1)**2 < 1+(C-1)**2 < (18*s)**2, 'óptimo')
    out = []
    for k, lower, mass in [(4, '0.00062328634241863', '0.00858513914938'),
                           (3, '0.00083104845655817', '0.01228370201007')]:
        # Comparaciones de cuadrados de números positivos. No se redondean raíces.
        z = Q(lower)
        require(c-k*z/s > 0 and (c-k*z/s)**2 > 1+(C-1)**2, 'coste inferior', k)
        require(C-k*(z+Q(1, 10**17))/S > 0 and
                (C-k*(z+Q(1, 10**17))/S)**2 < 1+(c-1)**2, 'coste superior', k)
        for step in (0, 1):
            t = Q(mass)+Q(step, 10**14)
            lo, hi = c-k*t, C-k*t
            require(1 < lo < hi and lo-k*(B-t)/100 > 0, 'dominio', k)
            if step:
                require((hi-k*(b-t)/100)**2 < 1+(lo-1)**2, 'masa superior', k)
            else:
                require((lo-k*(B-t)/100)**2 > 1+(hi-1)**2, 'masa inferior', k)
        out.append((lower, mass))
    return out


def local(mutate):
    count = 0
    for a, b, t in product(range(13), range(23), map(Q, ['1/2', 0, 1, '7/3', 3, 17])):
        g, f = max(0, a-1), max(0, a+b-1)-max(0, a-1)
        y = (f-t*g)**2
        r = b*(b-1)+t*t*a*(a-1)-2*t*a*b
        require(y+f+t*t*g == 2*(1+t)*b*(a > 0)+r, 'identidad puntual', a, b, t)
        penalty = 0 if mutate else Q(1, 4)
        rhs = f-(t+penalty)*g
        require(y >= rhs, 'penalización de (20)', a, b, t, y, '<', rhs)
        count += 1
    return count


def crossing(n, p, a, q, b):
    start = a+p*((b-a)*pow(p, -1, q) % q)
    return range(start or p*q, n+1, p*q)


def arithmetic():
    n = 45500
    primes = [p for p in range(2, isqrt(n)+1)
              if all(p % i for i in range(2, isqrt(p)+1))]
    A = [p for p in primes if n**368 < p**1000 <= n**390]
    T = [p for p in primes if n**390 < p**1000 <= n**499]
    s, b = [sum(Q(1, p) for p in band) for band in [A, T]]
    require(A == [53, 59, 61] and len(T) == 29 and s+3*b < 1 < s+4*b, 'bandas', A, T)
    # Toda la partición de una tercera coordenada sobre una pareja de filas.
    p, q, r = A[0], A[1], T[0]
    row = crossing(n, p, 1, q, 1)
    hist = Counter(x % r for x in range(1, n+1) if x % p == x % q == 1)
    require(sum(v*v for v in hist.values()) == len(row) == len(hist) < r, 'ternas únicas')
    for z in range(r):
        j = (z-row[0])*pow(p*q, -1, r) % r
        require(hist[z] == int(j < len(row)), 'posición de terna', p, q, r, z)
    # No basta la misma cantidad de masas indivisibles, aun dentro de una fila.
    shifted = Counter((x+1) % r for x in row)
    require(shifted != hist and sorted(shifted.values()) == sorted(hist.values()), 'posición')
    tested = 0
    for starts in [(0, 0, 0), (1, 1, 1), tuple(n % p for p in A), (7, 11, 0)]:
        da = Counter(x for p, z in zip(A, starts) for x in range(z or p, n+1, p))
        rank = {}
        for q in T:
            counts = Counter(x % q for x in da)
            rank[q] = sorted((counts[z], z) for z in range(q))
        costs = [Q(sum(rank[q][i][0] for q in T), n) for i in range(4)]
        for k in (0, 1, 3, 4, None):
            sizes = {q: k if k is not None else q % 5 for q in T}
            choices = [(q, z) for q in T for _, z in rank[q][:sizes[q]]]
            beta = sum(Q(sizes[q], q) for q in T)
            d = sum(Q(sizes[q], q)**2 for q in T)
            d0 = sum(Q(1, p*p) for p in A)
            db = Counter(x for q, z in choices for x in range(z or q, n+1, q))
            dist = Counter((da[x], db[x]) for x in da.keys() | db.keys())
            holes = 1-Q(sum(dist.values()), n)
            w = Q(sum(da.values())-len(da), n)
            M = Q(sum(db[x] for x in da), n)
            delta = s+beta-1
            means = Q(sum(da.values())+sum(db.values()), n)
            require(abs(means-s-beta) <= Q(len(A)+len(choices), n), 'medias')
            if k is not None:
                require(M == sum(costs[:k]), 'rango', k)
            # Reconstruir los momentos por parejas, al margen de los grados.
            entries = list(zip(A, starts))+choices
            pairs = [(p, q, len(crossing(n, p, u, q, z)))
                     for (p, u), (q, z) in combinations(entries, 2) if p != q]
            for t in (Q(0), Q(1, 2), Q(16), beta/s):
                R = 2*sum(h*(-t if p in A else 1)*(-t if q in A else 1)
                          for p, q, h in pairs)/Q(n)
                err = (len(choices)+t*len(A))**2/n
                require(abs(R-(beta-t*s)**2+d+t*t*d0) <= err, 'restos', k, t)
                gap = Q(0)
                for (a, v), weight in dist.items():
                    g = max(0, a-1)
                    f = v if a else v-1
                    gap += weight*((f-t*g)**2-f+(t+Q(1, 4))*g)/n
                total = 2*(1+t)*M+R-2*(means-1)-(t*t-t-Q(9, 4))*w
                require(total == 2*holes+gap and gap >= 0, 'resto exacto de (21)', k, t)
                floor = 2*delta+(t*t-t-Q(9, 4))*w-(beta-t*s)**2
                require(2*(1+t)*M >= floor+d+t*t*d0-err-Q(2*len(entries), n), 'cota', k)
                tested += 1
    return tested, (A[0], A[1], T[0], len(row))


def inspect_law(n, primes, sizes, law, denominator, cap):
    # El símbolo -1 significa cualquier residuo inactivo, repartido de modo uniforme.
    require(sum(law.values()) == denominator and min(law.values()) >= 0, 'probabilidades')
    occupied = [tuple((i, z) for i, z in enumerate(word) if z != -1) for word in law]
    moments = Counter()
    union = Counter()
    for labels, wt in zip(occupied, law.values()):
        for d in range(4):
            for subset in combinations(labels, d):
                moments[subset] += wt
        if any(i < 2 for i, _ in labels):
            union[()] += wt
            for key in labels:
                union[key] += wt
    # Incluir los complementos de las categorías activas usando inclusión y exclusión.
    def project(labels):
        for i, z in labels:
            if z == -1:
                rest = tuple(e for e in labels if e != (i, z))
                return project(rest)-sum(project(tuple(sorted(rest+((i, a),)))) for a in range(sizes[i]))
        return moments[labels]
    total = [0]*4
    for d in (1, 2, 3):
        for coords in combinations(range(len(primes)), d):
            summed = 0
            for vals in product(*(range(-1, sizes[i]) for i in coords)):
                weight = project(tuple(zip(coords, vals)))
                multiplicity = prod(primes[i]-sizes[i] for i, z in zip(coords, vals) if z < 0)
                summed += weight
                total[d] += multiplicity
                require(weight >= 0, 'marginal negativa')
                if d < 3:
                    require(weight*prod(primes[i] for i in coords) == multiplicity*denominator,
                            'pareja completa', coords, vals)
                elif cap:
                    require(0 < n*weight < multiplicity*denominator, 'terna fraccionaria', coords, vals)
            require(summed == denominator, 'suma de marginal', coords)
    mu = Q(union[()], denominator)
    ranks = []
    for i, q in enumerate(primes[2:], 2):
        scores = [Q(q*union[i, z], denominator) for z in range(sizes[i])]
        rest = (q*mu-sum(scores))/(q-sizes[i])
        require(0 <= rest <= 1, 'inactivos', q)
        ranks.append(scores+[rest])
    return total[2:], ranks, mu


def mixture(k, shape):
    # Miniatura algebraica. Enumeración del producto entero de los estados activos.
    n, primes = 1111, (11, 13, 17, 19, 23, 29, 31)
    sizes = [1, 1]+[k]*5
    scale = 10000
    s, b = [sum(Q(1, p) for p in band) for band in [primes[:2], primes[2:]]]
    c = s+k*b
    if k == 3:
        levels = [scale]*k
    else:
        def mass_sq(i):
            return (s+b*(k*scale-i*sum(shape))/scale)**2
        step = next(i for i in range(scale+1) if mass_sq(i) <= 1+(c-1)**2)
        levels = [scale-t*step for t in shape]
        require(3*scale < 4*min(levels) < 4*scale, 'tasa')
    rates = [[scale], [scale]]+[levels for _ in primes[2:]]
    weights = [[2*a for a in row]+[p*scale-2*sum(row)] for row, p in zip(rates, primes)]
    require(min(map(min, weights)) > 0, 'capacidad')
    den = 4*prod(p*scale for p in primes)
    law = Counter()
    for word in product(*(range(-1, d) for d in sizes)):
        law[word] = prod(weights[i][z] for i, z in enumerate(word))
    require(sum(law.values())*4 == den, 'suceso reservado')
    labels = [(i, z) for i, d in enumerate(sizes) for z in range(d)]
    def add(entries, amount):
        require(amount >= 0, 'masa negativa', entries)
        active = dict(entries)
        law[tuple(active.get(i, -1) for i in range(len(primes)))] += amount
    for (i, z), (h, t) in combinations(labels, 2):
        if i != h:
            factor = scale**2-rates[i][z]*rates[h][t]
            add([(i, z), (h, t)], den//(primes[i]*primes[h]*scale**2)*factor)
    for i, z in labels:
        add([(i, z)], den//primes[i]-sum(wt for word, wt in law.items() if word[i] == z))
    require(sum(law.values()) < den, 'sin vacío')
    add([], den-sum(law.values()))
    totals, ranks, mu = inspect_law(n, primes, sizes, law, den, True)
    hit = 1-prod(1-Q(2, p) for p in primes[:2])
    require(mu == s/2+hit/4, 'masa inferior')
    for scores in ranks:
        require(scores == sorted(scores) and scores[k-1] < scores[k], 'orden de costes')
        for z, cost in enumerate(scores[:k]):
            factor = Q(levels[z], scale)
            require(cost == s*(1-factor)+factor*hit/2, 'coste de etiqueta')
    return len(law), totals, min(levels)


def nested():
    primes = (11, 13, 31)
    p, h, q = primes
    den = prod(primes)
    law = Counter()
    law[0, 0, 0] = p
    law[0, -1, 0] = h-p
    law[-1, -1, 0] = p*h-h
    law[0, 0, -1] = q-p
    law[0, -1, -1] = h*q-h-(q-p)
    law[-1, 0, -1] = p*q-p-(q-p)
    law[-1, -1, -1] = den-sum(law.values())
    n = 1111
    _, ranks, mu = inspect_law(n, primes, [1]*3, law, den, False)
    triple = Q(law[0, 0, 0], den)
    require(ranks[0][0] == Q(1, p) < mu < ranks[0][1] and triple == Q(1, h*q) > Q(1, n),
            'obstrucción de la terna anidada')
    return triple


def discrete(k):
    # Mismos recuentos de filas y de parejas activas que en un intervalo concreto.
    n, primes = 1111, (11, 13, 17, 19, 23, 29, 31)
    sizes = [1, 1]+[k]*5
    goals = {(i, z): len(range(z or p, n+1, p)) for i, p in enumerate(primes) for z in range(p)}
    labels = [(i, z) for i, d in enumerate(sizes) for z in range(d)]
    target = {((i, z), (h, t)): len(crossing(n, primes[i], z, primes[h], t))
              for (i, z), (h, t) in combinations(labels, 2) if i != h}
    core, used, triples = [], Counter(), set()
    first = ((0, 0), (1, 0))
    proposed = [first+((2, 0), (3, 0))]+[first+((i, z),) for i in [2, 3] for z in range(k)]
    rejected = 0
    for marks in proposed:
        if triples.intersection(combinations(marks, 3)):
            rejected += 1
            continue
        if all(used[pair] < target[pair] for pair in combinations(marks, 2)):
            core.append(marks)
            used.update(combinations(marks, 2))
            triples.update(combinations(marks, 3))
    require(rejected == 2, 'colisiones no descartadas')
    multiple = core+[pair for pair in target for _ in range(target[pair]-used[pair])]
    rows = Counter(e for marks in multiple for e in marks)
    require(all(rows[e] <= goals[e] for e in labels), 'exceso de fila')
    sites = multiple+[(e,) for e in labels for _ in range(goals[e]-rows[e])]
    require(len(sites) <= n, 'exceso de sitios')
    sites += [()]*(n-len(sites))
    matrix = [dict(row) for row in sites]
    incidence = Counter(pair for row in sites for pair in combinations(row, 2))
    require(incidence == Counter(target), 'parejas activas')
    # En cada primo repartir los residuos restantes sin repetir una terna.
    for i, p in enumerate(primes):
        seen = {e: set() for e in target}
        remaining = {z: goals[i, z] for z in range(sizes[i], p)}
        for site, word in zip(sites, matrix):
            if i not in word:
                allowed = [z for z in remaining if remaining[z] and
                           all(z not in seen[pair] for pair in combinations(site, 2))]
                require(allowed, 'sin color', site, i)
                z = max(allowed, key=remaining.get)
                remaining[z] -= 1
                word[i] = z
            for pair in combinations(site, 2):
                if all(h != i for h, _ in pair):
                    require(word[i] not in seen[pair], 'terna repetida', pair)
                    seen[pair].add(word[i])
        require(sum(remaining.values()) == 0, 'cuotas de inactivas')
    require(Counter((i, z) for row in matrix for i, z in row.items()) == Counter(goals), 'particiones')
    # La terna con los tres residuos cero vale uno aquí, cero en [1,n].
    require(sum(row[0] == row[1] == row[2] == 0 for row in matrix) == 1 and
            prod(primes[:3]) > n, 'falta testigo de incompatibilidad')
    return len(core), len(multiple), len(target)


def main():
    require(sys.argv[1:] in ([], ['--self-test']), 'argumentos')
    points = local(bool(sys.argv[1:]))
    bounds = limits()
    checks, pair = arithmetic()
    shapes = [(1, 1, 1, 1), (0, 1, 1, 1), (0, 0, 1, 1), (0, 0, 0, 1), (1, 2, 3, 4)]
    models = [mixture(3, None)]+[mixture(4, shape) for shape in shapes]
    scarce = nested()
    discrete_models = [discrete(k) for k in (3, 4)]
    print('CONTROL_OK grados', points, 'cotas', bounds, 'perfiles', checks, 'fila', pair,
          'modelos', models, 'anidada', scarce, 'discretos', discrete_models)


if __name__ == '__main__':
    main()
