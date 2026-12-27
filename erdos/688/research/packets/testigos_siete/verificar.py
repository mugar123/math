#!/usr/bin/env python3
"""B-306. Comprueba testigos con el corte inclusivo 7, sin ejecutar el buscador."""

import json
from math import isqrt
from pathlib import Path
import sys


class Fallo(ValueError):
    """El documento o una de las coberturas incumple una condición."""


def campos(pares):
    objeto = dict(pares)
    if len(objeto) != len(pares):
        raise Fallo("clave repetida")
    return objeto


def primos(n):
    return [p for p in range(7, n + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def verificar_uno(testigo):
    if type(testigo) is not dict or set(testigo) != {"n", "q", "residuos"}:
        raise Fallo("campos incorrectos")
    n, q, residuos = (testigo[k] for k in ("n", "q", "residuos"))
    if type(n) is not int or not 7 <= n <= 906 or type(q) is not int or q != 7:
        raise Fallo("tamaño o corte incorrecto")
    ps = primos(n)
    if type(residuos) is not list or len(residuos) != len(ps):
        raise Fallo(f"n={n} requiere {len(ps)} clases")
    for p, r in zip(ps, residuos):
        if type(r) is not int or not 0 <= r < p:
            raise Fallo(f"n={n} representante incorrecto para p={p}")
    grados = [sum(x % p == r for p, r in zip(ps, residuos))
              for x in range(1, n + 1)]
    if 0 in grados:
        raise Fallo(f"n={n} no cubre x={grados.index(0) + 1}")
    if n == 733:
        perfil = {d: grados.count(d) for d in set(grados)}
        if perfil != {1: 654, 2: 73, 3: 5, 24: 1} or grados[352] != 24:
            raise Fallo("n=733 el perfil difiere del informe")
    exceso = sum(d - 1 for d in grados)
    cruces = sum(d * (d - 1) // 2 for d in grados)
    incidencias = sum(len(range(r or p, n + 1, p)) for p, r in zip(ps, residuos))
    if incidencias != n + exceso:
        raise Fallo(f"n={n} recuentos incompatibles")
    return ps[-1], (len(ps), exceso, cruces, max(grados))


def extremos(h, k, m):
    """Extremos de A_m por convolución de intervalos de longitudes h y k."""
    a, s = divmod(h, m)
    b, t = divmod(k, m)
    base = m * a * b + a * t + b * s
    return base + max(0, s + t - m), base + min(s, t)


def descartar_once(n):
    """Margen entero para el corte inclusivo 11 en un inicio de tramo."""
    h = n // 3
    pesos = [min(x, n + 1 - x, h) for x in range(1, n + 1)]
    total = sum(pesos)
    if total != h * (n + 1 - h):
        raise Fallo(f"n={n} peso total incorrecto")
    modulos = [p for p in primos(n) if p >= 11]
    capacidad = 0
    perdida = 0
    # El índice r representa aquí la clase (r+1) mod p.
    for p in modulos:
        capacidad += max(sum(pesos[r::p]) for r in range(p))
        if p > 11 and 11 * p <= n:
            m = 11 * p
            perdida += min(sum(pesos[r::m]) for r in range(m))
    # Contraste algebraico, incluyendo los módulos 11p mayores que n.
    k = n + 1 - h
    if capacidad != sum(extremos(h, k, p)[1] for p in modulos):
        raise Fallo(f"n={n} máximos incompatibles")
    if perdida != sum(extremos(h, k, 11 * p)[0] for p in modulos if p > 11):
        raise Fallo(f"n={n} mínimos incompatibles")
    margen = total - capacidad + perdida
    if margen <= 3 * h:
        raise Fallo(f"n={n} margen insuficiente para forzar cuatro huecos")
    return margen


def verificar(lista, alterar):
    if type(lista) is not list or not lista:
        raise Fallo("se esperaba una lista no vacía")
    if alterar:
        # Cambiar una sola clase y mantener tanto su módulo como su rango.
        residuos = lista[-1]["residuos"]
        residuos[0] = (residuos[0] + 1) % 7
    certificados = set()
    datos = {}
    anterior = 907
    for testigo in lista:
        ultimo, medidas = verificar_uno(testigo)
        n = testigo["n"]
        if n >= anterior:
            raise Fallo("se requiere orden estrictamente decreciente")
        anterior = n
        datos[n] = medidas
        # Entre el último primo y n no cambia la familia de módulos.
        certificados.update(range(ultimo, n + 1))
    objetivo = {733} | set(range(739, 907))
    if certificados != objetivo:
        raise Fallo(f"tamaños discrepantes {sorted(objetivo ^ certificados)}")
    directos = {733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 829, 883, 887, 906}
    if len(datos) != 37 or not directos <= datos.keys():
        raise Fallo("falta un testigo directo")
    tabla = {
        733: (127, 106, 364, 24),
        739: (128, 109, 413, 26),
        742: (128, 110, 420, 26),
        887: (151, 152, 457, 26),
        906: (151, 167, 586, 30),
    }
    if any(datos.get(n) != fila for n, fila in tabla.items()):
        raise Fallo("la tabla de incidencias difiere del informe")
    if primos(907)[-2:] != [887, 907]:
        raise Fallo("extremo del último tramo")
    margenes = {p: descartar_once(p) for p in primos(906) if p >= 11}
    if not margenes or min(v for p, v in margenes.items() if p >= 733) != 945:
        raise Fallo("margen mínimo incorrecto en 733..906")
    if (margenes[733], margenes[739], margenes[887]) != (3695, 3607, 945):
        raise Fallo("márgenes de los tres controles")
    if 7**12500 <= 733**3687:
        raise Fallo("fallo en la cota estricta 0,29496")
    print(f"CONTROL_OK L=7 {len(datos)} testigos {len(certificados)} tamaños "
          f"n=733,739..906 (primos,W,cruces,grado máximo) "
          f"733={datos[733]} 739={datos[739]} 887={datos[887]} "
          f"corte 11 excluido en {len(margenes)} inicios de tramo")


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise Fallo("se admite solo --self-test")
    ruta = Path(__file__).with_name("testigos.json")
    lista = json.loads(ruta.read_text(encoding="utf-8"), object_pairs_hook=campos)
    verificar(lista, bool(sys.argv[1:]))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
        print("VIOLATION:", error)
        sys.exit(10)
