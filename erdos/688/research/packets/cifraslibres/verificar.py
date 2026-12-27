"""Control exacto del cociente de grado dos, fronteras y multiplicidades de cifras."""
from fractions import Fraction as F
from itertools import product
from math import floor, gcd
import sys


def require(ok, label):
    if not ok:
        print("VIOLATION:", label)
        raise SystemExit(10)


def add(v, w):
    return tuple(a + b for a, b in zip(v, w))


def poly(a, v):
    x, y = v
    c, d, e, f, g, h = a
    return c + d*x + e*y + f*x*x + g*x*y + h*y*y


def shift(a, v):
    x, y = v
    _, d, e, f, g, h = a
    return (poly(a, v), d+2*f*x+g*y, e+g*x+2*h*y, f, g, h)


def mul(a, b):
    v, p = a
    w, q = b
    return add(v, w), add(shift(p, w), q)


def inv(a):
    v, p = a
    w = tuple(-x for x in v)
    return w, tuple(-x for x in shift(p, w))


def phase(a, wrong=False):
    v, p = a
    return poly(p, tuple((1 if wrong else -1) * floor(x) for x in v)) % 1


def lattice():
    count = 0
    z = ((0, 0), (0, 0, 0, 0, 0, 0))
    u = ((F(-3, 5), F(4, 9)), (1, -3, 2, -1, 0, F(4, 7)))
    p = tuple(F(x, 17) for x in (2, 1, -3, 6, 4, 5))
    for j in range(-19, 20):
        v = (F(j, 5), F(j*j-9, 7))
        a = (v, p)
        require(mul(inv(a), a) == z == mul(a, inv(a)), "inversa")
        require(mul((add(v, (2, -3)), p), inv(a)) == ((2, -3), z[1]), "diferencia")
        for r, s in product(range(-2, 3), repeat=2):
            b = ((r, s), (2, r, s, r+s, 1, -2))
            require(mul(mul(a, b), u) == mul(a, mul(b, u)), "asociatividad")
            require(phase(mul(a, b)) == phase(a), "cociente derecho")
            count += 1
    return count


def split():
    count = roots = 0
    for b in (3, 4, 7):
        for j in (-1, 0, 1):
            for t in range(1, 150):
                a = t % b
                u = 5*t*t - 19*t + 1
                alpha = F((5*a*a - 19*a + 1) % b, b)
                v = F(j*(t-70)**2, 49) - F(1, b)
                replacement = F(u, b) - alpha + floor(v+alpha) + F(1, 2)
                require(floor(replacement) == floor(F(u, b)+v), "sustitución del piso")
                require(replacement % 1 == F(1, 2), "separación de la frontera")
                roots += int((v+alpha) % 1 == 0)
                count += 1
    require(roots > 0, "no se probó ninguna raíz entera")
    return count, roots


def digits():
    count = crossings = 0
    for q in (2, 3, 5, 7, 11):
        n = q**3
        for a in range(-q, q+1):
            if gcd(a, q) != 1:
                continue
            for b in (-2*n-1, 0, q-1):
                chart = [((a*t+b) % q, ((a*t+b)//q) % q, ((a*t+b)//(q*q)) % q)
                         for t in range(1, n+1)]
                require(len(set(chart)) == n, "carta sin permutación")
                small = [t for t, (x, y, z) in enumerate(chart, 1) if (z-x*y) % q == 0]
                require(len(small) == q*q, "superficie z=xy")
                for t in small:
                    require(((a*t+b)//(q*q) - (a*t+b)*((a*t+b)//q)) % q == 0,
                            "equivalencia de cifras y pisos")
                for p, r in ((2, 3), (3, 5), (5, 7)):
                    l = [t for t in small if (t-a) % p == 0 and (t-b) % r == 0]
                    residue = next(t for t in range(p*r) if (t-a) % p == (t-b) % r == 0)
                    require(l == [t for t in small if t % (p*r) == residue], "cruces por clase")
                    crossings += len(l)
                count += 1
    return count, crossings


def main():
    v = ((F(1, 2), 0), (0, F(1, 5), 0, 0, 0, 0))
    b = ((1, 0), (0, 0, 0, 0, 0, 0))
    wrong = "--self-test" in sys.argv
    require(phase(v, wrong) == phase(mul(v, b), wrong), "signo del piso en el cociente")
    cells = lattice()
    parts, roots = split()
    charts, crossings = digits()
    print("CONTROL_OK", "traslaciones", cells, "pisos", parts, "raíces", roots,
          "cartas", charts, "cruces", crossings)


if __name__ == "__main__":
    main()
