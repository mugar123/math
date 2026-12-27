"""Revisión independiente B-314. Solo lee las filas de precios del autor."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
import json
import lzma
from math import isqrt, prod
from pathlib import Path
import struct
import sys


DATOS = Path(__file__).resolve().parents[2] / "packets/cuatro_trece/datos.json.xz"
B, R = 2411, 2477


def require(condicion, causa, *detalle):
    if not condicion:
        raise ValueError(causa, *detalle)


def criba(tope):
    prime = bytearray([1]) * (tope + 1)
    for d in range(2, isqrt(tope) + 1):
        if prime[d]:
            for n in range(d * d, tope + 1, d):
                prime[n] = 0
    return tuple(p for p in range(13, tope + 1) if prime[p])


PRIMOS = criba(2503)
F = PRIMOS[:4]
COLA = tuple(p for p in PRIMOS[4:] if p <= R)
S = prod(F)


def cabecera(datos):
    require(type(datos) is list and len(datos) == 5
            and all(type(x) is int for x in datos[:4])
            and datos[:4] == [13, B, R, 23], "intervalo")
    require(F == (13, 17, 19, 23) and S == 96577 and len(COLA) == 358
            and COLA[0] == 29 and COLA[-1] == R, "primos")
    require(PRIMOS[-2:] == (R, 2503) and sum(p > B for p in COLA) == 9, "extremos")
    filas = datos[4]
    require(type(filas) is list and len(filas) == 447, "filas")
    return filas


def origen(fila):
    """Recuperar en cada módulo la progresión de ceros, numerada desde 0."""
    require(type(fila) is list and len(fila) == 3, "formato")
    a, w, c = fila
    require(type(a) is int and 0 <= a < S, "ancla")
    require(type(w) is list and F[-1] <= len(w) <= B, "longitud")
    require(all(type(v) is int and v >= 0 for v in w), "peso")
    require(type(c) is list and len(c) == len(COLA)
            and all(type(v) is int and v >= 0 for v in c), "topes")
    offsets = []
    for f in F:
        ceros = [i for i in range(f) if not any(w[i::f])]
        require(ceros == [(a - 1) % f], "clase inicial", a, f)
        offsets.append(ceros[0])
    return offsets


def maximos(w, directo):
    m = len(w)
    if directo:
        # Incluye columnas vacías. La columna i es la de x = i+1 (mod p).
        for p in COLA:
            yield max(sum(w[i::p]) for i in range(p))
        return
    alto = max(w)
    require(alto * ((m + COLA[0] - 1) // COLA[0]) < 65536, "acarreo")
    datos = struct.pack(f"<{m}H", *w)
    for p in COLA:
        # Solo las primeras d columnas tienen al menos dos términos.
        # Una clase que contiene un sitio de peso alto suma al menos alto.
        d = min(p, m - p)
        if d <= 0:
            yield alto
            continue
        total = sum(int.from_bytes(datos[j:j + 2*d], "little")
                    for j in range(0, 2*m, 2*p))
        columnas = struct.unpack(f"<{d}H", total.to_bytes(2*d, "little"))
        yield max(alto, max(columnas))


def precios(fila, directo):
    a, w, c = fila
    for p, observado, dado in zip(COLA, maximos(w, directo), c, strict=True):
        require(observado == dado, "máximo", a, p, observado, dado)
    margen = sum(w) - sum(c)
    require(margen > 0, "margen", a, margen)
    return margen


def tuplas(filas, base=B):
    """Transportar ceros desde el extremo que recibe al primer sitio."""
    orientaciones = [set(), set()]
    cuentas = Counter()
    centro = {}
    triple = tuple(1239 % f for f in F[:3])
    for fila in filas:
        a, w, c = fila
        m = len(w)
        d = origen(fila)
        for signo, inicios, vistas in (
                (1, range(1, base - m + 2), orientaciones[0]),
                (-1, range(m, base + 1), orientaciones[1])):
            for x in inicios:
                clave = tuple((x + signo*i) % f for f, i in zip(F, d))
                cuentas[clave] += 1
                vistas.add(clave)
                if clave[:3] == triple:
                    require(clave[-1] not in centro, "doble central")
                    centro[clave[-1]] = a

    faltan = [u for u in product(*(range(f) for f in F)) if u not in cuentas]
    require(not faltan, "fases", len(faltan), faltan[:1])
    require(len(cuentas) == S and set(centro) == set(range(23)), "producto")
    require(Counter(cuentas.values()) == {1: 93722, 2: 2855}, "multiplicidades")
    require(all(len(s) == 48315 for s in orientaciones)
            and len(orientaciones[0] & orientaciones[1]) == 53, "orientaciones")
    return centro


def intervalos(filas):
    """Comprobación adicional sobre la recta, sin recorrer fases individuales."""
    tramos = sorted((a, a + B - len(w)) for a, w, c in filas)
    lo, hi = tramos[0]
    for i, j in tramos[1:]:
        require(i <= hi + 1, "discontinuidad", hi, i)
        hi = max(hi, j)
    require((lo, hi) == (1206, 49520) and B + 1 - lo == lo
            and hi - (B + 1 - hi) + 1 >= S, "arcos")


def control(filas, directo):
    centro = tuplas(filas)
    intervalos(filas)
    margenes = []
    razones = {}
    for fila in filas:
        a, w, c = fila
        margen = precios(fila, directo)
        margenes.append(margen)
        t = max(sum(w[i::23]) for i in range(23))
        require(a not in razones and t > 0, "precio del 23", a)
        razones[a] = Fraction(margen, t)

    require(min(razones.values()) == Fraction(1, 28043)
            and min(razones[a] for a in centro.values()) == Fraction(1, 7197)
            and razones[centro[20]] == Fraction(25, 29544), "fracciones")
    longitudes = [len(w) for a, w, c in filas]
    require((min(longitudes), max(longitudes), sum(longitudes)) == (2273, 2358, 1028448),
            "longitudes")
    require((min(margenes), max(margenes), margenes.count(1)) == (1, 75, 72),
            "márgenes")
    require(sum(sum(w) for a, w, c in filas) == 118195747
            and sum(sum(c) for a, w, c in filas) == 118192376, "totales")
    print("CONTROL_OK B-314", "directo" if directo else "ordinario",
          "filas", len(filas), "máximos", len(filas)*len(COLA),
          "fases", S, "mínimo", min(margenes), "central", len(centro))


def adversarios(filas, directo):
    def rechazar(causa, funcion, *argumentos, detalle=None):
        try:
            funcion(*argumentos)
        except ValueError as exc:
            if exc.args[0] == causa and (detalle is None or exc.args[1] == detalle):
                return
            raise RuntimeError(f"rechazo distinto del esperado en {causa}") from exc
        raise RuntimeError(f"se aceptó la alteración de {causa}")

    a, w, c = filas[10]
    require(a == 2067 and w[0] == 8 and precios(filas[10], directo) == 1, "testigo")
    rechazar("intervalo", cabecera, [13, B, R - 1, 23, filas])
    rechazar("topes", origen, [a, w, c[:-1]])
    rechazar("peso", origen, [a, [True] + w[1:], c])
    rechazar("clase inicial", origen, [a + 1, w, c])
    rechazar("máximo", precios, [a, w, [c[0]+1] + c[1:]], directo)
    rechazar("máximo", precios, [a, w, c[:-1] + [c[-1]-1]], directo)
    # Esta rebaja de una unidad conserva todos los máximos. Margen exacto 0.
    cambio = [a, [7] + w[1:], c]
    origen(cambio)
    rechazar("margen", precios, cambio, directo)
    rechazar("fases", tuplas, filas[1:], detalle=107)
    rechazar("fases", tuplas, filas, B - 1, detalle=170)
    print("VIOLATION: nueve alteraciones rechazadas por su causa")
    return 10


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directo", action="store_true", help="sumar cada progresión")
    parser.add_argument("--self-test", action="store_true", help="exigir rechazos concretos")
    args = parser.parse_args()
    filas = cabecera(json.loads(lzma.decompress(DATOS.read_bytes())))
    if args.self_test:
        return adversarios(filas, args.directo)
    control(filas, args.directo)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, OSError, lzma.LZMAError) as err:
        print("VIOLATION:", str(err)[:180])
        sys.exit(10)
