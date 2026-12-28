"""Cotejo de la elección de grupos, la permutación y la constante de huecos."""

from fractions import Fraction as R
from itertools import combinations, product
from math import comb, factorial, prod
from sys import argv


def exigir(ok, motivo):
    if not ok:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def grupos(mutante):
    bajas = (5, 7, 11, 13)
    altas = (17, 19, 23)
    s = sum(R(1, p) for p in bajas)
    f = {q: sum(R(1, p*s) for p in bajas if p*q <= 225) for q in altas}
    pruebas = 0
    for plazas in (2, 3):
        inclusion = {q: (plazas-1)/(s*q*f[q]**(plazas-1)) for q in altas}
        exigir(max(inclusion.values()) < 1, "probabilidad mayor que uno")
        pares = list(combinations(bajas, 2)) + [
            (p, q) for (p, q) in product(bajas, altas) if p*q <= 225]
        multiplicidad = {par: 0 for par in pares}
        indicadores = multiplicidad.copy()
        for grupo in product(bajas, repeat=plazas):
            peso = prod(R(1, p*s) for p in grupo)
            for p, q in pares:
                if q in bajas:
                    d = grupo.count(p)*grupo.count(q)
                    proba = peso
                else:
                    d = grupo.count(p)
                    cumple = any if mutante else all
                    proba = peso*inclusion[q]*cumple(t*q <= 225 for t in grupo)
                multiplicidad[p, q] += d*proba
                indicadores[p, q] += (d > 0)*proba
        for p, q in pares:
            teorica = plazas*(plazas-1)/(s*s*p*q)
            exigir(teorica == multiplicidad[p, q],
                   "la etiqueta alta requiere todas las plazas compatibles")
            exigir(indicadores[p, q] <= teorica, "paso a indicadores")
            pruebas += 1
    return pruebas


def permutaciones():
    pruebas = 0
    for m in range(2, 14):
        for h in range(1, m//2+1):
            colision = 1 - R(prod(m-i for i in range(2*h)), m**(2*h))
            for marcadas in range(m+1):
                diferencia = R(0)
                for k in range(2*h+1):
                    sin = R(comb(marcadas, k)*comb(m-marcadas, 2*h-k),
                            comb(m, 2*h))
                    con = R(comb(2*h, k)*marcadas**k*(m-marcadas)**(2*h-k),
                            m**(2*h))
                    diferencia += abs(con-sin)
                exigir(diferencia <= 2*colision, "sustitución por la binomial")
                pruebas += 1
    return pruebas


def constante():
    e0 = sum(R(1, factorial(j)) for j in range(17))
    e1 = e0 + R(2, factorial(17))
    x0, x1 = 1-2/e0, 1-2/e1

    def parcial(x):
        return sum(2*x**(2*j+k+2)/((2*j+1)*(2*j+k+2))
                   for j in range(9) for k in range(21))

    cola = 2*x1**2*(x1**18+x1**21)/((1-x1**2)*(1-x1))
    inferior, superior = parcial(x0), parcial(x1)+cola
    exigir(R(".0862872539") < inferior < superior < R(".0862872540"),
           "margen de huecos para clases auténticas")
    return int(10**10 * inferior)


if __name__ == "__main__":
    exigir(argv[1:] in ([], ["--self-test"]), "argumentos")
    print("CONTROL_OK", grupos("--self-test" in argv), permutaciones(), constante())
