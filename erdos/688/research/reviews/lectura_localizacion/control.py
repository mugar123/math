"""B-249. Contraste independiente con enteros e intervalos racionales."""

import argparse
import sys
from bisect import bisect_right
from fractions import Fraction as Q
from functools import cache, reduce
from itertools import product
from math import factorial, isqrt, prod
from operator import or_


def need(condition, message):
    if not condition:
        print("VIOLATION:", message, file=sys.stderr)
        raise SystemExit(10)


@cache
def log_unit(t):
    """Encierra log t con 20 términos de 2 atanh z y resto geométrico."""
    need(1 <= t <= 2, f"mantisa fuera de intervalo, t={t}")
    z = Q(t - 1, t + 1)
    lo = 2 * sum(z**i / i for i in range(1, 41, 2))
    return lo, lo + 2 * z**41 / (41 * (1 - z*z))


@cache
def log_bounds(x):
    need(x >= 1, f"argumento de log, x={x}")
    t, k = Q(x), 0
    while t > 2:
        t /= 2
        k += 1
    lo, hi = log_unit(t)
    left, right = log_unit(2)
    return lo + k*left, hi + k*right


def constants():
    # La cola que empieza en 1/17! tiene razones a lo sumo 1/18.
    e0 = sum(Q(1, factorial(i)) for i in range(17))
    e1 = e0 + Q(18, 17 * factorial(17))
    a0, a1 = 1/e1, 1/e0
    l0, l1 = log_bounds(2)
    d0, d1 = 3 + 2*l0, 3 + 2*l1
    need(Q(11923, 1000) < e0*d0 < e1*d1 < Q(11924, 1000) and
         Q(5772, 1000) < d0+2*l0 < d1+2*l1 < Q(5773, 1000), "constantes finitas")
    need(Q(4386, 1000) < d0 < d1 < Q(4387, 1000) and
         Q(4754, 1000) < d0+a0 < d1+a1 < Q(4755, 1000),
         "margen de las constantes eventuales")
    need(0 < Q(103638, 10**6) < 3*a0-1 <= 3*a1-1 < Q(10364, 10**5) < Q(3, 20),
         "dominio de Pass.power_scale")
    need(e1 < Q(11, 4) and Q(11, 4)**15 < 4_000_000, "cubo para K=5")
    budget = Q(1, 4_000_000 * 20_000_000_000)
    need(budget == Q(1, 8*10**16) and budget > Q(1000, 10**20),
         "precio por hueco en la transferencia")
    # Para el coeficiente variable de EdgeCoeff se compara en logaritmos.
    h = Q(1, 2*10**13)
    need(log_bounds(h / Q(32, 10**21))[1] < 3*(d0+a0) <= 3*(d1+a1) <
         log_bounds(h / Q(319, 10**22))[0], "coeficiente de EdgeCoeff")
    return (a0, a1), (d0, d1), (e0*d0, e1*d1)


def lower_cases(alpha, d, k, direct_only):
    """Prueba el paso al corte efectivo, sin enumerar los primos hasta 2^j."""
    a0, a1 = alpha
    d0, d1 = d
    k0, k1 = k
    counts = [0, 0, 0]
    for j in range(1, 97):
        l0, l1 = log_bounds(2**j)
        x0, x1 = a0 - k1/l0, a1 - k0/l1
        if x1 <= 0:
            counts[0] += 1
            continue
        need(x0 > 0, f"signo sin resolver en 2^{j}")
        if j == 47:
            need(Q(18, 10000) < x0 <= x1 < Q(19, 10000) and
                 k1*x1 < Q(23, 1000) < Q(1613, 1000) < a0*d0 and
                 a0**2*l0-d1 > Q(22, 1000), "márgenes en 2^47")
        if direct_only or x0 >= a1**2:
            # El certificado directo pide (alpha-x)xL = Kx >= alpha D.
            need(k1*x1 >= a0*d0, f"n=2^{j}, el corte directo tiene K a < α D")
            need(k0*x0 >= a1*d1, f"margen directo sin resolver en 2^{j}")
            counts[2] += 1
        else:
            need(x1 < a0**2 and a0**2*l0 > d1, f"corte auxiliar en 2^{j}")
            counts[1] += 1
    need(counts == [46, 27, 23], f"regímenes de la cota inferior {counts}")
    return counts


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]


def mass(ps):
    return sum((Q(1, p) for p in ps), Q(0))


def bands(alpha, d):
    intervals = rows = 0
    for n in range(2, 33):
        ps = primes(n*n)
        prefixes = {}
        l0, l1 = log_bounds(n)
        for r in range(-12, 25):
            # Dos rutas a p <= n^(r/12). Una pasa por el suelo natural.
            target, scale = n**max(r, 0), n**max(-r, 0)
            floor = bisect_right(range(n*n+1), target, key=lambda x: x**12 * scale) - 1
            small = [p for p in ps if p**12 * scale <= target]
            need(small == [p for p in ps if p <= floor], f"suelo n={n}, r={r}")
            prefixes[r] = mass(small)
            tail = [p for p in ps if floor < p <= n]
            a = Q(r, 12)
            need(n**(max(r, 0)*len(tail)) <= prod(tail)**12 <= 4**(12*n),
                 f"precio de los techos n={n}, r={r}")
            cap = 0
            for p in tail:
                sizes = [sum(i % p == b for i in range(1, n+1)) for b in range(p)]
                need(sum(sizes) == n and max(sizes) == (n+p-1)//p and
                     min(sizes) == n//p, f"representantes n={n}, p={p}")
                cap += max(sizes)
                rows += p
            need(cap <= n*mass(tail) + len(tail), f"coste n={n}, r={r}")
            if cap >= n and a > 0:
                slope = a - alpha[0] - Q(len(tail), n)*a
                need(slope*(l1 if slope >= 0 else l0) <= d[0],
                     f"cota necesaria n={n}, r={r}")
        for u in range(1, 25):
            for v in range(u, 25):
                s = prefixes[v] - prefixes[u]
                b0, b1 = log_bounds(Q(v, u))
                need(max(s-b0, b1-s) * Q(u, 12) * l1 <= d[0],
                     f"error de masa n={n}, u={u}/12, v={v}/12")
                intervals += 1
    return intervals, rows


def lower_endpoint(d):
    # n=2, u=1/1024, v=1. Al mover el denominador a vL falla (4)
    # incluso con el D absoluto de esta ficha.
    left = [p for p in primes(2) if p**1024 > 2]
    s = mass(left)
    l0, l1 = log_bounds(2)
    b0, b1 = log_bounds(1024)
    need(s == Q(1, 2) and (b1-s)*l1/1024 < d[0] and (b0-s)*l0 > d[1],
         "denominador uL frente a vL")


def mixture(n, before):
    """Las filas se indexan por el residuo en 0, ..., p-1."""
    if n == 3:
        return {2: [0, 1], 3: [0, 0, 1]}
    if n in (19, 20):
        # Testigo para 20. Al omitir el último sitio sirve también para 19.
        numerators = {
            3: {1: 1265, 2: 1045},
            5: {0: 892, 1: 312, 2: 342, 3: 672, 4: 92},
            7: {1: 600, 2: 105, 3: 160, 4: 960, 5: 105, 6: 380},
            11: {3: 990, 5: 140, 6: 770, 7: 410},
            13: {2: 825, 3: 495, 5: 135, 6: 855},
            17: {1: 140, 7: 300, 12: 1870},
            19: {9: 2120, 14: 190},
        }
        return {p: [Q(row.get(i, 0), 2310) for i in range(p)]
                for p, row in numerators.items()}
    mix = {p: [Q(1, p)]*p for p in before}
    if n == 23:
        mix[3] = [Q(t, 21) for t in (5, 8, 8)]
        mix[23] = [Q(int(i in range(3, 22, 3)), 7) for i in range(23)]
    return mix


def fractional_jumps(alpha, d, k):
    """Para el corte P, mezcla al reponer P y certificado al excluirlo."""
    short_weights = {
        4: (1, 2),
        13: (0, 1, 1, 2, 2, 2, 2),
        14: (0, 1, 1, 1, 2, 2, 2),
        15: (0, 0, 1, 1, 2, 2, 2, 2),
        16: (0, 0, 1, 1, 1, 2, 2, 2),
        17: (0, 1, 1, 2, 2, 3, 3, 3, 3),
        18: (1, 1, 1, 2, 2, 3, 3, 3, 3),
        21: (11, 14, 16, 19, 22, 24, 27, 30, 30, 30, 25),
    }
    tests = choices = 0
    for n in range(2, 24):
        pstar = 1 if n in (2, 4) else 3 if n in (19, 20, 23) else 2
        need(pstar == 1 or pstar in primes(n), f"primo de frontera n={n}")
        after = [p for p in primes(n) if p > pstar]
        # En 22 los mismos primos que en 21 permiten prolongar por cero.
        size = 21 if n == 22 else n
        half = short_weights.get(size, (1,)*((size+1)//2))
        w = half + half[:size//2][::-1] + (0,)*(n-size)
        cost = sum(max(sum(w[j::p]) for j in range(p)) for p in after)
        need(len(w) == n and min(w) >= 0 and cost < sum(w), f"certificado n={n}")
        if n in (20, 21):
            odd = primes(n)[1:]
            need(sum((n+p-1)//p for p in odd) == n+2 and
                 mass(odd) == Q(4633919, 4849845), f"datos comunes n={n}")
        if n == 21:
            need((cost, sum(w)) == (467, 471), "separador en 21")
        if pstar > 1:
            before = [pstar, *after]
            mix = mixture(n, before)
            need(sorted(mix) == before and all(
                len(row) == p and min(row) >= 0 and sum(row) == 1
                for p, row in mix.items()), f"mezcla n={n}")
            loads = [sum(mix[p][i % p] for p in before) for i in range(1, n+1)]
            need(min(loads) >= 1 and sum(loads) <= n*mass(before) + len(before),
                 f"carga n={n}")
            if n in (3, 19, 20, 23):
                need(mass(before) < 1, f"necesidad falsa de masa uno en n={n}")
            if n in (19, 20):
                need(set(loads) == {Q(331, 330)}, f"carga no uniforme n={n}")
        l0, l1 = log_bounds(n)
        b0, b1 = log_bounds(pstar)
        need(alpha[1]*l1-k[0] <= b0 <= b1 <= alpha[0]*l0+d[0]+log_bounds(4)[0],
             f"localización de log P en n={n}")
        tests += 1
        if n <= 16:
            # Un bit por sitio. Se conserva una elección por primo.
            masks = [[sum(1 << (i-1) for i in range(1, n+1) if i % p == r)
                      for r in range(p)] for p in primes(n)]
            best = 0
            for selected in product(*masks):
                best = max(best, reduce(or_, selected, 0).bit_count())
                choices += 1
            need(best < n or pstar > 1, f"implicación entera en n={n}")
            if n in (2, 3, 4, 6):
                need(best == {2: 1, 3: 3, 4: 3, 6: 5}[n], f"máximo entero n={n}")
    return tests, choices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="omitir el corte auxiliar de la cota inferior")
    args = parser.parse_args()
    alpha, d, k = constants()
    cases = lower_cases(alpha, d, k, args.self_test)
    lower_endpoint(d)
    intervals, rows = bands(alpha, d)
    tests, choices = fractional_jumps(alpha, d, k)
    print("CONTROL_OK franjas", intervals, "clases", rows, "supremos", tests,
          "elecciones", choices, "ramas", *cases)


if __name__ == "__main__":
    main()
