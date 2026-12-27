"""B-281. Comprobaciones finitas de transportes, recortes y leyes de residuos."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import ceil, comb, factorial, floor, gcd, isqrt, lcm, prod
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % d != 0 for d in range(2, isqrt(p) + 1))


def first_hit(n, row, p, residue):
    hits = [x for x in row if x % p == residue % p]
    require(len(hits) <= 1 and all(1 <= x <= n for x in hits),
            "la terna debe identificar un único sitio", n, p, residue, hits)
    return hits[0] if hits else None


def resonance(mutate):
    q, r = 101, 103
    m = q * r
    n = 8*m + 1
    row = list(range(1, n+1, m))
    helpers = [p for p in range(107, 500) if prime(p)][:48]
    require(len(helpers) == 48 and q**3 > 2*n, "tamaño de la prueba", n)
    chosen = {p: row[i//6] for i, p in enumerate(helpers)}
    totals = []
    for shift in (m, -m, 1, -1, 2*m+7, 0):
        shared = 0
        for p, centre in chosen.items():
            x = first_hit(n, row, p, centre)
            y = first_hit(n, row, p, centre+shift)
            require(x == centre, "centro perdido", p, centre)
            if y is None:
                continue
            shared += 1
            require((y-x) % m == 0 and (y-x-shift) % p == 0, "paso", x, y, shift)
            if shift == m:
                require(y == x+m, "traslado de la fila", p, x, y)
        if shift % m != 0 or mutate:
            require(shared <= 4*len(row), "omitir la excepción qr|t",
                    "M", m, "t", shift, "comunes", shared, "tope", 4*len(row))
        totals.append(shared)
    require(totals[0] == 48 and totals[1] == 42 and totals[-1] == 48,
            "bordes", totals)

    # La fila abstracta conserva la longitud y la unicidad por ayudante.
    # Al perder el paso, el traslado +1 retiene todos los ayudantes.
    abstract = list(range(1, 10))
    abstract_hits = 0
    for i, p in enumerate(helpers):
        x0 = 1+2*(i//12)
        x = first_hit(n, abstract, p, x0)
        y = first_hit(n, abstract, p, x0+1)
        if x is not None and y is not None:
            abstract_hits += 1
    require(len(abstract) == len(row) and abstract_hits == 48 > 4*len(row),
            "discriminante del paso de la fila", abstract_hits)
    return totals, abstract_hits


def old_and_new():
    n = 10000
    left, middle, right = (23, 29, 31, 37), (41, 43), (47, 53)
    primes = left+middle+right
    require(all(prime(p) for p in primes) and min(primes)**3 > n, "familias pequeñas")
    totals = [0]*8
    for mode in range(4):
        residues = {p: (0, 1, int(p in left)*137,
                        (7*p+19)**3//11)[mode] % p for p in primes}
        sites = {x: [p for p in primes if x % p == residues[p]]
                 for x in range(1, n+1)}
        degrees = [len(v) for v in sites.values()]
        loss = sum(max(0, d-1) for d in degrees)
        for cut in (2, 3, 4, len(primes)):
            d2 = sum(d*(d-1) for d in degrees if d <= cut)
            d3 = sum(d*(d-1)*(d-2) for d in degrees if d <= cut)
            require(d2*d2 <= loss*(d3+2*d2), "Cauchy", mode, cut, d2, d3)
            totals[0] += 1
        require(sum(d*(d-1) for d in degrees) ==
                2*sum(sum(p in group and q in group for group in sites.values())
                      for p, q in combinations(primes, 2)), "pares", mode)
        products = {}
        for q, r in product(middle, right):
            m = q*r
            row = [x for x, group in sites.items() if q in group and r in group]
            require(abs(len(row)*m-n) < m and all(y-x == m for x, y in zip(row, row[1:])),
                    "fila", q, r, row)
            products[m] = row
        old = {}
        for m, row in products.items():
            for p in left:
                x = first_hit(n, row, p, residues[p])
                if x is not None and len(sites[x]) <= 3:
                    old[m, p] = x
        row_hits = 0
        for t in range(1, n+1):
            exceptions = [m for m in products if t % m == 0]
            require(len(exceptions) <= 1, "dos productos", t, exceptions)
            row_hits += len(exceptions)
        require(row_hits == sum(n//m for m in products), "ley exacta de filas", row_hits)
        totals[1] += row_hits
        for m, row in products.items():
            last = [y for y in row if 4*y >= 3*n]
            # Cada entrada es la suma bruta antes de dividir por n/M.
            g = [0]*(n+1)
            new = [0]*(n+1)
            for y in last:
                base = sum(p in sites[y] for p in middle+right)
                at_t = {}
                for p in left:
                    for t in range((y-residues[p]-1) % p + 1, n+1, p):
                        at_t.setdefault(t, []).append(p)
                for t, arrivals in at_t.items():
                    g[t] += len(arrivals)
                    if base+len(arrivals) <= 3:
                        new[t] += sum((m, p) not in old for p in arrivals)
            for t in range(1, n+1, 97):
                count = kept = 0
                for p in left:
                    y = first_hit(n, last, p, residues[p]+t)
                    if y is None:
                        continue
                    count += 1
                    total = sum((y-residues[a]-(t if a in left else 0)) % a == 0
                                for a in primes)
                    if (m, p) not in old and total <= 3:
                        kept += 1
                require((count, kept) == (g[t], new[t]), "clases nuevas", m, t)
                totals[2] += 1
            main = F(n, 4*m)*sum(F(1, p) for p in left)
            diff2 = sum((a-b)**2 for a, b in zip(g, new))
            diff1 = sum(g)-sum(new)
            size = sum(a*a for a in g)-2*main*sum(g)+n*main*main
            require(all(0 <= b <= a for a, b in zip(g, new)) and
                    (diff2 <= main*diff1 or (diff2-main*diff1)**2 <= diff2*size),
                    "desigualdad final de (19)", m, mode)
            totals[3] += sum(g)
            totals[4] += sum(new)
            totals[5] += diff2
        for shift in (1, 5, 23, 29, 207, 997, 2001, n):
            differences = set()
            count = 0
            for (m, p), x in old.items():
                t = (shift+p*p//11) % p
                if t == 0:
                    continue
                y = first_hit(n, products[m], p, residues[p]+t)
                if y is not None:
                    require(y != x and (y-x) % m == 0, "cambio por primo", x, y)
                    differences.add((p, y-x))
                    count += 1
            require(len(differences) == count <= sum(F(2*n, p)+1 for p in left),
                    "inyección de (6)", mode, shift)
            totals[6] += count
        totals[7] += len(old)
    require(totals[3] > totals[4] > 0 and totals[5] > 0 and totals[6] > 0,
            "cobertura de los recortes", totals)
    return totals


def rational_shifts():
    n = 10**9
    bands = []
    for a in (184, 185, 186):
        low, high = n**a, n**(a+1)
        bands.append([p for p in range(2, 2501) if low < p**500 <= high and prime(p)])
    left, middle, right = bands
    require(n**187 < 2500**500 and list(map(len, bands)) == [13, 9, 13],
            "franjas exactas", bands)
    # 184/500 > 1/e por la suma de los primeros siete términos de la serie.
    e_lower = sum(F(1, factorial(j)) for j in range(7))
    require(184*e_lower > 500 and 8*187 < 3*500, "extremos de las franjas")
    rows = [q*r for q, r in product(middle, right)]
    radius = 10
    common = lcm(*range(1, radius+1))
    centre = n//48//common*common
    require((2*centre)**7 <= n**6 <= (3*centre)**7, "centro en la escala 6/7")
    lifts = {(i-l)*centre//l: (i, l) for i in range(1, radius+1)
             for l in range(1, radius+1) if l <= 2*i and i <= 2*l and
             i != l and gcd(i, l) == 1}
    require(all(t*l == (i-l)*centre for t, (i, l) in lifts.items()),
            "integridad de las dilataciones")
    inverses = {(m, p): pow(m, -1, p) for m in rows for p in left}
    old = {}
    for (m, p), inv in inverses.items():
        x = m*((centre*inv-1) % p + 1)
        if x <= n and x != centre:
            old[m, p] = x
    # Todos los sitios se calculan sin recorrer mil millones de enteros.
    shifts = set(lifts) | {1, -1, 17, -23, rows[0], -rows[-1], left[0], -left[-1]}
    survivors = {}
    mass = []
    for t in shifts:
        surv = {}
        transported = 0
        for (m, p), x in old.items():
            y = m*(((centre+t)*inverses[m, p]-1) % p + 1)
            if y <= n and y != centre+t:
                j = (y-x)//m
                require((j*m-t) % p == 0 and abs(j)*m < n, "diferencia", m, p, t)
                surv[m, p] = j
            if t not in lifts:
                continue
            i, l = lifts[t]
            h = max(i, l)
            if x % l or not (n*l <= 4*h*x <= 2*n*l):
                continue
            require((m, p) in surv and l*y == i*x and (x//l) % m == 0,
                    "dilatación", i, l, m, p, x, y)
            for z, c in ((x, centre), (y, centre+t)):
                degree = sum((z-c) % p0 == 0 for p0 in left)
                degree += sum(z % p0 == 0 for p0 in middle+right)
                require(3 <= degree <= 4, "grado de la dilatación", z, c, degree)
            transported += 1
        survivors[t] = surv
        if t in lifts:
            mass.append(transported)
    categories = [0, 0, 0]
    for t, u in combinations_with_replacement(sorted(shifts), 2):
        common_terms = survivors[t].keys() & survivors[u].keys()
        g = gcd(t, u)
        height = max(abs(t), abs(u))//g
        zeros = {}
        other = set()
        for m, p in common_terms:
            j = survivors[t][m, p]
            k = survivors[u][m, p]
            delta = j*u-k*t
            require(delta % p == 0, "determinante", p, j, k, t, u)
            if (t*u) % p == 0:
                categories[0] += 1
            elif delta == 0:
                require(j % (t//g) == 0, "cociente entero", j, t, g)
                z = m*(j//(t//g))
                require(0 < abs(z)*height < n and (z-g) % p == 0,
                        "dirección racional", z, m, p, t, u)
                if z in zeros:
                    require(zeros[z] == m, "producto ambiguo", z, m)
                zeros[z] = m
                categories[1] += 1
            else:
                require(j % p and (t*pow(j, -1, p)-m) % p == 0,
                        "residuo determinado", t, j, m, p)
                other.add((j, k, p, m))
                categories[2] += 1
        require(len(other) <= len(common_terms), "recuento de pares de índices")
    require(min(categories) > 0 and max(mass) > 0, "casos del determinante", categories)
    return len(old), len(lifts), sum(mass), sum(x > 0 for x in mass), categories


def trace():
    indices = list(range(-5, 0))+list(range(1, 6))
    k = len(indices)
    kernel = {(x, y): F(gcd(x, y), max(abs(x), abs(y)))
              for x, y in product(indices, repeat=2)}
    square = {(x, y): sum(kernel[x, a]*kernel[a, y] for a in indices)
              for x, y in product(indices, repeat=2)}
    tr4 = sum(v*v for v in square.values())
    walk_sum = F(0)
    seen = set()
    for path in product(indices, repeat=4):
        pairs = tuple(zip(path, path[1:]+path[:1]))
        quotients = tuple(F(x, y) for x, y in pairs)
        witness = (path[0], quotients)
        require(witness not in seen, "paseo ambiguo", path, quotients)
        seen.add(witness)
        value = prod(kernel[x, y] for x, y in pairs)
        num = prod(abs(v.numerator) for v in quotients)
        den = prod(v.denominator for v in quotients)
        require(num == den <= k**4 and num*value <= 1, "peso del paseo", path)
        walk_sum += value
    require(tr4 == walk_sum, "traza de cuarto orden", tr4, walk_sum)
    for r in range(1, 8):
        for e in range(19):
            require(comb(e+r-1, e)**2 <= comb(e+r*r-1, e), "márgenes", r, e)
    return len(seen), tr4.numerator, tr4.denominator


def mobius(m):
    count = 0
    for p in range(2, m+1):
        if m % p == 0 and prime(p):
            if m % (p*p) == 0:
                return 0
            count += 1
    return (-1)**count


def phi(m):
    return sum(gcd(i, m) == 1 for i in range(1, m+1))


def sieve():
    tested = 0
    for z in range(1, 16):
        ids = range(1, z+1)
        hz = sum(F(mobius(a)**2, phi(a)) for a in ids)
        yy = {a: F(mobius(a), phi(a))/hz for a in ids}
        lam = {d: d*sum(mobius(a//d)*yy[a] for a in ids if a % d == 0)
               for d in ids}
        require(lam[1] == 1 and all(abs(lam[d]) <= d for d in ids), "pesos", z)
        require(all(sum(lam[d]/d for d in ids if d % a == 0) == yy[a] for a in ids),
                "inversión", z)
        cost = sum(lam[d]*lam[e]/lcm(d, e) for d, e in product(ids, repeat=2))
        require(cost*hz == 1, "cuadrado de la criba", z)
        for mod in (23, 23*29):
            x = 13037
            for residue in (0, 1, mod-1):
                smooth_free = 0
                majorant = F(0)
                for m in range(x+(residue-x) % mod, 2*x, mod):
                    unsifted = all(m % d for d in range(2, z+1))
                    smooth_free += int(unsifted)
                    value = sum(lam[d] for d in ids if m % d == 0)
                    require(value*value >= int(unsifted), "mayorante", m, z)
                    majorant += value*value
                require(smooth_free <= majorant and
                        abs(majorant-F(x, mod)*cost) <= sum(map(abs, lam.values()))**2,
                        "error agregado de criba", mod, z, residue)
                tested += 1
    return tested


def log_interval(value):
    """Serie del logaritmo con argumento en [1,2] y resto geométrico."""
    require(value > 0, "dominio del logaritmo", value)
    if value < 1:
        lo, hi = log_interval(1/value)
        return -hi, -lo
    if value > 2:
        e = 0
        while value > 2:
            value /= 2
            e += 1
        lo, hi = log_interval(value)
        lo2, hi2 = log_interval(F(2))
        return lo+e*lo2, hi+e*hi2
    t = (value-1)/(value+1)
    j = 12
    lo = 2*sum(t**(2*i+1)/(2*i+1) for i in range(j))
    hi = lo+2*t**(2*j+1)/((2*j+1)*(1-t*t))
    return lo, hi


def entropy_interval(weights, background):
    require(sum(weights) == sum(background) == 1 and len(weights) == len(background),
            "leyes de la entropía")
    lo = hi = F(0)
    for x, y in zip(weights, background):
        if x > 0:
            low, high = log_interval(x/y)
            unit = 10**16
            lo += F(floor(x*low*unit), unit)
            hi += F(ceil(x*high*unit), unit)
    require(hi-lo < F(1, 10**10), "precisión del logaritmo")
    return lo, hi


def distribution():
    left = (11, 13, 17)
    rows = (19*29, 19*31, 23*29, 23*31)
    n = 1330
    mass = sum(F(1, m) for m in rows)
    law = {m: F(1, m)/mass for m in rows}
    rho = F(1, 24)
    tested = pairs = entropy_checks = grouped = 0
    peak = F(0)
    for mode in (0, 1):
        w = {}
        theta = {}
        for p, m in product(left, rows):
            sites = list(range(m, n+1, m))
            require(sites and len(sites) < p and gcd(p, m) == 1, "soporte", p, m)
            scale = F(int(p != 13)) if mode == 0 else F(11*len(sites), 2*p)
            theta[p, m] = rho*scale
            require(0 <= theta[p, m] <= rho, "probabilidad de transporte")
            for i in range(p):
                w[p, m, i] = F(sum(y % p == i for y in sites), len(sites))
            require(sum(w[p, m, i] for i in range(p)) == 1, "ley W", p, m)
        probs = {}
        bg = {}
        excess = {}
        for p in left:
            mean = sum(law[m]*theta[p, m] for m in rows)
            for i in range(p):
                bar = sum(law[m]*theta[p, m]*w[p, m, i] for m in rows)
                bg[p, i] = (F(1, p)-bar)/(1-mean)
                require(F(1, 2*p) <= bg[p, i] <= F(2, p), "ley de fondo", p, i)
                for m in rows:
                    excess[p, m, i] = theta[p, m]*(w[p, m, i]-bg[p, i])
                    probs[m, p, i] = bg[p, i]+excess[p, m, i]
                    require(probs[m, p, i] >= theta[p, m]*w[p, m, i],
                            "componente de transporte", p, m, i)
                require(sum(law[m]*probs[m, p, i] for m in rows) == F(1, p),
                        "marginal uniforme", p, i)
        for p, q in combinations(left, 2):
            for i, j in product(range(p), range(q)):
                joint = sum(law[m]*probs[m, p, i]*probs[m, q, j] for m in rows)
                cov = sum(law[m]*excess[p, m, i]*excess[q, m, j] for m in rows)
                cov -= (sum(law[m]*excess[p, m, i] for m in rows)
                        * sum(law[m]*excess[q, m, j] for m in rows))
                require(joint == F(1, p*q)+cov, "término lineal", p, q, i, j)
                peak = max(peak, abs(joint*p*q-1))
                pairs += 1
        bins = {}
        for m in rows:
            expected = F(1)
            lower = upper = budget = F(0)
            event = refer = F(1)
            for p in left:
                marginal = [probs[m, p, i] for i in range(p)]
                baseline = [bg[p, i] for i in range(p)]
                low, high = entropy_interval(marginal, baseline)
                lower += low
                upper += high
                budget += theta[p, m]*log_interval(F(2*p))[0]
                event *= sum(marginal[i] for i in range(p) if w[p, m, i] > 0)
                refer *= sum(baseline[i] for i in range(p) if w[p, m, i] > 0)
                require(sum(probs[m, p, i] for i in range(p)) == 1, "masa", p, m)
                chi = p*sum((probs[m, p, i]-F(1, p))**2 for i in range(p))
                expected *= 1+chi
            low2, high2 = entropy_interval([event, 1-event], [refer, 1-refer])
            require(0 < low2 <= high2 <= lower <= upper <= budget, "Jensen", mode, m)
            entropy_checks += 1
            actual = F(0)
            for labels in product(*(range(p) for p in left)):
                prob = prod(probs[m, p, i] for p, i in zip(left, labels))
                actual += prob*prob*prod(left)
                bins.setdefault(labels, []).append(prob)
                tested += 1
            require(actual == expected, "producto χ²", mode, m)
        by_pattern = {}
        for labels, probabilities in bins.items():
            ref = prod(bg[p, i] for p, i in zip(left, labels))
            index = (ref, tuple(probabilities))
            by_pattern[index] = by_pattern.get(index, 0)+1
        grouped += len(by_pattern)
        uniform = []
        background = []
        combined = []
        conditional = {m: [] for m in rows}
        for (ref, probabilities), multiplicity in by_pattern.items():
            uniform.append(F(multiplicity, prod(left)))
            background.append(multiplicity*ref)
            for m, prob in zip(rows, probabilities):
                conditional[m].append(multiplicity*prob)
            combined.append(sum(law[m]*conditional[m][-1] for m in rows))
        kl_uniform = entropy_interval(combined, uniform)
        kl_bg = entropy_interval(combined, background)
        kl_marginal = entropy_interval(uniform, background)
        require(kl_uniform[1] < kl_bg[0] and
                kl_bg[0] <= kl_uniform[1]+kl_marginal[1] and
                kl_bg[1] >= kl_uniform[0]+kl_marginal[0], "coste de marginales")
        for prior, total in ((uniform, kl_uniform), (background, kl_bg)):
            diff_lo = diff_hi = F(0)
            for m in rows:
                given = entropy_interval(conditional[m], prior)
                info = entropy_interval(conditional[m], combined)
                diff_lo += law[m]*(given[0]-info[1])
                diff_hi += law[m]*(given[1]-info[0])
            require(diff_lo <= total[1] and total[0] <= diff_hi, "cadena de entropías")
            entropy_checks += 1
    require(0 < peak < 1, "correlación de pares", peak)
    return tested, pairs, peak.numerator, peak.denominator, entropy_checks, grouped


def fresh_row():
    middle, right = (211, 223), (227, 229)
    left = [p for p in range(67, 210) if prime(p)][:24]
    chosen = 211*227
    n = 4*chosen
    require(min(left)**3 > n and len(left) == 24 and all(prime(p) for p in middle+right),
            "datos de la fila nueva")
    shifts = {p: (1+i % 4)*chosen for i, p in enumerate(left)}
    scores = {}
    counts = []
    for q, r in product(middle, right):
        m = q*r
        sites = list(range(m, n+1, m))
        require(all(y % p for y, p in product(sites, left)), "terna inicial", m)
        values = [sum((y-shifts[p]) % p == 0 for p in left) for y in sites]
        if m == chosen:
            require(values == [6]*4, "fila designada", values)
        scores[m] = F(m*sum(values), n)
        counts.append(sum(values))
    require(all(scores[m] < scores[chosen] for m in scores if m != chosen),
            "máximo posterior", scores)
    return counts


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "argumentos", sys.argv[1:])
    first = resonance(len(sys.argv) > 1)
    print("CONTROL_OK resonancia", first, "sitios", old_and_new(),
          "fracciones", rational_shifts(), "traza", trace(), "criba", sieve(),
          "leyes", distribution(), "fila", fresh_row())


if __name__ == "__main__":
    main()
