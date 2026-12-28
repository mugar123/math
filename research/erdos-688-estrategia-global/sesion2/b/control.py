"""Control finito de B1, B3, B4 y B5. Las franjas son solo de juguete."""

from cmath import exp
from itertools import product
from math import log1p, pi, prod
import sys


class Fallo(Exception):
    pass


def igual(a, b, etapa, tol=4e-11):
    if not abs(a - b) <= tol:
        raise Fallo(etapa)


def media(datos):
    return sum(datos) / len(datos)


def perfilar(valores, p):
    s = [0j] * p
    for x, v in enumerate(valores, 1):
        s[x % p] += v
    return [v * p / len(valores) - media(valores) for v in s]


def comprobar(negativo):
    n = 509
    primos = (3, 5, 7)
    beta = 1.375
    altas = [(23, 1), (29, 1), (31, 4), (37, 8), (41, 12)]
    grado = [sum(x % q == z for q, z in altas) for x in range(1, n + 1)]
    mascara = [int(g > 0) for g in grado]
    exceso = [g - u for g, u in zip(grado, mascara)]
    if not sum(exceso):
        raise Fallo("exceso vacío")
    perfiles = [perfilar(mascara, p) for p in primos]
    logs = [[log1p(-beta * f.real) for f in fila] for fila in perfiles]
    v0 = 0.62 - 0.21j
    ondas = [[sum(exp(2j * pi * j * (z + 1) / p + 0.21j * j * j) / p
                  for j in range(1, p)) for z in range(p)] for p in primos]

    def evaluar(coord):
        return (sum(f[z] for f, z in zip(logs, coord)),
                v0 + sum(v[z] for v, z in zip(ondas, coord)))

    serie = [evaluar([x % p for p in primos]) for x in range(1, n + 1)]
    toro = [evaluar(z) for z in product(*(range(p) for p in primos))]
    escalar = [1] * n

    def calcular(t):
        y = [exp(1j * t * r) for r, v in serie]
        ys = [exp(1j * t * r) for r, v in toro]
        funciones = ([v for r, v in serie], escalar)
        phis = [media([z * v for z, v in zip(y, datos)]) for datos in funciones]
        psis = [media([z * v for z, (r, v) in zip(ys, toro)]), media(ys)]
        factores = []
        h = c = 0j
        for p, r, v in zip(primos, logs, ondas):
            yp = [exp(1j * t * u) for u in r]
            m = media(yp)
            mp = [z / m for z in yp]
            muv = media([z * u for z, u in zip(mp, v)])
            h += media([z * u for z, u in zip(mp, r)])
            c += media([z * u * (w - muv) for z, u, w in zip(mp, r, v)])
            factores.append((p, mp, muv, m))
        igual(psis[1], prod(f[3] for f in factores), "producto")
        igual(psis[0], psis[1] * (v0 + sum(f[2] for f in factores)), "testigo")


        fuentes = []
        for i, datos in enumerate(funciones):
            yv = [z * w for z, w in zip(y, datos)]
            fuente = 0j
            sintetica = [0j] * n
            for (p, mp, muv, m), v, r, f in zip(factores, ondas, logs, perfiles):
                cp = [u + phis[i] * (1 - z) - (1 - i) * phis[1] * z * (w - muv)
                      for u, z, w in zip(perfilar(yv, p), mp, v)]
                igual(media(cp), 0, "centrado B3")
                fuente += media([u * z for u, z in zip(r, cp)])
                up = [(u / s if abs(s) > 0 else -beta) * z
                      for u, s, z in zip(r, f, cp)]
                mu = media(up)
                for k in range(n):
                    sintetica[k] += up[(k + 1) % p] - mu
            alto = media([g * z for g, z in zip(grado, sintetica)])
            resto = media([g * z for g, z in zip(exceso, sintetica)])
            signo = 1 if negativo else -1
            igual(fuente, alto + signo * resto, "signo del exceso en B1")
            derivada = media([r * z for (r, v), z in zip(serie, yv)])
            igual(derivada, h * phis[i] + c * (1 - i) * phis[1] + fuente,
                  "ecuación B4")
            fuentes.append(fuente)
        return phis, psis, fuentes, sum(f[2] for f in factores)

    fin = 0.125
    pasos = 32
    vs = [calcular(fin * i / pasos) for i in range(pasos + 1)]
    total = 0j
    phi, psi, _, vfin = vs[-1]
    for i, (_, ps, fuentes, vin) in enumerate(vs):
        peso = 1 if i in (0, pasos) else (2 if i % 2 == 0 else 4)
        total += peso * psi[1] / ps[1] * (fuentes[0] + (vfin - vin) * fuentes[1])
    rhs = psi[1] * (vs[0][0][0] - v0) + 1j * total * fin / (3 * pasos)
    igual(phi[0] - psi[0], rhs, "integración B5")
    print("CONTROL_OK B1 B3 B4 B5 n=509 producto=105 pasos=32")


if __name__ == "__main__":
    try:
        comprobar("--self-test" in sys.argv[1:])
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
