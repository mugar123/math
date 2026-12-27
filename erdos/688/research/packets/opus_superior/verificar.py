#!/usr/bin/env python3
"""Cálculo independiente del orquestador para B-238. Solo intervalos racionales."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial


class Error(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Error(" ".join(map(str, data)))


@lru_cache(None)
def log(x):
    z = (x-1)/(x+1)
    check(abs(z) < Q(1, 2), "dominio de atanh")
    m = 28
    s = 2*sum(z**i/i for i in range(1, 2*m, 2))
    t = 2*abs(z)**(2*m+1)/((2*m+1)*(1-z*z))
    return s-t, s+t


def li2(x):
    check(0 < x <= Q(1, 2), "dominio del dilogaritmo")
    m = 51
    s = sum(x**i/i**2 for i in range(1, m+1))
    return s, s+x**(m+1)/((m+1)**2*(1-x))


def series():
    # 1/e por la serie alternada. Intervalo externo para acotar la altura.
    a = sum(Q((-1)**i, factorial(i)) for i in range(21))
    x, y = Q("0.3678794411714423"), Q("0.3678794411714424")
    check(x < a-Q(1, factorial(21)) < a < y, "extremos 1/e")
    lo, hi = li2(x)[0], li2(y)[1]
    l2, h2 = log(Q(2))

    def s(z):
        lz, hz = log(z)
        dl, dh = li2(z)
        check(1+lz > 0, "producto positivo")
        return l2*(1+lz)+lo-dh, h2*(1+hz)+hi-dl

    u, v = s(Q(1, 2))
    j, k = s(Q(2, 5))
    pair = (1-h2)**2/2, (1-l2)**2/2
    rho = u+pair[0], v+pair[1]
    z = Q("0.49")
    check(s(z)[1] < (1+log(z)[0])**2/2, "comparación a 0,49")
    check(j*j > 2*Q("0.053")**3, "potencia de W")
    return (u, v), (j, k), pair, rho


def box(c, a, b):
    # f'=g/(x(1-x)). El factor log(2-2x) decrece y log(x/c) crece.
    def terms(x):
        lo, hi = log(x)
        if c is None:
            return 1+lo, 1+hi
        return lo-log(c)[1], hi-log(c)[0]

    al, ah = terms(a)
    bl, bh = terms(b)
    rl, rh = log(2-2*a)
    sl, sh = log(2-2*b)
    check(0 < al and 0 < sl and 0 < a < b < Q(1, 2), "dominio")
    check((1-a)*rl > a*ah and (1-b)*sh < b*bl, "derivadas")
    return al*sl, bh*rh


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        S, T, B, D = series()
        M = box(None, Q("0.43331873752619"), Q("0.43331873752620"))
        N = box(Q("0.36"), Q("0.42925631387468"), Q("0.42925631387469"))
        H = -1-log(Q("0.36"))[1], -1-log(Q("0.36"))[0]
        check(M[1] < H[0] and H[1] < N[0] and N[1] < S[0], "rectángulos")
        ref = ((S, "0.039207927525"), (T, "0.017494156065"),
               (B, "0.047079326399"), (D, "0.086287253924"),
               (M, "0.020513500000" if args.self_test else "0.020495712948"),
               (N, "0.023283860770"), (H, "0.021651247531"))
        for (lo, hi), value in ref:
            check(Q(value) < lo <= hi < Q(value)+Q(1, 10**12),
                  "cota decimal", value, "dígitos observados", int(lo*10**12))
        if args.self_test:
            return 1
        print("CONTROL_OK S, S(0.1), B, rho, M, N, exceso", *(v for _, v in ref))
    except Error as error:
        print("VIOLATION:", error)
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
