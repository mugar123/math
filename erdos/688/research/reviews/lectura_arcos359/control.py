#!/usr/bin/env python3
"""B-359. Contrastes enteros de la lectura y de los anexos, sin entradas externas."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, prod


class Desvio(ValueError):
    """Una identidad o condición del ensayo no se cumple."""


def exigir(condicion, nombre):
    if not condicion:
        raise Desvio(nombre)


def primo(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def margenes(fallo=None):
    a, b, r, eta = map(F, ("0.582", "0.5821", "0.7905", "0.0001"))
    d, t, T, H = 2*r-1, r-b, r-a, 1-r
    e = sum(F(1, factorial(i)) for i in range(10))
    u, v = F("0.367880"), F("0.367882")
    beta, gamma = F("0.0004"), F("0.0003")
    ahorro = F("0.005" if fallo == "Burgess" else "0.004")
    exigir(T/3-b/9 > ahorro, "Burgess")
    sexto = (2*a-1-eta-2*(b-a))/3
    condiciones = (
        u*e-1, v-u, a*(1-v)-v, a-d, d-eta-F(1, 2), d-2*eta,
        d-eta-T, a-T, a-d-beta, beta-gamma, t-2*beta-gamma,
        gamma-2*eta, 2*a-1-eta-F("0.0079"),
        2*ahorro-(b-a)-3*eta-2*(T-t)-F("0.007"),
        2*t-F("0.717")*d, t-F("0.263")*(d+T), 1-d-T,
        3*T-b, sexto-F("0.054"), a-H-T, d-T, H-T-2*eta,
        2*t+2*d-r-max(d+T-t, 2*T), 2*(d-eta)-r,
        2*(2*a-1)-(2*b-a-2*t), b-d-eta)
    exigir(min(condiciones) > 0 and H-t == b-d, "márgenes")
    return len(condiciones), str(sexto)


# Cambian las escalas finitas. D=256 y se incluyen los dos extremos 4 y 8.
M, R, D, c = 4096, 1024, 256, F(1, 16)
P = (257, 263, 269, 271, 277)
radio = c/M


def candidatos(p):
    return range((R+p-1)//p, (2*R+p-1)//p)


def tercera(p, q, l, t, fallo=None):
    """Contrastar (10) por t y signo, manteniendo libres t' y t''."""
    s = p*t
    directas, red = set(), set()
    cortos, recuperados = set(), set()
    B = 3
    for j in candidatos(q):
        u = q*j
        if gcd(s, u) != 1:
            continue
        for e0 in range(-B, B+1):
            if not e0:
                continue
            for z in range(-3*B, 3*B+1):
                v0, resto = divmod(u*e0+s*z, l)
                if resto or (l*v0)**2 + (R*e0)**2 >= (B*R)**2:
                    continue
                cortos.add((j, e0, z))
                recuperados.add((-s*z*pow(q*e0, -1, l) % l, e0, z))
        inv = pow(u, -1, s)
        for signo, modulo in product((-1, 1), range(4, 9)):
            d = signo*modulo
            if gcd(d, s*u) != 1:
                continue
            h = d*inv % s
            g, resto = divmod(h*u-d, s)
            exigir(not resto and 0 < g < u and gcd(g, u) == gcd(h, s) == 1,
                   "fracciones")
            x, y = F(h, s), F(g, u)
            a, b = max(x, y)-radio, min(x, y)+radio
            exigir(0 < a < b < 1 and b-a == 2*radio-F(abs(d), s*u)
                   and b-a >= 3*radio/2, "arco")
            for k in candidatos(l):
                w = l*k
                inicio = (a-radio)*w
                fin = (b+radio)*w
                for f in range(-(-inicio//1), fin//1+1):
                    if gcd(f, w) == 1 and 0 < f < w:
                        directas.add((j, d, k, f))
                # Desde la red, (11) determina e en el intervalo centrado.
                v = d*k
                e = (l*v*inv+s//2) % s-s//2
                if abs(e) > 8*c*D:
                    continue
                f, resto = divmod(h*w-e, s)
                exigir(not resto and (l*v-u*e) % s == 0, "red")
                if gcd(f, w) == 1 and 0 < f < w and inicio <= f <= fin:
                    if fallo != "signo" or d > 0:
                        red.add((j, d, k, f))
    exigir(directas == red, "signo")
    exigir(cortos == recuperados, "excepción")
    return len(directas), len(cortos)


def redes(fallo=None):
    """Recuento independiente de las parejas de múltiplos con vector corto."""
    totales = Counter()
    for p, q, l in permutations(P, 3):
        for t in candidatos(p):
            casos, cortos = tercera(p, q, l, t, fallo)
            totales["ternas"] += casos
            totales["cortos"] += cortos
            s = p*t
            V = s//D
            js = [j for j in candidatos(q) if gcd(s, q*j) == 1]
            ks = list(candidatos(l))
            por_paso, por_divisor = set(), set()
            for j, k in product(js, ks):
                for i, h in product(range(-V, V+1), repeat=2):
                    if i*i+h*h > V*V or not (i or h):
                        continue
                    if (l*k*i-q*j*h) % s == 0:
                        exigir(i*h != 0, "ejes")
                        por_paso.add((j, k, i, h))
            for X in range(-V*max(ks), V*max(ks)+1):
                Y = (l*X*pow(q, -1, s)+s//2) % s-s//2
                if not X*Y:
                    continue
                for j, k in product(js, ks):
                    i, h = X//k, Y//j
                    if X % k or Y % j or i*i+h*h > V*V:
                        continue
                    if fallo != "divisor" or X > 0:
                        por_divisor.add((j, k, i, h))
            exigir(por_paso == por_divisor, "divisor")
            totales["vectores"] += len(por_paso)
    exigir(len(totales) == 3 and min(totales.values()) > 0, "testigos de red")
    return tuple(totales.values())


def cortes(fallo=None):
    """Dos aristas verdaderas de signos opuestos con factores 5 y 7."""
    p, s, h = 269, 1076, 189
    theta = F(h, s)
    vecinos = [(257, 1799, 316, 270), (271, 1355, 238, 1346)]
    grilla = {F(0), F(1)}
    filas = []
    for q, u, g, x in vecinos:
        exigir(x % p == 1 and u % q == 0 and gcd(s, u) == 1
               and abs(theta-F(g, u)) <= radio, "ejemplo")
        for paso, num in ((s, h), (u, g)):
            fila = range((x-1) % paso+1, M+1, paso)
            grilla.update((-theta*z) % 1 for z in fila)
            filas.append((fila, paso, num))
    grilla = sorted(grilla)
    masa = F()
    for a, b in zip(grilla, grilla[1:]):
        rho = (a+b)/2
        terminos = [{n*z-m*((theta*z+rho)//1) for z in fila}
                    for fila, m, n in filas]
        if any(len(conjunto) != 1 for conjunto in terminos):
            continue
        masa += b-a
        for i, (q, u, g, x) in enumerate(vecinos):
            w, z = (next(iter(v)) for v in terminos[2*i:2*i+2])
            d = h*u-g*s
            if fallo == "altura":
                z += 1
            exigir(abs(d) in (5, 7) and w*u-z*s == d*x
                   and w*g-z*h == d*((theta*x+rho)//1)
                   and gcd(d, w*u-z*s, w*g-z*h) == abs(d), "altura")
    exigir(masa >= 1-4*c, "corte común")
    # El mismo factor en dos posiciones es posible antes de retirar.
    u, v = 257*4, 277*6
    exigir(611*u-467*1345 == -7 and 611*v-755*1345 == 7, "colisión")
    j = (u+v)//1345
    k = (u+v)//(p*j)
    exigir(k == 5 and j == 2, "múltiplo recuperado")

    def comunes(r, t):
        return set.intersection(*({z*m % p for z in range(-((M-1)//m), (M-1)//m+1)}
                                  for m in (r, t)))

    exigir(len(comunes(257, 271)) == 5 and len(comunes(u, v)) == 5,
           "sin anclaje")
    pasos = (257, 271) if fallo == "anclaje" else (1799, 1355)
    exigir(comunes(*pasos) == {0}, "anclaje")
    return str(masa), j, k


def eliminacion(fallo=None):
    """En (15) se recupera el paso central usando el coeficiente con signo."""
    total = distintos = 0
    for p, q, l in permutations(P, 3):
        for i, k in product(candidatos(q), candidatos(l)):
            for u, v in product((-2, -1, 1, 2), repeat=2):
                diferencia = v*q*i-u*l*k
                exigir(diferencia != 0, "coeficiente")
                if diferencia % p:
                    continue
                directos = {(t, diferencia//(p*t)) for t in candidatos(p)
                            if diferencia % (p*t) == 0}
                invertidos = set()
                for j in range(-8, 9):
                    if j == 0 or (fallo == "coeficiente" and j == 2):
                        continue
                    t, resto = divmod(diferencia, j*p)
                    if not resto and t in candidatos(p):
                        invertidos.add((t, j))
                exigir(directos == invertidos, "coeficiente")
                total += len(directos)
                distintos += sum(j < 0 for t, j in directos)
    exigir(0 < distintos < total, "signos de j")
    # El coste por retirar la arista más ligera cancela el T del visitante.
    for q, l in combinations(P, 2):
        X, Y = F(R, l), F(R, q)
        cociente = Y/X if fallo == "coste" else X/Y
        exigir(X < Y and cociente*Y == X, "coste")
    return total, distintos


def momentos(fallo=None):
    casos = distintos = 0
    for p in (23, 31, 47, 53):
        Q = [q for q in range(11, 150) if primo(q) and q != p]
        for J in (4, 6, 9):
            I = range(1, J+1)
            hist = Counter(q*i % p for q in Q for i in I)
            triples = Counter(prod(t) % p for t in product(I, repeat=3))
            sexto = sum(n*n for n in triples.values())
            energia = sum(n*n for n in hist.values())
            restos = Counter(q % p for q in Q)
            cuentas = sum(n*n for n in restos.values())
            exigir(energia**3 <= cuentas**2 * len(Q)**2 * sexto,
                   "Hölder")
            por_entero = Counter(prod(t) for t in product(I, repeat=3))
            maximo = max(por_entero.values())*(1+J**3//p)
            if fallo == "productos":
                maximo = max(por_entero.values())
            exigir(max(triples.values()) <= maximo, "productos")
            for u, v in product((-2, -1, 1, 2), repeat=2):
                directo = sum((u*q*i-v*r*j) % p == 0
                              for q, r, i, j in product(Q, Q, I, I))
                via_restos = sum(n*hist[u*x*pow(v, -1, p) % p]
                                 for x, n in hist.items())
                exigir(directo == via_restos <= energia, "congruencias")
                distintos += int(directo < energia)
                casos += 1
    exigir(distintos > 0, "caso no diagonal")
    return casos, distintos


def determinante(filas):
    if not filas:
        return 1
    return sum((-1)**i * a * determinante([r[:i]+r[i+1:] for r in filas[1:]])
               for i, a in enumerate(filas[0]) if a)


def menores(fallo=None):
    """Las filas muestreadas no tienen por qué formar una base de su retículo."""
    colores = (5, 7, 11, 13)
    producto = prod(colores)
    muestra = [(5, 0), (0, 7), (1, 1), (2, 3)]
    A = [r+(0, 0, 0) for r in muestra]
    aristas = {}
    for i in range(3):
        coordenadas = []
        for j in range(4):
            ell = colores[(i+j) % 4]
            unidad = 2+(i+j) % 3
            aristas[i, j] = ell, unidad
        for k in range(2):
            coordenadas.append(next(x for x in range(producto)
                if all((x-u*muestra[j][k]) % ell == 0
                       for (r, j), (ell, u) in aristas.items() if r == i)))
        A.append(tuple(coordenadas)+tuple(producto*int(m == i) for m in range(3)))
    total = repetidos = ajenos = 0
    for tam in (2, 3, 4):
        for S in combinations(range(4), tam):
            for F0 in combinations(S, 2):
                orden = F0+(4, 5, 6)
                original = [A[i] for i in orden]
                valor = determinante(original)
                exigir(valor != 0, "base")
                cargo = Counter()
                for ell in colores:
                    nuevo = original.copy()
                    for (i, j), (q, u) in aristas.items():
                        if q != ell or j not in S:
                            continue
                        nuevo[i+2] = tuple(x-u*y for x, y in zip(nuevo[i+2], A[j]))
                        exigir(all(x % ell == 0 for x in nuevo[i+2]), "fila")
                        cargo[ell] += 1
                        ajenos += int(j not in F0)
                    exigir(determinante(nuevo) == valor, "valor")
                if fallo == "potencia" and cargo[5] == 3:
                    valor //= 5
                exigir(valor % prod(q**n for q, n in cargo.items()) == 0, "potencia")
                repetidos += int(max(cargo.values()) == 3)
                total += 1
    exigir(ajenos > 0 and repetidos > 0 and 2*400*F(96, 200) == 384 < 400
           and 23**2 > 500, "muestras")
    return total, repetidos, ajenos


def progresion(fallo=None):
    """Otra escala para el anexo. Las frecuencias inversas son distintas."""
    p = 1000003
    m = 200*p
    Q = (5466683, 5625017, 6222241, 6400019, 6642877, 7777801, 8000023,
         9750029, 9833363)
    exigir(all(primo(q) for q in (p,)+Q) and len({q % p for q in Q}) == len(Q),
           "etiquetas")
    h = p//(16*((m-1)//min(Q)))
    exigir((len(Q)//2)*(h+1)**2 > 4*p, "Parseval")
    opciones = [{q*z % p: z for z in range(-((m-1)//q), (m-1)//q+1)} for q in Q]
    B = set(opciones[0]) & set(opciones[1])
    exigir(B == set.intersection(*(set(tabla) for tabla in opciones)), "muestra")
    exigir(B == {k % p for k in range(-2, 3)}, "progresión")
    bases = [(96+i)*p+1 for i in range(len(Q))]
    permitidas = []
    for k in range(-2, 3):
        zs = [tabla[k % p] for tabla in opciones]
        if fallo == "dirección" and k == 2:
            zs[1] += 1
        exigir(zs == [k*tabla[1] for tabla in opciones], "dirección")
        visitas = [x+q*z for x, q, z in zip(bases, Q, zs)]
        if all(1 <= x <= m for x in visitas):
            permitidas.append(k)
    exigir(permitidas == [-1, 0, 1], "intervalo")
    return len(B), len(permitidas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    grupos = [(margenes, ("Burgess",)), (redes, ("signo", "divisor")),
              (cortes, ("altura", "anclaje")), (eliminacion, ("coeficiente", "coste")),
              (momentos, ("productos",)),
              (menores, ("potencia",)), (progresion, ("dirección",))]
    if args.self_test:
        detectados = []
        for prueba, fallos in grupos:
            for fallo in fallos:
                try:
                    prueba(fallo)
                except Desvio as error:
                    if str(error) != fallo:
                        raise
                    detectados.append(fallo)
                else:
                    raise RuntimeError("mutación no detectada en "+fallo)
        raise Desvio(", ".join(detectados))
    print("CONTROL_OK", *(prueba() for prueba, _ in grupos))


if __name__ == "__main__":
    try:
        main()
    except Desvio as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
