"""B-195. Aritmética exacta de las muestras y del telescopado en progresiones."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod

ETA = F(1, 100)
ZERO = F(0)
ONE = F(1)


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def geometric(omega, d):
    return (1 - (1 - omega)**d) / omega


def correction(d, parameters):
    return max(0, d - 1) * (1 - prod(1 - t*d for t in parameters)**2)


def coefficients(parameters):
    # Diferencias finitas. El coeficiente en (d)_j es la diferencia j entre j!.
    vals = [correction(d, parameters) for d in range(2*len(parameters)+2)]
    out = []
    while vals:
        out.append(vals[0] / factorial(len(out)))
        vals = [b-a for a, b in zip(vals, vals[1:])]
    require(out[:2] == [0, 0], "polinomio en 0 y 1", parameters, out)
    return out


def estimator_check(count, mutant):
    roots = ((F(1, 2),), (F(1, 5),), (ZERO,), (F(1, 13),),
             (F(1, 2), F(1, 7)), (F(1, 11), F(1, 3)),
             (F(1, 2), F(1, 4), F(1, 17)))
    for ts, omega in product(roots, (F(1, 10), F(1, 3), F(1, 32))):
        coeff = coefficients(ts)
        k = len(ts)
        if k == 1:
            t = ts[0]
            require(coeff[2:] == [2*t-2*t*t, -t*t], "coeficientes cúbicos", ts)
            if mutant:
                # Contraensayo sobre el estimador real. Suprimir el recuento 3.
                coeff[3] = ZERO
        r = 1 - omega
        for d in range(33):
            mean = second = ZERO
            for j in range(1, d+1):
                observed = 1/omega
                if j < len(coeff):
                    observed -= (1-ETA) * coeff[j] * factorial(j) * (r/omega)**j
                probability = comb(d, j) * omega**j * r**(d-j)
                mean += probability * observed
                second += probability * observed**2
                count["átomos"] += 1
            g = geometric(omega, d)
            require(mean >= int(d > 0), "media inferior al soporte",
                    "d", d, "t", ts, "omega", omega, "media", mean)
            require(mean >= ETA*g, "holgura de la media", d, ts, omega)
            require(mean == g - (1-ETA) * r**d * correction(d, ts),
                    "inversión", d, ts, omega, mean)
            require(second >= mean*mean, "segundo momento", d, ts)
            if k == 1:
                h = 1/omega + ts[0]**2 / omega**3
                require(second <= 1000*h*mean/ETA, "escala de (8)", d, ts)
            if d >= 1:
                require(1 + r**d*(d-1) <= g <= 1 + (d-1)*(1+r**d)/2,
                        "cuerda y suma geométrica", d, omega)
                gain = d - g + r**d*(d-1)
                require(gain >= F(d-1, 2), "recuperación a un grado", d, omega)
            count["inversiones"] += 1


def model_checks(count):
    for k in range(1, 6):
        prior = ONE
        for h in (16, 64, 256, 1024):
            degrees = [h**(j+1) for j in range(k+1)]
            mass = [1-F(k, h)] + [F(1, h)]*k
            coeff = [prod(F(t, t-d) for t in degrees if t != d) for d in degrees]
            for j in range(k+1):
                require(sum(c*d**j for c, d in zip(coeff, degrees)) == int(j == 0),
                        "Lagrange en cero", j, k, h)
            den = sum(c*c/v for c, v in zip(coeff, mass))
            # Valores del minimizador. Su interpolante tiene término constante 1.
            target = [c/(v*den) for c, v in zip(coeff, mass)]
            require(sum(c*x for c, x in zip(coeff, target)) == 1, "restricción")
            gain = 1 - sum(v*x*x for v, x in zip(mass, target))
            require(gain == 1-1/den and 0 < gain < prior, "varias escalas", k, h)
            prior = gain
            count["obstrucciones"] += 1
    for low, high in product(range(2, 20), range(2, 121)):
        if high < low:
            continue
        t = F(2, high+low)
        error = max((1-t*low)**2, (1-t*high)**2)
        require((error <= F(1, 2)) == (high**2-6*low*high+low**2 <= 0),
                "razón de extremos", low, high)
        count["razones"] += 1


# Los cargos aquí se miden en puntos, antes de dividir por n.
N = 529
C = (29, 31, 53, 59, 101)
B = (107, 109, 113, 127, 131)
BLOCK = {p: next(j for j in range(3) if p <= 50*(2**j)) for p in C}
GROUP = (0, 0, 1)
OMEGA = (F(1, 32), F(1, 16), F(1, 8))
TAU = (F(1, 2), F(1, 5))
MASS = tuple(sum(F(1, p) for p in C if BLOCK[p] == i) for i in range(3))
WEIGHT = (ONE, 1+MASS[0], (1+MASS[0])*(1+MASS[1]))
FLAT = (ONE, ONE, ONE)


def profile(labels):
    rows = {p: set(range(z or p, N+1, p)) for p, z in zip(C+B, labels)}
    for p, q in product(C, B):
        require(p*q > N and len(rows[p] & rows[q]) <= 1, "moneda repetida", p, q)
    pieces = []
    for q in B:
        seq = sorted(rows[q])
        cut = len(seq)//2
        pieces.extend((set(seq[:cut]), set(seq[cut:])))
    y0 = set(range(1, N+1)) - set(range(6, N+1, 7))
    surviving = y0.copy()
    first = {}
    for p in C:
        for x in surviving & rows[p]:
            first[x] = p
        surviving -= rows[p]
    return rows, pieces, y0, surviving, first


def kernel(index):
    # Núcleo de prueba con las cotas positivas de (11), incluido el sobrante.
    return 1+ETA/10 if index == 0 else ETA/(2**index)


def evaluate(data, selected, tags, weights, stats):
    rows, pieces, y0, _, first = data
    d = Counter(x for i in selected for x in pieces[i])
    u = [sum(x in y0 and (x not in first or BLOCK[first[x]] > i) for x in d)
         for i in range(3)]
    groups = {}
    smoothing = ZERO
    first_cost = ZERO
    upper = ZERO
    for x, p in first.items():
        degree = d[x]
        i = BLOCK[p]
        w, r = weights[i], 1-OMEGA[i]
        key = (GROUP[i], (x-1)//180)
        a, b = groups.get(key, (ZERO, ZERO))
        m = w * r**degree * max(0, degree-1)
        if p in tags:
            a += m*degree
            smoothing += w*(degree - geometric(OMEGA[i], degree))
            first_cost += w*degree
            upper += w*max(0, degree-1)
        groups[key] = (a, b + m*degree*degree)
    t = {key: min(TAU[key[0]], a/b) if b else ZERO
         for key, (a, b) in groups.items()}
    quad = sum((2*t[key]*a - t[key]**2*b for key, (a, b) in groups.items()), ZERO)
    gain = quad + smoothing
    require(0 <= gain <= upper, "cotas de (2)", gain, upper)
    if quad > 0:
        stats["ganancias"] += 1
    if any(value == TAU[key[0]] for key, value in t.items()):
        stats["topes"] += 1
    charges = [ZERO]*3
    first_pay = ZERO
    for p in tags:
        i = BLOCK[p]
        group = GROUP[i]
        for x in rows[p] & y0:
            previous = [q for q in C if q < p and x in rows[q]]
            if any(GROUP[BLOCK[q]] < group for q in previous):
                continue
            degree = d[x]
            par = t[(group, (x-1)//180)]
            y = geometric(OMEGA[i], degree) - (
                (1-ETA)*(1-OMEGA[i])**degree*correction(degree, (par,)))
            charges[i] += kernel(len(previous))*y
            if first[x] == p:
                first_pay += weights[i]*y
            elif degree:
                stats["posteriores"] += 1
    extra = sum(w*y for w, y in zip(weights, charges)) - first_pay
    require(0 <= extra <= 4*ETA*max(weights)*sum(d.values()),
            "coste de los sobrantes", extra, d)
    require(first_pay <= first_cost - gain + ETA*quad, "primer cargo", tags, d)
    mass = [sum((F(1, p) for p in tags if BLOCK[p] == i), ZERO) for i in range(3)]
    err = sum(w*max(ZERO, s*y-paid)
              for w, s, y, paid in zip(weights, mass, u, charges))
    budget = err + extra + ETA*quad
    lhs = sum(w*s*y for w, s, y in zip(weights, mass, u))
    require(lhs+gain <= first_cost+budget, "balance (15)", tags, d)
    stats["comparaciones"] += 1
    if err:
        stats["defectos"] += 1
    return gain, budget, max(MASS)*sum(d.values())


def balance(data, stats):
    _, pieces, y0, surviving, first = data
    full = tuple(range(len(pieces)))
    d = Counter(x for piece in pieces for x in piece)
    total = sum(d.values())
    gamma = sum(d[x] for x in d if x not in y0)
    delta = sum(d[x]-1 for x in d if x in surviving)
    v = sum(x in surviving for x in d)
    q = [sum(max(0, d[x]-1) for x in first if BLOCK[first[x]] == i)
         for i in range(3)]
    require(total == gamma+delta+v+sum(d[x] for x in first), "partición")
    tags = set(C)
    gain, err, _ = evaluate(data, full, tags, WEIGHT, stats)
    lhs = prod(1+s for s in MASS)*v
    rhs = total-gamma-delta+sum((w-1)*r for w, r in zip(WEIGHT, q))-gain+err
    require(lhs <= rhs, "telescopado de (4)", lhs, rhs, d)
    gain, err, rounding = evaluate(data, full, tags, FLAT, stats)
    later = sum(F(1, p) for x, r in first.items() if d[x] for p in C if p < r)
    gap = total - (1+sum(MASS))*v
    require(gap+err+rounding >= gamma+delta+later+gain, "cargos de (3)", later)
    for mask in product((False, True), repeat=len(C)):
        tags = {p for p, yes in zip(C, mask) if yes}
        s = sum((F(1, p) for p in tags), ZERO)
        values = []
        for piece in pieces:
            a = sum(F(1, d[x]) for x in piece & surviving)
            paid = sum(first.get(x) in tags for x in piece)
            partial = sum(F(1, p*d[x]) for x in piece if x in first
                          for p in tags if p < first[x])
            values.append(s*a + partial - paid)
        positive = [j for j in full if values[j] > 0]
        g1, e1, r1 = evaluate(data, positive, tags, FLAT, stats)
        g2, e2, r2 = evaluate(data, full, set(C)-tags, FLAT, stats)
        require(sum(values[j] for j in positive)+g1 <= e1+r1, "segmentos de (5)")
        left = gamma+delta+later+sum(map(abs, values))+2*g1+g2
        require(left <= gap + 2*(e1+r1)+e2+r2, "variación con complemento")
        stats["variaciones"] += 1


def arithmetic_checks(stats):
    # Perfiles con un solo centro, con varios y con cruces fuera de los centros.
    for z in (0, 1, 3, 6, 8):
        data = profile((z,)*len(C+B))
        _, pieces, _, _, _ = data
        d = Counter(x for piece in pieces for x in piece)
        require(all(v <= 1 or x == z for x, v in d.items()), "centro común", z)
        balance(data, stats)
        stats["centros"] += 1
    for seed in range(10):
        labels = tuple((seed*p+3*j*j+1) % (9+seed) for j, p in enumerate(C+B))
        balance(profile(labels), stats)
        stats["mixtos"] += 1
    for mask in product((1, 5), repeat=3):
        balance(profile((1, 5, 5, 1, 5, 1, 5, *mask)), stats)
        stats["mixtos"] += 1
    require(stats["posteriores"] and stats["ganancias"] and stats["topes"],
            "falta un caso de frontera", stats)


def row_model_checks(stats):
    # Etiquetas con probabilidades desiguales condicionadas a no coincidir.
    labels = (167, 173, 179, 181, 191, 193, 197)
    s = sum(F(1, q) for q in labels)
    prob = {q: 1/(q*s) for q in labels}
    for size in (1, 2, 3):
        ways = {seq: prod(prob[q] for q in seq)
                for seq in product(labels, repeat=size)}
        distinct = {seq: val for seq, val in ways.items() if len(set(seq)) == size}
        mass = sum(distinct.values())
        bound = comb(size, 2) * sum(v*v for v in prob.values())
        require(0 < 1-bound <= mass <= 1, "etiquetas distintas", size)
        for mask in product((False, True), repeat=len(labels)):
            selected = {q for q, yes in zip(labels, mask) if yes}
            f = sum((prob[q] for q in selected), ZERO)
            raw = Counter()
            choice = Counter()
            for seq, prob_seq in ways.items():
                j = sum(q in selected for q in seq)
                raw[j] += prob_seq
                if seq in distinct:
                    choice[j] += prob_seq/mass
            for j in range(size+1):
                require(raw[j] == comb(size, j)*f**j*(1-f)**(size-j),
                        "binomial sin condicionar", selected, size, j)
                require(mass*choice[j] <= raw[j], "coste del condicionamiento")
            mean = sum(j*m for j, m in choice.items())
            require(abs(mean/size-f) <= 1-mass, "media tras elegir sin repetir")
            stats["etiquetas"] += 1

    # Una pareja de filas libres se corta dos veces. Una tercera toca dos
    # posiciones de una clase de C. Se conserva otro centro de alto grado.
    n = 16384
    offered = (131, 137, 139, 149)
    classes = {p: set(range(1, n+1, p)) for p in offered}
    pool = iter(sorted(set(range(1, n+1)) - set().union(*classes.values())))
    duplicates = {next(pool), next(pool)}
    raw = {}
    for j, q in enumerate(labels):
        pinned = duplicates.copy() if j < 2 else {1}
        if j == 2:
            pinned = {132, 263}
        raw[q] = pinned | {next(pool) for _ in range(n//q+5)}
    bad = {q: set() for q in labels}
    pairs = 0
    for q in labels:
        for r in offered+labels:
            if q <= r:
                continue
            overlap = raw[q] & (classes[r] if r in offered else raw[r])
            if len(overlap) > 1:
                pairs += comb(len(overlap), 2)
                bad[q] |= overlap
                if r in labels:
                    bad[r] |= overlap
    require(pairs == 2 and 0 < sum(map(len, bad.values())) <= 4*pairs,
            "pares repetidos", pairs)
    repaired = {q: set(sorted(raw[q]-bad[q])[:n//q]) for q in labels}
    rows = {**classes, **repaired}
    for q in labels:
        require(len(repaired[q]) == n//q and len({x % q for x in repaired[q]}) > 1,
                "longitud o congruencia en las filas del modelo", q)
        for r in rows:
            if r != q:
                require(len(rows[q] & rows[r]) <= 1, "quedó una colisión", q, r)
                stats["parejas_reparadas"] += 1
        seq = sorted(repaired[q])
        for pos in range(0, len(seq), 8):
            part = set(seq[pos:pos+8])
            initial = {x for x in raw[q] if min(part) <= x <= max(part)}
            require(initial & rows[q] == part, "lectura en la fila original", part)
            stats["intervalos"] += 1
    require(sum(1 in row for row in repaired.values()) == 4, "centro conservado")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    stats = Counter()
    estimator_check(stats, args.self_test)
    model_checks(stats)
    arithmetic_checks(stats)
    row_model_checks(stats)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in sorted(stats.items())))


if __name__ == "__main__":
    main()
