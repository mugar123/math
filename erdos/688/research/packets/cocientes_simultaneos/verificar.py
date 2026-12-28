#!/usr/bin/env python3
"""B-368 · Identidades enteras para las familias de cocientes de un intervalo."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt, prod


class Violation(ValueError):
    pass


def check(ok, text):
    if not ok:
        raise Violation(text)


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]


def mobius(q):
    sign = 1
    for p in primes(q):
        if q % (p*p) == 0:
            return 0
        if q % p == 0:
            sign = -sign
    return sign


def counts():
    eqs = [0]*4
    for M, Y, Z in [(25, 2, 6), (64, 3, 12), (121, 3, 19), (243, 4, 30),
                    (625, 5, 48), (729, 6, 55)]:
        check(1 < Y < Z and Z*Z > M, "extremos de prueba")
        P = primes(3*M)
        middle = [p for p in P if Y < p <= Z]
        f = [0]*(3*M+1)
        D = {1: 1}
        for p in middle:
            D.update({d*p: -k for d, k in D.items() if d*p <= 3*M})
        for d, k in D.items():
            for i in range(d, 3*M+1, d):
                f[i] += k
        check(all(f[i] == int(all(i % p for p in middle)) for i in range(1, 3*M+1)),
              "inclusión y exclusión")
        eqs[0] += 3*M
        for d in range(1, M//Z+1):
            if any(d % p == 0 for p in P if Y < p <= d):
                continue
            for q in P:
                x = q*d
                if M < x <= 2*M:
                    check(q > Z and f[x] == 1, "selección admisible de cofactores")
                    eqs[1] += 1
        check(sum(f) == sum(k*(3*M//d) for d, k in D.items()), "extremos del recuento")
        eqs[2] += len(D)
        for B in (2, 6, 12):
            S = {x for x in range(1, M+1) if f[x+M]}
            r = max(range(B), key=lambda i: Q(sum(x % B == i for x in S),
                                              sum(x % B == i for x in range(1, M+1))))
            row = [x for x in range(1, M+1) if x % B == r]
            check(M*sum(x in S for x in row) >= len(S)*len(row), "incremento de densidad")
            for p in P:
                if p > Z or p <= Y or B % p == 0:
                    continue
                preimage = (-(row[0]+M)*pow(B, -1, p)) % p
                check(all(x not in S for x in row[preimage::p]), "traslado de la clase")
                eqs[3] += 1
    return eqs


def parseval(bad=False):
    """Suma de cuadrados agrupada por denominador reducido, sin números complejos."""
    total = 0
    for M in (17, 47, 91):
        A = [x for x in range(1, M+1) if (x*x+x//4) % 11 < 5]
        for B in (1, 2, 6):
            ds = list(range(1, 12))
            weights = {d: Q(d+4, d*d) for d in ds}
            left = Q(0)
            for d in ds:
                m = d*B
                hist = Counter(x % m for x in A)
                left += weights[d]*(m*sum(j*j for j in hist.values())-len(A)**2)
            right = Q(0)
            for q in range(2, max(ds)*B+1):
                mass = sum(w for d, w in weights.items() if (d if bad else d*B) % q == 0)
                if mass == 0:
                    continue
                energy = 0
                for e in range(1, q+1):
                    if q % e == 0:
                        hist = Counter(x % e for x in A)
                        energy += mobius(q//e)*e*sum(j*j for j in hist.values())
                check(energy >= 0, "energía de las frecuencias primitivas")
                right += energy*mass
                total += 1
            check(left == right, "denominador tras la reducción")
    return total


def lifts(bad=False):
    """Enumeración de todas las elevaciones y comparación con el cálculo por parejas."""
    trials, pairs, shared = 0, 0, 0
    for M, Y, K in [(37, 5, 2), (64, 5, 3), (83, 7, 3), (98, 7, 2)]:
        A = [x for x in range(1, M+1) if (2*x+1)*(x+4) % 17 < 12]
        B = prod(primes(K))
        late = [p for p in primes(Y) if p > K]
        G = prod(late)
        P = prod(p-1 for p in late)
        first = {p for p in primes(Y)}
        for d in (1, 2, 3, 4, 5, 6, 9, 10, 12, 15, 25):
            if any(d % p == 0 and p not in first for p in primes(d)):
                continue
            summed = 0
            for z0 in range(d*B):
                Q0 = [(x+z0)//d for x in A if (x+z0) % d == 0 and gcd((x+z0)//d, B) == 1]
                hist = []
                for i in range(G):
                    z = z0+d*B*i
                    modulus = G*B//gcd(G, d) if bad else G*B
                    actual = sum((x+z) % d == 0 and gcd((x+z)//d, modulus) == 1 for x in A)
                    hist.append(actual)
                check(sum(hist) == P*len(Q0), "siguiente dígito libre")
                diagonal = P*len(Q0)
                off = sum(prod(p-1 if (r-s) % p == 0 else p-2 for p in late)
                          for r in Q0 for s in Q0 if r != s)
                check(sum(j*j for j in hist) == diagonal+off, "parejas ordenadas")
                N = (M+d-1)//d
                bound = Q(N*G, P)+N*N*(prod(1+Q(1, p*(p-1)) for p in late)-1)
                variance = Q(G*(diagonal+off), P*P)-len(Q0)**2
                check(0 <= variance <= bound, "varianza condicional")
                summed += sum(hist)
                trials += G
                pairs += len(Q0)*(len(Q0)-1)
                shared += int(gcd(d, G) > 1)
            check(summed == len(A)*P*prod(p-1 for p in primes(K)), "esperanza total")
    check(shared > 0, "caso con un divisor común")
    return trials, pairs, shared

def height(bad=False):
    """Versión multiplicativa finita de (17), incluida la posible raíz entera."""
    checked, roots, pairs = 0, 0, 0
    for M in range(5, 107):
        P = primes(M)
        P0 = prod(P)
        D = isqrt(M)
        for z in (M, 2*M+1, 5*M*M//4, 17*M+3, 10**17+M):
            labels = {}
            for d in range(1, D+1):
                for x in range(1, M+1):
                    if (x+z) % d == 0 and gcd((x+z)//d, P0) == 1:
                        check(x not in labels, "grupos disjuntos")
                        labels[x] = d
            if z == M:
                check(set(labels) == {x-M for x in primes(2*M) if x > M},
                      "intervalo de primos")
                check(all(d == 1 for d in labels.values()), "ningún otro grupo")
            pairs += len(labels)
            for b, r in [(1, z), (1, -M//2), (3, -6), (7, 2), (17, -29)]:
                L = b*M+abs(r)
                good = [p for p in P if b % p and (b*z-r) % p == 0]
                lhs, rhs = 1, 1
                for x in range(1, M+1):
                    g = prod(p for p in good if (x+z) % p == 0)
                    if b*x+r == 0:
                        roots += 1
                        if not bad:
                            g = 1
                    check((b*x+r) % g == 0 and g <= L, "raíz omitida")
                    if x in labels:
                        check(labels[x] % g == 0, "peso acotado por el grupo")
                    lhs *= g
                    rhs *= labels.get(x, L)
                check(lhs <= rhs, "coste de altura")
                checked += 1
    return checked, roots, pairs


def coefficients(bad=False):
    a = Q("0.582")
    lam = Q("1.16125")
    s = Q(3, 20)
    check((1-a)*Q(3, 8) > s, "corte estricto")
    alpha = lam*(s-s*s/2)
    beta = alpha/(1-lam*s)
    check(alpha > Q("0.161") and beta > Q("0.195") and beta < Q("0.196"),
          "altura y excepciones")
    for end in (Q("0.483"), Q("0.489")):
        check(Q(1, 80)+(bad and Q(1, 100)) < (1-2*end)/(3*(1-end)),
              "corte de la segunda implicación")
    return str(alpha), str(beta)


def extension(bad=False):
    """Certificar e^gamma y la nueva escala, con cota inferior de gamma."""
    def log_upper(x):
        z = (x-1)/(x+1)
        n = 14
        return 2*sum(z**j/j for j in range(1, 2*n, 2))+2*z**(2*n+1)/((2*n+1)*(1-z*z))
    n = 1024
    low = sum(Q(1, k) for k in range(1, n+1)) - 10*log_upper(Q(2)) - log_upper(Q(n+1, n))
    check(Q(576, 1000) < low < Q(578, 1000), "constante de Euler")
    exponential, term = Q(1), Q(1)
    for k in range(1, 9):
        term *= low/k
        exponential += term
    check(exponential > Q("1.78"), "exponencial")
    s = Q(3, 20)
    gain = Q("1.16125")*Q("1.78")*s*(1-s)
    check(gain > Q("0.263") and gain/(1-gain) > Q("0.356"), "coste ampliado")
    tests = 0
    for M in (17, 26, 49, 63, 80):
        P = primes(M)
        for z in [0, M, M*M+2, M**5+3, 10**23]:
            for y in (2, 3, 5, 7):
                groups = []
                for x in range(1, M+1):
                    m = x+z
                    for p in P:
                        while m % p == 0:
                            m //= p
                    d = (x+z)//m
                    if d <= isqrt(M) and all(d % p for p in P if p > y):
                        groups.append(x)
                left = {x for x in range(1, M+1) if all((x+z) % p for p in P if p > y)}
                check(set(groups) <= left and len(groups) <= len(left)-(bad and M),
                      "grupos de una franja")
                tests += 1
    return str(gain), tests


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        failed = []
        for fn in (parseval, lifts, height, coefficients, extension):
            try:
                fn(True)
            except Violation as exc:
                failed.append(str(exc))
        check(len(failed) == 5, "perturbación sin detectar")
        print("VIOLATION:", ", ".join(failed))
        return 10
    print("CONTROL_OK", counts(), parseval(), lifts(), height(), coefficients(), extension())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
