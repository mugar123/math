"""Revisión de B-256. Aritmética entera o racional, sin leer ni escribir archivos."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, isqrt, lcm


class Violation(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Violation(" ".join(map(str, data)))


def log_interval(r, k=70):
    """Acota -log(1-r) con la serie en r, 0<r<1."""
    check(0 < r < 1, "dominio de log", r)
    lo = sum(r**j / j for j in range(1, k + 1))
    return lo, lo + r**(k+1) / ((k+1)*(1-r))


def constants():
    # Integrar en la variable v=2u-1 sobre [-a,a] y conservar potencias pares.
    l, h = log_interval(Q(1, 2))
    s, t = 1-h, 1-l
    e = sum(Q(1, factorial(j)) for j in range(21))
    a = 1 - 2/e
    b = 1 - 2/(e + Q(22, 21*factorial(21)))
    lo = hi = alt = Q(0)
    for k in range(12):
        j = 2*k + 1
        lo += 2*(s+alt)*a**j/j
        hi += 2*(t+alt)*b**j/j
        alt += Q(1, j*(j+1))
    hi += 4*b**25/(25*(1-b*b))
    check(Q("0.17257450784") < lo < hi < Q("0.17257450786"), "integral")
    gap = (1-Q("0.75935"))*s*s
    check(gap > Q("0.022659") and (5*s*s-t)/10 > Q("0.016"), "vecinos")
    u, v = log_interval(Q(7, 25))
    j, k = log_interval(Q(16, 25))
    check(Q("0.10791492") < u*u < v*v < Q("0.10791493"), "cuadrado")
    check(Q("4.9842") < u*u/(k-1) < v*v/(j-1) < Q("4.9843"), "grado")
    return int(10**12*lo), int(10**12*hi), int(10**12*gap)


def minimax():
    # Una distribución por primo, indexada por los representantes 1,...,p.
    cases = (
        (6, {2: (2, 2), 3: (2, 0, 2), 5: (0, 2, 0, 0, 2)}),
        (7, {3: (2, 1, 1), 5: (2, 2, 0, 0, 0), 7: (0, 0, 2, 0, 2, 0, 0)}),
    )
    counts = []
    for n, rows in cases:
        for p, r in rows.items():
            check(len(r) == p and min(r) >= 0 and sum(r) == 4, "probabilidad", p)
        loads = [sum(Q(r[i % p], 4) for p, r in rows.items()) for i in range(n)]
        ps = tuple(rows)
        pure = [tuple(sum(i % p == b for p, b in zip(ps, choice)) for i in range(n))
                for choice in product(*(range(p) for p in ps))]
        for price in (Q(0), Q(1), Q(3, 2), Q(9)):
            def cost(d):
                return sum(max(z-1, price*(1-z)) for z in d)

            def gamma(phi):
                return sum(min(sum(phi[j::p]) for j in range(p)) for p in ps)-sum(phi)

            test = [Q(0)]*6 if n == 6 else [-price/2] + [-price]*5 + [-price/2]
            expected = 0 if n == 6 else 3*price/2
            check(min(test) >= -price and max(test) <= 1, "caja", n, price)
            check(gamma(test) == cost(loads) == expected, "minimax", n, price)
            integral = min(map(cost, pure))
            vertices = max(gamma(v) for v in product((-price, Q(1)), repeat=n))
            check(vertices <= expected <= integral, "sentido del juego", n, price)
            if price == 1:
                check(expected < integral and (n == 6 or vertices < expected), "mezclas necesarias", n)
                counts.append((n, len(pure), str(vertices), str(expected), str(integral)))
    return counts


def field(q):
    # Dos coordenadas en vez de seis, con [u,W]=u1*W2-u2*W1 y U2=0.
    # Se enumeran las incidencias antes de calcular o usar su histograma.
    sites = q**7
    labels = [(t, a, b) for t in range(1, q) for a, b in product(range(q), repeat=2)]
    singles, holes, pairs, triples = Counter(), 0, Counter(), set()
    sizes = Counter()
    hist = Counter()
    for u, v, r, w, z, y, d in product(range(q), repeat=7):
        present = []
        for t in range(1, q):
            a = (u+t*v+t*t*w) % q
            b = (t*r+t*t*z) % q
            if (y+t*d-a*z+b*w) % q == 0:
                present.append((t, a, b))
        hist[len(present)] += 1
        if not present:
            holes += 1
        elif len(present) == 1:
            singles[present[0]] += 1
        else:
            pairs.update(combinations(present, 2))
            for triple in combinations(present, 3):
                check(triple not in triples, "terna repetida", q, triple)
                triples.add(triple)
        for label in present:
            sizes[label] += 1
    old = sites//q**2
    check(hist == {0: 2*(q-1)*old, 1: (q-1)**2*old, q-1: old}, "campo inicial", q)
    added = 0
    for a, b in combinations(labels, 2):
        check(pairs[a, b] == (0 if a[0] == b[0] else q), "pareja", q, a, b)
        if a[0] != b[0]:
            continue
        check(min(holes, singles[a], singles[b]) >= q, "plazas", q)
        holes -= q
        singles[a] -= q
        singles[b] -= q
        added += q
        pairs[a, b] += q
    check(added == (q-1)*comb(q*q, 2)*q, "reparación", q)
    total = sum(singles.values()) + (q-1)*old + 2*added
    check(all(sizes[a] == q**4 and singles[a] == q**4-q**3-(q*q-1)*q
              for a in labels), "tamaño de fila", q)
    check(total == len(labels)*q**4 and holes+2*added+sum(singles.values())+old+added == sites,
          "balance", q)
    check(set(pairs.values()) == {q} and sum(pairs.values()) == comb(q-1, 2)*old+added,
          "pares reparados", q)
    check(len(triples) == old*comb(q-1, 3), "ternas", q)
    return q, old, added, len(triples)


def band(n):
    ps = [p for p in range(2, n+1)
          if p**8 > n**3 and all(p % j for j in range(2, isqrt(p)+1))]
    return ps, [p for p in ps if p*p <= n], [q for q in ps if q*q > n and q**8 <= n**5]


def bins(n, low, high, depth):
    # Las coordenadas son 8 log_n p - 3 y 5 - 8 log_n q, con corte 3/8.
    r = 2**depth
    left = {p: sum(p**(8*r) >= n**(3*r+i) for i in range(1, r)) for p in low}
    right = {q: sum(q**(8*r) <= n**(5*r-i) for i in range(1, r)) for q in high}
    levels = []
    for j in range(depth):
        bit = depth-j-1
        blocks = []
        for k in range(2**j):
            A = [p for p in low if left[p] >> bit == 2*k]
            B = [q for q in high if right[q] >> bit == 2*k+1]
            if A and B:
                blocks.append((A, B))
        for side in (0, 1):
            ids = [p for pair in blocks for p in pair[side]]
            check(len(ids) == len(set(ids)), "disjunción", n, depth, j)
        levels.append(blocks)
    flat = [(p, q) for level in levels for A, B in level for p in A for q in B]
    rest = [(p, q) for p in low for q in high if p*q <= n and left[p] == right[q]]
    check(sorted(flat+rest) == [(p, q) for p in low for q in high if p*q <= n],
          "partición", n, depth)
    return levels, rest


def mass(ps):
    return sum((Q(1, p) for p in ps), Q(0))


def cycle(n, low, X, Y, W):
    d = Counter(x for p in low for x in X[p])
    U = set(d)
    G = {x: d[x]-1 for x in U if d[x] > 1}
    S = {x for p in low for x in Y[p]}
    mixed = nwrap = 0
    expected = n*(mass(low)**2 - sum(Q(1, p*p) for p in low))
    for h in range(1, n):
        def move(x):
            return 1+(x+h-1) % n
        diag = sum(sum(move(x) in X[p] for x in X[p]) for p in low)
        split = sum(sum((h if x+h <= n else n-h) % p == 0 for x in X[p]) for p in low)
        check(diag == split, "diagonal cíclica", n, h)
        raw = sum(v*d[move(x)] for x, v in d.items())
        z = sum(v*G.get(move(x), 0) for x, v in G.items())
        u = sum(move(x) in U for x in U)
        y = sum(move(x) in S for x in S)
        rolled = sum(x+h > n and move(x) in S for x in S)
        check(0 <= rolled <= h and y-rolled == sum(x+h in S for x in S), "borde", n, h)
        check(abs(raw-diag-expected) <= 2*len(low)*(len(low)-1), "pares bajos", n, h)
        check(0 <= raw-z-u <= 2*W and 0 <= u-y <= 4*W, "coste de (2)", n, h)
        mixed += int(raw > z+u)
        nwrap += int(rolled > 0)
    return n-1, mixed, nwrap


def rows(n, low, ps, X, Y, mutant):
    # Las cifras son n*d_p(h) en unidades 1/lcm(q). El dual permite
    # escoger signos distintos en cada pareja, incluso después de ver h.
    scores, weights, excess = {}, {}, {}
    owner = {x: q for q in ps for x in Y[q]}
    cancellations = forced = short = tests = 0
    for p in low:
        qs = [q for q in ps if q != p and p*q <= n]
        unit = lcm(*qs)
        weights[p] = unit
        bad = Counter(y % p for q in qs for y in X[q]-Y[q])
        raw = {q: Counter(y-x for x in X[p] for y in X[q]) for q in qs}
        excess[p] = {}
        hits = {q: Counter(y-x for x in Y[p] for y in Y[q]) for q in qs}
        a = min(X[p]) % p
        current = {}
        for h in range(1-n, n):
            terms = [p*unit*hits[q][h]-(n-abs(h))*(unit//q) for q in qs]
            signs = {q: (1 if z > 0 else -1) for q, z in zip(qs, terms)}
            signed = p*unit*sum(signs.get(owner.get(x+h), 0) for x in Y[p])
            signed -= (n-abs(h))*sum(s*(unit//q) for q, s in signs.items())
            score = abs(sum(terms)) if mutant else sum(map(abs, terms))
            check(score == signed, "módulo por pareja", n, p, h, score, signed, "unidad", unit)
            cancellations += int(score != abs(sum(terms)))
            check(score <= p*unit*(len(X[p]-Y[p])+len(qs)+bad[(a+h) % p]),
                  "cota por residuo", n, p, h)
            if h and not h % p and qs:
                check(all(hits[q][h] == 0 for q in qs), "repetición propia", n, p, h)
                forced += 1
            err = sum(abs(p*unit*raw[q][h]-(n-abs(h))*(unit//q)) for q in qs)
            check(err <= p*unit*len(qs), "resto chino", p, h)
            b = (a+h) % p
            if abs(h) < p:
                check(p*unit*bad[b] <= score+err+p*unit*len(qs),
                      "recuperación del residuo con un salto corto", n, p, h)
                short += 1
            r = score - err - p*unit*len(X[p]-Y[p])
            if b not in excess[p] or excess[p][b] < r:
                excess[p][b] = r
            current[h] = score
            tests += 1
        scores[p] = current
    return scores, weights, excess, (tests, cancellations, forced, short)


def levels_test(n, low, high, X, Y, W, levels, shifts):
    K = len(shifts)
    s = mass(low)
    m = len(low)
    counts, recovered, paid = 0, 0, 0
    marginals = Q(0)
    bound = 2*(n*s+m)/K + 2*m*m + 4*(Q(n, min(low))+1) + 2*s*m
    for blocks in [*levels, [(low, low)]]:
        variance = Q(0)
        for A, B in blocks:
            a = mass(A)
            b = mass(B)
            raw = Counter(1+(x+h-1) % n for h in shifts for p in A for x in X[p])
            unique = Counter(1+(x+h-1) % n for h in shifts for p in A for x in Y[p])
            variance += Q(sum(z*z for z in raw.values()), K*K)
            variance += n*a*a - 2*a*sum(raw.values())/K
            if B is low:
                continue
            counts += 1
            targets = [x for q in B for x in Y[q]]
            total = sum(raw[x] for q in B for x in X[q])
            fixed = sum(raw[x] for x in targets)
            saved = sum(unique[x] for x in targets)
            paid += fixed-saved
            recovered += total-saved
            marginals += a*abs(n*b-len(targets))
            centered = fixed-K*a*len(targets)
            check(abs(total-n*K*a*b) <= 2*K*len(A)*len(B), "CRT por bloque", n)
            check(total-saved <= 2*K*len(A)*len(B) + K*a*abs(n*b-len(targets))
                  + abs(centered) + (fixed-saved), "coste de (4)", n)
        check(0 <= variance <= bound, "varianza de (5)", n, variance, bound)
    check(0 <= paid <= 2*W*K and recovered >= paid, "pago común", n, K)
    check(marginals <= s*(2*W+len(high)), "marginales", n)
    return counts, int(paid > 0)


def residue_test(n, low, high, X, Y, W, levels, rest, scores, weights, excess):
    # Para un conjunto de N sitios, sum_b (p Z_b-N)^2 / p = p sum_b Z_b^2-N^2.
    energy = Q(0)
    residual = Q(0)
    nevents = active = 0
    for p in low:
        labels = low + [q for lv in levels for A, B in lv if p in A for q in B]
        kept = Counter(y % p for q in labels for y in Y[q])
        N = sum(kept.values())
        energy += p*sum(i*i for i in kept.values()) - N*N
        omitted = [q for r, q in rest if r == p]
        qs = [q for q in low+high if p != q and p*q <= n]
        raw = Counter(x % p for q in qs for x in X[q])
        bad = Counter(x % p for q in qs for x in X[q]-Y[q])
        size = len(labels)-1+len(omitted)
        threshold = p*(len(X[p]-Y[p])+2*size)+n*mass(omitted)+2*W+len(labels)
        a = min(X[p]) % p
        maxima = Counter()
        for h, numerator in scores[p].items():
            b = (a+h) % p
            maxima[b] = max(maxima[b], numerator)
        for b in range(p):
            x = max(0, Q(maxima[b], weights[p])-threshold-2*n*(b == a))
            check(x <= abs(p*kept[b]-N), "máximo por residuo", n, p, b)
            # Repetir con el error de redondeo medido en cada fila. Así
            # el contraste con el término centrado no es vacuo en tamaños pequeños.
            cost = p*raw[b]-N + p*len(Y[p])*(b == a)
            exact = max(0, Q(excess[p][b], weights[p])-cost)
            measured = max(0, p*bad[b]-cost)
            check(x <= exact <= measured <= max(0, N-p*kept[b]), "residuo ajustado", n, p, b)
            residual += Q(measured*measured, p)
            nevents += int(exact > 0)
            active += int(measured > 0)
        check(raw[a] == bad[a], "clase propia", n, p)
    check(residual <= energy <= 14*n*n*(len(levels)+1)**2, "energía", n)
    return nevents, active


def intervention():
    n = 4096
    ps, low, _ = band(n)
    X = {p: set(range(1, n+1, p)) for p in ps}
    D = Counter(x for p in ps for x in X[p])
    rows = low[-2:]
    sites = sorted(set.union(*(X[p] for p in rows)))
    extra = [q for q in ps if 2*q > n]
    check(len(sites) <= len(extra) and all(D[p+1] == 1 for p in rows), "reserva")
    for x, q in zip(sites, extra):
        X[q] = set(range(1+(x-1) % q, n+1, q))
    after = Counter(x for p in ps for x in X[p])
    changes = sum(abs(after[x]-D[x]) for x in range(1, n+1))
    check(changes <= 4*len(sites), "coste de reserva", changes)
    check(all(after[x] >= 2 for x in sites), "quedó un color único")
    for p in rows:
        s = mass(q for q in ps if q != p and p*q <= n)
        check(min((1-Q(h, n))*s for h in range(p)) > Q(1, 10), "desvío", p)
    return rows, len(sites), changes


def profiles(mutant):
    totals = Counter()
    for n in (143, 169, 221, 377, 529):
        ps, low, high = band(n)
        for kind in (0, 1, 2):
            X = {p: set(range(1+((0, 1, n//p+3)[kind]-1) % p, n+1, p)) for p in ps}
            d = Counter(x for p in ps for x in X[p])
            W = sum(d.values())-len(d)
            Y = {p: {x for x in X[p] if d[x] == 1} for p in ps}
            values, weights, excess, stats = rows(n, low, ps, X, Y, mutant)
            totals.update(dict(zip(("filas", "cancelaciones", "propias", "cortos"), stats)))
            totals.update(dict(zip(("ciclo", "mixtos", "vuelta"), cycle(n, low, X, Y, W))))
            # La tercera lista se elige conociendo todos los errores de estas clases.
            scale = lcm(*(p*weights[p] for p in low))
            def defect(h):
                return sum((values[p][h]+values[p][-h])*(scale//(p*weights[p])) for p in low)
            selected = sorted(range(1-n, n), key=defect, reverse=True)[:11]
            for depth in (0, 1, 2, 4):
                levels, rest = bins(n, low, high, depth)
                totals["frontera"] += sum(p*q == n for p, q in rest)
                number, active = residue_test(n, low, high, X, Y, W, levels, rest,
                                              values, weights, excess)
                totals["residuos"] += number
                totals["centrados"] += active
                for hs in ([0], [1, 1-n, -1, n-1], selected):
                    blocks, paid = levels_test(n, low, high, X, Y, W, levels, hs)
                    totals["listas"] += 1
                    totals["bloques"] += blocks
                    totals["pago"] += paid
    check(min(totals.values()) > 0, "rama sin ejercitar", totals)
    return dict(totals)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        cases = profiles(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        data = constants(), minimax(), [field(q) for q in (5, 7)], intervention()
    except Violation as exc:
        print("VIOLATION:", exc)
        return 10
    print("CONTROL_OK", cases, data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
