"""Contraste de integración de B-244. Orquestador, a partir de las pruebas de Opus.

Intervalos racionales cerrados para log, con la serie de atanh y resto geométrico.
Se prueba cada intervalo real [m,m+1) completo para m entre 1 y 160.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import sys


def require(ok, text):
    if not ok:
        print("VIOLATION:", text)
        sys.exit(10)


def log_unit(t):
    require(1 <= t <= 2, "argumento fuera de [1,2]")
    z = (t-1)/(t+1)
    terms = 14
    a = sum(2 * z**k/k for k in range(1, 2 * terms, 2))
    b = 2 * z**(2 * terms + 1)/((2 * terms + 1) * (1-z*z))
    return a, a+b


@lru_cache(None)
def log(m):
    require(m > 0, "dominio de log")
    k = m.bit_length()-1
    a, b = log_unit(Q(m, 1 << k))
    c, d = log_unit(Q(2))
    return a+k*c, b+k*d


def main():
    altered = sys.argv[1:] == ["--self-test"]
    require(altered or not sys.argv[1:], "opción desconocida")
    upper = Q(7, 10) if altered else Q(2)
    lo = hi = tail_l = tail_u = Q(0)
    for m in range(1, 161):
        a, b = log(m)
        if m > 1 and all(m % d for d in range(2, isqrt(m)+1)):
            lo += a/m
            hi += b/m
            tail_l += a/(m*(m-1))
            tail_u += b/(m*(m-1))
        require(lo-log(m+1)[1] >= -3 and hi-a <= log(4)[0],
                f"extremos reales para m={m}")
        require(tail_l <= upper, f"suma de potencias por encima del tope {upper} en m={m}")
        require(tail_u <= upper, "el intervalo racional no certifica el tope")
        if m == 20:
            require(Q("0.96353") < tail_l+(a+2)/20 <= tail_u+(b+2)/20 < Q("0.96354"),
                    "resto telescópico en 20")
        if m == 100:
            require(Q("3.36947") < lo <= hi < Q("3.36948"), "masa ponderada en 100")
    print("CONTROL_OK intervalos_reales 160 resto20 (0.96353,0.96354) T100 (3.36947,3.36948)")


if __name__ == "__main__":
    main()
