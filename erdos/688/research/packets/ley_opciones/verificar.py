"""B-284. Comprobaciones finitas por enumeración y fracciones exactas."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def powers():
    """Unidades de una millonésima. Se comprueban signos y holguras."""
    one, a, b = 1000000, 501000, 502000
    u, v, s = 499200, 499800, 369000
    cut, alpha, cap = 57600, (one - b) // 2, 64000
    high = 2*b - one
    low = (3*s - one) // 2
    tail = cut - low
    loss = one - a - s
    bounds = (tail - high, 2*cap - 2*high - 3*high - 2*low,
              61000 - cut, 2*b - 3*(a-alpha), one-a-2*alpha,
              loss - 2*cap, u+a-one, one-2*v, one-2*499210-1500,
              2*a-one-1600, 3*u-one-1600)
    check(min(bounds) > 0, "holguras", bounds)
    sizes = (a-alpha, a-loss, a-loss//2)
    check(sizes == (252000, 371000, 436000), "longitudes", sizes)
    check(F(19, 2)-2*F(1, 5) > 9, "corte de la ley")
    return bounds, sizes


def lists_and_prices():
    """Listas completas de una banda, cuotas forzadas y mínimo de precios."""
    n = 100
    low = {3: 0, 5: 1, 7: 2}
    primes = (11, 13, 17, 19, 23, 29, 31)
    degree = {x: sum(x % p == r for p, r in low.items()) for x in range(1, n+1)}
    rows = {(q, z): tuple(range(z, n+1, q))
            for q in primes for z in range(1, q+1)}
    lists = {q: tuple(z for z in range(1, q+1)
                      if q*sum(degree[x] > 0 for x in rows[q, z]) <= 23)
             for q in primes}
    live = {q: item for q, item in lists.items() if item}
    check(live == {17: (17,), 19: (13,), 23: (5, 13, 20)}, "listas", live)
    sites = {x for q in live for z in live[q] for x in rows[q, z] if degree[x] >= 2}
    weights = {x: (degree[x]-1)**2 for x in sites}
    forced = set(rows[17, 17]) & set(rows[19, 13])
    check(forced == {51} and weights == {36: 1, 51: 4, 66: 1}, "sitios", weights)
    total = sum(weights.values())
    trials = tight = hard = 0
    best, energy_min = None, None
    for i in range(13):
        for j in range(13-i):
            law = {17: (F(1),), 19: (F(1),),
                   23: (F(i, 12), F(j, 12), F(12-i-j, 12))}
            zq = {(x, q): sum((w for z, w in zip(live[q], law[q])
                               if x in rows[q, z]), F()) for x in sites for q in live}
            load = {x: sum(zq[x, q] for q in live) for x in sites}
            energy = sum(val**2 for val in load.values())
            energy_min = energy if energy_min is None else min(energy_min, energy)
            pairs = sum(zq[x, q]*zq[x, r] for x in sites
                        for q in live for r in live if q != r)
            diag = sum(val**2 for val in zq.values())
            check(pairs == 2+4*law[23][0] and pairs+diag == energy,
                  "energía", i, j, pairs, diag, energy)
            target = {x: F(degree[x]-1, 3) for x in sites}
            expanded = sum((load[x]-target[x])**2 +
                           2*load[x]*target[x]-target[x]**2 for x in sites)
            check(energy == expanded, "cuadrado", i, j, expanded, energy)
            trials += 1
            if min(load.values()) == 0:
                hard += 1
                continue
            prices = {q: tuple(sum(weights[x]/load[x] for x in rows[q, z]
                                   if x in sites) for z in live[q]) for q in live}
            cost = sum(max(price) for price in prices.values())
            average = sum(sum(w*p for w, p in zip(law[q], prices[q])) for q in live)
            equality = all(w == 0 or p == max(prices[q]) for q in live
                           for w, p in zip(law[q], prices[q]))
            check(cost >= average == total and (cost == total) == equality,
                  "precio", i, j, cost, average, total)
            if equality:
                tight += 1
                best = (i, j, 12-i-j)
    check(tight == 1 and best == (0, 6, 6) and energy_min == F(9, 2)
          and hard > 0, "óptimo", tight, best, energy_min, hard)
    return trials, hard, best, total


def occupancy():
    """Un primo, una oportunidad. Dependencia entre sitios y dos umbrales."""
    # Cada etiqueta elige ausencia o exactamente uno de tres sitios.
    laws = ((21, 1, 1, 1), (20, 1, 0, 3), (19, 3, 1, 1), (20, 0, 2, 2))
    masses = {word: prod(F(row[u], sum(row)) for row, u in zip(laws, word))
              for word in product(range(4), repeat=len(laws))}
    check(sum(masses.values()) == 1, "masa")
    strict = tests = 0
    for j in (1, 2, 3):
        probs = []
        for x in (1, 2, 3):
            pr = [F(row[x], sum(row)) for row in laws]
            tail = sum(m for w, m in masses.items() if w.count(x) >= j)
            exact = sum(m for w, m in masses.items() if w.count(x) == j)
            poly = [F(1)]
            for u in pr:
                poly = [(1-u)*a + u*b for a, b in zip(poly+[0], [0]+poly)]
            check(exact == poly[j] and tail == sum(poly[j:]), "ley local", x, j)
            if j <= 2:
                v = sum(pr)
                subsets = v if j == 1 else (v*v-sum(u*u for u in pr))/2
                check(0 < (1-v)*subsets <= exact <= tail <= subsets,
                      "subconjuntos", x, j, subsets, tail)
            probs.append(tail)
        for t in (F(1, 2), F(2), F(3, 2)):
            value = sum(m*t**sum(w.count(x) >= j for x in (1, 2, 3))
                        for w, m in masses.items())
            bound = prod(1+(t-1)*p for p in probs)
            check(value <= bound, "dependencia", j, t, value, bound)
            strict += value < bound
            tests += 1
    check(strict > 0, "dependencia estricta")
    return len(masses), tests, strict


def dyadic():
    """Un intervalo en el orden de una clase de índices, con extremos incluidos."""
    tests = maxpieces = 0
    for start in range(40):
        for end in range(start, 53):
            parts = []
            seen = []
            x = start
            while x <= end:
                size = 1
                while x % (size*2) == 0 and x+2*size <= end+1:
                    size *= 2
                parts.append(size)
                seen.extend(range(x, x+size))
                x += size
            check(seen == list(range(start, end+1)) and
                  all(parts.count(width) <= 2 for width in set(parts)),
                  "diádicos", start, end, parts)
            tests += 1
            maxpieces = max(maxpieces, len(parts))
    return tests, maxpieces


def centers(bad_sign):
    """Dos parametrizaciones de una fila, máscaras y coste por sitio."""
    n = 200
    primes = (29, 31, 37, 41, 43)
    low = {11: 4, 13: 0}
    trials = aligned = zeros = ends = negative = missing = collisions = 0
    periods = squares = 0
    for A, B in product((-237, -200, -157, -71, -43, -30, -11, -4, -1,
                         0, 1, 11, 17, 31, 83, 163, 235), range(1, 4)):
        if gcd(A, B) != 1:
            continue
        residues = {p: (B*a+A) % p for p, a in low.items() if (B*a+A) % p}
        aligned += len(low)-len(residues)
        charged = set()
        for q in primes:
            z = (-A*pow(B, -1, q)) % q or q
            actual = list(range(z, n+1, q))
            js = [j for j in range(-(-(A+B)//q), (A+B*n)//q+1) if (j*q-A) % B == 0]
            check([(j*q-A)//B for j in js] == actual, "índices", A, B, q, js, actual)
            check(abs(len(js)-F(n, q)) <= 1, "extremos", A, B, q)
            zeros += 0 in js
            ends += 1 in actual or n in actual
            negative += js[0] < 0
            direct = {(p, x) for p in residues for x in actual if x % p == low[p]}
            for p in residues:
                check(sum(pp == p for pp, x in direct) <= 1, "una visita", p, q)
            calculated = {(p, (j*q-A)//B) for p in residues for j in js
                          if (j*q-B*low[p]+(A if bad_sign else -A)) % p == 0}
            check(calculated == direct, "signo del centro", A, B, q,
                  sorted(calculated), sorted(direct))
            for x in actual:
                if B*x+A == 0:
                    check(all(y != x for p, y in direct), "centro propio", A, x)
                    continue
                check(x not in charged, "cargo doble", A, B, x)
                charged.add(x)
                collisions += sum(y == x for p, y in direct) >= 2
            trials += 1
            # Matriz común a todos los primos altos. El signo varía con p y j.
            series = {y: F() for y in range(29, 44)}
            direct_mask = sum((p+((B*x+A)//q)) % 3-1 for p, x in direct)
            expected = F()
            removed = F()
            for p, b in residues.items():
                coeff = {j: (p+j) % 3-1 for j in js}
                kept = [j for j in js if j % p]
                missing += len(js)-len(kept)
                expected += F(sum(coeff.values()), p)
                removed -= F(sum(coeff[j] for j in js if j % p == 0), p)
                base = F(sum(coeff[j] for j in kept), p)
                table = [sum(coeff[j] for j in kept if (j*y-b) % p == 0)-base
                         for y in range(p)]
                check(sum(table) == 0 and sum(f*f for f in table) <= len(js),
                      "período", A, B, q, p, table)
                for y in series:
                    series[y] += table[y % p]
                periods += 1
            check(direct_mask-expected == series[q]+removed, "máscara", A, B, q)
            bound = (max(low)**2+13*len(series))*len(js)*sum(F(1, p) for p in residues)
            check(sum(f*f for f in series.values()) <= bound, "criba", A, B, q)
            squares += 1
    check(min(aligned, zeros, ends, negative, missing, collisions) > 0,
          "casos frontera", aligned, zeros, ends, negative, missing, collisions)
    return trials, periods, squares, aligned, zeros, ends, negative, missing, collisions


def main():
    args = sys.argv[1:]
    check(args in ([], ["--self-test"]), "argumentos", args)
    data = centers(bool(args))
    print("CONTROL_OK centros", data, "listas", lists_and_prices(),
          "ocupación", occupancy(), "diádicos", dyadic(), "potencias", powers())


if __name__ == "__main__":
    main()
