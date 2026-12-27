"""Lectura B-211. Controles propios con enteros y fracciones, sin ficheros auxiliares."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import accumulate, combinations, permutations, product
from math import comb, factorial, gcd, prod
import sys


def require(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def sampling(mutate):
    """§§7.4 y 7.5. Dos permutaciones enteras y todas las posiciones de las marcas."""
    n = 9
    levels = (0, 1, 1, 2, 2, 2, 1, 2, 1)
    deck = {0: [0], 1: [1, 2, 4, 8], 2: [3, 6, 12, 9]}
    cards = [a for a in levels]
    for level, pool in deck.items():
        require(len(pool) == cards.count(level) and all(t.bit_count() == level for t in pool),
                "cuotas", level)
        require(len({sum(t >> i & 1 for t in pool) for i in range(4)}) == 1, "regularidad", level)
    hands = []
    for one, two in product(permutations(deck[1]), permutations(deck[2])):
        it = {0: iter(deck[0]), 1: iter(one), 2: iter(two)}
        hands.append(tuple(next(it[l]) for l in levels))
    tests = changes = laws = 0
    for a, b in ((1, 1), (1, 3), (-1, 6), (2, 7)):
        t = [(a*x+b) % n for x in range(n)]
        inv = [t.index(y) for y in range(n)]
        cost = [l*(levels[t[x]]+levels[inv[x]]) for x, l in enumerate(levels)]
        require(sum(v*v for v in cost) <= 16*sum(l*levels[t[x]] for x, l in enumerate(levels)),
                "suma de cuadrados", a, b)
        order = sorted(range(n), key=cost.__getitem__, reverse=True)
        for A, B in ((1, 1), (1, 2), (3, 5), (7, 9), (15, 15)):
            theory = F(0)
            for x, y in enumerate(t):
                l, k = levels[x], levels[y]
                term = F(l*k*A.bit_count()*B.bit_count(), 16)
                if l == k:
                    pool = deck[l]
                    both = F(sum((z & A).bit_count()*(z & B).bit_count() for z in pool), len(pool))
                    if x == y:
                        term = both
                    elif not mutate:
                        term -= (both-term)/(len(pool)-1)
                theory += term
            values = {row: sum((row[x] & A).bit_count()*(row[y] & B).bit_count()
                               for x, y in enumerate(t)) for row in hands}
            actual = F(sum(values.values()), len(hands))
            require(actual == theory, "sin reemplazo", (a, b), A, B, actual, theory)
            for row, start in values.items():
                for x, y in combinations(order, 2):
                    if levels[x] == levels[y]:
                        swap = list(row)
                        swap[x], swap[y] = swap[y], swap[x]
                        require(abs(start-values[tuple(swap)]) <= cost[x]+cost[y] <= 2*cost[x],
                                "intercambio", x, y, a, b)
                        changes += 1
            tests += 1
        # Todos los emparejamientos de aristas con par de grados común.
        for x, y in combinations(range(n), 2):
            if len({x, t[x], y, t[y]}) != 4 or levels[x] != levels[y] or levels[t[x]] != levels[t[y]]:
                continue
            for f in (1, 2, 4):
                law = defaultdict(Counter)
                for row in hands:
                    left = tuple(j for j in (x, y) if row[j] & 1)
                    right = tuple(j for j in (x, y) if row[t[j]] & f)
                    law[len(left), len(right)][left, right] += 1
                for (u, v), pat in law.items():
                    require(len(pat) == comb(2, u)*comb(2, v) and len(set(pat.values())) == 1,
                            "uniformidad condicional", a, b, x, y, u, v)
                    laws += 1
    require(laws > 0, "sin emparejamientos")
    return len(hands), tests, changes, laws


def sieve():
    """§§1, 5.1 y 8. Pares como multiconjunto de diferencias orientadas de sitios."""
    shifts = variants = scores = wraps = 0
    P = (7, 11, 13)
    for n in (169, 182, 193):
        require(n**368 < min(P)**1000 and max(P)**2 <= n, "corte", n)
        for res in product(*[(0, 1, p-1) for p in P]):
            rows = {p: set(range(a or p, n+1, p)) for p, a in zip(P, res)}
            d = Counter(i for row in rows.values() for i in row)
            g = {x: l-1 for x, l in d.items() if l > 1}
            w = F(sum(g.values()), n)
            s = sum(F(1, p) for p in P)
            r = Counter()
            for x, y in product(g, repeat=2):
                r[(y-x) % n] += g[x]*g[y]
            require(sum(r.values()) == n*n*w*w and
                    r[0]+n*w == sum(l*(l-1) for l in d.values()), "exceso", n, res)
            for p, q in combinations(P, 2):
                hist = Counter((y-x) % n for x in rows[p] for y in rows[q])
                err = [p*q*hist[h]-n for h in range(n)]
                require(max(map(abs, err)) <= 2*p*q and sum(z*z for z in err) <= 4*n*(p*q)**2,
                        "dos trozos", n, p, q, res)
            for p in P:
                hist = Counter((y-x) % n for x in rows[p] for y in rows[p])
                for h in range(1, n):
                    require(not hist[h] or h % p == 0 or (n-h) % p == 0, "divisor", n, h, p)
                    wraps += int(hist[h] and h % p != 0)
                    shifts += 1
                S = [l for l in P if l != p]
                a = sum(F(1, q) for q in S)
                meet = rows[S[0]] & rows[S[1]]
                norm = (len(meet)-2*a/s*sum(g.get(x, 0) for x in meet)+(a/s)**2*r[0])/n
                require(norm <= (2+3*a/s)**2/n+2*a/s*(w+a/7), "error de subfamilia", n, res)
                for h in range(-n//2+1, n//2+1):
                    moved = {(x-1+h) % n+1 for x in rows[p]}
                    whole = {y for y in meet if (y-h) % p == res[P.index(p)]}
                    delta = abs(len(meet & moved)-len(whole))
                    require(delta <= 2*(abs(h)*a/p+len(S)), "clase completa", n, res, p, h)
                    scores += 1
                variants += 1
    require(wraps > 0, "falta vuelta")
    return variants, shifts, wraps, scores


def lifts():
    """§1.1. Comprobar numeradores y denominadores con divisor común y divisores de n."""
    n = 841
    primes = (13, 17, 19, 23, 29)
    s = sum(F(1, p) for p in primes)
    s2 = s*s-sum(F(1, p*p) for p in primes)
    chunks = roots = noncoprime = 0
    for cls in ((0,)*5, (1,)*5, (2, 7, 11, 13, 15)):
        rows = list(zip(primes, cls))
        d = [sum(x % p == z for p, z in rows) for x in range(1, n+1)]
        w = F(sum(max(l-1, 0) for l in d), n)
        for a, c in ((-2, 4), (6, 9), (3, 6), (-4, 6), (-1, 1), (1, 1), (2, 3)):
            for b in (0, 1, n-1, 37):
                if a == c and not b:
                    continue
                bins = defaultdict(list)
                for x in range(1, n+1):
                    y = ((a*x+b)*pow(c, -1, n)-1) % n+1
                    bins[(c*y-a*x-b)//n].append((x, y))
                for k, sites in bins.items():
                    step = gcd(a, c)
                    require(all((y-x, v-u) == (c//step, a//step)
                                for (x, u), (y, v) in zip(sites, sites[1:])), "levantamiento", k)
                    center = [(p, z) for p, z in rows if ((a-c)*z+b+k*n) % p == 0]
                    t = sum((F(1, p) for p, _ in center), F(0))
                    hit = sum(d[x-1]*d[y-1] for x, y in sites)
                    require(abs(hit-len(sites)*(s2+t)) <= len(primes)**2, "trozo", a, c, k)
                    roots += sum((a-c)*x+b+k*n == 0 for x in range(1, n+1))
                    require(s*t <= 3*w+F(2*len(primes)**2, n)+s/min(primes), "centro", k)
                    chunks += 1
                    noncoprime += step > 1
    require(roots and noncoprime, "faltan casos límite")
    return chunks, roots, noncoprime


def boxes():
    # §2.1, L=5. Los pesos seno al cuadrado son proporcionales a (1,3,4,3,1).
    v, adj = (1, 3, 4, 3, 1), (1, 2, 2, 1)  # producto de amplitudes dividido por raíz de tres
    runs = 0
    for n in range(5, 23):
        dirs = (1, n//2, -1, 2)
        m = Counter()
        common = [Counter() for _ in dirs]
        for j in product(range(5), repeat=4):
            x = sum(h*i for h, i in zip(dirs, j)) % n
            weight = prod(v[i] for i in j)
            m[x] += weight
            for a, i in enumerate(j):
                if i < 4:
                    common[a][x] += weight//v[i]*adj[i]
        for h, cov in zip(dirs, common):
            require(2*sum(cov.values()) == sum(m.values()) and
                    all(3*z*z <= m[x]*m[(x+h) % n] for x, z in cov.items()),
                    "proyección de senos", n, h)
            runs += 1
    # §2.2, pendiente -2/3 y reflexión. Verificar la acción parcial después de juntar fibras.
    L, B = 4, 3**3
    width = L*B
    wave = [(i+1)*(width-i) for i in range(width)]
    small = (1, 2, 2, 1)
    merged = 0
    for n in (29, 35):
        den = pow(B, -1, n)
        generators = [(-2*pow(3, -1, n), 4), (-1, 7)]
        mass = Counter()
        joint = [Counter(), Counter()]
        for sign, k in product((-1, 1), range(L)):
            slope = sign*2**k*3**(L-1-k)
            for i, j in product(range(width), repeat=2):
                key = (slope*den % n, (4*i+7*j)*den % n)
                wt = small[k]*wave[i]*wave[j]
                mass[key] += wt**2
                for a, (r, t) in enumerate(generators):
                    l, u, v1 = (k+1, i+slope, j) if a == 0 else (k, i, j+slope)
                    if l < L and 0 <= u < width and 0 <= v1 < width:
                        new = (-sign*2**l*3**(L-1-l)*den % n, (4*u+7*v1)*den % n)
                        require(new == (key[0]*r % n, (key[0]*t+key[1]) % n),
                                "composición derecha", key, new)
                        joint[a][key] += wt*small[l]*wave[u]*wave[v1]
        for (r, t), data in zip(generators, joint):
            require(all(val**2 <= mass[x, y]*mass[x*r % n, (x*t+y) % n]
                        for (x, y), val in data.items()), "fibras afines", n, r)
            require(sum(data.values())*L*L >= (L*L-9)*sum(mass.values()),
                    "pérdida de solapamiento", n, r)
            merged += 2*L*width**2-len(mass)
    return runs, merged


def cycles():
    # §§3 y 5. Forma local en un camino finito y ciclos alternantes de dos tipos.
    paths = alt = mixed = 0
    for v in product(range(3), repeat=9):
        a, b, c, d = (sum(x*y for x, y in zip(v, v[j:])) for j in range(4))
        h = a+2*(b+c+d)
        # 20 por el margen de (10), sin raíces flotantes.
        x, y = 5*(h-a)-20*b, 5*a-h
        require((x >= 0 and (y >= 0 or x*x >= 5*y*y)) or
                (x < 0 and y > 0 and 5*y*y >= x*x), "camino", v)
        paths += 1
    for n in (6, 9, 12, 15, 18, 30):
        unit = (1, 0)
        def right(g, t):
            return g[0]*t[0] % n, (g[0]*t[1]+g[1]) % n
        invol = [g for g in product(range(n), repeat=2) if g != unit and right(g, g) == unit]
        for first, second in combinations(invol, 2):
            orbit = [unit]
            while True:
                out = right(orbit[-1], first if len(orbit) % 2 else second)
                if out in orbit:
                    break
                orbit.append(out)
            require(out == unit and len(orbit) >= 4 and len(orbit) % 2 == 0, "alternancia", n)
            alt += 1
        t = (1, n//3)
        back = right(t, t)
        for g in invol:
            chain = [unit, t, back, right(back, g), right(t, g), g]
            require(len(set(chain)) == 6 and
                    all(y in {right(x, z) for z in [g, t, back]}
                        for x, y in zip(chain, chain[1:]+[unit])), "ciclo mixto", n, g)
            mixed += 1
    return paths, alt, mixed


def phase():
    """§4. Método independiente para la malla, mediante su núcleo de covarianza."""
    L, p = 1649, 506
    lo, hi = F("0.30685281"), F("0.30685282")
    # log 2 = suma de 2^{-k}/k. Mayorante geométrico de la cola.
    smax = 1-sum(F(1, k*2**k) for k in range(1, 63))
    smin = smax-F(1, 63*2**62)
    require(lo < smin-F(2, 10**9) < smax < hi, "cortes")
    x = F(2236067977499789, 10**15)
    y = x+F(1, 10**15)
    require(x*x < 5 < y*y, "raíz")
    oldmin = (x-1)/4+(5-y)/(20*smax)
    oldmax = (y-1)/4+(5-x)/(20*smin)
    require(F("0.75938470") < oldmin <= oldmax < F("0.75938471"), "tope antiguo")
    require((4*smax-(4*smin-1)*(2-4*smax))/(16*smin**2) < F(7, 10), "orden cuatro")
    require(gcd(p, L) == 1 and 0 < lo-F(p, L) < hi-F(p, L) < F(2, 10**7), "deriva")
    t = F("0.75935")
    v = hi*(1-hi)
    r = t*lo*lo
    delta = hi-(t-(y-1)/4)*lo*lo*20/(5-x)
    cap = (L*hi/4-(L-1)*r)/(L-3)
    require(v < F("0.212695") and r > F("0.071499") and cap < F("0.005268")
            and delta < F("0.000024"), "cotas de retardos")
    upper = F("0.212695")-F("0.071499")+F("0.005268")+L*F("0.000024")/6+L**2*F(2, 10**7)**2/12
    require(upper < F("0.1531"), "V por arriba", upper)
    # K(j) resulta de sumar el producto de dos progresiones aritméticas en los dos trozos.
    def kernel(j):
        gap = (p*j) % L
        return F(L*L-1-6*gap*(L-gap), 3*L*L)
    wave = [2*((-p*j) % L)-L+1 for j in range(L)]
    prefix = list(accumulate(wave, initial=0))
    require(prefix[-1] == 0 and max(prefix)-min(prefix) == 7448 < 5*L, "rango de fases")
    for j in range(L):
        require(sum(b*wave[(i+j) % L] for i, b in enumerate(wave)) == L**3*kernel(j),
                "núcleo", j)
    values = []
    for d, top in enumerate(("0.334", "0.484", "0.352"), 1):
        # Contar pares ordenados de posiciones de separación j en todos los bloques truncados.
        val = sum((L-abs(j))*(d-abs(j))*kernel(j) for j in range(1-d, d))/L
        require(val < F(top), "B", d, val)
        values.append(str(val))
    var = (F("0.484")*F("0.212695")/2-F("0.150")*F("0.071499")+50*F("0.000024"))/L
    var += 25*F(2, 10**7)**2
    require(var < F("0.00002544"), "esperanza de Z²", var)
    a = F(3, 25)
    margin = F(L*L-1, 6*L*L)-a/L-a*a/5-F("0.153626")
    require(margin > 0 and margin**2 > 4*F("0.00002544"), "V por abajo", margin)
    return values


def design():
    """§§7.1 y 7.3. Materializar las filas desde sus parámetros libres y permutar sus soportes."""
    q, m = 5, 4
    n, modulus = q**7, q**3
    labels = list(product(range(1, m+1), range(q), range(q)))
    sites = [[] for _ in range(n)]
    for label in labels:
        t, a, b = label
        for v, w, r, z in product(range(q), repeat=4):
            h = (b*pow(t, -1, q)-t*r) % q
            u = (a-t*v-t*t*w) % q
            y = (a*r-b*w-t*z) % q
            x = 0
            for digit in (u, v, h, w, r, y, z):
                x = q*x+digit
            sites[x].append(label)
    free, single = [], defaultdict(list)
    for x, row in enumerate(sites):
        if not row:
            free.append(x)
        elif len(row) == 1:
            single[row[0]].append(x)
    paid = 0
    for e, f in combinations(labels, 2):
        if e[0] == f[0]:
            for _ in range(q):
                require(free and single[e] and single[f], "sin plazas", e, f)
                sites[free.pop()] = [e, f]
                sites[single[e].pop()] = []
                sites[single[f].pop()] = []
                paid += 1
    target = Counter(map(len, sites))
    require(target[m] == n//(q*q) and target[2] == paid == m*comb(q*q, 2)*q, "cuotas", target)
    # Un perfil cercano, con errores de ambos signos. Ajustar usando solo los tamaños por grado.
    degree = [len(sites[(3*x+4) % n]) for x in range(n)]
    for l, new, size in ((m, 1, 3), (2, 0, 7), (0, m, 2)):
        for x in [j for j, k in enumerate(degree) if k == l][:size]:
            degree[x] = new
    before = degree[:]
    excess = Counter(degree)-target
    deficit = list((target-Counter(degree)).elements())
    edits = len(deficit)
    for x, k in enumerate(degree):
        if excess[k] > 0:
            degree[x] = deficit.pop()
            excess[k] -= 1
    require(Counter(degree) == target and sum(a != b for a, b in zip(before, degree)) == edits > 0,
            "ajuste de cuotas", edits)
    for a, b in ((1, 1), (1, 5), (1, 27), (2, 9), (-1, 3)):
        for lower in (0, 1):
            def dot(tab):
                f = [max(0, i-lower) for i in tab]
                return sum(z*f[(a*x+b) % n] for x, z in enumerate(f))
            require(abs(dot(before)-dot(degree)) <= 2*m*m*edits, "daño en el ajuste", a, b)
    bags = defaultdict(list)
    for row in sites:
        bags[len(row)].append(row)
    active, pairs, triples = Counter(), Counter(), Counter()
    for l in degree:
        row = bags[l].pop()
        active.update((e, l) for e in row)
        pairs.update(combinations(row, 2))
        triples.update(combinations(row, 3))
    for e in labels:
        require(all(active[e, l]*len(labels) == l*target[l] for l in target)
                and sum(active[e, l] for l in target) == n//modulus, "fila", e)
    require(len(pairs) == comb(len(labels), 2) and set(pairs.values()) == {n//modulus**2}
            and len(triples) == target[m]*comb(m, 3) and set(triples.values()) == {1}, "incidencia")
    return paid, len(pairs), len(triples), edits


def compensation():
    """§7.2. Enumeración de las decisiones que afectan a dos sitios antes de ajustar las cuotas."""
    n, k, m, steps = 17, 3, 5, (1, 4)
    base = 10000
    nu, beta = F(1, 15), F(2, 5)
    b = F(base-1, base)**(k*len(steps))
    mu = 2*nu+(1-nu)*beta
    s, w = (1-b)*m+b*mu, (1-b)*(m-1)+b*nu
    tests = total = 0
    for h in range(1, n):
        choices = []
        for step in steps:
            for x in range(n):
                block = {(x+j*step) % n for j in range(k)}
                code = int(0 in block)+2*int(h in block)
                if code:
                    choices.append(code)
        counts = Counter()
        for flags in product((0, 1), repeat=len(choices)):
            z = 0
            for flag, code in zip(flags, choices):
                z |= flag*code
            counts[z] += (base-1)**(len(flags)-sum(flags))
            total += 1
        law = [F(counts[t], base**len(choices)) for t in range(4)]
        omega = law[3]-(1-b)**2
        shared = sum(k-i for i in range(1, k) for step in steps if h in (i*step % n, -i*step % n))
        require(omega == b*b*(F(base, base-1)**shared-1), "bloque", h)
        both = beta**2-(m-mu)**2*omega/((1-nu)**2*law[0])
        mark = [1-2*beta+both, beta-both, beta-both, both]
        require(min(mark) >= 0 and sum(mark) == 1, "marcas", h)
        dd = gg = F(0)
        for mask, j, c in product(range(4), repeat=3):
            probability = law[mask]*mark[c]*nu**j.bit_count()*(1-nu)**(2-j.bit_count())
            degrees = [m if mask & bit else 2 if j & bit else int(bool(c & bit)) for bit in (1, 2)]
            dd += probability*prod(degrees)
            gg += probability*prod(max(l-1, 0) for l in degrees)
        require(dd == s*s and gg == w*w+(m-1-nu)**2*omega, "compensación", h)
        tests += bool(omega)
    # Momento gaussiano por partes frente al recuento no ordenado de emparejamientos.
    normal = prod(range(1, 32, 2))
    require(normal == factorial(32)//(2**16*factorial(16)) > 1, "momento 32")
    return total, tests, normal


def energy():
    """Nota separada. Recuento de cuádruplas por ambas diferencias en el ciclo de nueve sitios."""
    n, size = 9, 3
    rows = list(combinations(range(n), size))
    def diff(a, b):
        count = Counter((x-y) % n for x in a for y in b)
        return tuple(count[h]-1 for h in range(n))
    def norm(v):
        return sum(x*x for x in v)
    total = diag = 0
    sums = [0]*n
    bound = F(0)
    for i, row in enumerate(rows):
        v = diff(row, row)
        bound = max(bound, F(norm(v[1:]), n-1))
        diag += norm(v)
        total += norm(v)+2*sum(norm(diff(row, t)) for t in rows[:i])
        sums = [x+y for x, y in zip(sums, v)]
        r = i+1
        require(norm(sums) == total and (n-1)*total >= n*(r*(size-1))**2,
                "cuádruplas", r, total)
        if i:
            require(F(total-diag, n*r*(r-1)) >= F((size-1)**2, n-1)-bound/(r-1),
                    "media entre etiquetas", r)
    require(norm(diff((0, 3, 6), (0, 1, 2))) == 0, "dos etiquetas exactas")
    return len(rows), total, diag


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    results = sampling(len(sys.argv) > 1)
    print("CONTROL_OK permutaciones", results, "filas", sieve(), "afines", lifts(),
          "cajas", boxes(), "ciclos", cycles(), "B", phase(),
          "incidencias", design(), "bloques", compensation(), "nota", energy())


if __name__ == "__main__":
    main()
