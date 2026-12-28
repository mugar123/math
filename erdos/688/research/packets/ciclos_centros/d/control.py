"""Modelo racional de revelación de columnas enteras y cobertura truncada."""
from fractions import Fraction as Q
from itertools import product
import sys

W = (Q(1, 4), Q(1, 8), Q(1, 3), Q(1, 6), Q(2, 5))
COLUMNS = (((0, 3), (2, 4)), ((1, 4),), ((3, 4), (0, 2)), ((0, 1, 2),))
EMPTY = ()
BETA = max(sum(W[x] for x in col) for row in COLUMNS for col in row)


def check(test, why):
    if not test:
        print("VIOLATION:", why)
        raise SystemExit(10)


def dist(row):
    # t = 2 log(4/3), luego 1 - exp(-t/l) es racional para l = 1, 2.
    p = 1 - Q(3, 4) ** (2 // len(row))
    return [(EMPTY, 1 - len(row)*p)] + [(c, p) for c in row]


def states(rows):
    for entries in product(*(dist(row) for row in rows)):
        prob = Q(1)
        for _, p in entries:
            prob *= p
        yield tuple(c for c, _ in entries), prob


def value(options, caps):
    return sum(w * min(h, sum(x in col for col in options))/h
               for x, (w, h) in enumerate(zip(W, caps)))


def average(prefix, rest, caps):
    return sum(prob*value(prefix + tail, caps) for tail, prob in states(rest))


def main():
    altered = sys.argv[1:] == ["--self-test"]
    check(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    check(Q(".436") - Q(".06") == Q(".376") > Q(".369"), "exponentes")
    check(Q(".490") - Q(".054") == Q(".436"), "peso máximo")
    check(sum(W) <= 2, "masa")
    for x in range(len(W)):
        p0 = sum(p for cols, p in states(COLUMNS) if all(x not in col for col in cols))
        two_m = sum(2 // len(row) for row in COLUMNS if any(x in col for col in row))
        check(p0 == Q(3, 4)**two_m, "probabilidad de no recibir marca")
    tests = 0
    for caps in ((1,)*5, (1, 2, 3, 2, 2), (3, 4, 2, 1, 4)):
        budget = Q(0)
        for i, row in enumerate(COLUMNS):
            rest = COLUMNS[i+1:]
            b = average((), COLUMNS[i:], caps) - average((), rest, caps)
            budget += b
            for prev, _ in states(COLUMNS[:i]):
                ref = average(prev, rest, caps)
                z = []
                for col, p in dist(row):
                    # Alteración deliberada. Admitir dos columnas del mismo primo.
                    take = tuple(row) if altered and i == 0 and col else (col,)
                    v = average(prev + take, rest, caps) - ref
                    check(0 <= v <= BETA, "se excede el peso de una columna")
                    z.append((v, p))
                mean = sum(v*p for v, p in z)
                check(mean <= b, "incrementos decrecientes")
                check(sum((v-mean)**2*p for v, p in z) <= BETA*b, "varianza")
                tests += 1
        check(budget == average((), COLUMNS, caps) <= 2, "telescopado")
    print("CONTROL_OK", tests, "pasados con tres perfiles de truncación. Peso máximo", BETA)


if __name__ == "__main__":
    main()
