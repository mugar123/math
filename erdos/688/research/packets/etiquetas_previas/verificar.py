#!/usr/bin/env python3
"""B-346. Controles racionales del recorte, los precios y la lectura común."""

import argparse
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

N = 32768
P = (37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
S = sum(F(1, p) for p in P)
M = isqrt((max(P)**3-1)//N) + 1
LEY = {q: 1 / (S*q) for q in P}
Z = {q: 777 % q for q in P}
ALT = {q: (Z[q]+1) % q for q in P}


class Fallo(Exception):
    """Falsación determinista."""


def exigir(c, detalle):
    if not c:
        raise Fallo(detalle)


def k(modo, d):
    if modo == "A":
        return F(1, d)
    if modo == "B":
        return F(1, 2*d) if d < 4 else F(1, 2*(d-1))-F(1, (d-1)**3)
    tabla = {2: F(2, 3), 3: F(1, 2), 4: F(53, 100), 5: F(7, 25)}
    a = tabla.get(d, F(1, 5) if d <= 10 else 0)
    return (F(d, 2)-a)/(d*(d-1))


def precio(modo, b):
    if b < 2 or modo == "A":
        return F(0)
    if modo == "B" and b == 3:
        return F(67, 100)
    return 1-F(1, b)


def recorte(modo, d, y, techo):
    a = k(modo, 2+int(y))
    izq = (d-2)*min(a, F(techo, d)) - y*a
    der = (d-2-y)*k(modo, d)
    exigir(izq >= der, f"recorte {techo}/D, modo {modo}, d={d}, y={y}, holgura {izq-der}")
    return int(a > F(techo, d))


def malla():
    cuentas = []
    for modo in "ABC":
        exigir(all(0 <= k(modo, d+1) <= k(modo, d) <= F(1, d) for d in range(2, 100)),
               "pendientes")
        cuentas.append(sum(recorte(modo, d, F(y, 4), 2)
                           for d in range(2, 43) for y in range(0, 177)))
    exigir(min(cuentas) > 0, "ensayo sin recorte")
    return tuple(cuentas)


def filas(z):
    return {p: set(range(z[p] or p, N+1, p)) for p in P}


def grado(xp):
    d = [0]*(N+1)
    for sitios in xp.values():
        for i in sitios:
            d[i] += 1
    return d


def ensayar_parejas():
    exigir(all(not any(q % j == 0 for j in range(2, isqrt(q)+1)) for q in P), "primos")
    exigir(max(P)**2 <= N < min(P)**3 and S < 1 and sum(LEY.values()) == 1, "banda")
    exigir((M-1)**2*N < max(P)**3 <= M*M*N, "longitud")
    verdaderas, nuevas = filas(Z), filas(ALT)
    d, alt = grado(verdaderas), grado(nuevas)
    resultados = []
    for modo in "ABC":
        # Cada primo escoge su clase verdadera con probabilidad 1/16, o la alternativa.
        ab = {q: {} for q in P}
        pred = 0
        oculto = 0
        contraste = 0
        for p, r in product(P, repeat=2):
            celdas = verdaderas[p] & verdaderas[r] if p != r else set()
            factor = S*S*p*r/N
            exigir(factor*len(celdas) <= 2, "masa de pareja")
            pago = 0
            suma = 0
            aportes = dict.fromkeys(P, 0)
            for x in celdas:
                y = F(d[x]-2+15*alt[x], 16)
                a = k(modo, 2+int(y))
                pago += y*a
                tope = min(a, F(2, d[x]))
                suma += (d[x]-2)*tope
                for q in P:
                    if q not in (p, r) and x in verdaderas[q]:
                        aportes[q] += q*factor*tope
            exigir(factor*pago <= 2 and factor*suma <= 4, "cambio por dato")
            exigir(factor*suma == sum(F(aportes[q], q) for q in P), "identidad (4)")
            pred += LEY[p]*LEY[r]*factor*pago
            oculto += LEY[p]*LEY[r]*factor*suma
            for q in P:
                exigir(0 <= aportes[q] <= 2*M*M, "terna")
                ab[q][p, r] = aportes[q]
        for x in range(1, N+1):
            if d[x] >= 2:
                f = F(d[x]+15*alt[x], 16)
                c = F(d[x], 16)
                contraste += (d[x]-1)*k(modo, d[x])*(d[x]*(d[x]-2-f)+2*c)/N
        exigir(oculto-pred >= contraste, "comparación después de quitar las dos anclas")
        maximo = 0
        for q in P:
            h = ab[q]
            exigir(all(h[p, r] == h[r, p] for p, r in h), "simetría")
            fila = {p: sum(LEY[r]*h[p, r] for r in P) for p in P}
            exigir(max(fila.values()) <= 4, "media condicional")
            media = sum(LEY[p]*fila[p] for p in P)
            simple = sum(LEY[p]*fila[p]**2 for p in P)
            doble = sum(LEY[p]*LEY[r]*h[p, r]**2 for p, r in h)
            total = ((M-1)**2*media**2+2*(M-1)*simple+doble)/M**2
            exigir(total <= media**2+8*media/M+2*media <= 56, "segundo momento (5)")
            maximo = max(maximo, total)
        resultados.append((str(oculto-pred-contraste), str(maximo)))
    return resultados


def ley_incrementos():
    # Comparar sustituciones individuales con la derivada en una distribución producto.
    n = 6
    perfiles = [tuple(int(i < d) for i in range(n)) for d in range(n+1)]
    estados = list(product((0, 1), repeat=n))
    prob = {b: prod(F(2+i if v else 7-i, 9) for i, v in enumerate(b)) for b in estados}
    exigir(sum(prob.values()) == 1, "masa de la ley")
    for modo in "BC":
        inc = [sum(prob[b]*precio(modo, 1+sum(b)-b[i]) for b in estados)
               for i in range(n)]
        for a in perfiles:
            izq = sum((F(2+i, 9)-a[i])*inc[i] for i in range(n))
            der = 0
            for b in estados:
                c = sum(x*y for x, y in zip(a, b))
                der += prob[b]*((sum(b)-c)*precio(modo, sum(b))
                                -(sum(a)-c)*precio(modo, sum(b)+1))
            exigir(izq == der, "sustituciones individuales")
    return len(perfiles)*len(estados)*2

def desplazamientos():
    k = max(P)
    muestra = {37, 43}
    listas = {p: {(Z[p]+t) % p for t in (0, 1, 7)} for p in P}
    base = filas(Z)
    d = grado(base)
    perder = lambda g: F(sum(max(y-1, 0) for y in g), N)
    w = perder(d)
    top = w + F(k*len(P), N) + sum(F(1, q)+F(1, N) for q in muestra)
    aciertos = 0
    perfiles = []
    for j in range(k):
        a = {p: 0 if p in muestra else (Z[p]+j) % p for p in P}
        x = filas(a)
        h = grado(x)
        exigir(perder(h) <= top, "incidencias de traslado")
        aciertos += sum(F(1, p) for p in P if p not in muestra and a[p] in listas[p])
        if j < 5:
            perfiles.append(x)
    techo = sum(F(len(listas[p]), p)*(F(1, p)+F(1, k)) for p in P if p not in muestra)
    exigir(0 < aciertos/k <= techo, "promedio de respuestas")
    for x in perfiles:
        h = grado(x)
        union = grado({p: base[p] | x[p] for p in P})
        comun = grado({p: base[p] & x[p] for p in P})
        exigir(all(a*b-c-max(a-1, 0)*max(b-1, 0) ==
                   (u-1 if a and b else 0)
                   for a, b, c, u in zip(d, h, comun, union)), "coincidencias de clase")
        distancia = F(sum((max(a-1, 0)-max(b-1, 0))**2 for a, b in zip(d, h)), N)
        e = F(len(P)**2, N)
        exigir(perder(union) <= F(3, 2)*(w+perder(h))+distancia/2+2*e, "directa (16)")
        exigir(distancia <= 2*perder(union)+4*e, "inversa (16)")
    return str(aciertos/k), str(techo)


def cotas_log(t):
    x = (t-1)/(t+1)
    exigir(0 < x < 1, "argumento del logaritmo")
    a = 2*sum(x**j/j for j in range(1, 48, 2))
    return a, a+2*x**49/(49*(1-x*x))


def cifras():
    w, w1 = (a-1+F(2, 10**7) for a in cotas_log(F(25, 9)))
    m, u, r = F(4, 45), F(9, 25), F(147145, 10**6)
    exigir(w1 < r*r, "extremo de la raíz")
    exigir(F(36, 100)/(1+F(2, 10**7)) < F(35999993, 10**8), "corte")
    exigir(F(1, 324)-F(4, 5000) > F(1, 500), "sustituciones")
    salidas = []
    for v, gamma, a1, a2, d in (
            (4800, 22000, 315419, 315413, 31542),
            (4665, 19975, 306752, 306926, 30693)):
        v = F(v, 10000)
        exigir((3*v-1)/2 == F(gamma, 100000), "potencia")
        s, sup = cotas_log(v/u)
        exigir((2*sup/5)**2 < w and r < s, "validez del intervalo")
        f1 = (F(4, 3)-m)*w1 + sup*sup/18
        f2 = (F(787, 600)-m)*w1 + F(33, 500)*(sup-r)**2 + m*sup*r
        exigir(f1 < F(a1, 10**7) and f2 < F(a2, 10**7), "tabla de (13)")
        exigir(max(a1, a2) < 10*d and F(d, 10**6) < s-1+u/v, "escala aleatoria")
        salidas.append((int(10**9*f1), int(10**9*f2)))
    return salidas


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        recorte("A", 4, F(1), 1)
        return 2
    print("CONTROL_OK", malla(), ensayar_parejas(), ley_incrementos(), desplazamientos(), cifras())
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Fallo as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
