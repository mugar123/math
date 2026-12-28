"""Control aritmético parcial de las estimaciones A2 y A4–A8."""

from argparse import ArgumentParser
from fractions import Fraction as F


def check(ok, reason):
    if not ok:
        print("VIOLATION", reason)
        raise SystemExit(10)


def log_bounds(u):
    t = (u - 1) / (u + 1)
    check(0 < t < 1, "dominio de log")
    lo = 2 * sum(t ** (2*i+1) / (2*i+1) for i in range(10))
    return lo, lo + 2 * t**21 / (21*(1-t*t))


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    gap = F(".40")-F(".39")
    m = F(".004") if args.self_test else F(".003")
    check(min(gap / 3, F(".008")/2)-m > F(".0003"),
          "presupuesto de listas en A2")
    check(3*F(".008") < F(".40") and F(".008")+2*F(".39") < 1,
          "unicidad de la frecuencia")
    check(F(".368")-2*F(".18") == F(".008"), "concentración")
    check(F(".368")-2*F(".003") > F(".36"), "familia de perfiles")
    a, _ = log_bounds(F(390, 368))
    b, _ = log_bounds(F(60, 50))
    _, tail = log_bounds(F(600, 599))
    check(a*b*b > F(".0019") and tail < F(".00167") and
          a*b*b - tail > F(".0002"), "masa mínima A7")
    check(1-F(".599")-F(".39") == F(".011"), "franja residual")
    r = F(3, 10)
    count = 0
    for i in range(-20, 21):
        c = F(i, 10)
        d = min(r, max(-r, c))
        huber = c*c - max(0, abs(c)-r)**2
        check(huber == 2*c*d-d*d and 2*r*abs(c) <= r*r + huber,
              "recorte A4")
        for j in range(-20, 21):
            x = F(j, 10)
            other = (c+x)**2 - max(0, abs(c+x)-r)**2
            check(other <= huber + 2*d*x+x*x, "incremento A4")
            check(c*c - 2*x*c + x*x == (c-x)**2, "cuadrado A7")
            count += 1
    print("CONTROL_OK", "recortes", count)


if __name__ == "__main__":
    main()
