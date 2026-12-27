#!/usr/bin/env python3
"""Comprueba todos los tamaños declarados, sin ejecutar el buscador."""

import json
from math import isqrt
from pathlib import Path
import sys


CORTE = 11
TRAMOS = ((1871, 2477),)
DATOS = Path(__file__).with_name("testigos.json")


def require(ok, motivo):
    if not ok:
        raise ValueError(motivo)


def diccionario(pares):
    objeto = dict(pares)
    require(len(pares) == len(objeto), "clave JSON repetida")
    return objeto


def primos(n):
    return [p for p in range(CORTE, n + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def incidencias(n, ps, residuos):
    grados = [0] * (n + 1)
    for p, r in zip(ps, residuos, strict=True):
        for x in range(r or p, n + 1, p):
            grados[x] += 1
    return grados


def comprueba_cobertura(n, ps, residuos):
    grados = incidencias(n, ps, residuos)
    if 0 in grados[1:]:
        raise ValueError(f"n={n}, primer hueco en {grados.index(0, 1)}")
    return grados


def mutar(n, ps, residuos):
    # Cambia una clase que cubría un único sitio de grado uno.
    grados = comprueba_cobertura(n, ps, residuos)
    for i in reversed(range(len(ps))):
        p, r = ps[i], residuos[i]
        x = r or p
        if x + p > n and grados[x] == 1:
            residuos[i] = (r + 1) % p
            return
    raise ValueError("no se pudo construir la mutación")


# Cada sitio se asigna al primer primo que lo cubre. En una fila de paso p,
# una clase de un primo anterior t elimina una clase de índices módulo t.
def mejorar(fila, anteriores, marca):
    """Mayor entre la marca y la masa que puede quedar tras las exclusiones."""
    def ganancia(i, margen):
        # El valor buscado es max(0, margen - pérdida adicional mínima).
        if margen <= 0 or i == len(anteriores):
            return max(0, margen)
        t = anteriores[i]
        if t > len(fila):
            return margen
        costes = sorted((sum(fila[j::t]), j) for j in range(t))
        minimo = costes[0][0]
        if i + 1 == len(anteriores):
            return max(0, margen - minimo)
        if minimo == 0:
            return ganancia(i + 1, margen)
        mejor = 0
        for coste, j in costes:
            if margen - coste <= mejor:
                break
            original = fila[j::t]
            fila[j::t] = [0] * len(original)
            mejor += ganancia(i + 1, margen - coste - mejor)
            fila[j::t] = original
        return mejor

    return marca + ganancia(0, sum(fila) - marca)


def capacidad(w, b, h, p, anteriores):
    # Para índices no eliminados fijos, la masa es afín por tramos en r.
    # Probar extremos de las dos longitudes de fila y quiebres del peso.
    s = b % p
    extremos = {1, s, s + 1, p, (h - 1) % p + 1, (b - h) % p + 1}
    marca = 0
    for r in extremos:
        if r and r <= (b - r) % p + 1:  # se puede reflejar la fila
            marca = mejorar(w[r::p], anteriores, marca)
    return marca


def fijar_clases(w, b, ps, cotas, objetivo):
    """Exige un ahorro común a todas las elecciones de las primeras clases."""
    orden = sorted((i for i, p in enumerate(ps) if i >= 3 and p * 8 <= b),
                   key=lambda i: abs(30 * ps[i] - b))
    cuartas = 0

    def rama(z, i, previo):
        nonlocal cuartas
        t = ps[i]
        # z contiene ceros en los sitios de las i clases ya fijadas.
        # z[0] vale cero. Se puede incluir en la clase de residuo cero.
        base = [previo + cotas[i] - sum(z[x::t]) for x in range(t)]
        ahorro = base.copy()
        activos = [x for x in range(t) if ahorro[x] < objetivo]
        if i == 3:
            cuartas += 1
        if i >= 2:
            for j in orden:
                if not activos:
                    break
                if j <= i:
                    continue
                p, c = ps[j], cotas[j]
                inverso = pow(p, -1, t)
                filas = sorted(((sum(z[r::p]), r) for r in range(1, p + 1)),
                               reverse=True)
                maximos = [0] * t
                for valor, r in filas:
                    # Solo interesa min(c, máximo) para cada x activo.
                    if min(map(maximos.__getitem__, activos)) >= min(c, valor):
                        break
                    fila = z[r::p]
                    for x in activos:
                        if maximos[x] < c and maximos[x] < valor:
                            k = ((x - r) * inverso) % t
                            neto = valor - sum(fila[k::t])
                            if neto > maximos[x]:
                                maximos[x] = neto
                for x in activos:
                    ahorro[x] += max(0, c - maximos[x])
                activos = [x for x in activos if ahorro[x] < objetivo]
        for x in activos:
            if i == 0 and x > (b + 1 - x) % t:
                continue
            require(i < 3, f"ahorro insuficiente con q={ps[0]}, b={b}")
            nuevo = z.copy()
            nuevo[x::t] = [0] * len(nuevo[x::t])
            # Rehacer los máximos posteriores evita duplicar descuentos.
            rama(nuevo, i + 1, base[x])

    rama(w, 0, 0)
    return cuartas


def excluir(todos, q, final, tres, cinco, bloques):
    ps = [p for p in todos if q <= p <= final]
    require(ps and ps[0] == q, f"no se encontró el primo {q}")
    i = 0
    comprobados = []
    while i < len(ps):
        b = ps[i]
        h, d = b // 3, b // 16
        tope = 0 if b < tres else 3 if b < cinco else 5
        w = [0] + [d + min(x, b + 1 - x, h) for x in range(1, b + 1)]
        cotas = [capacidad(w, b, h, p, ps[:min(j, tope)])
                 for j, p in enumerate(ps[:i + 1])]
        margen = sum(w) - sum(cotas)
        if b in bloques:
            extra = bloques[b]
            require(0 <= extra < len(ps) - i, f"extremo inválido en {b}")
            objetivo = (h + d) * extra + 1 - margen
            cuartas = fijar_clases(w, b, ps[:i + 1], cotas, objetivo)
            comprobados.append((b, margen, extra, cuartas))
            i += extra + 1
        else:
            require(margen > 0, f"sin obstrucción para q={q}, b={b}")
            i += 1 + (margen - 1) // (h + d)
    return comprobados


def cotas_superiores(todos):
    once = excluir(todos, 11, 1222, 719, 1097,
                   {1109: 5, 1163: 3, 1193: 1, 1213: 1})
    excluir(todos, 13, 2236, 1409, 2111, {})
    excluir(todos, 17, 2477, 2400, 2478, {})
    require(once == [(1109, -184, 5, 140), (1163, -1329, 3, 149),
                     (1193, -2383, 1, 147), (1213, -2828, 1, 162)],
            "bloques del corte 11")


def limite_cuatro(todos):
    # Este prefijo en 1223 sobrevive a ambos descuentos.
    b = 1223
    ps = [p for p in todos if p <= b]
    h, d = b // 3, b // 16
    w = [0] + [d + min(x, b + 1 - x, h) for x in range(1, b + 1)]
    cotas = [capacidad(w, b, h, p, ps[:min(i, 5)]) for i, p in enumerate(ps)]
    for k in (3, 4):
        z = w.copy()
        for p, r in zip(ps[:k], (6, 10, 12, 5)):
            z[r::p] = [0] * len(z[r::p])
        suma = 0
        for p, c in zip(ps[k:], cotas[k:]):
            if 8 * p <= b:
                c = min(c, max(sum(z[r::p]) for r in range(p)))
            suma += c
        require(sum(z) <= suma, f"se descartó el prefijo de {k} clases")
        if k == 4:
            require(sum(z) - suma == -91, "margen del prefijo de cuatro clases")


def probar_ventanas(inicial, todos):
    m = 1867
    bajos = [p for p in todos if 2 * p <= m]
    altos = [p for p in todos if m < 2 * p and p <= m]
    grados = incidencias(inicial["n"], bajos, inicial["residuos"][:len(bajos)])
    saldo = []
    for a in range(inicial["n"] - m + 1):
        u = [x for x in range(1 + a, m + a + 1) if not grados[x]]
        k = len(u) - len(altos)
        require(len(altos) == 127 and k == (78 if a < 3 else 79),
                "número de parejas en 1867")
        saldo.append(sum(u[-k:]) - sum(u[:k]) - sum(altos[:k]))
    require(saldo == [-332] * 3 + [-577] * 3, "saldos de las ventanas de 1867")


def verificar(registros, negativo):
    require(type(registros) is list, "se esperaba una lista de testigos")
    todos = primos(TRAMOS[-1][1])
    perfiles = {1871: (282, 257, 1255, 46), 1872: (282, 257, 1255, 46),
                1873: (283, 261, 1356, 48), 2477: (363, 414, 2207, 61)}
    indice = 0
    total = 0
    for inicial, final in TRAMOS:
        inicio = inicial
        for extremo in range(inicial, final + 1):
            if extremo != final and extremo + 1 not in todos:
                continue
            require(indice < len(registros), f"falta el testigo de {extremo}")
            obj = registros[indice]
            require(type(obj) is dict and set(obj) == {"n", "q", "residuos"},
                    f"campos inválidos en testigo {indice}")
            require(type(obj["n"]) is int and obj["n"] == extremo,
                    f"se esperaba el extremo {extremo}")
            require(type(obj["q"]) is int and obj["q"] == CORTE,
                    f"corte distinto de {CORTE} en {extremo}")
            rs = obj["residuos"]
            ps = [p for p in todos if p <= extremo]
            require(type(rs) is list and len(rs) == len(ps),
                    f"se esperaban {len(ps)} residuos en {extremo}")
            for p, r in zip(ps, rs):
                require(type(r) is int and 0 <= r < p,
                        f"residuo inválido en n={extremo}, p={p}")
            if negativo and indice == 0:
                mutar(extremo, ps, rs)
            for n in range(inicio, extremo + 1):
                require(ps == [p for p in todos if p <= n],
                        f"lista incorrecta de primos en {n}")
                grados = comprueba_cobertura(n, ps, rs)
                if n in perfiles:
                    cruces = sum(d * (d - 1) // 2 for d in grados)
                    require((len(ps), sum(grados) - n, cruces, max(grados)) == perfiles[n],
                            f"perfil de grados de {n}")
                if total == 0:
                    require(all(any(x % p == r for p, r in zip(ps, rs))
                                for x in range(1, n + 1)),
                            "falló la comprobación directa del primer tamaño")
                    require(grados[906] == 46 and grados.count(1) == 1666
                            and grados.count(2) == 196 and grados.count(3) == 8,
                            "distribución de grados de 1871")
                total += 1
            inicio = extremo + 1
            indice += 1
    require(indice == len(registros), "sobran testigos")
    require(total == sum(b - a + 1 for a, b in TRAMOS), "faltan tamaños")
    require(not negativo, "la mutación pasó inadvertida")
    require(11 ** 50000 > 1871 ** 15913, "comparación del exponente")
    probar_ventanas(registros[0], todos)
    cotas_superiores(todos)
    limite_cuatro(todos)
    print(f"CONTROL_OK q={CORTE} testigos={indice} tamaños={total} huecos=0 "
          "L=11 en 1871..2236, L<=13 hasta 2477, primer_11=1223..1871")


def main():
    try:
        require(sys.argv[1:] in ([], ["--self-test"]), "opción desconocida")
        registros = json.loads(DATOS.read_text(encoding="utf-8"),
                               object_pairs_hook=diccionario)
        verificar(registros, bool(sys.argv[1:]))
    except (OSError, ValueError, RecursionError) as error:
        print(f"VIOLATION: {error}")
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
