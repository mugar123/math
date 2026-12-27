"""Orquestador. Mutaciones de la revisión de B-251 con n entero y cotas racionales."""
from fractions import Fraction as Q
import sys


def require(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        sys.exit(10)


def main():
    altered = sys.argv[1:] == ["--self-test"]
    require(altered or not sys.argv[1:], "opción desconocida")
    # log 2 = 2 atanh(1/3). Tras el primer término, 1/(2j+1) <= 1/3.
    z = Q(1, 3)
    lhs, rhs = 2*z, 2*z + 2*z**3/(3*(1-z*z))
    require(Q(2, 3) == lhs < rhs < Q(7, 10), "log 2")
    n = 2**160
    scale = Q(1, 1240)
    lo, hi = 160*lhs, 160*rhs
    require(n**3 == (2**24)**20 and Q(1, 2**24) < scale, "potencia de la ventana")
    require(40 < lo and 11*scale*hi <= 1 < 12*scale*lo, "ejemplo en la frontera")
    require(Q(3, 2)*scale*lo > Q(1, 8), "coste excluido")
    coeff = 11 if altered else 12
    if coeff * scale * hi <= 1:
        require(Q(3, 2)*scale*lo <= Q(1, 8),
                "n=2^160, V=1/1240, rebajar 12 a 11 rompe la ventana")
    require(Q(3, 2)/coeff == Q(1, 8), "extremo admisible")
    require(1000-Q(3, 2)*640 == 40 and 1000-Q(3, 2)*667 < 0, "reserva")
    require(Q(1, (2*10**10)*4000000) / Q(1000, 10**20) == Q(5, 4), "escala")
    print("CONTROL_OK n 2^160 V 1/1240 reserva 40 razon 5/4")


if __name__ == "__main__":
    main()
