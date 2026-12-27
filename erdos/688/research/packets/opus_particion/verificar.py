#!/usr/bin/env python3
"""B-256. Controles exactos del contraste, sin aritmética flotante."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def log_bounds(x):
    z = (x-1)/(x+1)
    check(abs(z) < Q(1, 2), "serie")
    a = 2*sum(z**i/i for i in range(1, 57, 2))
    t = 2*abs(z)**57/(57*(1-z*z))
    return a-t, a+t


def li2(x):
    check(0 < x <= Q(1, 2), "dilogaritmo")
    a = sum(x**i/i**2 for i in range(1, 52))
    return a, a+x**52/(52**2*(1-x))


def constants():
    lo, hi = log_bounds(Q(2))
    a, b = 1-hi, 1-lo
    e = sum(Q((-1)**i, factorial(i)) for i in range(21))
    x, y = Q("0.3678794411714423"), Q("0.3678794411714424")
    check(x < e-Q(1, factorial(21)) < e < y, "e")
    dl, dh = li2(Q(1, 2))
    L = a*a+2*(lo*a+li2(x)[0]-dh)
    U = b*b+2*(hi*b+li2(y)[1]-dl)
    check(Q("0.17257450784") < L < U < Q("0.17257450786"), "kappa")
    check((1-Q("0.75935"))*a*a > Q("0.022659"), "vecinos")
    check(5*a*a-b > Q("0.16"), "tres traslados")
    l, h = log_bounds(Q(25, 18))
    u, v = log_bounds(Q(25, 9))
    check(Q("4.9842") < l*l/(v-1) < h*h/(u-1) < Q("4.9843"), "grado")
    return int(10**12*L), int(10**12*U), int((1-Q("0.75935"))*a*a*10**12)


def field():
    for q in (5, 7, 11, 13, 17, 103):
        n = q**19
        m = (q-1)*q**6
        extra = (q-1)*comb(q**6, 2)*q**5
        row = (q**6-1)*q**5
        check(m*row == 2*extra and row < q**12-q**11, "reparación")
        old = n//(q*q)
        hist = {0: 2*(q-1)*old+extra, 1: (q-1)**2*old-2*extra,
                2: extra, q-1: old}
        check(sum(hist.values()) == n and min(hist.values()) > 0, "grados")
        check(sum(d*t for d, t in hist.items()) == m*q**12, "incidencias")
        check(sum(comb(d, 2)*t for d, t in hist.items()) == comb(m, 2)*q**5, "pares")
        check(sum(max(0, d-1)*t for d, t in hist.items()) == (q-2)*old+extra, "coste")
    return 6


def linear():
    # Mínimo por enumeración de clases y cota superior por una
    # combinación convexa de perfiles. Se incluyen ambos signos de la holgura.
    qty = 0
    for n, ps in ((6, (2, 3)), (6, (2, 3, 5)), (5, (2, 3, 5))):
        for v in product((-1, 0, 1), repeat=n):
            value = sum(min(sum(v[i::p]) for i in range(p)) for p in ps)-sum(v)
            least = min(sum((sum(j % p == r for p, r in zip(ps, a))-1)*v[j]
                            for j in range(n)) for a in product(*(range(p) for p in ps)))
            check(value == least and value <= (sum(Q(1, p) for p in ps)-1)*sum(v),
                  "gamma", n, v)
            qty += 1
    return qty


def sieve(n):
    return [p for p in range(2, n+1)
            if p**25 > n**9 and all(p % q for q in range(2, isqrt(p)+1))]


def partition(n, low, high, depth):
    groups, discarded = [], []

    def step(A, B, k):
        if not A or not B:
            return
        if k == depth:
            discarded.extend((p, q) for p in A for q in B if p*q <= n)
            return
        mid = sorted([Q(p) for p in A]+[Q(n, q) for q in B])
        middle = mid[len(mid)//2]
        al, ar = [p for p in A if p < middle], [p for p in A if p >= middle]
        bl, br = [q for q in B if Q(n, q) < middle], [q for q in B if Q(n, q) >= middle]
        if al and br:
            groups.append((k, al, br))
        step(al, bl, k+1)
        step(ar, br, k+1)
    step(low, high, 0)
    pairs = [(p, q) for _, A, B in groups for p in A for q in B]
    check(sorted(pairs+discarded) == sorted((p, q) for p in low for q in high if p*q <= n),
          "descomposición", n, depth)
    for k in range(depth):
        for side in (1, 2):
            used = [p for g in groups if g[0] == k for p in g[side]]
            check(len(used) == len(set(used)), "disjunción", n, k)
    return groups, discarded


def shifts(mutant):
    counts = [0]*5
    for n in (143, 257, 341, 529, 649):
        primes = sieve(n)
        L = [p for p in primes if p*p <= n]
        R = [q for q in primes if q*q > n and q*L[0] <= n]
        pairs = [(p, q) for p in primes for q in primes if p != q and p*q <= n]
        for depth in (0, 1, 2, 4):
            groups, rest = partition(n, L, R, depth)
            counts[0] += len(groups)
            counts[1] += len(rest)
        for rep in range(3):
            sets = {p: set(range((0, (p//2)**2 % p, (n+3*p//5) % p)[rep], n, p))
                    for p in primes}
            D = Counter(x for group in sets.values() for x in group)
            Y = {p: {x for x in group if D[x] == 1} for p, group in sets.items()}
            W = sum(d-1 for d in D.values())
            check(sum(len(sets[p])-len(Y[p]) for p in primes) <= 2*W, "pérdida")
            for p, q in pairs:
                raw = Counter(y-x for x in sets[p] for y in sets[q])
                good = Counter(y-x for x in Y[p] for y in Y[q])
                for h in (1-n, -n//2, -q, -1, 0, 1, p, n//3, n-1):
                    err = abs((n-abs(h))-good[h]*p*q)
                    check(abs(n-abs(h)-raw[h]*p*q) <= p*q, "CRT")
                    # La vuelta añade casos pero nunca reduce la pérdida.
                    wrap = h-n if h > 0 else h+n
                    cycle = raw[h]-good[h]
                    if not mutant:
                        cycle += raw[wrap]-good[wrap]
                    direct = sum(1 for x in sets[p] if (x+h) % n in sets[q]
                                 and (x not in Y[p] or (x+h) % n not in Y[q]))
                    check(cycle == direct, "ciclo sin vuelta", n, p, q, h, cycle, direct)
                    check(0 <= cycle and err <= (cycle+1)*p*q, "reducción")
                    counts[2] += 1
                    counts[3] += int(raw[wrap] > good[wrap])
            testlist = [[0], [1, 1-n, n-1, -1],
                        sorted({1-n, -8, 0, 1, 2, 5, 6, 8, n-1})]
            for hs in testlist:
                K = len(hs)
                for depth in range(4):
                    blocks = [L[i::2**depth] for i in range(2**depth)]
                    total = Q(0)
                    for A in blocks:
                        a = sum((Q(1, p) for p in A), Q(0))
                        seq = Counter((x+h) % n for p in A for h in hs for x in sets[p])
                        energy = (sum(t*t for t in seq.values())-2*K*a*sum(seq.values())
                                  +n*K*K*a*a)
                        check(energy >= 0, "varianza")
                        total += energy
                    s = sum(Q(1, p) for p in L)
                    bound = (2*K*(n*s+len(L)) + K*K*(2*len(L)**2
                             + 4*(Q(n, L[0])+1) + 2*s*len(L)))
                    check(total <= bound, "control (5)", n, total, bound)
                    counts[4] += 1
    check(min(counts) > 0, "frontera sin ejercitar")
    return counts


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        cases = shifts(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        data = constants(), field(), linear()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK intervalos", cases, "constantes, campo, gamma", data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
