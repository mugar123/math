#!/usr/bin/env python3
"""B-316. Revisión por niveles de grado, fases del TCR y sumas por columnas."""

from collections import Counter
from hashlib import sha256
from itertools import combinations, pairwise, zip_longest
import json
import lzma
from math import gcd, isqrt, prod
from operator import add
from pathlib import Path
import sys


PAQUETES = Path(__file__).resolve().parents[2] / "packets"
S = 32768
# Inicio -> fin, fases, ventanas, hojas, menor margen, pares (tamaño, fase).
BLOQUES = {
    907: (936, 282, 5, 145, 8, 7155),
    937: (952, 192, 5, 89, 5, 2712),
    953: (970, 144, 4, 88, 22, 2133),
    971: (982, 90, 4, 88, 35, 882),
    983: (990, 54, 3, 59, 6, 348),
    991: (996, 30, 2, 30, 76, 135),
    997: (1000, 12, 2, 30, 163, 30),
}


def exigir(valido, motivo, *datos):
    if not valido:
        raise ValueError(motivo, *datos)


def campos(pares):
    objeto = dict(pares)
    exigir(len(objeto) == len(pares), "clave repetida")
    return objeto


def leer(ruta, huella):
    bruto = (PAQUETES / ruta).read_bytes()
    exigir(sha256(bruto).hexdigest() == huella, "huella", ruta)
    if ruta.endswith(".xz"):
        bruto = lzma.decompress(bruto)
    datos = json.loads(bruto, object_pairs_hook=campos)
    exigir(type(datos) is list, "formato", ruta)
    return datos


def criba(tope):
    candidatos = set(range(2, tope+1))
    for p in range(2, isqrt(tope)+1):
        if p in candidatos:
            candidatos.difference_update(range(p*p, tope+1, p))
    return sorted(candidatos)


PRIMOS = criba(2477)
P = [p for p in PRIMOS if 7 <= p <= 23]
M = prod(P)


def lista(objeto, q, e):
    exigir(type(objeto) is dict and set(objeto) == {"q", "n", "residuos"}, "campos")
    exigir(type(objeto["n"]) is int and objeto["n"] == e and
           type(objeto["q"]) is int and objeto["q"] == q, "tramo", e)
    ps = [p for p in PRIMOS if q <= p <= e]
    rs = objeto["residuos"]
    exigir(type(rs) is list and len(rs) == len(ps), "longitud", e)
    exigir(all(type(a) is int and 0 <= a < p for p, a in zip(ps, rs)), "residuo", e)
    return ps, rs


def mascara(p, a, n):
    # La suma geométrica da los índices 0, p, 2p, ... Se trunca tras el traslado.
    unos = ((1 << (p*(1+n//p))) - 1) // ((1 << p) - 1)
    return (unos << ((a-1) % p)) & ((1 << n) - 1)


def enlace(paquete, huella, q, cantidad, objetivo):
    datos = leer(paquete + "/testigos.json", huella)
    cubiertos = set()
    for objeto in datos:
        e = objeto["n"]
        exigir(e in objetivo, "fuera del enlace", e)
        ps, rs = lista(objeto, q, e)
        union = 0
        for p, a in zip(ps, rs):
            union |= mascara(p, a, e)
        exigir(union.bit_count() == e, "enlace", e)
        cubiertos.update(range(ps[-1], e+1))
    exigir(len(datos) == cantidad and cubiertos == objetivo, "tamaños del enlace", q)
    return cubiertos


def testigo(objeto, b, e, completo=False):
    ps, rs = lista(objeto, 7, e)
    exigir(ps[-1] == b, "inicio", b)
    niveles = [(1 << e) - 1]  # En niveles[k] están los sitios con grado al menos k.
    primeros = []
    t, periodo = 0, 1
    for p, a in zip(ps, rs):
        v = mascara(p, a, e)
        if niveles[-1] & v:
            niveles.append(0)
        for k in range(len(niveles)-1, 0, -1):
            niveles[k] |= v & niveles[k-1]
        # Primer representante positivo del prefijo por el TCR, hasta salir de [1,e].
        if (t or periodo) <= e:
            t += periodo * ((a-t)*pow(periodo, -1, p) % p)
            periodo *= p
            primeros.append(t or periodo)

    exigir(niveles[1] == niveles[0], "hueco", e)
    if completo:
        clases = list(zip(ps, rs))
        for x in range(1, e+1):
            d = sum(x % p == a for p, a in clases)
            bit = 1 << (x-1)
            exigir(all(bool(v & bit) == (k <= d) for k, v in enumerate(niveles)),
                   "grado directo", e, x)
        # Comprobar el primer sitio de cada prefijo también sin usar inversas.
        for k, t in enumerate(primeros, 1):
            x = next((x for x in range(1, e+1)
                      if all(x % p == a for p, a in clases[:k])), e+1)
            exigir(x == min(t, e+1), "primer sitio", e, k)
    perfiles = {}
    for n in range(b, e+1):
        corte = (1 << n) - 1
        capas = [(v & corte).bit_count() for v in niveles[2:]]
        maximo = 1 + sum(c > 0 for c in capas)
        exigir(maximo <= (16 if n <= 1488 else 4), "grado", n, maximo)
        w = sum(capas)
        j = sum(i*c for i, c in enumerate(capas, 1))
        a = sum(x <= n for x in primeros)
        perfiles[n] = len(ps), w, j, maximo, a
    return perfiles


def positivos(datos, completo=False):
    saltos = [p for p in PRIMOS if 907 <= p <= 1871]
    exigir(saltos[0] == 907 and saltos[-1] == 1871 and len(datos) == len(saltos)-1 == 131,
           "saltos")
    filas = {}
    for obj, (b, siguiente) in zip(datos, pairwise(saltos)):
        filas.update(testigo(obj, b, siguiente-1, completo))
    exigir(set(filas) == set(range(907, 1871)) and sum(filas) == 1338514, "intervalo")
    exigir(sum(len(obj["residuos"]) for obj in datos) == 28427, "total de residuos")
    muestras = {
        907: (152, 169, 293, 16, 16), 910: (152, 170, 294, 16, 16),
        997: (165, 195, 331, 16, 16), 1000: (165, 199, 338, 16, 16),
        1001: (165, 199, 338, 16, 16), 1290: (206, 300, 461, 16, 15),
        1488: (233, 384, 564, 16, 16), 1489: (234, 375, 526, 4, 3),
        1870: (282, 526, 751, 4, 3),
    }
    exigir(all(filas[n] == f for n, f in muestras.items()), "muestras")
    _, w, j, grados, largos = zip(*filas.values())
    exigir((sum(w), sum(j)) == (330524, 485321), "incidencias")
    exigir(Counter(grados) == {16: 576, 11: 2, 6: 4, 4: 382}, "perfil de grado")
    exigir(Counter(largos) == {16: 444, 15: 112, 4: 68, 3: 340}, "alineación")
    exigir([n for n, f in filas.items() if f[3] == 6] == [1447, 1448, 1449, 1450] and
           [n for n, f in filas.items() if f[3] == 11] == [1481, 1482], "grados intermedios")
    return set(filas)


def clasificar(completo=False):
    # Para no tener terna de 7,11,13 en [1,907] la fase es 1001*j-e, 0<=e<=93.
    modulos = [prod(trio) for trio in combinations(P, 3)]
    exigir(P == [7, 11, 13, 17, 19, 23] and M == 7436429 and min(modulos) == 1001,
           "primos del TCR")
    cotas = {}
    primeras = {}
    for j in range(M//1001):
        restos = [(1001*j-1) % d + 1 for d in modulos]
        # Si r<=907 hace falta e>=r para volver al extremo alto del periodo.
        # Si r>907 hace falta e<=r-908 para seguir sobre 907.
        bajo = max([0] + [r for r in restos if r <= 907])
        alto = min([93] + [r-908 for r in restos if r > 907])
        if bajo <= alto:
            cotas[j] = bajo, alto
            for e in range(bajo, alto+1):
                t = (1001*j-e) % M
                choque = min((t-1) % d + 1 for d in modulos)
                exigir(choque == 1001-e, "primer choque", j, e)
                primeras[t] = choque
    exigir(cotas == {0: (0, 93), 1: (0, 93), 3715: (0, 93)} and
           len(primeras) == 282, "clasificación")
    if completo:
        # Recorrer las M fases sin clasificarlas por el cociente j.
        directas = {}
        for t in range(M):
            if all((t-1) % d >= 907 for d in modulos):
                directas[t] = min((t-1) % d + 1 for d in modulos)
        exigir(directas == primeras, "fases directas")
    return primeras


def precio(w, p):
    # Fila i = w[ip:(i+1)p]. La columna k suma la clase de k+1 módulo p.
    m = len(w)
    if p >= m:
        return S
    if 2*p >= m:
        return max(S, max(map(add, w, w[p:])))
    filas = (w[i:i+p] for i in range(0, m, p))
    return max(S, max(map(sum, zip_longest(*filas, fillvalue=0))))


def hoja(w, m, s, rama, libres, completo=False):
    exigir(type(w) is list and len(w) == m and
           all(type(v) is int and 0 <= v <= S for v in w), "peso")
    for x, v in enumerate(w, 1):
        if v:
            exigir(gcd(x-s, M) == 1, "prefijo", x)
            exigir(rama is None or x % 29 != rama, "rama", x)
    coste = 0
    for p in libres:
        c = precio(w, p)
        if completo:
            exacto = max(sum(w[(a-1) % p::p]) for a in range(p))
            exigir(exacto == c, "máximo directo", p)
        coste += c
    margen = sum(w) - coste
    exigir(margen > 0, "margen", margen)
    return margen


def cabecera(fila):
    exigir(type(fila) is list and len(fila) == 6 and
           all(type(v) is int for v in fila[:5]), "cabecera")
    b, r, a, u, m, hojas = fila
    exigir(b in BLOQUES and r == BLOQUES[b][0] and 29 <= m <= b and
           0 <= a <= 1001 and u in (0, 1), "ventana")
    exigir(type(hojas) is list and len(hojas) in (1, 29), "ramas")
    s = a + (M-1001)//2*u
    exigir((2*s - 2*a + 1001*u) % M == 0, "fase local")
    return s


def transporte(filas, b, primeras):
    # Registrar la acción de la ventana como una sola fase módulo M.
    recibidas = {}
    for fila in filas:
        s = cabecera(fila)
        inicio, _, _, _, m, hojas = fila
        exigir(inicio == b, "bloque")
        for h in range(b-m+1):
            for signo, origen in ((1, h), (-1, h+m+1)):
                t = (origen + signo*s) % M
                exigir(t not in recibidas, "fase repetida", b, t)
                if len(hojas) == 29:
                    exigir({(origen + signo*j) % 29 for j in range(len(hojas))}
                           == set(range(29)), "transporte del 29")
                recibidas[t] = signo
    esperadas = {t for t, x in primeras.items() if x > b}
    exigir(set(recibidas) == esperadas, "fase pendiente", b)
    exigir(sum(recibidas.values()) == 0, "orientaciones")
    total = 0
    for n in range(b, BLOQUES[b][0]+1):
        posibles = {t for t, x in primeras.items() if x > n}
        exigir(len(posibles) == 3*(1001-n) and posibles <= recibidas.keys(), "fase", n)
        total += len(posibles)
    return len(recibidas), total


def negativos(ventanas, primeras, completo):
    grupos = {b: [] for b in BLOQUES}
    for fila in ventanas:
        cabecera(fila)
        grupos[fila[0]].append(fila)
    tamanos = []
    maximos = masa = hojas = pares = pesos = 0
    for b, filas in grupos.items():
        r = BLOQUES[b][0]
        tamanos.extend(range(b, r+1))
        fases, casos = transporte(filas, b, primeras)
        margenes = []
        for fila in filas:
            s = cabecera(fila)
            m, ramas = fila[-2:]
            libres = [p for p in PRIMOS if (23 if len(ramas) == 1 else 29) < p <= r]
            for i, w in enumerate(ramas):
                rama = i if len(ramas) == 29 else None
                margenes.append(hoja(w, m, s, rama, libres, completo))
                exigir(max(w) == S, "máximo de hoja")
                pesos += len(w)
                maximos += len(libres)
                masa = max(masa, sum(w))
        perfil = (r, fases, len(filas), len(margenes), min(margenes), casos)
        exigir(perfil == BLOQUES[b], "recuento de bloque", b, perfil)
        hojas += len(margenes)
        pares += casos
    exigir(tamanos == list(range(907, 1001)), "tamaños sin analizar")
    exigir((len(ventanas), hojas, maximos, masa, pares, pesos) ==
           (25, 529, 80664, 14423752, 13395, 493612), "totales")
    return hojas, maximos, pares


def falsacion(datos, ventanas, primeras):
    rechazadas = []

    def rechazar(motivo, funcion, *args):
        try:
            funcion(*args)
        except ValueError as error:
            if error.args[0] == motivo:
                rechazadas.append(motivo)
                return
            raise RuntimeError((motivo, error.args)) from error
        raise RuntimeError(("alteración aceptada", motivo))

    rechazar("clave repetida", campos, [("n", 910), ("n", 910)])
    rechazar("saltos", positivos, datos[:-1])
    obj = datos[0]
    rechazar("tramo", testigo, dict(obj, n=909), 907, 910)
    rechazar("tramo", testigo, dict(obj, q=11), 907, 910)
    rs = obj["residuos"]
    rechazar("longitud", testigo, dict(obj, residuos=rs[:-1]), 907, 910)
    for a in (-1, 7, True):
        rechazar("residuo", testigo, dict(obj, residuos=[a]+rs[1:]), 907, 910)
    rechazar("hueco", testigo, dict(obj, residuos=[2]+rs[1:]), 907, 910)

    # La clase nueva en 1543 conserva cobertura pero eleva el grado de 23 a cinco.
    obj = next(f for f in datos if f["n"] == 1548)
    rechazar("grado", testigo, dict(obj, residuos=obj["residuos"][:-1]+[23]), 1543, 1548)

    filas = [f for f in ventanas if f[0] == 907]
    rechazar("fase pendiente", transporte, filas[1:], 907, primeras)
    rechazar("fase repetida", transporte, filas+filas[:1], 907, primeras)
    fila = filas[0]
    rechazar("ventana", cabecera, [907, 935]+fila[2:])
    rechazar("ventana", cabecera, fila[:4]+[908, fila[-1]])
    rechazar("ramas", cabecera, fila[:-1]+[fila[-1][:-1]])
    for indice, valor, error in ((0, -1, "peso"), (0, S+1, "peso"), (0, True, "peso"),
                                 (4, 1, "prefijo"), (28, 1, "rama")):
        w = fila[-1][0].copy()
        w[indice] = valor
        rechazar(error, hoja, w, fila[-2], cabecera(fila), 0, [31])

    # Hacer nulo exactamente el margen 5 conservando los máximos.
    fila = next(f for f in ventanas if f[:5] == [937, 952, 970, 0, 922])
    w = fila[-1][3].copy()
    libres = [p for p in PRIMOS if 29 < p <= 952]
    antes = [precio(w, p) for p in libres]
    exigir(sum(w)-sum(antes) == 5 and w[4] == 7203, "referencia de margen")
    w[4] -= 5
    exigir(antes == [precio(w, p) for p in libres], "cambio de máximos")
    rechazar("margen", hoja, w, 922, cabecera(fila), 3, libres)
    print("VIOLATION:", len(rechazadas), "alteraciones rechazadas por su causa")
    return 10


def main():
    exigir(sys.argv[1:] in ([], ["--self-test"], ["--completo"]), "argumentos")
    completo = "--completo" in sys.argv
    datos = leer("puente_siete/testigos.json",
                 "14f7e655db6eac72c9ae965495b02226d53384a800d7e473b42a3b3e0f8437ee")
    ventanas = leer("puente_siete/pesos.json.xz",
                    "d33b665c6cec8520f9a243d86d61ae1753c82d12fd289a2be5369053108d488d")
    primeras = clasificar(completo)
    if "--self-test" in sys.argv:
        return falsacion(datos, ventanas, primeras)
    centro = positivos(datos, completo)
    hojas, maximos, pares = negativos(ventanas, primeras, completo)
    izq = enlace("testigos_siete",
                 "662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4",
                 7, 37, {733} | set(range(739, 907)))
    der = enlace("testigos_once",
                 "dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d",
                 11, 82, set(range(1871, 2478)))
    exigir(izq | centro | der == {733} | set(range(739, 2478)), "empalme")
    print("CONTROL_OK B-316", len(datos), "testigos", len(centro), "tamaños",
          sum(centro), "sitios", hojas, "hojas", maximos, "máximos", pares, "pares tamaño-fase",
          "completo" if completo else "ordinario")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, lzma.LZMAError) as error:
        print("VIOLATION:", str(error)[:200])
        sys.exit(10)
