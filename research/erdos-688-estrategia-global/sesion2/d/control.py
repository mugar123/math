"""Exact finite checks for the ownership, supports and root cost in D15–D22."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
from math import prod


def check(ok, claim):
    if not ok:
        print("VIOLATION:", claim)
        raise SystemExit(10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    n = 200
    primes = (17, 19, 23, 29, 31, 37, 41, 43)
    check(all(q*q > n for q in primes), "pair uniqueness hypothesis")
    residues = (1, 1, 1, 1, 1, 1, 18, 5)
    X = {q: set(range(z, n+1, q)) for q, z in zip(primes, residues)}
    union = set.union(*X.values())
    D = {x: sum(x in row for row in X.values()) for x in union}
    W = {x: Q(x % 7 - 3, 5) + Q(x % 11 - 5, 9) for x in union}
    first = second = excess = Q(0)
    for row in X.values():
        m = Q(len(row), n)
        d = sum(W[x]/D[x] for x in row) / len(row)
        e = sum(W[x]**2/D[x] for x in row) / len(row)
        g = sum(1-Q(1, D[x]) for x in row) / len(row)
        check(d**2 <= e, "D15 Cauchy")
        first += m*d
        second += m*e
        excess += m*g
    check(n*first == sum(W.values()), "D15 mean")
    check(n*second == sum(w*w for w in W.values()), "D15 energy")
    check(n*excess == sum(D.values())-len(union), "D15 excess")
    for threshold in (Q(0), Q(1, 8), Q(1, 3), Q(2, 3)):
        S = {x for x in union if -W[x] > threshold}
        pairs = [p for row in X.values() for p in combinations(sorted(row & S), 2)]
        check(len(set(pairs)) == len(pairs) <= len(S)*(len(S)-1)//2, "D21 pairs")
    roots = {1, 18, 35}
    L = [q for q, z in zip(primes, residues) if prod(z-x for x in roots) % q == 0]
    first_visits = 0 if args.self_test else len(L)
    check(sum(len(X[q] & roots) for q in L) <= first_visits + len(roots)*(len(roots)-1)//2,
          "D22 first visits")
    check(1-Q("0.195")-Q("0.60")/2 == Q("0.505"), "D21 exponent")
    print("CONTROL_OK D15 D21 D22", len(union), len(L))


if __name__ == "__main__":
    main()
