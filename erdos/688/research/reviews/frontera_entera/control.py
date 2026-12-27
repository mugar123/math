"""B-207. Contraste exacto del núcleo, el reparto de cuotas y la posición de las ternas."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, floor, isqrt, lcm, prod
import sys


def require(ok, *data):
    if not ok:
        print('VIOLATION:', *data)
        raise SystemExit(10)


N = 3456
LOW = (13, 17, 19)
HIGH = (23, 29, 31, 37, 41, 43, 47)
PRIMES = LOW + HIGH
ETA = Q(7, 20)
SIZE = floor((1-ETA)*N*ETA**2)
S = sum(Q(1, p) for p in LOW)
B = sum(Q(1, p) for p in HIGH)


def active_labels(k):
    # Se eligen sin usar los costes de la construcción.
    chosen = {p: [0] for p in LOW}
    for q in HIGH:
        counts = Counter(x % q for p in LOW for x in range(p, N+1, p))
        chosen[q] = sorted(range(q), key=lambda z: (counts[z], z))[:k]
    return chosen


def core(chosen):
    labels = [(p, z) for p in PRIMES for z in chosen[p]]
    pairs = [(e, f) for e, f in combinations(labels, 2) if e[0] != f[0]]
    # Cotas simultáneas para las tasas de todos los perfiles.
    low = {(e, f): ceil((1-2*ETA)*N/(e[0]*f[0])) for e, f in pairs}
    rate = {p: Q(93, 100) if len(chosen[p]) == 4 else 1 for p in PRIMES}
    upper = {(e, f): floor((1-ETA/2)*N*rate[e[0]]*rate[f[0]]/(e[0]*f[0]))
             for e, f in pairs}
    used, triples, sites = Counter(), set(), []

    def add(site):
        marks = tuple(sorted(site))
        require(len(dict(marks)) == len(marks), 'primo repetido', marks)
        require(not triples.intersection(combinations(marks, 3)), 'terna repetida', marks)
        triples.update(combinations(marks, 3))
        used.update(combinations(marks, 2))
        sites.append(marks)

    # Cada etiqueta alta acompaña exactamente una vez a cada pareja baja.
    for i, (p, h) in enumerate(combinations(LOW, 2)):
        for t in range(7):
            marks = [(p, 0), (h, 0)]
            marks.extend((q, z) for j, q in enumerate(HIGH)
                         for k, z in enumerate(chosen[q]) if (k+i*j) % 7 == t)
            add(marks)
    require(all(used[pair] <= upper[pair] for pair in pairs), 'tope del inicio')

    def need(pair):
        return max(0, low[pair]-used[pair])

    while True:
        candidates = [pair for pair in pairs if need(pair)]
        if not candidates:
            break
        pair = max(candidates, key=lambda a: (need(a), a[0][0] in LOW, a))
        marks = list(pair)
        while True:
            options = []
            for e in labels:
                if e[0] in dict(marks):
                    continue
                new = [tuple(sorted((e, f))) for f in marks]
                if any(used[a] >= upper[a] for a in new):
                    continue
                if any(tuple(sorted((e, f, g))) in triples for f, g in combinations(marks, 2)):
                    continue
                options.append((sum(map(need, new)), sum(upper[a]-used[a] for a in new), e))
            if not options:
                break
            marks.append(max(options)[-1])
        add(marks)
    for e, f, g in combinations(labels, 3):
        if e[0] in LOW and f[0] in HIGH and f[0] != g[0] and (e, f, g) not in triples:
            if all(used[a] < upper[a] for a in combinations((e, f, g), 2)):
                add((e, f, g))
    return sites, used


def interval(pairs):
    rows = {(p, z): set(range(z or p, N+1, p)) for p in PRIMES for z in range(p)}
    sizes = {e: len(points) for e, points in rows.items()}
    goals = {(e, f): len(rows[e] & rows[f]) for e, f in pairs}
    require(all(abs(h*p-N) <= p for (p, _), h in sizes.items()), 'redondeo individual')
    require(all(abs(h*p*q-N) <= p*q for ((p, _), (q, _)), h in goals.items()), 'redondeo de pareja')
    return sizes, goals


def discrete(chosen, block, used, mutate, hide=False):
    sizes, goals = interval(used)
    require(min(goals[a]-used[a] for a in goals) >= 0, 'cuota de pareja')
    sites = block+[a for a in goals for _ in range(goals[a]-used[a])]
    mult = len(sites)
    remaining = Counter(sizes)
    remaining.subtract(e for marks in sites for e in marks)
    require(min(remaining.values()) >= 0, 'cuota individual')
    sites.extend(((p, z),) for p in PRIMES for z in chosen[p] for _ in range(remaining[p, z]))
    blank = N-len(sites)
    require(blank >= SIZE-len(block), 'presupuesto de sitios', blank)
    sites.extend([()] * blank)
    matrix = [dict(marks) for marks in sites]
    hits = [any(p in row for p in LOW) for row in matrix]
    lower = [i for i in range(mult, N) if hits[i]]
    require(len(lower) > S*N/2, 'individuales inferiores', len(lower))
    # Cada color de una pareja se prohíbe en los sitios siguientes de esa pareja.
    for p in PRIMES:
        quota = Counter({z: sizes[p, z] for z in range(p) if z not in chosen[p]})
        colors = sorted(quota)
        # Ensayo separado si las activas ya no se exigen primeras.
        if hide and p in HIGH:
            spare, colors = colors[:4], colors[4:]
            unused = [i for i in range(mult, N) if not hits[i] and p not in matrix[i]]
            for z in spare:
                require(quota[z] <= len(unused), 'reserva sin aciertos', p, z)
                for _ in range(quota[z]):
                    matrix[unused.pop()][p] = z
                quota[z] = 0
        restricted = [i for i in range(mult) if p not in matrix[i]]
        occupied, score = Counter(), Counter()
        seen = {a: set() for a in goals}
        for i in sorted(restricted, key=lambda i: (-len(sites[i]), -hits[i], i)):
            pairs = list(combinations(sites[i], 2))
            free = [z for z in colors if occupied[z] < N//(4*p) and all(z not in seen[a] for a in pairs)]
            require(free, 'sin color', p, i)
            z = min(free, key=lambda c: (score[c] if hits[i] else occupied[c], occupied[c], c))
            matrix[i][p] = z
            occupied[z] += 1
            score[z] += hits[i]
            quota[z] -= 1
            for a in pairs:
                seen[a].add(z)
        if p in HIGH:
            minimum = floor(S*N/(3*p))
            for j, i in enumerate(lower):
                z = colors[j % len(colors)] if j < minimum*len(colors) else min(colors, key=score.get)
                matrix[i][p] = z
                score[z] += 1
                quota[z] -= 1
            require(all(score[z]-sum(hits[i] and matrix[i][p] == z for i in restricted) >= minimum
                        for z in colors), 'reserva de inactivas', p)
        free = [i for i in range(mult, N) if p not in matrix[i]]
        extra = [z for z in colors for _ in range(quota[z])]
        require(min(quota.values()) >= 0 and len(free) == len(extra), 'cuota final', p)
        for i, z in zip(free, extra):
            matrix[i][p] = z
    if mutate:
        # Intercambio de inactivas. Conserva todas las cuotas y los costes.
        p = LOW[2]
        z = matrix[0][p]
        j = next(i for i in range(mult, N) if matrix[i][p] == z)
        matrix[1][p], matrix[j][p] = matrix[j][p], matrix[1][p]
    require(all(set(row) == set(PRIMES) for row in matrix), 'partición incompleta')
    require(Counter(e for row in matrix for e in row.items()) == Counter(sizes), 'tamaños finales')
    active = [tuple((p, row[p]) for p in PRIMES if row[p] in chosen[p]) for row in matrix]
    require(active == sites, 'activación alterada')
    require(Counter(a for marks in active for a in combinations(marks, 2)) == Counter(goals),
            'parejas activas redondeadas')
    margin = N
    for q in HIGH:
        scores = Counter(row[q] for row in matrix if any(row[p] == 0 for p in LOW))
        best_external = min(scores[z] for z in range(q) if z not in chosen[q])
        margin = min(margin, best_external-max(scores[z] for z in chosen[q]))
        if hide:
            require(sorted(scores[z] for z in range(q))[3] == 0, 'cuatro inactivas baratas', q)
    require(margin < 0 if hide else margin > 0, 'orden de costes', margin)
    observed, support = set(), {}
    for marks, row in zip(active, matrix):
        for e, f in combinations(marks, 2):
            for r in PRIMES:
                if r in (e[0], f[0]):
                    continue
                triple = tuple(sorted((e, f, (r, row[r]))))
                cells = support.setdefault((e, f, r), set())
                require(row[r] not in cells, 'terna repetida en los sitios', triple)
                cells.add(row[r])
                observed.add(triple)
    differences = forbidden = 0
    for (e, f, r), cells in support.items():
        p, a = e
        q, b = f
        start = next(x for x in range(a or p, p*q+1, p) if x % q == b)
        length = 1+(N-start)//(p*q)
        inverse = pow(p*q, -1, r)
        exact = {z for z in range(r) if ((z-start)*inverse) % r < length}
        require(exact == {x % r for x in range(start, N+1, p*q)}, 'posición aritmética', e, f, r)
        require(len(exact) == len(cells) == goals[e, f], 'longitud de fila', e, f, r)
        differences += exact != cells
        if p in LOW and q in LOW and r in HIGH and a == b == 0:
            require(0 in cells and 0 not in exact, 'testigo perdido', p, q, r)
            forbidden += 1
    require(len(support) == (len(PRIMES)-2)*len(goals), 'soportes incompletos')
    require(differences and forbidden == 3*len(HIGH), 'soportes incompatibles', forbidden)
    return mult, len(lower), margin, len(observed), differences, len(support)


def weighted(chosen, block, used):
    # Ley de activación en unidades de 1/den, antes de dividir las categorías inactivas.
    den = lcm(N, prod(PRIMES))
    law = Counter()
    for marks in block:
        law[marks] += den//N
    law[()] += (SIZE-len(block))*(den//N)
    for (e, f), count in used.items():
        gauge = den//(e[0]*f[0])-count*(den//N)
        require(gauge >= 0, 'pareja exterior negativa', e, f)
        law[e, f] += gauge
    for p in PRIMES:
        for z in chosen[p]:
            e = p, z
            delta = den//p-sum(x for a, x in law.items() if e in a)
            law[e,] += delta
            require(delta > 0, 'masa individual', e)
    rest = den-sum(law.values())
    require(rest > 0, 'masa del vacío', rest)
    law[()] += rest
    require(min(law.values()) >= 0 and sum(law.values()) == den, 'normalización')
    words = [(dict(a), x) for a, x in law.items()]
    counts = [0]*4
    partial = unique = 0
    for d in (1, 2, 3):
        for ps in combinations(PRIMES, d):
            projection = Counter()
            for word, mass in words:
                projection[tuple(word.get(p, -1) for p in ps)] += mass
            require(sum(projection.values()) == den, 'proyección', ps)
            for zs in product(*(chosen[p]+[-1] for p in ps)):
                # Los residuos de una categoría inactiva tienen la misma masa.
                mult = prod(p-len(chosen[p]) for p, z in zip(ps, zs) if z == -1)
                mass = projection[zs]
                counts[d] += mult
                if d <= 2:
                    require(mass*prod(ps) == mult*den, 'marginal o pareja', ps, zs)
                elif -1 in zs:
                    require(mass*N < mult*den, 'inactiva sobre el tope', ps, zs)
                    if zs.count(-1) == 1:
                        require(mass > 0, 'terna mixta vacía', ps, zs)
                        partial += mult
                else:
                    require(mass*N in (0, den), 'terna activa fraccionaria', ps, zs)
                    unique += mass > 0
    mu = sum(mass for word, mass in words if any(p in word for p in LOW))
    for q in HIGH:
        scores = [sum(mass for word, mass in words if word.get(q) == z and any(p in word for p in LOW))
                  for z in chosen[q]]
        require(max(scores)*(q-len(chosen[q])) < mu-sum(scores), 'orden ponderado', q)
        require(all(Q(q*x, den) == S-Q(3*q, N) for x in scores), 'coste por etiqueta', q)
    require(unique == sum(len(a)*(len(a)-1)*(len(a)-2)//6 for a in block), 'soporte de ternas')
    require(all(counts[j] == sum(map(prod, combinations(PRIMES, j))) for j in (1, 2, 3)),
            'tamaño del producto')
    return counts[1:], unique, partial


def check_block(chosen, sites, used):
    k = len(chosen[HIGH[0]])
    c = S+k*B
    if k == 4:
        require(1 < c and c-1 < Q(7, 100)*B, 'tasas de la miniatura')
    require(len(sites) <= SIZE and max(map(len, sites)) <= ceil(10/ETA), 'tamaño del núcleo')
    require(all(tuple(sorted(dict(a).items())) == a for a in sites), 'etiquetas del mismo primo')
    triple_counts = Counter(t for a in sites for t in combinations(a, 3))
    require(max(triple_counts.values()) == 1, 'repetición en el núcleo')
    labels = [(p, z) for p in PRIMES for z in chosen[p]]
    require(set(used) == {(e, f) for e, f in combinations(labels, 2) if e[0] != f[0]}, 'faltan parejas')
    actual = Counter(e for a in sites for e in a)
    for p, z in labels:
        require(actual[p, z]*p <= 2*N*ETA, 'cuota de etiqueta', p, z)
    for e, f in used:
        p, q = e[0], f[0]
        rate = Q(93, 100)**((p in HIGH)+(q in HIGH)) if k == 4 else 1
        value = sum(e in a and f in a for a in sites)
        require(value == used[e, f] and 1-2*ETA <= Q(value*p*q, N) <= rate*(1-ETA/2),
                'intervalo D', e, f, value)
    # La desigualdad de Cauchy cuenta ternas activas de ceros imposibles en [1,N].
    require(all(0 in chosen[p] for p in PRIMES), 'faltan etiquetas cero')
    degrees = [(sum(p in LOW for p, z in a), sum(p in HIGH and z == 0 for p, z in a)) for a in sites]
    hits = sum(x*y for x, y in degrees)
    mass = sum(y for x, y in degrees)
    zeros = sum(x*(x-1)*y//2 for x, y in degrees)
    require(zeros > 0 and 2*zeros*mass >= hits*(hits-mass), 'ternas de ceros', zeros)
    require(zeros == sum(all(z == 0 for p, z in t) and sum(p in LOW for p, z in t) == 2
                         for t in triple_counts), 'soporte de ceros')
    target = {((p, 0), (h, 0), (q, z)) for p, h in combinations(LOW, 2)
              for q in HIGH for z in chosen[q]}
    require(target <= triple_counts.keys(), 'faltan ternas de dos inferiores')
    return zeros


def limits():
    def bounds(x):
        # Últimas sumas parciales par e impar de la serie alternada de log(1+x).
        require(0 < x < 1, 'serie de logaritmo')
        bottom = sum((-1)**(j+1)*x**j/j for j in range(1, 49))
        return bottom, bottom+x**49/49

    def root(x):
        unit = 10**25
        base = isqrt(x.numerator*unit**2//x.denominator)
        return Q(base, unit), Q(base+1, unit)

    s, t = bounds(Q(22, 368))
    b, d = bounds(Q(109, 390))
    c, C = s+4*b, t+4*d
    h, H = root(1+(c-1)**2)[0], root(1+(C-1)**2)[1]
    require(Q('0.058') < s < t < Q('0.059') and Q('0.246') < b < d < Q('0.247'), 'masas límite')
    require(1 < c < C < Q('1.044') and 5*(C-h) < b, 'margen de las cuatro tasas')
    require(Q('0.00249314536967453661') < s*(c-H) < t*(C-h) < Q('0.00249314536967453662'),
            'intervalo de S')
    # Identidad exacta en masas auxiliares con raíz racional y caras degeneradas.
    x = Q(1, 47)
    c = 1+2*x/(1-x*x)
    h = (1+x*x)/(1-x*x)
    s = Q(58, 1000)
    b = (c-s)/4
    require(h*h == 1+(c-1)**2, 'raíz racional')
    faces = Counter()
    for profile in product(range(5), repeat=4):
        if not sum(profile) or tuple(sorted(profile)) != profile:
            continue
        y = [s*(c-h)*a/sum(profile) for a in profile]
        rates = [1-(c-h)*v/(b*s*(c-h)) for v in y]
        require(s+b*sum(rates) == h and min(rates) > Q(4, 5), 'normalización', profile)
        require(sorted(s*b*(1-a) for a in rates) == y, 'orden de los costes', profile)
        faces[profile.count(0)] += 1
    require(set(faces) == set(range(4)), 'caras no ensayadas')
    return [faces[j] for j in range(4)]


def relabel():
    # Cada etiqueta alta de la miniatura coincide con cada pareja de inferiores.
    # Agotar las elecciones de las inferiores y optimizar las altas primo a primo.
    rows = {}
    for p, h in combinations(LOW, 2):
        for a, b in product(range(p), range(h)):
            points = [x for x in range(a or p, N+1, p) if x % h == b]
            rows[p, h, a, b] = {q: {x % q for x in points} for q in HIGH}
    minima = {}
    for values in product(*(range(p) for p in LOW)):
        labels = dict(zip(LOW, values))
        projections = [rows[p, h, labels[p], labels[h]] for p, h in combinations(LOW, 2)]
        missed = Counter()
        for q in HIGH:
            frequencies = Counter(z for row in projections for z in row[q])
            ordered = sorted((frequencies[z] for z in range(q)), reverse=True)
            for k in (3, 4):
                missed[k] += 3*k-sum(ordered[:k])
        for k in (3, 4):
            minima[k] = min(minima.get(k, (3*k*len(HIGH)+1, ())), (missed[k], values))
    require(minima == {3: (4, (0, 0, 15)), 4: (10, (0, 0, 15))}, 'reetiquetado', minima)
    return [minima[k][0] for k in (3, 4)]


def main():
    require(sys.argv[1:] in ([], ['--self-test']), 'argumentos')
    require(all(p > 1 and all(p % i for i in range(2, isqrt(p)+1)) for p in PRIMES), 'primos')
    require(len(set(PRIMES)) == len(PRIMES) and prod(sorted(PRIMES)[:3]) > N, 'dominio de las ternas')
    faces = limits()
    outputs = []
    for k in (3, 4):
        chosen = active_labels(k)
        block, used = core(chosen)
        zeros = check_block(chosen, block, used)
        weights = weighted(chosen, block, used)
        counts = discrete(chosen, block, used, bool(sys.argv[1:]))
        outputs.append((k, len(block), len(used), zeros, weights, counts))
    unordered = discrete(chosen, block, used, False, hide=True)
    print('CONTROL_OK caras', faces, 'núcleo', SIZE, 'modelos', outputs,
          'sin orden', unordered[2], 'reetiquetado', relabel())


if __name__ == '__main__':
    main()
