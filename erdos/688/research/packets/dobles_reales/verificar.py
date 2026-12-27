#!/usr/bin/env python3
"""B-293. Controles aritméticos finitos de las dos direcciones del ensayo."""

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod


class Violacion(Exception):
    """Fallo de una identidad o de un testigo explícito."""


def exigir(condicion, *datos):
    if not condicion:
        raise Violacion(" ".join(map(str, datos)))


def residuo(x, q):
    return 1 + (x - 1) % q


def listas():
    """Reconstruir íntegramente dos filtros con umbrales racionales de juguete."""
    n = 191
    bajas = {3: 3, 5: 1, 7: 3}
    medias = {11: 5, 13: 1}
    esperadas = {
        17: (5, 17), 19: (2, 6, 8, 13, 19), 23: (4, 8, 9, 11, 12, 18, 19, 21),
        29: (22, 23, 26, 29), 31: (3, 6, 8, 19), 37: (13, 21, 25, 28),
    }
    sitios = range(1, n + 1)
    grado = {x: sum(residuo(x, p) == a for p, a in bajas.items()) for x in sitios}
    union = {x for p, a in medias.items() for x in range(a, n + 1, p)}
    opciones = {}
    for q in esperadas:
        aprobadas = []
        for z in range(1, q + 1):
            fila = set(range(z, n + 1, q))
            if 100 * q * len(fila & union) > 15 * n:
                continue
            if 100 * q * sum(grado[x] > 0 for x in fila) <= 52 * n:
                aprobadas.append(z)
        opciones[q] = tuple(aprobadas)
    exigir(opciones == esperadas, "listas completas", opciones)
    return n, grado, opciones


def palabras(mutante):
    """Enumeración global de palabras frente al cálculo local por compañeros."""
    n, grado, opciones = listas()
    primos = tuple(opciones)
    activos = {q for q in primos if len(opciones[q]) <= 5}
    recortes = {(23, 21, 21), (17, 17, 136)}
    h = {6}
    filas = {}
    for x in grado:
        incidentes = {q for q in primos if residuo(x, q) in opciones[q]}
        if grado[x] >= 2 and x not in h and len(incidentes & activos) >= 2:
            filas[x] = tuple(q for q in incidentes
                             if (q, residuo(x, q), x) not in recortes)
    exigir(set(filas) == {21, 51, 81, 87, 101, 136, 141, 171}, "sitios", filas)
    theta = F(2, 3)
    denominador = prod(3 * len(opciones[q]) for q in primos)
    total = numero = terceros = 0
    directos = Counter()
    por_consulta = Counter()
    indices = {q: i for i, q in enumerate(primos)}
    pruebas = {
        x: [(q, indices[q], residuo(x, q)) for q in fila]
        for x, fila in filas.items()
    }
    for palabra in product(*[(0,) + opciones[q] for q in primos]):
        numero += 1
        peso = prod(2 if z else len(opciones[q]) for q, z in zip(primos, palabra))
        total += peso
        for x, test in pruebas.items():
            presentes = {q for q, i, z in test if palabra[i] == z}
            if len(presentes) == 2 and presentes <= activos:
                directos[x] += peso
            if len(presentes & activos) == 2 and presentes - activos:
                terceros += peso
            for q, i, z in test:
                if q not in activos:
                    continue
                ajenos = presentes - {q}
                # El mutante pide dos compañeros incluso en la clase propia.
                pedido = 2 if mutante else 2 - int(palabra[i] == z)
                if len(ajenos) == pedido and ajenos <= activos:
                    por_consulta[x, q] += peso
    exigir(total == denominador and numero == 20250, "normalización", numero, total)
    exigir(terceros > 0, "falta un tercero de fuera del recorte de listas")

    tau = sum(F(1, q) for q in primos)
    omega = F(sum(d for d in grado.values() if d >= 2), n)
    reserva = maximo = interpolada = cobro = F(0)
    for x, fila in sorted(filas.items()):
        admisibles = set(fila) & activos
        for q in sorted(admisibles):
            exigir(por_consulta[x, q] == directos[x], "compañeros en clase propia",
                   x, q, F(por_consulta[x, q], total), F(directos[x], total))
        pi = {q: F(1, len(opciones[q])) for q in fila}
        zeta = sum(pi[q] for q in admisibles)
        probabilidad = F(0)
        pares = F(0)
        for r, t in combinations(admisibles, 2):
            pares += 2 * pi[r] * pi[t]
            probabilidad += theta**2 * pi[r] * pi[t] * prod(
                1 - theta * pi[q] for q in fila if q not in (r, t))
        exigir(probabilidad == F(directos[x], total), "doble exacto", x)
        if not zeta:
            continue
        mult = sum(residuo(x, q) in opciones[q] for q in activos)
        limite, lento = 5, 17
        a0 = min(1, tau**2 * grado[x] / (omega * zeta**2)) * F(1, 4)
        a1 = tau**2 * grado[x] * mult / (limite * lento * zeta**2)
        ar = a0 + a1
        pago = a0 / ar
        exigir(0 < ar < 1 and 0 < pago <= 1, "reservas", x, ar, pago)
        exigir(mult * pago <= limite * lento / (4 * omega), "coste conjunto", x)
        exigir(probabilidad * ar * pago == a0 * F(directos[x], total), "pago", x)
        reserva += ar * pares
        maximo += pares
        interpolada += (ar + 1) / 2 * pares
        cobro += a0 * probabilidad
    exigir(reserva < interpolada < maximo and 2 * interpolada == reserva + maximo,
           "interpolación", reserva, interpolada, maximo)
    exigir(cobro > 0, "cobro vacío")
    return numero, len(filas), len(por_consulta), cobro


def marcas():
    """Dos bloques con pesos cero, intermedio y uno para polinomios lineales."""
    bloques = []
    for inicio in (256, 512):
        primos = [q for q in range(inicio, 2 * inicio)
                  if all(q % j for j in range(2, isqrt(q) + 1))]
        bloques.append(primos[:25])
    conjuntos = {}
    centros = (0, 1, 2, 257, 259, 514)
    pequenas = Counter()
    probabilidades = Counter()
    pesos = {}
    for i, bloque in enumerate(bloques):
        ley = (F(5, 6), F(1, 12), F(1, 12)) if i == 0 else (F(1, 2), F(1, 4), F(1, 4))
        opciones = {(q, residuo(z, q)): ley[z] for q in bloque for z in range(3)}
        exigir(sum(opciones.values()) == 25, "masa del bloque", i)
        for a in centros:
            incidencias = {(q, z) for q, z in opciones if (z - a) % q == 0}
            conjuntos.setdefault(a, set()).update(incidencias)
            cantidad = len(incidencias)
            masa = sum((opciones[z] for z in incidencias), F(0))
            ratio = max(masa, F(cantidad, 3)) / (2 * isqrt(len(bloque)))
            peso = min(1, max(0, ratio - 1))
            pesos[i, a] = peso
            if peso < 1:
                pequenas[a] += cantidad
                probabilidades[a] += masa
    for a, b in combinations(centros, 2):
        exigir(len(conjuntos[a] & conjuntos[b]) <= 1, "resultante", a, b)
    exigir((pesos[0, 0], pesos[1, 0], pesos[0, 1]) == (1, F(1, 4), 0),
           "transición continua", pesos)
    exigir(max(pequenas.values()) <= 3 * 40 and max(probabilidades.values()) <= 40,
           "marcas pequeñas", pequenas, probabilidades)
    return len(pesos)


def cruces():
    """Dos centros, dos opciones por consulta y tres pares separables."""
    grupos = {10099: (101, 103, 107), 8026: (109, 113, 127)}
    n = 10000
    parejas = {r * t - a: (r, t) for a, grupo in grupos.items()
               for r, t in combinations(grupo, 2)}
    exigir(len(parejas) == 6, "productos repetidos")
    for x, par in parejas.items():
        presentes = tuple(q for a, grupo in grupos.items() for q in grupo if (x + a) % q == 0)
        exigir(1 <= x <= n and presentes == par, "cruce", x, presentes)
    consultas = {131: (53, 42), 137: (23, 100), 149: (6, 119)}

    def visibles(q, z, vetos):
        vistos = set()
        for x, (r, t) in parejas.items():
            if residuo(x, q) != z:
                continue
            if any((x + a) % (i * j) == 0
                   for a in vetos for i, j in combinations((q, r, t), 2)):
                continue
            vistos.add(x)
        return vistos

    listas = ((), (10099,), (8026,), (10099, 8026), (-304 - 101 * 131,), (-708,))
    for vetos in listas:
        suma_min = sum(min(len(visibles(q, z, vetos)) for z in opciones)
                       for q, opciones in consultas.items())
        totales = []
        for eleccion in product(*consultas.values()):
            total = 0
            sitios_dobles = set()
            for q, z in zip(consultas, eleccion):
                sitios = visibles(q, z, vetos)
                total += len(sitios)
                extremos = [r for x in sitios for r in parejas[x]]
                exigir(len(set(extremos)) == len(extremos), "emparejamiento", q, z)
                for x, y in combinations(sorted(sitios), 2):
                    exigir((x - y) % q == 0 and (x, y) not in sitios_dobles,
                           "doble cómputo entre filas", x, y, q)
                    sitios_dobles.add((x, y))
            totales.append(total)
        exigir(min(totales) == suma_min, "mínimo simultáneo", vetos, totales)
        if not vetos:
            exigir((min(totales), max(totales)) == (3, 6), "mínimo y máximo", totales)
        if vetos == (10099, 8026):
            exigir(max(totales) == 0, "dos centros", totales)
        if vetos == (-304 - 101 * 131,):
            exigir(visibles(131, 42, vetos) == set() and 304 in visibles(149, 6, vetos),
                   "veto que incluye al consultado")
    return len(listas), len(parejas)


def umbrales():
    """Cuatro compañeros eligen entre dos sitios de una fila, con monedas."""
    masas = Counter()
    for elecciones in product((0, 1), repeat=4):
        for monedas in product((0, 1), repeat=2):
            presentes = tuple({i for i, destino in enumerate(elecciones)
                               if destino == x} for x in range(2))
            for prueba in ("exacto", "umbral", "pareja", "tercero"):
                def exito(x):
                    filas = presentes[x]
                    if prueba == "exacto":
                        return len(filas) == 2
                    if prueba == "umbral":
                        return len(filas) >= 2
                    if prueba == "tercero":
                        return len(filas) >= 3
                    return any(par != (0, 1) for par in combinations(sorted(filas), 2))

                indicadores = [int(monedas[x] and exito(x)) for x in range(2)]
                masas[prueba, 0] += indicadores[0]
                masas[prueba, 1] += indicadores[1]
                masas[prueba, 2] += indicadores[0] * indicadores[1]
    total = 64
    for prueba in ("exacto", "umbral", "pareja", "tercero"):
        diferencia = total * masas[prueba, 2] - masas[prueba, 0] * masas[prueba, 1]
        exigir((diferencia > 0) == (prueba == "exacto"), "covarianza", prueba)
    for x in range(2):
        exigir(masas["exacto", x] == masas["umbral", x] - masas["tercero", x],
               "resta de umbrales", x)
    return total


def proyeccion():
    """Dos sitios. El precio depende de la ley y se congela al proyectar."""
    p = F(2, 3)
    multiplicidad = 1 + F(3, 4) * p
    carga = p * multiplicidad
    exigir(carga == 1, "peso variable", carga)
    # Los dos pesos son 1 + raíz(carga) y 1.
    pesos = (F(2), F(1))
    gradiente = (pesos[0] / p, pesos[1] / (1 - p))
    exigir(gradiente == (3, 3), "gradiente congelado", gradiente)
    punto = (p + gradiente[0], 1 - p + gradiente[1])
    for j in range(12, 37):
        otro = F(j, 48)
        distancia = (punto[0] - otro)**2 + (punto[1] - (1 - otro))**2
        exigir(distancia == 18 + 2 * (otro - p)**2, "proyección", otro)
        exigir(otro * gradiente[0] + (1 - otro) * gradiente[1] <= sum(pesos),
               "dirección factible", otro)
    return 25


def exponentes():
    a, b, alfa = F("0.501"), F("0.502"), F("0.249")
    cola, cubo, tope = F("0.0576"), F("0.0535"), F("0.064")
    paso_max = 1 - a - F("0.368")
    paso_min = 1 - b - F("0.369")
    dos = paso_max - 2 * alfa + 2 * tope
    pruebas = (
        dos == F("-0.239"),
        2 * dos + F("0.369") + 2 * b - 1 == F("-0.105"),
        b - a + tope + cola == F("0.1226") < paso_min,
        b - alfa + cola + paso_max == F("0.4416") < 1 - b,
        2 * paso_max + cola == F("0.3196"),
        dos + paso_max + cola == F("-0.0504"),
        18 * (dos + paso_max + cola) + F("0.369") + b + 2 * b - 1 < 0,
        b - a + tope + 2 * cola + 2 * paso_max == F("0.4422") < 1 - b,
        3 * paso_max + 2 * cola == F("0.5082") > 1 - a,
        cubo - cola + 2 * b - 1 < 0,
        2 * cubo + 3 * (2 * b - 1) + F("0.880") - 1 < 0,
        3 * (b - alfa) < 2 * (1 - 2 * alfa),
        3 * tope - alfa == F("-0.057"),
        b / 2 - alfa == F("0.002"),
        1 - b + b - 2 * alfa == b,
        2 * (b - alfa) - F("0.002") == F("0.504"),
        2 * b - a - F("0.504") == F("-0.001"),
        a - F("0.0005") > F("0.4998"),
        (3 * F(1, 5) + 1 + F(1, 2)) / 100 < F(1, 4),
    )
    for i, valor in enumerate(pruebas, 1):
        exigir(valor, "exponente", i)
    return len(pruebas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        numero, sitios, pruebas, pago = palabras(args.self_test)
        n_marcas = marcas()
        vetos, pares = cruces()
        monedas = umbrales()
        direcciones = proyeccion()
        potencias = exponentes()
    except Violacion as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK B-293")
    print("palabras", numero, "sitios", sitios, "pruebas", pruebas, "pago", pago)
    print("marcas", n_marcas, "listas", vetos, "cruces", pares, "exponentes", potencias)
    print("sucesos", monedas, "direcciones", direcciones)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
