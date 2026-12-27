"""B-261. Cuadros antes de las palabras, dos centros y el contraste afín."""
from collections import Counter
from itertools import combinations, product
from math import isqrt
from sys import argv


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(n):
    # Corte exacto 46/125 = 0,368.
    umbral = n**46
    return [p for p in range(2, n + 1)
            if p**125 > umbral and all(p % i for i in range(2, isqrt(p) + 1))]


def juego(mutante):
    """Solo pesa (7,13). El presupuesto a=0 admite a lo sumo dos cuadros."""
    n, p, q = 138, 7, 13
    intervalo = range(1, n + 1)
    etiquetas = primos(n)
    grados = {x: sum(x % r == 0 for r in etiquetas) for x in intervalo}
    ks = list(product(range(1, 6), range(1, 4)))
    saltos = range(1 - n, n)
    perdida = {}
    dobles_p = [y for y in intervalo if not y % p and grados[y] > 1]
    dobles_q = [y for y in intervalo if not y % q and grados[y] > 1]
    for k, l in ks:
        # Una letra, centros encontrados desde sus apariciones simples.
        def centros(r, paso):
            return {y - paso*r for y in intervalo
                    if y > paso*r and y % r == 0 and grados[y] == 1}

        a, b = centros(p, k), centros(q, l)
        exigir(a and b and p in etiquetas and q in etiquetas, "filas vacías")
        pares = Counter(y - x for x in a for y in b)
        exigir(not pares[k*p] and not pares[-l*q], "alineación", k, l)
        perdida[k, l] = {}
        for h in saltos:
            base = {x for x in range(p, n+1, p) if x+h in intervalo and not (x+h) % q}
            borde = {x for x in base if x+k*p > n or x+h+l*q > n}
            izq = {y-k*p for y in dobles_p if y-k*p in intervalo
                   and y-k*p+h in intervalo and not (y-k*p+h) % q}
            der = {z-l*q-h for z in dobles_q if z-l*q in intervalo
                   and z-l*q-h in intervalo and not (z-l*q-h) % p}
            exigir(base - (izq | der | borde) == {x for x in a if x+h in b},
                   "trasposición", k, l, h)
            exigir(len(base) - len(izq | der | borde) == pares[h], "cargos", k, l, h)
            perdida[k, l][h] = abs(p*q*pares[h] - (n - abs(h)))

    # Cálculo literal de max_H min_k max_h, incluido el caso de un solo cuadro.
    filas = list(perdida.values())
    uno = max(min(f[h] for f in filas) for h in saltos)
    adaptable = min(max(f.values()) for f in filas)
    if mutante:
        # La familia puede depender de la respuesta k. Basta elegir un cuadro.
        dos = adaptable
    else:
        dos = max(uno, max(min(max(f[h], f[g]) for f in filas)
                           for h, g in combinations(saltos, 2)))

    # Certificado de cobertura de las 15 respuestas, sin optimizar la matriz.
    def mascara(h, t):
        return sum(1 << i for i, f in enumerate(filas) if f[h] >= t)

    todas = (1 << len(filas)) - 1
    exigir(mascara(-14, 124) | mascara(8, 124) == todas, "cuadros testigo")
    malas = {mascara(h, 125) for h in saltos}
    exigir(all(a | b != todas for a, b in product(malas, repeat=2)), "tope 124")
    exigir(dos == 124, "orden de cuadros n=138, obtenido", dos, "certificado", 124)
    exigir(uno == 103 and adaptable == 135, "variantes", uno, adaptable)
    exigir(min(max(f[h] for h in (1, 2, 3)) for f in filas) == adaptable,
           "tres cuadros")
    return uno, dos, adaptable


def energia():
    """Calcula (7) por períodos, incluso con las coordenadas del segundo extremo."""
    p = 7
    casos = coincidencias = 0
    for q in (11, 13, 17):
        for h in (-29, 0, 7, 38):
            for largo in range(1, 7):
                for K in combinations((-28, -11, -1, 0, 1, 2, 16, 23), largo):
                    M = len(K)
                    for escala in (1, -3*p):
                        filas = [sum((3+p*t+h+escala*k) % q == 0 for k in K)
                                 for t in range(q)]
                        col = sum((x-y) % q == 0 for x, y in product(K, repeat=2))
                        exigir(sum(filas) == M, "media", q, h, K)
                        exigir(sum((q*u-M)**2 for u in filas) == q*q*col-q*M*M,
                               "energía", q, K, escala)
                        casos += 1
                        coincidencias += int(col > M)
    exigir(0 < coincidencias < casos, "dos tipos de diferencias")
    return casos, coincidencias


def dos_centros():
    """Una asignación completa, con dos sitios protegidos y su alteración."""
    n, p, q, d = 6007, 29, 31, 3
    intervalo = range(1, n+1)
    etiquetas = primos(n)
    raices = {1, 1 + 4*p*q}
    letras = {x + j*d*r for x in raices for r in (p, q) for j in range(1, 7)}
    filas = {}
    for r in etiquetas:
        resto = 1 if r in (p, q) else min(set(range(r)) - {y % r for y in letras})
        filas[r] = set(range(resto or r, n+1, r))
    grado = Counter(x for fila in filas.values() for x in fila)
    exigir(len(letras) == 24 and all(grado[x] == 1 for x in letras), "protección")

    def palabras(r, sitios, gr):
        unicos = {x for x in sitios if gr[x] == 1}
        # La prueba de palabra recorre TODOS los centros, también fuera de la fila.
        return {x for x in intervalo if all(x + j*d*r in unicos for j in range(1, 7))}

    zp = palabras(p, filas[p], grado)
    zq = palabras(q, filas[q], grado)
    exigir(zp & zq == raices and zp <= filas[p] and zq <= filas[q], "raíces")
    # Una inyección por pareja y salto. Los bordes se pagan por separado.
    vivos = recortes = 0
    for h in range(1-n, n):
        base = {x for x in filas[p] if x+h in filas[q]}
        buenas = {x for x in zp if x+h in zq}
        exigir(abs(p*q*len(base) - (n-abs(h))) < p*q, "CRT", h)
        exigir(buenas <= base, "orden de indicadores", h)
        for u in (-p*q, 4*p*q):
            dentro = {x for x in base if x+u in intervalo and x+h+u in intervalo}
            exigir(dentro == {x for x in base if x+u in base}, "paso", h, u)
            repetidas = {x for x in buenas if x+u in buenas}
            exigir(len(dentro - repetidas) <= 2*len(base - buenas), "inyección", h, u)
            exigir(len(base - dentro) <= abs(u)//(p*q), "recorte", h, u)
            vivos += len(repetidas)
            recortes += len(base - dentro)
    exigir(vivos and recortes, "dos tipos de términos")
    # Mover dos aciertos simples de p a huecos conserva las intersecciones exactas.
    retirados = {x + d*p for x in raices}
    huecos = [x for x in intervalo if not grado[x]]
    nueva = (filas[p] - retirados) | set(huecos[:2])
    otros = grado.copy()
    otros.subtract(retirados)
    otros.update(huecos[:2])
    exigir(len(nueva) == len(filas[p]), "tamaño")
    for r in etiquetas:
        if r != p:
            exigir(nueva & filas[r] == filas[p] & filas[r], "intersección", r)
    despues = palabras(p, nueva, otros) & palabras(q, filas[q], otros)
    exigir(not despues, "quedó una doble palabra", despues)
    return len(etiquetas), len(raices), len(despues), vivos, recortes


def modelo_afin():
    """Versión completa en dimensión dos sobre F_3 con reparación de parejas."""
    q = 3
    campo = range(q)
    sitios = list(product(campo, repeat=7))
    nombres = list(product((1, 2), campo, campo))
    incidencias = {}
    for x in sitios:
        u, v, w, a, b, y, z = x  # U=(u,0), V=(v,w), W=(a,b)
        nombres_x = set()
        for t in (1, 2):
            c, e = (u+t*v+t*t*a) % q, (t*w+t*t*b) % q
            if (y+t*z - c*b + e*a) % q == 0:
                nombres_x.add((t, c, e))
        incidencias[x] = nombres_x
    simples = {r: {x for x in sitios if incidencias[x] == {r}} for r in nombres}
    originales = {r: {x for x in sitios if r in incidencias[x]} for r in nombres}
    nuevas = {r: fila.copy() for r, fila in originales.items()}
    libres = iter(x for x in sitios if not incidencias[x])
    altas = 0
    for r, s in combinations(nombres, 2):
        comun = originales[r] & originales[s]
        exigir(len(comun) == (0 if r[0] == s[0] else q), "pareja afín", r, s)
        if r[0] == s[0]:
            for _ in campo:
                x = next(libres)
                for t in (r, s):
                    nuevas[t].add(x)
                    nuevas[t].remove(min(simples[t] & nuevas[t]))
                altas += 1
    grado = Counter(x for fila in nuevas.values() for x in fila)
    exigir(all(len(nuevas[r] & nuevas[s]) == q for r, s in combinations(nombres, 2)),
           "reparación de parejas")
    # Cada punto que lanza una letra tras la reparación era simple antes.
    candidatos = Counter()
    for r in nombres:
        t, c, e = r
        finales = {x for x in nuevas[r] if grado[x] == 1}
        exigir(len(nuevas[r]) == q**4 and finales <= simples[r], "cuota", r)
        direccion = (0, t, 0, -1, 0, 0, e*pow(t, -1, q))
        origenes = set()
        for j in campo:
            def previos(fila):
                return {tuple((a - j*d) % q for a, d in zip(x, direccion)) for x in fila}

            exigir(previos(originales[r]) == originales[r], "dirección de fila", r, j)
            exigir(previos(simples[r]) == simples[r], "dirección simple", r, j)
            origenes.update(previos(finales))
        candidatos.update(origenes)
    exigir(max(candidatos.values()) == 1, "conflicto de colores")
    return altas, sum(d*(d-1) for d in grado.values()), len(candidatos)


if __name__ == "__main__":
    if argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    print("CONTROL_OK", juego(bool(argv[1:])), energia(), dos_centros(), modelo_afin())
