#!/usr/bin/env python3
"""B-262. Contrastes enteros de las etiquetas, los centros y los filtros."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def evaluate(f, x):
    s = 0
    for a in reversed(f):
        s = x*s+a
    return s


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def resultant(f, g):
    mat = []
    for h, other in ((f, g), (g, f)):
        for t in range(len(other)-1):
            mat.append([0]*t+list(h)+[0]*(len(other)-2-t))
    return det(mat)


def centers():
    fs = ((0, 1), (-1, 1), (-2, 1), (-3, 5), (7, 11),
          (1, 0, 1), (-2, 0, 1), (3, 1, 3), (2, 0, 0, 1))
    primes = (3, 5, 7, 11, 13, 17)
    roots = {(f, p): {b for b in range(p) if evaluate(f, b) % p == 0}
             for f in fs for p in primes}
    shared = multiple = drops = 0
    for f, g in combinations(fs, 2):
        R = resultant(f, g)
        check(R != 0, "resultante", f, g)
        for p in primes:
            if roots[f, p] & roots[g, p]:
                check(R % p == 0, "raíz común", f, g, p)
                shared += 1
                drops += int((f[-1]*g[-1]) % p == 0)
    for p, q in combinations(primes, 2):
        for f in fs:
            real = {b for b in range(p*q) if evaluate(f, b) % (p*q) == 0}
            check(len(real) == len(roots[f, p])*len(roots[f, q]) <= (len(f)-1)**2,
                  "número de raíces", f, p*q)
            multiple += int(len(real) >= 2)
    check(shared and multiple and drops, "falta un caso del determinante")
    tests = 0
    for vals in product(range(3), repeat=len(primes)):
        hits = [{p for p, c in zip(primes, vals) if c in roots[f, p]} for f in fs]
        C = max(len(a & b) for a, b in combinations(hits, 2))
        for band in (primes[:3], primes[3:]):
            squares = sum(F(1, p*p) for p in band)
            weights = [sum(F(1, p) for p in A if p in band) for A in hits]
            # Comprobar la desigualdad agregada para la sublista del umbral.
            selected = [s for s in weights if s*s > C*squares]
            delta = sum(selected)-sum(F(1, p) for p in band)
            check(delta <= 0 or delta*delta <= len(selected)**2*C*squares, "umbral")
            tests += 1
    return shared, drops, multiple, tests


def cycle_types():
    result = []
    for perm in permutations(range(6)):
        used, blocks = set(), []
        for i in range(6):
            if i not in used:
                path = []
                while i not in used:
                    path.append(i)
                    used.add(i)
                    i = perm[i]
                blocks.append(tuple(sorted(path)))
        result.append(((-1)**len(blocks), blocks))
    return result


def two_sums(arr, cycles):
    cache = {}
    perm_sum = 0
    for sign, blocks in cycles:
        term = sign
        for b in blocks:
            if b not in cache:
                cache[b] = sum(prod(row[i] for i in b) for row in arr)
            term *= cache[b]
        perm_sum += term
    distinct = sum(prod(row[i] for i, row in enumerate(rows))
                   for rows in permutations(arr, 6))
    check(perm_sum == distinct, "exclusión de etiquetas", distinct, perm_sum)
    return distinct


def moments():
    cycles = cycle_types()
    rlist = (19, 23, 29, 31, 37, 41, 43)
    good = neg = cross = 0
    for p, q in ((5, 7), (7, 11)):
        M = p*q
        K = 16
        n = M*K
        for assignment in range(4):
            rows = {r: [set() for _ in range(6)] for r in rlist}
            for h, r in enumerate(rlist):
                center = (1, 1+(h % 6)*n//6, r*r//11, 1+M*(h+1))[assignment]
                for x in range(1, n+1):
                    if (x-center) % r == 0:
                        rows[r][6*(x-1)//n].add(x % M)
                check(sum(len(t) for t in rows[r]) == len(set().union(*rows[r])),
                      "un primer sitio se repite", p, q, r)
            for z in range(0, M, 3):
                # Cada vector contiene MK veces la observación centrada.
                arr = [tuple(M*int(z in row)-len(row) for row in rows[r]) for r in rlist]
                a = two_sums(arr, cycles)
                cross += int(a != 0)
                same = [tuple([row[z % 6]]*6) for row in arr]
                b = two_sums(same, cycles)
                neg += int(b < 0)
                good += 1
    check(0 < neg < good and cross, "ausencia de términos con signo")
    return good, neg, cross



def masks(mutant):
    rows = zero = other = 0
    fs = ((0, 1), (-2, 1), (1, 0, 1), (-1, 0, 0, 1))
    primes = (13, 17, 19, 23, 29, 31)
    R = prod(primes)
    for p, q in ((5, 7), (7, 11)):
        M = p*q
        forbidden = {z for z in range(M) if any(evaluate(f, z) % M == 0 for f in fs)}
        units = [a for a in range(M) if gcd(a, M) == 1]
        inv = tuple(pow(r, -1, M) for r in primes)
        values = set()
        for hs in product((-2, -1, 1, 2), repeat=6):
            N = sum(h*(R//r) for h, r in zip(hs, primes))
            l = sum(h*t for h, t in zip(hs, inv)) % M
            check(gcd(N, R) == 1 and (N-l*R) % M == 0, "frecuencia", p, q, hs)
            values.add(l)
            rows += 1
            zero += int(l == 0)
        check(len(values) == M, "faltan frecuencias", M, len(values))

        def ramanujan(k):
            return (p*int(k % p == 0)-1)*(q*int(k % q == 0)-1)

        # Traza racional sin redondeo, por el recuento de los restos de a*k.
        # La suma de las raíces primitivas de orden d|M vale mu(d).
        trace = []
        for k in range(M):
            mult = [0]*M
            for a in units:
                mult[a*k % M] += 1
            d = M//gcd(k, M)
            counts = {mult[t] for t in range(M) if M//gcd(t, M) == d}
            check(len(counts) == 1, "traza no uniforme", M, k)
            trace.append(counts.pop() * (1 if d in (1, M) else -1))
        for l in sorted(values):
            left = sum(trace[l*z % M] for z in range(M) if z not in forbidden)
            right = M*len(units)*int(l == 0)
            if not (mutant and l != 0):
                right -= sum(ramanujan(l*z) for z in forbidden)
            check(left == right, "término retirado en (14)", M, l, left, right)
            other += int(l != 0 and left != 0)
    check(0 < zero < rows and other > 0, "falta un caso de máscara")
    return rows, zero, other


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        c = masks(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        a, b = centers(), moments()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK centros", a, "momentos", b, "máscaras", c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
