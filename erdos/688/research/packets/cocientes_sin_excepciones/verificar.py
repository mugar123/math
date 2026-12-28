#!/usr/bin/env python3
"""B-372. Controles racionales del presupuesto espectral y de la selección de dígitos."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, prod
import sys


class Violation(ValueError):
    """Falsación de una identidad o del dominio de un paso."""


def check(ok, label):
    if not ok:
        raise Violation(label)


@lru_cache(None)
def divs(n):
    return tuple(i for i in range(1, n+1) if n % i == 0)


@lru_cache(None)
def primes(n):
    return tuple(i for i in range(2, n+1) if len(divs(i)) == 2)


@lru_cache(None)
def mu(n):
    if any(n % (p*p) == 0 for p in primes(n)):
        return 0
    return (-1)**sum(n % p == 0 for p in primes(n))


@lru_cache(None)
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


@lru_cache(None)
def ram(q, t):
    return sum(h*mu(q//h) for h in divs(gcd(q, t)))


@lru_cache(None)
def kernel(w, d, t):
    # La media en un periodo vale uno.
    b = prod(primes(w))
    if t % d or gcd(t//d, b) > 1:
        return Q(0)
    return Q(d*b, phi(b))


def coefficient(w, d, b, bad):
    base = Q(mu(b), phi(b))
    if bad == 'signo':
        base = abs(base)
    return base * prod(Q(p, p-1) for p in primes(w)
                       if d % p == 0 and (bad == 'exponente' or b % p != 0))


def fourier(bad=None):
    counts = [0, 0, 0]
    for w in (2, 3, 5):
        h = prod(primes(w))
        for d in (1, 2, 3, 4, 5, 6, 8, 9, 10, 12):
            values = []
            for t in range(d*h):
                left = sum(mu(d//e)*kernel(w, e, t) for e in divs(d))
                right = sum(coefficient(w, d, b, bad)
                            *ram(b if bad == 'soporte' else d*b, t) for b in divs(h))
                check(left == right, 'inversión de Ramanujan')
                counts[0] += 1
                values.append(left)
            check(sum(values)/(d*h) == (1 if d == 1 else 0), 'constante')
            rhs = sum(phi(d*b)*coefficient(w, d, b, bad)**2 for b in divs(h))
            check(sum(v*v for v in values)/(d*h) == rhs, 'Parseval')
            counts[1] += 1
            if any(d % p == 0 for p in primes(w)):
                counts[2] += 1
    return counts


A = tuple(x for x in range(1, 107) if x % 7 not in (0, 2) and x % 11 != 3)


@lru_cache(None)
def value(w, d, z):
    return sum(kernel(w, d, z+x) for x in A)/106


def power_budget(bad=None):
    totals = [0, 0]
    for p, last in ((2, 5), (3, 3)):
        for compare in (False, True):
            period = 6*p**last
            table = []
            for z in range(period):
                v = [value(3, p**i, z)-(value(2, p**i, z) if compare else 0)
                     for i in range(last+1)]
                table.append([v[j]-v[j-1] for j in range(1, last+1)])
            for j in range(1, last+1):
                # Se fijan todos los demás restos, y j-1 dígitos de p.
                r = (6//p)*p**(j if bad == 'filtración' else j-1)
                for a in range(r):
                    check(sum(t[j-1] for t in table[a::r]) == 0, 'media condicional')
                    totals[0] += 1
            lhs = sum(max(abs(sum(v[:j])) for j in range(1, last+1))**2 for v in table)
            rhs = sum(sum(a*a for a in v) for v in table)
            check(lhs <= (0 if bad == 'máximo' else 8)*rhs, 'estimación maximal')
            totals[1] += period
    return totals


def tree(bad=None):
    tested, failures = 0, 0
    for p in (3, 5):
        for r in range(2):
            # Se fija el resto de 2 y queda la clase al dividir por p^j.
            levels = []
            for j in range(4):
                t = p**j
                vals = []
                for i in range(t):
                    z = i + t*((r-i) % 2)
                    v = value(2, t, z)
                    base = sum((x+i) % t == 0 and (x+r) % 2 != 0 for x in A)
                    check(v == Q((1 if bad == 'normalización' else t)*base*2, 106),
                          'clase por p^j')
                    vals.append(v)
                levels.append(vals)
            for i, v in enumerate(levels[:-1]):
                for a, first in enumerate(v):
                    sub = levels[i+1][a::p**i]
                    check(sum(sub) == p*first, 'refinamiento')
                    tested += 1
            ceiling = 4
            for j in range(3):
                for a, first in enumerate(levels[j]):
                    if first <= 0:
                        continue
                    target = first*Q(9, 10)
                    ids = range(a, p**3, p**j)
                    v = Q(sum(all(levels[i][u % p**i] >= target for i in range(j, 4))
                              for u in ids), len(ids))
                    failures += (v < 1)
                    if bad == 'parada':
                        v = Q(0)
                    check(first <= (1-v)*target+v*ceiling, 'parada acotada')
    return tested, failures


def local_rule(bad=None):
    # Sucesos cilíndricos. Se calcula además la probabilidad exacta.
    # El primero usa la coordenada que debe revelarse antes del lema local.
    events = [((0,), (0,)), ((0, 1), (0, 1)), ((1, 2), (0, 0)),
              ((2, 3), (1, 0)), ((1, 3), (2, 1))]
    sizes = [3, 7, 11, 13]

    def reduce(f):
        ans = []
        for support, banned in events:
            if any(k in f and f[k] != b for k, b in zip(support, banned)):
                continue
            s = tuple(k for k in support if k not in f)
            ans.append((s, Q(1, prod(sizes[k] for k in s))))
        return ans

    def potential(f):
        return sum((1 if bad == 'potencial' else 2)**len(s)*v for s, v in reduce(f))

    old = potential({})
    new = [potential({0: a}) for a in range(3)]
    gain = sum(v for s, v in reduce({}) if 0 in s)
    check(old-sum(new)/3 >= gain, 'descenso del potencial')
    branches = [a for a in (0, 1, 2) if new[a] <= old-gain/2]
    check(bool(branches), 'alguna rama buena')
    stats = []
    for a in branches:
        rest = reduce({0: a})
        check(not any(not s for s, v in rest), 'suceso ya decidido')
        for k in (1, 2, 3):
            load = sum(v for s, v in rest if k in s)
            check(load <= Q(1, 16), 'carga')
        for i, (s, v) in enumerate(rest):
            w = prod(1-2*u for j, (t, u) in enumerate(rest) if i != j and set(s) & set(t))
            check((1 if bad == 'vecinos' else 2)*v*w >= v, 'lema local')
        good = sum(not reduce(dict(enumerate((a,)+b)))
                   for b in product(*(range(n) for n in sizes[1:])))
        check(Q(good, prod(sizes[1:])) >= prod(1-2*v for s, v in rest), 'producto')
        stats.append(good)
    return stats


def exceptions(bad=None):
    """Prueba de la operación CRT, con umbrales de juguete y grupos disjuntos."""
    results = []
    for m, z, banned in ((120, 2176, (17,)), (280, 11300, (31, 37))):
        xs = range(1, m+1)
        ps = primes(m)
        primorial = prod(ps)
        sites = [x for x in xs if any((z+x) % p == 0 for p in banned)]
        large = [p for p in ps if 2*p > m]
        check(len(large) >= len(sites), 'inventario')
        assignment = dict(zip(large, sites))
        if bad == 'compartir':
            assignment = {large[0]: sites[-1]}

        def power(p):
            b = p
            while b <= m:
                b *= p
            return b

        moved, modulus = 0, 1
        for p in ps:
            h = power(p)
            a = -assignment[p] if p in assignment else z
            if bad == 'levantar' and p == 2:
                a += p
            moved += modulus*((a-moved)*pow(modulus, -1, h) % h)
            modulus *= h
        check(all((moved-z) % power(p) == 0 for p in ps if p not in assignment),
              'conservación de potencias')
        check(all(any((moved+x) % p == 0 for p in assignment) for x in sites),
              'cobertura completa')

        def groups(shift):
            return {d: {x for x in xs if (shift+x) % d == 0
                        and gcd((shift+x)//d, primorial) == 1} for d in range(1, (m+1)//2)}

        before, after = groups(z), groups(moved)
        check(all(before[p] and not after[p] for p in banned), 'extinción')
        lost = [x for d in before for x in before[d]-after[d]]
        check(len(set(lost)) == len(lost) <= 2*len(sites), 'pérdidas disjuntas')
        check(all(any((moved+x) % p == 0 for p in assignment) for x in lost),
              'localización de pérdidas')
        results.append((len(sites), len(lost), sum(len(before[p]) for p in banned)))
    return results


def thresholds(bad=None):
    s, u, h = Q(3, 20), Q(582, 1000), Q(8, 3)
    a = (1-u)/h
    check(s < a == Q(15675, 100000), 'corte crítico')
    x = Q(491 if bad == 'corte' else 489, 1000)
    c = (1 - 2*x)/(3*(1-x))
    check(c > Q(1, 80), 'integración')
    return str(a), str(c)


CASES = [(fourier, 'signo exponente soporte'), (power_budget, 'filtración máximo'),
         (tree, 'normalización parada'), (local_rule, 'potencial vecinos'),
         (exceptions, 'compartir levantar'), (thresholds, 'corte')]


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
            raise RuntimeError('No se detectó la perturbación de ' + bad)
    print('VIOLATION:', ', '.join(labels))
    return 10


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
