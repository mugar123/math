#!/usr/bin/env python3
"""B-357. Contrastes por operaciones en matrices y por diferencias de valores."""

import argparse
from itertools import combinations, product
from math import comb, factorial, gcd, lcm, prod


class Violation(ValueError):
    pass


def check(ok, label):
    if not ok:
        raise Violation(label)


def valuation(z, p):
    check(z != 0, "valor nulo")
    k = 0
    while z % p == 0:
        k += 1
        z //= p
    return k


def powers(M):
    return [p for p in range(2, M + 1)
            if p*p > M and all(p % q for q in range(2, p))]


def counts(A, p):
    return [sum(x % p == r for x in A) for r in range(p)]


def subsets(I):
    for d in range(len(I) + 1):
        yield from combinations(I, d)


def target(M, S):
    return [((-1)**x, int(x > M//2)) for x in S]


def diagonal(M, S, m, p, ordinary=False):
    """Costes exactos por pivote de valuación mínima, sin contar restos de S."""
    if not S:
        return 0, 0, 0
    # El factorial permite interpolar por Lagrange con coeficientes enteros.
    bound = 1 + valuation(factorial(M - 1), p)
    modulus = p**bound
    A = [[(pow(x, i, modulus) if ordinary else comb(x, i) % modulus)
          for i in range(m + 1)] for x in S]
    b = [list(row) for row in target(M, S)]
    cost = [0, 0, 0]
    while A:
        candidates = ((valuation(z, p), i, j)
                      for i, row in enumerate(A)
                      for j, z in enumerate(row) if z)
        v, i, j = min(candidates, default=(bound, 0, 0))
        check(v < bound, "rango")
        piv = A.pop(i)
        z = b.pop(i)
        q = p**v
        u = pow(piv[j] // q, -1, modulus)
        cost[0] = max(cost[0], v)
        for k, t in enumerate(z, 1):
            if t:
                cost[k] = max(cost[k], v - valuation(t, p))
        # Tras eliminar esta columna se podría limpiar el resto de la fila
        # con operaciones de columnas. Basta desechar la fila y la columna.
        for r, row in enumerate(A):
            check(row[j] % q == 0, "pivote")
            w = ((row[j] // q) * u) % modulus
            A[r] = [(x-w*y) % modulus for c, (x, y)
                    in enumerate(zip(row, piv)) if c != j]
            b[r] = [(x-w*y) % modulus for x, y in zip(b[r], z)]
    return tuple(cost)


def fixed(M, S):
    T = [x for x in range(1, M + 1) if x not in S]
    vals = [prod(z-x for x in T) for z in range(len(T) + 1)]
    N = gcd(*vals)
    diff = []
    while vals:
        diff.append(vals[0])
        vals = [y-x for x, y in zip(vals, vals[1:])]
    check(N == gcd(*diff) and diff[-1] == factorial(len(T)), "diferencias")
    V = [prod(abs(x-y) for y in S if y != x) for x in S]
    B = lcm(*V)
    if S:
        nums = [factorial(x-1) * factorial(M-x) for x in S]
        check(all(a % b == 0 for a, b in zip(nums, V)), "cociente")
        check(N == gcd(*(a//b for a, b in zip(nums, V))), "factoriales")
    check(factorial(M) % (N*B) == 0, "divisibilidad")
    return N, B


def exponent(m, k):
    j = 0
    while sum(max(z, j+1) for z in k) <= m+1:
        j += 1
    return max(0, max(k)-1-j)


def local(M, S, m, p, costs, k, ordinary=False):
    L = counts(range(1, M+1), p)
    g = min(a-b for a, b in zip(L, k))
    E = (max(0, max(k)-1) if ordinary else exponent(m, k))
    check(costs[0] == E, "exponente")
    check(max(costs[1:]) <= E, "denominador común")
    j = 0 if ordinary else m//p
    if p > 2:
        for a, b in zip(L, k):
            check(min(costs[1:])+j >= a-1-2*(a-b), "datos fijos")
    if not ordinary:
        check(E <= max(0, M//p - g - (m+1-len(S))//p), "grado")
    return g


def optimize(M, table):
    """Minimización literal por una clase de cada primo en todos los subconjuntos."""
    I = list(range(1, M+1))
    trials = 0
    for P in subsets(powers(M)):
        best = M
        for C in product(*(range(p) for p in P)):
            a = dict(zip(P, C))
            v = sum(any(x % p == a[p] for p in P) for x in I)
            best = min(best, v)
        f = min(len(S) + sum(valuation(N, p) for p in P)
                for S, (N, _) in table.items())
        check(f == best, "unión")
        for col in (1, 2):
            lo = min(len(S)+sum(max(0, M//p-1-D[p][col]) for p in P)
                     for S, (_, D) in table.items())
            check(best-len(P) <= lo <= best, "unión con datos")
        trials += 1
    return trials


def special():
    M, p, m = 23, 5, 9
    A = (1, 6, 11, 16, 2, 3, 4, 5)
    B = (1, 6, 11, 16, 2, 7, 12, 17)
    cases = []
    for S in (A, B):
        cost = diagonal(M, S, m, p)
        local(M, S, m, p, cost, counts(S, p))
        cases.append(cost[0])
    check(cases == [2, 3], "dos perfiles")
    check(diagonal(3, (1, 3), 1, 2, True) == (1, 0, 1), "paridad en dos")
    check(diagonal(8, (1, 4), 1, 3, True)[1] == 1, "borde")
    for N in range(2, 23):
        S = set(range(1, N+1)) | set(range(N, N*N+1, N))
        check(set(range(1, N*N)) == {x-y for x in S for y in S if x > y},
              "distancias")
        L = lcm(*range(1, N*N))
        check(all(L % comb(N*N-1, i) == 0 for i in range(N*N)), "binomial")
    return cases


def run():
    totals = [0]*5
    for M in range(1, 9):
        I = list(range(1, M+1))
        table = {}
        for S in subsets(I):
            totals[0] += 1
            N, B = fixed(M, S)
            D = {}
            table[S] = N, D
            for p in powers(M):
                totals[1] += 1
                k = counts(S, p)
                m0 = max(0, len(S)-1)
                D[p] = diagonal(M, S, m0, p, True)
                g = local(M, S, m0, p, D[p], k, True)
                check(g == valuation(N, p), "divisor fijo")
                check(D[p][0] == valuation(B, p), "Lagrange")
                for m in range(m0, M):
                    E = diagonal(M, S, m, p)
                    local(M, S, m, p, E, k)
                    totals[2] += 1
                    totals[3] += int(E[0] > 0)
        totals[4] += optimize(M, table)
    check(all(totals), "controles positivos")
    print("CONTROL_OK", *totals, special())


def self_test():
    S = (1, 6, 11, 16, 2, 7, 12, 17)
    costs = diagonal(23, S, 9, 5)
    k = counts(S, 5)
    # Mutaciones del exponente, de la cota común y de una valuación forzada.
    trials = [
        ((max(k)-1-9//5, 0, 0), "exponente"),
        ((costs[0], costs[0]+1, 0), "denominador común"),
        ((costs[0], 0, 0), "datos fijos"),
    ]
    failed = []
    for bad, label in trials:
        try:
            local(23, S, 9, 5, bad, k)
        except Violation as exc:
            if str(exc) != label:
                raise RuntimeError(label) from exc
            failed.append(label)
        else:
            raise RuntimeError("no se detectó " + label)
    raise Violation(", ".join(failed))


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    args = cli.parse_args()
    try:
        if args.self_test:
            self_test()
        run()
    except Violation as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10) from exc
