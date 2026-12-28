#!/usr/bin/env python3
"""B-346. Contrastes exactos de la concentración y de los certificados de salida."""

import argparse
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import isqrt, prod


class Fallo(Exception):
    """El cálculo contradice la condición sometida a prueba."""


def exigir(condicion, mensaje):
    if not condicion:
        raise Fallo(mensaje)


def sensibilidad(sin_recorte):
    """Una sola etiqueta destruye todos los pagos de un bloque muy concentrado."""
    n = 10**8
    primos = [q for q in range(2, 1 + isqrt(n))
              if q**3 > n and all(q % j for j in range(2, 1 + isqrt(q)))]
    p, q = primos[-2:]
    total = len(primos)
    m, l = 1 + isqrt((q**3 - 1) // n), (n - 1).bit_length()
    suma = sum(10**6 // t for t in primos)
    exigir((total, p, q, m, l, suma) == (1139, 9967, 9973, 100, 27, 396106),
           "etiquetas del centro común")
    exigir(390000 < suma < 400000 - total, "masa del centro común")
    f0, f1 = (s*s*p*q/n for s in (R(39, 100), R(2, 5)))
    exigir(f0 > R(3, 20), "aporte de las dos anclas")

    # Una pareja activa en cada columna, las demás con etiquetas repetidas.
    # En el estado uniforme y<1. Los precios no se mueven.
    def inferior(k):
        a = R(3, 20)*k
        return (total - 2)*a/(1 + q*a/(l*m)) - 2

    for modo, k in zip("ABC", (R(1, 2), R(1, 4), R(1, 6))):
        exigir(inferior(k) > 24, "no se distinguió el pago real del recortado")
        aplicado = k if sin_recorte else min(k, R(2, total))
        exigir(inferior(aplicado) <= 18,
               f"sin recorte en {modo}, m por la caída de Z supera {inferior(aplicado)} > 18")
        superior = R(8, 5)*(total - 2)*aplicado*f1 + 2
        exigir(superior <= 18, "sensibilidad con el pago auxiliar")
    return total


def exceso(b):
    return max(0, b-1)


def precio(modo, b):
    if b < 2:
        return R(0)
    return R(67, 100) if modo == "B" and b == 3 else R(b-1, b)


def pendiente(modo, d):
    if d < 2:
        return R(0)
    if modo == "A":
        return R(1, d)
    if modo == "B":
        if d <= 3:
            return R(1, 2*d)
        return R((d-1)**2-2, 2*(d-1)**3)
    a = (R(0), R(0), R(2, 3), R(1, 2), R(53, 100), R(7, 25))
    ajuste = a[d] if d < 6 else R(1, 5) if d <= 10 else R(0)
    return (R(d, 2)-ajuste)/(d*(d-1))


def tramos():
    activos = []
    for modo in "ABC":
        cantidad = 0
        for d in range(2, 42):
            kd = pendiente(modo, d)
            exigir(0 < pendiente(modo, d+1) <= kd <= R(1, d), "orden de pendientes")
            for j in range(2, 42):
                a = pendiente(modo, j)
                t = min(a, R(2, d))
                cantidad += int(a > t)
                # (8) es afín en cada tramo. Incluir el límite izquierdo del salto.
                for y in (j-2, j-1):
                    exigir((d-2)*(t-kd) >= y*(a-kd), "tramo de la comparación (8)")
        exigir(cantidad > 0, "ningún recorte activo")
        activos.append(cantidad)
    return tuple(activos)


def holgura(modo, d, b, c, k, a):
    j = exceso(d)*pendiente(modo, d)*(d*(d-2-b)+2*c)
    j += (b-c)*precio(modo, b)-(d-c)*precio(modo, b+1)
    j += R(d*b-c-d*(d-1), 2)
    return j + k*exceso(d) - exceso(b) + a*(d-c)*(d-c-1)


def tabla(d):
    if d == 3:
        return R(0), (R(9, 4), R(0), R(0))
    if d == 4:
        return R(0), (R(158, 75), R(41, 25), R(0))
    if d == 5:
        return R(9, 50), (R(0), R(1, 2), R(4))
    return M*(d-1), (R(0),)*3


M = R(4, 45)
PARES = ((R(4, 3), R(1, 18)), (R(787, 600), R(33, 500)))


def minimo_entero(d, c, k, a):
    ell, r = tabla(d)
    contrib = sum(t*j/((j+1)**2*(j+2)) for j, t in enumerate(r, 1))
    exigir(ell + contrib >= M*(d-1), "tangente de la ley producto")
    alfa = R(d, 2) - d*(d-1)*pendiente("C", d)
    alfa -= sum(t/((j+1)*(j+2)) for j, t in enumerate(r, 1))
    beta = d - sum(r)
    exigir(alfa > 0 and beta >= 0, "convexidad en b")

    def residuo(b):
        apoyo = sum(t*(b-j)*(b-j-1)/((b+1)*(j+1)*(j+2)) for j, t in enumerate(r, 1))
        return holgura("C", d, b, c, k, a) - ell - apoyo

    def incremento(b):
        ajuste = R(2*c, b) if c else R(0)
        return alfa - (beta + ajuste)/((b+1)*(b+2))

    b = c
    while incremento(b) < 0:
        b += 1
    valor = residuo(b)
    exigir(residuo(b+1)-valor == incremento(b) >= 0, "vecino derecho del mínimo")
    if b > c:
        exigir(valor-residuo(b-1) == incremento(b-1) < 0, "vecino izquierdo del mínimo")
    exigir(valor >= 0, f"certificado aditivo en {(d, b, c, k, a)}")
    return valor


def certificados():
    num_b = 0
    for d, b in product(range(40), repeat=2):
        for c in {0, min(d, b)}:
            valor = holgura("B", d, b, c, R(39, 25), 0)
            exigir(valor >= 0, f"certificado multiplicativo en {(d, b, c)}")
            if (d, b, c) in ((1, 2, 1), (4, 2, 0), (5, 3, 0), (6, 4, 0)):
                exigir(valor == 0, "pérdida de una igualdad en B")
            num_b += 1
    listas = (("1/45", "0", "0", "13/900", "0", "62/315", "487/1260", "359/630", "1891/2520"),
              ("193/9000", "29/1500", "0", "3/50", "353/9000", "2351/10500",
               "24541/63000", "2923/5250", "4999/7000"))
    num_c = 0
    for (k, a), esperados in zip(PARES, listas):
        for d, esperado in enumerate(esperados, 2):
            minimo = min(minimo_entero(d, c, k, a) for c in range(d+1))
            exigir(minimo == R(esperado), f"mínimo aditivo en {(d, k, a)}")
            num_c += d+1
        x = 0
        while 4*a*x < 1:
            x += 1
        margen = (k-1)*11-k+a*x*(x-1)-R(x, 2)-10*M
        exigir(k-1 > M and margen > 0, "certificado de d grande")
    return num_b, num_c


# Frontera exacta Q^2=n, todas las clases verdaderas pasan por el sitio 1.
N = 121
P = (5, 7, 11)
S = sum(R(1, q) for q in P)
RHO = R(1, 8)
MUESTRA = 1 + isqrt((max(P)**3-1)//N)
CLASES = tuple((q, j) for q in P for j in range(q))
SITIOS = {a: set(range(a[1] or a[0], N+1, a[0])) for a in CLASES}
VERDAD = {q: (q, 1) for q in P}


def precios(z):
    costes = {}
    contraste = R(0)
    for x in range(1, N+1):
        f = {q: z[q, x % q] for q in P}
        for q in P:
            p, r = (t for t in P if t != q)
            media = (f[p]+f[r]-2*f[p]*f[r])*R(1, 2) + f[p]*f[r]*R(2, 3)
            sitio = q, x % q
            costes[sitio] = costes.get(sitio, R(0)) + q*media/N

        # Segunda cuenta independiente, con todos los aciertos y coincidencias.
        d = sum(x % q == 1 for q in P)
        for bits in product((0, 1), repeat=len(P)):
            prob = prod(f[q] if bit else 1-f[q] for q, bit in zip(P, bits))
            b = sum(bits)
            c = sum(bit for q, bit in zip(P, bits) if x % q == 1)
            contraste += prob*((b-c)*precio("C", b)-(d-c)*precio("C", b+1))/N

    def comparar(valores):
        return sum((z[q, j]-int(j == 1))*valores[q, j]/q for q, j in CLASES)

    exigir(comparar(costes) == contraste, "reemplazo de una clase")
    for sitio in CLASES:
        costes[sitio] += M*S*z[sitio]
    exacto = contraste + M*S*comparar(z)
    exigir(comparar(costes) == exacto, "precio cuadrático")
    tope = {a: RHO*(costes[a]//RHO) for a in CLASES}
    exigir(all(0 <= costes[a]-tope[a] < RHO and costes[a] <= 3 for a in CLASES),
           "redondeo de los precios")
    return tope, exacto


def pagos(z, par_izq, par_der):
    """Pagos antes de promediar, incluso para repeticiones incoherentes."""
    p, r = par_izq[0], par_der[0]
    valores = dict.fromkeys(CLASES, R(0))
    prediccion = R(0)
    if p != r:
        q, = (t for t in P if t not in (p, r))
        for x in SITIOS[par_izq] & SITIOS[par_der]:
            y = z[q, x % q]
            valor = S*S*p*r*pendiente("C", 2+int(y))/N
            valores[q, x % q] += q*valor
            prediccion += valor*y
    exigir(prediccion == sum(valores[a]*z[a]/a[0] for a in CLASES), "predicción del par")
    return valores, prediccion


def ronda_modificada(z):
    # Dos retoques tras contemplar el bloque, con incoherencia en las repeticiones.
    izquierda = [(5, 1), (7, 1), (7, 1), (11, 1)]
    derecha = [(5, 1), (7, 1), (11, 1), (11, 1)]
    exigir(MUESTRA == len(izquierda) == len(derecha), "longitud de bloque")

    def bloque():
        valores, pred = zip(*(pagos(z, a, b) for a, b in product(izquierda, derecha)))
        return ({a: sum(v[a] for v in valores)/len(valores) for a in CLASES},
                sum(pred)/len(pred))

    tope, _ = precios(z)
    orig, p0 = bloque()
    izquierda[1] = (5, 0)
    derecha[2] = (11, 9)
    nuevo, p1 = bloque()
    perdidos = sum(max(R(0), orig[q, 1]-nuevo[q, 1])/q for q in P)
    exigir(0 < perdidos <= 4*R(2, MUESTRA), "pagos destruidos por dos sustituciones")
    exigir(abs(p1-p0) <= 2*R(2, MUESTRA), "cambio de predicción")
    actual = {a: z[a]*(1+RHO*(nuevo[a]-tope[a])) for a in CLASES}
    total = {q: sum(actual[q, b] for b in range(q)) for q in P}
    exigir(all(x > 0 for x in actual.values()), "peso no positivo")
    identidad = sum((total[q]-1)/(q*RHO) for q in P)
    exigir(identidad == p1-sum(z[a]*tope[a]/a[0] for a in CLASES), "suma de pesos reales")
    return {a: actual[a]/total[a[0]] for a in CLASES}


def bloque_exhaustivo():
    """Árbol de todas las listas del bloque siguiente a las sustituciones."""
    exigir(min(P)**3 > N == max(P)**2 and S < 1, "banda del árbol")
    previo = {a: R(1, a[0]) for a in CLASES}
    z = ronda_modificada(previo)
    exigir(z != previo, "sin efecto de la historia")
    tope, exacto = precios(z)
    base = sum(z[a]*tope[a]/a[0] for a in CLASES)
    m = MUESTRA
    # Aquí D<=3, luego los pagos verdaderos y los recortados coinciden.
    pares = {(p, r): pagos(z, VERDAD[p], VERDAD[r]) for p, r in product(P, repeat=2)}
    mu = {q: prod(P)//q for q in P}
    masa = sum(mu.values())
    ley = {q: R(mu[q], masa) for q in P}
    exigir(all(ley[q]*S*q == 1 for q in P), "ley recíproca")
    listas = Counter(tuple(sorted(t)) for t in product(P, repeat=m))
    pesos = {t: listas[t]*prod(ley[q] for q in t) for t in listas}
    exigir(sum(pesos.values()) == 1, "masa de las listas")
    momentos = dict.fromkeys(P, R(0))
    extremos = {}
    escala = 10**8
    diferencia = R(0)
    for l, r in product(listas, repeat=2):
        ps = [pares[u, v] for u, v in product(l, r)]
        prob = pesos[l]*pesos[r]
        pr = sum(x[1] for x in ps)/(m*m)
        inf = sup = base-pr
        diferencia -= prob*pr
        for q in P:
            b = sum(x[0][q, 1] for x in ps)/(m*m)
            momentos[q] += prob*b*b
            diferencia += prob*b/q
            h = b-tope[q, 1]
            exigir(RHO*h >= R(-3, 8), "dominio de los logaritmos")
            inf += max(h-RHO*h*h, h/(1+RHO*h))/q
            sup += h/q
        extremos[l, r] = (inf*escala//1, -((-sup)*escala//1))

    for q in P:
        fila = {p: sum(ley[r]*pares[p, r][0][q, 1] for r in P) for p in P}
        alfa = sum(ley[p]*fila[p] for p in P)
        nu = sum(ley[p]*fila[p]**2 for p in P)
        xi = sum(ley[p]*ley[r]*pares[p, r][0][q, 1]**2 for p, r in pares)
        valor = ((m-1)**2*alfa**2+2*(m-1)*nu+xi)/(m*m)
        exigir(max(fila.values()) <= 4 and momentos[q] == valor <= 56, "índices compartidos")
        exigir(nu > alfa**2, "independencia espuria no detectada")

    # Cada nodo conserva cotas racionales de la media condicional de Z.
    # El denominador depende solo de la profundidad.
    def nodo(prefijo):
        if len(prefijo) == 2*m:
            return extremos[tuple(sorted(prefijo[:m])), tuple(sorted(prefijo[m:]))]
        hijos = {q: nodo(prefijo+(q,)) for q in P}
        ancho = max(t[1] for t in hijos.values()) - min(t[0] for t in hijos.values())
        exigir(m*ancho <= 18*escala*masa**(2*m-1-len(prefijo)), "recorrido condicional")
        return tuple(sum(mu[q]*hijos[q][i] for q in P) for i in (0, 1))

    inf, sup = nodo(())
    exigir(sup >= inf >= (diferencia+exacto-66*RHO)*escala*masa**(2*m), "media de (6)")
    return len(P)**(2*m), len(extremos)


def traslados():
    k = max(P)
    camino = {min(P)}
    d0 = {(q, 1) for q in P}
    orbitas = [{(q, 0 if q in camino else (1+j) % q) for q in P} for j in range(k)]
    exigir(all((5, 0) in a for a in orbitas), "ruta de respuestas cero")

    def grado(filas):
        return [sum(x in SITIOS[a] for a in filas) for x in range(1, N+1)]

    def perdida(v):
        return R(sum(map(exceso, v)), N)

    tope = perdida(grado(d0)) + R(k*len(P)+len(camino), N) + sum(R(1, q) for q in camino)
    for a, b in product(orbitas, repeat=2):
        va, vb, junto = map(grado, (a, b, a | b))
        wa, wb, wj = map(perdida, (va, vb, junto))
        dist = R(sum((exceso(u)-exceso(v))**2 for u, v in zip(va, vb)), N)
        error = R(len(P)**2, N)
        exigir(wa <= tope and wj <= 3*(wa+wb)/2+dist/2+2*error, "unión de traslados")
        exigir(dist <= 2*wj+4*error, "inversa de la unión")

    comun = set.union(*orbitas)
    exigir(sum(R(1, q) for q, j in comun) == R(11, 5), "coste de retener los once perfiles")
    # Una media de dos excesos y las sublistas de tres perfiles.
    u, v = map(grado, (orbitas[0], orbitas[1]))
    phi = [R(exceso(i)+exceso(j), 2) for i, j in zip(u, v)]
    media = sum(phi)/N
    norma = sum(y*y for y in phi)/N
    opciones = sorted(orbitas[0] | orbitas[1] | d0)
    beta = {a: a[0]*sum(phi[x-1] for x in SITIOS[a])/N for a in opciones}
    for bits in product((0, 1), repeat=len(opciones)):
        lista = {a for a, bit in zip(opciones, bits) if bit}
        tam = Counter(q for q, j in lista)
        masa = sum((R(tam[q], q) for q in P), R(0))
        diag = sum(R(tam[q], q)**2 for q in P)
        aciertos = sum(sum((R(1, q) for q, j in lista & a if q not in camino), R(0))
                        for a in orbitas)/k
        cota = sum((R(1, q)*(R(1, q)+R(1, k)) for q, j in lista if q not in camino), R(0))
        exigir(aciertos <= cota, "masa acertada en (20)")
        deficit = sum(max(R(0), S-beta[a])/a[0] for a in lista)
        y = grado(lista)
        r = masa/S
        izq = perdida(y)+sum((exceso(i)-r*j)**2 for i, j in zip(y, phi))/N + diag
        der = R(len(lista)**2, N) + r*r*(norma-S*S) + 2*r*(deficit+media)
        exigir(izq <= der, "forma finita de (17) con la diagonal")
    return k*k, 2**len(opciones)


def muestra_constante():
    medidas = []
    for n in (289, 997, 4096):
        primos = [q for q in range(2, 1 + isqrt(n))
                  if q**3 > n and all(q % j for j in range(2, 1 + isqrt(q)))]
        s = sum(R(1, q) for q in primos)
        phi = s - 1 + prod(R(q-1, q) for q in primos)
        exigir(0 < s < 1 and phi > 0, "exceso uniforme en A")
        grado_total = [0]*n
        grado_uno = [0]*n
        for q in primos:
            tamanos = Counter(x % q for x in range(1, n+1))
            elegido = max(range(q), key=lambda j: q*phi*tamanos[j])
            exigir(elegido == int(n % q != 0), "desempate de la muestra constante")
            for x in range(elegido or q, n+1, q):
                grado_total[x-1] += 1
                if elegido:
                    grado_uno[x-1] += 1
        propios = [p for p in primos if n % p]
        suma = len(propios)-1+sum((n-1)//(p*q) for p in propios for q in propios if p < q)
        perdida = sum(map(exceso, grado_total))
        exigir(grado_uno[0] == len(propios) and max(grado_uno[1:]) <= 2,
               "intersecciones triples fuera del centro")
        exigir(sum(map(exceso, grado_uno)) == suma <= perdida, "pérdida por parejas en A")
        exigir(perdida-suma <= sum(n//q for q in primos if not n % q), "divisores del tamaño")
        medidas.append((n, suma, perdida))
    return medidas


def logaritmo(x):
    r = 1 - 1/x
    exigir(0 < r < 1, "argumento del logaritmo")
    a = sum(r**j/j for j in range(1, 111))
    return a, a+r**111/(111*(1-r))


def raiz(x):
    return R(isqrt(10**32*x.numerator//x.denominator), 10**16)


def cifras():
    u = R(9, 25)
    w, z = (x-1+R(2, 10**7) for x in logaritmo(1/u))
    l, h = raiz(w), raiz(z)+R(1, 10**16)
    exigir(0 < l*l <= w <= z < h*h, "intervalo de la raíz")
    exigir(u/(1+R(2, 10**7)) < R(35999993, 10**8), "supremo estricto")
    exigir(R(1, 324)-R(4, 5000) > R(1, 500) > R(1, 600), "coste de guiones")
    for m, eta in product((4, 100, 5001), (R(1, 8), R(2, 3), R(3, 10**8))):
        h0 = m*eta/162
        exigir(h0*eta-81*h0*h0/m == m*eta*eta/324, "exponente de Markov")
    salida = []
    (k1, a1), (k2, a2) = PARES
    exigir(2-M/a1 == R(2, 5) and 6*a2/5 < M < 2*a2, "cambio de régimen")
    for v, gamma, d, cotas in (
            (R(12, 25), R(11, 50), 31542, (315419, 315413)),
            (R(933, 2000), R(799, 4000), 30693, (306752, 306926))):
        s, t = logaritmo(v/u)
        exigir((3*v-1)/2 == gamma and 2*t/5 < l < h < s, "validez de (13)")
        exigir(R(d, 10**6) < s-1+u/v, "referencia de clases uniformes")
        intervalos = (((k1-M)*w+a1*s*s, (k1-M)*z+a1*t*t),
                      ((k2-M)*w+a2*(s-h)**2+M*s*l, (k2-M)*z+a2*(t-l)**2+M*t*h))
        fila = []
        for (lo, hi), cota in zip(intervalos, cotas):
            exigir(0 < lo <= hi < R(cota, 10**7) < R(d, 10**6), "umbral aditivo")
            exigir(lo*10**13//1 == hi*10**13//1, "precisión de las cifras")
            fila.append(lo*10**13//1)
        salida.append(tuple(fila))
    exigir(salida[0][0] > salida[0][1] and salida[1][1] > salida[1][0], "rama dominante")
    return salida


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    centro = sensibilidad(args.self_test)
    if args.self_test:
        return 2
    print("CONTROL_OK", centro, tramos(), certificados(), bloque_exhaustivo(),
          traslados(), muestra_constante(), cifras())
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Fallo as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
