"""Revisión independiente de B-313. --completo recalcula las progresiones sin empaquetar."""
from functools import cache
from hashlib import sha256
from itertools import product, zip_longest
import json
import lzma
from math import gcd, isqrt, prod
from pathlib import Path
import sys


PAQUETES = Path(__file__).resolve().parents[2] / "packets"
TRAMOS = {11: (953, 1290), 13: (1789, 2410)}
CENTROS = {11: (1321, 17, 661), 13: (2477, 19, 1239)}


def exigir(condicion, causa, *datos):
    if not condicion:
        raise ValueError(causa, *datos)


def naturales(xs):
    return all(type(x) is int and x >= 0 for x in xs)


def cargar(ruta, huella):
    bruto = (PAQUETES / ruta).read_bytes()
    exigir(sha256(bruto).hexdigest() == huella, "huella", ruta)
    return json.loads(lzma.decompress(bruto) if ruta.endswith(".xz") else bruto)


def criba(tope):
    candidatos = set(range(2, tope + 1))
    for p in range(2, isqrt(tope) + 1):
        if p in candidatos:
            candidatos.difference_update(range(p*p, tope + 1, p))
    return sorted(candidatos)


PRIMOS = criba(2477)


def entre(q, n):
    exigir(2 <= q <= n <= PRIMOS[-1], "intervalo de primos")
    return [p for p in PRIMOS if q <= p <= n]


def extremo(w, paso, funcion, completo):
    # Índices 0,...,b-1. Dos intervalos de residuos según la longitud de la progresión.
    s = len(w) % paso
    if funcion is max:
        candidatos = [(paso + s - 1) // 2]
        if s:
            candidatos.append((s - 1) // 2)
    else:
        candidatos = [0, s]
    valor = funcion(sum(w[i::paso]) for i in candidatos)
    if completo and paso <= len(w):
        exigir(valor == funcion(sum(w[i::paso]) for i in range(paso)), "extremo", paso)
    return valor


def margen_inicial(q, b, completo):
    h = b // 3
    w = [min(x, b + 1 - x, h) for x in range(1, b + 1)]
    ps = entre(q, b)
    exigir((ps[0], ps[-1]) == (q, b) and sum(w) == h*(b+1-h), "inicio")
    coste = sum(extremo(w, p, max, completo) for p in ps)
    descuento = sum(extremo(w, q*p, min, completo) for p in ps[1:])
    margen = sum(w) - coste + descuento
    exigir(margen > 0, "descuento", q, b, margen)
    return margen


def inicios(q, completo):
    primero, _ = TRAMOS[q]
    ps = entre(q, primero - 1)
    margenes = [margen_inicial(q, b, completo) for b in ps]
    esperado = {11: (157, 24, 947, 64), 13: (272, 36, 1787, 509)}
    exigir((len(ps), min(margenes), ps[-1], margenes[-1]) == esperado[q], "inicios", q)
    return len(ps)


@cache
def digitos(p, e):
    salto = e*p
    mascara = (1 << salto) - 1
    unos = mascara // ((1 << e) - 1)
    return salto, mascara, unos, unos << (e - 1)


def precios(w, libres, cotas, completo):
    """Suma por columnas en dos etapas y comprueba la igualdad de cada máximo."""
    exigir(len(cotas) == len(libres) and naturales(cotas), "lista de máximos")
    m = len(w)
    limite = max(w) * (1 + (m - 1) // libres[0])
    octetos = limite.bit_length() // 8 + 1
    e = 8*octetos
    H = 1 << (e - 1)
    exigir(limite < H and max(cotas) < H, "tamaño de cifra")
    z = int.from_bytes(b"".join(x.to_bytes(octetos, "little") for x in w), "little")
    for p, c in zip(libres, cotas):
        paso, mascara, unos, altos = digitos(p, e)
        n = 1 + (m - 1) // p
        # Primero sumar bloques de k filas de longitud p, luego sus k filas.
        k = n if n <= 5 else isqrt(n - 1) + 1
        tabla = z
        if k < n:
            largo = k*paso
            for j in range(largo, m*e, largo):
                tabla += z >> j
            tabla &= (1 << largo) - 1
        columnas = tabla
        for j in range(paso, k*paso, paso):
            columnas += tabla >> j
        # Cifras H + suma - c. Alguna llega a H y ninguna a H+1.
        prueba = (columnas & mascara) + (H - c)*unos
        exigir(prueba & altos and not (prueba - unos) & altos, "máximo", p, c)
        if completo:
            filas = (w[i:i+p] for i in range(0, m, p))
            clases = zip_longest(*filas, fillvalue=0)
            exigir(max(map(sum, clases)) == c, "progresiones", p, c)
    margen = sum(w) - sum(cotas)
    exigir(margen > 0, "desigualdad", margen)
    return margen


def ventana(fila, b, prefijo, libres, completo):
    a, w, cotas = fila
    modulo = prod(prefijo)
    exigir(type(a) is int and 0 <= a < modulo, "ancla")
    exigir(prefijo[-1] <= len(w) <= b, "longitud")
    exigir(naturales(w), "peso")
    exigir(all(not v or gcd(i-a, modulo) == 1 for i, v in enumerate(w, 1)), "prefijo")
    return precios(w, libres, cotas, completo)


def empalmes(bloques):
    tamanos = {q: [] for q in TRAMOS}
    for q, b, r, k, _ in bloques:
        exigir(naturales([q, b, r, k]) and q in TRAMOS and q <= k <= b <= r <= TRAMOS[q][1],
               "cabecera")
        tamanos[q].extend(range(b, r + 1))
    for q, (b, r) in TRAMOS.items():
        exigir(sorted(tamanos[q]) == list(range(b, r + 1)), "empalme", q)


def bloque(datos, completo):
    q, b, r, k, filas = datos
    prefijo = entre(q, k)
    libres = entre(k + 1, r)
    exigir(2 <= len(prefijo) <= 3 and k == prefijo[-1] and libres, "primo final")
    directas = set()
    unos = 0
    for fila in filas:
        unos += ventana(fila, b, prefijo, libres, completo) == 1
        a, w, _ = fila
        for t in range(b + 1 - len(w)):
            directas.add(tuple((a + t) % p for p in prefijo))
    # Reflejar todo [1,b] y comprobar la vuelta de las tuplas que faltaban.
    universo = set(product(*(range(p) for p in prefijo)))
    faltan = universo - directas
    for restos in faltan:
        vuelta = tuple((b + 1 - j) % p for j, p in zip(restos, prefijo))
        exigir(vuelta in directas, "tupla sin ventana", b, restos)
    return (len(filas), len(filas)*len(libres), len(universo), len(faltan), unos)


def mezcla(datos):
    q, n, k, centro, d, terminos = datos
    exigir(naturales(datos[:5]) and q in CENTROS and CENTROS[q] == (n, k, centro)
           and d == 10000 and 2*centro == n+1, "centro")
    prefijo, libres = entre(q, k), entre(k+1, n)
    exigir(len(prefijo) == 3, "tres primos")
    matriz = {p: [0]*p for p in libres}
    for p, a, f in terminos:
        exigir(naturales([p, a, f]) and p in matriz and a < p and f > 0, "ficha")
        matriz[p][a] += f
    resto = {p: d - sum(fila) for p, fila in matriz.items()}
    exigir(min(resto.values()) >= 0, "presupuesto")
    modulo = prod(prefijo)
    u = [x for x in range(1, n+1) if gcd(x-centro, modulo) == 1]
    credito = [sum(matriz[p][x % p] for p in libres) for x in u]
    deficit = sum(max(0, d - v) for v in credito)
    reserva = sum(resto.values())
    exigir(reserva >= deficit, "déficit")
    objetivo = d + (reserva - deficit) // len(u)

    # Asignar solo con los créditos iniciales. Cada entrega adicional cuesta
    # una ficha y puede beneficiar también otros sitios de la misma clase.
    primos_disponibles = iter(libres)
    p = next(primos_disponibles)
    for x, v in zip(u, credito):
        falta = objetivo - v
        while falta > 0:
            if not resto[p]:
                p = next(primos_disponibles)
            cantidad = min(falta, resto[p])
            matriz[p][x % p] += cantidad
            resto[p] -= cantidad
            falta -= cantidad
    for p in libres:
        matriz[p][0] += resto[p]
        exigir(sum(matriz[p]) == d, "normalización", p)
    carga = [sum(matriz[p][x % p] for p in libres) for x in u]
    exigir(min(carga) >= objetivo, "carga final")
    return len(u), len(libres), len(terminos), deficit, reserva, min(carga)


def ejemplo(registro):
    exigir((registro["q"], registro["n"]) == (11, 1879), "ejemplo")
    ps, clases = entre(11, 1879), registro["residuos"]
    exigir(len(ps) == len(clases) == 285 and naturales(clases)
           and all(c < p for c, p in zip(clases, ps)), "clases")
    grados = [sum(x % p == c for p, c in zip(ps, clases)) for x in range(1, 1880)]
    exigir(min(grados) >= 1, "hueco en 1879")
    exigir((sum(grados), max(grados)) == (2142, 47), "perfil en 1879")


def falsacion(bloques, mezclas, lista):
    casos = []

    def rechazar(motivo, prueba, *argumentos):
        try:
            prueba(*argumentos)
        except ValueError as error:
            if error.args[0] == motivo:
                casos.append(motivo)
                return
            raise RuntimeError((motivo, error.args)) from error
        raise RuntimeError(("se aceptó la alteración", motivo))

    for q, (b, _) in TRAMOS.items():
        rechazar("descuento", margen_inicial, q, b, False)
    rechazar("empalme", empalmes, bloques[1:])
    rechazar("empalme", empalmes, bloques + [bloques[0]])
    q, b, r, k, filas = bloques[0]
    rechazar("tupla sin ventana", bloque, [q, b, r, k, filas[1:]], False)
    rechazar("primo final", bloque, [q, b, r, k+1, filas], False)
    a, w, cotas = filas[0]
    datos = (b, entre(q, k), entre(k+1, r), False)
    rechazar("longitud", ventana, (a, w + [0]*(b+1-len(w)), cotas), *datos)
    for v in (-1, True):
        rechazar("peso", ventana, (a, [v] + w[1:], cotas), *datos)
    modificado = w.copy()
    modificado[a-1] = 1
    rechazar("prefijo", ventana, (a, modificado, cotas), *datos)
    rechazar("lista de máximos", ventana, (a, w, cotas[:-1]), *datos)
    for i in (0, -1):
        for cambio in (1, -1):
            falsas = cotas.copy()
            falsas[i] += cambio
            rechazar("máximo", ventana, (a, w, falsas), *datos)
    # Margen 1. Rebajar un peso en una posición no maximal conserva cada máximo.
    fila = next(t for t in bloques[2][-1] if t[0] == 871)
    a, w, cotas = fila
    datos = (1063, [11, 13, 17], entre(19, 1116), True)
    exigir(ventana(fila, *datos) == 1, "caso de borde")
    w = w.copy()
    w[5] -= 1
    rechazar("desigualdad", ventana, (a, w, cotas), *datos)
    for q, n, k, c, d, terminos in mezclas:
        cabecera = [q, n, k, c, d]
        p = terminos[0][0]
        rechazar("centro", mezcla, [q, n, k, c-1, d, terminos])
        rechazar("ficha", mezcla, cabecera + [[[p, p, 1]]])
        rechazar("presupuesto", mezcla, cabecera + [[[p, 0, d], [p, 1, 1]]])
        rechazar("déficit", mezcla, cabecera + [[]])
    clases = lista["residuos"]
    rechazar("hueco en 1879", ejemplo, dict(lista, residuos=clases[:-1] + [0]))
    print("VIOLATION:", len(casos), "alteraciones rechazadas por su causa")
    return 10


def main():
    bloques, mezclas = cargar("once_trece/datos.json.xz",
        "5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb")
    ejemplos = cargar("mascara_primos/ejemplos.json",
        "0ad28fb38d8b2825445224235384aa98f3d9c9938c714619d6ca5063d14eb726")
    lista, = [e for e in ejemplos if e["n"] == 1879]
    if sys.argv[1:] == ["--self-test"]:
        return falsacion(bloques, mezclas, lista)
    exigir(sys.argv[1:] in ([], ["--completo"]), "argumentos")
    completo = "--completo" in sys.argv
    empalmes(bloques)
    esperado = {11: (9, 416, 82212, 17303, 8526, 56),
                13: (13, 782, 264800, 42653, 20740, 95)}
    for q in TRAMOS:
        cantidad = inicios(q, completo)
        filas = [bloque(t, completo) for t in bloques if t[0] == q]
        total = (len(filas), *map(sum, zip(*filas)))
        exigir(total == esperado[q], "totales", q, total)
        print("CORTE", q, cantidad, *total, flush=True)
    exigir([fila[0] for fila in mezclas] == [11, 13], "mezclas")
    for datos, esperado in zip(mezclas, [(1042, 209, 1172, 480434, 499810, 10018),
                                         (2038, 359, 2286, 852074, 870224, 10008)]):
        perfil = mezcla(datos)
        exigir(perfil == esperado, "mezcla", perfil)
        print("MEZCLA", datos[1], *perfil)
    ejemplo(lista)
    print("CONTROL_OK B-313 11..1290 13..2410 1879", "completo" if completo else "ordinario")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, lzma.LZMAError, StopIteration) as error:
        print("VIOLATION:", str(error)[:200])
        sys.exit(10)
