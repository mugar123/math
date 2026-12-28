#!/usr/bin/env python3
"""B-383 A. Controles finitos de ciclos alternantes con una clase por q."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import isqrt


class Fallo(Exception):
    pass


def exige(condicion, texto):
    if not condicion:
        raise Fallo(texto)


def exponentes():
    # Las unidades son diezmilésimas del exponente de n.
    N, pmin, pmax, qmin, qmax = 5025, 3680, 3690, 4900, 4930
    salto, copia, sitio, grupo = 1200, 270, 540, 10
    izquierda = max(pmax, N - salto)
    derecha = qmax
    exige(N - pmin - salto < copia, "bloques por primo")
    exige(pmin + qmin > N and pmax + salto < qmin, "intervalos de salto")
    exige(2 * copia == sitio, "copia y sitio")
    z = grupo + copia
    cuenta = 0
    for longitud in range(2, 11):
        cota = z * (longitud - 1)
        for i in range(1, longitud):
            coste = grupo + copia + z * ((i - 1) + (longitud - i - 1))
            exige(coste <= cota, "conflicto en vértice")
            cuenta += 1
        for j in range(1, longitud + 1):
            if j in (1, longitud):
                coste = grupo + z * (longitud - 2)
            else:
                coste = grupo + sitio + z * ((j - 2) + (longitud - j - 1))
            exige(coste <= cota, "conflicto en arista")
            cuenta += 1
    inferior = 5 * ((N - izquierda) + (N - derecha))
    superior = izquierda + 9 * z
    exige((inferior, superior) == (6475, 6345), "recuento de longitud diez")
    return cuenta, Fraction(inferior - superior, 10000)


def primo(q):
    return q >= 2 and all(q % k for k in range(2, isqrt(q) + 1))


def ejemplo(alterar):
    # Dos vértices de bloques y tres columnas. Los intervalos son de prueba.
    p, v, r, J = 7, 11, 13, 6
    n = 330 * r
    filas = [(1, 24, 257), (2, 27, 283), (5, 26, 251)]
    caminos = []
    for i, j, q in filas:
        x, y = 1 + r * p * i, 1 + r * v * j
        if alterar and q == 283:
            y += r * v
        exige(primo(q) and 2 * J * v < q and p * r * q > n, "talla de q")
        exige(1 <= x < y <= n and x % (r * p) == y % (r * v) == 1, "visitas")
        exige((x - 1) // (r * p * J) == 0 and
              (y - 1) // (r * v * J) == 4, "bloques")
        exige((y - x) % (r * q) == 0, f"columna compartida q={q}")
        exige(0 < abs(y - x) < n, "tamaño del salto")
        caminos.append((x, y, q))
    exige(len({s for x, y, _ in caminos for s in (x, y)}) == 6, "sitios")
    exige(len({q for _, _, q in caminos}) == 3, "etiquetas internas")
    for (x, y, q), (xx, yy, qq) in combinations(caminos, 2):
        exige(x % q != xx % q and y % q != yy % q, "conflicto directo")
        exige(xx % qq != x % qq and yy % qq != y % qq, "conflicto inverso")
        k, l = (x - xx) // (r * p), (yy - y) // (r * v)
        exige(0 < abs(k) < J and 0 < abs(l) < J, "saltos cortos")
        h, hh = (y - x) // (r * q), (xx - yy) // (r * qq)
        exige(k * p + l * v + h * q + hh * qq == 0, "ciclo firmado")
    return len(caminos)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        cuenta, margen = exponentes()
        caminos = ejemplo(args.self_test)
    except Fallo as error:
        print(f"VIOLATION: {error}")
        return 10
    print(f"CONTROL_OK conflictos={cuenta} margen={margen} caminos={caminos}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
