#!/usr/bin/env python3
"""B-363. Contrastes enteros de un divisor fijo y del mínimo de la unión."""
import argparse
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, isqrt, prod


class Violation(ValueError):
    pass


def check(ok, msg):
    if not ok:
        raise Violation(msg)


def primes(m):
    return [p for p in range(2, m+1) if all(p % i for i in range(2, isqrt(p)+1))]


def value(roots, z):
    return abs(prod(z-x for x in roots))


def divisor(roots, start=0):
    return gcd(*(value(roots, z) for z in range(start, start+len(roots)+1)))


def order(n, p):
    check(n > 0 and p >= 2, "orden fuera de dominio")
    i = 0
    while n % p == 0:
        i += 1
        n //= p
    return i


def powerset(m):
    for bits in range(1 << m):
        yield tuple(x+1 for x in range(m) if (bits >> x) & 1)


def valuations(bad=None):
    counts = [0]*5
    for m in range(13):
        for roots in powerset(m):
            counts[0] += 1
            g = divisor(roots)
            check(g > 0 and factorial(m) % g == 0, "evaluación en cero")
            check(g == divisor(roots, -m-2), "raíces negativas o ceros")
            if m and len(roots) == m:
                check(g == factorial(m), "intervalo completo")
            for p in primes(m+2):
                counts[1] += 1
                u = order(g, p)
                bins = [sum(x % p == r for x in roots) for r in range(p)]
                v = min(bins)
                check(u >= v and (u == 0) == (v == 0), "cota por la clase de mínimo")
                if u != v:
                    counts[2] += 1
                if m < p*p or bad == "igualdad":
                    counts[3] += 1
                    check(u == v, "la igualdad necesita hipótesis")
                    r = bins.index(v)
                    check(v < p, "ocupación de la clase mínima")
                    z = next(i for i in range(r, p*p, p) if i not in roots)
                    check(z < p*p and order(value(roots, z), p) == v,
                          "el levantamiento debe alcanzar el mínimo")
                    if max(bins) >= p:
                        counts[4] += 1
    check(counts[2] and counts[4], "faltan ejemplos de frontera")
    return counts


def in_band(m, a, b, bad=None):
    return tuple(p for p in primes(m)
                 if p**a.denominator >= m**a.numerator+(0 if bad == "corte" else 1)
                 and p**b.denominator <= m**b.numerator-(1 if bad == "extremo" else 0))


def minimization(bad=None):
    tests = [0, 0, 0, 0, 0]
    for m in range(1, 13):
        universe = set(range(1, m+1))
        vals = [(m-len(t), divisor(t)) for t in powerset(m)]
        P = primes(m)
        for i in range(len(P)+1):
            for j in range(i, len(P)+1):
                band = P[i:j]
                tests[0] += 1
                costs = [s + sum(order(g, p) for p in band) for s, g in vals]
                panel = []
                for v in product(*(range(p) for p in band)):
                    tests[1] += 1
                    touched = {x for x in universe if any(x % p == r for p, r in zip(band, v))}
                    panel.append(len(touched))
                    g = divisor(tuple(universe-touched))
                    check(all(g % p for p in band), "clase ya completa")
                check(min(panel) == min(costs), "mínimo exacto")
                if band and band[0]**2 <= m:
                    tests[2] += 1
                    # Se enumeran las raíces T, con S = I \\ T. El último T es I.
                    empty = costs[0] if bad == "vacío" else costs[-1]
                    zero = sum(order(factorial(m), p) for p in band)
                    check(vals[-1][0] == 0 and empty == zero, "coste de S vacío")
                    check(min(panel) < empty, "el vacío no minimiza")
                    tests[3] += 1
                    if costs[0] != empty:
                        tests[4] += 1
        for a, b in ((Q(0), Q(1)), (Q(1, 2), Q(1)), (Q(2, 3), Q(3, 4))):
            band = in_band(m, a, b, bad)
            # Distinto cálculo de los dos cortes. Se comparan potencias con
            # el mismo denominador común, incluso en los casos de igualdad.
            base = a.denominator*b.denominator
            target = tuple(p for p in P if m**int(a*base) < p**base <= m**int(b*base))
            check(target == band, "error en la franja")
    return tests


def threshold(bad=None):
    e_low = sum((Q(1, factorial(j)) for j in range(10)), Q())
    eps = Q(10504, 100000)
    rate = Q(3, 4) + (0 if bad == "margen" else Q(1, 10000))
    a = Q(3, 4)
    eta = (rate-a)/2
    check(eps > 0 and 1/(e_low-1) < a, "hipótesis del umbral")
    check(eta > 0 and a + eta < rate, "se requiere margen en el logaritmo")
    # Una segunda franja distingue la condición desplazada.
    check((1-eps)/(e_low-1) < Q(53, 100) < 1/(Q(11, 4)-1), "desplazamiento")
    return str(eta)


def slices(bad=None):
    counts = [0]*4
    for m in range(13):
        for roots in powerset(m):
            d = len(roots)
            g = divisor(roots)
            # Diferencias del producto con signo, a partir de un entero negativo.
            ys = [prod(z-x for x in roots) for z in range(-d, 1)]
            for j in range(d):
                ys = [y-x for x, y in zip(ys, ys[1:])]
            check(ys == [factorial(d)] and ys[0] % g == 0, "factorial del grado")
            if bad == "grado" and d:
                check(factorial(d-1) % g == 0, "no se puede bajar el grado otra unidad")
            counts[0] += 1
        for a, t in ((Q(1, 2), Q(1, 2)), (Q(2, 3), Q(6, 7)),
                     (Q(0), Q(1, 7)), (Q(3, 5), Q(5, 6))):
            P = in_band(m, a, Q(1))
            for v in product(*(range(p) for p in P)):
                free = [x for x in range(1, m+1) if all(x % p != r for p, r in zip(P, v))]
                if len(free) <= t*m:
                    continue
                d = int(t*m)
                T = tuple(free[-d:]) if d else ()
                check(len(T) == d and set(T) <= set(free), "corte exacto")
                g = divisor(T)
                check(all(g % p for p in P), "queda un primo de la franja")
                small = prod(p**order(factorial(d), p) for p in primes(m) if p not in P)
                check(small % g == 0, "cota por los primos pequeños")
                counts[1] += 1
                counts[2] += d == 0
                counts[3] += bool(P) and d > 0
    t = Q(6, 7)
    a = Q(2, 3)
    check(t*a == Q(4, 7) and a/(1+a) == Q(2, 5), "extremo de la franja")
    check(a/(a+t) == Q(7, 16), "extremo de las filas adicionales")
    check(all(counts), "ejemplos de corte")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        failed = []
        for f, name in ((valuations, "igualdad"), (minimization, "corte"),
                        (minimization, "extremo"), (minimization, "vacío"),
                        (threshold, "margen"),
                        (slices, "grado")):
            try:
                f(name)
            except Violation:
                failed.append(name)
            else:
                raise RuntimeError(f"No se detectó la alteración de {name}")
        print("VIOLATION:", ", ".join(failed))
        return 10
    print("CONTROL_OK", valuations(), minimization(), threshold(), slices())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
