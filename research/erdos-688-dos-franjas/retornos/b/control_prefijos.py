#!/usr/bin/env python3
"""Cuentas enteras del lector de prefijos y de la media cuadrática de R8."""
from argparse import ArgumentParser
from fractions import Fraction
from math import lcm


def comprobar(condicion, texto):
    if not condicion:
        raise ValueError(texto)


def lector(mutacion):
    n, U, k = 1030400, 512, 4
    clases = {23: 1, 31: 6, 37: 1, 41: 30}
    m = n // (4*U)
    preseleccion = {p: sorted({a, (a+1) % p, (a-3) % p}) for p, a in clases.items()}
    pruebas = 0
    for X in (1, 2, 900, n//2):
        for D in (1, 3, 5, 23, 41, m):
            puntos = [X + D*j for j in range(U+1)]
            bits = [int(any(x % p == a for p, a in clases.items())) for x in puntos]
            alterados = {4, 17, 100, 101, 190}
            cambio = Fraction(0)
            for p, opciones in preseleccion.items():
                if D % p == 0:
                    continue
                tam = k * (U // (k*p))
                for z in opciones:
                    j0 = 1 + ((z-X) * pow(D, -1, p) - 1) % p
                    indices = [j0 + i*p for i in range(tam)]
                    if mutacion and pruebas == 0:
                        indices[-1] += 1
                    directos = [j for j in range(1, U+1) if puntos[j] % p == z]
                    comprobar(indices == directos[:tam], "índice del prefijo incorrecto")
                    y = [(puntos[j] - z)//p for j in indices]
                    comprobar(y == [y[0]+i*D for i in range(tam)], "paso de la fila")
                    ocupados = sum(bits[j] for j in indices)
                    if z == clases[p]:
                        comprobar(ocupados == tam, "clase auténtica perdida")
                    otros = sum(bits[j] ^ (j in alterados) for j in indices)
                    cambio += Fraction(abs(ocupados-otros), p*tam)
                    pruebas += 1
            marcas = sum(puntos[j] % p in opciones
                          for j in alterados for p, opciones in preseleccion.items())
            comprobar(cambio <= Fraction(2*marcas, U), "coste de alteraciones")
    return pruebas


def momentos():
    # Cada F se multiplica por J para trabajar con enteros.
    M = 4096
    f = {j for j in range(120) if j % 13 in {0, 5} or j % 17 == 6}
    recuento = 0
    for k in (3, 4, 5):
        R = lcm(*range(1, k+1))
        for J in (1, 2, 4):
            paso = {y: J*int(y in f) - sum(y+l*R in f for l in range(1, J+1))
                    for y in range(-J*R, 120)}
            paso = {y: v for y, v in paso.items() if v}
            ancho = max(paso)-min(paso)
            diagonal = k * sum(v*v for v in paso.values())
            total = (M-ancho)*diagonal
            for D in range(1, ancho+1):
                sumas = {}
                for i in range(k):
                    for y, v in paso.items():
                        sumas[y-i*D] = sumas.get(y-i*D, 0) + v
                total += sum(v*v for v in sumas.values())
            comprobar(total <= (4*k*M + 8*R*J*k*k)*J*J*len(f), "cota de R8")
            recuento += 1
    return recuento


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        n = lector(args.self_test)
        casos = momentos()
    except ValueError as exc:
        print("VIOLATION:", exc)
        return 10
    print(f"CONTROL_OK prefijos={n} momentos={casos}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
