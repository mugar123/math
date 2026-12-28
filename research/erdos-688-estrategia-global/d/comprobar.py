"""Rational bounds for the conditional constants in criterio.md and two controls."""
from fractions import Fraction as Q
from math import factorial


def check(ok, claim):
    if not ok:
        raise ArithmeticError(claim)


def log_bounds(num, den):
    """Truncate 2*atanh(t) and majorise the remaining positive terms geometrically."""
    check(num > den > 0, "positive log")
    t = Q(num - den, num + den)
    lo = 2 * sum(t**k / k for k in range(1, 81, 2))
    return lo, lo + 2 * t**81 / (81 * (1 - t*t))


def bands(rows):
    lo = hi = 0
    prev = 500
    for s, v, u in rows:
        check(368 < u < 500 <= prev <= s < v and u+v < 1000, "bands")
        prev = v
        a, A = log_bounds(u, 368)
        b, B = log_bounds(v, s)
        lo += a*b
        hi += A*B
    return lo, hi


def enclosure(bounds, lower, upper):
    check(Q(lower) < bounds[0] <= bounds[1] < Q(upper), (lower, upper))


def exp_cut(bounds, lower, upper):
    """Check lower < exp(-1-x) < upper for all x between the given bounds."""
    ratio = Q(1) / Q(upper)
    check(log_bounds(ratio.numerator, ratio.denominator)[1] < 1+bounds[0], upper)
    ratio = Q(1) / Q(lower)
    check(log_bounds(ratio.numerator, ratio.denominator)[0] > 1+bounds[1], lower)


def main():
    check(log_bounds(1000, 368)[1] < 1, "1/e < .368")
    pilot = bands([(500, 600, 390)])
    enclosure(pilot, ".01058628258", ".01058628259")
    exp_cut(pilot, ".3640055069", ".3640055070")
    goal = log_bounds(25, 9)
    enclosure(tuple(x-1 for x in goal), ".02165124753", ".02165124754")
    check(pilot[1] < goal[0]-1, "one pair cannot give .36")
    rows = [(500, 540, 459), (540, 580, 419), (580, 610, 389)]
    mass = bands(rows)
    enclosure(mass, ".0290791171152", ".0290791171153")
    gain = tuple(3*x/4 for x in mass)
    enclosure(gain, ".0218093378364", ".0218093378365")
    check(gain[0] > goal[1]-1, "joint threshold")
    exp_cut(gain, ".3599430919", ".3599430921")
    # Independent high residues, as in C's review of D.
    amax = max(log_bounds(u, 368)[1] for _, _, u in rows)
    bsum = sum(log_bounds(v, s)[1] for s, v, _ in rows)
    check(bsum / (4*(1-amax)) < Q(".064"), "independent benchmark")
    # A and B's counterexample to the convex pilot.
    r = Q(".016")
    c, C = (x-r for x in log_bounds(600, 500))
    rho = sum(-(-r)**k / factorial(k) for k in range(1, 9))
    Rho = rho + r**9 / factorial(9)
    enclosure((r-(1-c)*Rho, r-(1-C)*rho), ".00276", ".00278")
    a = log_bounds(390, 368)[1]
    check(c*(1-C)*rho*(1-Rho) > Q(".0465")**2 > a*(C+r)**2, "convex pilot")
    # In CR2, exp(-a) = 368/390 exactly. This is a gain on a model mask only.
    cr2 = tuple(b_i * Q(368, 390) * a_i**2 / 4
                for a_i, b_i in zip(log_bounds(390, 368), log_bounds(600, 500)))
    enclosure(cr2, ".00014500138", ".00014500140")
    enclosure((pilot[0]-cr2[1], pilot[1]-cr2[0]), ".01044128119", ".01044128120")
    print("OK: conditional margins for one and three pairs, independent benchmark, mixture and CR2.")


if __name__ == "__main__":
    main()
