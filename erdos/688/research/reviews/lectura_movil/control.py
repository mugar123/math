#!/usr/bin/env python3
"""B-248. Pruebas aritméticas de fronteras, traslados, ternas y escalas."""

from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate, combinations, product
from math import factorial, isqrt
import sys


D = 20_000_000_000


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data, file=sys.stderr)
        raise SystemExit(10)


def primes(limit):
    marks = bytearray(b"\1") * (limit + 1)
    marks[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if marks[p]:
            marks[p*p::p] = bytes((limit - p*p) // p + 1)
    return [p for p, flag in enumerate(marks) if flag]


def dyadic(ps, x):
    # Diferencia de dos listas de primos menores o iguales a cada suelo.
    return ps[bisect_right(ps, x // 1):bisect_right(ps, (2*x) // 1)]


def check_dyadic():
    ps = primes(256)
    direct = [k for k in range(2, 257) if all(k % i for i in range(2, k))]
    check(ps == direct, "criba pequeña")
    grid = {Q(k, 12) for k in range(12*64 + 1)}
    for p, div, shift in product(ps, (1, 2), (-1, 0, 1)):
        x = Q(p, div) + Q(shift, 10**24)
        if x <= 128:
            grid.add(x)
    for x in sorted(grid):
        expected = [p for p in direct if x < p <= 2*x]
        found = dyadic(ps, x)
        check(found == expected, "extremos de la franja", x, expected, found)
        check(len(found) == sum(p <= 2*x for p in direct) - sum(p <= x for p in direct),
              "cardinal", x)
    return len(grid)


def root(x, k):
    """Suelo de la raíz k-ésima con comparación entera en ambos extremos."""
    lo, hi = 0, 1 << ((x.bit_length() + k - 1) // k)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**k <= x:
            lo = m
        else:
            hi = m
    check(lo**k <= x < (lo+1)**k, "raíz", k)
    return lo


def width(n):
    x = n**83
    h = root(x-1, 100) + 1
    check((h-1)**100 < x <= h**100 <= 2**100*x, "techo", n)
    return h


def check_bands():
    ps = primes(root((2**51)**43, 100))
    sizes = []
    for r in (50, 51):
        n = 2**r
        p = 2**18 if r == 50 else ps[bisect_right(ps, root(n**9, 25))]
        low, high = (root(n**k, 100) for k in (38, 43))
        s, t = dyadic(ps, p), ps[bisect_right(ps, low):bisect_right(ps, high)]
        check(n**9 <= p**25 and p**8 <= n**3, "rango de P", r)
        check((2*p)**100 <= n**38 and ((2*p == low) == (r == 50)),
              "frontera común", r)
        check(set(s).isdisjoint(t) and p < s[0] <= s[-1] <= 2*p < t[0] <= t[-1] <= n,
              "inclusión y disjunción", r)
        check(s[0]**25 > n**9 and n**38 < t[0]**100 <= t[-1]**100 <= n**43,
              "corte de potencias", r)
        # Los dos extremos se contrastan con los primos adyacentes, si existen.
        check(ps[bisect_right(ps, low)-1]**100 <= n**38, "primero de T", r)
        j = bisect_right(ps, high)
        check(j == len(ps) or ps[j]**100 > n**43, "último de T", r)
        unit = 10**12
        lower = sum(unit // q for q in t)
        check(unit <= 10*lower and lower + len(t) <= unit, "masa de T", r)
        h = width(n)
        check(len(t)**2 <= n and 40*p*len(t) <= h, "tamaño y ventana", r)
        # Estas dos pruebas deliberadamente separan hipótesis eventuales.
        check(len(s)**3 < n and n*n < D*h*p**3, "faltan el cubo y la anchura", r)
        sizes.append((p, len(s), len(t), h))
    return sizes


def check_jump():
    # A n=7 la factibilidad al añadir el 2 y el precio al quitarlo fijan P=2.
    n = 7
    a = {2: 1, 3: 0, 5: 2, 7: 4}
    ps = primes(n)
    strict = [p for p in ps if p > 2]
    sites = range(1, n+1)

    def missed(modules, choices):
        return {i for i in sites if all(i % p != choices[p] % p for p in modules)}

    def price(modules):
        return sum(max(Counter(i % p for i in sites).values()) for p in modules)

    check(not missed(ps, a) and missed(strict, a) == {1, 5}, "primo del salto")
    check(price(strict) < n <= price(ps), "precio uniforme al retirar el 2")
    check(missed(strict, a) < missed(dyadic(ps, 2), a), "universo completo")
    counts = Counter()
    for residues in product(*(range(p) for p in strict)):
        c = dict(zip(strict, residues))
        extended = {p: b + 3*p for p, b in c.items()}
        g = missed(strict, c)
        check(g == missed(strict, extended) and g, "representantes", residues)
        counts[len(g)] += 1
    # La fila larga de 3 toca ambas filas largas de 5. Con el 7 se
    # alcanzan cinco sitios a lo sumo. La elección a alcanza esos cinco.
    check(min(counts) == 2 and sum(counts.values()) == 3*5*7, "mínimo exacto", counts)
    return sum(counts.values())


def profile(modules, a, start, size):
    out = [0]*size
    for p in modules:
        for i in range((a[p]-start) % p, size, p):
            out[i] += 1
    return out


def check_average(n, p, s, t, a):
    """Cada i ve los mismos j=1,...,h. Comprobar ambos órdenes de suma."""
    h = 40*p*len(t)
    x, y = (profile(group, a, 1-h, n+h-1) for group in (s, t))
    sums = list(accumulate((u*v for u, v in zip(x, y)), initial=0))
    per_site = [sums[i+h] - sums[i] for i in range(n)]
    per_shift = [sums[h-j+n] - sums[h-j] for j in range(1, h+1)]
    mass = sum(Q(1, q) for q in s) * sum(Q(1, q) for q in t)
    kappa = Q(len(s), 80*p)
    check(all(abs(c-h*mass) <= len(s)*len(t) for c in per_site), "redondeo por sitio")
    check(sum(per_shift) == sum(per_site) >= 2*kappa*n*h, "promedio común")
    j = per_shift.index(max(per_shift)) + 1
    x, y = (profile(group, a, 1-j, n) for group in (s, t))
    check(sum(u*v for u, v in zip(x, y)) == per_shift[j-1] >= 2*kappa*n, "traslado", j)
    return h


def trimmed(x, s, mutate):
    # Mutación del mismo filtro que se contrasta con la enumeración de ternas.
    def keep(d):
        return d*d < 4*s if mutate else d*d <= 4*s

    return sum(d * max(0, d-1) * max(0, d-2) for d in x if keep(d))


def direct_triples(rows, j, n):
    # Cada terna no ordenada tiene seis órdenes. Los conjuntos usan el
    # intervalo original extendido para recoger las entradas del borde.
    counts = Counter(i for row in rows for i in row)
    eligible = {i for i, d in counts.items() if 1 <= i+j <= n and d <= isqrt(4*len(rows))}
    return 6 * sum(len(r & s & t & eligible) for r, s, t in combinations(rows, 3))


def compare_families(n, p, s):
    short = [q for q in s if 100*q <= 121*p]
    check(len(short) == 4 and len(s) == 16, "familias anidadas")
    pairs = []
    for centers in ([1]*16, [1]*4+[2]*6+[3]*6):
        a = dict(zip(s, centers))
        pair = []
        for modules in (short, s):
            x = profile(modules, a, 1, n)
            rows = [set(range(a[q], n+1, q)) for q in modules]
            count = direct_triples(rows, 0, n)
            check(count == trimmed(x, len(modules), False), "cuenta al ampliar")
            pair.append(count)
        pairs.append(tuple(pair))
    check(pairs == [(24, 0), (24, 264)], "sentidos de la variación", pairs)
    return pairs


def check_moments(n, x, y, z, w, cap, outside, beta, s, t, u, p, split, j):
    total = sum(w)
    b = Q(8*total, n)
    xy = cube = pair = loss = charge = load = missed = removed = squares = 0
    for d, e, f, v in zip(x, y, z, w):
        all_hits = d+e+f
        load += v*all_hits
        missed += v*(all_hits == 0)
        charge += v*max(0, all_hits-1)
        loss += v*max(0, d+e-1)
        pair += v*e*(e-1)
        if d*d <= 4*s:
            xy += v*d*e
            cube += v*d**3
        else:
            squares += d*d
            removed += v*d*e
    check(load <= cap < total and total+charge == load+missed, "testigo completo")
    check(loss <= charge < missed <= b*outside, "precio de huecos")
    check(pair <= b*(n*beta**2 + t*t), "segundo momento")
    check(cube <= 4*b*u + 8*total, "momento recortado")
    check(xy**3 <= cube*(pair+loss)*loss, "cruce y diagonal")
    check(squares <= 2*s**2 and removed**2 <= b*squares*(pair+total), "descarte")
    if split == 8 and j > 0:
        check(80*p*xy >= 2*s*total, "cruce con terna trasladada", j)


def check_triples(mutate):
    n, p = 576, 89
    ps = primes(n)
    universe = [q for q in ps if q > p]
    s = dyadic(ps, p)
    t = [q for q in universe if q > 2*p][:24]
    extra = sorted(set(universe) - set(s) - set(t))
    beta = sum(Q(1, q) for q in t)
    h = width(n)
    check(len(s) == 16 and len(t)**2 == n and Q(1, 10) <= beta <= 1, "bandas de prueba")
    weights = [[1]*n, [1 + i % 3 for i in range(1, n+1)]]
    caps = []
    for w in weights:
        prices = []
        for q in universe:
            prices.append(max(sum(w[r::q]) for r in range(q)))
        check(sum(prices) < sum(w) and n*max(w) <= 8*sum(w), "certificado")
        caps.append(sum(prices))
    profiles = increases = lost_sites = 0
    for split in (8, 9, 16, 1, 2):
        a = {q: 2*q + int(q in s[split:]) for q in universe}
        if split == 8:
            large_h = check_average(n, p, s, t, a)
        rows = [{i for i in range(1-h, n+1) if i % q == a[q] % q} for q in s]
        for j in range(h+1):
            x, y, z = (profile(group, a, 1-j, n) for group in (s, t, extra))
            u = trimmed(x, len(s), mutate)
            exact = direct_triples(rows, j, n)
            check(u == exact, "ternas en n =", n, "s =", len(s), "j =", j,
                  "por grados", u, "por intersecciones", exact)
            g = sum(d+e+f == 0 for d, e, f in zip(x, y, z))
            if j == 0:
                g0, u0 = g, u
            check(g <= g0+j, "borde del traslado", j)
            if split == 8:
                check(u0 == 336 <= n and (j == 0 or u == 672 > n), "cambio de tope", j)
                increases += u > n
            lost_sites += sum(d*d > 4*len(s) for d in x)
            for w, cap in zip(weights, caps):
                check_moments(n, x, y, z, w, cap, g, beta, len(s), len(t), u, p, split, j)
            profiles += 1
    check(lost_sites > 0 and increases == h, "alcance del recorte")
    return profiles, increases, lost_sites, large_h, caps, compare_families(n, p, s)


def check_scale():
    n = 2**1200
    p, t = 2**450, 2**516
    h = width(n)
    h0 = Q(n*n, D*p**3)
    b = Q(8, n)
    check(40*p*t <= h <= h0 <= n and 1_740_800*p*p <= n, "ventana grande")
    cases = 0
    for s, beta in product((2**400, 2**410), (Q(1, 10), Q(1))):
        k = Q(s, 80*p)
        side = b*(n*beta**2 + t*t)
        check(s*t <= h*(Q(s, 2*p)*beta - 2*k), "coste de redondeo")
        check(2*b*s*s*(side+1) <= k*k, "pérdida máxima del recorte")
        for bound in sorted({s**3, n}):
            target = h0*s**3/bound
            check(h0 <= target <= n and D*target*p**3*bound == n*n*s**3,
                  "coste saturado")
            charge = b*(h+target)
            cost = (4*b*bound+8)*(side+charge)*charge
            check(cost <= 20480*bound*target/n**2 < k**3, "margen estricto")
            cases += 1
    for exp in (100, 200, 300):
        m = 2**exp
        for offset in (-1, 0, 1):
            check(width(m + offset) == 2**(83*exp//100) + int(offset > 0),
                  "cambio de techo", exp, offset)
    return cases


def check_adapter():
    """Márgenes de la posible adaptación escrita, no una prueba de las curvas."""
    a = Q(501, 250)
    log_two_upper = Q(7, 10)
    e_lower = sum(Q(1, factorial(j)) for j in range(4))
    check(sum(log_two_upper**j / factorial(j) for j in range(4)) > 2,
          "control del logaritmo")
    check(2*log_two_upper < 360*(a-2), "coordenadas de la pareja")
    height = (32*a+Q(1, 50))*63/961
    check(height < Q(421, 100), "altura del múltiplo", height)
    check(Q(421, 100) + Q(1, 50) + 33*log_two_upper/360 < Q(43, 10),
          "altura del factor")
    deriv = Q(43, 10) + a + 4*log_two_upper/360
    check(deriv < Q(632, 100) and 3*Q(632, 100) + 2*log_two_upper/360 < 19,
          "numerador de curvatura")
    check(max(a+Q(25, 9), 2*a) + 2*log_two_upper/360 < 5, "recta")
    check(Q(2, 10000)+2*a/3 < Q(134, 100) and Q(2, 10000)+a < Q(201, 100),
          "determinantes")
    log_n = 1000
    check(Q(1001, 20)*log_n*10**28 < e_lower**80, "K/s")
    check(64*e_lower**80 > 50**5*log_n**5, "ternas frente a n")
    error = Q(1107, 1000*380)
    check(Q(1, 10) < Q(5, 43)-error < Q(5, 38)+error < 1, "masa efectiva")
    for c, exp in ((2, 5), (40, 25), (2*D, 45), (1_740_800, 250)):
        check(c < e_lower**exp, "ventana efectiva", c, exp)
    coefficient_sq = Q(20, 1001)*Q(4, 7)**3 / (8*D)**2
    check(coefficient_sq > Q(38, 10**14)**2, "coeficiente de H")
    return a


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="retirar la igualdad d²=4s")
    args = parser.parse_args()
    res = check_triples(args.self_test)
    if args.self_test:
        raise SystemExit("No se detectó la mutación")
    print("CONTROL_OK", "diádicas", check_dyadic(), "bandas", check_bands(),
          "elecciones", check_jump(), "perfiles", res[0], "aumentos", res[1],
          "sitios_retirados", res[2], "ventana_CRT", res[3], "precios", res[4],
          "extensiones", res[5], "escalas", check_scale(), "coordenadas", check_adapter())


if __name__ == "__main__":
    main()
