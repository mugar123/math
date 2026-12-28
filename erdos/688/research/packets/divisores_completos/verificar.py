#!/usr/bin/env python3
"""B-374. Valores certificados del perfil y controles finitos independientes del límite."""

from collections import Counter
from functools import lru_cache
import sys
# Límites de logaritmos, rho y momentos adaptados de B-367, §4.
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, prod


class Violation(ValueError):
    pass


def check(ok, s):
    if not ok:
        raise Violation(s)


def logbounds(x):
    """Serie de artanh con resto geométrico, para 1 ≤ x ≤ 4."""
    check(1 <= x <= 4, "argumento de logaritmo")
    v = (x-1)/(x+1)
    n = 36
    low = 2*sum(v**j/j for j in range(1, 2*n, 2))
    return low, low+2*v**(2*n+1)/((2*n+1)*(1-v*v))


def expminus():
    n = 4096
    gl = Q(5772157, 10000000)
    check(sum(Q(1, i) for i in range(1, n+1))
          - 12*logbounds(Q(2))[0] - Q(1, 2*(n+1)) < gl, "constante de Euler")
    val = Q("0.561459")
    check(val < sum((-gl)**i/factorial(i) for i in range(12)), "producto de Mertens")
    return val


def rho(H):
    """ρ(H) = 1-log H + integral de log(1+t)/(2+t) de 0 a H-2."""
    check(2 <= H <= 3, "rango de rho")
    z = (H-2)/H
    n = 24
    value = sum(2*z**k/k*sum(Q(1, j) for j in range(1, k, 2))
                for k in range(2, n+1))
    ll, lu = logbounds(H)
    return 1-lu+value, 1-ll+value+2*z**(n+1)/(1-z)


def moments(H, last):
    """Intervalos para la integral de y^k ρ(y) entre 0 y H, sin normalización."""
    R = H-1
    rl, ru = rho(H)
    x, y = logbounds(R)

    def I(j, logarithm):
        q = j+1
        return (R**q*(1-logarithm)+(R**q-1)/q)/q

    def J(k, end, logarithm):
        return (H**(k+1)*end+sum(comb(k, j)*I(j, logarithm) for j in range(k+1)))/(k+1)
    values = [(J(k, rl, y), J(k, ru, x)) for k in range(last+1)]
    check(all(0 < l <= u for l, u in values), "momentos positivos")
    return values



@lru_cache(None)
def values():
    a, c = Q("0.582"), Q("0.15675")
    e = expminus()
    vals = []
    for v in [Q(0), Q("0.08"), Q("0.09"), Q("0.15")]:
        u = 1-v
        h = (u-a)/c
        check(Q("1.70") < h <= Q(8, 3), "rango")
        if h >= 2:
            coeffs = [l for l, _ in moments(h, 15)]
        else:
            lu = logbounds(h)[1]
            coeffs = [(h**q*(1-lu)+(h**q-1)/q)/q for q in range(1, 17)]
        vals.append(e*sum(x*(c/u)**k/u for k, x in enumerate(coeffs)))
    return vals


def thresholds(bad=None):
    a, c = Q("0.582"), Q("0.15675")
    r = 1-logbounds(Q(5, 3))[1]
    if bad == 'curvatura':
        r /= 2
    check(r*Q(3, 8)/(c*c*a) > (a**-2-1)/c, 'concavidad')
    x, y, z, w = values()
    check(min(x, w) > Q('1.162' if bad == 'primero' else '1.16125'), 'primer umbral')
    check(min(y, z) > Q('1.205' if bad == 'segundo' else '1.203'), 'segundo umbral')
    check(7*c > 1 and Q('0.151')+Q('0.002') < c, 'escalas')
    return [int(v*10**9) for v in (x, y, z, w)]

@lru_cache(None)
def primes(n):
    return tuple(i for i in range(2, n+1) if all(i % a for a in range(2, i)))


def ordered(bad=None):
    """El exponente de un primo permite llenar una matriz con márgenes dados."""
    def tau(e, k):
        return comb(e+k-1, e)
    vals = []
    for k in range(2, 7):
        x = k if bad == 'matriz' else k*k
        for e in range(21):
            a = tau(e, k)**2
            b = tau(e, x)
            check(a <= b, 'comparación de momentos')
            vals.append(a == b)
    return len(vals), sum(vals)


def progressions(bad=None):
    """Expansión antes y después de separar g, con todos los restos de cada módulo."""
    m, h = 370, 432
    ps = [5, 7, 11, 13]
    masks = [(prod(p for j, p in enumerate(ps) if i >> j & 1),
              (-1)**i.bit_count()) for i in range(1 << len(ps))]
    count, checks = 0, 0
    for q in (1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 32, 36, 48, 54, 72):
        for r in range(q):
            g = gcd(r, q)
            a, b = h//g, (h+m)//g
            actual = sum(x % q == r and gcd(x, prod(ps)) == 1
                         for x in range(h+1, h+m+1))
            den = q if bad == 'módulo' else q//g
            total = 0
            for d, sign in masks:
                c = r//g * pow(d, -1, den) % den
                total += sign * ((b//d-c)//den - (a//d-c)//den)
                checks += 1
            check(actual == total, 'clase al dividir')
            count += 1
    return count, checks


def characters(bad=None):
    """Ortogonalidad en las unidades de módulo ocho para tres variables."""
    q = 8
    units = [1, 3, 5, 7]
    inv = {1: (0, 0), 3: (0, 1), 5: (1, 0), 7: (1, 1)}

    def chi(a, b, x):
        if not x % 2:
            return 0
        u, v = inv[x % q]
        return (-1)**(a*u+b*v)

    sets = [list(range(20, 50)), list(primes(97)[6:]), list(primes(149)[10:])]
    hist = Counter(t*p*r % q for t, p, r in product(*sets))
    chars = [(a, b) for a, b in product((0, 1), repeat=2)]
    if bad == 'carácter':
        chars = chars[:1]
    val = {e: [sum(chi(*e, x) for x in s) for s in sets] for e in chars}
    for r in units:
        check(len(units)*hist[r] == sum(prod(w)*chi(*e, r) for e, w in val.items()),
              'ortogonalidad')
    for j in (1, 2):
        check(sum(w[j]**2 for w in val.values()) <= 2*max(sets[j])**2, 'segundo momento')
    return [hist[r] for r in units]


def conditioning(bad=None):
    """Primos sorteados 5 y 7, primo prefijado 3, primer corte K=2."""
    trials, successful = 0, 0
    for d in (1, 2, 3, 4, 5, 6, 7, 9, 10, 15, 21, 25, 35, 49, 75):
        for h in (112, 147):
            for z in range(0, 2*d):
                if (z-h) % gcd(3**4, d):
                    continue
                chosen = [x for x in range(1, 110) if (x+z) % d == 0
                          and (x+z)//d % 2 and (x+h) % (3*gcd(d, 3**4))
                          and x % 11 != 3 and (x+h) % 13]
                # Levantar z+d*j, conservando el dígito siguiente en 2 y 3.
                lifts = [j for j in range(0, 2*3*5*7, 2)
                         if (z+d*j-h) % (3*gcd(d, 3**4)) == 0]
                check(len(lifts) == 35, 'número de levantamientos')
                for x in chosen:
                    n = 0
                    for j in lifts:
                        y = (x+z+d*j)//d
                        check(y % 2 and y % 3, 'condiciones previas')
                        n += bool(y % 5 and y % 7)
                    check(n == (30 if bad == 'dígito' and d % 5 == 0 else 24), 'dígito tras dividir')
                    successful += 1
                trials += 1
    return trials, successful


def marginal(bad=None):
    trials = 0
    for d in (5, 25, 35, 55, 125, 175):
        m = 7*d+3
        counts = Counter(h % d for h in range(m, 2*m))
        weight = Q(d, m)
        check(max(counts.values())*weight <= 1+(0 if bad == 'redondeo' else weight), 'marginal')
        trials += 1
    return trials


CASES = [(thresholds, 'curvatura primero segundo'), (ordered, 'matriz'),
         (progressions, 'módulo'), (characters, 'carácter'),
         (conditioning, 'dígito'), (marginal, 'redondeo')]


def main(args):
    if args not in ([], ['--self-test']):
        return 2
    data = [fn() for fn, _ in CASES]
    if not args:
        print('CONTROL_OK', *data)
        return 0
    labels = []
    for fn, names in CASES:
        for bad in names.split():
            try:
                fn(bad)
            except Violation:
                labels.append(bad)
                continue
            raise RuntimeError('No se detectó la alteración de ' + bad)
    print('VIOLATION:', ', '.join(labels))
    return 10


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
