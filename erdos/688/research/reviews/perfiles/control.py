"""B-158. Certificación independiente por ecuaciones con retardos y residuos."""
from fractions import Fraction as Q
from math import ceil, factorial, floor
from sys import argv

P = 10**26
PASO = 5
GRADO = 12
ULTIMA = 1060 // PASO


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def constante(valor):
    return [valor * P] + [0] * GRADO, 0


def integrar(i, anterior, suma, resta):
    # x=5(i+z). Polinomio A que aproxima P*y en 0<=z<=1.
    # (i+z)(P*y)' se aproxima por B, diferencia de dos polinomios conocidos.
    a = [sum(anterior[0])]
    b = [m - n for m, n in zip(suma[0], resta[0])]
    for k in range(GRADO):
        a.append((b[k] - k * a[k]) // (i * (k + 1)))
    # El error se verifica por sustitución, incluido el coeficiente final.
    residuo = [k * a[k] - b[k] for k in range(GRADO + 1)]
    for k in range(1, GRADO + 1):
        residuo[k - 1] += i * k * a[k]
    error = suma[1] + resta[1] + sum(map(abs, residuo))
    return a, anterior[1] + (error + i - 1) // i


def ganancia_completa():
    exigir(180 % PASO == 360 % PASO == 0, "retardos")
    corto, largo = 180 // PASO, 360 // PASO
    # Los valores en la celda i=0 son los límites por la derecha.
    g = {i: constante(1 if i < 0 else -1) for i in range(-largo, 1)}
    for i in range(1, ULTIMA + 1):
        g[i] = integrar(i, g[i - 1], g[i - largo], g[i - corto])
    return g


def acumuladas(u, orden):
    exigir(u % PASO == 360 % PASO == 0, "retardos")
    corto, largo = u // PASO, 360 // PASO
    previa = {i: constante(int(i >= 0)) for i in range(-largo, ULTIMA + 1)}
    for _ in range(orden):
        actual = {i: constante(0) for i in range(-largo, 1)}
        for i in range(1, ULTIMA + 1):
            actual[i] = integrar(i, actual[i - 1], previa[i - corto], previa[i - largo])
        yield actual
        previa = actual


def nodo(tabla, t):
    exigir(t > 0 and t % PASO == 0, "nodo", t)
    a, e = tabla[t // PASO]
    return Q(a[0] - e, P), Q(a[0] + e, P)


def tramo(g, izq, der):
    exigir(izq % PASO == der % PASO == 0 and 0 < izq < der, "tramo")
    inferiores, superiores = [], []
    for i in range(izq // PASO, der // PASO):
        a, e = g[i]
        inferiores.append(a[0] - e + sum(min(0, c) for c in a[1:]))
        superiores.append(a[0] + e + sum(max(0, c) for c in a[1:]))
    return Q(min(inferiores), P), Q(max(superiores), P)


def mostrar(nombre, par, cifras=15):
    print(nombre, floor(par[0] * 10**cifras), ceil(par[1] * 10**cifras), "en 10^-" + str(cifras))


def phi(s):
    exigir(0 < s < 1, "dominio de Phi")
    z = 1 - s
    alto = 1 / s - 1 - sum(z**k / k for k in range(1, 81))
    return alto - z**81 / (81 * s), alto


def cola_par(t, k, r):
    razon = t**2 / ((k + 1) * (k + 2))
    exigir(0 < razon < 1 and k in (4, 6), "cola par")
    return r * t**k / (factorial(k) * (1 - razon))


def cola_cuarta(filas, t):
    masa = nodo(filas[0], 360)[1]
    return masa**4 / 24 - nodo(filas[3], t)[0]


def casos(filas):
    a, b, c, d, e = (Q(j, 1000) for j in (81, 201, 493, 614, 694))
    ra, rb, rc, rd = Q(195, 180), Q(220, 180), Q(360, 220), Q(360, 195)
    for t, r in zip((a, b, c, d, e), (ra, rb, rc, rd, 2)):
        exigir(sum(t**k / factorial(k) for k in range(9)) > r, "log", r)
    resto = cola_par(a, 4, ra)
    chico = cola_par(c, 4, rc) * e / c
    medio = rd * cola_cuarta(list(acumuladas(195, 4)), 1000)
    medio += cola_par(d, 6, rd) + cola_par(b, 4, rb)
    alto = 2 * cola_cuarta(filas, 1060) + cola_par(e, 6, 2) + resto
    exigir(max(chico, medio, alto) < Q(9, 1000), "casos exteriores")
    print("exteriores por exceso en 10^-8", *(ceil(v * 10**8) for v in (chico, medio, alto)))
    dos = max(2 + 150 * a, 1 - 18 + 390 * a) / 2000
    coste = dos + a**2 * ra / 6
    exigir(coste < Q(85, 10000), "Poisson")
    exigir(resto / a < Q(1, 40000), "resto")
    exigir((Q(905, 100000) - coste) / ra - resto / a > Q(1, 2500), "masa")
    exigir(Q(25, 1000) / ra > Q(1, 50), "altura")


def verificar(alterar):
    g = ganancia_completa()
    filas = list(acumuladas(180, 5))
    exigir(ULTIMA * PASO < 6 * 180, "niveles")
    for t in range(PASO, ULTIMA * PASO + 1, PASO):
        a, b = nodo(g, t)
        c = d = -1
        for j, fila in enumerate(filas, 1):
            m, n = nodo(fila, t)
            c += 2 * (m if j % 2 else -n)
            d += 2 * (n if j % 2 else -m)
        exigir(max(a, c) <= min(b, d), "compatibilidad", t)
    for l, h, inferior, superior in (
            (280, 700, -1000, 390), (520, 700, -1000, 150),
            (640, 820, -1000, -18), (640, 880, -1000, 1),
            (640, 700, -1000, -50), (820, 880, -25, 1000)):
        a, b = tramo(g, l, h)
        mostrar(f"g[{l},{h}]", (a, b), 8)
        exigir(inferior < 1000 * a <= 1000 * b < superior, "intervalo", l, h)
    for t in (640, 820, 880, 1000):
        mostrar(f"g({t})", nodo(g, t))
    exigir(nodo(g, 880)[0] > Q(1, 4000), "extremo 880")
    a, b = nodo(g, 1000)
    exigir(a > Q(905, 100000), "óptimo")
    s = ((1 - b) / 2, (1 - a) / 2)
    umbral = (phi(s[1])[0], phi(s[0])[1])
    mostrar("s", s)
    mostrar("Phi", umbral)
    exigir(Q("0.4954583") < s[0] <= s[1] < Q("0.4954589"), "supervivencia")
    exigir(Q("0.316060") < umbral[0] <= umbral[1] < Q("0.316062"), "umbral")
    casos(filas)
    limite = 0 if alterar else Q(1, 1000)
    exigir(nodo(g, 880)[1] < limite, "cota superior en 880", limite)
    print(f"CONTROL_OK paso={PASO} grado={GRADO} nodos={ULTIMA}")


if __name__ == "__main__":
    if argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    verificar(len(argv) == 2)
