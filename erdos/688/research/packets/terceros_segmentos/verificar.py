#!/usr/bin/env python3
"""B-373. Casos exactos de contraste, sin pretensión de comprobar un límite."""

import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt


class Fallo(Exception):
    """Una relación que el ensayo tenía que detectar."""


def exigir(hecho, motivo):
    if not hecho:
        raise Fallo(motivo)


def primo(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def divisores(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def mu(n):
    signo = 1
    for p in divisores(n):
        if primo(p):
            if n % (p * p) == 0:
                return 0
            signo = -signo
    return signo


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def resta(u, v):
    return u[0] - v[0], u[1] - v[1]


def veces(c, v):
    return c * v[0], c * v[1]


def exponentes(mutar):
    a, b = F(".582"), F(".5821")
    h, H = (1 - b) / 2, (1 - a) / 2
    B, R = F(".501"), F(".4994")
    e, l = F(".001"), F(".0001")
    N, C = 2 * H + l, F(".244" if mutar else ".243")
    sigma = F(".0575")
    cobro = b + 2*C - 2*h + 4*e + max(N+B-a, (N+B)/2+l-2*sigma)
    exigir(cobro == F(".99885") and cobro < F(".9995"), "altura de los índices")
    criba = F(".419")
    cotas = [
        2*b-F(".5") < 1,
        (B+2*l-a)/3 < -F(".026"),
        -F(".026")+F(".006")+b-a < 0,
        3*2*H > b,
        F(".58204") == 1-2*F(".20898"),
        F(".1641")+H == F(".3731") < a,
        2*B-(b+2*H) > B-R,
        2*R-2*h+N < F(".9995"),
        10*sigma+N < F(".9995"),
        5*C > 2*b,
        1+l+2*b-1-2*h+4*e < F(".9995"),
        2*H-C == F(".175"),
        H+F(".0011")+F(".323")+b/2-a < C,
        F(".0011")+F(".323")+F(".5")-a < C,
        H+F(".30")+b/2-a+F(".002")+F(".022") < C,
        F(".30")+F(".5")-a+F(".022") < C,
        F(".438")+l-2*h-F(".022") < 0,
        2*H+F(".019") < F(".438"),
        B-2*h < F(".084"),
        (2*b-a+2*H)+(1+b)-8*h < F(".911"),
        F(".79105")+4*criba < F("2.77"),
        8*criba-a == F("2.77"),
        8*H < 2,
        F(".771")-h+N < 1,
        4*H+2*criba-F(".791") < F("1.024"),
        5*H/2+3*l/4+F(".5") < F("1.024"),
        criba-2*H > 0,
        F(".79105")-6*h+F("1.024") < F(".562") < a,
        F(".1641")+2*h+b+h+2*F(".20898")-h < 2*b+2*h,
        2*F(".1641")+H < a,
        F(".1641")+2*h+l == b and F(".1641")+2*h == a,
        2+2*h-2*b-F(".04") == F("1.2137"),
        1+h-2*b-F(".04") > 0,
        F("1.2137")-2*b+F(".01") == F(".0595"),
    ]
    exigir(all(cotas), "desigualdades racionales")
    u, v = F(".367880"), F(".367882")
    margen = u*sum(F(1, factorial(k)) for k in range(10))-1
    exigir(margen == F(1277, 907200000) and u < v, "extremo inferior")
    exigir(a*(1-v)-v == F(2669, 250000000), "extremo superior")
    return len(cotas)+3, str(cobro), str(margen)


M = 10**14
NUM = 414213562373095048801688724209698
DEN = 10**33
P = (10006663, 6255, 25926321532)
Q = (10047421, 4637, 19298164795)
R = (10228943, 3583, 15181052472)
P2 = (10045363, 4131, 17188783627)
Q2 = (10724359, 3692, 16400509899)
R2 = (10274263, 5706, 24283247179)


def vector(datos):
    p, t, h = datos
    s = p*t
    exigir(primo(p) and p*p > M, "primo de la prueba")
    exigir(M <= p*t*t < 4*M and 0 < h < s and gcd(s, h) == 1, "paso primitivo")
    exigir(1000*M*abs(h*DEN-s*NUM) <= DEN*s, "actividad simultánea")
    return s, h


def punto(x, centro):
    rho = (DEN//2-NUM*centro) % DEN
    y, f = divmod(NUM*x+rho, DEN)
    exigir(1 <= x <= M and DEN <= 10*f <= 9*DEN, "sitio interior y seguro")
    return x, y


def probar_arista(p, q, factor):
    v, w = vector(p), vector(q)
    d = abs(det(v, w))
    exigir(gcd(v[0], w[0]) == 1, "pasos coprimos")
    exigir((2000*d)**2 <= p[0]*q[0] <= (4000*d)**2, "intervalo angular")
    exigir(primo(factor) and d % factor == 0, "factor del determinante")
    return d


def terceros(mutar):
    datos = [(P, Q, R, 1045, 1073, 3511, False), (P2, Q2, R2, 10, 9, 3209, True)]
    x = M//5
    salida = []
    for p, q, r, i, j, d, real in datos:
        exigir(probar_arista(p, q, d) == d, "determinante primo")
        vp, vq, vr = map(vector, (p, q, r))
        y, z = x+i*vp[0], x+j*vq[0]
        exigir(len({x, y, z}) == 3 and gcd(i, j) == 1, "tres visitas distintas")
        exigir((y-z) % r[0] == 0 and (x-y) % r[0] != 0, "una clase de r")
        px, py, pz = (punto(v, x) for v in (x, y, z))
        exigir(resta(py, px) == veces(i, vp) and resta(pz, px) == veces(j, vq),
               "primeras dos divisibilidades")
        xi, eta, k = (y-x)//p[0], (z-x)//q[0], (y-z)//r[0]
        exigir(p[0]*xi-q[0]*eta == r[0]*k, "índices reales")
        u = resta(py, pz)
        w = gcd(*u)
        exigir(d % w == 0 and k % w == 0, "contenido de la tercera dirección")
        salto = r[0] if mutar else vr[0]
        exigir(((y-z) % salto == 0) == real == (det(u, vr) == 0),
               "tercera divisibilidad")
        salida.append((k, w, det(u, vr)//r[0], gcd(xi, eta, k)))
    return tuple(salida)


def reemplazo(mutar):
    # Dos segmentos completos, una sola clase de r, después un residuo que evita ambos.
    x = M//5
    vp, vq = vector(P), vector(Q)
    p, q, r = P[0], Q[0], R[0]
    y, z = x+1045*vp[0], x+1073*vq[0]
    segs = []
    for v in (vp, vq):
        s = v[0]
        ini = (x-1) % s+1
        seg = list(range(ini, M+1, s))
        for t in seg:
            exigir(resta(punto(t, x), punto(x, x)) == veces((t-x)//s, v),
                   "segmento completo")
        segs.append(seg)
    residuos = {t % r for seg in segs for t in seg}
    libre = next(k for k in range(1, r) if k not in residuos)
    nuevo = y % r if mutar else libre
    exigir([t for seg in segs for t in seg if t % r == y % r] == [y, z],
           "dos visitas verdaderas")
    exigir(nuevo not in residuos, "residuo que evita ambos segmentos")
    exigir(x % p == y % p and x % q == z % q, "clases de los extremos")
    return *(len(v) for v in segs), len(residuos), libre


def niveles(mutar):
    p, q, t, u, xi, eta = 17, 23, 9, 10, 21, 35
    a, b = 6, 10
    s, z = p*t, q*u
    alfa, beta = F(1, 400), F(1, 450)

    def medida(h, k):
        return max(0, min(F(h, s)+alfa, F(k, z)+beta, 1)
                   - max(F(h, s)-alfa, F(k, z)-beta, 0))

    directo = {(h, k): medida(h, k) for h in range(s+1) if (a+h*xi) % t == 0
               for k in range(z+1) if (b+k*eta) % u == 0 and medida(h, k) > 0}
    hs = [h for h in range(t) if (a+h*xi) % t == 0]
    ks = [k for k in range(u) if (b+k*eta) % u == 0]
    exigir(len(hs) == gcd(t, xi) and len(ks) == gcd(u, eta), "residuos de nivel")
    por_resto = {}
    for h0, k0 in product(hs, ks):
        for i, j in product(range(p+1), range(q+1)):
            h, k = h0+i*t, k0+j*u
            if h > s or k > z:
                continue
            c = q*i+(-1 if not mutar else 1)*p*j+F(q*h0, t)-F(p*k0, u)
            if abs(c) < p*q*(alfa+beta) and medida(h, k):
                por_resto[h, k] = medida(h, k)
    exigir(directo and directo == por_resto, "signo en los niveles")
    return len(directo), str(sum(directo.values()))


def red(mutar):
    s, t, w = 210, 330, 12
    d0 = gcd(s, t)
    esc = w//gcd(w, (s-t)//d0)
    d1 = d0 if mutar else d0//esc
    coef = Counter(s*k-t*h for h in range(1, s) for k in range(1, t)
                   if (h-k) % w == 0 and abs(s*k-t*h) <= 3000)
    exigir(all(v % (w*d1) == 0 for v in coef), "primitividad en la red")
    exigir(gcd(*coef) == w*d1 and max(coef.values()) <= d1, "espaciado exacto")
    return d0, d1, len(coef), sum(coef.values())


def determinante(mat):
    a = [list(fila) for fila in mat]
    signo, prev = 1, 1
    for j in range(len(a)-1):
        pivote = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivote is None:
            return 0
        if pivote != j:
            a[pivote], a[j] = a[j], a[pivote]
            signo *= -1
        piv = a[j][j]
        for i in range(j+1, len(a)):
            for k in range(j+1, len(a)):
                q, r = divmod(a[i][k]*piv-a[i][j]*a[j][k], prev)
                exigir(not r, "eliminación entera")
                a[i][k] = q
        prev = piv
    return signo*a[-1][-1]


def valor(n, p):
    exigir(n != 0, "menor de rango completo")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def curvas(mutar):
    r, grado = 7, 4
    ij = [(i, j) for i in range(grado+1) for j in range(grado+1-i)]
    puntos = [(i, 7*j+i*(i % 2)) for i, j in ij]
    marcas = Counter(x % 2 for x, y in puntos)
    exigir(all((y-x*(x % 2)) % r == 0 for x, y in puntos), "rectas modulares")
    base = [[x**i*y**j for i, j in ij] for x, y in puntos]
    v = valor(determinante(base), r)
    piso = sum(sum(i//(grado+1) for i in range(m)) for m in marcas.values())
    exigir(v >= piso > 0, "valoración del plano")
    # Base de grado tres módulo Y-X². La recta Y=1 corta en X=±1.
    xs = [1, 8, 15, 22, 6, 13, 20]
    xy = [(x, x*x) for x in xs]
    cociente = [[x**(k % 2)*y**(k//2) for k in range(7)] for x, y in xy]
    vc = valor(determinante(cociente), r)
    exigir(vc == sum(i//2 for i in range(7)) and all((y-1) % r == 0 for x, y in xy),
           "valoración en la curva")
    # F=Y-c X² tiene K=-2c. En c=7 la reducción contiene la recta Y=0.
    malas = [c for c in range(1, 21) if all((c*x*x) % r == 0 for x in range(r))]
    retirar = [c for c in range(1, 21) if (-2*c+int(mutar)) % r == 0]
    exigir(malas == retirar, "recta que divide la reducción")
    return v, piso, vc, len(malas)


def caracteres(mutar):
    p, c = 17, 7
    qs = [19, 23, 37, 53, 71, 89]
    rs = [29, 31, 41, 47, 59, 61]
    log = {pow(3, j, p): j for j in range(p-1)}
    exigir(len(log) == p-1, "generador del grupo")
    eq = []
    for sig in (-1, 1):
        bruto = sum((q*i-sig*r*j) % p == 0 for q, r, i, j in
                    product(qs, rs, range(1, c+1), range(1, c+1)))
        # Cada diferencia de exponentes contribuye 16 o cero por ortogonalidad.
        izq = Counter((log[q % p]+log[i]) % (p-1) for q in qs for i in range(1, c+1))
        der = Counter((log[(sig*r) % p]+log[j]) % (p-1)
                      for r in rs for j in range(1, c+1))
        medida = sum(izq[a]*der[a] for a in range(p-1))
        exigir(bruto == medida, "caracteres y signos")
        eq.append(bruto)
    mult = sum(n*n for n in Counter(q % p for q in qs).values())
    supuesta = len(qs) if mutar else sum((q-t) % p == 0 for q, t in product(qs, qs))
    exigir(mult == supuesta and mult > len(qs), "multiplicidad de residuos")
    return *eq, mult


def matrices(mutar):
    p, q, rs = 101, 103, (107, 109)
    indices = list(product(range(4, 8), range(2, 6)))

    def centrado(l, k):
        return sum(F(int((l-k) % r == 0))-F(1, r) for r in rs)

    directo = F(0)
    bruto = 0
    for (t, i), (u, j) in product(indices, repeat=2):
        if gcd(t, u) == gcd(i, j) == 1:
            directo += centrado(p*t*i, q*u*j)
            bruto += sum((p*t*i-q*u*j) % r == 0 for r in rs)
    filtrado = F(0)
    n = 0
    for d, e in product(range(1, 8), range(1, 6)):
        a = [t*i for t, i in indices if t % d == 0 and i % e == 0]
        if not a:
            continue
        diag = sum(centrado(p*x, p*y) for x, y in product(a, repeat=2))
        cruz = sum(centrado(p*x, q*y) for x, y in product(a, repeat=2))
        norma = sum(v*v for v in Counter(a).values())
        traza = 2*sum(norma-F(len(a)**2, r) for r in rs)
        exigir(2*diag == traza and diag >= abs(cruz), "diagonal y positividad")
        exigir(2*(diag*diag+cruz*cruz) <= (diag+abs(cruz))*traza,
               "operador por traza")
        filtrado += mu(d)*(1 if mutar else mu(e))*cruz
        n += 1
    exigir(directo == filtrado and bruto > 0, "dos condiciones de coprimalidad")
    return n, bruto, str(filtrado)


S = 17*12
LIMITE = 14
LISTA = (19, 23, 29, 31, 37, 41, 43, 47, 53, 59)


def energia(mutar):
    total = sum(v*v for v in Counter(r*k % S for r in LISTA
                                     for k in range(1, LIMITE+1)).values())
    partes = []
    for g in divisores(S):
        if g > LIMITE:
            continue
        n = S//g
        cuenta = sum((r*k-t*j) % n == 0 for r, t in product(LISTA, repeat=2)
                     for k, j in product(range(1, LIMITE//g+1), repeat=2)
                     if gcd(k, n) == gcd(j, n) == 1)
        if g == 1 or not mutar:
            partes.append(cuenta)
    exigir(sum(partes) == total and len(partes) > 1, "factores no invertibles")
    return total, tuple(partes)


def conductores(mutar):
    pruebas = 0
    for d in (3, 17):
        def chi(k):
            if k % d == 0:
                return 0
            return 1 if pow(k, (d-1)//2, d) == 1 else -1

        for n in divisores(S):
            if n % d:
                continue
            for b in (1, 4, 13, 26, 47, 87):
                directo = sum(chi(k) for k in range(1, b+1) if gcd(n, k) == 1)
                por_mobius = sum(mu(h)*chi(h)*sum(chi(k) for k in range(1, b//h+1))
                                 for h in divisores(n//d) if not mutar or h == 1)
                exigir(directo == por_mobius, "carácter inducido")
                pruebas += 1
    return pruebas


def ramanujan(d, k):
    return sum(t*mu(d//t) for t in divisores(gcd(d, k)))


def espectro(mutar):
    # Parseval exacto sobre los h de cada orden aditivo, mediante Ramanujan.
    s = 68
    vals = {k: sum(ramanujan(u, k) for u in range(4, 8)) for k in range(1, 9)}
    exigir(all(abs(v) <= sum(d*(7//d) for d in divisores(k)) for k, v in vals.items()),
           "coeficientes de Ramanujan")
    datos = [(r*k, v) for r in LISTA for k, v in vals.items()]
    energia_residuos = sum(sum(v for j, v in datos if j % s == a)**2 for a in range(s))
    sumas = {n: sum(ramanujan(d, n) for d in divisores(s) if not mutar or d != 1)
             for n in range(s)}
    espectral = sum(v*w*sumas[(i-j) % s] for i, v in datos for j, w in datos)
    exigir(espectral == s*energia_residuos and espectral > 0, "Parseval con frecuencia cero")
    return len(datos), energia_residuos, espectral


def segundo_vector(datos):
    p, t, h = datos
    a = (-pow(h, -1, t)) % t
    for j in range(100, 103):
        u = a+j*t
        k = (1+h*u)//t
        if k*(k+h) % p:
            v = p*u, k
            exigir(det(vector(datos), v) == p and gcd(*v) == 1, "base de la etiqueta")
            return v
    raise Fallo("tres representantes")


def candidatos(mutar):
    r, h = R[0], R[2]
    base = vector(R)
    aux = segundo_vector(R)
    c = 1045*vector(P)[0] % r
    lista = []
    for p in (P, Q):
        v = vector(p)
        for i in range(1, M//v[0]+1):
            t = veces(i, v)
            if t[0] % r != c:
                continue
            u, ru = divmod(det(resta(t, (c, 0)), aux), r)
            n, rn = divmod(det(base, resta(t, (c, 0))), r)
            exigir(ru == rn == 0, "red de la tercera etiqueta")
            conocido = c*aux[1]+u*r
            exigir(conocido == det(t, aux) and conocido and conocido % i == 0,
                   "divisor de un determinante fijo")
            exigir((c*h-(n+int(mutar))*r) % i == 0 and gcd(r, i) == 1,
                   "segundo índice de la etiqueta candidata")
            lista.append((p[0], i))
    exigir(lista == [(P[0], 1045), (Q[0], 1073)], "lista de candidatos")
    return c, len(lista)


def ciclos(mutar):
    p = (10135261, 3999, 16788452095)
    q = (11262077, 4131, 19270722695)
    r = (10005053, 5167, 21413229408)
    s = (10388491, 4016, 17281064321)
    a, c, b, d = 50000000000000, 53836986838858, 42245583672350, 45034028889242
    exigir(len({a, b, c, d}) == 4, "cuatro visitas distintas")
    aristas = [(p, r, 193), (q, r, 5051), (p, s, 223), (q, s, 4007)]
    exigir(len({l for _, _, l in aristas}) == 4, "factores distintos")
    for e, f, l in aristas:
        probar_arista(e, f, l)
    exigir(all((x-y) % etiqueta[0] == 0
               for x, y, etiqueta in [(a, c, p), (b, d, q), (a, b, r), (c, d, s)]),
           "una clase por vértice")
    A, B, C, D = [punto(x, a) for x in (a, b, c, d)]
    vp, vq, vr, vs = map(vector, (p, q, r, s))
    tp, tq = resta(A, C), resta(B, D)
    exigir(resta(A, B) == veces(150, vr) and resta(C, D) == veces(211, vs),
           "dos segmentos intermedios")
    exigir(resta(tp, tq) == resta(veces(150, vr), veces(211, vs)), "cierre del ciclo")
    indices = []
    for datos, v, t in [(p, vp, tp), (q, vq, tq)]:
        auxiliar = segundo_vector(datos)
        u, w = det(t, auxiliar)//datos[0], det(v, t)//datos[0]
        exigir(resta(t, veces(u, v)) == veces(w, auxiliar), "coordenadas de nivel")
        for etiqueta, intermedio, l in aristas:
            if etiqueta != datos:
                continue
            vi = vector(intermedio)
            exigir((det(vi, t)-w*det(vi, auxiliar)) % l == 0 and det(vi, auxiliar) % l,
                   "nivel módulo el factor")
        indices.append((u, w))
    modulo = abs(det(vr, vs))
    exigir(modulo == 77, "orden del cociente")
    tq = (tq[0]+int(mutar), tq[1])
    exigir((det(vr, tp)-det(vr, tq)) % modulo == 0, "congruencia del ciclo")
    return modulo, tuple(indices)


PRUEBAS = [
    (exponentes, "altura de los índices"),
    (terceros, "tercera divisibilidad"),
    (reemplazo, "residuo que evita ambos segmentos"),
    (niveles, "signo en los niveles"),
    (red, "primitividad en la red"),
    (curvas, "recta que divide la reducción"),
    (caracteres, "multiplicidad de residuos"),
    (matrices, "dos condiciones de coprimalidad"),
    (energia, "factores no invertibles"),
    (conductores, "carácter inducido"),
    (espectro, "Parseval con frecuencia cero"),
    (candidatos, "segundo índice de la etiqueta candidata"),
    (ciclos, "congruencia del ciclo"),
]


def principal():
    if sys.argv[1:] not in ([], ["--self-test"]):
        print("Uso: python3 verificar.py [--self-test]")
        return 2
    try:
        resultados = [prueba(False) for prueba, _ in PRUEBAS]
        if not sys.argv[1:]:
            print("CONTROL_OK", *resultados)
            return 0
        detectados = []
        for prueba, motivo in PRUEBAS:
            try:
                prueba(True)
            except Fallo as error:
                exigir(str(error) == motivo, "motivo inesperado en "+prueba.__name__)
                detectados.append(motivo)
            else:
                raise Fallo("mutación no detectada en "+prueba.__name__)
        print("VIOLATION:", ", ".join(detectados))
        return 10
    except Fallo as error:
        print("ERROR:", error)
        return 1


if __name__ == "__main__":
    sys.exit(principal())
