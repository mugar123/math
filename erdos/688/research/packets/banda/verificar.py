"""Controles finitos de B-57. Solo se redondea para imprimir."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def check(ok, detail):
    if not ok:
        print("VIOLATION:", detail)
        raise SystemExit(10)


def match(rows, fee=3):
    left = set(rows)
    edges = []
    for u, v in combinations(sorted(rows), 2):
        if u in left and v in left and set(u).isdisjoint(v):
            left.difference_update((u, v))
            edges.append((u, v))
    labels = set().union(*rows)
    cost = max(0, len(labels)-1)
    check(2*len(left) <= fee*cost,
          f"resto={sorted(left)} ordenadas={2*len(left)} limite={fee*cost}")
    check(4*len(edges) >= 2*len(rows)-fee*cost, "masa de contactos")
    return edges


def local_tests():
    count = 0
    pairs = list(combinations(range(6), 2))
    for k in range(len(pairs)+1):
        for rows in combinations(pairs, k):
            match(rows)
            count += 1
            if k <= 5 and all(v < 5 for u, v in rows):
                # Verificación complementaria de la clasificación de restos.
                if all(set(u).intersection(v) for u, v in combinations(rows, 2)):
                    check(not rows or set.intersection(*map(set, rows)) or
                          (k == 3 and len(set().union(*rows)) == 3), "familia intersectante")
    print("familias", count)


def arithmetic(n, primes, residues):
    hits = {}
    for p, r in zip(primes, residues):
        check(p**25 > n**9 and p**100 <= n**49 and
              all(p % d for d in range(2, isqrt(p)+1)), f"banda {p}")
        for x in range(r % p or p, n+1, p):
            hits.setdefault(x, set()).add(p)
    holes = n-len(hits)
    redundant = sum(max(0, len(h)-1) for h in hits.values())
    check(redundant == sum(map(len, hits.values()))-n+holes, "redundancia")
    lower = sum(n//(p*q) for p, q in combinations(primes, 2))
    mass = sum(len(h)*(len(h)-1)//2 for h in hits.values())
    check(lower <= mass <= lower+len(primes)*(len(primes)-1)//2, "redondeo")
    adj = {}
    count = 0
    for x, h in hits.items():
        if len(h) < 4:
            continue
        for u, v in match(list(combinations(sorted(h), 2))):
            count += 1
            for a, b in ((u, v), (v, u)):
                colors, used = adj.setdefault(a, (set(), set(a)))
                check(x not in colors and used.isdisjoint(b), f"vecindad {a} color {x}")
                colors.add(x)
                used.update(b)
    check(4*count >= 2*mass-3*redundant, "suma global")
    return count, max((len(colors) for colors, _ in adj.values()), default=0)


def grid_test():
    offsets = {i+4*j for i, j in product(range(3), repeat=2)}
    full = {(i, j, 1+i+16*j) for i, j in product(offsets, repeat=2)}
    for missing in (0, 1):
        edges = full - ({(0, 0, 1)} if missing else set())
        lost = {}
        rounds = 0
        while True:
            bad = set()
            for side, step in enumerate((16, 1)):
                for row in offsets:
                    incident = {e for e in edges if e[side] == row}
                    points = {e[2] for e in incident}
                    kept = set()
                    for z in points:
                        tile = {z+step*i for i in offsets}
                        if tile <= points:
                            kept.update(tile)
                    for e in incident:
                        if e[2] not in kept and e not in bad:
                            bad.add(e)
                            lost.setdefault((side, row), set()).add(e[2])
            if not bad:
                break
            edges -= bad
            rounds += 1
        check(len(edges) == (0 if missing else 81) and
              sum(map(len, lost.values())) + len(edges) == 81-missing, "poda")
        for (side, row), points in lost.items():
            step = (16, 1)[side]
            check(all(not {z+step*i for i in offsets} <= points for z in points),
                  f"cuadrícula en pérdidas {side} {row}")
        print("poda", missing, rounds, len(edges))


def logarithm(a, b):
    # log(a/b) = 2 atanh(t), con cola positiva acotada geométricamente.
    t = F(a-b, a+b)
    check(0 <= t < 1, "dominio del logaritmo")
    k = 18
    lo = 2*sum(t**(2*i+1)/(2*i+1) for i in range(k))
    return lo, lo + 2*t**(2*k+1)/((2*k+1)*(1-t*t))


def constants():
    rlo, rhi = logarithm(25, 9)
    r = rhi-1+F(1, 50000)
    for b, excluded, target in [(490, 0, 7500), (490, 50000, 420),
                                 (480, 30000, 340), (470, 10000, 210),
                                 (465, 200, 96), (465, 900, 7), (4646, 0, 12)]:
        s = logarithm(b, 3600 if b == 4646 else 360)[0]-F(excluded, 10**6)
        c = (s*s-3*r)/4
        check(s > 0 and c > F(target, 10**6), f"corte {b} exclusión {excluded}")
        print("banda", b, excluded, target, f"{float(c):.12f}")
    check(logarithm(4645, 3600)[1]**2 < 3*(rlo-1+F(1, 50000)), "corte inferior")
    check(logarithm(49, 36)[1]**2 < 7*(rlo-1), "umbral siete")
    scale = 10**14
    def down(a, b):
        return int(scale*logarithm(a, b)[0])
    mass = F(sum(down(i+1, i)*down(min(980, 1740-i-1), 720)
                 for i in range(720, 980)), scale**2)
    c = (mass-2*F(1, 5000)*logarithm(49, 36)[1]-3*r)/4
    check(c > F(44, 10**6), "escalera")
    print("escalera", f"{float(mass):.12f}", f"{float(c):.12f}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    match([(2, 3), (2, 5), (3, 5)], 2 if args.self_test else 3)
    local_tests()
    tests = 0
    for residues in product(range(3), repeat=4):
        arithmetic(10000, [29, 31, 37, 41], residues)
        tests += 1
    for n in (10000, 100000, 1000000):
        primes = [p for p in range(2, isqrt(n)+1) if p**25 > n**9 and
                  p**100 <= n**49 and all(p % d for d in range(2, isqrt(p)+1))][:6]
        count, degree = arithmetic(n, primes, [1]*4+[1+primes[0]*primes[1]]*2)
        check(degree >= 2, "testigo de dos vecinos")
        print("aritmética", n, count, degree)
    print("residuos", tests)
    grid_test()
    constants()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
