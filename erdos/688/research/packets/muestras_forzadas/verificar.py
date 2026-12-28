#!/usr/bin/env python3
"""B-349. Pagos con datos dependientes, proyección de sitios y perfiles de prueba."""

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, lcm, prod


class Fallo(Exception):
    """Fallo de una comparación exacta."""


def exigir(condicion, detalle):
    if not condicion:
        raise Fallo(detalle)


def banda(n, primos):
    s = sum(F(1, q) for q in primos)
    exigir(max(primos)**2 <= n < min(primos)**3 and s < F(1, 2), "banda")
    exigir(all(all(q % i for i in range(2, isqrt(q)+1)) for q in primos), "primos")
    return s


def pendiente(d):
    if d < 2:
        return F(0)
    if d < 4:
        return F(1, 2*d)
    return F(1, 2*(d-1))-F(1, (d-1)**3)


def tarifa(y):
    j = int(y)
    r = max(F(0), 2*(y-j)-1)
    return (1-r)*pendiente(j+2)+r*pendiente(j+3)


def recorte(d, y):
    return F(1, 2)+min(F(1, 2), (d-2-y)*tarifa(y))


def malla():
    activos = 0
    for i in range(4*41+1):
        y = F(i, 4)
        a = tarifa(y)
        exigir(2*(2+y)*a >= 1 and 2*y*a <= 1, "pendiente interpolada")
        for d in range(2, 43):
            h = recorte(d, y)
            exigir(0 <= h <= 1 and h-F(1, 2) >= (d-2-y)*pendiente(d), "recorte")
            exigir((d-1)*pendiente(d) <= F(d, 8), "mínimo del pago")
            activos += int((d-2-y)*a > F(1, 2))
    exigir(activos > 0, "ningún recorte activo")
    return activos


def sitios(n, p, a, r, b):
    return tuple(x for x in range(a or p, n+1, p) if x % r == b)


def perdida(n, perfil):
    d = [0]*(n+1)
    for q, a in perfil.items():
        for x in range(a or q, n+1, q):
            d[x] += 1
    return sum(max(t-1, 0) for t in d)


def redondear(n, opciones):
    # Enumera la ley producto de las proyecciones en el caso de una progresión.
    domin = tuple(opciones)
    tabla = {w: perdida(n, dict(zip(domin, w)))
             for w in product(*(opciones[q] for q in domin))}
    media = F(sum(tabla.values()), len(tabla))

    def extremo(signo):
        prev = ()
        for q in domin:
            def coste(j):
                claves = [w for w in tabla if w[:len(prev)+1] == prev+(j,)]
                return signo*F(sum(tabla[w] for w in claves), len(claves)), j
            prev += (min(opciones[q], key=coste),)
        return prev

    bajo, alto = extremo(1), extremo(-1)
    exigir(tabla[bajo] <= media <= tabla[alto], "extremos del redondeo")
    salida = tabla[bajo]
    for i in range(1, len(domin)+1):
        if salida == media:
            break
        nuevo = tabla[alto[:i]+bajo[i:]]
        if nuevo > media:
            break
        salida = nuevo
    exigir(0 <= media-salida <= F(n, min(domin))+1, "paso de redondeo")
    return media, salida


def precio(i):
    if i == 3:
        return F(67, 100)
    return 1-F(1, i)


def progresion(un_divisor):
    n, primos = 997, (13, 17, 19, 23, 29, 31)
    s = banda(n, primos)
    p, r = primos[-2:]
    total = len(primos)
    maximo, menor = F(0), n
    cuenta = Counter()
    # Precio de un incremento si hay a aciertos seguros y b de probabilidad 1/2.
    precios = {(a, b): sum(comb(b, j)*precio(1+a+j) for j in range(b+1))/2**b
               for a in range(total) for b in range(total-a)}
    den = lcm(*(x.denominator for x in precios.values()))
    enteros = {k: int(x*den) for k, x in precios.items()}
    for origen in range(1, p*r+1):
        xs = sitios(n, p, origen % p, r, origen % r)
        k = len(xs)
        cuenta[k] += 1
        proy = {q: Counter(x % q for x in xs) for q in primos}
        max_visitas = sum(max(c.values()) for c in proy.values())
        tope = total+(1 if un_divisor else 2)*comb(k, 2)
        exigir(max_visitas <= tope,
               f"un divisor por diferencia en {xs}, {max_visitas} visitas > {tope}")
        exigir(k in (1, 2) and all(len(proy[q]) == k for q in primos[:-2]), "inyección")
        opciones = {q: sorted(c) for q, c in proy.items()}
        media, salida = redondear(n, opciones)
        menor = min(menor, salida)
        # En unidades de 1/2, guardar f_q en todas las clases, incluidas las no usadas.
        f = {q: [2*proy[q][j]//k for j in range(q)] for q in primos}
        seguros, medios = [0]*(n+1), [0]*(n+1)
        for q in primos:
            for j in opciones[q]:
                vec = seguros if f[q][j] == 2 else medios
                for x in range(j or q, n+1, q):
                    vec[x] += 1
        frec = Counter(zip(seguros[1:], medios[1:]))
        por_sitio = sum(z*(F(2*a+b-2, 2)+(F(0) if a else F(1, 2**b)))
                        for (a, b), z in frec.items())
        exigir(por_sitio == media, "ley del grado proyectado")
        v = sum(F(sum(t*t for t in f[q]), 4*q) for q in primos)
        col = sum(sum(F(1, q) for q in primos if (x-y) % q == 0)
                  for x, y in product(xs, repeat=2))/k**2
        exigir(v == col <= s/k+F(2, min(primos)), "energía de las proyecciones")
        err = sum(z*(F(2*a+b, 2)-s)**2 for (a, b), z in frec.items())
        exigir(err <= n*v+total**2+2*s*total, "varianza del grado")
        pago = s*s*p*r*tarifa(F(total-2, k))
        gap = F(0)
        for q in primos:
            importes = [0]*q
            for x in range(1, n+1):
                j = x % q
                a = seguros[x]-(f[q][j] == 2)
                b = medios[x]-(f[q][j] == 1)
                importes[j] += enteros[a, b]
            coef = [pago*proy[q][j]*(q not in (p, r))-F(x, den)
                    for j, x in enumerate(importes)]
            gap += max(coef)-sum(coef[x % q] for x in xs)/k
        exigir(0 <= gap/n <= F(1, (n-1).bit_length()), "prueba de parada")
        maximo = max(maximo, gap/n)
    exigir(menor > 0, "relleno sin pérdida")
    return tuple(sorted(cuenta.items())), menor, str(maximo)


def pago_proyectado(n, primos, s, clases, izq, der):
    pesos, activos = Counter(), Counter()
    for p, r in product(izq, der):
        if p == r:
            continue
        activos[min(p, r), max(p, r)] += 1
        for x in sitios(n, p, clases[p], r, clases[r]):
            pesos[x] += p*r
    if not pesos:
        return F(0)
    masa, res = sum(pesos.values()), F(0)
    for (p, r), veces in activos.items():
        for x in sitios(n, p, clases[p], r, clases[r]):
            d = sum(x % q == clases[q] for q in primos)
            y = sum(F(t, masa) for q in primos if q not in (p, r)
                    for j, t in pesos.items() if (j-x) % q == 0)
            exigir(y >= F((len(primos)-2)*pesos[x], masa), "átomo proyectado")
            res += veces*p*r*recorte(d, y)
    return res*s*s/(n*len(izq)*len(der))


def coste():
    n, primos = 169, (7, 11, 13)
    s = banda(n, primos)
    resultados = []
    for izq, der in (((7, 7), (11, 13)), ((7, 11), (7, 13)), ((13, 13), (13, 13))):
        productos = Counter(p*r for p, r in product(izq, der) if p != r)
        tope = sum(min(F(w, len(izq)*len(der)), (4+s)*n/(e*(len(primos)-2)))
                   for e, w in productos.items())
        real = sum(pago_proyectado(n, primos, s, dict(zip(primos, clases)), izq, der)
                   for clases in product(*(range(q) for q in primos)))/prod(primos)
        exigir(0 <= real <= s*s*tope and bool(real) == bool(productos), "coste medio")
        resultados.append((str(tope), int(real*10**7)))
    return resultados


def muchas_etiquetas():
    # Promedio exacto de (19) con un producto y las clases de TODOS los primos.
    n = 10**6
    primos = tuple(p for p in range(163, 998)
                   if all(p % i for i in range(2, isqrt(p)+1)))
    s = banda(n, primos)
    p, r = primos[-2:]
    e = p*r
    # Ley del número de aciertos ajenos en un sitio de la pareja.
    pol = [1]
    for q in primos[:-2]:
        pol = [a*(q-1)+b for a, b in zip(pol+[0], [0]+pol)]
    exigir(sum(pol) == prod(primos[:-2]), "normalización de la ley")
    k, residuo = divmod(n, e)
    esperado = F(0)
    for largo, cuenta in ((k, e-residuo), (k+1, residuo)):
        exigir(largo < min(primos), "proyección de una progresión")
        y = F(len(primos)-2, largo)
        esperado += cuenta*largo*sum(a*recorte(i+2, y) for i, a in enumerate(pol))
    esperado /= n*sum(pol)
    tope = (4+s)*n/(e*(len(primos)-2))
    exigir(0 < esperado <= tope < F(1, 4), "tope no trivial con un producto")
    return len(primos), int(esperado*10**7), int(tope*10**7)


def referencia(n, primos, d, z):
    # z=None significa predicción uniforme. En otro caso se usa un vértice.
    s = banda(n, primos)
    v = F(0)
    for x in range(1, n+1):
        aciertos = [q for q in primos if x % q == d[q]]
        g = len(aciertos)
        if g < 2:
            continue
        if z is None:
            b, c = s, sum(F(1, q) for q in aciertos)
        else:
            b = sum(x % q == z[q] for q in primos)
            c = sum(x % q == z[q] for q in aciertos)
        v += F(g*(g-1), 2)+(g-1)*pendiente(g)*(g*(g-2-b)+2*c)
    return v/n


def celda(n, primos, s, d, z, p, a, r, b):
    # Se calcula la contribución a G+A/2 incluso si la primera respuesta fue alterada.
    if p == r:
        return F(0), F(0)
    pago, real = F(0), F(0)
    otros = [q for q in primos if q not in (p, r)]
    for x in sitios(n, p, a, r, b):
        y = (sum(F(1, q) for q in otros) if z is None
             else F(sum(x % q == z[q] for q in otros)))
        verdaderos = sum(x % q == d[q] for q in otros)
        real += F(1, 2)+(verdaderos-y)*tarifa(y)
        if a == d[p] and b == d[r]:
            pago += recorte(sum(x % q == d[q] for q in primos), y)
    escala = s*s*p*r/n
    return pago*escala, real*escala


def grupos():
    n, primos = 169, (7, 11, 13)
    s = banda(n, primos)
    mu = {q: 1/(s*q) for q in primos}
    pares = {(p, r): mu[p]*mu[r]/sum(mu[q] for q in parte)
             for parte in ((7, 11), (13,)) for p, r in product(parte, repeat=2)}
    exigir(all(sum(w for (p, r), w in pares.items() if p == q) == mu[q]
               for q in primos), "marginal de etiqueta")
    d = {7: 0, 11: 0, 13: 1}
    estados = [None, d, {q: 1 for q in primos}]
    pagos, creditos = [], []
    for z in estados:
        v = referencia(n, primos, d, z)
        credito = {}
        for p, r in product(primos, repeat=2):
            h, g = celda(n, primos, s, d, z, p, d[p], r, d[r])
            exigir(0 <= h <= min(g, 2*s*s), "pago sin modificaciones")
            credito[p, r] = h
            for q in primos:
                _, alterado = celda(n, primos, s, d, z, q, (d[q]+1) % q, r, d[r])
                exigir(alterado >= 0 and h <= alterado+2*s*s, "cambio de pareja")
        media = sum(mu[p]*mu[r]*h for (p, r), h in credito.items())
        exigir(media >= v, "referencia de las parejas")
        pagos.append(credito)
        creditos.append(v)
    # Se enumeran cuatro grupos de dos etiquetas. El máximo puede mirar los cuatro.
    medias = [F(0) for z in estados]
    valores = {}
    for g in product(pares, repeat=4):
        peso = prod(pares[t] for t in g)
        freq = Counter(product(g[0]+g[1], g[2]+g[3]))
        br = sum(F(p*r*a, 16*n) for (p, r), a in freq.items())
        dif = []
        for j, tabla in enumerate(pagos):
            pago = sum(tabla[t]*a for t, a in freq.items())/16
            medias[j] += peso*pago
            dif.append(creditos[j]-pago)
        valores[g] = max([F(0)]+dif)+s*s*br/2
    for j, tabla in enumerate(pagos):
        exigir(medias[j] == sum(mu[p]*mu[r]*t for (p, r), t in tabla.items()),
               "esperanza de la muestra agrupada")
    maximo = F(0)
    for i in range(4):
        ramas = {}
        for g, v in valores.items():
            ramas.setdefault(g[:i]+g[i+1:], []).append(v)
        maximo = max(maximo, max(max(a)-min(a) for a in ramas.values()))
    exigir(0 < maximo <= 5*s*s/4, "recorrido al variar un grupo")
    return len(valores), str(maximo)


def marcadas():
    n, primos = 841, (13, 17, 19, 23, 29)
    s = banda(n, primos)
    c, t = sum(F(1, q) for q in primos[:-1]), F(1, primos[-1])
    exigir(4*s/5 <= c <= 9*s/10 and t == s-c, "masas de las marcas")
    p, r = 19, 23
    v, h, factorial = F(0), F(0), F(0)
    base = [sum(x % q == 0 for q in primos[:-1]) for x in range(1, n+1)]
    exigir(max(base) == 2, "centro cero fuera del intervalo")
    for a in range(primos[-1]):
        d = {q: 0 for q in primos}
        d[primos[-1]] = a
        v += t*referencia(n, primos, d, None)
        h += t*celda(n, primos, s, d, None, p, 0, r, 0)[0]
        for x, j in enumerate(base, 1):
            y = int(x % primos[-1] == a)
            g = j+y
            exigir(g*(g-1)*(g >= 3) >= 3*j*(j-1)*y, "ternas marcadas")
            factorial += t*g*(g-1)/n
    piso = (F(1, 2)-s/4)*factorial+t*sum(j*(j-1) for j in base)/(2*n)
    techo = s*s*p*r*len(sitios(n, p, 0, r, 0))/n*(F(1, 2)+(t-s+F(1,p)+F(1,r))/4)
    exigir(v >= piso > techo >= h, "contraste con las clases marcadas")
    return str(v-h)


def peso_sobrante():
    n = 10**6
    primos = tuple(p for p in range(163, 998)
                   if all(p % i for i in range(2, isqrt(p)+1)))
    s = banda(n, primos)
    p, r = primos[-2:]
    e = p*r
    exigir(n//e == 1, "longitud del producto pesado")
    grados = bytearray(n+1)
    for q in primos:
        for i in range(q, n+1, q):
            grados[i] += 1
    exigir(max(grados) == 2, "progresiones de productos disjuntas")
    masa = min(s, F(1, 2)-s)
    tau = masa/(len(primos)-2)
    d2 = grados.count(2)
    # Suma del grado fraccionario salvo las dos anclas, sobre todos los dobles.
    sin_anclas = F(0)
    for q in primos:
        en_ancla = grados[q::q].count(2)
        en_clase = grados[e % q::q].count(2) if e % q else 0
        sin_anclas += (1-tau)*F(d2-en_ancla, q)+tau*en_clase
    v = (d2-sin_anclas/2)/n
    y = (1-tau)*(s-F(1, p)-F(1, r))+masa
    h = s*s*e*recorte(2, y)/n
    exceso = 1-s/(len(primos)-2)
    err = v-s*s*(F(1, 2)-s/4)
    exigir(0 < v-h and v-h >= masa*exceso*s*s/4+err, "peso sobrante")
    return d2, int((v-h)*10**7)


def rondas():
    # A de B-346. Dos sitios, dos anclas, todos los datos repetidos.
    n = 4096
    primos = (19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
    s = banda(n, primos)
    L = (n-1).bit_length()
    p, r = 43, 47
    e = p*r
    xs = sitios(n, p, 0, r, 0)
    exigir(len(xs) == 2, "dos sitios de aprendizaje")
    activas = {q: {x % q for x in xs} if q not in (p, r) else set()
               for q in primos}
    pesos = {q: [F(1)]*q for q in primos}
    dobles = [(a, b, x) for a, b in product(primos, repeat=2)
              if a < b for x in range(a*b, n+1, a*b)]
    exigir(len({x for _, _, x in dobles}) == len(dobles), "unicidad de las anclas")
    historial = []
    for _ in range(12):
        z = {}
        for q, fila in pesos.items():
            total = sum(fila)
            z[q] = [v/total for v in fila]

        def suma(a, b, x):
            return sum(z[q][x % q] for q in primos if q not in (a, b))

        def pago(y):
            return y/(2+int(y))

        y = suma(p, r, xs[0])
        exigir(y == suma(p, r, xs[1]), "igualdad en los dos sitios")
        pred = 2*sum(pago(suma(a, b, x)) for a, b, x in dobles)/n
        real = s*s*e*len(xs)*pago(y)/n
        historial.append((real, pred))
        importe = F(0)
        for q in primos:
            antes = sum(pesos[q])
            for j in activas[q]:
                pesos[q][j] *= 1+s*s*q*e/(n*(2+int(y))*L)
            despues = sum(pesos[q])
            importe += L*(despues/antes-1)/q
            if activas[q]:
                exigir(len({pesos[q][j] for j in activas[q]}) == 1, "pesos simétricos")
                exigir(max(z[q]) <= F(1, 2), "máxima masa de una clase")
        exigir(importe == real, "aumento agregado de los pesos")
    # Se redondea hacia abajo cada diferencia antes de sumar.
    dif = sum((a-b)*10**7//1 for a, b in historial)
    exigir(dif > 0 and historial[-1][0] > historial[0][0], "separación en rondas")
    return len(historial), dif


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    ejemplo = progresion(args.self_test)
    if args.self_test:
        return 2
    print("CONTROL_OK", ejemplo, malla(), coste(), muchas_etiquetas(), grupos(),
          marcadas(), peso_sobrante(), rondas())
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Fallo as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
