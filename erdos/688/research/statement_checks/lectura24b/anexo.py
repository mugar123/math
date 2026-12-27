"""Control racional extra de las igualdades y el redondeo de B-198."""
from fractions import Fraction as F
import sys


def require(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def log_bounds(q, depth=20):
    x = (q-1)/(q+1)
    require(0 < x < 1, "dominio de atanh")
    lo = 2*sum(x**(2*j+1)/(2*j+1) for j in range(depth))
    return lo, lo + 2*x**(2*depth+1)/((2*depth+1)*(1-x*x))


def check_numbers():
    r = F(33776, 10**6)
    goal = 1+F(25, 39)*r
    _, lo = log_bounds(F(25, 9))
    _, hi = log_bounds(F(10**8, 35999999))
    require(goal - lo > F(34, 10**9), "huecos")
    require(goal > hi, "corte")


def rise(b, change):
    return 0 if b < 1 else 1 - F(1, b) + change*(b == 3)


def slope(d):
    if d < 2:
        return 0
    if d < 4:
        return F(1, 2*d)
    return F(1, 2*(d-1))-F(1, (d-1)**3)


def slack(d, b, c, k=F(39, 25), h=F(1, 300)):
    return ((d-1)*slope(d)*(d*(d-2-b)+2*c) + (b-c)*rise(b, h)
            - (d-c)*rise(b+1, h) + F(d*b-c-d*(d-1), 2)
            + k*max(0, d-1) - max(0, b-1))


def main():
    check_numbers()
    delta = F(1, 10**6)
    k = F(39, 25)
    if "--self-test" in sys.argv:
        k -= delta
    for d, b in ((4, 2), (5, 3), (6, 4)):
        require(slack(d, b, 0, k) >= 0, "factor", d, b)
        require(slack(d, b, 0, k-delta) < 0, "mutación del factor", d, b)
    require(slack(4, 2, 0, k, F(1, 300)+delta) < 0, "aumento de h3")
    require(slack(5, 3, 0, k, F(1, 300)-delta) < 0, "disminución de h3")
    zeros = {(0, b, 0) for b in range(301) if b != 3}
    zeros.update(((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 1),
                  (4, 2, 0), (5, 3, 0), (6, 4, 0)))
    total = 0
    seen = set()
    for d in range(301):
        for b in range(301):
            c = min(d, b)
            total += c+1
            lhs = slack(d, b, 0)
            rhs = slack(d, b, c) if c else lhs
            require(min(lhs, rhs) >= 0, "negativo", d, b)
            # La dependencia en c es afín. Se incluyen todos los ceros interiores.
            if lhs == 0:
                seen.add((d, b, 0))
            if rhs == 0:
                seen.add((d, b, c))
                if lhs == 0:
                    seen.update((d, b, t) for t in range(1, c))
    require(seen == zeros, "ceros", seen ^ zeros)
    print("CONTROL_OK", total, "triples", len(seen), "igualdades")


if __name__ == "__main__":
    main()
