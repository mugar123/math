#!/usr/bin/env python3
"""B-265. Recuentos locales enteros, relaciones cortas y supresión de objetivos."""
from argparse import ArgumentParser
from itertools import combinations, product
from math import gcd, isqrt, prod


class Fallo(Exception):
    pass


def check(ok, *msg):
    if not ok:
        raise Fallo(" ".join(map(str, msg)))


def centered(r, m):
    return (r+m//2) % m-m//2


def dual(P, R, primes):
    # Representante más próximo al origen para h fijo de (8).
    # Las distancias se escalan por el producto de los tres denominadores.
    a, b, c = P
    p, q, _ = primes
    check(gcd(a, b, c) == 1, "mcd")
    norm = p*q*c*R
    for h in range(1, c):
        z, t = centered(-h*a, c), centered(-h*b, c)
        check((z or t) and (a*t-b*z) % c == 0, "origen duplicado")
        u = (a*t-b*z)//c
        check(t*a-z*b-u*c == 0, "relación")
        norm = min(norm, R*max(q*abs(z), p*abs(t)))
    return norm, p*q*c


def add_full(old, step, size):
    # Producto por 1 + x^step + ... + x^(2*size*step).
    width = (2*size+1)*step
    n = len(old)
    new = [0]*(n+width-step)
    for i in range(len(new)):
        v = new[i-step] if i >= step else 0
        if i < n:
            v += old[i]
        if i >= width:
            v -= old[i-width]
        new[i] = v
    check(sum(new) == (2*size+1)*sum(old), "masa al multiplicar")
    return new


def pyramid(P, L):
    hist = [1]
    for h, s in zip(P, L):
        hist = add_full(hist, h, s)
    return hist


def brute():
    total = 0
    for steps in ((3, 5, 7), (3, 5, 14), (3, 10, 14), (3, 5, 14, 22)):
        for L in product((1, 2, 4), repeat=len(steps)):
            h = pyramid(steps, L)
            ref = [0]*len(h)
            for x in product(*(range(2*m+1) for m in L)):
                ref[sum(a*b for a, b in zip(x, steps))] += 1
            check(h == ref, "convolución", steps, L)
            total += 1
    return total


def triple_solutions(P, sets, d):
    a, b, c = P
    t, u, v = sets
    return [(x, y, (d-a*x-b*y)//c) for x in t for y in u
            if (d-a*x-b*y) % c == 0 and (d-a*x-b*y)//c in v]


def genuine():
    n, R, x = 10**8, 100000, 50000000
    check(R**8 == n**5, "escala")
    all_primes = [p for p in range(2, 1001) if p**1000 > n**368
                  and p**8 <= n**3 and all(p % q for q in range(2, isqrt(p)+1))]
    chosen = (883, 919, 947, 997)
    check(set(chosen) <= set(all_primes) and len(all_primes) == 17, "franja")
    centers = {p: x if p in chosen else x+1 for p in all_primes}
    L = tuple(R//p for p in chosen)
    keep = []
    for p, limit in zip(chosen, L):
        good = set()
        for t in range(-limit, limit+1):
            if t == 0:
                continue
            valid = True
            for j in (-2, -1, 1, 2):
                y = x+j*t*p
                check(1 <= y <= n, "palabra")
                hit = {q for q, c in centers.items() if (y-c) % q == 0}
                valid &= hit == {p}
            if valid:
                good.add(t)
        keep.append(good)
    losses = [2*h+1-len(k) for h, k in zip(L, keep)]
    outcomes = []
    for m in (1, 2):
        P = tuple(p*(1 if i < 2 else m) for i, p in enumerate(chosen))
        removed = 0
        for i in range(4):
            three = tuple(v for j, v in enumerate(P) if j != i)
            ps = tuple(v for j, v in enumerate(chosen) if j != i)
            sizes = tuple(v for j, v in enumerate(L) if j != i)
            num, den = dual(three, R, ps)
            check(num > den, "separación", m, i)
            hist = pyramid(three, sizes)
            check(max(hist)*m*prod(ps) <= 17*R*R, "mayorante")
            removed += losses[i]*max(hist)
        hist = pyramid(P, L)
        start = len(hist)//2-m*R//2
        core = hist[start:start+m*R+1]
        lower, upper = min(core)-removed, max(core)
        check(lower > 0, "hueco", m, lower)
        outcomes.append((m, len(core), min(core), removed, lower, upper))
    return chosen, L, keep, losses, outcomes


def critical(P, L, keep, mutant):
    sols = triple_solutions(P[:3], keep[:3], 0)
    check(len(sols) > 0, "objetivo de tres")
    lost = {a for a, _, _ in sols}
    rest = [keep[0]-lost, *keep[1:3]]
    check(not triple_solutions(P[:3], rest, 0), "testigo no eliminado")
    check(len(lost) < len(keep[0])//2, "pérdida masiva")
    m = 37
    weight = (P[0], m*P[1], m*P[2], m*P[3])
    sets = [set(range(-s, s+1)) for s in L]
    sets[0] = {t for t in sets[0] if t % m}
    residues = {0}
    for group, a in zip(sets, weight):
        residues = {(h+a*t) % m for h in residues for t in group}
    check(gcd(*weight) == 1 and gcd(*weight[1:]) == m,
          "distinción de máximos comunes")
    if mutant:
        check(0 in residues, "el mcd global no basta", weight, m)
    check(0 not in residues, "residuo inesperado")
    return len(sols), len(lost), len(keep[0]), len(residues)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        cases = brute()
        primes, sizes, sets, losses, data = genuine()
        cut = critical(primes, sizes, sets, args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK fuerza", cases, "bajas", losses, "objetivos", data, "recorte", cut)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
