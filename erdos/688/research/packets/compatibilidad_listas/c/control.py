"""Control exacto del coste de dos listas, B-381 C."""
from itertools import product
from math import comb, prod
import sys


def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)


def grado(n, listas):
    valores = [0] * n
    for p, opciones in listas.items():
        for b in opciones:
            for i in range((b - 1) % p, n, p):
                valores[i] += 1
    return valores


def trasladar(listas, h):
    return {q: {(b + h) % q for b in bs} for q, bs in listas.items()}


def comparacion(mutante):
    n = 5 ** 6
    P, Q = (41, 43, 47, 53), (101, 103, 107, 109, 113, 127)
    primera = {p: {17 % p} for p in P}
    d = grado(n, primera)
    g = [max(0, v - 1) for v in d]
    escala = prod(P + Q)
    a = sum(escala // p for p in P)
    pruebas = 0
    for h in (1, 4, 7, 11, 15):
        listas = {q: {(17 + j*h) % q for j in range(1 + i % 4)}
                  for i, q in enumerate(Q)}
        B = {q: bs & {(b - h) % q for b in bs} for q, bs in listas.items()}
        cantidad = sum(len(bs) for bs in B.values())
        beta = sum(len(bs) * (escala // q) for q, bs in B.items())
        errores = []
        perfiles = []
        for opciones in (B, trasladar(B, -h if mutante else h)):
            m = grado(n, opciones)
            j = [max(0, v - 1) for v in m]
            perfiles.append(j)
            coste = sum((beta*x - a*y)**2 for x, y in zip(g, j))
            errores.append(coste)
            ocupacion = sum(y for x, y in zip(d, m) if x)
            cruces = sum(x*y for x, y in zip(d, m))
            perdida = cruces - sum(x*y for x, y in zip(g, j))
            for H in (1, 2, 3):
                bajo = sum(x*y for x, y in zip(d, m) if x <= H)
                alto = sum(x-1 for x in d if x > H)
                techo = min(H*(ocupacion + sum(g)), H*(bajo + alto) + cruces)
                exigir(H*perdida <= techo, "coste del truncamiento")
                redondeo = (beta*len(P) + a*cantidad)**2
                exigir(H*coste <= H*redondeo + 2*a*beta*techo, "comparación finita")
                pruebas += 1
        exigir(perfiles[0][:-h] == perfiles[1][h:], "orientación de la segunda lista")
        energia = sum((x-y)**2 for x, y in zip(g, g[h:]))
        exigir(beta**2 * energia <= 2 * sum(errores), "transferencia a traslaciones")
        for k in (3, 125, 699):
            extremo = sum((g[i] - g[i+k*h])**2 for i in range(n//4))
            exigir(extremo <= k*k*energia, "itinerario fuera del intervalo")
    return pruebas


def trayectorias():
    # Omitimos la etiqueta de referencia en cada muestra Bernoulli de tasa 1/3.
    n, P, Q = 3000, (11, 13, 17, 19, 23), (29, 31)
    casos = 0
    for p, q in product(P, Q):
        otras = [r for r in P if r != p]
        for b in range(q):
            sitios = [x for x in range(7, n+1, p) if x % q == b]
            soportes = [{r for r in otras if (x-7) % r == 0} for x in sitios]
            exigir(sum(map(len, soportes)) == len(set().union(*soportes)), "etiqueta repetida")
            den = 3**len(otras)
            primero = segundo = 0
            for bits in product(range(2), repeat=len(otras)):
                muestra = {r for r, bit in zip(otras, bits) if bit}
                suma = sum(len(A & muestra) <= 1 for A in soportes)
                peso = 2 ** (len(otras) - len(muestra))
                primero += peso * suma
                segundo += peso * suma * suma
            medias = []
            for A in soportes:
                v = len(A)
                medias.append(3**(len(otras)-v) * sum(comb(v, i)*2**(v-i)
                                                     for i in range(min(v, 1)+1)))
            exigir(primero == sum(medias), "esperanza de la prueba binomial")
            exigir(den*segundo - primero**2 == sum(x*(den-x) for x in medias),
                   "varianza de la prueba binomial")
            casos += 1
    return casos


if __name__ == "__main__":
    datos = comparacion("--self-test" in sys.argv)
    print("CONTROL_OK", "comparaciones", datos, "trayectorias", trayectorias())
