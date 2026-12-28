#!/usr/bin/env python3
"""B-367 · Certificados racionales del perfil de cofactores y comprobaciones enteras."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, isqrt, prod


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


def floor9(x):
    return 10**9*x//1


def strict(bad=None):
    a, H = Q("0.582"), Q(8, 3)
    c = (1-a)/H
    check((a+1) < a*sum(Q(1, factorial(j)) for j in range(10)), "umbral crítico")
    D = expminus()*sum(c**j*l for j, (l, _) in enumerate(moments(H, 11)))
    taken = Q("1.162") if bad == "estricto" else Q("1.16125")
    check(D > taken, "margen del primer corte")
    check(taken*Q("0.8612") > 1, "inversión del diámetro")
    return floor9(D)


def affine(bad=None):
    E = expminus()
    JL, JU = zip(*moments(Q(3), 7))
    data = [(Q(1, 8), Q("0.6458"), Q("0.37645")),
            (Q(1, 20), Q("0.6698"), Q("0.34372"))]
    answer = []
    for v, A, B in data:
        if bad == "perfil":
            B -= Q(1, 1000)
        w = [v**j for j in range(4)]
        h = sum(k*x for k, x in zip(w, JL))
        total = sum(k*z*JU[i+j] for i, k in enumerate(w) for j, z in enumerate(w))
        b = sum(k*z*JU[i+j+1]/3 for i, k in enumerate(w) for j, z in enumerate(w))
        bmin = sum(k*z*JL[i+j+1]/3 for i, k in enumerate(w) for j, z in enumerate(w))
        aa, bb = (total-bmin)/(E*h*h), b/(E*h*h)
        check(aa < A and bb < B, "mayorante afín")
        answer.append((floor9(aa), floor9(bb)))
    return answer, [(a, b) for _, a, b in data]


def margins(bad=None):
    bound, lines = affine(bad)
    answer = []
    for c, C, right, goal in [(Q("0.35998"), Q("1.009"), Q("0.483"), 43),
                               (Q("0.35895"), Q(1), Q("0.489"), 79),
                               (Q("0.36"), Q("1.009"), Q("0.483"), 91)]:
        if bad == "umbral":
            C += Q(1, 500)
        middle = Q("0.423")
        gap = 1-logbounds(1/c)[1]
        for (a, b), x, y in zip(lines, (c, middle), (middle, right)):
            check(c <= x < y < Q(1, 2) and 1-C*a > 0, "extremos de las filas")
            gap += (1-C*a)*logbounds(y/x)[0] - C*b*logbounds((1-x)/(1-y))[1]
        check(gap > Q(goal, 10**6), "margen para los huecos")
        answer.append(floor9(gap))
    return bound, answer

def primes(n):
    return [p for p in range(2, n+1) if all(p % i for i in range(2, isqrt(p)+1))]


def fixed(T):
    # Las diferencias finitas de grado > |T| son nulas.
    return gcd(*(prod(z-x for x in T) for z in range(len(T)+1)))


def finite(bad=None):
    """Pruebas exactas de los traslados, del extremo del cofactor y de la criba."""
    counts = [0]*8
    for M, a, H in [(11, Q(3, 5), Q(3)), (16, Q(2, 3), Q(8, 3)),
                    (44, Q(7, 12), Q(2)), (81, Q(3, 4), Q(3)),
                    (125, Q(2, 3), Q(2)), (256, Q(5, 8), Q(3)),
                    (625, Q(3, 5), Q(8, 3)), (729, Q(7, 12), Q(2))]:
        def floorpow(v):
            return max(i for i in range(1, M+1) if i**v.denominator <= M**v.numerator)

        P = primes(3*M)
        Y, A, B = (floorpow(v) for v in ((1-a)/H, a, 1-a))
        small = [p for p in P if p <= Y]
        middle = [p for p in P if Y < p <= A]
        large = [p for p in P if A < p <= M]
        S = [d for d in range(1, B+1) if all(d % p for p in P if Y < p <= d)]
        factors = {}
        for d in S:
            for q in P:
                m = d*q
                if M < m < 3*M:
                    check(m not in factors and q > A, "primo único y estricto")
                    factors[m] = (d, q)
                    counts[0] += 1
        table = [sum(q <= i for q in P) for i in range(3*M+1)]
        for x in range(1, M+1):
            formula = sum(table[(x+2*M-1)//d] - table[(x+M-1)//d] for d in S)
            actual = sum(x+h in factors for h in range(M, 2*M))
            check(formula == actual, "extremos del traslado")
            counts[1] += 1
        for offset in range(3):
            z = {p: (p//2 + offset*offset) % p for p in large}
            R = {x for x in range(1, M+1) if all(x % p != r for p, r in z.items())}
            shifts = range(M, 2*M) if M <= 44 else (M, M+1, 3*M//2, 2*M-1)
            for h in shifts:
                T = sorted(x for x in R if x+h in factors)
                check(all((x+h) % p for x in T for p in middle), "franja común")
                counts[2] += len(T)
                if M <= 125:
                    dprod = prod(factors[x+h][0] for x in T)
                    N = fixed(T)
                    check(dprod % N == 0, "evaluación y cancelación")
                    counts[3] += 1
                survived = 0
                for rs in product(*(range(p) for p in small)):
                    U = [x for x in T if all(x % p != r for p, r in zip(small, rs))]
                    survived += len(U)
                    check(all(len({x % p for x in U}) < p for p in small+middle+large),
                          "admisibilidad")
                    if M <= 44:
                        check(fixed(U) == 1, "divisor de un admisible")
                    counts[4] += 1
                check(survived == len(T)*prod(p-1 for p in small)+(bad == "criba"),
                      "esperanza de la criba")
                counts[5] += survived
    P = [2, 3, 5, 7]
    for i in range(len(P)+1):
        ps = P[:i]
        L = prod(ps)
        hist = {}
        for rs in product(*(range(p) for p in ps)):
            d = prod(p for p, r in zip(ps, rs) if r == 0)
            hist[d] = hist.get(d, 0)+1
        for d in range(1, L+1):
            if L % d:
                continue
            phi = prod(p-1 for p in ps if d % p == 0)
            check(hist[d]*phi == prod(p-1 for p in ps), "masa de los costes")
            counts[6] += 1
    # Inversión exacta del diámetro en un modelo diminuto.
    for M in range(1, 12):
        P = primes(M)
        candidates = [0]
        for mask in range(1, 1 << M):
            T = [x+1 for x in range(M) if mask >> x & 1]
            if any(len({x % p for x in T}) == p for p in P):
                continue
            check(fixed(T) == 1, "clases ausentes y coprimalidad")
            candidates.append(len(T))
            counts[7] += 1
        best = max(candidates)
        diam = min(max(t)-min(t) for t in
                   ([j+1 for j in range(M) if m >> j & 1] for m in range(1, 1 << M))
                   if len(t) == best and fixed(t) == 1)
        check(diam < M and best <= M, "extremos de diámetro")
    return counts


def scales(bad=None):
    """Si la unión es pequeña en M, también lo es en todas las longitudes del §8."""
    H = Q(8, 3)
    J = moments(H, 11)
    E = expminus()
    vals = []
    for a, D0, R in [(Q("0.6"), Q("1.1508"), Q("0.869")),
                     (Q("0.65"), Q("1.1235"), Q("0.891")),
                     (Q("0.75"), Q("1.0743"), Q("0.931")),
                     (Q("0.9"), Q("1.0113"), Q("0.989"))]:
        c = (1-a)/H
        D = E*sum(c**k*j[0] for k, j in enumerate(J))
        check(D > D0 and D0*R > 1+(bad == "escalas")*Q("0.01"),
              "densidad y diámetro de la ventana")
        vals.append((floor9(D), str(1-Q("0.582")/a)))
    return vals


def gamma_checks(bad=None):
    c = (1-Q("0.582"))/Q(8, 3)
    D = Q("1.16125")
    check(c*D > Q("0.18") and 2*D*Q("0.43058") > 1, "coste cuadrático")
    for right, C in ((Q("0.483"), Q("1.009")), (Q("0.489"), Q(1))):
        smallest = (1-right/(1-right))/3
        check(smallest*C > Q("0.014")+(bad == "tamaño")*Q("0.01"),
              "tamaño de la franja aleatoria")
    return floor9(c*D)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        found = []
        for fn, case in ((strict, "estricto"), (margins, "perfil"), (margins, "umbral"),
                         (finite, "criba"), (gamma_checks, "tamaño"), (scales, "escalas")):
            try:
                fn(case)
            except Violation:
                found.append(case)
        check(len(found) == 6, "faltan controles negativos")
        print("VIOLATION:", ", ".join(found))
        return 10
    print("CONTROL_OK", strict(), margins(), finite(), gamma_checks(), scales())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
