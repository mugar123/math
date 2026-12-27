"""Revisión de B-306 por lectura_siete306. Solo biblioteca estándar y enteros."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import gcd, prod
from pathlib import Path
import sys


PAQUETE = Path(__file__).resolve().parents[2] / "packets" / "testigos_siete"
HUELLAS = {
    "informe.md": "1e56b05f8e5fcb01e8c52c48b8a42e0351e3f7b28863422bc5503413392ce46b",
    "testigos.json": "662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4",
    "verificar.py": "81f991359488df6c2fadbf3f78f5136fda948530fdbb9092730685686a4bc759",
    "buscar.cpp": "22438e6e7d6d6f89a373f4b22ee30e61e02e91d97ee501be6cade5517c71005c",
}


def exigir(condicion, causa):
    if not condicion:
        raise ValueError(causa)


def objeto(pares):
    fila = dict(pares)
    exigir(len(fila) == len(pares), "clave repetida")
    return fila


def cargar():
    datos = {}
    for nombre, huella in HUELLAS.items():
        bruto = (PAQUETE / nombre).read_bytes()
        exigir(sha256(bruto).hexdigest() == huella, f"versión de {nombre}")
        datos[nombre] = bruto
    tablas = [tuple(map(int, linea.strip("|").split("|")))
              for linea in datos["informe.md"].decode().splitlines()
              if linea.startswith("| ") and linea[2].isdigit()]
    exigir(len(tablas) == 8, "filas del informe")
    return json.loads(datos["testigos.json"], object_pairs_hook=objeto), tablas


def criba(tope):
    candidatos = set(range(2, tope + 1))
    for p in range(2, tope + 1):
        if p in candidatos:
            candidatos.difference_update(range(p * p, tope + 1, p))
    return sorted(candidatos)


PRIMOS = criba(907)
OBJETIVO = {733, *range(739, 907)}


def modulos(n):
    return [p for p in PRIMOS if 7 <= p <= n]


def clases(fila):
    exigir(type(fila) is dict and fila.keys() == {"n", "q", "residuos"}, "campos")
    n, q, rs = fila["n"], fila["q"], fila["residuos"]
    exigir(type(n) is int and n in OBJETIVO, "tamaño")
    exigir(type(q) is int and q == 7, "corte")
    ps = modulos(n)
    exigir(type(rs) is list and len(rs) == len(ps), "número de clases")
    exigir(all(type(r) is int and 0 <= r < p for p, r in zip(ps, rs)), "residuo")
    return ps, rs


def desplazamiento(ps, rs):
    # A es el origen del bloque A+1,...,A+n en el criterio de Jacobsthal.
    producto = prod(ps)
    origen = 0
    for p, r in zip(ps, rs):
        cofactor = producto // p
        origen -= r * cofactor * pow(cofactor, -1, p)
    origen %= producto
    exigir(all((origen + r) % p == 0 for p, r in zip(ps, rs)), "origen CRT")
    return producto, origen


def perfil(n, ps, rs):
    # Un bit por entero, con el bit cero reservado para x=1.
    mascaras = []
    grados = Counter()
    union = 0
    for p, r in zip(ps, rs):
        sitios = range(1 + (r - 1) % p, n + 1, p)
        grados.update(sitios)
        mascara = sum(1 << (x - 1) for x in sitios)
        mascaras.append(mascara)
        union |= mascara
    huecos = n - union.bit_count()
    if huecos:
        primero = next(x for x in range(1, n + 1) if not grados[x])
        raise ValueError(f"n={n} sin cubrir x={primero}")
    if n == 733:
        exigir(Counter(grados.values()) == {1: 654, 2: 73, 3: 5, 24: 1}
               and grados[353] == 24 and sum(grados.values()) == 839, "perfil de 733")
        exigir(all(353 % p == r for p, r in zip(ps, rs) if p <= 89), "prefijo de 733")
    exceso = sum(m.bit_count() for m in mascaras) - union.bit_count()
    cruces = sum((x & y).bit_count() for x, y in combinations(mascaras, 2))
    exigir(2 * cruces == sum(d * (d - 1) for d in grados.values()), "pares")
    return n, len(ps), huecos, exceso, cruces, max(grados.values())


def comprobar_bloque(n, producto, origen):
    exigir(producto == prod(modulos(n)), "producto")
    for x in range(1, n + 1):
        if gcd(origen + x, producto) == 1:
            raise ValueError(f"coprimo en n={n}, x={x}")


def coberturas(filas, tabla):
    exigir(type(filas) is list and len(filas) == 37, "lista")
    perfiles, origenes = {}, {}
    total = 0
    anterior = 907
    for fila in filas:
        ps, rs = clases(fila)
        n = fila["n"]
        exigir(n < anterior, "orden")
        anterior = n
        perfiles[n] = perfil(n, ps, rs)
        total += len(ps)
        par = desplazamiento(ps, rs)
        for t in range(ps[-1], n + 1):
            exigir(ps == modulos(t), "cambio de primo")
            # En caso de duplicidad queda el testigo de menor longitud.
            origenes[t] = par
    exigir(origenes.keys() == OBJETIVO and len(origenes) == 169, "intervalos")
    exigir([perfiles.get(f[0]) for f in tabla] == tabla, "tabla de grados")
    exigir((sum(perfiles), total, sum(origenes)) == (29949, 5106, 138913), "totales")
    for n, (producto, origen) in origenes.items():
        comprobar_bloque(n, producto, origen)


def extremos(pesos, h, k, m):
    # El índice 0 tiene peso cero y no pertenece al intervalo.
    b = len(pesos) - 1
    s, t = h % m, k % m
    base = (h * k - s * t) // m
    teoricos = base + max(0, s + t - m), base + min(s, t)
    if m > b:
        # Cada entero es su propio representante. Quedan clases vacías.
        reales = 0, max(pesos)
        r = (s + t) % m
        testigos = (pesos[r] if r <= b else 0), pesos[t]
    else:
        sumas = [0] * m
        for x, w in enumerate(pesos):
            sumas[x % m] += w
        reales = min(sumas), max(sumas)
        testigos = sumas[(s + t) % m], sumas[t]
    exigir(teoricos == reales == testigos, f"extremos en b={b}, m={m}")
    return reales


def precio(b):
    h = b // 3
    k = b + 1 - h
    w = [0] + list(range(1, h)) + [h] * (k - h + 1) + list(range(h - 1, 0, -1))
    exigir(len(w) == b + 1 and sum(w) == h * k, "trapecio")
    exigir(all(w[x] == min(x, b + 1 - x, h) for x in range(b + 1)), "pesos")
    return h, k, w


def huecos(margen, h, minimo):
    exigir(margen > (minimo - 1) * h, f"no se fuerzan {minimo} huecos")
    return (margen + h - 1) // h


def tres_clases(w, cola):
    # Anexo independiente. Todos los residuos simultáneos de 11, 13 y 17.
    margenes = []
    for c in range(11 * 13 * 17):
        libres = w.copy()
        for p in (11, 13, 17):
            libres[c % p::p] = [0] * len(libres[c % p::p])
        coste = cola
        for p in (19, 23, 29, 31):
            coste += max(sum(libres[r::p]) for r in range(p))
        margenes.append(sum(libres) - coste)
    return min(margenes)


def exclusiones(tabla):
    inicios = [b for b in PRIMOS if 11 <= b <= 906]
    exigir(len(inicios) == 150 and PRIMOS[-2:] == [887, 907], "inicios")
    filas, cotas, anexo, holguras = {}, {}, {}, {}
    for b in inicios:
        h, k, w = precio(b)
        ps = [p for p in inicios if p <= b]
        maximos = {p: extremos(w, h, k, p)[1] for p in ps}
        minimos = {p: extremos(w, h, k, 11 * p)[0] for p in ps if p > 11}
        t, c, descuento = sum(w), sum(maximos.values()), sum(minimos.values())
        margen = t - c + descuento
        filas[b] = b, h, t, c, descuento, margen
        cotas[b] = huecos(margen, h, 4)

        # Refuerzo separado del cálculo y la conclusión del autor.
        if b <= 13:
            anexo[b] = b - sum((b + p - 1) // p for p in ps)
        elif b <= 881:
            extra = sum(max(0, extremos(w, h, k, 13 * p)[0] - h)
                        for p in ps if p > 13 and 13 * p <= b)
            anexo[b] = huecos(margen + extra, h, 10)
            holguras[b] = margen + extra - 9 * h
        else:
            cola = sum(maximos[p] - minimos[p] for p in ps if p > 31)
            exigir(cola == {883: 109365, 887: 110517}[b], "coste de la cola")
            minimo = tres_clases(w, cola)
            exigir(minimo == {883: 2874, 887: 2694}[b], "tres clases")
            anexo[b] = huecos(minimo, h, 10)

    exigir([filas.get(f[0]) for f in tabla] == tabla, "tabla de pesos")
    exigir(min(f[-1] - 3 * f[1] for f in filas.values()) == 15, "holgura global")
    exigir(min(f[-1] for b, f in filas.items() if b >= 733) == 945, "margen final")
    exigir(cotas[733] == 16 and [b for b in inicios if cotas[b] == 4] == [883, 887],
           "redondeo")
    for n in range(11, 907):
        b = max(p for p in PRIMOS if p <= n)
        exigir(cotas[b] >= 4 and anexo[b] >= 10, "huecos por restricción")
    exigir(min(holguras.values()) == holguras[19] == 2, "holgura del anexo")
    exigir(anexo[733] == 18 and anexo[739] == 18, "anexo")


def fallos(filas):
    # Las alteraciones se hacen tras leer los datos y comprobar su versión.
    ultimo = filas[-1]
    rs = ultimo["residuos"]
    movidos = rs[:-1] + [(rs[-1] + 1) % 733]
    acortados = [dict(f, n=749) if f["n"] == 750 else f for f in filas]
    negativos = [
        ("clave repetida", lambda: objeto([("n", 733), ("n", 733)])),
        ("número de clases", lambda: clases(dict(ultimo, residuos=rs[:-1]))),
        ("corte", lambda: clases(dict(ultimo, q=11))),
        ("residuo", lambda: clases(dict(ultimo, residuos=[7] + rs[1:]))),
        ("residuo", lambda: clases(dict(ultimo, residuos=[True] + rs[1:]))),
        ("no se fuerzan 4 huecos", lambda: huecos(3 * 295, 295, 4)),
        ("no se fuerzan 4 huecos", lambda: huecos(174935 - 181036, 295, 4)),
        ("extremos en b=11, m=11", lambda: extremos([0] + [1] * 11, 3, 9, 11)),
        ("intervalos", lambda: coberturas(acortados, [])),
        ("n=733 sin cubrir x=461", lambda: perfil(733, modulos(733), movidos)),
        ("coprimo en n=733, x=461",
         lambda: comprobar_bloque(733, *desplazamiento(modulos(733), movidos))),
        ("n=886 sin cubrir x=872",
         lambda: perfil(886, modulos(886), filas[1]["residuos"][:-1])),
    ]
    for motivo, prueba in negativos:
        try:
            prueba()
        except ValueError as error:
            if str(error) != motivo:
                raise RuntimeError(f"se esperaba {motivo}") from error
        else:
            raise RuntimeError(f"se aceptó la alteración de {motivo}")
    raise ValueError(f"{len(negativos)} alteraciones rechazadas por la causa prevista")


def main():
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    filas, tablas = cargar()
    if sys.argv[1:]:
        fallos(filas)
    coberturas(filas, tablas[:5])
    exclusiones(tablas[5:])
    exigir(733**29496 < 7**100000 < 733**29497, "exponente de 733")
    print("CONTROL_OK B-306 37 testigos 169 tamaños 138913 sitios 150 inicios"
          " L=7 H11>=4 anexo H11>=10")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, IndexError) as error:
        print("VIOLATION:", error)
        sys.exit(10)
