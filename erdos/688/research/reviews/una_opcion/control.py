"""Revisión de B-208. Aritmética entera o racional, sin leer el programa de autor."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, isqrt


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(lo, hi):
    return [p for p in range(max(2, lo + 1), hi + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def root_floor(m, k):
    lo, hi = 0, 1 << ((m.bit_length() + k - 1) // k)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**k <= m:
            lo = mid
        else:
            hi = mid
    require(lo**k <= m < (lo+1)**k, "piso", k, lo)
    return lo


def ratio_products():
    # Un producto de dos cocientes por diagonal de rectángulo.
    theta = {F(i, j) for i in (-2, -1, 1, 2) for j in (1, 2, 3)}
    square = {x*y for x in theta for y in theta}
    failures = []
    for q in (37, 73):
        def mod(a):
            return a.numerator * pow(a.denominator, -1, q) % q
        require(len(set(map(mod, theta))) == len(theta), "razón ambigua", q)
        pairs = [(x, y) for x, y in combinations(sorted(square), 2) if mod(x) == mod(y)]
        for x, y in pairs:
            diff = x.numerator*y.denominator - y.numerator*x.denominator
            require(0 < abs(diff) <= 72 and diff % q == 0, "producto", q, x, y)
        failures.append(len(pairs))
    require(failures[0] > 0 and failures[1] == 0, "margen del rectángulo", failures)
    # Alcance de las dos cotas elementales para p grande y pequeño.
    P = 10**22
    t = F(1, 10**5)
    require(4*20**6*4 < isqrt(P) and 18*t < F(1, 64), "absorción", P, t)
    require((1 + F(2, 19))**6 < 2 and F(16, 1)/(1-t) < 20, "colas", t)
    require(368*sum(F(1, factorial(i)) for i in range(9)) > 1000, "extremo inferior")
    require(F(499, 368) < 1 + F(1, 3) + F(1, 18), "masa total")
    return len(theta), len(square), failures


def displacements(step, length, q):
    positive = {x % q for x in range(step, length + 1, step)}
    return positive | {(-x) % q for x in positive}


def lower_blocks(n, q, A, bands):
    """Los sitios de un color se obtienen primero por las clases de primo individual."""
    R = root_floor(n**78 // q**77, 100)
    H, z = q*R, 0
    size = n // (2*H)
    require(size == 6 and q in primes(q-1, q), "bloques", q, R, size)
    classes = {p: 51 for p in A}
    sites = {}
    local = Counter()
    # Concentrar ternas en algunas mitades y dejar libres las demás.
    for d, (band, blocks) in enumerate(zip(bands, ((0, 3), (0, 1, 2, 3)))):
        require(len(band) == 3*len(blocks), "tamaño de subbanda", d, band)
        for t, p in enumerate(band):
            i = blocks[t//3]
            classes[p] = ((2*i+d)*H + q) % p
    for p in A:
        k = classes[p]*pow(q, -1, p) % p
        for x in range((k or p)*q, n+1, p*q):
            require(x % p == classes[p] and x % q == z, "sitio", p, x)
            sites.setdefault(x, set()).add(p)
    for x in sites:
        local[(x-1)//(2*H)] += 1
    require(sum(local[i] for i in range(size)) <= len(sites) and local[size] > 0,
            "resto sin bloques", local)
    rows, shifts, selected = {}, {}, {}
    for d, band in enumerate(bands):
        for e in combinations(sorted(band), 2):
            p, h = e
            m = p*h
            require(q*m > n, "longitud de fila", e)
            r = (classes[p]*h*pow(h, -1, p) + classes[h]*p*pow(p, -1, h)) % m
            row = range(r or m, n+1, m)
            shifts[e] = displacements(m, H, q)
            hit = [x for x in row if x % q == z]
            require(hit == sorted(x for x in sites if set(e) <= sites[x]), "origen", e)
            for i in range(size):
                rows[e, i] = {x % q for x in row if (x-1)//H == 2*i+d}
        for i in range(size):
            groups = [sorted(sites[x].intersection(band))
                      for x in sites if (x-1)//H == 2*i+d]
            total = sum(map(len, groups))
            require(abs(total - sum(F(R, p) for p in band)) <= len(band), "incidencias", i, d)
            grp = {e for g in groups for j in range(len(g)//3)
                   for e in combinations(g[3*j:3*j+3], 2)}
            require(len(grp) == 3*sum(len(g)//3 for g in groups)
                    and len(grp) >= total-3*local[i], "sobrante", d, i)
            selected[d, i] = grp
    matrix = {}
    excluded = kept = 0
    for i, j in product(range(size), repeat=2):
        good = set()
        for e, f in product(combinations(sorted(bands[0]), 2), combinations(sorted(bands[1]), 2)):
            common = rows[e, i] & rows[f, j]
            if shifts[e] & shifts[f]:
                excluded += int(z in common)
            else:
                require(len(common) <= 1, "color ambiguo", e, f, i, j)
                if z in common:
                    good.add((e, f))
        expected = {(e, f) for e, f in product(selected[0, i], selected[1, j])
                    if not shifts[e] & shifts[f]}
        require(expected <= good, "aristas de los grupos", i, j)
        matrix[i, j] = len(good)
        kept += len(expected)
    # En (2) el promedio vale uno exactamente si todos los N elegidos son cero.
    perfect = sum(all(not matrix[i, j] for i, j in enumerate(perm))
                  for perm in permutations(range(size)))
    require(0 < perfect < factorial(size) and any(matrix[i, i] for i in range(size)),
            "emparejamientos", matrix, perfect)
    require(excluded > 0 and kept > 0, "contraste de conflictos", excluded, kept)
    return R, size, len(sites), excluded, kept, perfect


def exhaustive():
    """Orden de los mínimos para las 899 palabras de dos hojas en Y=44."""
    Y, D, Q = 44, (29, 31), (11, 13)
    answers = {}
    for a in product(*map(range, D)):
        support = [set(range(z, Y, h)) for h, z in zip(D, a)]
        degree = [sum(t in s for s in support) for t in range(Y)]
        per_q = []
        for q in Q:
            allowed = not (displacements(D[0], Y, q) & displacements(D[1], Y, q))
            pairs = {t % q for s, u in permutations(support)
                     for t in s for v in u if t < Y//2 <= v and t % q == v % q and allowed}
            require(0 < Y <= 4*q and q*min(D) > Y, "mínimo de índices", q)
            costs = []
            for z in range(q):
                full = list(range(z, Y, q))
                # Aquí basta un índice por mitad y no puede haber cupo dos.
                pos = [max((degree[t] for t in full if (t < Y//2) == first), default=0)
                       for first in (True, False)]
                k = int(z in pairs)
                require(k == min(pos) and k <= 1, "testigo del cupo", a, q, z, k, pos)
                gamma = sum(F(q, Y*(1+degree[t])) for t in full)
                costs.append(gamma)
                for K in (F(1), F(3, 2), F(2), F(3)):
                    low = sum(degree[t] < K for t in full)
                    ceiling = -(-K.numerator // K.denominator)
                    require(low*q <= ceiling*Y*gamma, "redondeo de K", K, a, q, z)
            per_q.append((F(1, q*(1+bool(pairs))), min(costs)/q))
        answers[a] = per_q
    out = []
    for d in range(2):
        together = min(sum(col[d] for col in row) for row in answers.values())
        private = sum(min(row[i][d] for row in answers.values()) for i in range(len(Q)))
        require(private < together, "confusión de mínimos", d, private, together)
        out.append((str(together), str(private)))
    return len(answers), out


def balance_blocks():
    """Compara cada bloque con el intervalo de partida sin usar un error asintótico."""
    n, Y = 1998, 44
    A, P, Q, D = (3, 5), (7, 17), (11, 13), (29, 31)
    T = P+Q+D
    def mass(family):
        return sum(F(1, p) for p in family)
    r = mass(T)/mass(A)
    alpha, beta = mass(Q)/mass(Q+D), mass(P)/mass(Q+D)
    G = mass(Q)*mass(D)/mass(Q+D)
    def cost(x, y):
        return 1+(x-alpha*(x+y))**2/(x+y) if x+y else 0
    blocks = tails = 0
    for seed in product(*map(range, A)):
        b = dict(zip(A, seed))
        low = [t for t in range(1, n+1) if any(t % p == b[p] for p in A)]
        minimum = 0
        for q in T:
            hits = Counter(t % q for t in low)
            w, z = min((hits[z], z) for z in range(q))
            minimum += w
            b[q] = z
        def degree(family, t):
            return sum(t % h == b[h] for h in family)
        hist = Counter(tuple(degree(c, t) for c in (A, P, Q, D)) for t in range(1, n+1))
        W = f2 = g2 = total = crossed = 0
        for (u, a, x, y), w in hist.items():
            d, v = u+a+x+y, x+y
            W += w*max(0, d-1)
            crossed += w*(a+v)*(u > 0)
            f, g = x-alpha*v, a-beta*v
            if d >= 2:
                f2 += w*f*f
                g2 += w*g*g
            total += w*a*cost(x, y)
        require(crossed == minimum and W <= max(1, 1/r**2) *
                (2*(1+r)*minimum+(len(T)+r*len(A))**2), "pérdida", seed)
        require(f2 <= 2*W+len(Q+D)**2 and g2 <= max(1, beta)**2*(2*W+len(T)**2),
                "momentos recortados", seed)
        require(total <= W+(beta+F(1, 2))*f2+g2/2, "pago del equilibrio", seed)
        part = 0
        for p in P:
            bp = b[p] or p
            for j in range(n//(p*Y)):
                a = {h: ((b[h]-bp)*pow(p, -1, h)-j*Y) % h for h in Q+D}
                score = penalty = 0
                for t in range(Y):
                    i = bp+p*(t+j*Y)
                    x = sum(t % h == a[h] for h in Q)
                    y = sum(t % h == a[h] for h in D)
                    require(1 <= i <= n and x == degree(Q, i) and y == degree(D, i),
                            "traslado", seed, p, j, t)
                    part += cost(x, y)
                    if x+y:
                        weighted = F(x*y, x+y)
                        score += max(0, weighted-1)
                        penalty += min(1, weighted)+(x-alpha*(x+y))**2/(x+y)
                require(abs(Y*G-score-penalty) <= len(Q+D), "puntuación", p, j, seed)
                blocks += 1
        require(part <= total, "suma de bloques", seed, part, total)
        tails += int(part < total)
    require(tails > 0, "resto nunca utilizado", blocks)
    return blocks, tails


def grid_balance():
    """Dos perfiles abstractos con idénticas longitudes de filas, hasta permutación."""
    r = 43
    gaps = (8, 7, 6, 6, 6, 5, 5)
    results = []
    for islands in (((8, 8),), ((2, 6), (6, 2))):
        loads, rows, visited = {}, Counter(), set()
        for grid, (blue, red) in enumerate(islands):
            for slope in range(blue+red):
                colour = int(slope >= blue)
                for base in range(r):
                    start = 0
                    for length in gaps:
                        line = [(grid, i, (base+slope*i) % r) for i in range(start, start+length)]
                        start += length
                        rows[colour, length] += 1
                        for t in line:
                            loads.setdefault(t, [0, 0])[colour] += 1
                        for pair in combinations(line, 2):
                            require(pair not in visited, "dos cruces por pareja", pair)
                            visited.add(pair)
                    require(start == r, "longitud de línea", start)
        require(min(min(v) for v in loads.values()) >= 2, "hueco en una isla")
        energy = sum(F((x-y)**2, x+y) for x, y in loads.values())
        score = sum(max(0, F(x*y, x+y)-1) for x, y in loads.values())
        incidences = sum(sum(pair) for pair in loads.values())
        require(4*(score+len(loads))+energy == incidences, "déficit en las rejillas", score)
        results.append((rows, energy))
    require(results[0][0] == results[1][0] and results[0][1] == 0 < results[1][1],
            "discriminación del equilibrio", results)
    return sum(results[0][0].values()), int(results[1][1])


def cap(n, D, Q, mutate):
    """Miniatura en las bandas verdaderas. Al mutar, se acumulan las cuotas por mitad."""
    Y = isqrt(n)
    special = {}
    reserve = iter(D)
    for q in Q:
        t = -(-(Y//2)//q)*q
        r = -(-Y//(4*q))
        for _ in range(r):
            h = next(reserve)
            require(Y//2 <= t < h < Y, "punto reservado", q, h, t)
            special[h] = t
    classes = {h: special.get(h, 0) for h in D}
    labels = {}
    for h, z in classes.items():
        for t in range(z, Y, h):
            labels.setdefault(t, set()).add(h)
    first = {t for t in labels if t < Y//2}
    require(first == {0}, "primera mitad", first)
    totals = []
    for q in Q:
        shifts = {h: displacements(h, Y, q) for h in D}
        groups = [[labels[t] for t in range(0, Y, q)
                   if t in labels and (t < Y//2) == first_side] for first_side in (True, False)]
        left, right = [set().union(*side) for side in groups]
        require(not left & right, "hoja repetida", q)
        raw = sum(not shifts[h] & shifts[g] for h in left for g in right)
        require(raw*q*q > Y*Y and 2*raw >= len(left)*len(right), "aristas", q, raw)
        required = -(-Y//(4*q))
        # Para todos los colores la primera mitad tiene a lo sumo un sitio ocupado.
        require(required > len(first), "sitios ocupados", q, required)
        if mutate:
            capacity = min(len(left), len(right))//required
        else:
            levels = [sorted(map(len, side), reverse=True) for side in groups]
            capacity = min(row[required-1] if len(row) >= required else 0 for row in levels)
        require(capacity == 0, "cupo por sitio", q, "sitios", len(first),
                "exigidos", required, "cupo declarado", capacity)
        totals.append(raw)
    return Y, len(D), len(Q), len(special), min(totals), max(totals)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    n = 10**10
    lo, cut, mid, top, tail, dh, end = [
        root_floor(n**t, 2000) for t in (736, 778, 779, 780, 940, 980, 998)]
    D = primes(dh, end)
    Q = primes(top, tail)[:24]
    capacity = cap(n, D, Q, args.self_test)
    band1, band2 = primes(cut, mid), primes(mid, top)
    # Forzar que un par de pasos en conflicto tenga ambos testigos.
    band2.sort(key=lambda h: h not in (7873, 7883))
    q = 50741
    require(top < q <= end, "banda superior", q)
    blocks = lower_blocks(n, q, primes(lo, top), (band1, band2))
    print("CONTROL_OK", "productos", ratio_products(), "bloques", blocks,
          "mínimos", exhaustive(), "cupos", capacity, "traslados", balance_blocks(),
          "rejillas", grid_balance())


if __name__ == "__main__":
    main()
