#!/usr/bin/env python3
"""Controles exactos de B-297. Las pruebas asintóticas están en informe.md."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import factorial
import sys


class Violacion(Exception):
    """Fallo de un control matemático."""


def exigir(condicion, *datos):
    if not condicion:
        raise Violacion(" ".join(map(str, datos)))


def exponentes():
    a, ap, r0, r1, t, theta = (
        Q(k, 10000) for k in (3682, 3692, 3740, 3770, 1000, 1100)
    )
    m = 1 - 2 * ap
    cola = t - (3 * r1 - 1) / 2
    exigir(a * sum(Q(1, factorial(j)) for j in range(10)) > 1, "corte", a)
    exigir(3 * a > 1 and a < ap < r0 < r1, "bandas", a, ap, r0, r1)
    exigir((ap - a) / ap > Q(2, 30**2), "retiro", ap, a)
    exigir(0 < t < min(theta, 1 - 2 * r1), "recorte", t, theta, r1)
    exigir(Q(34, 1000) < min(cola, 1 - 2 * r1, r0), "cola", cola)
    rangos = [2 * (r + 1) * m + r * (2 * t - 1) for r in range(2, 12)]
    margenes = (
        max(rangos), 4 * m - Q(34, 100) + 2 * t - 1,
        6 * m - 2, 4 * m + 2 * ap + 2 * t - 2,
        2 * m + ap - 1, 2 * m - theta - 1,
        theta - Q(1, 5), Q(1, 5) - m, theta + r1 - 1,
    )
    exigir(max(margenes) < 0, "margen perdido", margenes)
    exigir(1 - (3 * ap - 1) == Q(8924, 10000), "paso largo", ap)
    for gamma in (Q(1, 1000), Q(1, 4), Q(999, 1000)):
        eps = (gamma / 4096)**4
        t_cap = 4096 / gamma
        eta_cap = gamma**2 / 2**21
        q_cap = gamma**2 / 2**18
        exigir(2 / t_cap**2 + 2 * eta_cap < q_cap, "red antes de las clases", gamma)
        exigir(54*t_cap**2*eps + 208*q_cap < gamma**2/64, "masa tras recorte", gamma)
        exigir(4 * 104 * 2 * q_cap < (gamma / 16)**2, "producto recortado", gamma)
        radio = gamma / (128*t_cap)
        exigir(2*gamma/16 + 4*t_cap*radio < gamma/2, "radio de la red", gamma)
        exigir(384 * eps < (gamma**2 / 64)**2, "masa retirada", gamma)
        eta = gamma**2 / 512
        exigir(12 * eps < (gamma**2 / 64 - 2*eta)**2, "red simultánea", gamma)
        exigir(32 * gamma / 256 + gamma / 8 + gamma / 8 < gamma / 2,
               "signo y amplitudes", gamma)
    exigir(2 * (1 + 4 * Q(22, 7)) < 32 and 4 * (1 + 8 * Q(22, 7)) < 128
           and 2 * (1 + 16 * Q(22, 7)) < 104,
           "promedio por tramos")
    return tuple(map(str, margenes))


def fases_reales():
    # P={5}, Q={7}, E={3}. Se retira el factor común positivo sqrt(35).
    casos = []
    for centro in (105, 108, 141):
        n = 2 * centro - 1
        g = [int((x - centro) % 5 == (x - centro) % 7 == 0)
             for x in range(1, n + 1)]
        c = [sum(v for x, v in enumerate(g, 1) if x % 3 == r) for r in range(3)]
        exigir(c[1] == c[2], "simetría", centro, c)
        u = c[0] - c[1]  # Parte real de n u_{3,1}/sqrt(35).
        puntajes = (u, 0, -u, 0)
        fase = (1, 0, -1, 0)[puntajes.index(max(puntajes))]
        psi = [fase * (3 * int(x % 3 == 0) - 1) for x in range(1, n + 1)]
        producto = sum(v * w for v, w in zip(g, psi))
        positivo = sum(v * max(w, 0) for v, w in zip(g, psi))
        exigir(producto == 2 * abs(u) <= positivo, "producto", c, fase, producto)
        exigir(sum(psi[r]**2 for r in range(3)) == 6, "período", fase)
        casos.append((u, fase, producto, positivo))
    exigir({u for u, *_ in casos} == {-1, 0, 1}, "fronteras", casos)
    exigir(next(f for u, f, *_ in casos if not u) == 1, "desempate", casos)
    # Fuera del caso simétrico, dos veces el coeficiente sin normalizar
    # es d + i*sqrt(3)*e. La comparación de módulos se hace al cuadrado.
    frecuencias = Counter()
    for resto in range(35):
        for n in range(35, 106):
            puntos = [x for x in range(1, n+1)
                      if (x-resto) % 5 == (x-resto) % 7 == 0]
            c = Counter(x % 3 for x in puntos)
            d, e = 2*c[0] - c[1] - c[2], c[2] - c[1]
            if d*d >= 3*e*e:
                indice = 0 if d >= 0 else 2
            else:
                indice = 1 if e >= 0 else 3
            # Coeficientes de 3 psi, extrayendo sqrt(3) en las fases impares.
            valores = ((2, -1, -1), (0, -1, 1), (-2, 1, 1), (0, 1, -1))
            producto = sum(valores[indice][x % 3] for x in puntos)
            factor = 3 if indice % 2 else 1
            exigir(producto >= 0 and factor * producto**2 == max(d*d, 3*e*e)
                   and 2 * factor * producto**2 >= d*d + 3*e*e,
                   "cuadrante", n, resto, indice, d, e)
            exigir(d or e or indice == 0, "empate de las cuatro fases", n, resto)
            frecuencias[indice] += 1
    exigir(len(frecuencias) == 4, "cuadrantes ausentes", frecuencias)
    return casos, sorted(frecuencias.items())


# Aritmética de Z[w], w = exp(2 pi i / 6), w^2 = w - 1.
RAICES = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def raiz(j):
    return RAICES[j % 6]


def suma(terminos):
    a, b = 0, 0
    for c, d in terminos:
        a += c
        b += d
    return a, b


def esc(k, x):
    return k * x[0], k * x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c + b * d


def conj(x):
    return x[0] + x[1], -x[1]


def norma(x):
    a, b = x
    return a * a + a * b + b * b


def fourier(f, k):
    return suma(esc(v, raiz(-k * j)) for j, v in enumerate(f))


def traza_cuarta(matriz):
    # Para una matriz real simétrica.
    return sum(sum(x * y for x, y in zip(f, g))**2 for f in matriz for g in matriz)


def ciclos(mutar):
    # Frecuencias no normalizadas en Z/6. Comparamos las dos expansiones
    # de la esperanza de la traza cuarta, incluida la diagonal centrada.
    n = 6
    mu = (2, 0, 1, 2, 1, 0)
    f = tuple(x - Q(sum(mu), n) for x in mu)
    exigir(all(x.denominator == 1 for x in f), "centro no entero", f)
    f = tuple(map(int, f))
    espectro = [fourier(f, k) for k in range(n)]
    exigir(all(y == 0 for x, y in espectro) and espectro[0] == (0, 0),
           "espectro centrado", espectro)
    h = [x for x, _ in espectro]
    pares = list(combinations_with_replacement(range(3), 2))
    inc = [tuple(p.count(j) for j in range(3)) for p in pares]
    traza = 0
    leyes = {ij: Counter() for ij in product(range(len(pares)), repeat=2)
             if ij[0] != ij[1]}
    for lam in product(range(n), repeat=3):
        u = [(lam[i] + lam[j]) % n for i, j in pares]
        b = [[h[(x - y) % n] for y in u] for x in u]
        traza += traza_cuarta(b)
        for (i, j), ley in leyes.items():
            ley[(u[i] - u[j]) % n] += 1
    # La mutación trata diferencias de dos lazos como residuos uniformes.
    factor = 1 if mutar else 2
    for (i, j), ley in leyes.items():
        segundo = sum(ley[k] * h[k]**2 for k in range(n))
        cota = factor * n**2 * sum(x*x for x in h)
        exigir(segundo <= cota, "segundo momento, parejas", pares[i], pares[j],
               "módulo", n, "suma", segundo, "cota", cota)
    dual = 0
    rangos = Counter()
    soporte = [j for j in range(n) if f[j]]
    muestras = [(x, f[x[0]] * f[x[1]] * f[x[2]] * f[x[3]])
                for x in product(soporte, repeat=4)]
    for ciclo in product(range(len(pares)), repeat=4):
        aristas = list(zip(ciclo, ciclo[1:] + ciclo[:1]))
        if any(i == j for i, j in aristas):
            continue
        # La tercera coordenada es menos la suma de las dos primeras.
        columnas = [(inc[i][0] - inc[j][0], inc[i][1] - inc[j][1])
                    for i, j in aristas]
        a, b = columnas[0]
        rango = 2 if any(a * d != b * c for c, d in columnas) else 1
        etiquetas = {j for i in ciclo for j in pares[i]}
        exigir(len(etiquetas) <= 2 * (rango + 1), "soporte afín", ciclo, rango)
        rangos[rango] += 1
        for x, peso in muestras:
            s = sum(t * c for t, (c, _) in zip(x, columnas))
            if s % n:
                continue
            t = sum(v * d for v, (_, d) in zip(x, columnas))
            if not t % n:
                dual += peso
    exigir(traza == n**3 * dual and traza > 0, "traza frente a sistema", traza, dual)
    exigir(set(rangos) == {1, 2}, "ciclos insuficientes", rangos)
    return traza, sorted(rangos.items())


def soportes_afines():
    # Eliminación sobre los enteros, sin reducir módulo el tamaño del ciclo.
    vectores = [tuple(p.count(j) for j in range(6))
                for p in combinations_with_replacement(range(6), 2)]
    extremos = Counter()
    for tam in (2, 3, 4):
        for grupo in combinations(vectores, tam):
            base = {}
            for v in grupo[1:]:
                fila = [x-y for x, y in zip(v, grupo[0])]
                for k, pivot in sorted(base.items()):
                    if fila[k]:
                        fila = [pivot[k]*x - fila[k]*y for x, y in zip(fila, pivot)]
                if any(fila):
                    base[next(k for k, x in enumerate(fila) if x)] = fila
            r = len(base)
            soporte = sum(any(col) for col in zip(*grupo))
            exigir(soporte <= 2*(r+1), "tamaño del soporte", grupo, r, soporte)
            if soporte == 2*(r+1):
                extremos[r] += 1
    exigir(set(extremos) == {1, 2}, "rango de los casos extremos", extremos)
    return sorted(extremos.items())


def bloques():
    n = 6
    g = (4, 1, 3, 0, 3, 1)
    frecuencias = (2, 4)
    r = [[fourier(g, k - u) for u in frecuencias] for k in range(n)]
    sigma = [[suma(mul(v[i], conj(v[j])) for v in r) for j in range(2)]
             for i in range(2)]
    directo = sum(norma(suma(mul(conj(x), y) for x, y in zip(r[(b-a) % n],
                                                              r[(c-a) % n])))
                  for a, b, c in product(range(n), repeat=3))
    exigir(directo == n * sum(norma(x) for fila in sigma for x in fila),
           "segundo momento de los bloques", directo, sigma)
    # Separamos el caso de igualdad de índices del de igualdad de residuos.
    pruebas = 0
    for lam in ((0, 1, 3), (0, 0, 4), (1, 2, 5)):
        acumulado = 0
        cuartas = [0] * n
        for f1, f2 in product(range(6), repeat=2):
            z = (raiz(0), raiz(f1), raiz(f2))
            p = [suma(mul(zz, raiz(k*x)) for zz, k in zip(z, lam)) for x in range(n)]
            for x in range(n):
                cuartas[x] += norma(p[x])**2
            f = [g[x] * (norma(p[x]) - len(z)) for x in range(n)]
            for j, u in enumerate(frecuencias):
                esperado = fourier(f, -u)
                filas = [suma(mul(conj(z[b]), r[(lam[b]-lam[a]) % n][j])
                              for b in range(3) if a != b) for a in range(3)]
                hallado = suma(mul(zz, v) for zz, v in zip(z, filas))
                acumulado += norma(hallado)
                exigir(hallado == esperado, "signo mixto", lam, z, u, hallado, esperado)
                exigir(norma(hallado) <= len(z) * sum(map(norma, filas)),
                       "Cauchy de filas", lam, z, filas)
                pruebas += 1
        # Los momentos de orden cuatro de la esfera se reproducen con
        # peso m/(m+1) en fases planas y 1/(m+1) en vectores coordenados.
        m = len(lam)
        suma_r = sum(norma(v) for a, b in product(range(m), repeat=2)
                     if a != b for v in r[(lam[b]-lam[a]) % n])
        media = Q(m, m+1) * Q(acumulado, 36 * m**2)
        exigir(media == Q(suma_r, m*(m+1)), "norma mixta en la esfera", lam, media)
        for total in cuartas:
            media4 = Q(m, m+1)*Q(total, 36*m**2) + Q(1, m+1)
            exigir(media4 == Q(2*m, m+1), "cuarto momento", lam, media4)
    return directo, pruebas


def sublistas():
    total = 0
    for p in (3, 5, 7, 11, 13, 17, 29, 53, 97, 163, 251):
        lista = [2*p*j + j*j % p for j in range(p)]
        sumas = Counter(a+b for a, b in combinations_with_replacement(lista, 2))
        dif = Counter(a-b for a, b in product(lista, repeat=2) if a != b)
        exigir(max(lista) < 2*p*p and len(sumas) == p*(p+1)//2, "sumas", p)
        exigir(len(dif) == p*(p-1) and max(dif.values()) == 1, "diferencias", p)
        total += len(dif)
        if p > 13:
            continue

        def energia(conjunto):
            return sum(((b-a)**2 + 3*abs(b-a)) % 13
                       for a, b in product(conjunto, repeat=2) if a != b)

        for d in range(1, p+1):
            cifras = [energia(i) for i in combinations(lista, d)]
            media = Q(sum(cifras), len(cifras))
            exigir(media == Q(d*(d-1), p*(p-1))*energia(lista),
                   "selección posterior", p, d, media)
    return total


def triangulo():
    n = 3
    centro = 2
    fejer = [norma(suma(raiz(j*k) for j in range(n))) for k in range(6)]
    for k in range(6):
        lhs = suma(esc(2 * (n - abs(x-centro)), raiz(k*x))
                   for x in range(centro-n, centro+n+1))
        exigir(lhs == esc(2 * fejer[k], raiz(k * centro)), "triángulo", k, lhs)
        exigir(sum(fejer[(k + 2*j) % 6] for j in range(n)) == n**2, "masa", k)
    # De la Vallée Poussin. Medimos la respuesta del multiplicador
    # formando las diferencias con sus multiplicidades en cada núcleo.
    for m in (1, 2, 5, 11, 37, 101):
        tam = 10*m + 1
        def perfil(j):
            return Counter((a-b) % tam for a, b in product(range(j), repeat=2))
        alto, bajo = perfil(2*m), perfil(m)
        for k in range(tam):
            u = min(k, tam-k)
            valor = Q(alto[k] - bajo[k], m)
            ideal = max(0, min(1, Q(2*m-u, m)))
            exigir(valor == ideal, "multiplicador", m, k, valor, ideal)
    return fejer


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        print("Uso: python3 verificar.py [--self-test]")
        return 2
    mutar = bool(sys.argv[1:])
    try:
        datos = (exponentes(), fases_reales(), ciclos(mutar), soportes_afines(),
                 bloques(), sublistas(), triangulo())
    except Violacion as error:
        print("VIOLATION:", error)
        return 10
    if mutar:
        print("Mutación no detectada")
        return 1
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    sys.exit(main())
