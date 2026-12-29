"""Independent exact checks of the example in Section 1. Python 3, no dependencies."""

from fractions import Fraction as Q
from math import factorial


# Sparse Cartesian polynomials. An index (i, j) stands for x**i * p**j.
def mul(*factors):
    out = {(0, 0): Q(1)}
    for poly in factors:
        product = {}
        for (i, j), a in out.items():
            for (k, l), b in poly.items():
                key = (i + k, j + l)
                product[key] = product.get(key, 0) + a * b
        out = product
    return out


def moment(n):
    """Moment of exp(-x**2)/sqrt(pi)."""
    if n % 2:
        return Q(0)
    return Q(factorial(n), 4 ** (n // 2) * factorial(n // 2))


def mean(*factors):
    return sum(a * moment(i) * moment(j) for (i, j), a in mul(*factors).items())


def check(name, actual, expected):
    if actual != expected:
        raise ArithmeticError(f"{name} gave {actual}, expected {expected}")


def main():
    x, p = {(1, 0): 1}, {(0, 1): 1}
    r = {(2, 0): 1, (0, 2): 1}
    a = {}
    for n, coeff in enumerate((-2, 6, -6, Q(4, 3))):
        for key, value in mul(*([r] * n)).items():
            a[key] = a.get(key, 0) + coeff * value
    b = {(3, 0): 1, (1, 2): -3}
    check("vacuum", (mean(), mean(r)), (1, 1))
    check("radial", (mean(a), mean(r, a), mean(r, r, r, a)), (0, 6, 372))
    check("radial powers", (mean(a, a), mean(a, a, a)), (244, 173392))
    check("odd terms", (mean(b), mean(a, b), mean(a, a, b), mean(b, b, b)), (0,) * 4)
    check("even terms", (mean(b, b), mean(a, b, b)), (3, 186))
    for k in (x, p):
        check("centering", (mean(k), mean(k, a), mean(k, b)), (0, 0, 0))
        check("diagonal", (mean(k, k), mean(k, k, a), mean(k, k, b)), (Q(1, 2), 3, 0))
    check("off diagonal", (mean(x, p), mean(x, p, a), mean(x, p, b)), (0, 0, 0))
    print("Cartesian Gaussian moments verified through degree 18.")

    t = Q(1, 10**6)
    eps = t**2
    w = 1 - eps
    u2 = Q(14, 3) * t
    check("discriminant", 4 * Q(5, 4) * Q(14, 15), Q(14, 3))
    check("radial split", 6 * 72**2, 31104)
    if min(t * (Q(1, 8) - t), Q(1, 15) - 31106 * t) <= 0:
        raise ArithmeticError("positivity")
    z2 = t**2 * mean(a, a) + u2 * mean(b, b)
    z3 = t**3 * mean(a, a, a) + 3 * t * u2 * mean(a, b, b)
    seed = z2 / 2 - z3 / 6 - t * mean(r, a)
    check("seed", seed, t - 312 * t**2 - Q(86696, 3) * t**3)

    # Displacements equal -eps and w in units 1/sqrt(eps*w) in each axis.
    check("shift mean", w * (-eps) + eps * w, 0)
    check("shift covariance", (w * eps**2 + eps * w**2) / (eps * w), 1)
    v = Q(1, 2) + 3 * w * t + 1
    det = v**2 - 1
    # Bound log(10) by 9, log(1+6t) by 6t, and log(R) below by 1 - 1/R.
    cost = eps * (1 + 12 * 9)
    dw = w * seed - cost
    d3 = (1 - det / v**2) / 2 - w * 6 * t - 2 * cost
    for name, lower, target in (("Wigner", dw, Q(9, 10**7)), ("HJC", d3, Q(1, 5))):
        if lower <= target:
            raise ArithmeticError(name)
        print(f"{name} deficit at least {lower} > {target} nats.")


if __name__ == "__main__":
    main()
