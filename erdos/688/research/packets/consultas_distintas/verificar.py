"""B-287. Ensayos finitos de palabras comunes, covarianzas y celdas privadas."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod
import sys


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def rows(n, table):
    return {q: set(range(a % q or q, n+1, q)) for q, a in table.items()}


def samples(prob):
    for bits in product((False, True), repeat=len(prob)):
        chosen = {q for q, include in zip(prob, bits) if include}
        weight = prod(v if q in chosen else 1-v for q, v in prob.items())
        yield chosen, weight


def moments(mutate):
    """Momentos calculados por sitios, residuos y parejas de sitios."""
    n, beta = 300, F(1, 4)
    table = {19: 1, 23: 1, 29: 1, 31: 58, 37: 58, 41: 58, 43: 4}
    high, low = rows(n, table), (3, 5, 7, 11, 13)
    labels = {x: {q for q, row in high.items() if x in row} for x in range(1, n+1)}
    check(labels[1] & labels[58] == {19}, "etiqueta compartida")
    counts = [0]*5
    totals = []
    for j, lower, cap in ((1, 2, 4), (2, 3, 4), (1, 3, 3), (2, 3, 3)):
        active = {x: s for x, s in labels.items() if lower <= len(s) <= cap}
        pairs = list(combinations(sorted(active), 2))
        mean = {x: F() for x in active}
        cov = {xy: F() for xy in pairs}
        # Acumular de una vez las cargas -D de los sitios por debajo del corte.
        fixed = {x: -len(s) for x, s in labels.items() if 0 < len(s) < lower}
        potential = {}
        for x in set(active) | set(fixed):
            for y in set(active) | set(fixed):
                key = (x if x in active else 0, y if y in active else 0,
                       bool(labels[x] & labels[y]))
                coeff = sum(p*((x-y) % p == 0)-1 for p in low)
                potential[key] = (potential.get(key, 0)
                                  +coeff*fixed.get(x, 1)*fixed.get(y, 1))
        weight_sum = expected = removed = F()
        for chosen, weight in samples(dict.fromkeys(high, beta)):
            weight_sum += weight
            charge = {}
            noise = {}
            for x, s in labels.items():
                d = len(s)
                if d > cap:
                    counts[0] += 1
                    continue
                if d < lower:
                    if d:
                        charge[x] = -d
                    continue
                pi = comb(d-1, j)*beta**j*(1-beta)**(d-1-j)
                hits = sum(len(chosen & (s-{q})) == j for q in s)
                k = len(s & chosen)
                direct = (d-k)*(k == j)+k*(k == j+1)
                check(hits == direct, "propio", j, x, chosen)
                noise[x] = hits/pi-d
                mean[x] += weight*noise[x]
                if noise[x]:
                    charge[x] = noise[x]
            for x, y in pairs:
                cov[x, y] += weight*noise[x]*noise[y]
            # (6) con núcleo firmado y su descomposición.
            total = sum(charge.values())
            direct = kernel = rest = F()
            for p in low:
                bins = [F()]*p
                for x, a in charge.items():
                    bins[x % p] += a
                direct += sum((p*t-total)**2 for t in bins)/F(p*n*n)
            factor = {0: 1, **noise}
            for (x, y, common), coeff in potential.items():
                term = factor[x]*factor[y]*F(coeff, n*n)
                kernel += term
                if common:
                    removed += weight*term
                else:
                    rest += term
            check(kernel == direct, "momento", j, chosen, direct, kernel)
            expected += weight*direct
            counts[1] += 1
            counts[2] += bool(rest)
        check(weight_sum == 1 and not any(mean.values()), "medias", j, mean)
        for x, y in pairs:
            s, t = active[x], active[y]
            check(len(s & t) <= 1, "intersección", x, y)
            theoretical = F()
            if s & t and not mutate:
                theoretical = ((j-beta*(len(s)-1))*(j-beta*(len(t)-1))
                               / (beta*(1-beta)))
            check(cov[x, y] == theoretical, "covarianza", j, x, y,
                  cov[x, y], theoretical)
            counts[3] += bool(cov[x, y])
            counts[4] += not bool(s & t)
        totals.append((str(expected), str(removed)))
    check(min(counts) > 0, "casos del momento", counts)
    return tuple(counts), tuple(totals)


def products():
    """Un centro común produce las visitas. Se analizan ambas marcas."""
    n, center, queries = 1400, 1600, (41, 47)
    red = (43, 53, 59, 61)
    extra = [q for q in range(1271, n) if all(q % k for k in range(2, isqrt(q)+1))]
    places = [q*r-center for q in queries for r in red]
    check(len(set(places)) == len(places) and min(places) >= 1
          and max(places) < min(extra), "productos", places)
    out = []
    for j in (1, 2):
        table = {q: -center for q in queries+red}
        if j == 2:
            table.update(dict(zip(extra, places)))
        high = rows(n, table)
        selected = set(table)-set(queries)
        incidence = {x: {r for r in selected if x in high[r]} for x in places}
        check(all(len(s) == j for s in incidence.values()), "visitas", j)
        equal = same = different = sizes = 0
        for p in (2, 3, 5, 7, 11, 13):
            for z in range(p):
                sets = []
                for q in queries:
                    inverse = next(u for u in range(p) if q*u % p == 1)
                    a = table[q] % q or q
                    ys = [y for y in range((n-a)//q+1) if
                          (y-(z-a)*inverse) % p == 0 and
                          len({r for r in selected if a+y*q in high[r]}) == j]
                    visits = {q*r-center for r in red if (q*r-center-z) % p == 0}
                    check(visits <= {a+y*q for y in ys}, "traslado", p, z, q, j)
                    check(visits == {q*r-center for r in red
                                     if (r-inverse*(z+center)) % p == 0},
                          "cambio afín", p, z)
                    sets.append(visits)
                    sizes += len(visits)
                for x, y in product(*sets):
                    equal += x == y
                    same += bool(incidence[x] & incidence[y])
                    different += not bool(incidence[x] & incidence[y])
        check(equal == 0 and same and different, "testigos", j, equal, same, different)
        out.append((j, sizes, equal, same, different))
    return tuple(out)


def private_cells():
    """Compara (23) con el cargo repetido y comprueba (22) por enumeración."""
    n = 221
    low = {3: 1, 5: 1, 7: 1, 11: 4, 13: 5}
    high = {17: 1, 19: 1, 23: 1, 29: 4, 31: 10, 37: 2}
    I = set(range(1, n+1))
    X, Y = rows(n, low), rows(n, high)
    DL = {x: sum(x in row for row in X.values()) for x in I}
    DH = {x: sum(x in row for row in Y.values()) for x in I}
    anchor = X[3] & X[5]
    universe = [(p, z) for p in low for z in range(p)]
    price = {(p, z): p*sum(x % p == z for x in anchor) for p, z in universe}
    ordered = sorted(universe, key=lambda a: (-price[a], a))
    available = I.copy()
    V = {}
    for p, z in ordered:
        V[p, z] = {x for x in available if x % p == z}
        available -= V[p, z]
    check(not available and sum(map(len, V.values())) == n, "partición")
    check(all(next(a for a in ordered if x % a[0] == a[1]) == a
              for a, cell in V.items() for x in cell), "prioridad")
    single_charge = sum(DH[x] for p in low for x in V[p, low[p]])
    full_charge = sum(DH[x] for x in I if DL[x])
    double_charge = sum(DL[x]*DH[x] for x in I)
    excess = sum(max(DL[x]+DH[x]-1, 0) for x in I)
    check(single_charge <= full_charge <= excess and full_charge < double_charge,
          "cargos", single_charge, full_charge, double_charge, excess)
    kept = set().union(*(V[p, z] for p, z in low.items()))
    trials = strict = nonzero = capped = budgets = 0
    for K in (1, 2, 3):
        alpha = {q: min(F(1), F(11*K, q)) for q in high}
        Q = {p: {q for q in high if p*q <= n*K} for p in low}
        first = {(p, x): min((q for q in Q[p] if x in Y[q]), default=None)
                 for p in low for x in I}
        base = {a: F(a[0]*len(cell), n) for a, cell in V.items()}
        cost = {a: F(a[0]*sum(len(Y[q] & cell) for q in Q[a[0]]), n)
                for a, cell in V.items()}
        unique = {a: F(a[0]*sum(first[a[0], x] is not None for x in cell), n)
                  for a, cell in V.items()}
        E = {a: F() for a in universe}
        Efirst = {a: F() for a in universe}
        for sample, probability in samples(alpha):
            if not probability:
                continue
            actual, owner, maximum = {}, {}, {}
            for a, cell in V.items():
                p, z = a
                actual[a] = F(p, n)*sum(len(cell & Y[q])/alpha[q] for q in sample & Q[p])
                owner[a] = F(p, n)*sum(1/alpha[first[p, x]] for x in cell
                                        if first[p, x] in sample)
                maximum[a] = F(p, n)*sum(max((1/alpha[q] for q in sample & Q[p]
                                              if x in Y[q]), default=0) for x in cell)
                check(owner[a] <= maximum[a] <= actual[a], "máximo por sitio", a, sample)
                strict += maximum[a] < actual[a]
                E[a] += probability*actual[a]
                Efirst[a] += probability*owner[a]
            eta = max(max(abs(min(2, actual[a])-min(2, cost[a])),
                          abs(min(2, owner[a])-min(2, unique[a]))) for a in universe)
            for model in (actual, maximum):
                score = {}
                for a in universe:
                    c = min(1, max(0, base[a]-model[a]-eta))
                    score[a] = c
                    nonzero += c > 0
                    capped += base[a] > 1
                    check(c <= base[a]-unique[a] and
                          1-c <= max(0, 1-base[a])+cost[a]+2*eta,
                          "celda", K, a, sample, c)
                for end in low:
                    occupied = set().union(*(Y[q] for q in Q[end]))
                    false = sum(F(score[p, z], p) for p, z in universe
                                if p <= end and z != low[p])
                    check(false <= F(len(I-kept-occupied), n),
                          "presupuesto", end, K, false)
                    budgets += 1
            trials += 1
        check(E == cost and Efirst == unique, "estimación de visitas", K)
    check(min(strict, nonzero, capped) > 0, "fronteras de celda")
    return (single_charge, full_charge, double_charge, excess,
            trials, strict, nonzero, capped, budgets)


def log_bounds(num, den):
    """Intervalo racional del logaritmo por la serie de atanh."""
    z = F(num-den, num+den)
    check(0 <= z < 1, "argumento del logaritmo", num, den)
    k = 32
    s = sum(2*z**(2*i+1)/(2*i+1) for i in range(k))
    return s, s+2*z**(2*k+1)/((2*k+1)*(1-z*z))


def margins():
    u, v, a, b = 368000, 369000, 501000, 502000
    maxloss = 1000000-v-b
    powers = (2*v-1000000+maxloss, v-a+maxloss, v-a+128000,
              v+3*b-2000000, 2*v-u-a+maxloss, 1_000_000-v-b)
    check(max(powers[:-1]) < 0 and powers[-1] > 128000, "exponentes", powers)
    low_upper = 367950
    anchor = (3*low_upper-1000000)//2
    check(0 < anchor < 52000, "palabra de anclas", anchor)
    confidence = F(999999, 1000000)
    results = []
    for r, t, kappa, k, goal in ((3680, 4990, 520, 2, 273),
                                  (3680, 4990, 2500, 1, 596),
                                  (3680, 3690, 3679, 1, 5944)):
        cutoff = 10000+kappa-t
        s, _ = log_bounds(t, r)
        tau = log_bounds(10000, cutoff)[1]
        lower = 1-tau/(k*confidence*s)
        check(lower > F(goal, 10000), "proporción", goal)
        check(k*confidence*cutoff > t, "prefijos", r, t, cutoff)
        if kappa == 520:
            check(k*confidence-(k+1)*tau > F(22, 100), "cola", tau)
        results.append((cutoff, (10**8*lower)//1))
    other = 1-log_bounds(4999, 3679)[0]-log_bounds(553, 500)[0]
    fixed = 1-other/(2*confidence*log_bounds(499, 368)[0])
    check(other < F(592654, 10**6) and fixed > F(269, 10000), "bandas fijas")
    return (powers, anchor, tuple(results), (10**8*fixed)//1)


def main():
    args = sys.argv[1:]
    check(args in ([], ["--self-test"]), "argumentos", args)
    data = moments(bool(args))
    print("CONTROL_OK momentos", data, "productos", products(),
          "celdas", private_cells(), "márgenes", margins())


if __name__ == "__main__":
    main()
