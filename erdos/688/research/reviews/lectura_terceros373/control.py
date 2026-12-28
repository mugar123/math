#!/usr/bin/env python3
"""B-373. Contrastes enteros de una lectura independiente."""

import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod


class Desvio(Exception):
    """Falla una comparación concreta."""


def exigir(condicion, causa):
    if not condicion:
        raise Desvio(causa)


@lru_cache(None)
def primo(n):
    if n < 3 or n % 2 == 0:
        return n == 2
    return all(n % i for i in range(3, isqrt(n) + 1, 2))


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def resta(a, b):
    return a[0]-b[0], a[1]-b[1]


def veces(c, a):
    return c*a[0], c*a[1]


def potencias(falso):
    a, b = F(291, 500), F(5821, 10000)
    h, H = (1-b)/2, (1-a)/2
    m, R, E = F(".501"), F(".4994"), F(".001")
    C, s, L = F(".243"), F(".0575"), b-a
    n = 2*H+L
    j, k = F(".438"), F(".022")
    B = F(".419")
    A = (1+b)/2
    w = F(".1641")
    hr = (1-F(".58204"))/2
    perdidas = [
        2*R-2*h+n, 10*s+n,
        1+L+2*b-1-2*h+4*E,
        b+2*C-2*h+4*E+n+m-a,
        b+2*C-2*h+4*E+(n+m)/2+L-2*s,
    ]
    principal = 2*b-a+2*H+1+b-8*h
    diagonal = max(A+4*B, 8*B-a)
    activacion = A+F("1.024")-6*h
    # El consumo de los candidatos se compara con todas las incidencias.
    consumo = w+2*h+A+2*hr-h
    disponible = 2*b+2*h
    condiciones = [
        2*m-b-2*H > m-R, 3*2*H > b, 5*C > 2*b,
        max(perdidas) < F(".9995"), 2*H-C == F(".175"),
        H+F(".0011")+F(".323")+b/2-a < C,
        F(".0011")+F(".323")+F(".5")-a < C,
        H+F(".30")+b/2-a+2*E+k < C,
        F(".30")+F(".5")-a+k < C, j+L < 2*h+k,
        2*H+F(".019") < j, m-2*h < F(".084"),
        principal < F(".911"), 8*H < 2,
        diagonal-2 < F(".771"), F(".771")-h+n < 1,
        4*H+2*B-(1+a)/2 < F("1.024"),
        5*H/2+3*L/4+F(".5") < F("1.024"), 2*H < B,
        activacion < F(".562") < a,
        (m+2*L-a)/3 < -F(".026"), 6*E+L < F(".026"),
        2*b-F(".5") < 1, 2*w+H < a,
        w+2*h+L == b, w+2*h == a,
        1+h-2*b-F(".04") > 0,
        2+2*h-2*b-F(".04") == F("1.2137"),
        F("1.2137")-2*b+F(".01") == F(".0595"),
        3-3*b == F("1.2537"), F("1.5")-5*b/2-F(".04") > 0,
    ]
    exigir(all(condiciones), "márgenes")
    exigir(consumo + (L if falso else 0) < disponible, "reserva de visitantes")
    u, v = F(".367880"), F(".367882")
    exigir(u*sum(F(1, factorial(i)) for i in range(10))-1 == F(1277, 907200000)
           and a*(1-v)-v == F(2669, 250000000) and u < v, "traslado")
    return len(condiciones), str(max(perdidas)), str(disponible-consumo)


def curvas(falso):
    # Y = X², rectas Y ± X = 2, característica 11, grado de prueba cinco.
    xs = [i+11*j for i in (1, 9, 2, 10) for j in range(2+(i != 10))]
    grupos = Counter()
    for x in xs:
        signos = [s for s in (-1, 1) if (x*x+s*x-2) % 11 == 0]
        exigir(len(signos) == 1, "marcas de la parábola")
        grupos[abs(signos[0]) if falso else signos[0]] += 1
    # 1, X, Y, XY, ..., Y^5 dan en la gráfica el Vandermonde.
    d = prod(abs(x-y) for x, y in combinations(xs, 2))
    v = 0
    while d % 11 == 0:
        v += 1
        d //= 11
    piso = sum(i//2 for n in grupos.values() for i in range(n))
    exigir(v == piso == 10, "fusionar pendientes en un primo")
    return len(xs), v


def red(falso):
    casos = coincidencias = defectos = 0
    for s, t in [(42, 30), (60, 84), (90, 54), (45, 75)]:
        g = gcd(s, t)
        for i, j in [(1, 1), (-1, 2), (3, 5), (4, -5)]:
            for w in range(2, 19):
                if (i*s-j*t) % w:
                    continue
                paso = w//gcd(w, (i*s-j*t)//g)
                d = g if falso else g//paso
                tabla = Counter(s*y-t*x for x in range(1, s) for y in range(1, t)
                                if (i*x-j*y) % w == 0)
                exigir(all(z % (w*d) == 0 and n <= d for z, n in tabla.items()),
                       "primitividad en la subred")
                casos += 1
                coincidencias += sum(tabla.values())
                defectos += paso > 1
    exigir(defectos > 0, "red sin contraste")
    return casos, coincidencias, defectos


def altura(falso):
    # Ternas de tres sitios de [1,400], con signos y vecinos de restos repetidos.
    p, x, C = 23, 181, 4
    vecinos = [q for q in range(24, 97) if primo(q)]
    cuentas = []
    for signo in (1, -1):
        izq = Counter(q*v % p for q in vecinos for v in range(1, C+1))
        der = Counter(signo*r*k % p for r in vecinos for k in range(1, C+1))
        cuentas.append(sum(izq[a]*der[a] for a in range(p)))
    aciertos = Counter()
    for q, r in product(vecinos, repeat=2):
        if q == r:
            continue
        for y in range(x % p, 401, p):
            for z in range((x-1) % q+1, 401, q):
                if len({x, y, z}) < 3 or (y-z) % r:
                    continue
                a, b, c = (y-x)//p, (z-x)//q, (y-z)//r
                g = gcd(a, b, c)
                if max(abs(a), abs(b), abs(c)) > C*g:
                    continue
                signo = 1 if falso else (-1 if b*c > 0 else 1)
                exigir((q*(abs(b)//g)-signo*r*(abs(c)//g)) % p == 0,
                       "signos de los índices")
                aciertos[signo] += 1
    exigir(len(aciertos) == 2, "falta un signo")
    return tuple(cuentas), aciertos[1], aciertos[-1]


def candidatos(falso):
    # Se amplía la ventana a nu=1/4 para estudiar la unicidad en ejemplos pequeños.
    M, P = 4000, [67, 71, 73, 79, 83, 89, 97, 101, 103]

    def rango(p, k):
        return [i for i in range(1, 20) if M <= p*(k*i)**2 < 4*M]

    total = fallos = 0
    for p, q in combinations(P, 2):
        for t, u in product(rango(p, 1), rango(q, 1)):
            if gcd(t, u) != 1:
                continue
            lista, primitivos = Counter(), Counter()
            for i, j in product(rango(p, 4), rango(q, 4)):
                n = p*t*i-q*u*j
                exigir(0 < abs(n) < M, "salto de la lista")
                for r in P:
                    if r in (p, q) or n % r:
                        continue
                    lista[r] += 1
                    if falso or gcd(i, j) == 1:
                        primitivos[r] += 1
            exigir(not primitivos or max(primitivos.values()) == 1,
                   "retirar la coprimalidad")
            total += sum(primitivos.values())
            fallos += sum(k > 1 for k in lista.values())
    exigir(total*fallos > 0, "lista sin contraste")
    return total, fallos


def inversa(n):
    resultado = 1
    for p in range(2, n+1):
        if n % p == 0 and primo(p):
            if n % (p*p) == 0:
                return 0
            resultado *= -1
    return resultado


def energia(falso):
    s, B = 31*24, 25
    lista = [r for r in range(37, 127) if primo(r)]
    original = Counter((r*k) % s for r in lista for k in range(1, B+1))
    e = sum(c*c for c in original.values())
    bruto = 0
    principal, octavo = F(0), F(0)
    segundo = conductores = 0
    for g in range(1, B+1):
        if s % g:
            continue
        n = s//g
        phi = sum(gcd(i, n) == 1 for i in range(n))
        ks = [k for k in range(1, B//g+1) if gcd(n, k) == 1]
        frecs = Counter(k*r % n for r in lista for k in ks)
        bruto += sum(c*c for c in frecs.values())
        principal += F((len(lista)*len(ks))**2, phi)
        segundo += sum(c*c for c in Counter(r % n for r in lista).values())
        # Ortogonalidad. El octavo momento usa cuatro factores en cada lado.
        pares = Counter(k*l % n for k, l in product(ks, repeat=2))
        cuaternas = Counter()
        for x, y in product(pares, repeat=2):
            cuaternas[x*y % n] += pares[x]*pares[y]
        octavo += sum(c*c for c in cuaternas.values()) - F(len(ks)**8, phi)
        # Comparamos los vectores enteros de residuos antes de aplicar el carácter.
        for d in range(2, n+1):
            if n % d:
                continue
            directo = Counter(k % d for k in ks)
            inducido = Counter()
            for h in range(1, n//d+1):
                if (n//d) % h or (falso and h > 1):
                    continue
                for a in range(1, B//(g*h)+1):
                    if gcd(h*a, d) == 1:
                        inducido[h*a % d] += inversa(h)
            exigir(inducido == directo, "carácter sin exclusiones")
            conductores += 1
    exigir(bruto == e and (e-principal)**4 <= segundo**3*len(lista)**2*octavo,
           "energía de las frecuencias")
    return e, conductores, str(principal), str(octavo)


# Pendiente racional común, con fase de partida cero.
DEN = 10**39
NUM = isqrt(3*DEN*DEN)-DEN


def punto(x, M):
    y, fase = divmod(x*NUM, DEN)
    exigir(1 <= x <= M and DEN <= 10*fase <= 9*DEN, "entero y fase")
    return x, y


def direccion(datos, M):
    p, t, h = datos
    s = p*t
    exigir(primo(p) and p*p > M and M <= p*t*t < 4*M and 0 < h < s,
           "parámetros primarios")
    exigir(gcd(s, h) == 1 and 1000*M*abs(h*DEN-NUM*s) <= DEN*s, "arco común")
    return s, h


def caminos(falso):
    # Para esta cuenta solo se usa el paso horizontal y se corta I en dos.
    M = 3600
    P = [p for p in range(61, 481) if primo(p)]
    vecinos = {p: {} for p in P}
    grados = Counter()
    celdas = {}
    for p, q in combinations(P, 2):
        a, b = 1+((p**3//6) % p), 1+((q**3//6) % q)
        x = a+p*((b-a)*pow(p, -1, q) % q)
        if x <= M:
            vecinos[p][q] = vecinos[q][p] = x
            grados[p, x] += 1
            grados[q, x] += 1
    L = max(grados.values())
    for r in P:
        t = 1+isqrt((M-1)//r)
        for p, q in combinations(sorted(l for l in vecinos[r] if l < r), 2):
            a, b = vecinos[r][p], vecinos[r][q]
            if a == b or (a-b) % (r*t):
                continue
            clave = p, q, 2*(a-1)//M, 2*(b-1)//M
            celdas.setdefault(clave, []).append((r, a, b))
    n = sum(map(len, celdas.values()))
    total = sum(len(c)**2 for c in celdas.values())
    buenos = malos = 0
    for lista in celdas.values():
        for (r, a, b), (s, u, v) in product(lista, repeat=2):
            exigir(a != v and b != u, "diagonal cruzada")
            if r != s and (falso or (a != u and b != v)):
                exigir(len({a, b, u, v}) == 4, "camino con un extremo repetido")
                buenos += 1
            else:
                malos += 1
    exigir(total*len(celdas) >= n*n and buenos+malos == total
           and n < malos <= 2*L*n and buenos > 0, "cuenta de ciclos")
    return L, n, len(celdas), total, malos, buenos


def ciclos(falso):
    M, r, s = 10**7, 4007, 6599
    ur = direccion((r, 58, 170133), M)
    us = direccion((s, 61, 294679), M)
    D = det(ur, us)
    exigir(D == -13, "determinante de referencia")
    casos = [
        ((44623, 236570, 13455), (10709, 4164, 9674391), 8, True),
        ((9241, 8171, 26653), (19697, 4164, 9872361), 7, False),
    ]
    salida = []
    for (p, a, b), (q, c, d), clase, iguales in casos:
        exigir(len({a, b, c, d}) == len({p, q, r, s}) == 4 and
               all(primo(l) and l*l > M for l in (p, q)), "ciclo sin diagonal")
        exigir(a % r == c % r == 157 and b % s == d % s == 257
               and (a-b) % p == (c-d) % q == 0, "una clase por primo")
        a, b, c, d = (punto(x, M) for x in (a, b, c, d))
        u, v = resta(a, c), resta(b, d)
        tp, tq = resta(a, b), resta(c, d)
        exigir(det(ur, tp) % abs(D) == det(ur, tq) % abs(D) == clase, "cociente")
        i, j = det(resta(tp, tq), us)//D, det(resta(tp, tq), ur)//D
        residual = resta(u, veces(i, ur))
        exigir(residual == resta(v, veces(j, us)) and residual[0] % (r*s) == 0,
               "resto común")
        lam = residual[0]//(r*s)
        w, z = det(ur, u)//r, det(us, v)//s
        exigir(61*w-58*z == lam*D and (lam == 0) == iguales, "diferencias de nivel")
        equivalentes = (det(ur, tp) - det(ur, tq)) % abs(D) == 0 if falso else w == z == 0
        exigir(equivalentes == iguales, "sustituir dos términos por un residuo")
        salida.append((clase, lam, w, z))
    return tuple(salida)


def modulo_grande(falso):
    # La suficiencia del resto en el anexo A solo usa las dos clases intermedias.
    # Hay también dos clases terminales reales, una fuera de la franja.
    M, B = 10**21, 21500
    r, s, q, p = 1674557811109, 1674534363121, 1671283606117, 68789483549
    vr = direccion((r, 29383, 36019485455762546), M)
    vs = direccion((s, 43721, 53595135703322748), M)
    vq = direccion((q, 26514, 32438938111855729), M)
    D = det(vr, vs)
    exigir(primo(p) and p*p > M and r//2 < s <= r and r*s > 2*M,
           "etiquetas del módulo grande")
    x = M//3
    sitios = x+vr[0], x, x-vq[0]+vs[0], x-vq[0]
    a, b, c, d = (punto(z, M) for z in sitios)
    tp, tq = resta(a, c), resta(b, d)
    exigir(len(set(sitios)) == 4 and tp[0] == 295156*p and tq == vq and
           resta(a, b) == vr and resta(c, d) == vs, "cuatro visitas distintas")
    exigir(all(B*abs(u) <= M and B*abs(w*DEN-u*NUM) <= DEN
               for u, w in (tp, tq)), "dos ventanas cortas")
    exigir(D == 653841170 and det(vr, tp) % D == det(vr, tq) % D == 275494875,
           "resto en módulo grande")
    exigir(abs(D)*(B//2 if falso else B)*r > 20000*M, "escala del determinante")
    return B, D, det(vr, tp) % D


def visitantes(falso):
    # Se verifican (1), las etiquetas de la franja, el ángulo y (6).
    # Los factores de los determinantes quedan fuera de la franja de (3).
    M = 10**21
    casos = [
        ((1674557811109, 29383, 36019485455762546),
         (1674534363121, 43721, 53595135703322748),
         (1671283606117, 26514, 32438938111855729), 481, 431, 653841170, 734653),
        ((1674579293159, 36121, 44279907592217279),
         (1674560621809, 45471, 55741237185873518),
         (1671285270833, 32099, 39272026537607494), 341, 466, 528541921, 59729),
        ((1674533489731, 34617, 42435027674760124),
         (1674530717813, 42551, 52160784401418652),
         (1671289774991, 45068, 55139302219873131), 260, 483, 425799808, 2341),
    ]
    # Con M = 10^21 se cancelan antes las potencias de diez comunes.
    exigir(167**500 > 10**1111 and 1675**10000 < 10**32241 and
           1671**25000 > 10**80571 and 1672**50000 < 10**161163, "extremos enteros")
    nodos, fijas, visitas, resumen = [], {}, [], []
    for z, (a, b, v, i, j, d, ell) in enumerate(casos):
        p, t, _ = a
        q, u, _ = b
        r, w, _ = v
        vp, vq, vr = (direccion(l, M) for l in (a, b, v))
        for l in (p, q, r):
            exigir(167*10**10 < l < 1675*10**9, "franja de etiquetas")
        exigir(1671*10**9 < r < 1672*10**9, "subfranja de candidatos")
        exigir(gcd(vp[0], vq[0]) == 1 and abs(det(vp, vq)) == d and
               (2000*d)**2 <= p*q <= (4000*d)**2 and primo(ell) and d % ell == 0,
               "ángulo y divisor")
        exigir(all(M < l*t0*t0 < 4*M for l, t0 in ((p, t), (q, u))), "pasos mayores")
        exigir(M <= p*(100*i)**2 < 4*M and M <= q*(100*j)**2 < 4*M
               and gcd(i, j) == 1, "ventana de índices")
        x0 = M//3+z*M//32
        x = next(x for x in range(x0, x0+10) if DEN <= 4*(x*NUM % DEN) <= 3*DEN)
        y, zeta = x+i*vp[0], x+j*vq[0]
        X, Y, Z = (punto(k, M) for k in (x, y, zeta))
        exigir(resta(Y, X) == veces(i, vp) and resta(Z, X) == veces(j, vq)
               and (y-zeta) % r == 0, "visitas levantadas")
        largo = resta(Y, Z)
        contenido = gcd(*largo)
        kappa = largo[0]//r
        nivel = det(largo, vr)//r
        g = gcd(t*i, u*j, kappa)
        exigir(d % contenido == kappa % contenido == 0 and
               (max(t*i, u*j, abs(kappa))//g)**1000 > M**243,
               "contenido y altura")
        exigir((nivel == 0) == (kappa % w == 0) and
               (nivel == 0 or r*(kappa//contenido)**2 > 300**2*M),
               "tercera dirección")
        nodos.extend((p, q, r))
        fijas.update({p: x, q: x})
        visitas.append((r, y, p, q, zeta))
        resumen.append((kappa, g, contenido, nivel))
    exigir(len(nodos) == len(set(nodos)) and any(w for _, _, _, w in resumen)
           and any(not w for _, _, _, w in resumen), "casos opuestos")
    for mascara in range(1 << len(casos)):
        residuos = fijas.copy()
        esperados = {frozenset((p, q)): fijas[p] for _, _, p, q, _ in visitas}
        for z, (r, y, p, q, zeta) in enumerate(visitas):
            elegido = mascara >> z & 1
            residuos[r] = y + (0 if falso else 1-elegido)
            if elegido:
                esperados[frozenset((p, r))] = y
                esperados[frozenset((q, r))] = zeta
        obtenidos = {}
        for p, q in combinations(nodos, 2):
            c = 1+(residuos[p]-1) % p
            x = c+p*((residuos[q]-c)*pow(p, -1, q) % q)
            if x <= M:
                obtenidos[frozenset((p, q))] = x
        exigir(obtenidos == esperados, "cambiar el subconjunto sin mover la clase")
    return 1 << len(casos), tuple(resumen)


PRUEBAS = [
    (potencias, "reserva de visitantes"),
    (curvas, "fusionar pendientes en un primo"),
    (red, "primitividad en la subred"),
    (altura, "signos de los índices"),
    (candidatos, "retirar la coprimalidad"),
    (energia, "carácter sin exclusiones"),
    (caminos, "camino con un extremo repetido"),
    (ciclos, "sustituir dos términos por un residuo"),
    (modulo_grande, "escala del determinante"),
    (visitantes, "cambiar el subconjunto sin mover la clase"),
]


def principal():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    salidas = [prueba(False) for prueba, _ in PRUEBAS]
    if not sys.argv[1:]:
        print("CONTROL_OK", *salidas)
        return 0
    causas = []
    for prueba, motivo in PRUEBAS:
        try:
            prueba(True)
        except Desvio as error:
            exigir(str(error) == motivo, "motivo diferente en "+prueba.__name__)
            causas.append(motivo)
        else:
            raise Desvio("no se detectó "+motivo)
    print("VIOLATION:", ", ".join(causas))
    return 10


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Desvio as error:
        print("ERROR:", error)
        sys.exit(1)
