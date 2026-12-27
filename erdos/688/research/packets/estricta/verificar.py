"""B-123. Certificados racionales y pruebas de la fórmula de filas."""
from argparse import ArgumentParser
from fractions import Fraction as F


def check(ok, detail):
    if not ok:
        print("VIOLATION:", detail)
        raise SystemExit(10)


def log_bounds(x):
    # log(x) = k log(2) + log(y), 1 <= y < 2
    def series(y):
        z = (y-1)/(y+1)
        s = 2*sum(z**i/i for i in range(1, 25, 2))
        return s, s+2*z**25/(25*(1-z*z))

    y, k = F(x), 0
    check(y > 0, "dominio de log")
    while y < 1:
        y *= 2
        k -= 1
    while y >= 2:
        y /= 2
        k += 1
    lo, hi = series(y)
    a, b = series(F(2))
    return lo+min(k*a, k*b), hi+max(k*a, k*b)


def costs(h):
    a, u = 1-h, 1-2*h
    j = (-F(3, 2)+1/a +
         (a*a*log_bounds(a)[1]+h*h*log_bounds(h)[1]
          -u*u*log_bounds(u)[0])/(2*a*h))
    w = (1-((1-u*u)/2-2*u*(1-u)-u*u*log_bounds(u)[1])/(4*h))/a
    return j, w


def rows(h):
    # En escala entera, todos los vértices de las sumas por fase son enteros.
    n, b = h.denominator, h.numerator
    a = n-b
    for t in range(1, n+1):
        m = max(sum(min(x, b, n-x) for x in range(y, n+1, t))
                for y in range(t))
        p, q = a % t, b % t
        check(t*m == a*b+min(p, q)*(t-max(p, q)), (h, t, m))


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    for n in range(3, 21):
        for i in range(1, (n+1)//2):
            rows(F(i, n))
    rows(F(9, 50))
    j, w = costs(F(9, 50))
    gap = 1-j-w
    target = F(112, 1000) if args.self_test else F(1111, 10000)
    check(gap > target, f"ahorro certificado insuficiente para {target}")
    cgap = -costs(F(1, 3))[0]
    check(cgap > F(405, 1000), "cota de C")
    loss = F(1, 41)+sum(F(1, j) for j in range(1, 41))/401
    k = sum(log_bounds(F(401, j+1))[1]/j for j in range(1, 41))
    check(loss < F(36, 1000) and k < 18, "pérdidas de fase")
    check(target-F(36, 1000) > F(18, 240), "pendiente")
    check(F(369, 18000)*log_bounds(2)[0] > F(14, 1000), "separación inferior")
    print(f"ahorro >= {float(gap):.10f} margen ~ {float(gap-target):.10f}")
    print(f"gamma-C >= {float(cgap):.10f} A ~ {float(loss):.10f} K ~ {float(k):.10f}")
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
