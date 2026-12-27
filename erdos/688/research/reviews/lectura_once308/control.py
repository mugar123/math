#!/usr/bin/env python3
"""B-308. Reconstrucción entera a partir de las listas, sin código del autor."""

from bisect import bisect_right
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import sys


DATOS = Path(__file__).resolve().parents[2] / "packets/testigos_once/testigos.json"


def require(condicion, causa):
    if not condicion:
        raise ValueError(causa)


def objeto(pares):
    d = dict(pares)
    require(len(d) == len(pares), "clave repetida")
    return d


def criba(tope):
    vivos = bytearray([1]) * (tope + 1)
    for p in range(2, tope + 1):
        if vivos[p]:
            for x in range(p * p, tope + 1, p):
                vivos[x] = 0
    return [p for p in range(11, tope + 1) if vivos[p]]


def capas(fin, pares):
    # El bit x-1 representa el sitio x. En el nivel j se exige grado >= j+1.
    niveles = []
    for p, r in pares:
        require(type(r) is int and 0 <= r < p, f"representante en {fin}, p={p}")
        inicio = (r - 1) % p
        cantidad = (fin - 1 - inicio) // p + 1
        clase = (((1 << (p * cantidad)) - 1) // ((1 << p) - 1)) << inicio
        for j, anterior in enumerate(niveles):
            niveles[j], clase = anterior | clase, anterior & clase
            if not clase:
                break
        if clase:
            niveles.append(clase)
    return niveles


def testigos(datos, primos):
    perfiles = {1871: (282, 257, 1255, 46), 1872: (282, 257, 1255, 46),
                1873: (283, 261, 1356, 48), 2477: (363, 414, 2207, 61)}
    inicios = [p for p in primos if 1871 <= p <= 2477]
    require(type(datos) is list and len(datos) == len(inicios) == 82, "número de listas")
    total = sitios = incidencias = cruces = residuos = 0
    for obj, b, siguiente in zip(datos, inicios, inicios[1:] + [2478], strict=True):
        fin = siguiente - 1
        require(type(obj) is dict and set(obj) == {"n", "q", "residuos"}, "campos")
        require(type(obj["n"]) is int and obj["n"] == fin, f"extremo {fin}")
        require(type(obj["q"]) is int and obj["q"] == 11, f"corte en {fin}")
        rs = obj["residuos"]
        k = bisect_right(primos, b)
        require(type(rs) is list and len(rs) == k, f"longitud en {fin}")
        residuos += k
        niveles = capas(fin, zip(primos[:k], rs, strict=True))
        for n in range(b, siguiente):
            require(bisect_right(primos, n) == k, f"cambio de lista en {n}")
            ventana = (1 << n) - 1
            faltan = ventana & ~niveles[0]
            require(not faltan, f"n={n}, hueco en {(faltan & -faltan).bit_length()}")
            cuenta = [(nivel & ventana).bit_count() for nivel in niveles]
            masa = sum(cuenta)
            pares = sum(j * c for j, c in enumerate(cuenta))
            if n in perfiles:
                require((k, masa - n, pares, len(cuenta) - cuenta.count(0)) == perfiles[n],
                        f"perfil en {n}")
            if n == 1871:
                require(cuenta == [1871, 205, 9] + [1] * 43 and niveles[-1] == 1 << 905,
                        "grados y centro de 1871")
            total += 1
            sitios += n
            incidencias += masa
            cruces += pares
    require((total, residuos, sitios, incidencias, cruces) ==
            (607, 26445, 1319618, 1520398, 1148076), "acumulados de las coberturas")
    require(1871**31826 < 11**100000 < 1871**31827, "extremos del exponente")


def frontera(datos, primos):
    pares = list(zip(primos, datos[0]["residuos"]))
    require(primos[primos.index(1871) - 1] == 1867, "primo anterior")
    for j in range(6):
        u = [x for x in range(1, 1868)
             if all((x + j) % p != r for p, r in pares if p <= 933)]
        f = [p for p in primos if 933 < p <= 1867]
        m = len(u) - len(f)
        extremos = sum(u[-m:]) - sum(u[:m])
        esperado = (205, 78, 93764, 94096) if j < 3 else (206, 79, 95008, 95585)
        require(len(f) == 127 and (len(u), m, extremos, sum(f[:m])) == esperado,
                f"ventana de 1867 desplazada en {j}")
        require(0 < m <= len(f) and extremos < sum(f[:m]), "saldo de parejas")

    # Si hay ternas, un saldo negativo es compatible con la cobertura.
    u = [x for x in range(1, 1872) if all(x % p != r for p, r in pares if p < 877)]
    libres = [(p, r) for p, r in pares if p >= 877]
    m = len(u) - len(libres)
    require((len(u), m, sum(u[-m:]) - sum(u[:m]), sum(p for p, _ in libres[:m])) ==
            (227, 91, 108793, 108805), "saldo con ternas")
    por_primo = Counter(next(p for p, r in libres if x % p == r) for x in u)
    require(Counter(por_primo.values()) == {3: 5, 2: 81, 1: 50}, "asignación con ternas")
    require([x for x in range(1, 1871) if all(x % p != r for p, r in pares if p <= 1870)]
            == [1217], "pérdida del primo 1871")


# Los pesos son cifras en base 2^18. Una máscara deja intactas o anula cifras
# completas. La reducción módulo 2^18 - 1 da su suma porque esta es menor.
BITS = 18
UNOS = (1 << BITS) - 1


@lru_cache(maxsize=None)
def conservan(longitud, t):
    llena = (1 << (longitud * BITS)) - 1
    return [llena ^ sum(UNOS << (i * BITS) for i in range(a, longitud, t))
            for a in range(t)]


def capacidad(w, p, anteriores):
    b = len(w)
    h, v = b // 3, b % p
    # Primer sitio menos uno. Se identifican extremos reflejados.
    cortes = {0, p - 1, v, (h - 1) % p, (b - h) % p}
    if v:
        cortes.add(v - 1)
    mejor = 0
    for r in cortes:
        if r > (b - 1 - r) % p:
            continue
        fila = w[r::p]
        masa = sum(fila)
        if masa <= mejor:
            continue
        pasos = [conservan(len(fila), t) for t in anteriores if t <= len(fila)]
        if not pasos:
            mejor = masa
            continue
        require(masa < UNOS, "fila demasiado grande para las máscaras")
        z = sum(a << (i * BITS) for i, a in enumerate(fila))
        pila = [(masa, 0, z)]
        while pila:
            valor, j, actual = pila.pop()
            if valor <= mejor:
                continue
            if j == len(pasos):
                mejor = valor
                continue
            hijos = []
            for mascara in pasos[j]:
                nuevo = actual & mascara
                if nuevo == actual:  # domina cualquier borrado adicional en este paso
                    hijos = [(valor, j + 1, actual)]
                    break
                neto = nuevo % UNOS
                if neto > mejor:
                    hijos.append((neto, j + 1, nuevo))
            pila.extend(sorted(hijos))
    return mejor


def contraste_union(w, cotas):
    # Restar por separado hasta las pérdidas mínimas de 11 y 13 sería falso.
    filas = [w[r::17] for r in range(17)]
    separadas = max(sum(f) - min(sum(f[i::11]) for i in range(11))
                    - min(sum(f[j::13]) for j in range(13)) for f in filas)
    queda = sum(peso for i, peso in enumerate(filas[3]) if i % 11 != 5 and i % 13 != 12)
    require(separadas == 17225 and queda == cotas[17] == 17650, "descuento duplicado")


def margen_directo(w, cotas, prefijo):
    z = w.copy()
    for p, r in zip(cotas, prefijo):
        j = (r - 1) % p
        z[j::p] = [0] * len(z[j::p])
    resto = sum(z)
    for p in list(cotas)[len(prefijo):]:
        techo = cotas[p]
        if 8 * p <= len(w):
            techo = min(techo, max(sum(z[a::p]) for a in range(p)))
        resto -= techo
    return resto


@lru_cache(maxsize=None)
def posiciones(t, p):
    # Primer índice con cada pareja de restos. Se cuenta desde cero.
    tabla = [[None] * p for _ in range(t)]
    for x in range(t * p):
        tabla[x % t][x % p] = x
    return tabla


def reforzar(w, cotas, precio, esperadas):
    b = len(w)
    orden = sorted((p for p in cotas if 19 <= p and 8 * p <= b),
                   key=lambda p: abs(b - 29 * p))
    pendientes = {t: precio + sum(c for p, c in cotas.items() if p > t) for t in (17, 19)}

    def sin_descartar(z, t):
        # z ya excluye las clases anteriores a t. Se prueba cada u por separado.
        parcial = sum(z) - pendientes[t]
        memoria = {}
        for u in range(t):
            saldo = parcial - sum(z[u::t])
            for p in orden:
                if saldo > 0:
                    break
                if p <= t:
                    continue
                if p not in memoria:
                    memoria[p] = sorted(((sum(z[r::p]), r) for r in range(p)), reverse=True)
                origen = posiciones(t, p)[u]
                maximo = 0
                for masa, r in memoria[p]:
                    if masa <= maximo or maximo >= cotas[p]:
                        break
                    neto = masa - sum(z[origen[r]::t * p])
                    if neto > maximo:
                        maximo = neto
                saldo += max(0, cotas[p] - maximo)
            if saldo <= 0:
                yield u

    ternas = reducidas = 0
    for centro in range(11 * 13):
        reflejo = (b - 1 - centro) % (11 * 13)
        if centro > reflejo:
            continue
        z = w.copy()
        for p in (11, 13):
            j = centro % p
            z[j::p] = [0] * len(z[j::p])
        for u in sin_descartar(z, 17):
            # Recuperar los dos recuentos, con y sin simetría solo en el 11.
            a, otro = (centro + 1) % 11, (reflejo + 1) % 11
            ternas += 1 + (centro != reflejo)
            reducidas += (a <= otro) + (centro != reflejo and otro <= a)
            nuevo = z.copy()
            nuevo[u::17] = [0] * len(nuevo[u::17])
            require(next(sin_descartar(nuevo, 19), None) is None,
                    f"cuádrupla sin descartar en {b}, centro {centro}, índice {u}")
    require((ternas, reducidas) == esperadas, f"ramas de {b}")
    return 19 * ternas


def excluir(primos):
    # En los bloques con refuerzo se dan el extremo, el margen original,
    # el ahorro requerido, las ternas sin descartar y su recuento reducido.
    bloques = {
        1109: (1162, -184, 2375, 257, 140),
        1163: (1192, -1329, 2707, 273, 149),
        1193: (1212, -2383, 2855, 269, 147),
        1213: (1222, -2828, 3308, 297, 162),
    }
    frontera_bloques = {
        1109: ((4, 4, 15, 6), 80),
        1163: ((3, 6, 1, 3), 285),
        1193: ((0, 2, 0, 10), 349),
        1213: ((1, 4, 16, 1), 58),
    }
    cuartas = 0
    for q, fin, tres, cinco in ((11, 1222, 719, 1097), (13, 2236, 1409, 2111),
                                (17, 2477, 2400, 2478)):
        ps = [p for p in primos if p >= q]
        bases = []
        b = q
        while b <= fin or (q == 11 and b == 1223):
            require(b in ps, f"base compuesta {b}")
            h, d = b // 3, b // 16
            w = [d + min(x, b + 1 - x, h) for x in range(1, b + 1)]
            require(max(w) == h + d and sum(w) == b * d + h * (b + 1 - h), f"pesos en {b}")
            s = 5 if b >= cinco else 3 if b >= tres else 0
            cotas = {p: capacidad(w, p, ps[:min(i, s)]) for i, p in enumerate(ps) if p <= b}
            delta = sum(w) - sum(cotas.values())
            bases.append((b, delta))
            if q == 11 and b == 1223:
                prefijo = (6, 10, 12, 5)
                require((delta, margen_directo(w, cotas, prefijo[:3]),
                         margen_directo(w, cotas, prefijo)) == (-3502, -1923, -91),
                        "frontera del criterio en 1223")
                break
            if q == 11 and b in bloques:
                ultimo, inicial, objetivo, largas, cortas = bloques[b]
                precio = sum(b < p <= ultimo for p in ps) * (h + d)
                require(delta == inicial and 1 + precio - delta == objetivo, f"ahorro en {b}")
                cuartas += reforzar(w, cotas, precio, (largas, cortas))
                if b == 1109:
                    contraste_union(w, cotas)
                prefijo, margen = frontera_bloques[b]
                require(margen_directo(w, cotas, prefijo[:3]) <= precio
                        and margen_directo(w, cotas, prefijo) - precio == margen
                        and 0 < margen < h + d, f"cambio de bloque en {b}")
                b = ultimo + 1
            else:
                require(delta > 0, f"no se excluye {b} con q={q}")
                # Cobrar efectivamente cada primo nuevo. Detenerse ante igualdad.
                disponible = delta
                for n in range(b + 1, fin + 1):
                    if n in ps:
                        disponible -= h + d
                        if disponible <= 0:
                            break
                else:
                    n = fin + 1
                b = n
        require(b == fin + 1, f"extremo de la exclusión desde {q}")
        if q == 11:
            require(len(bases) == 21 and bases[-6] == (1103, 48), "último bloque ordinario")
        elif q == 13:
            require(len(bases) == 21 and bases[-7:] == [(2111, 4265), (2143, 961),
                    (2161, 119), (2179, 697), (2203, 1283), (2213, 262), (2221, 149)]
                    and b in ps and delta - (h + d) == -729,
                    "frontera en 2237")
        else:
            require(len(bases) == 8 and bases[-1] == (2417, 68285) and disponible == 60637,
                    "precio de los primos posteriores a 2417")
    require(cuartas == 20824, "total de extensiones al 19")


def main():
    try:
        require(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
        datos = json.loads(DATOS.read_text(encoding="utf-8"), object_pairs_hook=objeto)
        primos = criba(2477)
        if sys.argv[1:]:
            datos[-1]["residuos"][-1] = 0
        testigos(datos, primos)
        if sys.argv[1:]:
            return 1
        frontera(datos, primos)
        excluir(primos)
    except (OSError, ValueError, RecursionError, IndexError, KeyError, TypeError) as error:
        print(f"VIOLATION: {error}")
        return 10
    print("CONTROL_OK B-308 listas=82 tamaños=607 L=11 en 1871..2236 "
          "N11=1223..1871 ventanas=6 extensiones=20824")
    return 0


if __name__ == "__main__":
    sys.exit(main())
