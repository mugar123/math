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


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, 0) + value
    return {key: v for key, v in out.items() if v}


def scale(a, poly):
    return {k: a * v for k, v in poly.items()}


def wigner_ratio(poly):
    """Integrate an even kernel polynomial in (x,y), divided by the vacuum transform.

    For the phase exp(-2ipy), integration by parts gives
    M(j+1)=(-ip) M(j) + (j/2) M(j-1), M(0)=1, M(1)=-ip.
    Internally a monomial (0,k) stands for (-ip)^k.
    """
    u = {(0, 1): Q(1)}
    m = [{(0, 0): Q(1)}, u]
    for j in range(1, max(k for _, k in poly)):
        m.append(add(mul(u, m[j]), scale(Q(j, 2), m[j - 1])))
    out = add(*(mul({(i, 0): a}, m[j]) for (i, j), a in poly.items()))
    if any(k % 2 for _, k in out):
        raise ArithmeticError("nonreal Wigner ratio")
    return {(i, k): (-1)**(k // 2) * a for (i, k), a in out.items()}


def check_kernel(x, y, a, b):
    # Acting on a multiple of the vacuum, the unnormalized raising map is 2x-d/dx.
    one = {(0, 0): Q(1)}
    h = one
    for _ in range(3):
        dh = {(i - 1, 0): i * c for (i, _), c in h.items() if i}
        h = add(scale(2, mul(x, h)), scale(-1, dh))
    check("Hermite normalization", (mean(h), mean(h, h)), (0, 2**3 * factorial(3)))
    check("H3", h, {(3, 0): 8, (1, 0): -12})

    def shift(sign):
        z = add(x, scale(sign, y))
        return add(*(scale(c, mul(*([z] * i))) for (i, _), c in h.items()))

    hp, hm = shift(1), shift(-1)
    diag = scale(Q(1, 48), wigner_ratio(mul(hp, hm)))
    check("diagonal kernel", add(diag, scale(-1, one)), a)
    check("off-diagonal kernel", wigner_ratio(add(hp, hm)), scale(16, b))
    check("squared coherence coefficient", Q(7, 8) * Q(16**2, 48), Q(14, 3))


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
    check_kernel(x, p, a, b)
    print("Hermite and Wigner kernel polynomials verified.")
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
    # (R-48)^2(R+24)/12 equals R^3/12 - 6R^2 + 4608.
    left = add(r, {(0, 0): -48})
    right = add(r, {(0, 0): 24})
    check("radial minimum", scale(Q(1, 12), add(mul(left, left, right))),
          add(scale(Q(1, 12), mul(r, r, r)), scale(-6, mul(r, r)), {(0, 0): 4608}))
    if min(t * (Q(1, 8) - t), Q(1, 15) - 4610 * t - Q(1, 20)) <= 0:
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
    # exp(q) dominates the finite sum. With q=2303/1000 this proves log(10)<q.
    q = Q(2303, 1000)
    if sum(q**k / factorial(k) for k in range(10)) <= 10:
        raise ArithmeticError("log(10)")
    cost = eps * (1 + 12 * q)
    dw = w * seed - cost
    # Half the logarithm of v^2/det is atanh(y). All omitted terms are positive.
    y = (v**2 - det) / (v**2 + det)
    if not 0 < y < 1:
        raise ArithmeticError("series domain")
    ig = sum(y**j / j for j in range(1, 16, 2))
    if ig <= Q("0.2938917324"):
        raise ArithmeticError("Gaussian correction")
    d3 = ig - w * 6 * t - 2 * cost
    for name, lower, target, requested in (
        ("Wigner", dw, Q("0.0000009996593"), Q("0.00000099957")),
        ("HJC", d3, Q("0.2938857323"), Q("0.29388")),
    ):
        if not lower > target > requested:
            raise ArithmeticError(name)
        # Report a downward rounding, with no floating-point computations.
        k = lower * 10**18
        print(f"{name} deficit >= 0.{k.numerator // k.denominator:018d} > {target} nats.")


if __name__ == "__main__":
    main()
