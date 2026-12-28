#!/usr/bin/env python3
"""B-369. Ensayos de la partición de los desplazamientos y los márgenes exactos."""

from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt
import sys


class Violation(ValueError):
    """Una relación necesaria se ha roto."""


def check(ok, label):
    if not ok:
        raise Violation(label)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def count_blocks(bad):
    # La partición es válida para cualquier subconjunto de los primos
    # hasta M^(3/5). Se ensaya en ese dominio mayor para que no sea vacía.
    rows = [0, 0, 0, 0]
    for m in (1, 3, 5, 9, 17, 27, 32, 45, 80):
        primes = tuple(p for p in range(2, m+1) if p**5 <= m**3 and prime(p))
        univ = range(1, m+1)
        for x in (0, (m+1)//2, m):
            for t in (1, 2, 3, m//2+1, 2*m+1):
                def block(v, allow):
                    return {h for h in univ if (x + m + h) % v == 0 and
                            all((x + m + h)//v % p != 0 for p in primes if p not in allow)}

                a, b = Q(x+m, t), Q(x+2*m, t)
                right = {p*t-x-m for p in range(int(a)+1, int(b)+1) if prime(p)}
                if t**5 <= m**2:
                    rows[0] += 1
                    check(right <= block(t, ()), "ventana")
                for i, p in enumerate(primes):
                    small = primes[:i]
                    grown = primes[:i+1]
                    old = block(t, small)
                    div = block(t*(p+1 if bad == 'paso' else p), grown)
                    total = block(t, grown)
                    rows[1] += 1
                    rows[2] += len(old)
                    rows[3] += len(div)
                    check(not old & div and old | div == total, "partición")
    return rows


def translations(bad):
    # Dos escalas de primos elegidas enteramente dentro de la parte baja.
    total = [0, 0, 0]
    for m in (11, 25, 32, 49, 63):
        primes = [p for p in range(2, m+1) if p**5 <= m**3 and prime(p)]
        for cut in (0, 2, 3, len(primes)):
            small, mid = primes[:cut], primes[cut:]
            for step in (1, 3, 4):
                free = [x for x in range(1, m+1) if x % step == 0]
                by_h = [[x for x in free if all((x+m+h) % p for p in mid)]
                        for h in range(1, m+1)]
                by_x = [[h for h in range(1, m+1) if all((x+m+h) % p for p in mid)]
                        for x in free]
                hit_count = sum(map(len, by_x))
                best = max(by_h, key=len)
                h = 1 + by_h.index(best)
                check(hit_count == sum(map(len, by_h)) <= m * len(best), "traslado")
                for p in mid:
                    omitted = (m+h)*(p-1) % p
                    if bad == 'residuo':
                        omitted = (omitted+1) % p
                    check(all(x % p != omitted for x in best), "clase intermedia")
                goal = Q(len(best))
                for p in small:
                    freq = [sum(x % p == r for x in best) for r in range(p)]
                    r = freq.index((max if bad == 'clase' else min)(freq))
                    best = [x for x in best if x % p != r]
                    goal *= Q(p-1, p)
                    check(len(best) >= goal, "fracción conservada")
                check(all(len({x % p for x in best}) < p for p in primes), "omisión")
                total[0] += 1
                total[1] += hit_count
                total[2] += len(best)
    return total


def recurrence(bad):
    def score(l, x, v):
        return l*l + l*x - 11*((x-l/25)**2 + v)
    total = 0
    for p, y, x, l, v in product((2, 3, 5, 37, 127), (1, 2, 9), (0, 3, 19, 50),
                                (1, 7, 100000), (0, 1, 39)):
        y, x, l, v = map(Q, (y, x, l, v))
        mu = y/(p-1)
        w = v + (p-1 if bad == 'varianza' else p)*mu**2
        check(p*score(l, x+mu, w) == (p-1)*score(l, x, v) + score(l, x+y+mu, w),
              "identidad")
        total += 1
    k = 10 if bad == 'signo' else 11
    check(1 + Q(2, 5) <= k*Q(9, 25)**2 and 2*k*Q(9, 25) >= 1, "barrera a la derecha")
    base = Q(999, 1000)
    goal = Q(1022 if bad == 'margen' else 1021, 1000)
    # El polinomio de la cota inferior, evaluado alrededor de L=100000.
    def rem(l):
        u, t = Q(l, 25), Q(l)
        return base*(t*t+t*(u-3)-11*(25+(u+1)*(u+5))) - goal*t*t
    r0, r1, r2 = map(rem, (100000, 100001, 100002))
    top = (r2-2*r1+r0)/2
    check(min(top, r1-r0-top, r0) > 0, "minoración")
    check(Q(9998, 10000)*30002 <= Q(9999, 10000)*30000, "logaritmo de ventana")
    check(Q(9998, 10000)*3-2*Q(10001, 10000) >= base, "diferencia de contadores")
    return total, str(top), str(r0)


def constants(bad):
    upper = Q(102, 100)
    gain = Q(1021, 1000)
    delta = Q(1, 1020 if bad == 'ocupación' else 1021)
    check(gain*(1-delta) >= upper, "densidad insuficiente")
    floor = Q(98 if bad == 'diámetro' else 99, 100)
    check(floor*Q(999, 1000)*upper > 1, "inversión del diámetro")
    u = Q(46, 125)
    e0 = sum(Q(1, factorial(k)) for k in range(13))
    e1 = e0 + Q(14, 13 * factorial(13))
    check(1/e0 < u < Q(3, 8), "corte")
    ratio = Q(3, 8)/u
    check(ratio == Q(375, 368), "cociente")
    z = Q(367872 if bad == 'decimal' else 367873, 1000000)
    log_low = 1 - 1/ratio
    check(1/(e0*(1+delta*log_low)) < z < 1/e1, "valor decimal")
    return str(delta), str(log_low), str(z)


def run(bad):
    return count_blocks(bad), translations(bad), recurrence(bad), constants(bad)


def main(args):
    if not args:
        print("CONTROL_OK", *run(None))
        return 0
    if args != ["--self-test"]:
        return 2
    # Si hay una rotura en la entrada sana, no cuenta como mutación detectada.
    run(None)
    labels = "paso residuo clase varianza signo margen ocupación diámetro decimal".split()
    for label in labels:
        try:
            run(label)
        except Violation:
            continue
        raise RuntimeError("no se detectó la alteración de " + label)
    print("VIOLATION:", ", ".join(labels))
    return 10


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
