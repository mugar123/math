#!/usr/bin/env python3
"""B-361. Aritmética de los grupos e instancia con dos filas completas."""

import sys
from fractions import Fraction as F
from math import comb, gcd, isqrt


def comprobar(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def cociente(k, d):
    """Suma de grados y tamaño de la base al quitar un término principal."""
    def datos(i):
        m = comb(i+2, 2) if i >= 0 else 0
        return m, 2*i*m//3

    a, b = datos(k)
    c, e = datos(k-d)
    return F(b-e-d*c, comb(a-c, 2))


def exponentes():
    u, v, a, b = map(F, (".3679", ".3682", ".583", ".590"))
    g, l, beta, theta = map(F, (".1141", ".254", ".190", ".238"))
    h, base = b*(1-u), a*(1-v)
    kg, kp = (1-b)*(1-v), 1-u-base
    eta = 1-kg+l
    t = F(".369")
    rho = 1-2*t
    comprobar(v < base < t < b*(1-v) and g > v-(1-2*h), "bandas")
    comprobar(2*(h-l) < theta and 1+2*theta < 5*u, "centros")
    comprobar(h+g-l < theta < u and 2*beta > h and 2*(l-beta) > g, "reparto")
    curva = h + (theta+kp+v+h)/2
    pocas = (1-u)*(1+b-a)/2 + beta + max(h, t+g)
    comprobar(max(curva, pocas) < eta < 1-F(".005"), "cargos", curva, pocas, eta)
    peor = max(cociente(256, d) for d in range(4, 257))
    comprobar(peor < F(".253") < l and cociente(256, 257) < F(".011")
              and g+h+F(".011") < 2*l, "grados altos")
    comprobar(cociente(64, 2)-u < F(".137") < l-g and cociente(64, 3) < u,
              "punto regular")
    comprobar(cociente(64, 3)*(1-u) < l and (9*h+3*(1-u))/21 < l,
              "primos apartados")
    comprobar(1+t-kp == F("1.1052394") and rho+t+kp+F(".105") < 1,
              "casillas")
    comprobar(2*h+rho > 1 and v-rho == F(".1062") and
              v-rho+1-v-t == t and v-rho < F(".190"), "ejemplo")
    g, l, beta, theta = map(F, (".1063", ".2426", ".188", ".253"))
    kt = 1-v-t
    comprobar(kt > kg and v-g < rho and 1+2*theta < 5*u, "subfranja")
    comprobar(2*(t-l) < theta and t+g-l < theta < u and
              2*beta > t and 2*(l-beta) > g, "centros en la subfranja")
    centro = max(h+(theta+kp+v+t)/2, t+g+beta+(1-u)*(1+b-a)/2)
    comprobar(centro == F(".9999193") and 1-kt+l+F(".020") == F(".9998"),
              "listas largas")
    comprobar(max(cociente(512, d) for d in range(5, 513)) < F(".203") < l and
              cociente(512, 513) < F(".006") and g+t+F(".006") < 2*l,
              "grados altos en la subfranja")
    m = comb(258, 2)-comb(254, 2)
    sigma = u*(F(1, 3)-F(m, comb(m, 2)))
    comprobar(m == 1022 and g+cociente(256, 4)-sigma < F(".237") < l and
              (1-u)*cociente(256, 4) < l, "cuárticas")
    comprobar(g+cociente(256, 2)-u < l and (16*t+4*(1-u))/36 < l and
              (1-u)*cociente(64, 3) < l, "grados menores en la subfranja")
    l, theta = F(".244"), F(".2502")
    comprobar(2*(t-l) < theta and 2*(l-beta) > g and t+g-l < theta and
              max(h+(theta+kp+v+t)/2, 1-kt+l+F(".017")) < F(".9986") and
              g+F(".9986") == F("1.1049") < 1+t-kp, "coste de pares")
    comprobar(3*kg/2-h == F(".015618") and 3*kt/2-t == F(".0252") and
              2*kt-t == F(".1566"),
              "listas por llegada")
    return tuple(map(str, (eta, curva, pocas, peor, centro)))


def raices_y_rectas():
    """Contrasta las clases de raíces y la elección de una recta por progresión."""
    cubiertas = 0
    for p in (2, 3, 5, 7):
        for k in range(1, 7):
            m = p**k
            if m > 22:
                break
            for a in range(m):
                for b in range(m):
                    for c in range(m):
                        if gcd(a, b, c, p) != 1:
                            continue
                        residuos = {r % p**((k+1)//2) for r in range(m)
                                    if (a+b*r+c*r*r) % m == 0}
                        comprobar(len(residuos) <= 2, "raíces", p, k, a, b, c)
                        cubiertas += 1
    total = 0
    for d in range(1, 12):
        for j in range(1, 15):
            for b in range(-18, 19):
                corto = b % d
                lista = [b+i*d for i in range(j)]
                puntos = [x for x in lista if (x-corto) % (j*d) == 0]
                comprobar(len(puntos) == 1, "pendiente", d, j, b)
                total += 1
    return cubiertas, total


def determinante(filas):
    """Eliminación entera sin divisiones inexactas."""
    a = [list(f) for f in filas]
    signo = den = 1
    for k in range(len(a)-1):
        for i in range(k, len(a)):
            if a[i][k]:
                break
        else:
            return 0
        if k != i:
            a[k], a[i] = a[i], a[k]
            signo *= -1
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                num = a[i][j]*a[k][k] - a[i][k]*a[k][j]
                a[i][j], resto = divmod(num, den)
                comprobar(resto == 0, "adelanto en el menor")
        den = a[k][k]
    return signo*a[-1][-1]


def menores():
    # Y² = X²(1+X). El nudo (0,0) se separa por w=Y/X.
    datos = []
    for p in (11, 13, 17):
        def fila(j):
            w = 1 + p*j
            x = w*w-1
            y = w*x
            comprobar(y*y == x*x*(1+x) and x % p == 0 and x % (p*p) != 0,
                      "nudo", p, j)
            return 1, x, y, x*x, x*y, y*y

        juntas = [fila(j) for j in range(1, 7)]
        separadas = [fila(j) for j in range(1, 4)]
        for _, x, y, xx, xy, yy in juntas[3:]:
            separadas.append((1, x, -y, xx, -xy, yy))
        # La cuártica Y(Y-X)(Y-2X) = X^4 tiene tres ramas en el origen.
        # Se traslada por (p,-p) para conservar el punto triple módulo p.
        triples = []
        for j in range(10):
            w = j % 3 + p*(1+j//3)
            x = w*(w-1)*(w-2)
            y = w*x
            comprobar(y*(y-x)*(y-2*x) == x**4 and x % p == y % p == 0,
                      "cuártica", p, j)
            x, y = x+p, y-p
            triples.append([x**i*y**k for i in range(4) for k in range(4-i)])
        valores = []
        for filas in (juntas, separadas, triples):
            z = abs(determinante(filas))
            comprobar(z != 0, "menor nulo")
            val = 0
            while z % p == 0:
                z //= p
                val += 1
            valores.append(val)
        comprobar(valores[0] >= comb(6, 2) > valores[1], "ramas singulares", p, valores)
        grados = [j for j in range(10) for _ in range(min(3, j+1))]
        comprobar(valores[2] == sum(grados[:10]) < comb(10, 2),
                  "punto triple", p, valores)
        datos.append(tuple(valores))
    return tuple(datos)


def direcciones():
    """Dos pruebas locales de (17a) y (18), independientes del corte (1)."""
    n, p, q, s = 10**6, 101, 149, 151
    m = (n-1)//p+1
    caminos = [(103, 4, 25), (127, 2, 25), (139, 1, 25), (109, 13, -15)]
    otros = [(103, 38, 11), (127, 19, 11), (131, 41, 11)]
    for datos in (caminos, otros):
        llegadas = set()
        for r, t, d in datos:
            x = 1+p*q*t
            y = x+p*r*d
            comprobar(r < q < s and p*r*q > n and
                      1 <= x <= n and 1 <= y <= n and (y-1) % s == 0,
                      "cuatro posiciones", r, t, d)
            llegadas.add(y)
        comprobar(len(llegadas) == len({t for _, t, _ in datos}) == len(datos)
                  <= m//(16*q), "sitios y cupo")
    comprobar(all(12*t+r == 151 and (12*d-q) == s for r, t, d in caminos[:3]),
              "recta entera")
    det = determinante([(1, r, t) for r, t, _ in otros])
    comprobar(det == 4*s, "rango de la recta reducida", det)
    ensayos = 0
    for r, t, d in caminos:
        for a, u, v in caminos:
            i = u-t
            j, resto = divmod(i*q+v*a-d*r, s)
            comprobar(resto == 0 and bool(j) == bool(i), "desplazamientos")
            for delta in range(-50, 51):
                b = (v-delta)*a % s
                comprobar(abs(delta)*a <= 2*m and
                          (i*q+delta*a-d*r+b) % s == (q*u+delta*a+b) % s == 0,
                          "veto", r, a, i, j, delta)
                ensayos += 1
    peso = sum(r for r, _, _ in caminos)
    veto = max(sum(r for r, _, d in caminos if d == w) for _, _, w in caminos)
    pares = sum(r*a for r, _, d in caminos for a, _, v in caminos if d != v)
    comprobar(pares == 2*109*369 >= peso*(peso-veto) >= (peso-veto)**2 > 0,
              "segunda cuenta")
    # Ensayo del borrado simultáneo con umbral local 220/m.
    restantes = caminos[:]
    pasos = []
    while restantes:
        rectas = {}
        for r, t, d in restantes:
            for delta in range(-50, 51):
                clave = delta, (d-delta)*r % s
                rectas.setdefault(clave, []).append((r, t, d))
        puntos = max(rectas.values(), key=lambda l: sum(a for a, _, _ in l))
        pasos.append(sum(a for a, _, _ in puntos))
        if pasos[-1] <= 220:
            break
        restantes = [z for z in restantes if z not in puntos]
    comprobar(pasos == [369, 109], "poda puntual", pasos)
    return det, ensayos, pares, tuple(pasos)


N = 10**19
P, P2 = 9774857, 9774859
R, R2, S = 10044547, 10047571, 10235039
X, X2 = P*R, P2*R2


def raiz(n, k):
    a, b = 0, 1 << ((n.bit_length()+k-1)//k)
    while b-a > 1:
        m = (a+b)//2
        if m**k <= n:
            a = m
        else:
            b = m
    return a


def franjas():
    bandas = []
    for p in (P, P2):
        comprobar(all(p % d for d in range(2, isqrt(p)+1)), "primalidad", p)
        comprobar(N**3679 < p**10000 <= N**3682, "fila", p)
        m = (N-1)//p+1
        bandas.append((raiz(m**583, 1000), raiz(m**59, 100)))
    a, b = min(z[0] for z in bandas)+1, max(z[1] for z in bandas)
    comprobar(a > isqrt(b), "segmento")
    vivos = bytearray([1])*(b-a+1)
    for d in range(2, isqrt(b)+1):
        inicio = (-a) % d
        vivos[inicio::d] = bytes((len(vivos)-1-inicio)//d+1)
    f = [a+i for i, ok in enumerate(vivos) if ok]
    comprobar(all(i < f[0] <= f[-1] <= j for i, j in bandas), "franja común")
    comprobar(len(f) == 132264 and all(q in f for q in (R, R2, S)) and
              f[0]**10000 > N**3682 and S**1000 <= N**369 and
              P*f[0]*f[1] > N, "visitantes")
    return f


def comprar(f):
    """Un origen por primo auxiliar, testigo simultáneo en las dos consultas de S."""
    k, resto = divmod(X2-X, S)
    comprobar(resto == 0 and X < P*S and X2 < P2*S, "casilla")
    origen = {R: 1, R2: 1, S: 1+X}
    primeras = set()
    segundas = set()
    salto = 0
    for indice, q in enumerate(f):
        if len(primeras) >= 6248:
            break
        # A lo sumo un sitio ya ocupado por cada visitante anterior.
        comprobar(indice*16*q <= (N-1)//P2+1, "compra sin justificar", q)
        if q in origen:
            continue
        medio = (q+1)//2
        i = (-k*medio) % q
        paso = P2*medio % q
        for d in range(4000):
            if d < i < 99900 and i not in primeras and i-d not in segundas:
                x = 1+X+P*S*i
                y = 1+X2+P2*S*(i-d)
                comprobar(max(x, y) <= N and (x-y) % q == 0 and
                          (x-1-X) % S == (y-1-X) % S == 0, "testigo común", q)
                primeras.add(i)
                segundas.add(i-d)
                origen[q] = x
                break
            i += paso
            if i >= q:
                i -= q
        else:
            salto += 1
    comprobar(indice == 6286 and S > f[indice] and f[indice-1] > R2 and
              len(primeras) == len(segundas) == 6248, "adquisiciones", indice)
    for p in (P, P2):
        m = (N-1)//p+1
        comprobar(m//(16*S) == 6247 < len(primeras), "rechazo", p)
    # Se reservan 6246 de los sitios anteriores y el índice cero de S.
    return origen, salto


def completar(origen, f):
    """Los primos posteriores a S completan (28), sin cambiar las compras."""
    l = (N-1)//X
    largo = (N-1)//X2
    inicio = f.index(S)+1
    for c, q in enumerate(f[inicio:inicio+110001]):
        a = X*pow(X2, -1, q) % q
        i = c % l + 1
        j = i*a % q
        for _ in range(min(560, l+1-i)):
            if 0 < j <= largo:
                origen[q] = 1+X*i
                break
            j += a
            if j >= q:
                j -= q
            i += 1


def marcas(p, r, inicio, origen, f):
    m = (N-1)//p+1
    paso = p*r
    comprobante = [0]*((N-inicio)//paso+1)
    comprobar(1 <= inicio <= paso and len(comprobante) < f[0], "índices")
    for q in f:
        if q == r:
            continue
        i = (origen.get(q, 0)-inicio)*pow(paso, -1, q) % q
        if i < len(comprobante):
            comprobante[i] += 1
    # Fuera de F quedan a lo sumo tres divisores de x y P, P2 por el 1.
    comprobar(N**36 > (2*10**6)**100 and N < (10**6)**4 and
              (max(comprobante)+1+3+2)**100 < N**19, "centros", p, r)
    if r != S:
        cuenta = sum(comprobante)
        a = 1 << (p.bit_length()-1)
        b = 1 << (r.bit_length()-1)
        techo = (N+a*b-1)//(a*b)
        # log N < 45, por e > 2.7. Basta C1=C2=1 en el tope alto.
        comprobar(27**45 > N*10**45 and m < cuenta*r and
                  cuenta**200 * 45**100 * a**59 < techo**100 * N**59,
                  "corte (28)", p, r, cuenta)
    return sum(comprobante), max(comprobante)


def ejemplo(mutar):
    f = franjas()
    origen, salto = comprar(f)
    completar(origen, f)
    recuentos = []
    for p, r in ((P, R), (P2, R2)):
        recuentos.append(marcas(p, r, 1, origen, f))
        recuentos.append(marcas(p, S, 1+p*r, origen, f))
        comprobar((1+p*r-origen[S]) % S == 0, "origen del visitante", p)
        comprobar([q for q in f if q < S and (1+p*r-origen.get(q, 0)) % q == 0]
                  == [r], "primer sitio y único testigo", p)
    comprobar((P.bit_length(), R.bit_length()) == (P2.bit_length(), R2.bit_length())
              and X != X2 and X % S == X2 % S, "grupo doble")
    # Marcas de índice 1 en ambos productos. Se cambia el ancla del segundo.
    y, y2 = 1, 1+5*X2
    i, i2 = (1+X-y)//X, (1+X2-y2)//X2
    diferencia = 0 if mutar else i2-i
    comprobar((y-y2-diferencia*X2) % S == 0, "diferencia relativa", i, i2, diferencia)
    comprobar(y2 <= N and (y-y2) % S != 0, "traslado de la segunda referencia")
    comprobar((y*y-(y2-5*X2)**2) % S == 0 and (y*y-y2*y2) % S != 0,
              "imágenes cuadráticas")
    return len(f), salto, len(origen), tuple(recuentos), diferencia


def ejecutar(mutar):
    return exponentes(), raices_y_rectas(), menores(), direcciones(), ejemplo(mutar)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: verificar.py [--self-test]")
    print("CONTROL_OK", *ejecutar(bool(sys.argv[1:])))
