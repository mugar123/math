"""B-309. Comprobación por tuplas y sumas enteras, sin importar los verificadores."""
import hashlib
import json
import lzma
import sys
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
from struct import pack, unpack


PAQUETES = Path(__file__).resolve().parents[2] / "packets"
HUELLAS = {
    "ramas_cortas/informe.md": "0c7674bca0a32374696265269f576f999d6dee7687ba8e96037058bddc755c55",
    "ramas_cortas/datos.json.xz": "21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33",
    "tabla_fija/informe.md": "1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c",
    "tabla_fija/coberturas.json": "0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742",
    "tabla_fija/barrera.json": "f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a",
    "tabla_fija/exclusiones.json": "3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66",
}
# Por bloque, cada fila contiene primo nuevo, extensiones, hojas y supervivientes.
TABLA = {
    (599, 600): [(13, 1001, 116, 13), (17, 221, 24, 0)],
    (601, 606): [(13, 1001, 125, 125), (17, 2125, 124, 0)],
    (607, 612): [(13, 1001, 130, 173), (17, 2941, 160, 0)],
    (613, 616): [(13, 1001, 128, 237), (17, 4029, 233, 15), (19, 285, 23, 0)],
    (617, 618): [(13, 1001, 115, 373), (17, 6341, 377, 73), (19, 1387, 82, 0)],
    (619, 630): [(13, 1001, 115, 601), (17, 10217, 722, 135),
                 (19, 2565, 161, 4), (23, 92, 25, 0)],
}
CENTRALES = (291, 293, 296, 297, 298, 299, 300, 301, 302, 303, 304, 307, 309)


def exigir(condicion, causa, *detalle):
    if not condicion:
        raise ValueError(causa, *detalle)


def cargar():
    datos = {}
    for ruta, firma in HUELLAS.items():
        bruto = (PAQUETES / ruta).read_bytes()
        exigir(hashlib.sha256(bruto).hexdigest() == firma, "huella", ruta)
        if ruta.endswith(".json"):
            datos[Path(ruta).stem] = json.loads(bruto)
        if ruta.endswith(".xz"):
            datos["arbol"] = json.loads(lzma.decompress(bruto))
    return datos


def criba(limite):
    numeros = set(range(2, limite + 1))
    for p in range(2, limite + 1):
        if p in numeros:
            numeros.difference_update(range(p*p, limite + 1, p))
    return sorted(numeros)


PRIMOS = criba(682)


def entre(a, b):
    return [p for p in PRIMOS if a <= p <= b]


def enteros(*valores):
    return all(type(x) is int for x in valores)


def testigo(registro):
    n, q, clases = (registro[k] for k in ("n", "q", "residuos"))
    exigir(enteros(n, q) and 239 <= n <= 682 and q == 5, "corte")
    primos = entre(5, n)
    exigir(len(clases) == len(primos), "falta un primo", n)
    cubiertos = set()
    for p, c in zip(primos, clases):
        exigir(type(c) is int and 0 <= c < p, "residuo", p, c)
        cubiertos.update(range(c or p, n + 1, p))
    exigir(cubiertos == set(range(1, n + 1)), "hueco", n)
    return range(primos[-1], n + 1)


def coberturas(registros):
    tramos = [testigo(t) for t in registros]
    exigir(len(tramos) == 72 and sorted(x for t in tramos for x in t) == list(range(239, 683)),
           "tramos del cinco")
    exigir({(t.start, t.stop - 1) for t in tramos if 599 <= t.start <= 630} == set(TABLA),
           "extremos del cinco")


def mezcla(datos):
    n, k, a, d, terminos = datos
    exigir(enteros(n, k, a, d) and (n, k, a, d) == (599, 13, 300, 100000), "cabecera")
    prefijo = entre(7, k)
    libres = [x for x in range(1, n + 1) if all(x % p != a % p for p in prefijo)]
    matriz = {p: [0]*p for p in entre(k + 1, n)}
    for p, c, f in terminos:
        exigir(enteros(p, c, f) and p in matriz and 0 <= c < p and f > 0, "termino")
        matriz[p][c] += f
    resto = {p: d - sum(fila) for p, fila in matriz.items()}
    exigir(min(resto.values()) >= 0, "presupuesto")
    faltas = {x: max(0, d - sum(fila[x % p] for p, fila in matriz.items())) for x in libres}
    exigir(sum(faltas.values()) <= sum(resto.values()), "deficit")
    exigir((len(libres), len(matriz), len(terminos), sum(faltas.values()), sum(resto.values()))
           == (430, 103, 463, 2296780, 2300235), "mezcla")
    # Completar una matriz y volver a medir la carga desde los residuos finales.
    for x, deuda in faltas.items():
        for p in reversed(matriz):
            if deuda == 0:
                break
            pago = min(resto[p], deuda)
            matriz[p][x % p] += pago
            resto[p] -= pago
            deuda -= pago
        exigir(deuda == 0, "deuda", x)
    exigir(sum(resto.values()) == 3455, "sobrante")
    for p, saldo in resto.items():
        matriz[p][0] += saldo
    for p in prefijo:
        matriz[p] = [0]*p
        matriz[p][a % p] = d
    exigir(all(sum(fila) == d for fila in matriz.values()), "masa")
    for x in range(1, n + 1):
        exigir(sum(fila[x % p] for p, fila in matriz.items()) >= d, "carga", x)


@lru_cache(None)
def formato(p, bits):
    salto = p*bits
    return salto, (1 << salto) - 1, salto // 8, f"<{p}{'H' if bits == 16 else 'I'}"


def maximos(w, cola, total):
    """Sumas de sufijos por duplicación de la longitud en cada progresión."""
    m, mayor = len(w), max(w)
    vectores = {}
    for p in cola:
        if p >= m:
            yield mayor
            continue
        cota = min(total, ((m - 1) // p + 1)*mayor)
        bits = 8 if cota < 256 else 16 if cota < 65536 else 32
        if bits not in vectores:
            forma = f"<{m}{'H' if bits == 16 else 'I'}"
            bruto = bytes(w) if bits == 8 else pack(forma, *w)
            vectores[bits] = int.from_bytes(bruto, "little")
        salto, mascara, largo, forma = formato(p, bits)
        z = vectores[bits]
        # El dígito de x suma primero un término, luego dos, cuatro, etc.,
        # hasta incluir todos los términos x+jp. La cota evita acarreos.
        while salto < bits*m:
            z += z >> salto
            salto *= 2
        fila = (z & mascara).to_bytes(largo, "little")
        yield max(fila) if bits == 8 else max(unpack(forma, fila))


def acumulacion(w, p):
    importes = [0]*p
    for x, peso in enumerate(w, 1):
        importes[x % p] += peso
    return max(importes)


def precio(a, w, prefijo, b, cola, completo):
    exigir(type(a) is int and 0 <= a < prod(prefijo), "ancla")
    exigir(prefijo[-1] <= len(w) <= b, "ventana")
    exigir(all(type(v) is int and v >= 0 for v in w), "peso")
    for p in prefijo:
        for x in range(a % p or p, len(w) + 1, p):
            exigir(w[x - 1] == 0, "prefijo cobrado", a, p, x)
    total = sum(w)
    exigir(total < 2**32 - 1, "acarreo")
    precios = list(maximos(w, cola, total))
    exigir(len(precios) == len(cola), "numero de maximos")
    if completo:
        for p, valor in zip(cola, precios):
            exigir(valor == acumulacion(w, p), "precio por clase", a, p)
    coste = sum(precios)
    exigir(total > coste, "desigualdad", a, total, coste)
    return total, coste


def tupla(a, prefijo):
    return tuple(a % p for p in prefijo)


def comprobar_imagen(clases, y, paso, m, b, a, prefijo):
    # y es la imagen del sitio 1. Comprobar ambos extremos y la preimagen.
    exigir(1 <= y <= b and 1 <= y + paso*(m - 1) <= b, "extremos")
    exigir(tuple((1 + paso*(c - y)) % p for c, p in zip(clases, prefijo)) == tupla(a, prefijo),
           "preimagen")


def imagenes(a, m, b, prefijo, directas, reflejos):
    for paso, destinos, inicial in ((1, directas, 1), (-1, reflejos, m)):
        for y in range(inicial, inicial + b - m + 1):
            clases = tupla(y + paso*(a - 1), prefijo)
            comprobar_imagen(clases, y, paso, m, b, a, prefijo)
            destinos.add(clases)


def extender(activas, prefijo, p, b):
    exigir(type(p) is int and p <= b and prefijo + [p] == entre(7, p), "salto")
    return {t + (c,) for t, c in product(activas, range(p))}


def comprobar_extensiones(activas, p, admisibles):
    exigir(len(admisibles) == len(activas)*p and
           all(t[:-1] in activas and 0 <= t[-1] < p for t in admisibles), "extensiones")


def terminar(activas):
    exigir(not activas, "sin cubrir", len(activas))


def bloques(arbol, completo):
    exigir([(b, r) for b, r, _, _ in arbol] == list(TABLA), "bloques")
    exigir([n for b, r, _, _ in arbol for n in range(b, r + 1)] == list(range(599, 631)),
           "intervalo")
    hojas = pesos = pruebas = masa = pago = unos = tope = extensiones = solo_reflejo = 0
    for b, r, primero, niveles in arbol:
        exigir(enteros(b, r, primero) and primero == 13, "inicio")
        prefijo = [7, 11]
        activas = set(product(range(7), range(11)))
        filas = []
        for p, lista in niveles:
            admisibles = extender(activas, prefijo, p, b)
            comprobar_extensiones(activas, p, admisibles)
            prefijo.append(p)
            cola = entre(p + 1, r)
            directas, reflejos = set(), set()
            margenes = []
            for a, w in lista:
                s, c = precio(a, w, prefijo, b, cola, completo)
                imagenes(a, len(w), b, prefijo, directas, reflejos)
                margenes.append(s - c)
                pesos += len(w)
                pruebas += len(cola)
                masa += s
                pago += c
                tope = max(tope, s)
            exigir(margenes and min(margenes) == 1, "minimo", b, p)
            unos += margenes.count(1)
            activas = admisibles - directas - reflejos
            solo_reflejo += len((admisibles - directas) & reflejos)
            extensiones += len(admisibles)
            hojas += len(lista)
            filas.append((p, len(admisibles), len(lista), len(activas)))
            if (b, p) == (599, 13):
                exigir(activas == {tupla(a, prefijo) for a in CENTRALES}, "centro")
            if (b, p) == (619, 19):
                exigir(activas == {tupla(a, prefijo) for a in (307, 309, 311, 313)}, "cuatro")
        terminar(activas)
        exigir(filas == TABLA[b, r], "tabla", filas)
    exigir((hojas, pesos, pruebas, masa, pago, unos, tope, extensiones, solo_reflejo) ==
           (2660, 1616275, 281125, 150505770, 150491089, 483, 20417211, 36209, 17207),
           "totales")
    return hojas, pruebas, solo_reflejo


def anteriores(exclusiones):
    """Comprobación adicional de las exclusiones de B-307 hasta 598."""
    tamanos = set()
    hojas = 0
    for b, r, m, prefijo, lista in exclusiones:
        exigir(enteros(b, r, m, *prefijo) and 7 <= m <= b <= r <= 598 and prefijo
               and prefijo == entre(7, prefijo[-1]), "dominio anterior")
        cola = entre(prefijo[-1] + 1, r)
        directas, reflejos = set(), set()
        for a, w in lista:
            exigir(len(w) == m, "longitud")
            precio(a, w, prefijo, b, cola, True)
            imagenes(a, m, b, prefijo, directas, reflejos)
            hojas += 1
        terminar(set(product(*(range(p) for p in prefijo))) - directas - reflejos)
        tamanos.update(range(b, r + 1))
    exigir((len(exclusiones), hojas) == (28, 680) and tamanos == set(range(7, 599)),
           "exclusiones anteriores")


def rechazar(causa, funcion, *args):
    try:
        funcion(*args)
    except ValueError as error:
        if error.args[0] == causa:
            return
        raise RuntimeError(("causa inesperada", error.args)) from error
    raise RuntimeError(("alteracion aceptada", causa))


def falsar(datos):
    arbol = datos["arbol"]
    b, r, _, niveles = arbol[0]
    prefijo = [7, 11, 13]
    activas = {tupla(i, prefijo) for i in CENTRALES}
    rechazar("bloques", bloques, arbol[1:], False)
    rechazar("salto", extender, activas, prefijo, 19, b)
    rechazar("sin cubrir", terminar, activas)
    # Se retira una hoja verdadera del nivel 17. Comprobar las ramas perdidas.
    directas, reflejos = set(), set()
    for a, w in niveles[1][1][1:]:
        imagenes(a, len(w), b, prefijo + [17], directas, reflejos)
    ampliacion = extender(activas, prefijo, 17, b)
    recorte = ampliacion - {tupla(300, prefijo + [17])}
    rechazar("extensiones", comprobar_extensiones, activas, 17, recorte)
    faltan = ampliacion - directas - reflejos
    exigir(len(faltan) == 11 and tupla(300, prefijo + [17]) in faltan, "rama central")
    rechazar("sin cubrir", terminar, faltan)
    rechazar("preimagen", comprobar_imagen, tupla(296, prefijo), 599, -1, 598, b, 305, prefijo)
    rechazar("extremos", comprobar_imagen, tupla(296, prefijo), 600, -1, 598, b, 305, prefijo)
    w = next(w for a, w in niveles[0][1] if a == 322)
    cola = entre(14, r)
    exigir(precio(322, w, prefijo, b, cola, True) == (37485, 37484), "caso estricto")
    alterado = [w[0] - 1] + w[1:]
    exigir(sum(alterado) == sum(acumulacion(alterado, p) for p in cola), "caso de igualdad")
    rechazar("desigualdad", precio, 322, alterado, prefijo, b, cola, False)
    for v in (-1, True):
        rechazar("peso", precio, 322, [v] + w[1:], prefijo, b, cola, False)
    rechazar("prefijo cobrado", precio, 322, [1]*b, prefijo, b, cola, False)
    rechazar("ventana", precio, 322, w + [0, 0], prefijo, b, cola, False)
    ejemplo = next(t for t in datos["coberturas"] if t["n"] == 600)
    rechazar("falta un primo", testigo, dict(ejemplo, residuos=ejemplo["residuos"][:-1]))
    rechazar("hueco", testigo, dict(ejemplo, residuos=[0]*len(ejemplo["residuos"])))
    base = datos["barrera"][:4]
    rechazar("presupuesto", mezcla, base + [[[17, 0, 100001]]])
    rechazar("deficit", mezcla, base + [[]])
    print("VIOLATION: 16 alteraciones rechazadas por la causa prevista")
    return 10


def main():
    datos = cargar()
    if sys.argv[1:] == ["--self-test"]:
        return falsar(datos)
    exigir(sys.argv[1:] in ([], ["--completo"]), "argumentos")
    completo = "--completo" in sys.argv
    coberturas(datos["coberturas"])
    mezcla(datos["barrera"])
    hojas, precios, reflejos = bloques(datos["arbol"], completo)
    if completo:
        anteriores(datos["exclusiones"])
    print("CONTROL_OK", 599, 630, "hojas", hojas, "maximos", precios, "solo_reflejo", reflejos,
          "B-309+B-307" if completo else "B-309")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, lzma.LZMAError) as error:
        print("VIOLATION:", str(error)[:200])
        sys.exit(10)
