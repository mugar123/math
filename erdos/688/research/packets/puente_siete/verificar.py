#!/usr/bin/env python3
"""B-316. Verifica las coberturas y la triple coincidencia obligatoria."""

from collections import Counter
import json
import lzma
from math import isqrt
from pathlib import Path
from struct import pack, unpack
import sys


DIR = Path(__file__).parent
PRIMOS = [p for p in range(7, 1872)
          if all(p % d for d in range(2, isqrt(p) + 1))]
PREFIJO = [p for p in PRIMOS if p <= 23]
S = 32768


def unico(pares):
    objeto = dict(pares)
    if len(objeto) != len(pares):
        raise ValueError("campo repetido")
    return objeto


def grados(n, primos, residuos):
    d = [0] * n
    for p, r in zip(primos, residuos):
        for x in range(r or p, n + 1, p):
            d[x - 1] += 1
    if 0 in d:
        raise ValueError(f"n={n} sin cubrir x={d.index(0)+1}")
    incidencias = sum((n + p - (r or p)) // p for p, r in zip(primos, residuos))
    if sum(d) != incidencias:
        raise ValueError(f"n={n} cómputo de incidencias")
    # Mayor número de clases iniciales con un sitio común en [1,n].
    sitios = range(residuos[0] or 7, n+1, 7)
    largo = 1
    for p, r in zip(primos[1:], residuos[1:]):
        sitios = [x for x in sitios if x % p == r]
        if not sitios:
            break
        largo += 1
    return incidencias - n, sum(k*(k-1)//2 for k in d), max(d), largo


def coberturas(datos):
    if type(datos) is not list:
        raise ValueError("lista de coberturas")
    extremos = [p for p in PRIMOS if p >= 907]
    if extremos[0] != 907 or extremos[-1] != 1871 or len(datos) != len(extremos) - 1:
        raise ValueError("número de tramos o extremos")
    resultados = {}
    for b, siguiente, obj in zip(extremos, extremos[1:], datos):
        if type(obj) is not dict or set(obj) != {"n", "q", "residuos"}:
            raise ValueError("campos del testigo")
        n, q, rs = obj["n"], obj["q"], obj["residuos"]
        if type(n) is not int or n != siguiente-1 or type(q) is not int or q != 7:
            raise ValueError(f"tramo que empieza en {b}")
        ps = [p for p in PRIMOS if p <= n]
        if ps[-1] != b or type(rs) is not list or len(rs) != len(ps):
            raise ValueError(f"n={n} lista de primos incompleta")
        for p, r in zip(ps, rs):
            if type(r) is not int or not 0 <= r < p:
                raise ValueError(f"n={n} representante para p={p}")
        for t in range(b, siguiente):
            medidas = grados(t, ps, rs)
            limite = 16 if t <= 1488 else 4
            if medidas[2] > limite:
                raise ValueError(f"n={t} grado mayor que {limite}")
            resultados[t] = medidas
    if set(resultados) != set(range(907, 1871)):
        raise ValueError("intervalo incompleto")
    return resultados


def sin_terna(b):
    """Todos los prefijos de seis primos sin triple en [1,b]."""
    ramas = [((), 0, 0)]
    for p in PREFIJO:
        clases = [sum(1 << (x-1) for x in range(a or p, b+1, p)) for a in range(p)]
        ramas = [(rs+(a,), u | m, v | (u & m))
                 for rs, u, v in ramas for a, m in enumerate(clases) if not v & m]
    return {rs for rs, _, _ in ramas}


def tarifa(numero, m, p):
    # Suma por clases sin acarreo (B-309), índices x-1 y base 2^32.
    if p >= m:
        return S
    bits = 32*p
    mascara = (1 << bits) - 1
    while numero > mascara:
        numero = (numero & mascara) + (numero >> bits)
    # Solo los primeros m-p residuos pueden tener al menos dos sitios.
    k = min(p, m-p)
    datos = numero.to_bytes(4*p, "little")[:4*k]
    return max(S, max(unpack(f"<{k}I", datos)))


def ventana(dato):
    if type(dato) is not list or len(dato) != 6:
        raise ValueError("formato de ventana")
    b, r, a, medio, m, hojas = dato
    if not all(type(k) is int for k in dato[:5]) or not (
            907 <= b <= r <= 1000 and 29 <= m <= b and 0 <= a <= 1001 and medio in (0, 1)):
        raise ValueError("parámetros de ventana")
    if type(hojas) is not list or len(hojas) not in (1, 29):
        raise ValueError("ramas del 29 incompletas")
    prefijo = tuple((2*a - 1001*medio)*pow(2, -1, p) % p for p in PREFIJO)
    ultimo = 23 if len(hojas) == 1 else 29
    ps = [p for p in PRIMOS if ultimo < p <= r]
    margenes = []
    for j, w in enumerate(hojas):
        if type(w) is not list or len(w) != m or not all(
                type(x) is int and 0 <= x <= S for x in w):
            raise ValueError("pesos o longitud")
        if any(any(w[(s-1) % p::p]) for p, s in zip(PREFIJO, prefijo)):
            raise ValueError("peso sobre el prefijo")
        if ultimo == 29 and any(w[(j-1) % 29::29]):
            raise ValueError("peso sobre la rama del 29")
        if sum(w) >= 1 << 32:
            raise ValueError("riesgo de acarreo")
        numero = int.from_bytes(pack(f"<{m}I", *w), "little")
        coste = sum(tarifa(numero, m, p) for p in ps)
        margen = sum(w) - coste
        if margen <= 0:
            raise ValueError(f"margen no positivo b={b} a={a} rama={j}")
        margenes.append(margen)
    cubiertos = set()
    for h in range(b-m+1):
        cubiertos.add(tuple((h+s) % p for p, s in zip(PREFIJO, prefijo)))
        cubiertos.add(tuple((h+m+1-s) % p for p, s in zip(PREFIJO, prefijo)))
    return (b, r), cubiertos, margenes


def ternas(datos):
    if type(datos) is not list:
        raise ValueError("lista de ventanas")
    bloques = {}
    for dato in datos:
        bloque, cubiertos, margenes = ventana(dato)
        fases, valores = bloques.setdefault(bloque, (set(), []))
        fases.update(cubiertos)
        valores.extend(margenes)
    vistos = set()
    tabla = {}
    for (b, r), (fases, valores) in bloques.items():
        prefijos = sin_terna(b)
        if not prefijos <= fases:
            raise ValueError(f"prefijo sin resolver en {b}")
        tabla[b] = len(prefijos), len(valores), min(valores)
        vistos.update(range(b, r+1))
    if vistos != set(range(907, 1001)) or PREFIJO != [7, 11, 13, 17, 19, 23]:
        raise ValueError("intervalo o prefijo de la prueba de ternas")
    return tabla


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise ValueError("opción desconocida")
    datos = json.loads((DIR / "testigos.json").read_bytes(), object_pairs_hook=unico)
    if sys.argv[1:]:
        rs = datos[0]["residuos"]
        rs[0] = (rs[0]+1) % 7
    resultados = coberturas(datos)
    pesos = json.loads(lzma.decompress((DIR / "pesos.json.xz").read_bytes()))
    tabla = ternas(pesos)
    esperada = {907: (282, 145, 8), 937: (192, 89, 5), 953: (144, 88, 22),
                971: (90, 88, 35), 983: (54, 59, 6), 991: (30, 30, 76),
                997: (12, 30, 163)}
    if tabla != esperada or len(pesos) != 25:
        raise ValueError("tabla de ventanas")
    medidas = {
        907: (169, 293, 16, 16), 910: (170, 294, 16, 16),
        997: (195, 331, 16, 16), 1000: (199, 338, 16, 16),
        1001: (199, 338, 16, 16), 1290: (300, 461, 16, 15),
        1488: (384, 564, 16, 16), 1489: (375, 526, 4, 3),
        1870: (526, 751, 4, 3),
    }
    if Counter(f[3] for f in resultados.values()) != {3: 340, 4: 68, 15: 112, 16: 444}:
        raise ValueError("perfil de alineación")
    if Counter(f[2] for f in resultados.values()) != {4: 382, 6: 4, 11: 2, 16: 576}:
        raise ValueError("perfil de grados")
    if any(resultados[n] != fila for n, fila in medidas.items()):
        raise ValueError("tabla de grados")
    print("CONTROL_OK", len(datos), "testigos", len(resultados), "tamaños",
          sum(resultados), "sitios", len(pesos), "ventanas",
          sum(t[1] for t in tabla.values()), "hojas", "L>=7", "907..1870")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, IndexError, OSError, lzma.LZMAError) as error:
        print("VIOLATION:", error)
        sys.exit(10)
