"""Rational enclosures for D9, A8 and a finite test of the phase construction."""
from fractions import Fraction as Q
import importlib.util
from itertools import product
from math import factorial
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("constants688", HERE.parents[1] / "d/comprobar.py")
bounds = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bounds)


def test_tilt():
    # A product with two low coordinates. Its tilted means and all single
    # coordinate projections are exact. No independence on [1,n] is assumed.
    primes = (5, 7)
    profiles = [[Q(1, p) - int(j == 0) for j in range(p)] for p in primes]
    beta = Q(2)
    weights = {(i, j): (1-beta*profiles[0][i]) * (1-beta*profiles[1][j])
               for i, j in product(*map(range, primes))}
    bounds.check(min(weights.values()) >= 0 and sum(weights.values()) == 35, "tilt")
    for k, p in enumerate(primes):
        for j in range(p):
            x = sum(w for z, w in weights.items() if z[k] == j)
            bounds.check(x*p/35 == 1-beta*profiles[k][j], "marginal")


def main():
    a, A = bounds.log_bounds(390, 368)
    b, B = bounds.log_bounds(600, 500)
    c = Q(368, 390)**3  # e^(-3a)
    p, P = (c*(3*x)**3/6 for x in (a, A))
    t, T = (1-c*sum((3*x)**k/factorial(k) for k in range(4)) for x in (A, a))
    bounds.enclosure((p, P), ".00074007977336", ".00074007977337")
    bounds.enclosure((t, T), ".00003338510852", ".00003338510854")
    bounds.enclosure((p/B, P/b), ".0040592006034", ".0040592006035")
    bounds.enclosure((2*b*(1-c), 2*B*(1-c)), ".05829327833", ".05829327834")
    # Change the sign of the penalty to verify that the enclosure detects it.
    sign = 1 if sys.argv[1:] == ["--self-test"] else -1
    gain = (a*p+sign*(1-a)*T, A*P+sign*(1-A)*t)
    bounds.check(0 < t <= T and gain[0] <= gain[1], "D9 penalty")
    bounds.enclosure(gain, ".00001152520241", ".00001152520243")
    # Alternative cost in C3. C's control also checks its trigonometric witness.
    bounds.check(Q("2.828428")**2 > 8, "sqrt")
    bounds.check((3/Q("2.828428")-1)*a*b-Q(".020")*(3*A)**3 > Q(".000536"), "C3")
    test_tilt()
    print("CONTROL_OK D9 A8 C3 tilt")


if __name__ == "__main__":
    try:
        main()
    except ArithmeticError as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10) from exc
