"""Control exacto del test de fases, expansión y deriva de los rangos."""

import argparse
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def exigir(condicion, detalle):
    if not condicion:
        raise ValueError(detalle)


def bandas():
    def limites(num, den):
        t = F(num - den, num + den)
        inferior = sum(2 * t ** (2 * j + 1) / (2 * j + 1) for j in range(10))
        return inferior, inferior + 2 * t ** 21 / (21 * (1 - t * t))

    a0, a1 = limites(390, 368)
    b0, b1 = limites(60, 50)
    exigir(F(".0580") < a0 < a1 < F(".0581"), "masa baja")
    exigir(F(".1823") < b0 < b1 < F(".1824"), "masa alta")
    exigir(F(".354") ** 2 * 8 > 1, "cota superior recíproca")
    exigir(F("2.829") ** 2 > 8, "cota superior raíz")
    for t in range(6):
        lhs = max(0, (t - 2 * a0) * F(".354") - 1 + a1)
        exigir(lhs <= F(".020") * t * (t - 1) * (t - 2), "cola pequeña")
    exigir(F(".354") < F(".020") * 5 * 4, "cola restante")
    margen = (3 / F("2.829") - 1) * a0 * b0 - F(".020") * (3 * a1) ** 3
    exigir(margen > F(".0005"), "margen del dual")
    for j in range(4):
        valor = sum(sum(c[i] * c[i + j] for i in range(4 - j))
                    for c in ((1, 1, 1, -1), (1, 1, -1, 1)))
        exigir(valor == (8 if j == 0 else 0), "par de polinomios")
    return int(margen * 10**9)


def expansion(mutante):
    r = tuple(F(3, p) for p in (13, 17, 19, 23, 29))
    n = len(r)
    nivel = 3
    masa = sum(r)
    b = F(9, 50)
    configuraciones = list(product((0, 1), repeat=n))

    def probabilidad(vector, indices):
        return prod(r[i] if vector[i] else 1 - r[i] for i in indices)

    pi = [sum(probabilidad(x, range(n)) for x in configuraciones if sum(x) == j)
          for j in range(n + 1)]
    f = [F(0)] * (n + 1)
    f[0] = b * (1 - masa / nivel) / pi[0]
    f[nivel] = b * masa / ((nivel + int(mutante)) * pi[nivel])
    exigir(sum(v * p for v, p in zip(f, pi)) == b, "masa del nivel raro")
    exigir(sum((j - masa) * v * p for j, (v, p) in enumerate(zip(f, pi))) == 0,
            "covarianza del nivel raro")
    terminos = []
    for I in configuraciones:
        s = tuple(i for i, t in enumerate(I) if t)
        resto = tuple(i for i in range(n) if i not in s)
        grado = len(s)
        gamma = 0
        for y in configuraciones:
            if any(y[i] for i in s):
                continue
            delta = sum((-1) ** (grado - j) * comb(grado, j) * f[sum(y) + j]
                        for j in range(grado + 1))
            gamma += probabilidad(y, resto) * delta
        terminos.append((s, gamma))
    for x in configuraciones:
        valor = sum(c * prod(x[i] - r[i] for i in s) for s, c in terminos)
        exigir(valor == f[sum(x)], "expansión binaria")
    return len(configuraciones)


def rangos():
    pesos = (F(1, 2), F(1, 3), F(1, 6))
    gamma = 1 - 2 * (pesos[0] + pesos[1])
    patrones = 0
    cupos = 0
    for longitud in range(7):
        for prefijo in product(range(3), repeat=longitud):
            rangos_previos = tuple(prefijo.count(i) for i in range(3))
            z = (-1) ** (rangos_previos[0] + rangos_previos[1])
            siguiente = []
            for etiqueta in range(3):
                nuevo = prefijo + (etiqueta,)
                siguiente.append((-1) ** (nuevo.count(0) + nuevo.count(1)))
            exigir(sum(p * s for p, s in zip(pesos, siguiente)) == gamma * z,
                    "deriva del producto de dos rangos")
            exigir(sum(p * (s - gamma * z) ** 2 for p, s in zip(pesos, siguiente))
                    == 1 - gamma**2, "varianza condicional")
            patrones += 1
            if rangos_previos == (3, 2, 1):
                cupos += 1
    exigir(cupos == 60, "condicionamiento en cupos")
    return patrones, cupos


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        datos = (bandas(), expansion(args.self_test), *rangos())
        exigir(not args.self_test, "mutación no detectada")
    except ValueError as exc:
        print("VIOLATION:", exc)
        return 10
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
