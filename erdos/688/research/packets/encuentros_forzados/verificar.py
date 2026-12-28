#!/usr/bin/env python3
"""B-378. Comprobaciones de identidades enteras y márgenes de los exponentes."""

import argparse
from fractions import Fraction as Q
from itertools import product
from math import gcd


class Violation(ValueError):
    pass


def check(condition, name):
    if not condition:
        raise Violation(name)


def scales(bad=False):
    a = Q(368, 1000)
    b = Q(52, 100) if bad else Q(501, 1000)
    k, m = 1 - b, 1 - a - b
    t, d = k/2, b + k/2
    ell, j = Q(1, 10000), Q(2501, 10000)
    check(3*a > 1 and 2*b > 1 and k < 2*a, "escalas")
    check(0 < m < t < min(a, 2*m) and k < 4*m, "escalas")
    check(max(1 + ell, d + j) + ell < 2*b and 1 - d + ell < j < a, "escalas")
    return 2 + 2*t - 2*a


def matrices(bad=False):
    # Dos supresiones diferentes en filas con al menos una coincidencia.
    primes = (11, 13, 17, 19, 23)
    mult = (3, 5, 7)
    count = diag = 0
    for size, shift in product((48, 71, 122), range(7)):
        xs = [[i for i in range(size) if (i - shift*shift) % p == 0
               and (i+3*p) % 7 != 2] for p in primes]
        ys = [[i for i in range(size) if (i - shift*shift) % p == 0
               and (i+2*p) % 5 != 3] for p in primes]
        for s, u in product(range(len(primes)), repeat=2):
            if s == u:
                continue
            x, y = xs[s], ys[u]
            same = len(set(x) & set(y))
            check(same <= 1, "interseccion")
            diag += same
            left = sum(t for i, j, t in product(x, y, mult)
                       if i != j and (i-j) % (2*t) == 0)
            right = 0
            for b in (0, 1):
                aa = [i for i in x if i % 2 == b]
                bb = [i for i in y if i % 2 == b]
                right += len(mult)*len(aa)*len(bb)
                right += sum(t*int((i-j) % t == 0)-1
                             for i, j, t in product(aa, bb, mult))
            if not bad:
                right -= same*sum(mult)
            check(left == right, "diagonal")
            count += 1
    check(diag > 0, "casos")
    return count


def lifts(bad=False):
    count = 0
    for t, u in product((3, 5, 7), repeat=2):
        a, b = 13*t, 17*u
        g = gcd(a, b)
        actual = {(h, j) for h, j in product(range(a), range(b))
                  if abs(a*j-b*h) <= 23 and gcd(a, h) == gcd(b, j) == 1}
        expected = set()
        for k in range(-23//g, 24//g+1):
            if abs(k*g) > 23:
                continue
            base = (-k*pow(b//g, -1, a//g)) % (a//g)
            for i in range(1 if bad else g):
                h = base+i*(a//g)
                j = (g*k+b*h)//a
                if 0 <= j < b and gcd(h, a) == gcd(j, b) == 1:
                    expected.add((h, j))
        check(actual == expected, "elevaciones")
        count += len(expected)
    return count


def phase(x):
    return x - (x.numerator // x.denominator)


def geometry(bad=False):
    a, b = 303, 515
    n = 4139
    h = (-pow(b, -1, a)) % a
    j = (1+b*h)//a
    count = cuts = 0
    for i, l, c, d, z in product((-2, 2, 4), (-2, 2), (1257, 1471),
                                  (1627, 1771), range(1, 21)):
        x, y = c+i*a, d+l*b
        theta = Q(h, a)+Q(1, 2*a*b)
        rho = Q(z, 21)
        U, V = n*(theta-Q(h, a)), n*(theta-Q(j, b))
        check((U-V)*a*b/n == a*j-b*h, "arcos")
        f = [phase(theta*w+rho) for w in (x, y, c, d)]
        if any(min(u, 1-u) < Q(1, 10) for u in f):
            continue
        heights = [theta*w+rho-u for w, u in zip((x, y, c, d), f)]
        check(heights[0]-heights[2] == i*h and heights[1]-heights[3] == l*j,
              "pasos")
        A, C = x-y, c-d
        first, second = heights[0]-heights[1], heights[2]-heights[3]
        k = A*second-C*first
        check(i*(a*first-h*A)-k == l*(b*first-j*A), "red")
        cuts += int((i*(a*first-h*A)-k) % (l*b) != 0)
        right = (C-A)*(f[0]-f[1])+A*(U*(x-c)-V*(y-d))/n
        check(k == (-right if bad else right), "orientacion")
        count += 1
    check(cuts > 0 and count > 0, "casos")
    return count, cuts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        failed = []
        for fn, want in ((scales, "escalas"), (matrices, "diagonal"),
                         (lifts, "elevaciones"), (geometry, "orientacion")):
            try:
                fn(True)
            except Violation as exc:
                check(str(exc) == want, "causa")
                failed.append(want)
            else:
                raise Violation("control no detectado")
        print("VIOLATION:", *failed)
        return 10
    print("CONTROL_OK", "potencia", scales(), "columnas", matrices(),
          "elevaciones", lifts(), "orientacion_y_divisor", *geometry())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
