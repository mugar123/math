#!/usr/bin/env python3
"""B-376. Certificados de reconstrucción, soportes y relaciones de altura uno."""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import comb, factorial, isqrt, prod
from pathlib import Path
import json
import sys


class Fallo(Exception):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def fuentes():
    raiz = Path(__file__).resolve().parents[3]
    catalogo = json.loads((raiz / "docs/research/priority-state.json").read_text())
    ficha, = (f for f in catalogo["cards"] if f["id"] == "B-376")
    relevo, = (f for f in catalogo["handoffs"]
               if f["id"] == "B-376" and f["role"] == "producer")
    exigir(relevo["key"] == "fe58c81d6292f31218ee5ede83ed85c070c799b62c89f9678507bc456aacc526",
           "clave")
    exigir(len(ficha["sources"]) == 7 and len(relevo["evidence"]) == 2, "ficha")
    for nombre, huella in {**ficha["sources"], **relevo["evidence"]}.items():
        exigir(sha256((raiz / nombre).read_bytes()).hexdigest() == huella, nombre)
    exigir(Q(291, 500) * sum(Q(1, factorial(i)) for i in range(1, 10)) > 1, "umbral")


def ventanas(fallo=""):
    """Expresa r veces cada coordenada como combinación de sumas disponibles."""
    total = 0
    for r in [*range(1, 13), 17, 31, 32, 33, 63, 64, 65]:
        k = (r - 1).bit_length()
        centros = list(range(2*r, 3*r))
        primero = list(range(r)) + centros + list(range(r, 2*r))
        segundo = list(range(0, 2*r, 2)) + centros + list(range(1, 2*r, 2))
        if fallo == "permutación" and r == 3:
            segundo = primero
        ordenes = primero, segundo
        posiciones = [{z: i for i, z in enumerate(orden)} for orden in ordenes]
        variantes = [[orden[i:i+r] for i in range(2*r+1)] for orden in ordenes]
        for x in range(3*r):
            coef = Counter({(0, r): 1})

            def salto(u, v, indice):
                pos = posiciones[indice][u]
                fin = posiciones[indice][v]
                exigir(abs(pos-fin) == r, "permutación")
                j, signo = min(pos, fin), (1 if pos < fin else -1)
                coef[indice, j] += signo
                coef[indice, j+1] -= signo

            # Camino explícito a cada b_j, leyendo los bits de j-2^k i módulo r.
            for j in range(r):
                i = x % r
                if x < 2*r:
                    salto(x, centros[i], 0)
                bits = (j - (2**k)*i) % r
                for l in reversed(range(k)):
                    puente = 2*i + ((bits >> l) & 1)
                    salto(centros[i], puente, 1)
                    i = puente % r
                    salto(puente, centros[i], 0)
                exigir(i == j, "camino")
            if fallo == "media":
                coef[0, r] -= 1
            resultado = [0]*(3*r)
            for (indice, j), valor in coef.items():
                for sitio in variantes[indice][j]:
                    resultado[sitio] += valor
            exigir(resultado == [r*int(z == x) for z in range(3*r)], "media")
            exigir(sum(map(abs, coef.values())) <= 1+4*r*(k+1), "coste")
            total += 1
    return total


def margenes(fallo=""):
    """Probabilidad exacta por hipergeométrica y potencias de las dos variantes."""
    total = 0
    for r in range(1, 6):
        bloque = 3*r
        for n in range(bloque, 6*bloque):
            resto = n % bloque
            for f in range(min(n, 7)):
                buen_grupo = Q(comb(n-1-f, bloque-1), comb(n-1, bloque-1))
                fracaso = 1 - Q(n-resto, n)*buen_grupo
                cota = Q(0 if fallo == "resto" else bloque, n) + Q(bloque*f, n-1)
                exigir(fracaso <= cota, "resto")
                total += 1
    h, y, log = Q(49, 100), Q(12, 25), Q(1, 6)
    if fallo == "agregado":
        h = Q(1, 2)
    exigir((1-y-log)*12 > 3, "unión")
    exigir(28*(y-max(2*log, Q(1, 16))) > 4 and y < h, "colas")
    exigir(h-2+2*log < -7*log and 2*h-1 <= Q(-1, 50), "agregado")
    return total


def pliegues(fallo=""):
    """Control directo de las desigualdades en los huecos interiores de §6."""
    M, doble = 101, 197
    primos = (11, 13, 17, 19, 23, 29, 31)
    longitudes = {p: doble//(2*p) for p in primos}
    minimo = min(p*longitudes[p] for p in primos)
    inicio = M-minimo + int(fallo != "extremo")
    intervalo = range(1, M+1)
    casos = [{M}, {1}, set(intervalo)]
    casos += [set(range(c, M+1, p)) | {1, M}
              for p in primos for c in range(1, p+1)]
    positivos = 0
    for U in casos:
        suma = Counter()
        huecos = Q(0)
        inferior = Q(0)
        for p in primos:
            R = longitudes[p]
            N = p*R
            masa = {x: 1 + (x+p*p) % 11 for x in U}
            total = sum(masa.values())
            imagen, clases = Counter(), Counter()
            for x, peso in masa.items():
                imagen[x % N] += peso
                clases[x % p] += peso
            ocupacion = max(Q(len(U.intersection(fila)), len(fila))
                            for fila in (range(c, M+1, p) for c in range(1, p+1)))
            borde = Q(2*(M-minimo), p)+2
            inferior += ((M//p)*(1-ocupacion) - borde)/(R*p)
            for y in intervalo:
                valor = Q(R*imagen[y % N]-clases[y % p], total*R*p)
                suma[y] += valor
                if inicio <= y <= minimo and y not in U:
                    exigir(imagen[y % N] == 0 and valor <= 0, "extremo")
                    huecos -= valor
        exigir(inferior <= huecos <= sum(map(abs, suma.values())), "huecos")
        positivos += int(inferior > 0)
    exigir(positivos > 0, "sin caso positivo")
    # Frecuencia 1/30 sobre 1 y 16. Los dos caracteres se oponen exactamente.
    a, b = Q(9-2, 11), Q(0-11, 11)
    exigir(a and b and a/7+b/11 == 0, "cancelación de fases")
    return len(casos), positivos


def rango(columnas):
    base = {}
    for inicial in columnas:
        v = list(map(Q, inicial))
        for i in range(len(v)):
            t = v[i]
            if t:
                if i not in base:
                    base[i] = [z/t for z in v]
                    break
                v = [z-t*w for z, w in zip(v, base[i])]
    return len(base)


def imagenes(columnas, cifras, ponderar):
    acumulado = Counter()
    for a in product(cifras, repeat=len(columnas)):
        y = tuple(sum(c*t for c, t in zip(a, fila)) for fila in zip(*columnas))
        acumulado[y] += 2**a.count(0) if ponderar else 1
    return acumulado


def fibras(fallo=""):
    """Compara fibras binarias y relaciones ternarias sin recorrer sus pares."""
    M = 24
    filas = {p: list(range(c, M+1, p)) for p, c in ((5, 1), (7, 2), (11, 1))}
    union = len(set().union(*filas.values()))
    resultados = []
    for ordenes in [(0,), (1,), (2,), (0, 1), (1, 2), (0, 1, 2)]:
        columnas = []
        D = max(ordenes)
        for p, fila in filas.items():
            for x in fila[:len(fila)-D]:
                vector = [0]*(M*len(ordenes))
                for etapa, d in enumerate(ordenes):
                    for i in range(d+1):
                        vector[M*etapa+x+i*p-1] = (-1)**i*comb(d, i)
                columnas.append(vector)
        n = len(columnas)
        g = rango(columnas)
        exigir(union-D*len(filas) <= g <= len(ordenes)*union, "rango")
        binarios = imagenes(columnas, (0, 1), False)
        izquierda = imagenes(columnas[:n//2], (-1, 0, 1), True)
        derecha = imagenes(columnas[n//2:], (-1, 0, 1), fallo != "peso")
        pares = sum(a*derecha[tuple(-x for x in y)] for y, a in izquierda.items())
        exigir(pares == sum(v*v for v in binarios.values()), "peso")
        exigir(4**n <= pares*len(binarios) and pares <= 2**(2*n-g), "fibras")
        resultados.append((n, g, pares))
    exigir(resultados[1][0] > resultados[1][1], "sin ciclo")
    return resultados


def cubo(fallo=""):
    """Diferencias por desplazamiento, momentos binomiales y sitios simples."""
    p0, pasos = 100043, (440, 630, 726, 804)
    k, t, M = 40, 750000, 6000000
    marcas = (0, 1, k, k+1)
    momentos = [0]*5
    relaciones = [Counter() for _ in range(3)]
    primos, visitas = set(), Counter()
    for bits in product((0, 1), repeat=4):
        p = p0 + sum(i*h for i, h in zip(bits, pasos))
        exigir(p not in primos and p*p > M
               and all(p % q for q in range(2, isqrt(p)+1)), "primos")
        primos.add(p)
        x = t-sum(b*i*h for b, i, h in zip(marcas, bits, pasos))
        exigir(x >= 1 and x+(k+1)*p <= M, "cabida")
        visitas.update(range((x-1) % p+1, M+1, p))
        signo = (-1)**sum(bits)
        if fallo == "signo" and sum(bits) == 1:
            signo *= -1
        secuencia = [signo]*k
        for d in range(3):
            for i, valor in enumerate(secuencia):
                relaciones[d][x+i*p] += valor
            secuencia = [a-b for a, b in zip(secuencia+[0], [0]+secuencia)]
    exigir(all(not any(c.values()) for c in relaciones[1:]), "signo")
    for x, valor in relaciones[0].items():
        for j in range(5):
            momentos[j] += valor*comb(x, j)
    esperado = prod(pasos)*sum(prod(i-b for b in marcas) for i in range(k))
    if fallo == "momento":
        esperado *= -1
    exigir(momentos == [0]*4+[esperado] and esperado > 0, "momento")
    simples = sum(v == 1 for v in visitas.values())
    exigir(simples >= 2*len(visitas)-sum(visitas.values()) > 0, "simple")
    return len(visitas), simples, esperado


def orientaciones(fallo=""):
    """Dos circuitos que comparten un vértice, un paso primo por arista."""
    aristas = [(1, 12), (12, 31), (14, 31), (1, 14),
               (1, 24), (24, 61), (30, 61), (1, 30)]
    if fallo == "paridad":
        aristas.pop()
    grados = Counter(z for arista in aristas for z in arista)
    exigir(all(d % 2 == 0 for d in grados.values()), "paridad")
    cuenta = 0
    for signos in product((-1, 1), repeat=len(aristas)):
        balance = Counter()
        for (u, v), s in zip(aristas, signos):
            balance[u] += s
            balance[v] -= s
        cuenta += not any(balance.values())
    inferior = prod(Q(comb(d, d//2), 2**(d//2)) for d in grados.values())
    exigir(cuenta >= inferior >= Q(3, 2)**(len(aristas)-len(grados)), "orientaciones")
    return cuenta


def medios(fallo=""):
    """Promedia exactamente todos los signos de cuatro progresiones."""
    primos, L = (11, 13, 17, 19), 4
    clases = {11: 1, 13: 3, 17: 8, 19: 1}
    filas = {p: [c+i*p for i in range(L)] for p, c in clases.items()}
    pruebas, norma, encuentros, pares = 0, 0, 0, 0
    for p in primos:
        otros = [q for q in primos if q != p]
        for q in otros:
            encuentros += len(set(filas[p]) & set(filas[q]))
            pares += sum((2*x-w-clases[p]) % p == 0
                         for x in filas[q] for w in filas[q])
        for signos in product((-1, 1), repeat=len(otros)):
            suma = Counter()
            for q, s in zip(otros, signos):
                for x in filas[q]:
                    suma[x % p] += s
            pruebas += sum(suma[c]*suma[(2*c-clases[p]) % p] for c in range(p))
            norma += sum(suma[c]**2 for c in range(p))
    if fallo == "diagonal":
        pares -= encuentros
    exigir(pruebas == 8*pares and encuentros > 0, "diagonal")
    exigir(8*(L//2-1)*encuentros <= pruebas <= norma == 8*4*3*L, "norma")
    return encuentros, pares


def autoprueba():
    detectados = []
    for funcion, nombre in [(ventanas, "permutación"), (ventanas, "media"),
                            (margenes, "resto"), (margenes, "agregado"),
                            (pliegues, "extremo"), (fibras, "peso"),
                            (cubo, "signo"), (cubo, "momento"),
                            (orientaciones, "paridad"), (medios, "diagonal")]:
        try:
            funcion(nombre)
        except Fallo as error:
            if str(error) != nombre:
                raise RuntimeError(nombre) from error
            detectados.append(nombre)
        else:
            raise RuntimeError("Sin detectar " + nombre)
    raise Fallo(", ".join(detectados))


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--self-test"]:
            autoprueba()
        if sys.argv[1:]:
            raise SystemExit("Uso: control.py [--self-test]")
        fuentes()
        print("CONTROL_OK", ventanas(), margenes(), pliegues(), fibras(),
              cubo(), orientaciones(), medios())
    except Fallo as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10) from exc
