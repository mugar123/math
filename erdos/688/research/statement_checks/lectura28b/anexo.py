#!/usr/bin/env python3
"""Reproducción del orquestador de los casos de §5 de la revisión B-252."""
from argparse import ArgumentParser
from itertools import product
from math import isqrt


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def primes(n):
    return [p for p in range(2, n+1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def trim(n, P, a, step, mutate):
    S = [p for p in primes(2*P) if p > P]
    check(len(a) == len(S), "banda")
    def degree(i):
        return sum((i-z-step) % p == 0 for p, z in zip(S, a))
    return sum(x*(x-1)*(x-2) for x in map(degree, range(1, n+1))
               if x*x <= 4*len(S)-int(mutate))


def incidence():
    choices = steps = 0
    for n in range(2, 17):
        P = primes(n)
        all_sites = set(range(1, n+1))
        occupied = {}
        for p in P:
            for a in range(p):
                S = {i for i in all_sites if (i-(a+5*p)) % p == 0}
                b = sum(1 << (i-1) for i in range(a or p, n+1, p))
                check(b.bit_count() == len(S) and n//p <= len(S) <= (n+p-1)//p,
                      "longitud", n, p, a)
                occupied[p, a] = (S, b)
        minleft = n
        for z in product(*(range(p) for p in P)):
            choices += 1
            L, bits = all_sites.copy(), 2**n-1
            for p, a in zip(reversed(P), reversed(z)):
                S, b = occupied[p, a]
                prev = len(L)
                L.difference_update(S)
                bits &= ~b
                check(bits == sum(1 << (i-1) for i in L) and
                      0 <= prev-len(L) <= len(S), "extremo", n, p, z)
                steps += 1
                if n == 3 and z == (1, 2) and p == 3:
                    check(L == {1, 3}, "corte estricto")
            minleft = min(minleft, len(L))
            if n == 6 and z in ((0, 1, 3), (0, 1, 0)):
                check(L == ({5} if z[-1] else {3}), "orden de cuantificadores")
        if n in (2, 3, 6):
            check(minleft == {2: 1, 3: 0, 6: 1}[n], "óptimo", n)
    return choices, steps


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        cases = ((100, 43, [0]*6+[9, 10, 11], 120), (1000, 17, [0]*4, 24))
        for n, P, a, target in cases:
            table = tuple(trim(n, P, a, i, args.self_test) for i in (0, 1))
            check(table == (0, target), "recorte", n, P, table, "esperado", target)
        if args.self_test:
            return 1
        stats = incidence()
        check(stats == (125654, 747386), "barrido", stats)
        print("CONTROL_OK B-252 elecciones e incorporaciones", stats)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
