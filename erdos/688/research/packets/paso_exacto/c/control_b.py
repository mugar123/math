"""B-382. Lectura independiente de B por C. Ensayo de (B1), (B8), (B9)."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, perm, prod
import sys


def verificar(condicion, mensaje):
    if not condicion:
        print("VIOLATION:", mensaje)
        raise SystemExit(10)


H = 12
PASO = 179 * 181
N = 16 * H * PASO
FILA = range(1, N + 1, PASO)
INDICES = range(1, H + 1)


def listas(x, u, y):
    # Dos opciones en cada una de las dos primeras etiquetas.
    datos = {q: {x % q, (x + u) % q} for q in (13, 17)}
    datos[19] = {(x + 2 * u) % 19}
    datos[23] = set()
    for grupo in ((79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139),
                  (149, 151, 157, 163, 167, 173, 191, 193, 197)):
        for k, q in enumerate(grupo):
            datos[q] = {(y + k * u) % q}
    verificar(all(q > H and gcd(PASO, q) == 1 for q in datos), "módulos")
    return datos


def calcular_marca(z, datos):
    pesos = {q: F(1, len(L)) for q, L in datos.items() if z % q in L}
    grado = sum(pesos.values(), F(0))
    if grado < 1:
        return grado, {None: F(1)}
    return grado, {q: w / grado for q, w in pesos.items()}


def dominacion(marcas):
    inicial = sum(1 / (1 + marcas[t]) for t in FILA)
    for k in range(H + 1):
        for ancla in (0, N // (3 * PASO)):
            c = Counter(t + (ancla + k) * (PASO if 2*t <= N else -PASO)
                        for t in FILA)
            verificar(set(c).issubset(FILA) and max(c.values()) <= 2,
                      "multiplicidad de las traslaciones")
            verificar(sum(w / (1 + marcas[t]) for t, w in c.items()) <= 2 * inicial,
                      "dominación por dos")


def historias(b, x, u, datos, alterar):
    masas = Counter()
    for js in product(INDICES, repeat=b-1):
        puntos = (x,) + tuple(x + j*u for j in js)
        muestras = [calcular_marca(z, datos)[1].items() for z in puntos]
        for resultado in product(*muestras):
            etiquetas, pesos = zip(*resultado)
            if None in etiquetas or len(set(puntos)) < b:
                continue
            if len(set(etiquetas)) < b and not alterar:
                continue
            masas[tuple(sorted(etiquetas))] += prod(pesos) / H**(b-1)
    # En el extremo inicial se elige 13 o 17 con la misma probabilidad.
    # De los doce vecinos solo sirven los dos primeros. El primero repite
    # la misma distribución y el segundo da 19 con probabilidad uno.
    esperado = (F(1), F(3, 2*H), F(1, H*H))[b-1]
    verificar(sum(masas.values()) == esperado, f"testigos distintos para b={b}")
    return masas


def cobertura(qs, y, u, marcas):
    d = prod(qs)
    phi = prod(q-1 for q in qs)
    longitud = 4 * len(qs)
    total = H**longitud
    # Histograma exacto de residuos con reemplazo.
    hist = Counter({1: 1})
    vecinos = [y + k*u for k in INDICES]
    for _ in range(longitud):
        nuevo = Counter()
        for z, w in hist.items():
            for v in vecinos:
                nuevo[z * (v-y) % d] += w
        hist = nuevo
    verificar(sum(hist.values()) == total and all(gcd(z, d) == 1 for z in hist),
              "soporte en unidades")
    tv = sum(max(F(w, total)-F(1, phi), 0) for w in hist.values())
    chi2 = F(phi * sum(w*w for w in hist.values()), total*total) - 1
    verificar(4*tv*tv <= chi2, "distancia por colisiones")
    distintos = 0
    for corte in (1, 2, 3):
        utilizables = [v for v in vecinos if marcas[v] >= corte and marcas[y] >= corte]
        # El producto no cambia al permutar los índices.
        realizables = {prod(v-y for v in grupo) % d
                       for grupo in combinations(utilizables, longitud)}
        masa = F(sum(hist[z] for z in realizables), total)
        exito = F(perm(len(utilizables), longitud), total)
        uniforme = F(len(realizables), phi)
        verificar(exito <= masa and abs(masa - uniforme) <= tv, "cobertura y distancia")
        verificar(1-uniforme <= 1-exito+tv, "cobertura con marcas")
        distintos += len(realizables)
    return distintos


def ensayo(alterar):
    familias = 0
    distintos = 0
    for x, u in ((FILA[0], PASO), (FILA[-1], -PASO)):
        y = x + (N // (3 * PASO)) * u
        datos = listas(x, u, y)
        marcas = {t: calcular_marca(t, datos)[0] for t in FILA}
        dominacion(marcas)
        for b in (1, 2, 3):
            for qs in historias(b, x, u, datos, alterar):
                familias += 1
                distintos += cobertura(qs, y, u, marcas)
    verificar(distintos > 0, "ensayo sin realización")
    return familias, distintos


if __name__ == "__main__":
    verificar(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    f, r = ensayo(bool(sys.argv[1:]))
    print("CONTROL_OK familias", f, "residuos sumados", r)
