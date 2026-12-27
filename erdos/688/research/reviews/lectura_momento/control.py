#!/usr/bin/env python3
"""Control aritmético independiente de B-234. Todo se calcula en unidades exactas."""

import argparse
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, isqrt


class Fallo(Exception):
    """Una relación comprobada no se cumple."""


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(*datos)


def admisible(n, p):
    return (2 <= p <= n and n**9 < p**25
            and all(p % d != 0 for d in range(2, isqrt(p) + 1)))


def filas(n, clases, exigir_corte=True):
    """Genera progresiones desde su primer término positivo. Contrasta el filtro."""
    if exigir_corte:
        exigir(all(admisible(n, p) for p in clases), "corte", n, clases)
    sitios = [[] for _ in range(n)]
    for p, r in clases.items():
        for m in range(1 + (r - 1) % p, n + 1, p):
            sitios[m - 1].append(p)

    vistas = set()
    for m, primos in enumerate(sitios, 1):
        j = sum(r % p == m % p for p, r in clases.items())
        d = len(primos[1:])
        q = sum(1 for _ in permutations(primos, 2))
        ternas = set(permutations(primos, 3))
        t = len(ternas)
        exigir(j == len(primos) and d == max(j - 1, 0), "grado", m, primos)
        exigir(q == j * d and t == q * max(j - 2, 0), "orden", m, primos)
        exigir(d * j**2 == t + 2*q, "identidad puntual", m, primos)
        if exigir_corte:
            exigir(vistas.isdisjoint(ternas), "terna repetida", m, primos)
        vistas.update(ternas)
        yield j, d, q, t
    exigir(len(vistas) <= 6 * comb(len(clases), 3), "número de ternas")


def momentos(datos, pesos):
    y = p = t = segundo = 0
    activos = []
    for (j, d, q, triples), w in zip(datos, pesos, strict=True):
        y += w*d
        p += w*q
        t += w*triples
        segundo += w*d*j**2
        if w*d:
            activos.append((w*d, j))
    r = sum(u*v*(j-k)**2 for (u, j), (v, k) in combinations(activos, 2))
    exigir(segundo == t + 2*p and y*segundo - p**2 == r, "cuadrados", activos)
    return y, p, t, r


def cambio(y, p, t, r, B, k, mutar=False):
    exigir(0 < k <= p, "umbral", k, p)
    lhs = (p if mutar else k)**2
    rhs = y*(B + 2*k)
    exigir(lhs <= rhs, "cambio de masa", lhs, ">", rhs, "P", p, "kappa", k)
    exigir(p*(rhs - k**2) == k*(r + y*(B-t)) + (p-k)*(y*B + k*p),
           "margen", p, k, B, y)
    exigir(rhs > k**2, "margen estricto", p, k, B, y)


def verificar(datos, pesos, s, b=None):
    if b is None:
        b = max(pesos, default=0)
    exigir(b >= 0 and all(0 <= w <= b for w in pesos), "pesos", pesos, b)
    y, p, t, r = momentos(datos, pesos)
    B = b*s**3
    exigir(0 <= t <= b*6*comb(s, 3) <= B, "tope", t, B)
    exigir(r >= 0 and p**2 <= y*(B+2*p), "Cauchy", p, y, B)
    if p:
        sexto = p//6 if p % 6 == 0 else Fraction(p, 6)
        for k in (sexto, 3*sexto, p):
            cambio(y, p, t, r, B, k)
    else:
        exigir(y == t == r == 0, "masa nula", y, t, r)
    return y, p, t, r


def repeticion(mutar):
    datos = tuple(filas(71, {5: 1, 7: 1}))
    pesos = [int(m in (1, 36, 71)) for m in range(1, 72)]
    y, p, t, r = verificar(datos, pesos, 2)
    exigir((y, p, t, r) == (3, 6, 0, 0), "par repetido")
    cambio(y, p, t, r, 8, 1, mutar)

    # La misma pareja tras un desplazamiento, en la frontera exacta de B-235.
    h = 71
    k = Fraction(2, 35) - Fraction(4, h)
    w = [Fraction(v, 3) for v in pesos]
    exigir(sum(w) == 1 and k > 0, "normalización")
    buenas = []
    for j in range(1, h + 1):
        movidas = tuple(filas(71, {5: 1 + j, 7: 1 + j}))
        y, p, t, r = verificar(movidas, w, 2)
        if p >= k:
            buenas.append(j)
            cambio(y, p, t, r, 8*max(w), k)
    exigir(buenas == [35, 70], "traslados", buenas)


def barrido():
    # Unidades de 1/36. Los tres valores de k se representan sin redondear.
    total = ceros = ternas = 0
    for n in range(7):
        primos = [p for p in range(n + 1) if admisible(n, p)]
        for opcion in product(*(range(-1, p) for p in primos)):
            clases = {p: r for p, r in zip(primos, opcion) if r >= 0}
            datos = tuple(filas(n, clases))
            for pesos in product((0, 6, 18), repeat=n):
                _, p, t, r = verificar(datos, pesos, len(clases))
                exigir(r == 0, "grados distintos en barrido", n, clases, pesos)
                total += 1
                ceros += p == 0
                ternas += t > 0
    exigir((total, ceros, ternas) == (71311, 37399, 3726), "barrido", total, ceros, ternas)
    return total, ceros, ternas


def pruebas_extra():
    exigir(admisible(6, 2) and not admisible(7, 2) and admisible(7, 7), "extremos")
    # Grados diferentes en el soporte, con residuos sin reducir y con el cero.
    variedad = 0
    for a in product(range(3), range(5), range(7)):
        datos = tuple(filas(16, dict(zip((3, 5, 7), a))))
        pesos = tuple(6*(m % 5 + 1) for m in range(1, 17))
        _, _, _, r = verificar(datos, pesos, 3, 36)
        variedad += r > 0
    exigir(variedad == 2, "casos de Cauchy estricto", variedad)
    datos = tuple(filas(16, dict.fromkeys((3, 5, 7), 106)))
    y, p, t, r = verificar(datos, [18] + [0]*14 + [6], 3)
    exigir((y, p, t + 2*p, r) == (42, 120, 348, 216), "n=16", y, p, t, r)
    datos5 = tuple(filas(13, dict.fromkeys((3, 5, 7, 11, 13), 13)))
    exigir(verificar(datos5, [0]*12 + [6], 5) == (24, 120, 360, 0), "grado cinco")

    # Contraejemplos a retirar por separado tres hipótesis.
    y, p, _, _ = momentos(datos, [1] + [0]*14 + [-2])
    exigir((y, p) == (0, 2) and p**2 > y*(27 + 2*p), "peso negativo")
    y, p, _, _ = momentos(datos, [1] + [0]*15)
    exigir(p**2 > y*(27*Fraction(1, 10) + 2*p), "peso mayor que el tope")
    libres = tuple(filas(150, dict.fromkeys((2, 3, 5), 0), exigir_corte=False))
    y, p, t, _ = momentos(libres, [int(m % 30 == 0) for m in range(1, 151)])
    exigir((y, p, t) == (10, 30, 30) and p**2 > y*(27 + 2*p), "sin corte")
    return variedad


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="cambiar P solo a la derecha")
    args = parser.parse_args()
    try:
        repeticion(args.self_test)
        if args.self_test:
            print("Mutación sin detectar")
            return 1
        total, ceros, ternas = barrido()
        variedad = pruebas_extra()
    except Fallo as error:
        print("VIOLATION:", *error.args)
        return 10
    print("CONTROL_OK casos", total, "P=0", ceros, "T>0", ternas,
          "Cauchy_estricto_n16", variedad, "hipotesis_retiradas", 3)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
