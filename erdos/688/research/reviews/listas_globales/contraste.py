"""B-225. Contraste del orquestador mediante el signo de la cuadrática."""
from fractions import Fraction as Q
import sys


def need(test, *msg):
    if not test:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def log_bound(y):
    u = (y-1)/(y+1)
    need(0 <= u < Q(1, 5), "serie")
    a = 2*sum(u**k/k for k in range(1, 31, 2))
    return a, a+2*u**31/(31*(1-u*u))


def run(mutate):
    scale = 10**10
    sl, su = log_bound(Q(499, 368))
    for label, h, k, m0, m, g, x in [
            ("D", 490, 39, 392115338891, 395988882016, 102849179, 4900917330),
            ("T", 390, 3, 38218723442, 38504779590, 498406803, 3948201880),
            ("R", 368, 3, 32838225111, 33069738586, 2310087138, 3948201880)]:
        bl, bu = log_bound(Q(499, h))
        for t, z in [(Q(0), m0), (Q(1, 100), m)]:
            # La cuadrática es estrictamente decreciente en s e y
            # en todo el rectángulo 0 <= s <= 2/5, 0 <= y <= 2.
            def p(s, y):
                need(0 < s < Q(2, 5) and 0 < y < 2, "caja")
                return 2*(1-s)-2*(1-t*s)*y+t*(2-t)*y*y
            need(p(su, (Q(z-1, scale)-1)*bu) > 0, "media inferior", label, t)
            if mutate:
                z -= 1
            need(p(sl, (Q(z, scale)-1)*bl) < 0, "media superior", label, t)
            if t:
                need(p(sl, k*(1-Q(g, scale))*bl) < 0, "garantía inferior", label)
                need(p(su, k*(1-Q(g+1, scale))*bu) > 0, "garantía superior", label)
                lower = log_bound(Q(499*scale, 1000*x))[0]
                upper = log_bound(Q(499*scale, 1000*(x+1)))[1]
                need(p(sl, k*lower) < 0 < p(su, k*upper), "exponente", label)
        print(label, m0, m, g, x)
    print("CONTROL_OK B-225")


if __name__ == "__main__":
    run("--self-test" in sys.argv)
