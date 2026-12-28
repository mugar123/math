"""Exact thinning with rational survival probability, including repeated sites."""
from fractions import Fraction as F
from itertools import product
from math import comb
from sys import argv


def check(ok, label):
    if not ok:
        print("VIOLATION:", label)
        raise SystemExit(10)


def test_sampling(mutation):
    tested = 0
    for h in (1, 2, 4, 8, 128):
        for tau in (F(1, 2), F(1, 2*h+1), F(1, 2*h+3)):
            q = 1 - tau
            t = q / (2*h*tau)
            for x, y in product(range(13), repeat=2):
                value = F()
                for i, j in product(range(3), repeat=2):
                    if i > x or j > y or i+j not in (1, 2):
                        continue
                    sign = -1 if i == j == 1 and not mutation else 1
                    score = t/(2*h) if i+j == 1 else sign * 2 * t*t
                    value += comb(x, i)*comb(y, j)*tau**(i+j)*q**(x+y-i-j)*score
                check(value == q**(x+y)*F((x-y)**2, 4*h*h), "signed thinning")
                tested += 1
    return tested


def test_neighbors():
    tested = 0
    for d in product(range(3), repeat=8):
        y = [i for i, count in enumerate(d) for _ in range(count)]
        for h in (1, 2, 4):
            observed = 0
            for j in range(len(d)-2*h+1):
                left, right = sum(d[j:j+h]), sum(d[j+h:j+2*h])
                if left+right == 2:
                    observed += 1 if left != right else -1
            by_gap = 0
            for i in range(len(y)-1):
                lo = max(0, y[i+1]-2*h+1, 1+y[i-1] if i else 0)
                hi = min(len(d)-2*h, y[i], y[i+2]-2*h if i+2 < len(y) else len(d))
                by_gap += max(hi-lo+1, 0)
                by_gap -= 2*max(0, min(hi, y[i+1]-h)-max(lo, y[i]-h+1)+1)
            check(observed == by_gap, "neighbors with repeated visits")
            tested += 1
    return tested


def main():
    check(argv[1:] in ([], ["--self-test"]), "arguments")
    samples = test_sampling("--self-test" in argv)
    neighbors = test_neighbors()
    check(F(63, 100) + F(3692, 10000) + F(4, 10000) == 1-F(4, 10000), "D4")
    check(F(368, 1000)-2*F(110, 1000)-2*F(70, 1000) == F(8, 1000), "D7")
    check(F(1, 2)+2*F(1, 10) < F(3, 4), "adversarial edits")
    check(F(4, 3) - F(1, 368) > F(133, 100), "leaf threshold")
    print("CONTROL_OK", samples, "binomial identities,", neighbors, "neighbor sums")


if __name__ == "__main__":
    main()
