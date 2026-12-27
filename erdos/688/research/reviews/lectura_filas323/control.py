"""Revisión B-323. Frontera de subconjuntos, simultánea en todos los residuos.

Sin argumentos comprueba toda la barrera y una selección de precios.
--completo recalcula las 36 listas, las ramas reflejadas y tres antecedentes.
--self-test inyecta errores semánticos en memoria y exige el motivo del rechazo.
"""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import defaultdict
from functools import cache
from hashlib import sha256
from itertools import zip_longest
import json
from math import gcd, isqrt
from pathlib import Path
from struct import Struct
import sys

PAQUETE = Path(__file__).resolve().parents[2] / "packets" / "precios_filas"
HUELLAS = {
    "informe.md": "3fd23dd4a79f87c4978301986428070d94211c601c14021720cf9bef92b92571",
    "verificar.py": "9b5bded0415786b0cfae3b856930f0ead29be86f22910f40c0a2e3737c576226",
    "control.cpp": "9b0d68297f23cdb2bb34121fcc880e919211b9b39e562ff7f54cd86d6282ec34",
    "barrera.json": "43b1896d8e47913c6ca5b32afc104097040871f283e7f82661b2f62404f687c8",
    "hasta.json": "1ef93960c53131b5b179861e02bcd252465f258da307e30f3f29ec73f1739b96",
    "ramas_3931.json": "afc5305436c7eb3822679144b1bf425b0e7d6b2c27120bde7900c569519f5761",
    "huecos.json": "188870633d25cfcd7d4e4b2e98b82caae576014ff0d6da7bd6871d9f0195be6c",
}


def exigir(vale, causa):
    if not vale:
        raise ValueError(causa)


def cargar():
    datos = {}
    for nombre, huella in HUELLAS.items():
        bruto = (PAQUETE / nombre).read_bytes()
        exigir(sha256(bruto).hexdigest() == huella, "huella " + nombre)
        if nombre.endswith(".json"):
            datos[nombre[:-5]] = json.loads(bruto)
    return datos


def criba(n):
    tabla = [True] * (n + 1)
    for i in range(2, isqrt(n) + 1):
        if tabla[i]:
            for j in range(i * i, n + 1, i):
                tabla[j] = False
    return tuple(i for i in range(17, n + 1) if tabla[i])


P = criba(3943)


def admisible(sitios, p, previos, n):
    exigir(all(type(x) is int and 1 <= x <= n for x in sitios), "sitio")
    exigir(len(set(sitios)) == len(sitios), "duplicado")
    if len(sitios) < 2:
        return
    exigir(gcd(*(x - sitios[0] for x in sitios[1:])) % p == 0, "paso")
    for t in previos:
        if t > len(sitios):
            break
        exigir(len({x % t for x in sitios}) < t, "omisión")


def dual(datos):
    n, q, g, filas = datos
    exigir([n, q, g] == [3931, 17, 10**6], "escala")
    previos = {p: P[:j] for j, p in enumerate(P) if p <= n}
    saldo = {p: 2 * g for p in previos}
    demanda = [0] + [2 * g] * n
    candidatos = defaultdict(set)
    incidencias = 0
    for v, p, lista in filas:
        exigir(type(p) is int and p in saldo, "primo")
        exigir(type(v) is int and v > 0 and len(lista) >= 2, "masa")
        for sitios in (lista, [n + 1 - x for x in lista]):
            admisible(sitios, p, previos[p], n)
            saldo[p] -= v
            exigir(saldo[p] >= 0, "presupuesto")
            for x in sitios:
                demanda[x] -= v
            incidencias += len(sitios)
            if p <= 245:
                candidatos[p].add(sum(1 << ((x - 1) // p) for x in sitios))

    libre = sum(saldo.values())
    falta = sum(max(0, d) for d in demanda)
    exigir(libre >= falta, f"déficit {falta - libre}")
    exigir((len(saldo), len(filas), incidencias) == (540, 26377, 152274), "volumen")
    exigir((libre, falta, libre - falta) == (272393624, 272393410, 214), "saldos")
    exigir((min(demanda[1:]), max(demanda), demanda[1966]) == (2, 1562586, 8), "centro")

    # Completar con unitarios en escala n veces mayor, incluida la holgura uniforme.
    columnas = [0] + [n * d + 214 for d in demanda[1:]]
    x = 1
    for p in saldo:
        restante = n * saldo[p]
        while restante:
            exigir(x <= n, "exceso de oferta")
            tomar = min(restante, columnas[x])
            restante -= tomar
            columnas[x] -= tomar
            if columnas[x] == 0:
                x += 1
    exigir(x == n + 1 and not any(columnas), "demanda sin cubrir")
    return candidatos


@cache
def partes(m, t):
    return tuple(sum(1 << i for i in range(r, m, t)) for r in range(t))


def capacidad(w, p, previos, semillas=()):
    """Cada bit de una máscara representa una posición simultánea en p filas."""
    bloques = [w[j:j + p] for j in range(0, len(w), p)]
    m = len(bloques)
    ts = previos[:bisect_right(previos, m)]
    if not ts:
        return max(map(sum, zip_longest(*bloques, fillvalue=0)))
    grupos = [partes(m, t) for t in ts]
    bloques[-1] += [0] * (p - len(bloques[-1]))

    # Vector de p enteros sin signo. Reservamos el bit alto de cada componente.
    cota = max(w) * m
    k = 32 if cota < 2**31 else 64
    exigir(cota < 1 << (k - 1), "acarreo")
    formato = Struct("<" + str(p) + ("I" if k == 32 else "Q"))
    vectores = [int.from_bytes(formato.pack(*b), "little") for b in bloques]

    def vector(mascara):
        z = 0
        while mascara:
            i = mascara.bit_length() - 1
            z += vectores[i]
            mascara ^= 1 << i
        return z

    def componentes(z):
        return formato.unpack(z.to_bytes(formato.size, "little"))

    def testigo(vivos, valor):
        filas = componentes(vector(vivos))
        inicio = filas.index(valor) + 1
        sitios = [inicio + p * i for i in range(m)
                  if vivos >> i & 1 and inicio + p * i <= len(w)]
        admisible(sitios, p, previos, len(w))
        exigir(sum(w[x - 1] for x in sitios) == valor, "testigo")

    # Obtener solamente un valor alcanzado para acelerar la prueba del máximo.
    # La validez del testigo se comprueba directamente en sitios físicos.
    todos = (1 << m) - 1
    base = patron = 0
    if len(ts) >= 3:
        for semilla in semillas:
            z = semilla & todos
            valor = max(componentes(vector(z)))
            if valor > base:
                base, patron = valor, z
        for fila in zip(*bloques):
            a = list(fila)
            z = todos
            for t, clases in zip(ts, grupos):
                r = min(range(t), key=lambda h: sum(a[h::t]))
                a[r::t] = [0] * len(a[r::t])
                z &= ~clases[r]
            if sum(a) > base:
                base, patron = sum(a), z
        base = max(componentes(vector(patron)))
        testigo(patron, base)

    # Programación dinámica sobre subconjuntos de índices aún vivos.
    # Se reúnen estados iguales. Un vector se conserva si alguna fila mejora base.
    unos = ((1 << (p * k)) - 1) // ((1 << k) - 1)
    altos = unos << (k - 1)
    ajuste = altos - unos * (base + 1)
    frontera = {todos: sum(vectores)}
    precios = {}
    for clases in grupos:
        nueva = {}
        for vivos, valor in frontera.items():
            if any(not (clase & vivos) for clase in clases):
                nueva[vivos] = valor
                continue
            for clase in clases:
                quitar = clase & vivos
                if quitar not in precios:
                    precios[quitar] = vector(quitar)
                restante = valor - precios[quitar]
                if (restante + ajuste) & altos:
                    nueva[vivos ^ quitar] = restante
        frontera = nueva
        if not frontera:
            break
    for vivos, valor in frontera.items():
        tope = max(componentes(valor))
        if tope > base:
            base, patron = tope, vivos
    testigo(patron, base)
    return base


def margenes(w, a, semillas, limite=None):
    primos = P[int(a >= 0):bisect_right(P, len(w))]
    anteriores = primos[:limite]
    topes = [capacidad(w, p, anteriores[:i], semillas.get(p, ()))
             for i, p in enumerate(primos)]
    return sum(w) - sum(topes), topes


def capas(b, pares):
    exigir(pares and all(type(h) is type(v) is int and 0 < h <= (b + 1) // 2 and v > 0
                         for h, v in pares), "capas")
    # Diferencias del perfil hasta la mitad, luego completar el otro extremo.
    pendiente = sum(v for _, v in pares)
    bajas = defaultdict(int)
    for h, v in pares:
        bajas[h] += v
    mitad = [0]
    for j in range(1, (b + 1) // 2 + 1):
        mitad.append(mitad[-1] + pendiente)
        pendiente -= bajas[j]
    return [mitad[min(x, b + 1 - x)] for x in range(1, b + 1)]


def tramo(b, fin, delta, M):
    exigir(b in P and fin + 1 in P and b <= fin, "extremos")
    e = 0
    for n in range(b, fin + 1):
        if n > b and n in P:
            e += 1
        exigir(delta - e * M > 0, "extensión")
    exigir(delta - (e + 1) * M <= 0, "salto")
    return delta - e * M


def casos(datos):
    inicio = 17
    listas = []
    finales = []
    for i, (b, fin, pares, delta, M) in enumerate(datos["hasta"]):
        exigir(b == inicio, "continuidad")
        w = capas(b, pares)
        if i < 14:
            exigir(w == [b // 16 + min(b // 3, x, b + 1 - x) for x in range(1, b + 1)],
                   "perfil antiguo")
        exigir(M == max(w) and type(delta) is int, "máximo de sitio")
        finales.append(tramo(b, fin, delta, M))
        listas.append((b, -1, w, delta))
        inicio = fin + 1
    exigir(inicio == 3931 and len(listas) == 17, "final")
    exigir(finales == [4, 14, 42, 13, 58, 395, 351, 723, 1133, 1159, 941, 390, 1115,
                       499, 48004093, 24723292, 12400485], "márgenes finales")
    ramas = [(3931, *registro) for registro in datos["ramas_3931"]] + datos["huecos"]
    vistos = {3931: set(), 3769: set(), 3727: set()}
    for n, a, w, delta in ramas:
        exigir(n in vistos and type(a) is int and (a == -1 if n == 3727 else 0 <= a < 17),
               "rama")
        exigir(len(w) == n and all(type(x) is int and x >= 0 for x in w)
               and max(w) == 65536 and type(delta) is int, "pesos")
        exigir(all(v == 0 or x % 17 != a for x, v in enumerate(w, 1)), "clase fija")
        orbita = {a, (n + 1 - a) % 17} if a >= 0 else {a}
        exigir(not vistos[n].intersection(orbita), "rama repetida")
        vistos[n].update(orbita)
        if n == 3931:
            tramo(n, 3942, delta, max(w))
        exigir((delta + 65535) // 65536 == {3727: 13, 3769: 11, 3931: 1}[n], "huecos")
        listas.append((n, a, w, delta))
    exigir(vistos == {3931: set(range(17)), 3769: set(range(17)), 3727: {-1}}, "falta rama")
    exigir(len(listas) == 36, "número de listas")
    return listas


def contrastes():
    # Acumulación de dos descuentos. El mínimo local inicial pierde 5 en vez de 3.
    w = [0] * 507
    w[::23] = [1 if i in (2, 19) else 3 if i == 6 else 4 for i in range(23)]
    exigir(capacidad(w, 23, (17, 19)) == 82, "solapamiento")
    # Enumerar literalmente todos los subconjuntos en filas pequeñas.
    for p, ts in ((5, (2, 3)), (7, (2, 3, 5)), (11, (3, 5, 7))):
        for m in range(1, 10):
            n = p * m - 1
            w = [(i * i * 31 + i) % 17 for i in range(n)]
            maximo = 0
            for r in range(1, p + 1):
                fila = range(r, n + 1, p)
                for bits in range(1 << len(fila)):
                    L = [x for i, x in enumerate(fila) if bits >> i & 1]
                    if all(len({x % t for x in L}) < t for t in ts):
                        maximo = max(maximo, sum(w[x - 1] for x in L))
            exigir(capacidad(w, p, ts) == maximo, "subconjuntos")


def contrastar(n, a, w, esperado, semillas):
    calculo, valores = margenes(w, a, semillas)
    exigir(calculo == esperado, f"margen n={n} a={a} obtenido={calculo}")
    return valores


def comprobar(datos, completo):
    contrastes()
    semillas = dual(datos["barrera"])
    listas = casos(datos)
    num = maximos = reflejos = adicionales = 0
    huella = sha256()
    for n, a, w, delta in listas:
        if not completo and n > 1951 and (n, a) not in {(3931, 2), (3769, 1)}:
            continue
        valores = contrastar(n, a, w, delta, semillas)
        huella.update((str([n, a, *valores]) + "\n").encode())
        num += 1
        maximos += len(valores)
        if completo and a >= 0:
            espejo = (n + 1 - a) % 17
            if espejo != a:
                exigir(all(v == 0 or x % 17 != espejo for x, v in enumerate(reversed(w), 1)),
                       "clase reflejada")
                exigir(margenes(w[::-1], espejo, semillas) == (delta, valores), "reflexión")
                reflejos += 1
                adicionales += len(valores)
    if completo:
        exigir((num, maximos, reflejos, adicionales) == (36, 16240, 16, 8456), "recuento")
        exigir(huella.hexdigest() == "4096114e339478516a9a3c5e8d60418b16318ef0061704cddc0d708add6764e3",
               "máximos completos")
        exigir([p for p in P if 3727 < p <= 3769] == [3733, 3739, 3761, 3767, 3769],
               "primos intermedios")
        for b, s, esperado in ((2417, 3, 68285), (3727, 5, 12638), (3881, 5, 153)):
            w = capas(b, [(1, b // 16), (b // 3, 1)])
            exigir(margenes(w, -1, semillas, s)[0] == esperado, "antecedente")
    else:
        exigir((num, maximos) == (8, 1700), "recuento parcial")
        exigir(huella.hexdigest() == "4f917adced6a0d79f167355cd46753fe06eb6b2752d60502d0562ddf6ee34f48",
               "máximos parciales")
    print(f"CONTROL_OK dual=26377 saldo=214 listas={num}/36 máximos={maximos} "
          f"reflejos={reflejos} adicionales={adicionales} SHA256={huella.hexdigest()}")


def negativo(datos):
    def rechazar(motivo, prueba):
        try:
            prueba()
        except ValueError as error:
            if str(error) == motivo:
                return
            raise RuntimeError(f"rechazo inesperado {error}") from error
        raise RuntimeError(f"se aceptó una alteración de {motivo}")

    n, q, g, registros = datos["barrera"]
    rechazar("primo", lambda: dual([n, q, g, [[1, 21, [1, 22]]]]))
    rechazar("paso", lambda: dual([n, q, g, [[1, 19, [1, 22]]]]))
    rechazar("duplicado", lambda: dual([n, q, g, [[1, 17, [1, 1]]]]))
    rechazar("omisión", lambda: dual([n, q, g, [[1, 19, list(range(1, 324, 19))]]]))
    rechazar("presupuesto", lambda: dual([n, q, g, [[g + 1, 17, [1, 18]]]]))
    v, p, L = registros[0]
    menos = [[v - 1, p, L]] + registros[1:]
    rechazar("déficit 248", lambda: dual([n, q, g, menos]))
    hasta = datos["hasta"]
    ramas = datos["ramas_3931"]
    rechazar("continuidad", lambda: casos(dict(datos, hasta=hasta[1:])))
    rechazar("extensión", lambda: tramo(3931, 3942, 0, 65536))
    rechazar("salto", lambda: tramo(3931, 3942, 65537, 65536))
    rechazar("falta rama", lambda: casos(dict(datos, ramas_3931=ramas[1:])))
    rechazar("rama repetida", lambda: casos(dict(datos, ramas_3931=ramas + ramas[:1])))
    a, w, delta = ramas[0]
    copia = w.copy()
    copia[(a - 1) % 17] = 1
    mutadas = [[a, copia, delta]] + ramas[1:]
    rechazar("clase fija", lambda: casos(dict(datos, ramas_3931=mutadas)))
    n, a, w, delta = datos["huecos"][0]
    resto = datos["huecos"][1:]
    rechazar("huecos", lambda: casos(dict(datos, huecos=[[n, a, w, 12 * 65536]] + resto)))
    # Se conserva M y el cero en la clase fija, pero falla la desigualdad principal.
    a, w, delta = ramas[2]
    copia = w.copy()
    copia[1965] = 0
    mutadas = ramas[:2] + [[a, copia, delta]] + ramas[3:]
    alterado = dict(datos, ramas_3931=mutadas)
    caso = casos(alterado)[19]
    semillas = dual(datos["barrera"])
    rechazar("margen n=3931 a=2 obtenido=-64829", lambda: contrastar(*caso, semillas))
    print("VIOLATION: 14 rechazos motivados, déficit dual 248 y margen -64829 en 3931")
    return 10


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--completo", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    datos = cargar()
    if args.self_test:
        try:
            return negativo(datos)
        except ValueError as exc:
            raise RuntimeError("rechazo ajeno a la mutación prevista") from exc
    comprobar(datos, args.completo)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        print("VIOLATION:", exc)
        sys.exit(10)
