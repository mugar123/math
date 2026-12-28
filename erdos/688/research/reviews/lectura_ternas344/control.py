#!/usr/bin/env python3
"""Lectura B-344. Contrastes finitos independientes, por enteros y racionales."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod
import sys


def comprobar(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primo(q):
    return q >= 2 and all(q % k for k in range(2, 1 + isqrt(q)))


def celda(m, q, c):
    return range(c, m + 1, q)


def techo(m, q):
    return (m + q - 1) // q


def banda(m, a, b):
    # Extremos por potencias enteras. a y b son cotas auxiliares de búsqueda.
    inferior, superior = m**583, m**590
    comprobar(a**1000 < inferior < superior < b**1000, "extremos auxiliares", m)
    return [q for q in range(a, b + 1) if primo(q) and inferior < q**1000 <= superior]


def constantes():
    a, b, u, v = map(F, ("0.583", "0.590", "0.3679", "0.3682"))
    x = F(7, 583)
    bajo = sum((-1)**(j + 1) * x**j / j for j in range(1, 7))
    alto = bajo + x**7 / 7
    comprobar(F("0.011935") < bajo < alto < F("0.011936"), "serie alternada", bajo, alto)
    comprobar(sum(1 / F(factorial(i)) for i in range(9)) * u > 1, "1/e")
    comprobar(sum(F("0.7")**i / factorial(i) for i in range(5)) > 2, "log 2")
    comprobar(2*b - 1 == F("0.180") and (3*b - 1)/2 == F("0.385"), "tasas")
    comprobar(F(1, 4) + 2*alto < 1 and (1-alto)/2 > F(1, 3), "cuota de ternas")
    comprobar(2 * (600-160)**2 > 600**2 and 48 < 49 and 21 < 100, "series")
    comprobar(b-F("0.429")+1-a == F("0.578") < F("0.580"), "completar")
    comprobar(1+b-12*(2*a-1) == -F("0.402") and 2*(1-a) < 1, "coloración")
    diferencias = (a*(1-v)-v, F(3, 8)-b*(1-u), (a-F("0.19"))*(1-v)-F("0.24"),
                   F("0.409")*(1-v)-F("0.258"))
    comprobar(min(diferencias) > 0 and u < v and 3*v > 1, "índices")
    # Escala de millonésimas en el cálculo de la máscara.
    comprobar(10 * 12000 < 347**2, "signos")
    margen = (4900-349)**2 - 4*12001*(F(24, 1000) + F(6, 5)*348 + 1)
    comprobar(margen > 0 and 10+2*4900 < 10000 and 11900-2*4900-1200-1 > 800,
              "predicción", margen)
    z = F(11900-400, 10**6)
    comprobar(z-z*z/2 > F("0.0114"), "variante del lector")
    return tuple(int(10**7*d) for d in diferencias), str(margen)


def pesos(m, verdaderas):
    return Counter((i, x) for q, (i, c) in verdaderas.items() for x in celda(m, q, c))


def dos_cuadrados():
    # Dos cuadrados comparten exactamente un sitio de grado cuatro.
    m = 150
    verdad = {}
    for bajos, altos in [((1, 3), (104, 110)), ((1, 7), (90, 138))]:
        for i, x in enumerate(bajos):
            for j, y in enumerate(altos):
                q = y-x
                comprobar(primo(q) and q not in verdad and list(celda(m, q, x)) == [x, y],
                          "cuadrado", q)
                verdad[q] = (i ^ j, x)
    d = pesos(m, verdad)
    comprobar(d[0, 1] == d[1, 1] == 2 and all(d[i, x] == d[1-i, x] for i, x in d),
              "balance")
    parejas = defaultdict(list)
    for q, (i, c) in verdad.items():
        for x in celda(m, q, c):
            parejas[i, x].append(q)
    escenarios = 0
    for invertir in (0, 1):
        espejo = {}
        for (i, x), qs in parejas.items():
            if i:
                continue
            otros = parejas[1, x][::1-2*invertir]
            for p, q in zip(qs, otros):
                espejo[p, x], espejo[q, x] = q, p
        for lado in (0, 1):
            usadas = []
            for q, (i, c) in verdad.items():
                if i == lado:
                    p, r = espejo[q, c], espejo[q, c+q]
                    comprobar(p != r and verdad[p][0] == verdad[r][0] != i, "terna", q)
                    usadas += [(p, c), (q, c), (q, c+q), (r, c+q)]
            comprobar(len(usadas) == len(set(usadas)) == 16 and set(usadas) == set(espejo),
                      "disjunción", lado)
            escenarios += 1
    return m, verdad, d, escenarios


def lotes():
    # La tercera y la cuarta filas son cortas y tienen longitudes distintas.
    m = 41
    datos = {7: (0, 3), 11: (1, 3), 13: (0, 13), 17: (1, 17)}
    r, h = len(datos), 2
    ell = (2*m-1).bit_length()
    pasos = h*ell
    lq = {q: techo(m, q) for q in datos}
    lmin = min(lq.values())
    comprobar(len({len(celda(m, q, c)) for q, (_, c) in datos.items()}) >= 3, "longitudes")
    comprobar(all(p*q > m for p, q in combinations(datos, 2)), "unicidad")
    limite, k = F(h*r, lmin), techo(h*h*r, lmin)
    n0 = 4*m**3 * (2*(1+h*r))**pasos
    opciones = {(q, i, c): tuple(celda(m, q, c)) for q in datos for i in range(2)
                for c in range(1, q+1)}
    w = {j: F(1, 2*j[0]) for j in opciones}
    d = pesos(m, datos)
    omitidas = verificadas = redondeadas = 0
    # Primeras dos tandas extremas, después calendarios no uniformes.
    acumulado = Counter()
    for t in range(1, pasos+1):
        b = Counter()
        for j, xs in opciones.items():
            for x in xs:
                b[j[1], x] += w[j]
        for j in b:
            acumulado[j] += b[j] / pasos
        tabla, normas = {}, Counter()
        calendario = [7]*k if t == 1 else [11]*k if t == 2 else [
            tuple(datos)[(s*s+s*t+t) % r] for s in range(k)]
        for j, xs in opciones.items():
            q, i, c = j
            valores = {}
            den = lambda x: F(1, h)+b[i, x]
            for p, (lado, clase) in datos.items():
                importe = F(r, lq[q])*sum((1 / den(x) for x in xs
                                           if lado != i and (x-clase) % p == 0), F())
                if p == q and importe > limite:
                    omitidas += 1
                valores[p] = importe if p != q else F()
            z = sum((d[1-i, x] - (datos[q] == (1-i, c))) / den(x) for x in xs)/lq[q]
            comprobar(sum(valores.values()) == r*z and max(valores.values()) <= limite,
                      "media de (3)", t, j)
            if t == 1:
                # Dos consultas usan la misma tanda. La igualdad no exige
                # independencia entre una opción y la siguiente.
                ys = [(valores[p]+valores[s])/2 for p, s in product(datos, repeat=2)]
                var = sum((a-z)**2 for a in ys)/r**2
                residuo = sum((a-z)/(1+a) for a in ys)/r**2
                error = sum((a-z)**2 / ((1+a)*(1+z)) for a in ys)/r**2
                comprobar(residuo == -error and error <= var/(1+z) <= limite/2, "(5)", j)
                verificadas += len(ys)
            normas[q] += w[j]*z
            tabla[j] = w[j]*(1 + sum(valores[p] for p in calendario)/k)
        izquierda = sum(lq[q]*normas[q] for q in datos)
        derecha = sum(b[i, x]*d[1-i, x]/(F(1, h)+b[i, x]) for i, x in b)
        comprobar(izquierda <= derecha <= sum(d.values()) <= sum(lq.values()), "(4)")
        for q in datos:
            js = sorted(j for j in opciones if j[0] == q)
            total = sum(tabla[j] for j in js)
            exactos = [tabla[j]/total for j in js]
            enteros = [int(a*n0) for a in exactos]
            resto = n0 - sum(enteros)
            comprobar(0 <= resto < len(js), "resto")
            for pos, (j, e) in enumerate(zip(js, exactos)):
                w[j] = F(enteros[pos]+(pos < resto), n0)
                comprobar(e*2*m*(2*(1+h*r))**t >= 1 and
                          abs(w[j]-e)*2*m*m <= e and w[j] > 0, "redondeo numérico", j)
                redondeadas += int(w[j] != e)
            comprobar(sum(w[j] for j in js) == 1, "masa residual")
    s = {x for x in range(1, m+1) if 2*(acumulado[0, x]+acumulado[1, x]) >= 1}
    coste = sum(abs(d[j]-acumulado[j]) for j in acumulado)
    elegidas = [min((set(celda(m, q, c)) for c in range(1, q+1)),
                    key=lambda a: (len(a-s), min(a))) for q in datos]
    comprobar(len(set.union(*elegidas)) <= len({x for _, x in d})+2*coste, "(10)")
    comprobar(omitidas > 0 and redondeadas > 0, "pruebas no discriminantes")
    return verificadas, omitidas, redondeadas, len(s), len(set.union(*elegidas))


def marcas():
    m, q = 145, 13
    fila = list(celda(m, q, 1))
    ll = techo(m, q)
    comprobar(ll == 12 and len(fila) == ll, "fila de (15)")
    visitas = [0]*4 + [2]*3 + [5]*2 + [9]
    ps = [17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    for p, lugar in zip(ps, visitas):
        c = 1 + (fila[lugar]-1) % p
        comprobar(set(celda(m, p, c)) & set(fila) == {fila[lugar]}, "visita única")
    theta, v = F(2, 7), F(5, 2)
    d = Counter(visitas)
    g = {j: F(1+j % 4, 4) for j in d}
    total = [F(), F()]
    sim = [F(), F()]
    uno = dos = F()
    # Pesos de probabilidad enteros hasta la última división.
    for bits in product(range(2), repeat=len(ps)):
        n = sum(bits)
        num = 2**n * 5**(len(ps)-n)
        marca = Counter(a for a, b in zip(visitas, bits) if b)
        y = sum(g[j]*marca[j] for j in d)/theta/ll
        yy = y + sum(g[j]*marca[j]*(marca[j]-1) for j in d)/theta**2/ll
        for r, z in enumerate([y, yy]):
            total[r] += num*z
            sim[r] += num*z*z
        # Falsación de la elección tardía del peso G en una misma consulta.
        uno += num*sum(marca.values())/theta
        dos += num*sum(d[j] for j in marca)
    masa = 7**len(ps)
    for r in range(2):
        qr = sum(g[j]*d[j]**(r+1) for j in d)/ll
        var = sum(g[j]**2 * (z*v if r == 0 else
                             z*(2*z-1)**2*v + 2*z*(z-1)*v**2)
                  for j, z in d.items()) / ll**2
        comprobar(total[r] == qr*masa and sim[r] == (var+qr**2)*masa, "(14)", r)
        a = var/(1+qr)**2
        if r == 0:
            comprobar(a*ll <= v, "cota lineal")
        else:
            b = a - 2*v**2/ll
            comprobar(b <= 0 or ll*b*b <= 16*v*v, "cota cúbica")
    comprobar(uno == masa*len(ps) and dos < uno, "sesgo adaptativo")
    return 2**len(ps), str(F(uno-dos, masa))


def atenuacion():
    # Las entradas de la tabla son extremas, pero respetan el error permitido.
    m, k = 240, 2
    ps = [p for p in range(17, 108) if primo(p)]
    r = len(ps)
    d = Counter(x for i, p in enumerate(ps) for x in celda(m, p, 1+(i >= 13)))
    h = sum(techo(m, p) for p in ps)
    tabla = {}
    for i, p in enumerate(ps):
        for c in range(1, p+1):
            t = {x: (d[x]-(c == 1+(i >= 13)))**2 for x in celda(m, p, c) if d[x]}
            if t:
                tabla[p, c] = t

    def valor(j, g):
        return sum((g[x]*w for x, w in tabla[j].items()), F()) / techo(m, j[0])

    def estimado(j, g, n):
        w = valor(j, g)
        if not w:
            return w
        signo = 1 if (sum(j)+n) % 2 else -1
        return max(F(), w + signo*(1+w)/32)

    def z(g):
        return sum(g[x]*d[x]**2 for x in d)

    g = {x: F(1) for x in range(1, m+1)}
    umbral = k*k
    while umbral < r*r:
        umbral *= 2
    pasos = []
    while umbral >= k*k:
        comprobar(z(g)**2 <= 9*umbral*h*h, "entrada de etapa")
        lista = [j for j in tabla if estimado(j, g, 0) >= umbral]
        while lista:
            masa = sum(techo(m, p) for p, _ in lista)
            conteo = Counter(x for p, c in lista for x in celda(m, p, c))
            comprobar(max(conteo.values()) <= r, "demasiadas clases")
            for n in range(4*r+1):
                lam = F(n, 4*r)
                nuevo = {x: g[x]*(1-lam)**conteo[x] for x in g}
                consulta = {j: estimado(j, nuevo, n) for j in lista}
                pasa = sum(techo(m, j[0]) for j in lista if 4*consulta[j] >= umbral)
                if 2*pasa <= masa:
                    break
                previo = nuevo
            comprobar(2 <= n <= 4*r and 2*pasa <= masa, "búsqueda de lambda")
            peso_previo = sum(techo(m, j[0]) for j in lista if 8*valor(j, previo) >= umbral)
            comprobar(2*peso_previo > masa, "certificación por lambda anterior")
            perdida = sum(g.values()) - sum(nuevo.values())
            comprobar(perdida <= lam*masa and 32*(z(g)-z(nuevo)) >= lam*masa*umbral,
                      "descenso de (17)")
            lista = [j for j in lista if consulta[j] >= umbral]
            comprobar(2*sum(techo(m, p) for p, _ in lista) <= masa, "lista")
            pasos.append((umbral, n))
            g = nuevo
        comprobar(max(valor(j, g) for j in tabla) <= 2*umbral, "tope")
        umbral //= 2
    comprobar(len(pasos) >= 2 and k*(m-sum(g.values())) <= 600*h and
              sum(g[x]*d[x]**3 for x in d) <= (1+8*k*k)*h, "(16)")
    return pasos


def dual():
    # Mínimo exactamente cero y grados fraccionarios. Ningún vértice lo logra.
    m = 7
    real = {3: (0, 1), 5: (1, 1), 7: (1, 4)}
    mitad = {**real, 3: (1, 1)}
    d0, d1 = pesos(m, real), pesos(m, mitad)
    coords = list(product(range(2), range(1, m+1)))
    doble = [d0[z]+d1[z] for z in coords]
    escala = 2*m**3
    tabla = defaultdict(list)
    for p in real:
        for i, c in product(range(2), range(1, p+1)):
            js = tuple(coords.index((i, x)) for x in celda(m, p, c))
            precio = F()
            for j in js:
                lado, x = coords[j]
                if x in (1, 4, 7):
                    continue
                otros = sum(q != p and lado == a and (x-y) % q == 0
                            for q, (a, y) in real.items())
                precio += F(2+2*otros-doble[j], 2+doble[j])
            precio = escala*min(F(techo(m, p)), max(F(), precio))
            comprobar(precio.denominator == 1, "escala del precio")
            if (i, c) in (real[p], mitad[p]):
                comprobar(precio == 0, "testigo del mínimo")
            tabla[p].append((int(precio), js))
    z = [0]*len(coords)
    pasos = m**4
    vertices = set()
    pago, cota = 0, 0
    desviacion = [0]*len(coords)
    for _ in range(pasos):
        dos_g = [-a for a in doble]
        precio = 0
        for opciones in tabla.values():
            pe, js = min(opciones, key=lambda a: a[0]+sum(z[j] for j in a[1]))
            precio += pe
            for j in js:
                dos_g[j] += 2
        vertices.add(tuple(dos_g))
        objetivo = 2*precio+sum(a*b for a, b in zip(z, dos_g))
        comprobar(objetivo <= 0, "supera el mínimo de (20)")
        pago += 2*precio
        cota += objetivo
        for j, a in enumerate(dos_g):
            desviacion[j] += a
            z[j] = max(-escala, min(escala, z[j]+a))
    media = F(pago+escala*sum(map(abs, desviacion)), 2*pasos*escala)
    minimo = min(F(sum(map(abs, g)), 2) for g in vertices)
    comprobar(len(vertices) > 1 and media < minimo and
              media <= 2+F(cota, 2*pasos*escala), "promedio dual")
    return len(vertices), str(media), str(minimo)


def redondeo(acoplado):
    # La mutación conserva TODAS las marginales de las opciones.
    m, verdad, d, escenarios = dos_cuadrados()
    ps = list(verdad)
    alternativas = {q: (0, 10) for q in ps}
    b = d.copy()
    b[0, 1], b[1, 1] = F(1, 4), F(9, 4)
    g = defaultdict(lambda: F(1), {1: F(1, 2), 3: F(), 138: F(3, 5)})
    e = sum(abs(d[j]-b[j]) for j in d)
    h = sum(techo(m, q) for q in ps)
    precios = {}
    for q in ps:
        i0, c0 = verdad[q]
        for i, c in [verdad[q], alternativas[q], (1-i0, c0)]:
            # Consulta directa a los otros siete, incluyendo el cambio solo de lado.
            precio = F()
            for x in celda(m, q, c):
                visitantes = sum(p != q and a == i and (x-y) % p == 0
                                 for p, (a, y) in verdad.items())
                comprobar(1+visitantes == d[i, x] + ((i, c) != verdad[q]), "(18)")
                precio += g[x]*(1+visitantes-b[i, x]) / (1+b[i, x])
            precios[q, (i, c)] = min(F(techo(m, q)), max(F(), precio))
    costo_real = sum(precios[q, verdad[q]] for q in ps)
    cubico = sum(g[x]*(d[0, x]+d[1, x])**3 for x in {x for _, x in d})
    comprobar(0 < costo_real**2 <= e*cubico, "(19)")
    base = pesos(m, alternativas)
    puntos = sorted(d.keys() | base.keys())
    centro = {z: F(d[z]+base[z], 2) for z in puntos}

    def precios_y_errores(c, falsos, precio):
        error = sum(abs(c[z]-b[z]) for z in puntos)
        intrusas = sum(F(falsos[z], 1+b[z]) for z in puntos)
        borradas = sum(F(d[z]-c[z]+falsos[z], 1+b[z]) for z in puntos)
        ajuste = sum(F(d[z]-c[z]+falsos[z], 1+d[z]) for z in puntos)
        comprobar(intrusas <= precio+e+2*error+2*sum(1-t for t in g.values()), "(21)")
        comprobar(borradas <= intrusas+sum(abs(d[z]-c[z]) for z in puntos)
                  and abs(borradas-ajuste) <= e, "(22)")
        return intrusas + borradas

    esperado = F(sum(precios[q, a[q]] for a in [verdad, alternativas] for q in ps), 2)
    limite = precios_y_errores(centro, {z: F(base[z], 2) for z in puntos}, esperado)
    registros = {}
    for bits in product(range(2), repeat=len(ps)):
        if acoplado and len(set(bits)) > 1:
            continue
        eleccion = {q: (alternativas if bit else verdad)[q] for q, bit in zip(ps, bits)}
        c = pesos(m, eleccion)
        falsas = pesos(m, {q: j for q, j in eleccion.items() if j != verdad[q]})
        precio = sum(precios[q, eleccion[q]] for q in ps)
        precios_y_errores(c, falsas, precio)
        varianza = sum((c[z]-centro[z])**2 / (1+b[z]) for z in puntos)
        registros[bits] = varianza + precio
    for i in range(len(ps)):
        comprobar(2*sum(bits[i] for bits in registros) == len(registros), "marginal", i)
    original = sum(registros.values())/len(registros)
    comprobar(original-esperado <= limite, "varianza de (23) para marginales iguales",
              original-esperado, ">", limite)
    comprobar(2*(original-esperado) == limite and h == 16, "ley producto")
    anterior = original
    prefijo = ()
    for i in range(len(ps)):
        opciones = []
        for bit in (0, 1):
            rama = prefijo+(bit,)
            parte = [y for a, y in registros.items() if a[:i+1] == rama]
            opciones.append((sum(parte)/len(parte), rama))
        valor, prefijo = min(opciones)
        comprobar(valor <= anterior, "redondeo condicionado")
        anterior = valor
    comprobar(anterior == registros[prefijo], "vértice")
    return escenarios, len(registros), str(original), str(anterior), sum(prefijo)


def reservas(m, ps):
    jmax, g = 56, 61
    comprobar((jmax-1)**1000 < m**420 <= jmax**1000 and m**429 < g**1000 <= m**430
              and primo(g) and jmax < g, "escala del cuerpo")
    comprobar(2*g+2*max(techo(m, p) for p in ps) < m//jmax < min(ps), "reserva")
    tramos = [range(1+m*j//jmax, 1+m*(j+1)//jmax) for j in range(jmax)]
    distinguidas = {p: (1, 2) if m % p >= 2 else (p-1, p) for p in ps}
    comprobar(any(not m % p for p in ps), "fila de longitud exacta")
    cuentas = []
    for pendientes in (1, 2):
        celdas = defaultdict(set)
        presentes = defaultdict(set)
        for i, p in enumerate(ps):
            for copia, c in enumerate(distinguidas[p]):
                for x in celda(m, p, c):
                    t = (x*jmax-1)//m
                    y = tramos[t].start + copia*g + ((i % pendientes)*t + i//pendientes) % g
                    comprobar(x in tramos[t] and y in tramos[t], "(24)")
                    celdas[p, c].add(y)
                    presentes[y].add((p, c))
        comprobar(max(map(len, presentes.values())) == pendientes, "pendientes")
        comparaciones = rechazos = 0
        for p in ps:
            anteriores = defaultdict(set)
            resultado = defaultdict(list)
            for tramo in tramos:
                fijas = {x: c for c in distinguidas[p] for x in celdas[p, c] if x in tramo}
                libres = sorted({1+(x-1) % p for x in tramo}-set(fijas.values()))
                for x in tramo:
                    if x in fijas:
                        c = fijas[x]
                    else:
                        prohibidas = set()
                        for marca in presentes.get(x, ()):
                            prohibidas.update(anteriores[marca])
                        pos = 0
                        while pos < len(libres) and libres[pos] in prohibidas:
                            pos += 1
                        comprobar(pos < len(libres), "extensión de la reserva")
                        rechazos += pos
                        c = libres.pop(pos)
                    resultado[c].append(x)
                    for marca in presentes.get(x, ()):
                        anteriores[marca].add(c)
                comprobar(not libres, "permutación incompleta")
            for c, ys in resultado.items():
                xs = celda(m, p, c)
                comprobar(len(xs) == len(ys) and all(abs(x-y) <= techo(m, jmax)
                                                      for x, y in zip(xs, ys)), "desplazamiento")
                if c in distinguidas[p]:
                    comprobar(set(ys) == celdas[p, c], "reserva alterada")
                for (q, _), otras in celdas.items():
                    if q != p:
                        comprobar(len(otras.intersection(ys)) <= 1, "intersección repetida")
                        comparaciones += 1
        comprobar(rechazos > 0, "extensión sin obstáculo")
        cuentas.append((comparaciones, rechazos))
    longitudes = [len(celdas[p, cs[0]]) for p, cs in distinguidas.items()]
    total = sum(longitudes)
    predicciones = [(0,)*5, (1,)*5, (1, 0, 0, 1, 0)]
    derrotas = []
    for bits in product(range(2), repeat=len(ps)):
        coste = min(sum(z for z, i, j in zip(longitudes, bits, pred) if i != j)
                    for pred in predicciones)
        derrotas.append(coste)
    comprobar(4*max(derrotas) > total, "distancia de las celdas")
    return cuentas, max(derrotas), total


def lento(m, ps):
    h = 25
    parejas = dict(zip(ps+[4091], [(77, 78), (238, 239), (203, 204), (1, 2),
                                  (34, 35), (77, 78)]))
    ocupadas = defaultdict(list)
    for p, cs in parejas.items():
        comprobar(primo(p) and p > h and cs[0] != cs[1], "etiquetas lentas")
        for c in cs:
            l = len(celda(m, p, c))
            comprobar(2*sum(len(celda(m, p, z)) == l for z in range(1, p+1)) >= p, "moda")
            for x in celda(m, p, c):
                ocupadas[(x-1)//h].append((p, c, x))
    # (26) simétrica para pares que reaparecen dentro del tamaño del ensayo.
    incompatibles = {frozenset((p, q)) for p, q in combinations(parejas, 2)
                     if any(abs(j*p-k*q) <= 2*h for j in range(1, 1+m//p)
                            for k in range(1, 1+m//q))}
    juntas = Counter()
    celdas = defaultdict(set)
    for t, datos in ocupadas.items():
        for (p, c, _), (q, z, _) in combinations(datos, 2):
            if p != q:
                juntas[p, c, q, z] += 1
        colores = {}
        for p, c, x in datos:
            prohibidos = {y for (q, _), y in colores.items()
                          if p == q or frozenset((p, q)) in incompatibles}
            if (t+1)*h <= m:
                y = next(z for z in range(t*h+1, t*h+25) if z not in prohibidos)
            else:
                y = x
            comprobar(abs(y-x) <= h, "color desplazado")
            colores[p, c] = y
            celdas[p, c].add(y)
    repetidas = sum(n >= 2 for n in juntas.values())
    comprobar(repetidas and all(n == 1 or frozenset((p, q)) in incompatibles
                                for (p, _, q, _), n in juntas.items()), "necesidad de (26)")
    comprobar({m-1, m} <= set.union(*celdas.values()), "resto olvidado")
    encuentros = []
    for (p, c), (q, z) in combinations(celdas, 2):
        comun = celdas[p, c] & celdas[q, z]
        comprobar(len(comun) <= int(p != q), "encuentros después de mover")
        encuentros += list(comun)
    comprobar(min(encuentros) <= m-h and max(encuentros) == m, "ambos tipos de encuentro")
    aristas = defaultdict(set)
    for sitios in celdas.values():
        for x in sitios:
            aristas[x].update(sitios-{x})
    delta = max(map(len, aristas.values()))
    largos = max(map(len, celdas.values()))
    comprobar((2*delta+1)*largos < m-2*largos, "holgura del intercambio", delta, largos)
    cambios = 0
    for p, cs in parejas.items():
        resto = set(range(1, m+1)) - celdas[p, cs[0]] - celdas[p, cs[1]]
        # Se fuerza una arista interna, para que el intercambio sea necesario.
        x = next(x for x in sorted(aristas) if x in resto and aristas[x] & resto)
        y = min(aristas[x] & resto)
        sitios = iter([x, y]+sorted(resto-{x, y}))
        grupos = []
        for c in range(1, p+1):
            if c not in cs:
                grupos.append({next(sitios) for _ in celda(m, p, c)})
        for actual in grupos:
            while True:
                malo = next((x for x in sorted(actual) if aristas.get(x, set()) & actual), None)
                if malo is None:
                    break
                excluir = set.union(*(aristas.get(x, set()) for x in actual))
                otra = next(a for a in grupos if a is not actual and
                            aristas[malo].isdisjoint(a) and a-excluir)
                bueno = min(otra-excluir)
                actual.remove(malo)
                actual.add(bueno)
                otra.remove(bueno)
                otra.add(malo)
                cambios += 1
        comprobar(set.union(*grupos) == resto and
                  all(len(a & b) <= 1 for a in grupos for b in celdas.values()),
                  "completar por intercambios")
    comprobar(cambios >= len(parejas), "sin intercambios")
    return repetidas, len(encuentros), delta, cambios


def elecciones(m, ps):
    # Dos clases de longitud modal y tres traslaciones. Se conservan las
    # multiplicidades al enumerar decisiones, incluidas las omisiones.
    listas = []
    for q in ps:
        inicio = 1 if 2*(m % q) >= q else m % q + 1
        filas = [sum(1 << x for x in celda(m, q, 1+(c+z-1) % q))
                 for c, z in product((inicio, inicio+1), (-1, 0, 1))]
        listas.append([None]+filas)

    def paso(i, w, producto, error):
        r = m-w.bit_count()
        if i == len(ps):
            comprobar(abs(F(r, m)-producto) <= error, "acumulación de (27)")
            return 1
        q = ps[i]
        n = 0
        for a in listas[i]:
            if a is None:
                n += paso(i+1, w, producto, error)
            else:
                l = a.bit_count()
                comun = (w & a).bit_count()
                z = m*comun-(m-r)*l
                siguiente = m-(w | a).bit_count()
                comprobar(m*q*(siguiente-r)+m*r == q*z+r*(m-q*l), "residuo de (27)")
                n += paso(i+1, w | a, producto*(q-1)/q, error+F(abs(z)+m, m*m))
        return n

    n = paso(0, 0, F(1), F())
    comprobar(n == 7**len(ps), "faltan decisiones")
    return n


def estimaciones():
    # Todas las consultas lineales del anexo para perfiles parciales pequeños.
    m, ps = 103, [11, 13, 17, 19, 23]
    epsilon, ancho = F(1, 8), F(1, 128)
    clases = {q: [set(celda(m, q, c)) for c in range(1, q+1)] for q in ps}
    comprobar(all(p*q > m for p, q in combinations(ps, 2)), "pares de perfiles")
    casos = pruebas = marcas_total = excluidas = 0
    for opciones in product((0, 1, 2), repeat=len(ps)):
        a = {q: clases[q][c-1] for q, c in zip(ps, opciones) if c}
        d = Counter(x for xs in a.values() for x in xs)
        if sum(z*z for z in d.values()) > m:
            continue
        mu = F(sum(d.values()), m)
        binario = ancho*(mu // ancho)
        # 256 símbolos de cada etiqueta, salvo una transferencia de un símbolo.
        rep = dict(zip(ps, (257, 255, 256, 256, 256)))
        gramo = 0
        norma = sum((m*d[x]-sum(d.values()))**2 for x in range(1, m+1))
        for q in ps:
            for xs in clases[q]:
                contrib = {p: len(xs & ys) for p, ys in a.items() if p != q}
                real = F(q*sum(contrib.values()), m)
                aprox = F(q*sum(rep[p]*z for p, z in contrib.items()), 256*m)
                desvio = sum(m*d[x]-sum(d.values()) for x in xs)
                gramo += q*desvio**2
                pruebas += 1
                comprobar(abs(aprox-real) <= ancho*(1+real), "palabra")
                marca = aprox > binario + epsilon/2
                comprobar(real <= mu+epsilon or marca, "ida de la lista")
                comprobar(not marca or real > mu+epsilon/4, "vuelta de la lista")
                marcas_total += int(marca)
        # Separación mínima 1/max(ps)^2 y suma armónica acotada por bloques.
        comprobar(gramo <= (m+max(ps)**2*sum(ps).bit_length())*norma, "cota de Gram")
        # Para probar el algoritmo en escala pequeña se retiene el error R/M.
        elegidas = set()
        cuenta = Counter()
        masa = F()
        while True:
            candidatos = [p for p in a if p not in elegidas and
                           p*sum(cuenta[x] for x in a[p]) <= sum(cuenta.values())+epsilon*m]
            if not candidatos:
                break
            q = max(candidatos)
            masa += F(1, q)
            elegidas.add(q)
            cuenta.update(a[q])
        excluidas += len(a)-len(elegidas)
        margen = masa-masa**2/2-epsilon*masa-len(ps)*(1+masa)/m
        comprobar(F(len(cuenta), m) >= margen, "suma de las ganancias")
        casos += 1
    comprobar(excluidas > 0 and marcas_total > 0, "ensayo sin descarte")
    return casos, pruebas, marcas_total, excluidas


def transferencia():
    n, p = 2405820, 223
    comprobar(primo(p) and n**3679 < p**10000 <= n**3682, "p en franja real")
    m = n//p
    qs = banda(m, 200, 300)
    comprobar(qs == banda(m+1, 200, 300) == [227, 229, 233, 239], "franjas distintas")
    todos = qs+[241]
    comprobar(all(primo(q) and n**3682 < q**10000 and q**8 <= n**3 for q in todos),
              "ofertas en franja global")
    comprobar(2**100 <= n**24 and 5**100 <= m**19 and
              (2*max(todos))**1000 <= 13**1000*n**258, "escala de los grupos")
    pruebas = 0
    for c in range(1, p+1):
        l = 1+(n-c)//p
        comprobar(l == m+(c <= n % p), "longitud de fila")
        for q in qs:
            inv = pow(p, -1, q)
            vistos = set()
            for b in range(1, q+1):
                j = 1+((b-c)*inv) % q
                primero = c+(j-1)*p
                ultimo = primero + q*p*((l-j)//q)
                comprobar(1 <= primero <= ultimo <= n < ultimo+p*q and primero-p*q < c
                          and (primero-b) % q == 0, "clases de índices")
                vistos.add(j)
                pruebas += 1
            comprobar(len(vistos) == q, "biyección")

    k = 12
    factores = 0
    for c in (n % p, n % p+1):
        l = 1+(n-c)//p
        ofertas = {q: [1+((j-c)*pow(p, -1, q)) % q for j in range(1, k+1)] for q in qs}
        mascara = set.union(*(set(celda(l, q, ofertas[q][0])[:6]) for q in qs))
        comprobar(100*len(mascara) <= l, "máscara extensa")
        listas = {q: {z for z in range(1, q+1)
                      if 10*q*len(mascara.intersection(celda(l, q, z))) >= l} for q in qs}
        comprobar(all(listas[q] == {ofertas[q][0]} for q in qs), "retorno de oferta")
        grupos = (qs[:2], qs[2:])
        y = [[sum((F(1, q) for q in grupo if ofertas[q][i] in listas[q]), F())
              for i in range(k)] for grupo in grupos]
        comprobar(5*max(map(max, y)) <= 1, "masa por grupo")
        b = [F(2, k+1)*sum(F(1, q) for q in grupo) for grupo in grupos]
        ley = {(i, j, t): 1+int(i == j == t) for i, j, t in product(range(k), repeat=3)}
        marginal = Counter()
        for (i, j, _), v in ley.items():
            marginal[i, j] += v
        for tabla in (ley, marginal):
            for indice in range(len(next(iter(tabla)))):
                dados = defaultdict(Counter)
                for clave, v in tabla.items():
                    dados[clave[:indice]+clave[indice+1:]][clave[indice]] += v
                for masa in dados.values():
                    comprobar((k+1)*max(masa.values()) <= 2*sum(masa.values()),
                              "límite condicional")
                    factores += 1
        # Dos grupos conservados y un tercero olvidado. Positivamente dependientes.
        f = [[1+10*z for z in fila] for fila in y]
        media = sum(v*f[0][i]*f[1][j] for (i, j), v in marginal.items())/sum(ley.values())
        ingenua = prod(sum(fila)/k for fila in f)
        comprobar(ingenua < media <= prod(1+10*z for z in b),
                  "producto de cotas, no de marginales")
        comun = sum(f[0][i]*f[1][i] for i in range(k))/k
        comprobar(comun > media and F(1, k) < F(2, k+1) < 1, "sorteo único")
    return pruebas, factores


def main():
    if sys.argv[1:] == ["--self-test"]:
        redondeo(True)
        raise RuntimeError("se toleró el acoplamiento indebido")
    comprobar(not sys.argv[1:], "argumentos", sys.argv[1:])
    m = 14331
    ps = banda(m, 200, 400)
    comprobar(ps == [269, 271, 277, 281, 283], "franja de las particiones")
    print("CONTROL_OK", constantes(), lotes(), marcas(), atenuacion(), dual(), redondeo(False),
          reservas(m, ps), lento(m, ps), elecciones(m, ps), estimaciones(), transferencia())


if __name__ == "__main__":
    main()
