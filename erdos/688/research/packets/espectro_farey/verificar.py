#!/usr/bin/env python3
"""B-259. Comprobaciones exactas y una mutación en la exclusión del centro."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd, isqrt, lcm


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def arcos(p, q, eta, mut):
    # Recorremos el período completo 0 <= xi <= 1/p, con alpha = p xi.
    # Primer cálculo por la propia definición, sin usar la congruencia de k.
    left = Counter()
    r = eta*p/(q*q)
    for a, b in product(range(p), range(1, q)):
        t = F(p*b, q) - a
        for j in range(-1, 2):
            c = t + j*p
            if c+r >= 0 and c-r <= 1:
                left[max(c-r, 0), min(c+r, 1)] += 1
    right = Counter()
    for k in range(ceil(-r*q), floor((1+r)*q)+1):
        if not mut and k % q == 0:
            continue
        c = F(k, q)
        right[max(c-r, 0), min(c+r, 1)] += 1
    check(left == right, "traslado p", p, "q", q, "eta", eta,
          "sobran", sorted((right-left).items())[:2])
    return left


def eventos(mut):
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    total = hit = mayor = 0
    for p, eta in product((3, 11, 41), (F(1, 8), F(1, 23), F(1, 41))):
        starts, ends = Counter(), Counter()
        for q in primes:
            if q == p:
                continue
            for (lo, hi), cnt in arcos(p, q, eta, mut).items():
                starts[lo] += cnt
                ends[hi] += cnt
                total += cnt
        pts = sorted(set(starts) | set(ends) | {0, 1})
        runners = 0
        for t, x in enumerate(pts):
            runners += starts[x]
            cases = [(x, runners)]
            runners -= ends[x]
            if t+1 < len(pts):
                cases.append(((x+pts[t+1])/2, runners))
            for alpha, val in cases:
                actual = 0
                for q in primes:
                    if q != p:
                        z, r = q*alpha, eta*p/q
                        actual += sum(1 for k in range(ceil(z-r), floor(z+r)+1)
                                      if k % q)
                check(actual == val, "extremos", p, eta, alpha, val, actual)
                hit += 1
                mayor = max(mayor, val)
        check(runners == 0, "arcos abiertos", p, eta)
    return total, hit, mayor


def lattice():
    count = exact = pos = neg = 0
    for p, q in ((101, 127), (101, 257), (101, 409), (103, 659), (127, 1061)):
        Q = p
        while 2*Q < q:
            Q *= 2
        for v in (8, 11):
            M = F(p, v)
            dmax = isqrt(Q*Q*v//p)
            for k in range(1, q):
                for b in (-1, 0, 1):
                    alpha = (k+b*M/q)/q
                    best = alpha.limit_denominator(dmax)
                    # Obtener una aproximación de Dirichlet en d*alpha, no en alpha.
                    c, d = best.numerator, best.denominator
                    if (d*alpha-c)**2 * Q*Q > 4*M:
                        for den in range(1, dmax+1):
                            num = round(den*alpha)
                            if (den*alpha-num)**2 * Q*Q <= 4*M:
                                best = F(num, den)
                                c, d = best.numerator, best.denominator
                                break
                    eps = d*alpha-c
                    R = max(M*d/Q, abs(eps)*Q)
                    z = d*k-c*q
                    check(1 <= d < q and d <= dmax and R**2 <= 4*M, "Dirichlet")
                    check(z and gcd(z, d) == 1 and abs(z) <= 3*R, "primitivo")
                    check((c*q+z) % d == 0 and abs(z-eps*q) <= M*d/Q, "progresión")
                    if R == M*d/Q:
                        exact += 1
                    if eps:
                        a1, a2 = sorted(((z-M*d/Q)/eps, (z+M*d/Q)/eps))
                        lo, hi = max(a1, Q), min(a2, 2*Q)
                    else:
                        lo, hi = Q, 2*Q
                    check(lo <= q <= hi and hi-lo <= 2*M*d/R, "ventana")
                    count += 1
                    pos += int(z > 0)
                    neg += int(z < 0)
    check(count > exact > 0 and pos and neg, "ramas sin ejercer")
    return count, exact, pos, neg


def cribas():
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    count = 0
    for d, K, coprime in product((1, 4, 15, 42, 105, 30030), (8, 19, 43), (0, 1)):
        mu, phi = {}, {}
        for m in range(1, K+1):
            if any(m % (p*p) == 0 for p in primes):
                continue
            if (gcd(m, d) != 1 if coprime else d % m != 0):
                continue
            factors = [p for p in primes if m % p == 0]
            mu[m], phi[m] = (-1)**len(factors), m
            for p in factors:
                phi[m] = phi[m]//p*(p-1)
        G = sum(F(1, phi[m]) for m in mu)
        coef = {a: a * sum(F(mu[m//a]*mu[m], phi[m])/G
                             for m in mu if m % a == 0) for a in mu}
        check(coef[1] == 1 and max(map(abs, coef.values())) <= K, "coeficientes")
        value = sum(coef[a]*coef[b]/lcm(a, b) for a, b in product(mu, repeat=2))
        check(value*G == 1, "forma cuadrática", d, K, coprime)
        step = d if coprime else 1
        values = [1+h*step for h in range(2, 103)]
        weight = sum(sum(coef[a] for a in mu if x % a == 0)**2 for x in values)
        count_sieved = sum(all(x % a for a in mu if a > 1) for x in values)
        check(weight >= count_sieved and abs(weight-len(values)/G) <= K**4,
              "cuenta cribada")
        count += 1
    return count


def marcas():
    n = 719
    primes = (11, 13, 17, 19, 23)
    A, B, P = primes[:2], primes[2:3], primes[3:]
    I = range(1, n+1)
    sA = sum(F(1, p) for p in A)
    count, minimum, maximum = 0, None, F(0)
    for vals in product((0, 1, -1), repeat=len(primes)):
        hits = {p: {x for x in I if (x-b) % p == 0} for p, b in zip(primes, vals)}
        D = [sum(x in hits[p] for p in primes) for x in range(n+1)]
        h = sum(k >= 2 for k in D)
        check(sum(m*(m-1) for m in map(lambda p: sum(D[x] >= 2 for x in hits[p]),
                                          primes)) <= 2*h*(h-1), "par de sitios")
        # Para n=719, una sola celda por primo cabe bajo k_p p^2 <= n.
        # Ensayamos también más celdas para comprobar la identidad sin límite.
        for pieces in (1, 2, 5):
            for mark in (0, 1, 2):
                direct = F(0)
                table = {}
                for p in P:
                    for j in range(pieces):
                        J = range(j*n//pieces+1, (j+1)*n//pieces+1)
                        data = [x for x in J if x in hits[B[0]] and D[x] >= mark]
                        pos = len(hits[p].intersection(data))
                        neg = sum(len(hits[a].intersection(data)) for a in A)
                        v = F(pos) - F(neg)/(p*sA)
                        direct += abs(v)
                        table[p, j] = 1 if v >= 0 else -1
                direct /= n
                dual = F(0)
                for x in hits[B[0]]:
                    if D[x] < mark:
                        continue
                    dA = sum(x in hits[a] for a in A)
                    for p in P:
                        dual += table[p, (x*pieces-1)//n]*((x in hits[p])-dA/(p*sA))
                check(direct == dual/n, "marca", vals, pieces, mark)
                if mark == 0:
                    minimum = direct
                else:
                    check(minimum == direct, "el producto exige dos primos")
                maximum = max(maximum, direct)
                count += 1
    return count, str(maximum)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        arcs = eventos(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        pairs = lattice()
        sieve = cribas()
        marks = marcas()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK arcos", arcs, "retículo", pairs, "cribas", sieve, "marcas", marks)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
