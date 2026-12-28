#!/usr/bin/env python3
"""B-353. Contrastes exactos independientes de las ecuaciones del informe."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod


class Fallo(ArithmeticError):
    """Una igualdad o desigualdad no pasó el contraste."""


def exigir(condicion, causa, *datos):
    if not condicion:
        raise Fallo(causa, *datos)


def factores(numero):
    exigir(numero > 0, "entero positivo")
    salida = Counter()
    divisor = 2
    while divisor * divisor <= numero:
        while numero % divisor == 0:
            salida[divisor] += 1
            numero //= divisor
        divisor += 1
    if numero > 1:
        salida[numero] += 1
    return salida


def orden(numero, primo):
    exigir(numero != 0, "valoración infinita")
    exponente = 0
    while numero % primo == 0:
        exponente += 1
        numero //= primo
    return exponente


def eliminar(filas):
    """Eliminación sobre Q. Devuelve rango y producto de pivotes con signo."""
    matriz = [list(map(Fraction, fila)) for fila in filas]
    rango, producto = 0, Fraction(1)
    for j in range(len(matriz[0])):
        k = next((i for i in range(rango, len(filas)) if matriz[i][j]), None)
        if k is None:
            continue
        if k != rango:
            matriz[k], matriz[rango] = matriz[rango], matriz[k]
            producto = -producto
        pivote = matriz[rango][j]
        producto *= pivote
        for i in range(rango + 1, len(filas)):
            if matriz[i][j]:
                c = matriz[i][j] / pivote
                for l in range(j, len(matriz[i])):
                    matriz[i][l] -= c * matriz[rango][l]
        rango += 1
    return rango, producto


def determinante(matriz):
    rango, valor = eliminar(matriz)
    exigir(len(matriz) == len(matriz[0]) == rango, "menor no nulo")
    exigir(valor.denominator == 1, "integridad")
    return abs(valor.numerator)


# Diagrama de Ferrers. En la horizontal i se usan t=0,...,n_i-1 y
# los representantes (7t+1, Y_i, 7). Los tramos de abscisas son anidados.
LARGOS = (2048, 1024, 600, 424)
ALTURAS = (0, 30720, 6120, 89100)
ESTRATOS = ((0,), (1,), (2, 3))
ESCALAS = (2048, 1024, 512)


def coste(partes):
    return sum(comb(n, 2) + i * n for i, n in enumerate(partes))


def rango_grado(partes, grado):
    return sum(min(n, max(0, grado + 1 - i)) for i, n in enumerate(partes))


def grado_final(partes):
    return max((n + i - 1 for i, n in enumerate(partes)), default=-1)


def subforma(cuentas, indices):
    return tuple(cuentas[i] for i in indices if cuentas[i])


def comprobar_newton():
    # Calibración directa de rangos y del determinante de los monomios.
    casos = ((5, 4, 2, 2), (6, 1, 1, 1), (4, 3, 2, 1), (4, 4, 4, 4))
    for largos in casos:
        indices = tuple((j, i) for i, n in enumerate(largos) for j in range(n))
        puntos = [(7*j+1, ALTURAS[i], 7) for j, i in indices]
        d = grado_final(largos)
        deficit = 0
        for k in range(d + 1):
            pares = [(i, s-i) for s in range(k + 1) for i in range(s + 1)]
            matriz = [[x**i * y**j * z**(k-i-j) for i, j in pares]
                      for x, y, z in puntos]
            r = eliminar(matriz)[0]
            exigir(r == rango_grado(largos, k), "rango de Newton", largos, k)
            deficit += len(puntos) - r
        exigir(deficit == coste(largos), "coste de Newton")
        matriz = [[x**i * y**j * z**(d-i-j) for i, j in indices]
                  for x, y, z in puntos]
        diagonales = prod(factorial(j) for j, i in indices)
        verticales = prod(abs(ALTURAS[i] - ALTURAS[h])
                          for j, i in indices for h in range(i))
        esperado = 7**(d*len(puntos)-sum(i for j, i in indices)) * diagonales * verticales
        exigir(determinante(matriz) == esperado, "determinante de Newton")


def valoraciones(indices):
    # Producto de diferencias, por la diagonal de la base de Newton.
    resultado = Counter()
    for i in indices:
        n = LARGOS[i]
        for j in range(1, n):
            for q, v in factores(j).items():
                resultado[q] += (n - j) * v
        for h in indices:
            if h < i:
                for q, v in factores(abs(ALTURAS[h] - ALTURAS[i])).items():
                    resultado[q] += n * v
    resultado.pop(7, None)  # No se reduce esta carta en 7.
    return resultado


def clases(modulo):
    # Comprime los residuos de t que tienen las mismas longitudes en cada fila.
    grupos = defaultdict(list)
    for i, y in enumerate(ALTURAS):
        grupos[y % modulo].append(i)
    for filas in grupos.values():
        cortes = sorted({0, modulo, *(LARGOS[i] % modulo for i in filas)})
        for a, b in zip(cortes, cortes[1:]):
            cuentas = tuple((n + modulo - 1 - a) // modulo if i in filas else 0
                            for i, n in enumerate(LARGOS))
            if sum(cuentas) >= 2:
                yield b - a, cuentas


def recomponer(cuentas, presupuesto, cambio):
    # Desigualdad puntual de §4.3, con C_0=2. Se absorbe el último término.
    forma = subforma(cuentas, range(4))
    partes = [subforma(cuentas, indices) for indices in ESTRATOS]
    n = coste(forma)
    interno = sum(map(coste, partes))
    r = max(2, (2 * presupuesto + n - 1) // n)
    k = (24 * r - 1).bit_length() + 2
    cola = sum(sum(b) * t for b, t in zip(partes, ESCALAS))
    exigir(2 * cola <= r * n, "absorción")
    exigir(r*n <= r*(4*k*sum(forma) + 2*k*interno) + cola, "suma de déficits")
    pruebas = 0
    for grado in range(4*k, grado_final(forma)):
        s = grado if cambio == "rangos" else grado // (2*k) - 1
        defecto = sum(sum(b) - rango_grado(b, s) for b in partes)
        omitidos = sum(sum(b) for b, t in zip(partes, ESCALAS) if t > r * grado)
        exigir(sum(forma)-rango_grado(forma, grado) <= defecto+omitidos,
               "rangos", forma, grado)
        pruebas += 1
    return pruebas


def comprobar_estratos(cambio):
    m = sum(LARGOS)
    exigir(m == 4096 and 8*isqrt(m) == 512, "escala")
    presupuesto = 0
    for indices, t in zip(ESTRATOS, ESCALAS):
        forma = subforma(LARGOS, indices)
        exigir(t <= forma[0] < 2*t and grado_final(forma) <= 2*t, "estratos")
        presupuesto += t * sum(forma)
    exigir(presupuesto <= 2 * coste(LARGOS), "presupuesto")
    total = valoraciones(range(4))
    parciales = [valoraciones(indices) for indices in ESTRATOS]
    numero = cruces = solitarias = 0
    perfiles = set()
    for q in sorted(total):
        v, modulo, suma = 1, q, 0
        cargos = Counter()
        gastado = [0]*3
        while True:
            registros = list(clases(modulo))
            if not registros:
                break
            nivel = [0]*3
            for copias, cuentas in registros:
                perfiles.add(cuentas)
                numero += copias
                forma = subforma(cuentas, range(4))
                partes = [subforma(cuentas, indices) for indices in ESTRATOS]
                interno = sum(map(coste, partes))
                exigir(interno <= coste(forma), "superaditividad")
                suma += copias * coste(forma)
                for j, parte in enumerate(partes):
                    nivel[j] += copias * coste(parte)
                pago = 2*interno
                if sum(bool(b) for b in partes) > 1:
                    cruces += copias
                    solitarias += copias * int(interno == 0)
                    h = next(i for i, n in enumerate(cuentas) if n)
                    for i in range(h+1, 4):
                        if cuentas[i] and cambio != "cruces":
                            exigir((ALTURAS[i]-ALTURAS[h]) % modulo == 0, "curva")
                            cargos[h, i] += copias * cuentas[i]
                            pago += 2*cuentas[i]
                exigir(sum(forma) <= pago, "cruces", q, v, cuentas)
            for j, c in enumerate(nivel):
                exigir(v*c <= parciales[j][q], "menores", q, v, j)
                gastado[j] += (v if cambio == "apilar" else 1) * c
            modulo *= q
            v += 1
        exigir(suma == total[q], "niveles anidados", q)
        exigir(gastado == [costes[q] for costes in parciales], "apilar", q)
        for (h, i), usados in cargos.items():
            techo = LARGOS[i] * orden(ALTURAS[i]-ALTURAS[h], q)
            exigir(usados <= techo, "cargos repetidos")
    grados = sum(recomponer(c, presupuesto, cambio) for c in sorted(perfiles))
    exigir(solitarias > 0 and grados > 0, "cobertura del ensayo")
    return coste(LARGOS), presupuesto, numero, cruces, solitarias, len(perfiles), grados


def comprobar_carta_mixta(cambio):
    # Diez filas homogéneas en grado tres, ocho de ellas en la carta empleada.
    datos = []
    for q in (2, 3, 5, 7, 11):
        pasos = ((0, 0), (1, 0), (0, 1), (1, 1), (q, 0), (0, q),
                 (q+1, q+1), (q*q, q*q))
        puntos = []
        for i, (t, s) in enumerate(pasos):
            z = 1 + q*i
            x, y = z + q*t, z + q*s
            g = gcd(x, y, z)
            puntos.append((x//g, y//g, z//g))
        puntos += [(1, 0, q), (0, 1, q)]

        def evaluar(grupo, d):
            return [[x**i * y**(j-i) * z**(d-j) for j in range(d+1)
                     for i in range(j+1)] for x, y, z in grupo]

        valor = orden(determinante(evaluar(puntos, 3)), q)
        v, total, mayor = 0, 0, 0
        while True:
            v += 1
            clases_q = defaultdict(list)
            for x, y, z in puntos:
                if z % q:
                    inv = pow(z, -1, q**v)
                    clases_q[x*inv % q**v, y*inv % q**v].append((x, y, z))
            suma = 0
            for grupo in clases_q.values():
                n = len(grupo)
                if n >= 2:
                    if cambio == "colineales":
                        suma += comb(n, 2)
                    else:
                        for d in range(4):
                            rango = eliminar(evaluar(grupo, d))[0]
                            if rango == n:
                                break
                            suma += n - rango
                        exigir(rango == n, "rango de la parte")
            if not suma:
                break
            total += suma
            mayor = max(mayor, v*suma)
        exigir(mayor < total <= valor, "colineales", q, valor, total, mayor)
        datos.append((valor, total, mayor))
    return tuple(datos)


M = 10**6
PRIMOS = (3163, 3167, 3169, 3181, 3203, 3217, 3259, 3301, 3329, 3343)


def comprobar_pasos(pasos):
    exigir(len(pasos) == len(set(pasos)), "etiquetas")
    for p in pasos:
        exigir(p**12 > M**7 and p**72 < M**43, "franja", p)
        exigir(all(p % d for d in range(2, isqrt(p) + 1)), "primo", p)


def contenido(p, q):
    return gcd(*(p[i]*q[j] - p[j]*q[i] for i, j in combinations(range(3), 2)))


def comprobar_contactos(cambio):
    # Diez rectas concurrentes en x=1 con valor 1/30 y f_i(t)=(1+t)/30.
    comprobar_pasos(PRIMOS)
    puntos = [(1, p-1, 30*p) for p in PRIMOS]
    for x, y, z in puntos:
        exigir(30*(x+y) == z and gcd(x, y, z) == 1, "concurrencia")
    productos = {}
    potencias = Counter()
    for i, j in combinations(range(len(puntos)), 2):
        g = contenido(puntos[i], puntos[j])
        exigir(g == PRIMOS[j]-PRIMOS[i], "contenido")
        w = puntos[j][2] - puntos[i][2]
        exigir(g * (1 if cambio == "valor" else 30) == w, "valor")
        productos[i, j] = g
        potencias |= factores(g)
    # Otro contacto en ese sitio, ahora con e_j=2. Deja de ser regular.
    p, r = PRIMOS[:2]
    otra = (3, 2*r-3, 60*r)
    e = 1 if cambio == "cancelación" else gcd(2, 60)
    exigir(contenido(puntos[0], otra) == abs(e*r - 3*p), "cancelación")
    largo = 1+(M-1)//r
    malas = sum(gcd(60, 2+3*t)**100 > M for t in range(largo))
    exigir(0 < malas < largo, "regularidad")
    for limite in range(1, 61):
        perdidas = sum(gcd(60, 2+3*t) > limite for t in range(largo))
        tope = sum(1+(largo-1)//d for d in range(limite+1, 61) if 60 % d == 0)
        exigir(perdidas <= tope, "divisores")
    # Se calcula una sola vez la partición de la familia completa para cada q^v.
    registros = []
    for q, h in sorted(potencias.items()):
        for v in range(1, h + 1):
            m = q**v
            grupos = defaultdict(int)
            for i, (x, y, z) in enumerate(puntos):
                if z % q:
                    inv = pow(z, -1, m)
                    grupos[x*inv % m, y*inv % m] |= 1 << i
            for mascara in grupos.values():
                if mascara.bit_count() >= 2:
                    registros.append((q, mascara))
    # Dentro de cada subconjunto se rehace la lista de primos de clases grandes.
    # Todas las rectas están en un haz. El coste dual es el de una recta.
    familias = totales = cobradas = 0
    propios = [set(factores(z)) for x, y, z in puntos]
    for f in range(1, 1 << len(puntos)):
        if f.bit_count() < 2:
            continue
        familias += 1
        n = comb(f.bit_count(), 2)
        grandes = {q for q, c in registros if 3 * comb((f & c).bit_count(), 2) >= n}
        baratos = 0
        for (i, j), g in productos.items():
            pareja = (1 << i) | (1 << j)
            if pareja & f != pareja:
                continue
            totales += 1
            fuera = grandes | (set() if cambio == "carta" else propios[i])
            resto = g
            for q in fuera:
                while resto % q == 0:
                    resto //= q
            visita = prod(q for q, c in registros if c & pareja == pareja
                          and (q not in fuera or cambio == "nivel")
                          and 3 * comb((f & c).bit_count(), 2) < n)
            exigir(visita == resto, cambio or "parte visible", i, j, f, visita, resto)
            baratos += int(resto**100 <= M)
        cobradas += n - baratos
        # (15), sin logaritmos redondeados. Las parejas caras exigen más de M^(1/100).
        disponible = prod(q**comb((f & c).bit_count(), 2) for q, c in registros
                          if 3 * comb((f & c).bit_count(), 2) < n)
        exigir(disponible**100 >= M**(n-baratos), "peso de clases")
    exigir(0 < cobradas < totales, "partes del módulo")
    marcas = sum(2 for i, j in productos) if cambio == "sitio" else len(puntos)
    exigir(marcas == len({i for pareja in productos for i in pareja}), "sitio")
    return familias, totales, cobradas, len(productos), marcas, malas


def cota_columnas(m, d):
    return sum(k // d for k in range(m))


def comprobar_cubicas(cambio):
    # G=Y³-XZ², T=Y-X. El mismo determinante se usa en dos primos.
    r = 8
    a, b = 29, 31
    j = 3*r
    puntos = []
    for i in range(j):
        s = (-1, 0, 1)[i % 3] if i < 23 else 2
        t = (-1, 0, 1)[i % 3] if i < 21 else i-19
        u, v = s + a*(i//3), t + b*(i//3)
        w = u + a*a*((v-u)*pow(a*a, -1, b*b) % (b*b))
        puntos.append((w**3, w, 1))
    base = [(h, k) for k in range(3) for h in range(r+1-k)]
    exigir(len(base) == j, "dimensión cúbica")
    delta = determinante([[x**h * y**k * z**(r-h-k) for h, k in base]
                          for x, y, z in puntos])
    valores = []
    for q, m in ((a, 23), (b, 21)):
        usados = sum((y-x) % q == 0 for x, y, z in puntos)
        exigir(usados == m, "recta modular")
        filas = j if cambio == "filas" else usados
        exigir(orden(delta, q) == cota_columnas(filas, 3), "filas", q)
        valores.append(orden(delta, q))
    # G=X²(Y+2X)-29Z³, T=Y+2X. La reducción contiene precisamente el factor que se evita.
    puntos = [(t**3, a-2*t**3, t*t) for t in range(1, j+1)]
    for x, y, z in puntos:
        exigir(x*x*(y+2*x) == a*z**3 and z % a and (y+2*x) % a == 0, "cúbica")
    base = [(h, k) for h in range(r+1) for k in range(r+1-h) if h < 2 or k == 0]
    delta = determinante([[x**h * y**k * z**(r-h-k) for h, k in base]
                          for x, y, z in puntos])
    real = orden(delta, a)
    if cambio == "factor":
        exigir(real >= cota_columnas(j, 3), "factor")
    exigir(real < j*j//6-j, "pérdida al admitir el factor")
    for sitio in range(2, 400, a):
        valor = 2+sitio if cambio == "signo" else 2-sitio
        exigir(valor % a == 0, "signo")
    return tuple(valores), real, cota_columnas(j, 3)


# Tres certificados para las mismas semillas. Se limitan las marcas a los
# contactos recuperados a partir de las parejas aquí indicadas.
DATOS = ((3163, 6), (3167, 12), (3527, 1160), (3623, 1561),
         (3331, 1761), (3313, 697), (3463, 1962), (3673, 649),
         (3733, 945), (3719, 3675), (3203, 1592))
PARES_A = [(i, k) for k in (2, 3, 4) for i in (0, 1)] + [(2, 3), (2, 4)]
PARES_B = PARES_A[:4] + [(2, 3), (1, 4), (2, 4), (3, 4)]


def encuentros(datos, pares):
    visitas = []
    for i, j in pares:
        p, c = datos[i]
        r, d = datos[j]
        x = c+p*((d-c)*pow(p, -1, r) % r)
        exigir(1 <= x <= M < p*r and (x-d) % r == 0, "encuentro")
        visitas.append(x)
    return visitas


def matriz_contactos(datos, sitios, q, pares):
    filas = []
    for (i, j), x in zip(pares, sitios):
        fila = [0]*10
        for k, signo in ((i, 1), (j, -1)):
            p, c = datos[k]
            inicial = next(t for t in range(q) if (c+t*p) % q == 0)
            x_prima, residuo = divmod(x, q)
            c_prima = 1+((c-q)*pow(q, -1, p) % p)
            t_prima, resto = divmod(x_prima-c_prima, p)
            exigir(not (residuo or resto) and 1 <= x_prima <= M//q, "restricción")
            exigir(x == c + p*(inicial + q*t_prima), "índices")
            fila[2*k], fila[2*k+1] = signo, signo*t_prima
        filas.append(fila)
    return filas


def menor_cramer(filas, semilla):
    columnas = [h for h in range(10) if h not in (0, 2*semilla+1)]
    return determinante([[fila[k] for k in columnas] for fila in filas])


def contrastar_tres(datos, sitios, menos, omitida, cambio, pares):
    """Un contacto entre auxiliares menos. Se obtiene dimensión tres por Cramer."""
    normalizar = [[int(i == j) for j in range(10)] for i in (0, 1, 3)]
    sistema = menos + normalizar
    determinante(sistema)
    # Fijo u_0=0, v_0=v_1=1 y multiplico toda la solución por el determinante.
    vector = []
    for j in range(10):
        matriz = [fila[:j]+[int(i >= 8)]+fila[j+1:] for i, fila in enumerate(sistema)]
        rango, valor = eliminar(matriz)
        exigir(rango < 10 or valor.denominator == 1, "integridad de Cramer")
        vector.append(0 if rango < 10 else valor.numerator)
    exigir(all(sum(x*y for x, y in zip(fila, vector)) == 0 for fila in menos),
           "solución local")
    dual = []
    for i, (p, c) in enumerate(datos):
        u, v = vector[2*i:2*i+2]
        exigir(v % p, "verticalidad")
        dual.append((v, p*u-c*v, p))
    exigir(len({Fraction(v, p) for v, _, p in dual}) == len(datos), "pendientes")
    vecinos = [[] for fila in datos]
    for k, ((i, j), x) in enumerate(zip(pares, sitios)):
        if k != omitida:
            vecinos[i].append((j, x))
            vecinos[j].append((i, x))
            a, _, p = dual[i]
            b, _, r = dual[j]
            exigir(contenido(dual[i], dual[j]) == abs(a*r-b*p), "contenido local")
    ternas = 0
    for i, fila in enumerate(vecinos):
        p = datos[i][0]
        for (u, x), (v, y), (w, z) in combinations(fila, 3):
            (b, a, r), (d, c, s), (f, e, t) = (dual[k] for k in (u, v, w))
            # Resto la primera ancla y limpio el denominador común rst.
            a1, b1 = c*r*t-a*s*t, d*r*t-b*s*t
            c1, d1 = e*r*s-a*s*t, f*r*s-b*s*t
            h, l = (y-x)//p, (z-x)//p
            coef = b1+d1 if cambio == "cuádrica" else b1-d1
            exigir((a1+b1*x)*l-(c1+d1*x)*h+coef*p*h*l == 0, "cuádrica")
            g = gcd(h, l)
            exigir((a1+b1*x) % (h//g) == (c1+d1*x) % (l//g) == 0, "divisibilidad")
            ternas += 1
    return ternas


def comprobar_certificados(cambio):
    comprobar_pasos([p for p, c in DATOS])
    completos, soportes, reducidos = [], [], []
    pruebas = ternas = 0
    usados = set()
    for base, pares in ((2, PARES_A), (5, PARES_A), (8, PARES_B)):
        etiquetas = (0, 1, base, base+1, base+2)
        datos = [DATOS[i] for i in etiquetas]
        sitios = encuentros(datos, pares)
        exigir(len(set(sitios)) == 8 and not (set(sitios) & usados), "disjunción")
        usados.update(sitios)
        modulos = gcd(*(x-sitios[0] for x in sitios))
        exigir(modulos == 6 and all(x % 6 == 0 for x in sitios), "restricciones múltiples")
        for (i, j), x in zip(pares, sitios):
            soportes.append((etiquetas[i], etiquetas[j], x))
        for q in (1, 2, 3, 6):
            filas = matriz_contactos(datos, sitios, q, pares)
            p, r = datos[0][0], datos[1][0]
            menores = [menor_cramer(filas, i) for i in range(len(datos))]
            m = menores[0]
            g = gcd(*menores)
            exigir(all(valor == g*paso for valor, (paso, _) in zip(menores, datos)),
                   "Cramer")
            abscisas = [[entrada for a in fila[::2] for entrada in (a, a*(x//q))]
                        for fila, x in zip(filas, sitios)]
            primo_producto = prod(paso for paso, _ in datos)
            exigir(menor_cramer(abscisas, 0) == g*primo_producto, "abscisas")
            if cambio == "producto":
                exigir(m % primo_producto == 0, "producto")
            if q == 6:
                reducidos.append(g)
            if q == 1:
                completos.append(m)
            factor = q**3 if cambio == "compresión" else q**4
            exigir(completos[-1] == factor*m, "compresión")
            # Una ecuación menos restaura exactamente un grado de libertad.
            pendiente = [[0, r, 0, -p, 0, 0, 0, 0, 0, 0]]
            for omitida in range(len(filas)):
                menos = filas[:omitida] + filas[omitida+1:]
                rango = eliminar(menos)[0]
                ampliado = eliminar(menos + pendiente)[0]
                exigir((rango, ampliado) == (7, 8), "minimalidad")
                if cambio == "incompleto":
                    exigir(rango == ampliado, "incompleto")
                if q == 1 and omitida >= 6:
                    ternas += contrastar_tres(datos, sitios, menos, omitida, cambio, pares)
                pruebas += 1
    # Todos los sitios tienen dos etiquetas. Cada una envía y recibe una flecha.
    vecinos = [dict() for fila in DATOS]
    for i, j, x in soportes:
        vecinos[i][j] = vecinos[j][i] = x
    destinos = set(vecinos[0]) & set(vecinos[1])
    exigir(len(destinos) == 8, "visitantes")
    for i, v in enumerate(vecinos):
        cuenta = sum(len(v.keys() & w.keys()) for j, w in enumerate(vecinos) if i != j)
        exigir(cuenta == sum(len(vecinos[j])-1 for j in v), "doble cuenta")
    # En el paso desde las dos semillas afines el punto dual tiene multiplicidad dos.
    b = 0 if cambio == "repetición" else 2
    exigir(len(destinos)*(2-b) <= 2, "repetición")
    pesos = sum(p*p*6*comb(len(v), 3) for (p, _), v in zip(DATOS, vecinos))
    enumerados = 0
    for i, v in enumerate(vecinos):
        for j, k, h in combinations(v, 3):
            exigir(len({v[j], v[k], v[h]}) == 3, "sitios distintos")
            enumerados += 6 * DATOS[i][0]**2
    exigir(pesos == enumerados, "peso")
    exigir((ternas, pruebas) == (28, 96), "seis subsistemas")
    return tuple(completos), tuple(reducidos), len(usados), pruebas, ternas, pesos


def comprobar_margenes(cambio):
    a, b = Fraction(4, 7), Fraction(3, 5)
    epsilon = Fraction(1, 100)
    t = Fraction(19, 50)
    exponente = b-a+3*epsilon+epsilon*(1+epsilon)+b*(1+3*epsilon)/2
    exigir(exponente < t and 1-b-t > epsilon/4, "ahorro")
    exigir(2*(1-b)+100*epsilon/4 > 1, "crecimiento")
    for d in (1, 10**12, 10**90):
        theta = epsilon/(7*(2*d+1))
        exigir((1+2*theta)*(1-3*theta) < 1 and (2*d+1)*3*theta < epsilon/2,
               "lista")
    for w in (Fraction(43, 72), b-Fraction(1, 10**27), b-Fraction(1, 10**90)):
        xi = min(Fraction(1, 1000), (3-5*w)/4)
        veces = -(-xi.denominator // xi.numerator)
        exigir(2*xi < 3-5*w and 5*xi/4 < epsilon/2, "pérdidas locales")
        if cambio == "pasos":
            veces //= 2
        exigir(2*(1-w)+veces*xi/4 > 1, "pasos")
    exigir(sum(Fraction(1, factorial(j)) for j in range(6)) > Fraction(19, 7),
           "extremo inferior")
    exigir(Fraction(4, 11)*(1-Fraction(1, 640)) > Fraction(9, 25), "traslado")
    return str(t-exponente), str(1-b-t-epsilon/4)


PRUEBAS = (
    (comprobar_estratos, ("apilar", "cruces", "rangos")),
    (comprobar_carta_mixta, ("colineales",)),
    (comprobar_contactos, ("valor", "cancelación", "carta", "nivel", "sitio")),
    (comprobar_cubicas, ("filas", "factor", "signo")),
    (comprobar_certificados, ("incompleto", "compresión", "repetición", "cuádrica", "producto")),
    (comprobar_margenes, ("pasos",)),
)


def principal():
    opciones = ArgumentParser()
    opciones.add_argument("--self-test", action="store_true")
    adverso = opciones.parse_args().self_test
    comprobar_newton()
    resultados = [prueba("") for prueba, _ in PRUEBAS]
    if not adverso:
        print("CONTROL_OK", *resultados)
        return 0
    detectadas = []
    for prueba, cambios in PRUEBAS:
        for cambio in cambios:
            try:
                prueba(cambio)
            except Fallo as error:
                exigir(error.args[0] == cambio, "causa inesperada", cambio, error)
                detectadas.append(cambio)
            else:
                raise RuntimeError(f"No se detectó {cambio}")
    print("VIOLATION:", ", ".join(detectadas))
    return 10


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Fallo as fallo:
        raise SystemExit(f"Error en el contraste independiente {fallo}") from fallo
