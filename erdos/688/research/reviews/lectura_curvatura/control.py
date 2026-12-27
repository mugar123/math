#!/usr/bin/env python3
"""B-241. Contraste independiente y exacto de alturas, menores y escalas."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def exige(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def log_entre(x, a, b):
    """Certifica a < log x < b mediante dos comparaciones con exp."""
    def exp_intervalo(t):
        exige(0 < t < 30, "intervalo de Taylor", t)
        suma = ultimo = Q(1)
        for k in range(1, 91):
            ultimo *= t / k
            suma += ultimo
        return suma, suma + ultimo * t / (91 - t)

    exige(exp_intervalo(a)[1] < x < exp_intervalo(b)[0], "logaritmo", x, a, b)


def primos_y_precios():
    # Las cantidades de B-240 se recomputan sin usar su serie de logaritmos.
    emin, emax = Q("2.71828"), Q("2.71829")
    log_entre(emin, Q(".999"), Q(1))
    log_entre(emax, Q(1), Q("1.001"))
    log_entre(2, Q(".693"), Q(".694"))
    log_entre(Q("1.21"), Q(".19"), Q(".2"))
    log_entre(6, Q(1), Q(2))
    log_entre(1000, Q(6), Q(7))
    log_entre(250, Q(5), Q(6))
    # Coeficientes de los cinco factoriales en un periodo.
    pesos = {1: 1, 2: -1, 3: -1, 5: -1, 30: 1}
    exige(sum(Q(c, d) for d, c in pesos.items()) == 0, "periodicidad")
    ca = [sum(c * (i // d) for d, c in pesos.items()) for i in range(30)]
    exige(set(ca) == {0, 1} and sum(ca[1:6]) == 5, "Chebyshev")
    g0, g1 = Q(".9212"), Q(".9214")
    log_entre(Q(2**15 * 3**10 * 5**6, 30), 30 * g0, 30 * g1)
    A, D, eps = Q(".921"), Q("1.106"), Q("1e-6")
    exige(g0 - 5 * 51 / emin**50 - 50 / emin**25 > A and
          6 * g1 / 5 + 5 * 51**2 / emin**50 < D, "theta, psi")
    for t, b in ((440, Q("1.12")), (998, Q("1.111"))):
        exige(t / emin**(t // 2) + D * (1 + Q(4, t)) < b, "pi", t)
    exige(101 / emin**100 + 100 / emin**50 + 6 / emin**25 < eps and
          D + 2 * eps < Q("1.107"), "resto en Abel")
    # Integrales de V. Agrupar los tres logaritmos antes de tomar cotas.
    coste = sum(A - D * j / (j + 1) for j in (1, 2, 3))
    exige(all(0 < A * (j + 1) / D - j < 1 for j in (1, 2, 3)), "tramos")
    log_entre(4 * (A / D)**3, (coste + Q(".1278")) / A, (coste + Q(".1279")) / A)
    log_entre(500, Q("6.21460"), Q("6.21461"))
    k_sup = 1 + Q("6.21461") - sum(Q(1, i) for i in range(1, 500))
    exige(k_sup < Q(".424") and D + Q(".424") * (D + 2 * eps) < 2, "media de V")
    # Salto fraccionario, precios en la cola y masas de las dos franjas.
    log_entre(Q(7, 4), Q(".55961"), Q(".55962"))
    a0 = 1 / emax - Q("1.12") / 1000
    exige(a0 > Q(".36") and Q("1.12") * emin * a0 > Q("1.107"),
          "extremo inferior")
    exige(1 / emax > Q(".367") and 1 / emin + Q(".55962") / 1000 < Q(".3685")
          and 2000 / emin**500 < eps, "extremo superior")
    exceso = (-Q(".55961") + (Q("1.111") + eps) * Q(".369") - Q(".127")
              + Q(".424") * Q(".633") + Q(2, 367) + 2 * eps)
    exige(exceso < -Q(".0028"), "techos")
    for d, limite in ((2, Q(".557")), (3, Q(".372"))):
        exige(Q(1111, d * 998) < limite, "cola", d)
    exige(Q("1.05") * (A - Q(".372")) - Q(".557") > Q(".019") >
          2000 / emin**360, "precio máximo")
    log_entre(Q(44, 37), Q(".17327"), Q(".17328"))
    exige(Q(".17327") - Q("1.107") / 370 > Q(".17") and Q("1.12") < 3 * Q(".44")
          and Q("1.21") * A - D > Q(".37") * Q(".02"), "dos franjas")
    return emin


def geometria(e):
    exige(1 + 1 / e**263 < Q("1.001") and e**131 > 10**50 and
          Q("50.05") * 1000 / e**80 < Q("1e-28"), "K, B")
    exige(Q(".4") < 360 * Q(".002") and Q("2.002") + Q(25, 9) < Q("4.8")
          and e**72 > 3 and 5 * Q("1e-14") + 2 / e**131 < Q(".01"),
          "coordenadas y rectas")
    # Coeficientes de 2H(kd), en orden creciente de potencias de d.
    def pol(k):
        return 2, 3 * k, k * k

    exige(all(1024 * x >= 961 * y for x, y in zip(pol(31), pol(32))),
          "cociente de rangos para todo d")
    exige(Q(33 * 34, 2) < 600 and 1800 < 2**11 and
          Q(15, 2) * Q(".694") < 360 * Q(".02"), "factor 3J")
    a = (32 * Q("2.002") + Q(".02")) * Q(63, 961)
    b = Q("4.21") + Q(".02") + 33 * Q(".694") / 360
    exige(a < Q("4.21") and b < Q("4.30"), "múltiplo y factor")
    exige(Q("4.30") + Q("2.002") + 4 * Q(".694") / 360 < Q("6.31")
          and 3 * Q("6.31") + 2 * Q(".694") / 360 < 19, "derivadas")
    # Presupuestos del plano y la curva, incluida la parte cuadrática.
    p, c, r = Q("7.7"), Q("2.1"), Q(".29")
    exige(Q(2, 10000) + 2 * Q("2.002") / 3 < Q("1.34")
          and p * (p - 2 / r) > 4 * Q("1.34"), "plano")
    exige(Q(2, 10000) + Q("2.002") < Q("2.01") and 100 - r / 2 > 99
          and c * (99 * c - 1) > 2 * Q("2.01") * 101, "curva")
    exige(max(c + 19 * r, c + Q(".01")) < p and
          35 * r * r + 101 * r < 33 and p + 99 * Q("1e-14") < 8, "filas")


def transferencia(e):
    L, cap, f = 1000, Q("1e-9"), Q(".0175")
    exige((8 * f)**2 * Q("1.001") < Q(".02") and f * f * e**80 > L
          and f * L**2 * 32 < cap * e**40, "lambda y U")
    b, beta, y = Q("3.05"), Q(".17"), Q(".0313")
    bajo = y * Q("1.21") / (10**5 * Q(".02") * beta)
    exige(6 * b < 25 and 5 * Q("1.21") / beta < 36 and
          bajo + 1 / e**70 + 36 / e**130 < Q(".001"), "recortes")
    exige(Q(".02")**3 / cap == 8000 and 1 + 3 * (1 + 1 / e**140) < 5
          and Q(9, L**2) + y * cap / L**3 < Q(".001") * beta**2, "momentos")
    k = Q(".999")**3 * beta / (Q("3.051") * Q("1.001") * Q("1.21")**3)
    exige(k > Q(".03132") > y, "Hölder")
    eps, coste, neto = Q("1e-6"), Q("8.3"), Q(".0312")
    exige(1 / (Q(".5") - Q(6, 250)) + Q(1, 250) < Q("2.11"), "criba")
    exige(eps * L * e**263 > 1 and Q(".263") - Q(7, L) >= Q(".256")
          and neto / coste < Q(".004") and (Q(".004") + 2 * eps) * cap / L**2 <
          Q("1e-5"), "anchura con redondeo")
    exige(1 / (1 - Q("1e-5")) + 1 / e**500 < Q("1.001") and
          Q("1.001") * Q("2.11") < coste * Q(".256"), "coste de primos")
    exige(2 * b / e**14 < Q("1e-5") and y - Q("1e-5") - 2 * eps * coste > neto,
          "coste del borde")
    v, g = Q(".00755"), Q(".000020")
    exige(v**2 < f**2 * Q(4, 7)**3 and (3 / e - 1) / 2 < Q(".052")
          and 32 / e**15 < g, "escala y potencia pura")
    brecha, huecos = neto * v / coste, (neto * v - coste * g) / b
    exige(brecha > Q(".000028") and huecos > g, "constantes finales")
    return brecha, huecos


def frontera_interseccion():
    # G=Y-X², d=2, l=64. Sobre la parábola cada X^i Y^j da X^(i+2j).
    l = 64
    grados = {i + 2 * j for i in range(l + 1) for j in range(l + 1 - i)}
    exige(grados == set(range(129)) and len(grados) == comb(66, 2) - comb(64, 2),
          "rango en la parábola")
    # Levantar el producto de 128 factores a un polinomio de grado 64.
    lista = [1]
    for a in range(1, 129):
        lista = [u - a * v for u, v in zip([0] + lista, lista + [0])]
    exige(max(i % 2 + i // 2 for i in range(len(lista))) == l, "grado del testigo")
    for x in range(1, 130):
        valor = sum(c * x**(i % 2) * (x * x)**(i // 2) for i, c in enumerate(lista))
        exige((valor == 0) == (x <= 128), "frontera estricta de Bézout", x)
    # La altura del factor puede superar la del producto. G=Y-(X+1)^2, C=X-1.
    g = {(0, 1): 1, (0, 0): -1, (1, 0): -2, (2, 0): -1}
    producto = {}
    for (i, j), c in g.items():
        for k, signo in enumerate((-1, 1)):
            producto[i+k, j] = producto.get((i+k, j), 0) + signo * c
    exige(max(map(abs, g.values())) == 2 > max(map(abs, producto.values())) == 1,
          "altura no monótona")
    # Enumerar la caja binaria en grado 3. Siete puntos exceden 2·3.
    pot = [(i, k-i) for k in range(4) for i in range(k+1)]
    imagenes = {}
    for pol in product(range(2), repeat=len(pot)):
        ev = tuple(sum(c * x**i * (x+1)**(2*j) for c, (i, j) in zip(pol, pot))
                   for x in range(1, 8))
        if ev in imagenes:
            a = {m: u-v for m, u, v in zip(pot, pol, imagenes[ev]) if u != v}
            exige(a == {m: u for m, u in producto.items() if u}, "factor de la colisión")
            return len(grados), len(imagenes)
        imagenes[ev] = pol
    exige(False, "no hay colisión")


def gradiente_y_k(g, x, y):
    """En grados hasta tres, diferencias centradas exactas en la tangente."""
    def primera(u, v):
        a = g(x + u, y + v) - g(x - u, y - v)
        b = g(x + 2*u, y + 2*v) - g(x - 2*u, y - 2*v)
        derivada, resto = divmod(8 * a - b, 12)
        exige(not resto, "derivada primera")
        return derivada

    gx, gy = primera(1, 0), primera(0, 1)
    k = g(x + gy, y - gx) + g(x - gy, y + gx) - 2 * g(x, y)
    return gx, gy, k


def excepciones():
    # Inflexión regular y cúspide real.
    for u in range(-9, 10):
        gx, gy, k = gradiente_y_k(lambda x, y: y - x**3, u, u**3)
        exige(gy == 1 and k == -6*u, "cúbica", u)
        gx, gy, k = gradiente_y_k(lambda x, y: y*y - x**3, u*u, u**3)
        exige(k == -6*u**8 and (k == 0) == (gx == gy == 0), "cúspide", u)
    # Una reducción no nula puede tener grado uno o dos factores distintos.
    b, t, a = 37, 3, 170
    r = 5 * 7 * 11
    for g, k0 in (
        (lambda x, y: y + t*x - a + r*(x-b)**2, 2*r),
        (lambda x, y: (y + t*x - a)*(x+2) + r*(x-b)**2, 2*r*(b+2)**2),
    ):
        gx, gy, k = gradiente_y_k(g, b, a - t*b)
        exige(gx == t*gy and k == k0, "producto de divisores")
        for p in (5, 7, 11):
            exige(k % p == 0 and all(g(x, a-t*x) % p == 0 for x in range(3)),
                  "recta modular", p)
    # Cobertura efectiva del bucle de 8.046 ejemplos del autor.
    nulos = singulares = lineales = total = 0
    for p in (3, 5, 7, 11, 13):
        for j in range(p):
            for i in range(p):
                h = j if j % 2 == 0 else -i
                # T(c X+h), para c=0,1. Hay p pendientes para cada (i,j).
                nulos += p * (h % p == 0)
                lineales += p * (h % p != 0)
                singulares += p * ((i + h) % p == 0)
                total += 2*p
    exige((total, nulos, lineales, singulares) == (8046, 540, 3483, 2031),
          "clasificación de reducciones")
    return nulos, lineales, singulares


def menores_filas(filas, l, p):
    """Todos los menores máximos por producto exterior de las filas."""
    pot = [(i, k-i) for k in range(l+1) for i in range(k+1)]
    ext = {0: 1}
    for x, y in filas:
        sig = {}
        valores = [x**i * y**j for i, j in pot]
        for mascara, previo in ext.items():
            for j, v in enumerate(valores):
                if mascara & (1 << j):
                    continue
                nueva = mascara | (1 << j)
                signo = -1 if (mascara >> (j+1)).bit_count() % 2 else 1
                sig[nueva] = sig.get(nueva, 0) + signo * previo * v
        ext = sig
    exige(len(ext) == comb(len(pot), len(filas)), "faltan columnas")
    divisor = gcd(*ext.values())
    exige(divisor > 0, "filas dependientes")
    nu = 0
    while divisor % p == 0:
        nu += 1
        divisor //= p
    return nu, len(ext)


def admitir(curva, x, y, centro, t, p, mutar):
    # Para una cónica y p>2, tres raíces distintas fuerzan anulación formal.
    exige(curva(x, y) == 0, "punto de la cónica")
    factor = all(curva(i, centro-t*i) % p == 0 for i in range(3))
    if not factor:
        return True
    gx, gy, k = gradiente_y_k(curva, x, y)
    exige(k and k % p == 0, "curvatura en la recta")
    return mutar and gx % p == gy % p == 0


def evaluar(nombre, filas, l, centro, curva=None, mutar=False, p=7):
    # Todas las curvas del ensayo son cónicas primitivas, p>2.
    d = 2 if curva else l+1
    exige(len(filas) == (2*l+1 if curva else comb(l+2, 2)), "dimensión")
    grupos = {}
    quitadas = 0
    for x, y in filas:
        exige(x % p, "abscisa")
        t = ((centro-y) * pow(x, -1, p)) % p
        if curva and not admitir(curva, x, y, centro, t, p, mutar):
            quitadas += 1
            continue
        grupos.setdefault(t, []).append((x, y))
    suma = cuenta = 0
    for t, grupo in grupos.items():
        v = len(grupo)
        q, a = divmod(v, d)
        cota = d * comb(q, 2) + q * a
        exige(2*d*cota == v*(v-d) + a*(d-a), "residuo de los suelos")
        nu, num = menores_filas(grupo, l, p)
        exige(nu >= cota, nombre, "t =", t, f"mínimo v{p} =", nu, "<", cota)
        cuenta += num
        suma += cota
    conjunto, num = menores_filas(filas, l, p)
    exige(conjunto >= suma, nombre, "suma por pendientes", conjunto, suma)
    return len(grupos), quitadas, suma, conjunto, cuenta + num


def det_mod(tabla, p):
    """Eliminación sobre F_p. Se consume una matriz cuadrada de enteros."""
    n = len(tabla)
    det = 1
    for i in range(n):
        k = next((k for k in range(i, n) if tabla[k][i] % p), None)
        if k is None:
            return 0
        if k != i:
            tabla[i], tabla[k] = tabla[k], tabla[i]
            det = -det
        pivote = tabla[i]
        det = det * pivote[i] % p
        inv = pow(pivote[i], -1, p)
        for fila in tabla[i+1:]:
            mult = fila[i] * inv % p
            for j in range(i, n):
                fila[j] = (fila[j] - mult * pivote[j]) % p
    return det


def gemelas(mutar):
    # Esta ventana comprueba el lema de menores en filas de primos verdaderas.
    # El parámetro P0 es local al ensayo. No se pretende que P0=n^F.
    p0 = 70000
    n, cima = 2*p0*p0, 121*p0//100
    primos = {p for p in range(p0+1, cima+1) if
              all(p % k for k in range(2, isqrt(p)+1))}
    r = max(primos)
    us = sorted(p+1 for p in primos if p+2 < r and p+2 in primos)
    usados = {p for u in us for p in (u-1, u+1)}
    exige((len(primos), r, len(us)) == (1318, 84697, 156)
          and len(us) > 32*2**2 and len(usados) == 2*len(us) and r not in usados,
          "gemelas disjuntas y umbral de Bézout")
    a = {p: -1 for p in primos}
    for u in us:
        a[u-1] = a[u+1] = r*u - 1

    def g(x, y):
        return (y+x+1)**2 - r*r*(x+1)

    puntos = []
    for u in us:
        m, z, i = (u-1)*(u+1), r*u-u*u, r*u-1
        aciertos = {p for p in primos if (i - a[p]) % p == 0}
        exige(aciertos == {u-1, u+1, r} and len(aciertos)**2 <= 4*len(primos)
              and 1 <= z <= m and i == z+m <= n < p0**3, "marca en fila", u)
        gx, gy, k = gradiente_y_k(g, m, z)
        exige(g(m, z) == 0 and gx % r == gy % r == 0 and k == 2*r**4,
              "punto singular modular", u)
        puntos.append((m, z))
    vander = prod(b-a for a, b in combinations(us[:5], 2))
    exige(vander == 2255222687477760000 and vander % r, "Vandermonde de las gemelas")
    # Prueba de rango completo en grado 64, con 129 de las 156 filas.
    # Orden 1,Y,X,XY,...,X^63 Y,X^64. Sumar X^j(X+1) a X^j Y
    # y extraer un factor r en cada una de las 64 columnas impares.
    l = 64
    dim = 2*l + 1
    matriz = []
    conservadas = 0
    for x, y in puntos[:dim]:
        u, resto = divmod(y+x+1, r)
        exige(not resto, "levantamiento de la recta")
        fila = [pow(x, i//2, r) * (u if i % 2 else 1) % r for i in range(dim)]
        matriz.append(fila)
        conservadas += admitir(g, x, y, -1, 1, r, mutar)
    residuo = det_mod(matriz, r)
    esperado = prod(b-a for a, b in combinations(us[:dim], 2)) % r
    exige(residuo == esperado != 0, "parte unidad del determinante", residuo, esperado)
    cota = sum(i//2 for i in range(conservadas))
    exige(l >= cota, "recta doble", f"v{r} =", l, "<", cota, "filas", conservadas)
    caso = evaluar("recta doble", puntos[:5], 2, -1, g, mutar, r)
    exige(caso == (0, 5, 0, 2, 6), "retirada de la recta doble", caso)
    return caso, (len(puntos), dim, l, residuo)


def determinantes(mutar):
    caso, resumen = gemelas(mutar)
    # La misma singularidad con otras rectas admisibles. Dos grupos de 4 y 3.
    parametros = (1, 8, 15, 22, 2, 9, 16)
    repetida = evaluar("reducción doble", [(10000+u*u, 1000+7*u-u*u) for u in parametros],
                       3, 11001, lambda x, y: (y+x-11000)**2 - 49*(x-10000))
    rebaja = evaluar("grado afín uno", [(7000+u, 1+2*u+7*u*u) for u in parametros],
                     3, 2, lambda x, y: y-1-2*(x-7000)-7*(x-7000)**2)
    # Dos pendientes distintas con igualdad positiva en la suma.
    lisa = evaluar("parábola", [(7000+u, u*u) for u in (2, 4, 9, 11, 3, 5, 10)],
                   3, 6, lambda x, y: y-(x-7000)**2)
    plano = evaluar("plano", [(7000+i, 6-t*i+7*i**3) for t in (1, 2)
                               for i in range(1, 6)], 3, 6)
    exige(all(c[:3] == (2, 0, 3) for c in (lisa, rebaja, repetida)) and
          lisa[3] == 3 and plano[:3] == (2, 0, 2), "ganancias por pendiente")
    casos = (caso, repetida, rebaja, lisa, plano)
    return resumen, tuple(c[3] for c in casos), sum(c[4] for c in casos)


def filas_trasladadas():
    # Ventana real de primos y un primo adicional en la frontera.
    n, p0, h = 15000, 97, 13
    s, apoyo = (101, 103, 107, 109, 113), (127, 131)
    primos = s + apoyo + (p0,)
    K = (n - 1) // p0**2 + 1
    exige(K == 2 and n < p0**3 and all(p0 < p <= Q("1.21") * p0 for p in s),
          "ventana finita")
    # Peso en i igual a (1 + i mod 3)/(2n), siempre en la posición original.
    masa = 2*n
    precio = 3 * sum((n-1)//p + 1 for p in s + apoyo)
    exige(precio < masa, "presupuesto de clases antiguas")
    desde_filas = descartadas = giros = 0
    extremos = set()
    for c in (-h, 0, 1, 101*103 - 1, n-h, n):
        for cantidad in (3, 4, 5):
            # Al concentrar 4 primos sobrevive el centro. Con 5 se retira.
            origen = {p: c + int(cantidad <= k < len(s)) for k, p in enumerate(primos)}
            x3 = xy = y2 = fuera_diagonal = exceso = nuevos = 0
            for j in range(h+1):
                a = {p: origen[p] + j for p in primos}
                hit = {p: set(range(1 + (a[p]-1) % p, n+1, p)) for p in primos}
                activos = set.union(*hit.values())
                if j == 0:
                    g = n - len(activos)
                    continue
                giros += 1
                grados = {i: (sum(i in hit[p] for p in s), sum(i in hit[p] for p in apoyo))
                          for i in activos}
                faltan = masa
                retenidas = ponderadas = 0
                for i, (x, y) in grados.items():
                    w = 1 + i % 3
                    faltan -= w
                    exceso += w * max(0, x+y-1)
                    fuera_diagonal += w*y*(y-1)
                    nuevos += w * (i in hit[p0])
                    if x*x <= 4*len(s):
                        retenidas += x*(x-1)*(x-2)
                        if x > 2 and y > 0:
                            ponderadas += w*x*(x-1)*(x-2)
                            xy += w*x*y
                            x3 += w*x**3
                            y2 += w*y*y
                    else:
                        descartadas += x*(x-1)*(x-2)
                exige(faltan <= 3*(g+j), "borde del traslado")
                # Recuperar ternas primero por sus tres módulos, sin filas.
                por_ternas = 0
                for tri in combinations(s, 3):
                    m = prod(tri)
                    i = 1 + (sum(a[p]*(m//p)*pow(m//p, -1, p) for p in tri) - 1) % m
                    if i <= n and grados[i][0]**2 <= 4*len(s):
                        por_ternas += 6
                marcas = 0
                for p, q in combinations(s, 2):
                    vistos = set()
                    for i in hit[p] & hit[q]:
                        if grados[i][0]**2 > 4*len(s):
                            continue
                        t, z = divmod(i-1, p*q)
                        z += 1
                        exige(t < K, "índice de fila")
                        for r in s:
                            if r in (p, q) or i not in hit[r]:
                                continue
                            exige(r not in vistos and (z+t*p*q-a[r]) % r == 0, "marca")
                            vistos.add(r)
                            marcas += 1
                            if i == n and t == K-1:
                                extremos.add("último")
                            if z == p*q:
                                extremos.add("cero")
                exige(por_ternas == retenidas == 2*marcas and ponderadas <= 3*retenidas,
                      "tres cuentas de ternas")
                desde_filas += marcas
            exige(y2 <= fuera_diagonal + exceso, "diagonal en el apoyo")
            exige(xy**3 <= x3*y2*exceso and nuevos <= masa*(1 + Q(h, p0)),
                  "momento mixto y nuevo primo")
            exige(exceso < 3*h*(g+h) + nuevos, "balance del descenso")
    exige(desde_filas > 0 and descartadas > 0 and {"último", "cero"} <= extremos,
          "faltan casos de frontera")
    return giros, desde_filas, descartadas


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="admitir la recta prohibida en las reducciones singulares")
    args = parser.parse_args()
    valores = determinantes(args.self_test)
    if args.self_test:
        print("Mutación no detectada")
        return 1
    e = primos_y_precios()
    geometria(e)
    print("CONTROL_OK rango", frontera_interseccion(), "reducciones", excepciones(),
          "gemelas", valores[0], "menores", valores[1:], "filas", filas_trasladadas(), "márgenes", transferencia(e))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
