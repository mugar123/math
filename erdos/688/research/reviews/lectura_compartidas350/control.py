#!/usr/bin/env python3
"""Contraste independiente de B-350. Solo ejemplos finitos y aritmética exacta."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod
import sys


def comprobar(ok, *datos):
    if not ok:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(a, b):
    return [p for p in range(max(a + 1, 2), b + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def suelo(n, a, b):
    """Parte entera de n elevado a a/b, por bits."""
    objetivo = n**a
    y = 0
    for bit in reversed(range((objetivo.bit_length() + b - 1) // b)):
        z = y + (1 << bit)
        if z**b <= objetivo:
            y = z
    comprobar(y**b <= objetivo < (y + 1)**b, "extremos", n, a, b)
    return y


def margenes():
    u, v, a, b = map(F, (".3679", ".3682", ".583", ".590"))
    el, h = a * (1 - v), b * (1 - u)
    gama = (1 - u) * (b - F(1, 2))
    rho = 1 - 3 * (1 - u) * (1 + b - a) / 2
    om = (2 - 3*b) * (1 - v)
    theta = F(".19")
    comprobar(1 < u * sum(F(1, factorial(j)) for j in range(9)), "corte")
    comprobar(3*u > 1 and v < el and h < F(3, 8), "bandas separadas")
    comprobar(a*(1-u) < F(".3686") < F(".3726") < b*(1-v), "núcleo")
    comprobar((a-theta)*(1-v) > F(".24") and F(".409")*(1-v) > F(".258"),
              "grupos de ofertas")
    z = b/a - 1
    comprobar(z-z*z/2 > F(".0119") and z-z*z/2+z**3/3 < F(".012"),
              "masa en una fila")
    comprobar(4*(h/el - 1) < F(1, 20), "rectángulos de centros")
    comprobar(2*(h-theta) < u and 2*theta > h, "poda de centros")
    comprobar(rho > F(".04") and 2*h + v/2 + rho < 1, "caracteres")
    kmax = 1-u-el
    comprobar(kmax + (3*h+om)/2 + rho < 1 and om < 1-v-h, "ventanas")
    comprobar((1+el-v-h-(b-a)*(1-u))/2 > kmax > theta, "rectas, franja reducida")
    comprobar((el+F(".02"))/2 > theta > om, "rectas en cada parte")
    comprobar((1-u)*(1-b)-rho < (1-v)*(1-b) < el, "número de lecturas")

    t = F(".22")
    comprobar(2*t > 1-a and 2*b-1+t == F(".40") < 1-b, "niveles del anexo")
    comprobar((3-4*b)*(1-v)-2*theta == F(".024352"), "diagonal del anexo")

    # Extremos de los exponentes afines en log_n p, log_M r, alfa y el corte de q.
    casos = 0
    for s, t, alfa, beta in product((u, v), (a, b), (F(".02"), om), (a, b)):
        m = 1-s
        r = m*t
        k = m-r
        B = (k + m*beta)/2
        B0 = (alfa + m*b)/2
        j = m*(1-b)
        comprobar(k <= kmax and 3*B <= 1-rho and B > k, "escala", s, t, beta)
        comprobar(r+B-m <= gama - m*(b-beta)/2, "cambio de franja")
        comprobar(j+B-m+m*(a+b-1)/2 <= 0, "poda por fila")
        comprobar(j+B-m-s+r+(3*u-1)/2 <= 0, "poda por auxiliar")
        comprobar(B-m-s+r+u-gama <= 0, "poda con un entero")
        comprobar(r+B0+(om-alfa)/2 <= m, "coste de las partes")
        casos += 1
    comprobar(33*63 < 10*961 and 40/u < 109 and 8/u < 25, "constantes de la lectura")
    comprobar(F(5, 512)+F(2, 24) < F(1, 3) and 3*109 < 512, "umbral del rango")
    return casos, str(rho), str(om)


def determinante(filas):
    """Leibniz por subconjuntos de columnas ya usados, sin divisiones."""
    nivel = {0: 1}
    for fila in filas:
        nuevo = defaultdict(int)
        for mascara, valor in nivel.items():
            for i, a in enumerate(fila):
                if not (mascara >> i) & 1:
                    signo = -1 if (mascara >> (i+1)).bit_count() % 2 else 1
                    nuevo[mascara | (1 << i)] += signo * a * valor
        nivel = nuevo
    return nivel[(1 << len(filas))-1]


def orden(delta, q):
    comprobar(delta != 0, "menor nulo")
    v = 0
    while delta % q == 0:
        delta //= q
        v += 1
    return v


def menor(puntos, monomios, q, w, pasos, ancho, retirados=()):
    comprobar(len(puntos) == len(monomios) == len(pasos), "tamaño del menor")
    grupos = Counter()
    for (x, y), t in zip(puntos, pasos):
        comprobar(0 < y <= x and x % q and (y+t*x-w) % q == 0, "marca", x, y, t)
        if t not in retirados:
            grupos[t] += 1
    delta = determinante([[x**i * y**j for i, j in monomios] for x, y in puntos])
    val = orden(delta, q)
    minimo = sum(i//ancho for v in grupos.values() for i in range(v))
    comprobar(val >= minimo, "valoración del menor", q, val, "<", minimo)
    return val, minimo


def algebra(retener_factor):
    # La suma de los niveles comprueba la cota aun si v no es múltiplo del ancho.
    casos = 0
    for l in range(1, 26):
        for d in range(l+1):
            j = comb(l+2, 2) - (comb(l+2-d, 2) if d else 0)
            ancho = d or l+1
            comprobar(l*ancho <= 2*j, "incremento", l, d)
            pisos = 0
            for v in range(1, j+1):
                pisos += (v-1)//ancho
                a = v % ancho
                comprobar(2*ancho*pisos == v*(v-ancho)+a*(ancho-a), "pisos", ancho, v)
                casos += 1

    # Plano de grado tres con dos grupos de cinco filas y la misma clase de 53.
    puntos = []
    pasos = [i % 2 for i in range(10)]
    for i, (p, r) in enumerate(zip(primos(10, 43), primos(100, 150))):
        x = p*r
        y = (9 - pasos[i]*x) % 53 + 53*(i+1)**2
        comprobar(y+pasos[i]*x <= 15000 < 53*x, "paso del plano")
        puntos.append((x, y))
    plano = menor(puntos, [(i, j) for i in range(4) for j in range(4-i)],
                  53, 9, pasos, 4)

    # G=(Y-2)^2-(X-223). Las dos raíces de cada recta se reparten casi por igual.
    mono = [(i//2, i % 2) for i in range(11)]
    ensayos = []
    for pasos in ([1]*11, [1]*6+[2]*5):
        ks = []
        for t, v in Counter(pasos).items():
            raices = [k for k in range(17) if (k+2+t*(223+k*k)-225) % 17 == 0]
            comprobar(len(raices) == 2, "raíces del corte", t)
            ks += [raices[i % 2]+17*(i//2) for i in range(v)]
        puntos = [(223+k*k, 2+k) for k in ks]
        val, cota = menor(puntos, mono, 17, 225, pasos, 2)
        comprobar(val == cota == orden(prod(y-x for x, y in combinations(ks, 2)), 17),
                  "saturación del exponente", ks)
        ensayos.append(val)

    # G=17(X-A)^2+(X-A)+2-Y gana el factor Z tras homogeneizar y reducir.
    A = 10**6
    puntos = [(A+k, 17*k*k+k+2) for k in range(0, 187, 17)]
    caida = menor(puntos, [(j, i) for i, j in mono], 17, 2, [0]*11, 2)

    # G=(Y-2)^2-17^2(X-223). La recta Y=2 es un factor doble módulo 17.
    puntos = [(223+k*k, 2+17*k) for k in (0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12)]
    for x, y in puntos:
        gx, gy = -17**2, 2*(y-2)
        comprobar((y-2)**2 == 17**2*(x-223) and gx % 17 == gy % 17 == 0,
                  "singularidad modular")
        comprobar(2*gx*gx == 2*17**4, "curvatura")
    doble = menor(puntos, mono, 17, 2, [0]*11, 2, () if retener_factor else (0,))
    comprobar(doble == (5, 0), "factor que debe apartarse")
    return casos, plano, tuple(ensayos), caida, doble


def rectas():
    # Recta -X+13Y-3=0. En t=4 el divisor 53 aparece con entero no nulo.
    pares = [(29, 103), (31, 67), (37, 73), (41, 83), (43, 61), (47, 89)]
    productos = [p*r for p, r in pares]
    for x in productos:
        y = (x+3)//13
        comprobar(x+3 == 13*y and x % 53 and 1 <= y <= x, "recta", x)
        for t in range(9):
            sitio = y+t*x
            comprobar(13*sitio-3 == (1+13*t)*x != 0, "divisor de la recta")
            comprobar(((13*sitio-3) % 53 == 0) == (t == 4), "paso excepcional")
    # Recta X+Y-c=0 en un bloque donde todos los restos se encuentran en c.
    c = 3500
    xs = [x for x in productos if x < c <= 2*x]
    etiquetas = primos(149, 179)
    for x in xs:
        y = c-x
        ceros = [t for t in range(9) if y+t*x == c]
        comprobar(0 < y <= x and ceros == [1], "entero nulo", x)
        for q in etiquetas:
            comprobar(x % q and [t for t in range(9) if (y+t*x-c) % q == 0] == ceros,
                      "marcas en el centro", x, q)
    return len(productos), len(xs)*len(etiquetas)


def centro_comun():
    """Un centro en los dos extremos y otro con restos originales nulos."""
    n = 3_000_000_000
    filas = primos(suelo(n, 3679, 10000), suelo(n, 3682, 10000))
    nucleo = set(primos(suelo(n, 3686, 10000), suelo(n, 3726, 10000)))
    comprobar(len(filas) == 3 and len(nucleo) == 35, "franjas exactas")
    resultados = []
    for centro in (1, n, filas[0]*max(nucleo)):
        aciertos = Counter()
        tamanos = []
        for p in filas:
            origen = 1+(centro-1) % p
            m = (n-origen)//p+1
            i = 1+(centro-origen)//p
            f = primos(suelo(m, 583, 1000), suelo(m, 590, 1000))
            comprobar(nucleo.issubset(f) and min(f) > max(filas), "inclusión", p)
            grado = Counter()
            aceptados = []
            for q in f:
                sitios = range(1+(i-1) % q, m+1, q)
                cruces = sum(grado[x] for x in sitios)
                comprobar(cruces == len(aceptados), "segundo sitio", p, q)
                if 16*q*cruces > m+16*sum(grado.values()):
                    break
                aceptados.append(q)
                grado.update(sitios)
            masa = sum(grado.values())
            comprobar(sum(d*d for d in grado.values()) <= m and
                      len(grado) == masa-len(aceptados)+1, "selección completa", p)
            tamanos.append((m, len(f), len(aceptados)))
            for q in set(f)-set(aceptados):
                cuentas = Counter()
                for x, d in grado.items():
                    cuentas[x % q] += d
                verdadero = cuentas.pop(i % q)
                rival = max(cuentas.values())
                comprobar(16*q*verdadero > m+16*masa, "parada terminal", p, q)
                comprobar(255*q*verdadero-m > 257*q*rival+m, "máximo con tolerancia", p, q)
                comprobar((origen+p*(i % q-1)-centro) % q == 0, "origen común", p, q)
                comprobar(4*q < m, "un punto no basta para la segunda prueba", p, q)
                if q in nucleo:
                    aciertos[q] += 1
        comunes = sum(k == len(filas) for k in aciertos.values())
        comprobar(comunes > 0, "sin máximos compartidos")
        resultados.append((tuple(m for m, _, _ in tamanos), comunes))
    return tuple(resultados)


def construir():
    """Franjas de prueba. Dos progresiones cargadas y dos centros a recortar."""
    n = 1_300_000
    filas = (131, 137, 139)
    f = primos(250, 970)
    centro = 131*137*30
    origen = {131: centro, 137: centro, 139: centro+11*131}

    def clase(p, x):
        return range(1+(x-1) % p, n+1, p)

    comprobar(131*137*139 > n and len(f) == 110, "longitud de prueba")
    for i, q in enumerate(f):
        if i < 49:
            r = (607, 613)[i % 2]
            xs = [x for x in clase(131*r, centro) if x != centro]
            origen[q] = xs[(i//2) % len(xs)]
        elif i < 59:
            origen[q] = centro
        elif i < 75:
            origen[q] = centro+11*131
        elif i < 91:
            origen[q] = centro+257*131
        else:
            origen[q] = 73*i*i+18
    # El 293 ofrece dos auxiliares en un solo origen. El 857 visita los dos
    # en llegadas distintas y alejadas de sus respectivos encuentros con el 277.
    origen[293] = centro
    origen[857] = clase(131*607, centro)[5]
    grados = Counter(x for q in f for x in clase(q, origen[q]))
    umbral = suelo(n, 19, 100)
    h = {x for x, d in grados.items() if d > umbral}
    comprobar(h == {539851, 572077}, "centros", h)
    d = sum(grados[x] for x in h)
    comprobar(d*d <= len(f)*(d+2*len(h)**2), "repeticiones")
    dobles = [p for p in origen if all(x in clase(p, origen[p]) for x in h)]
    comprobar(dobles == [131], "fila en dos centros", dobles)

    m = {p: len(clase(p, origen[p])) for p in filas}
    sitios, marcas = {}, {}
    for p in filas:
        # Cada sitio y sus visitantes se obtienen primero por inspección del intervalo.
        visitas = {x: [] for x in clase(p, origen[p])}
        for q in f:
            sitios[p, q] = [x for x in visitas if (x-origen[q]) % q == 0]
            for x in sitios[p, q]:
                visitas[x].append(q)
        for r in f:
            xs = sitios[p, r]
            comprobar(xs == list(clase(p*r, xs[0])), "alineación", p, r)
            reales = {(q, t) for t, x in enumerate(xs) if x not in h
                      for q in visitas[x] if q != r}
            modulares = set()
            for q in f:
                if q != r:
                    t = (origen[q]-xs[0])*pow(p*r, -1, q) % q
                    if t < len(xs) and xs[t] not in h:
                        modulares.add((q, t))
            comprobar(modulares == reales, "marcas por congruencias", p, r)
            marcas[p, r] = sorted(reales)
    return n, filas, f, origen, h, m, sitios, marcas


def selecciones(filas, f, m, sitios):
    elegidos, separados = {}, {}
    for p, divisor in product(filas, (0, 2, 16)):
        a, d = [], Counter()
        while True:
            for q in [607, 613]+f:
                if q in a:
                    continue
                xs = sitios[p, q]
                if divisor:
                    vale = divisor*q*sum(x in d for x in xs) <= m[p]
                else:
                    vale = 16*q*sum(d[x] for x in xs) <= m[p]+16*sum(d.values())
                if vale:
                    a.append(q)
                    d.update(xs)
                    break
            else:
                break
        union = set().union(*(sitios[p, q] for q in f))
        comprobar(m[p]*sum(F(1, r) for r in a) <= (3 if divisor == 2 else 2)*len(union),
                  "masa de auxiliares", p)
        if not divisor:
            comprobar(sum(v*v for v in d.values()) <= m[p], "segundo momento", p)
            elegidos[p] = a
        if divisor == 16:
            separados[p] = a
    return elegidos, separados


def colores(sitios, marcas):
    # Probar dos módulos en las mismas etiquetas. Cada suma se compara con su media
    # antes de elegir el lote. Al maximizar después, la igualdad de medias falla.
    rs = (563, 569, 571, 607, 613, 251)
    casos = estrictas = 0
    excesos = []
    for p, j, q in ((131, 2, 349), (137, 4, 577)):
        grupos = defaultdict(list)
        for r in rs:
            for visit, t in marcas[p, r]:
                if visit == q:
                    grupos[sitios[p, r][t]].append(r)
        titulares = [min(v) for v in grupos.values()]
        comprobar(len(set(titulares)) == len(titulares) > 0, "testigo doble")
        total = 4**len(rs)
        hits = [0]*j
        propia = [0]*j
        cola = [0]*j
        optimo = 0
        for paleta in product(range(4), repeat=len(rs)):
            color = dict(zip(rs, paleta))
            lotes = [{r for r in rs if color[r] % j == k} for k in range(j)]
            comprobar(not lotes[0].intersection(r for r in rs if color[r] % 2 == 1),
                      "lotes no disjuntos")
            valores = []
            for k, lote in enumerate(lotes):
                y = sum(r in lote for v in grupos.values() for r in v)
                v = sum(bool(lote.intersection(w)) for w in grupos.values())
                testigos = sum(r in lote for r in titulares)
                comprobar(testigos <= v <= y, "testigos y sitios")
                hits[k] += j*y
                propia[k] += j*testigos
                valores.append(j*sum(len(marcas[p, r]) for r in lote if len(marcas[p, r]) > 10))
                cola[k] += valores[-1]
                estrictas += testigos < v
                casos += 1
            optimo += max(valores)
        inicial = sum(len(marcas[p, r]) for r in rs if len(marcas[p, r]) > 10)
        comprobar(cola == [total*inicial]*j, "cola de lote fijado")
        comprobar(hits == [total*sum(map(len, grupos.values()))]*j, "sesgo en Y")
        comprobar(propia == [total*len(grupos)]*j, "sesgo en testigos")
        excesos.append(str(F(optimo, total)-inicial))
    comprobar(estrictas > 0 and F(excesos[0]) > 0, "ensayo sin selección posterior")
    return casos, estrictas, tuple(excesos)


def podas(filas, m, sitios, marcas, ancho):
    # Todas las configuraciones del grafo 3 por 3. Fijamos una ventana peor por
    # arista y contamos por separado incidencias, sitios y pérdidas de grado.
    aristas = list(product(filas, (607, 613, 569)))
    pesos = {p: F(j, p*m[p]) for p, j in zip(filas, (1, 2, 4))}
    registros = []
    for p, r in aristas:
        xs = sitios[p, r]
        mt = marcas[p, r]
        perdida, inicio = max((sum(a <= t < a+ancho for _, t in mt), a)
                              for a in range(len(xs)))
        antes = {(q, xs[t]) for q, t in mt}
        despues = {(q, xs[t]) for q, t in mt if not inicio <= t < inicio+ancho}
        comprobar(len(antes)-len(despues) == perdida, "coste de la ventana")
        registros.append((antes, despues))

    def medir(indices, borrar):
        activos = {p: set() for p in filas}
        y = F(0)
        for i in indices:
            p, _ = aristas[i]
            conjunto = registros[i][borrar]
            y += pesos[p]*len(conjunto)
            activos[p].update(conjunto)
        return y, sum(pesos[p]*len(v) for p, v in activos.items())

    pruebas = estrictas = 0
    for mascara in range(1 << len(aristas)):
        g = {i for i in range(len(aristas)) if mascara >> i & 1}
        y, v = medir(g, 0)
        for lado, tope in ((0, 2), (1, 1)):
            for vertice, grado in Counter(aristas[i][lado] for i in g).items():
                if grado > tope:
                    continue
                quitar = {i for i in g if aristas[i][lado] == vertice}
                y2, v2 = medir(g-quitar, 1)
                coste = sum(pesos[aristas[i][0]] *
                            (len(registros[i][0]) - (0 if i in quitar else len(registros[i][1])))
                            for i in g)
                comprobar(0 <= v-v2 <= y-y2 == coste, "ventana y poda", mascara)
                estrictas += v-v2 < y-y2
                pruebas += 1
    comprobar(estrictas > 0, "ningún testigo compartido")
    return pruebas, estrictas


def cuadrados(primeras, vivas, sitios, radio, m, f, pago):
    # Pesos r sin el denominador M. Recuento independiente por parejas de caminos.
    caminos = defaultdict(list)
    for (p, r), lista in primeras.items():
        for q, t in lista:
            for s, j in vivas[p, r]:
                if abs(t-j) > radio:
                    caminos[p, q].append((s, sitios[p, r][j], r, t, j))
    total = F(0)
    repetidas = diferentes = 0
    for (p, q), viajes in caminos.items():
        entrada, etiqueta = Counter(), Counter()
        for s, y, r, t, j in viajes:
            entrada[s, y] += r
            etiqueta[s] += r
        total += F(sum(etiqueta.values()), m[p])
        # Cauchy con pesos recíprocos en el segundo visitante.
        diagonal = sum(s*a*a for (s, _), a in entrada.items())
        conjunto = sum(s*a*a for s, a in etiqueta.items())
        masa = sum(F(1, s) for s in f if s != q)
        fuera = 0
        for (s, y, r, t, j), (s2, z, v, t2, j2) in product(viajes, repeat=2):
            if s != s2 or r == v:
                continue
            if y == z:
                repetidas += 1
                continue
            x, x2 = sitios[p, r][t], sitios[p, v][t2]
            comprobar(len({p, q, r, s, v}) == 5 and len({x, x2, y, z}) == 4,
                      "etiquetas o sitios repetidos", p, q)
            k, resto = divmod(x2-x, p*q)
            l, resto2 = divmod(z-y, p*s)
            comprobar(resto == resto2 == 0 and k*l and
                      l*s == k*q+(j2-t2)*v-(j-t)*r, "cierre de cuatro sitios")
            comprobar((p, q, s, {r, v}) == (131, 277, 857, {607, 613}),
                      "camino de contraste", p, q, r, v, s)
            diferentes += 1
            fuera += s*r*v
        comprobar(diagonal+fuera == conjunto and 0 < masa < 1 and
                  sum(etiqueta.values())**2 <= masa*conjunto, "desarrollo del cuadrado")
    comprobar(total == pago and repetidas and diferentes, "recuento por caminos")
    return repetidas, diferentes


def visitas(n, filas, f, origen, h, m, sitios, marcas, a, ancho, unicas):
    # (28) con Z=1 y el tope explícito de §7.
    vivas = {}
    for (p, r), lista in marcas.items():
        P, R = (1 << (z.bit_length()-1) for z in (p, r))
        k = (n+P*R-1)//(P*R)
        d = len(lista)
        if m[p] < r*d and d**200 * P**59 <= k**100 * n**59:
            vivas[p, r] = lista
    comprobar(set(vivas) == {(131, 607), (131, 613)}, "parejas de (28)")

    primeras = defaultdict(list)
    bajas = fuera = 0
    coste_pisos = F(0)
    for p, q in product(filas, f):
        cupo = m[p]//(16*q)
        coste_pisos += F(m[p], 16*q)-cupo
        if q in a[p] or h.intersection(sitios[p, q]):
            fuera += cupo
            continue
        opciones = [(r, t) for r in a[p] for w, t in marcas[p, r] if w == q]
        if unicas:
            por_sitio = {}
            for r, t in opciones:
                por_sitio.setdefault(sitios[p, r][t], (r, t))
            opciones = list(por_sitio.values())
        comprobar(len(opciones) > cupo, "parada de la selección", p, q)
        for r, t in opciones[:cupo]:
            if (p, r) in vivas:
                primeras[p, r].append((q, t))
            else:
                bajas += 1

    candidatos = defaultdict(list)
    btotal = ktotal = pago = F(0)
    borradas = 0
    radio = (ancho-1)//2
    for (p, r), lista in vivas.items():
        xs = sitios[p, r]
        k = F(m[p], r)
        S = primeras[p, r]
        b = min(sum(not (i <= t < i+ancho) for _, t in S)
                for i in range(1-ancho, len(xs)))
        por_t = Counter(t for _, t in S)
        borradas += max(sum(por_t[i] for i in range(j, j+ancho)) for j in range(len(xs)))
        contribucion = 0
        for q, t in lista:
            x = xs[t]
            segundos = [(w, j) for w, j in lista if abs(j-t) > radio]
            comprobar(all(w != q for w, j in segundos), "segunda etiqueta repetida")
            # Por separado, reconstruir (33) sin usar la lista para contar las llegadas.
            saltos = [i-t for i, y in enumerate(xs) if abs(i-t) > radio and y not in h]
            comprobar(len(saltos) <= k+1, "longitud de la progresión")
            principal = desviacion = F(0)
            for w in f:
                if w not in (q, r):
                    resto = (origen[w]-x)*pow(p*r, -1, w) % w
                    media = F(len(saltos), w)
                    principal += media
                    desviacion += sum(d % w == resto for d in saltos)-media
            comprobar(principal+desviacion == len(segundos), "descomposición", p, r, q)
            candidatos[p, q].append((len(segundos)*r, r, t))
            if (q, t) in S:
                comprobar(sum(abs(j-t) > radio for _, j in S) >= b, "radio centrado", p, r)
                contribucion += len(segundos)
        comprobar(contribucion >= b*len(S) >= b*b > 0, "supervivencia", p, r)
        btotal += b
        ktotal += k
        pago += contribucion/k

    optimo = libre = F(0)
    for (p, q), lista in candidatos.items():
        cupo = m[p]//(16*q)
        mejor = max(sum(v for v, _, _ in parte) for l in range(min(cupo, len(lista))+1)
                    for parte in combinations(lista, l)
                    if not unicas or len({sitios[p, r][t] for _, r, t in parte}) == l)
        top = sorted(lista, reverse=True)
        if unicas:
            por_sitio = {}
            for v, r, t in top:
                por_sitio.setdefault(sitios[p, r][t], (v, r, t))
            top = list(por_sitio.values())
        top = top[:cupo]
        comprobar(sum(v for v, _, _ in top) == mejor, "máximo por consulta", p, q)
        optimo += F(mejor, m[p])
        libre += F(sum(v for v, _, _ in lista), m[p])
    comprobar(0 < btotal*btotal <= ktotal*pago <= ktotal*optimo < ktotal*libre,
              "Cauchy o cupo compartido")
    masa_teorica = sum(m.values())*sum(F(1, 16*q) for q in f)
    quedan = masa_teorica - coste_pisos - fuera - bajas - borradas
    union = sum(len(set().union(*(sitios[p, r] for r in f))) for p in filas)
    peso_a = sum(F(m[p], r) for p in filas for r in a[p])
    comprobar(0 < quedan == btotal and ktotal <= peso_a <= 2*union, "cuenta de (32)")
    comprobar((quedan/n)**2 <= 2*F(union, n)*(optimo/n), "paso a (31)")
    detalle = cuadrados(primeras, vivas, sitios, radio, m, f, pago) if unicas else str(libre/n)
    return bajas, sum(map(len, primeras.values())), int(btotal), str(optimo/n), detalle


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: python3 control.py [--self-test]")
    constantes = margenes()
    lineas = rectas()
    menores = algebra(bool(sys.argv[1:]))
    centros = centro_comun()
    n, filas, f, origen, h, m, sitios, marcas = construir()
    a, c = selecciones(filas, f, m, sitios)
    muestras = colores(sitios, marcas)
    # 0.145 < omega < 0.146. Ambos extremos dan el mismo suelo en esta prueba.
    ancho = suelo(n, 145, 1000)
    comprobar(ancho == suelo(n, 146, 1000), "ancho de la ventana")
    grafos = podas(filas, m, sitios, marcas, ancho)
    pagos = visitas(n, filas, f, origen, h, m, sitios, marcas, a, ancho, False)
    anexo = visitas(n, filas, f, origen, h, m, sitios, marcas, c, ancho, True)
    print("CONTROL_OK", constantes, lineas, menores, centros, muestras, grafos, pagos, anexo)


if __name__ == "__main__":
    main()
