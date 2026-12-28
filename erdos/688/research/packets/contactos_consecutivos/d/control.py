"""Cotejo de D con racionales y escenarios finitos. No demuestra el supuesto (L)."""
import argparse
from fractions import Fraction as F
from itertools import product


def exigir(p, razon):
    if not p:
        raise ValueError(razon)


def escalas(duplicar):
    lo, hi, t = F(9998, 10000), F(9999, 10000), F(4975, 10000)
    pmin, pmax = F(368, 1000), F(369, 1000)
    qmin, qmax = F(490, 1000), F(493, 1000)
    rmin, rmax = F(496, 1000), F(499, 1000)
    # e > sum_{i=0}^8 1/i!. Sin redondeos en el límite inferior.
    a = F(1)
    e = F(1)
    for k in range(1, 9):
        a /= k
        e += a
    exigir(lo*pmin*e > 1, "la primera banda no está asegurada en el corte crítico")
    exigir(lo < hi < 1 and pmax < lo*qmin < qmin < lo*qmax < qmax < rmin,
           "orden de las familias")
    exigir(rmin < lo*t < hi*t < rmax, "extremos de los bloques")
    base = 4 if duplicar else 5
    exigir(base**t.numerator > 2**t.denominator, "bloques consecutivos solapados")
    exigir(2*rmax < 1 and pmax + t < 1, "redondeos")
    # D2 para N=5^m y extremos pequeños y grandes, sin tomar logaritmos.
    total = 0
    for m in (50000, 70031, 123456, 400000, 1538791):
        js = [j for j in range(int(m*lo), int(m*hi)+1) if m*lo <= j <= m*hi]
        exigir(abs(F(len(js)) - m*(hi-lo)) <= 1, "número de escalas")
        for j in js:
            exigir(m*lo*pmin <= j*pmin < j*pmax <= m*pmax, "P+")
            exigir(m*lo*qmin <= j*qmin <= m*qmin < m*lo*qmax <= j*qmax <= m*qmax, "T")
            # Usar 2 < 5 en el extremo superior.
            exigir(m*rmin < j*t < j*t+1 <= m*rmax, "Q")
            total += 1
    return total


def cadenas():
    # Etiquetas de visitas, con fase conservada o cambiada.
    # Medimos 1-f(v) y 1-f(v)f(w) en cadenas abiertas y en ciclos.
    cuenta = 0
    for rho in [F(0), F(1, 400), F(1, 9), F(1, 2), F(1)]:
        for xs in product([F(1), F(0), -rho/2, -rho], repeat=4):
            coste = sum(1-x for x in xs)
            for pasos in [[(0,1),(1,2),(2,3)], [(0,2),(2,1)], [(1,3),(3,1)], []]:
                producto = sum(xs[i]*xs[j] for i,j in pasos)
                exigir((1-rho)*coste <= 4-producto <= 4-len(pasos)+2*coste, "cadena")
                exigir(2*(len(pasos)-producto) ==
                       sum((1-xs[i]**2)+(1-xs[j]**2)+(xs[i]-xs[j])**2 for i,j in pasos),
                       "identidad de diferencias")
                cuenta += 1
    return cuenta


def saldos():
    # Reducción D3-D5 con valores exactos. El lado derecho puede ser negativo.
    cuenta = 0
    for w, tau, b, mu, k, error, resto in product(
            [F(0), F(1, 10**8), F(1, 7), F(1)], [F(1, 5), F(1, 100), F(1)],
            [F(1, 30), F(1, 12345)], [F(1, 50), F(7, 5)], [2, 100],
            [F(0), F(1, 20)], [F(0), F(1, 100)]):
        lado = 4*b*(1-resto-w/tau) - (error+(3+2*mu*k)*w)
        otro = 4*b*(1-resto) - error - (3+2*mu*k+4*b/tau)*w
        exigir(lado == otro, "despeje de la pérdida")
        cuenta += 1
    return cuenta


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--self-test", action="store_true", help="Sustituye la razón 5 por 4")
    try:
        print("CONTROL_OK escalas", escalas(cli.parse_args().self_test),
              "cadenas", cadenas(), "saldos", saldos())
    except ValueError as exc:
        print("VIOLATION", exc)
        raise SystemExit(10)
