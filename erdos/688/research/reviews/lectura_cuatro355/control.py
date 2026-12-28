#!/usr/bin/env python3
"""B-355. Contraste independiente en una fila del intervalo original."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, prod
import sys


N = 10**21
P = 53_198_597
RADIO = 562


def comprobar(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def escalas():
    u, v, a, b = map(F, (".3679", ".3682", ".583", ".590"))
    ell, h = a*(1-v), b*(1-u)
    bajo, alto = (1-v)*(1-b), 1-u-ell
    rho, gamma = 1-2*h, (2*b-1)*(1-u)
    xi, omega = rho-gamma, (2-3*b)*(1-v)
    comprobar(u*sum(F(1, factorial(i)) for i in range(8)) > 1 and
              3*u > 1 and v < ell < h < F(3, 8), "extremos")
    for p, r, s in product((u, v), (a, b), (a, b)):
        comprobar(ell <= (1-p)*r <= h and bajo <= (1-p)*(1-s) <= alto and
                  (1-p)*(r+s-1) <= gamma and p+(1-p)*r < 2*h, "fila", p, r, s)
    techo = (1-u)*(1+b-a)/2
    comprobar(2*(h-F(".19"))-u == F("-.002022") and
              3*techo == F(".95478705") and h-techo == F(".05467665") and
              alto+(3*h+omega)/2 == F(".8958261"), "cola, centros y ventana")
    comprobar(1-a < F(".44") and F(".22")+2*b-1 == F(".40") and
              (3-4*b)*(1-v)-F(".38") == F(".024352") and
              omega == F(".145314") < bajo, "diagonal")
    comprobar((rho, xi, rho+bajo-h, rho+2*bajo-2*h, xi+bajo-h) ==
              tuple(map(F, (".254122", ".140344", ".140221", ".026320", ".026443"))),
              "rangos compartidos")
    t = h/ell-1
    comprobar(F(".36") < ell and t < F(1, 80) and 18*F("4.1")*t < F(".95") and
              F("4.1")*t < F(".052") and v+h+alto < F("1.005") < 3*ell and
              v+h+alto-F(".44") < F(".566") and (F(".566")-bajo)/ell < F(".84") and
              F(".44")+alto < 2*h and F(".44")+rho+bajo < 1, "curvas")
    beta, delta = F(".130"), F(".006")
    j = beta+1-u-2*ell
    ganancia = 2*(1+bajo)-(v+beta+2*alto)+ell-1-3*alto
    comprobar(v+2*h-1 < beta < xi and 1+beta < 4*u and
              2*j < beta and beta+alto < 2*ell and
              max(omega, 2*delta+h-beta, alto-delta+F(".001")) < bajo and
              v+beta+2*alto < 1+bajo and ganancia == F(".0694124") and
              2*F(1, 200) < (b-a)/b, "corte relajado")
    # El entero 1126 se certifica sin potencias de exponente medio millón.
    comprobar(F(5, 97) < 21*omega-3 < F(11, 213) and
              1126**97 < 10**(3*97+5) and 1127**213 > 10**(3*213+11)
              and (1126-1)//2 == RADIO, "radio")
    # El ensayo del lector recorta visitantes, nunca la cuenta de (28).
    t = F(".369")
    kt, rt = max(bajo, 1-v-t), 1-2*t
    comprobar(a*(1-u) < t < b*(1-v) and v+t < 2*t and
              (rt, rt+kt, rt+2*kt) == (F(".262"), F(".5248"), F(".7876")) and
              1+t-alto == F("1.1052394"),
              "recorte del lector")
    return str(xi), str(ganancia)


def raiz(valor, grado):
    a, b = 0, 1 << ((valor.bit_length()+grado-1)//grado)
    while b-a > 1:
        c = (a+b)//2
        if c**grado <= valor:
            a = c
        else:
            b = c
    return a


def banda(m):
    return raiz(m**583, 1000), raiz(m**59, 100)


def visitantes(m):
    """Criba del segmento impar de (M^.583, M^.590]."""
    a, b = banda(m)
    inicio = a+1+(a % 2)
    comprobar(inicio > isqrt(b) and P < inicio, "extremos de la criba", inicio, b)
    vivos = bytearray([1])*((b-inicio)//2+1)
    for d in range(3, isqrt(b)+1, 2):
        i = (-inicio*((d+1)//2)) % d
        vivos[i::d] = bytes(1+(len(vivos)-1-i)//d)
    f = [inicio+2*i for i, ok in enumerate(vivos) if ok]
    comprobar(len(f) == 729296 and f[:2] == [54802481, 54802507] and
              f[-1] == 67876399 and P*f[0]*f[1] > N and f[0]**10000 > N**3682, "visitantes")
    return f


def camino(m, pares, radio):
    """Cada entrada es (r, q, x, s, y). Pesos r tras multiplicar por M."""
    grupos = defaultdict(list)
    salidas = defaultdict(dict)
    for r, q, x, s, y in pares:
        comprobar(1 <= min(x, y) <= max(x, y) <= N and (y-x) % (P*r) == 0 and
                  abs(x-y) > radio*P*r and (x-y) % q != 0 and len({P, q, r, s}) == 4, "camino")
        comprobar(salidas[q].setdefault(r, x) == x, "primera duplicada")
        grupos[q, s].append((r, x, y))
    for q, tabla in salidas.items():
        comprobar(len(tabla) == len(set(tabla.values())) <= m//(16*q), "cupo", q)
    repetidos = distintos = 0
    por_q = defaultdict(list)
    for (q, s), viajes in grupos.items():
        totales = Counter()
        for r, x, y in viajes:
            totales[y] += r
        fuera = 0
        for (r, x, y), (t, z, w) in permutations(viajes, 2):
            comprobar(len({P, q, r, t, s}) == 5 and z != x, "primos", q, s)
            if w == y:
                repetidos += 1
                continue
            i, a = divmod(z-x, P*q)
            j, b = divmod(w-y, P*s)
            d, e = (y-x)//(P*r), (w-z)//(P*t)
            comprobar(len({x, z, y, w}) == 4 and i*j != 0 and a == b == 0 and
                      j*s == i*q+e*t-d*r, "cuatro desplazamientos", q, s)
            distintos += 1
            fuera += r*t
        total = sum(totales.values())
        comprobar(fuera+sum(t*t for t in totales.values()) == total**2, "diagonal")
        por_q[q].append((s, total))
    for lista in por_q.values():
        # Basta la masa de las etiquetas efectivamente usadas.
        cota = sum(F(1, s) for s, _ in lista)*sum(s*t*t for s, t in lista)
        comprobar(sum(t for _, t in lista)**2 <= cota, "Cauchy por visitante")
    return len(pares), repetidos, distintos


def nominal(m, f, mutar):
    """Dos auxiliares por el 1. Se asigna una sola clase por visitante."""
    r, t, centro = f[:3]
    comunes = f[100:106]
    longitudes = [(m-1)//w+1 for w in (r, t)]
    ocupados = [{0, 1}, {0, 1}]
    # El sitio de índice cero recibe al otro auxiliar y al visitante centro.
    # El índice 1 se deja libre para compensar la segunda marca del centro.
    puntos = [{centro: 1}, {centro: 1}]
    for k, q in enumerate(comunes, 1):
        g = gcd(q-t, q-r)
        factor = (longitudes[1]-1)*g*k//(8*(q-r))
        i, j = factor*((q-t)//g), factor*((q-r)//g)
        comprobar((r*i-t*j) % q == 0 and r*i != t*j, "visitante común", q)
        for h, (w, indice) in enumerate(((r, i), (t, j))):
            comprobar(indice not in ocupados[h] and 1 < indice < longitudes[h],
                      "intersección", w, indice)
            ocupados[h].add(indice)
            puntos[h][q] = 1+P*w*indice
    # Completar los índices libres sin producir cruces accidentales en la otra progresión.
    # La clase elegida en la fila de P tiene índice w*i módulo q, empezando en 0.
    l, k = longitudes
    i = j = 2
    apartados = 0
    cuenta = [2+len(comunes), 2+len(comunes)]
    for q in f[3:]:
        if q in comunes:
            continue
        while i in ocupados[0]:
            i += 1
        while j in ocupados[1]:
            j += 1
        if i < l and r*i*pow(t, -1, q) % q >= k:
            cuenta[0] += 1
            i += 1
            continue
        if i == l and j < k and t*j*pow(r, -1, q) % q >= l:
            cuenta[1] += 1
            j += 1
            continue
        # Para este primo se escoge una clase que evita ambas progresiones.
        a = -1
        paso = r*pow(t, -1, q)
        while a*paso % q < k and q+a >= l:
            a -= 1
        comprobar(q+a >= l, "clase libre", q)
        apartados += 1
    comprobar(i == l and j == k and l == k == 343005 and cuenta == longitudes and
              N < (10**7)**4 and 8**100 < N**19, "completar y recortar H")
    # Fuera de F y de P se toma la clase 0. En R_0 cada primo supera 10^7,
    # pues ell > 0.36 y 10^(21*0.36) > 2*10^7. A lo sumo tres extras por sitio.
    p1 = 1 << (P.bit_length()-1)
    for w, marcas, largo in zip((r, t), cuenta, longitudes):
        r1 = 1 << (w.bit_length()-1)
        techo = (N+p1*r1-1)//(p1*r1)
        comprobar(marcas**200 * p1**59 * 49**100 < techo**100 * N**59
                  and N < 2**70 and 2**10 * 1000**7 < 2718**7,
                  "tope alto con log n menor que 49")
        # La mutación sustituye M/r por el número entero de sitios.
        umbral = largo*w if mutar else m
        comprobar(marcas*w > umbral, "corte inferior (28)", w, marcas, "sitios")
        comprobar(m < marcas*w < m+w, "redondeo", w)
    propios = []
    centrales = []
    for h, w in enumerate((r, t)):
        for q in comunes:
            x = puntos[h][q]
            centrales.append((w, q, x, centro, 1))
            for s in comunes:
                if s != q:
                    propios.append((w, q, x, s, puntos[h][s]))
    ambos = camino(m, propios+centrales, RADIO)
    mismos = camino(m, propios, RADIO)
    comprobar(ambos == (72, 12, 60) and mismos == (60, 0, 60), "llegadas")
    # Una horizontal que pasa por un sitio distinto del centro solo cubre r.
    q0 = comunes[0]
    y0 = puntos[0][q0]
    comprobar((y0-1) % (P*t) != 0, "recta común")
    general = [v for v in propios if v[0] != r]
    particular = [v for v in propios if v[:2] != (r, q0)]
    simetrica = [v for v in particular if (v[0], v[3]) != (r, q0)]
    cuentas = tuple(camino(m, datos, RADIO)[2] for datos in (general, particular, simetrica))
    comprobar(cuentas == (0, 50, 40), "curva común, particular y ambos extremos")
    return (l, k, apartados), ambos, mismos, cuentas


def racional(f, m_anterior):
    """Clases 512x+1 = 0. Dos listas de etiquetas y dos reglas de veto."""
    b = 512
    comprobar(b**100 <= N**13 < (2*b)**100 and (10**7)**4 > b*N+1, "módulo común")
    z = (-pow(b, -1, P)) % P
    m = (N-z)//P+1
    comprobar(banda(m) == banda(m_anterior), "cambio de origen")
    rs = [r for r in f[:6000] if r % b == f[0] % b][:7]
    c = pow(P*rs[0], -1, b)
    comprobar(len(rs) == 7 and c == 93, "auxiliares congruentes")
    clases = {j: [q for q in f if j*q % b == c] for j in (1, 3)}
    listas = {j: [q for q in clases[j] if q > rs[-1]][:11] for j in clases}
    muestras = {q: j for j in listas for q in listas[j]}
    comprobar(len(muestras) == 22 and 3*P*rs[-1]*max(listas[3]) <= b*N+1, "listas")
    posibles = set(f)
    cotas = []
    posiciones = {}
    for r in rs:
        inicio = (c*P*r-1)//b
        largo = (N-inicio)//(P*r)+1
        comprobar(1 <= inicio <= P*r and b*inicio+1 == c*P*r and
                  c < f[0] and c+b*(largo-1) < 4*f[0], "recta", r)
        # Los multiplicadores son 1 o 3. Se contrasta el recuento por
        # etiquetas con una enumeración de las posiciones mediante división.
        esperadas = {q for j in clases for q in clases[j]
                     if q != r and j*P*r*q <= b*N+1}
        halladas = set()
        for i in range(largo):
            valor = c+b*i
            q = valor//3 if valor % 3 == 0 else valor
            if q != r and q in posibles:
                comprobar(q not in halladas and i > 0, "marca repetida", q)
                halladas.add(q)
        comprobar(halladas == esperadas and set(muestras) <= halladas, "marcas", r)
        cotas.append(len(halladas))
        comprobar(m < 200*r*len(halladas) and len(halladas) <= largo-1
                  and (largo-1)*r <= m, "admisión relajada y exclusión original", r)
        for q, j in muestras.items():
            i, residuo = divmod(j*q-c, b)
            x = inicio+i*P*r
            comprobar(not residuo and 0 < i < largo and b*x+1 == j*P*r*q, "posición")
            posiciones[r, q] = x
    # C = 1/32768 da exactamente diez prohibiciones por consulta.
    for q in muestras:
        comprobar((10*q*32768)**1000 <= N*m**1000 < (11*q*32768)**1000,
                  "presupuesto de vetos", q)
    comprobar(1 < N**3 < 3**500, "separación de cocientes")
    comunes = []
    renovados = []
    for q, j in muestras.items():
        finales = listas[4-j]
        for i, r in enumerate(rs):
            x = posiciones[r, q]
            lejanos = [s for s in muestras if abs(posiciones[r, s]-x) > RADIO*P*r]
            comprobar(lejanos == finales, "separación exacta", q, r)
            # Sobre once destinos, dejar uno realiza el mínimo con veto común.
            for lista, s in ((comunes, finales[-1]), (renovados, finales[i])):
                lista.append((r, q, x, s, posiciones[r, s]))
    uno, otro = (camino(m, v, RADIO) for v in (comunes, renovados))
    comprobar(uno == (154, 0, 924) and otro == (154, 0, 0), "veto por consulta")
    return (min(cotas), max(cotas)), uno, otro


def pruebas():
    """Proyección con dos tablas no ortogonales. Voto por pares de primeras."""
    modulos = (3, 5, 7, 11)
    periodo = prod(modulos)
    filas = [tuple({(j+s//3) % s, (j*j+1) % s} for s in modulos) for j in (0, 2)]

    def media(fila):
        return sum(F(len(a), s) for s, a in zip(modulos, fila))

    def gram(f, g):
        return sum(F(len(a & b), s)-F(len(a)*len(b), s*s)
                   for s, a, b in zip(modulos, f, g))

    def puntos(f, x):
        return sum(x % s in a for s, a in zip(modulos, f))

    a, d = (gram(f, f) for f in filas)
    c = gram(*filas)
    det = a*d-c*c
    comprobar(c != 0 and det > 0, "Gram centrado")
    traza = 0
    for x in range(periodo):
        v, w = (puntos(f, x)-media(f) for f in filas)
        delta2 = (d*v*v-2*c*v*w+a*w*w)/det
        traza += delta2
        for i, t in enumerate((v, w)):
            comprobar(t*t <= media(filas[i])*delta2, "proyección común", x, i)
    comprobar(traza == 2*periodo, "traza sobre un periodo", traza)
    # Restricción de las mismas pruebas a cuatro bloques. Las discrepancias
    # se suman, aunque cambie la dimensión de sus espacios centrados.
    for fila in filas:
        desvio = [puntos(fila, x)-media(fila) for x in range(periodo)]
        partes = []
        for etiqueta in (3, 5, 7, 11):
            fragmento = [a if s == etiqueta else set() for s, a in zip(modulos, fila)]
            partes.append([puntos(fragmento, x)-media(fragmento) for x in range(periodo)])
        comprobar(all(sum(p) == y for p, y in zip(zip(*partes), desvio)) and
                  sum(x*x for x in desvio) == sum(y*y for bloque in partes for y in bloque),
                  "restricción de columnas")
    modulos = (43, 47, 53, 59)
    salidas = [(p*r, k, tuple(i for i in range(4) if (p+r+i) % k))
               for p, r, k in zip((13, 17, 19, 23), (29, 31, 37, 41), (2, 3, 4, 5))]
    ocupados = set()
    tablas = {}
    for q, w in product(range(4), repeat=2):
        tablas[q, w] = [{x % primo for x, _, etiquetas in salidas
                        if {q, w, s} <= set(etiquetas) and q != s and (x+q+w+s) % 3 == 0}
                        for s, primo in enumerate(modulos)]
    votos = unicos = mayorias = 0
    media_total = energia = peso = F(0)
    for x, k, etiquetas in salidas:
        l = len(etiquetas)
        peso += F(1, k)
        for q in etiquetas:
            por_s = Counter()
            for w in etiquetas:
                clave = x, q, w
                comprobar(clave not in ocupados, "triple repetido")
                ocupados.add(clave)
                f = tablas[q, w]
                coste = media(f)
                comprobar(coste <= k, "tope de la media")
                if coste:
                    energia += (puntos(f, x)-coste)**2/gram(f, f)
                media_total += coste/(l*k)
                for s in etiquetas:
                    if s != q and x % modulos[s] in f[s]:
                        por_s[s] += 1
            unicos += len(por_s)
            cuenta = sum(2*n >= l for n in por_s.values())
            comprobar(l*cuenta <= 2*sum(por_s.values()), "mayoría")
            votos += F(cuenta, k)
            mayorias += cuenta
    comprobar(votos/2 > media_total and (votos/2-media_total)**2 <= energia*peso and
              0 < mayorias < unicos and
              len(ocupados) == sum(len(e)**2 for _, _, e in salidas), "pesos por par")
    return periodo, int(traza), len(ocupados), str(votos), mayorias, unicos


def creciente():
    """Fila reducida de prueba. Los visitantes se eligen en dos intervalos."""
    def primos(a, b):
        return [r for r in range(a+1, b+1) if all(r % d for d in range(2, isqrt(r)+1))]

    m = 100000
    inicio = primos(2000, 2020)[:2]
    origen = {r: 0 for r in inicio}
    usados = set().union(*(range(0, m, r) for r in inicio))
    testigos = {}
    for w, q in zip(primos(2020, 3200), primos(3300, 6200)):
        i = len(testigos)
        if i == 144:
            break
        r = inicio[i % 2]
        x = r*(1+(i//2) % 48)
        # q verá dos sitios distintos entre las compras previas.
        for y in range(x % q, m, q):
            if y != x:
                nuevos = set(range(y % w, m, w))
                if 16*w*len(nuevos & usados) <= m:
                    usados.update(nuevos)
                    origen[w], origen[q] = y, x
                    testigos[q] = (r, x)
                    break
    filas = {r: set(range(a % r, m, r)) for r, a in origen.items()}
    grados = Counter(i for sitios in filas.values() for i in sitios)
    compras = set()
    union = set()
    salidas = defaultdict(list)
    for q in sorted(filas):
        vistos = len(filas[q] & union)
        if 16*q*vistos <= m:
            compras.add(q)
            union.update(filas[q])
        else:
            r, x = testigos[q]
            comprobar(r in compras and r < q and x in filas[q] & filas[r] and
                      vistos >= 2 and m//(16*q) == 1, "testigo previo", q)
            salidas[r].append((q, x//r))
    comprobar(len(compras) == 146 and max(grados.values()) == 4 and
              sum(F(m, r) for r in compras) <= 2*len(union), "compras")
    marcas, pagos, minimos = [], [], []
    for r in inicio:
        total = sum(grados[i]-1 for i in filas[r])
        marcas.append(total)
        comprobar(r*total > m and len(salidas[r]) == 72, "densidad local", r)
        # Una lista constante quita la primera marca. Otra por salida quita
        # una llegada. Además hay un veto por q y una votación entre las w.
        lista = salidas[r]
        minima = min(sum(not (i <= t < i+10) for q, t in lista) for i in range(50))
        resto = lista[1:]
        pagos_r = 0
        for q, t in resto:
            lejanas = {s for s, u in resto if abs(t-u) > 4}
            primero, segundo, tercero = sorted(lejanas)[:3]
            votos = Counter(tercero if h % 2 == 0 else segundo for h in range(len(resto)))
            vetos = {primero, segundo} | {s for s, v in votos.items() if 2*v >= len(resto)}
            pagos_r += len(lejanas-vetos)
            comprobar(len(lejanas) >= minima-1 and len(vetos) == 3, "poda simultánea")
        comprobar(pagos_r >= (minima-4)**2, "mínimo tras una ventana", r)
        pagos.append(F(pagos_r*r, m))
        minimos.append(minima)
    comprobar((sum(minimos)-8)**2 <= 2*len(union)*sum(pagos), "suma recortada")
    # El coste por casilla depende de que r sea menor que el visitante.
    celdas = defaultdict(list)
    for p, r, s in product((11, 13, 17, 19, 23), (29, 31, 37, 41, 43), primos(46, 103)):
        if (p*r % s) % 3:
            celdas[s, p*r % s].append((p, r))
    cuentas = Counter()
    choques = set()
    for (s, a), pares in celdas.items():
        comprobar(len(pares) == len({p for p, _ in pares}), "una casilla por fila")
        cuentas.update(pares)
        for (p, r), (q, t) in combinations(pares, 2):
            par = tuple(sorted((p*r, q*t)))
            comprobar(par not in choques and (p*r-q*t) % s == 0, "colisión doble")
            choques.add(par)
    mu = sum(F(1, s) for s, _ in celdas)
    d = max(map(len, celdas.values()))
    cantidad = sum(cuentas.values())
    comprobar(cantidad**2 <= 103*mu*(cantidad+2*len(choques)) and
              sum(c*c for c in cuentas.values()) <= 103*d*max(cuentas.values())*mu and
              d > 1 and (11*31) % 53 == (11*137) % 53, "multiplicidad")
    return len(compras), tuple(marcas), tuple(minimos), len(choques), d


def degeneradas():
    """Ramas simples y dobles, y contribución de los primos pequeños."""
    especiales = Counter()
    for p, j, z, simple in product((7, 11, 13, 17), range(-4, 5), range(17), (0, 1)):
        if z >= p:
            continue
        # G = U(U+simple)-A X, U=Y+2X-3. Su curvatura tiene numerador 2 A².
        a = 13 if simple else 17**2
        raices = []
        for x in range(p):
            u = z+(2-j)*x-3
            if (u*(u+simple)-a*x) % p == 0:
                raices.append(x)
        if len(raices) > 2:
            comprobar(len(raices) == p and j == 2 and 2*a*a % p == 0, "especialización")
            especiales[p, int((2*z-6+simple) % p == 0)] += 1
    comprobar(especiales == {(13, 0): 2, (17, 1): 1}, "rectas modulares")
    numero = ceros = 0
    for d, b, izq, ancho in product(range(1, 10), range(-13, 14), range(-8, 1), (9, 17)):
        if gcd(b, d) != 1:
            continue
        valores = [abs(b+d*i) for i in range(izq, izq+ancho)]
        numero += 1
        if 0 in valores:
            i = valores.index(0)
            comprobar(d == 1 and prod(x for x in valores if x) ==
                      factorial(i)*factorial(ancho-1-i), "cero interior o extremo")
            ceros += 1
            continue
        for p in (2, 3, 5, 7, 11, 13, 17):
            if d % p == 0:
                comprobar(all(x % p for x in valores), "primo del denominador")
                continue
            potencia = p
            while potencia <= ancho:
                comprobar(sum(x % potencia == 0 for x in valores) >= ancho//potencia,
                          "potencia prima", p, potencia)
                potencia *= p
    return sum(especiales.values()), numero, ceros


def revisar(mutar):
    comprobar(N**3679 < P**10000 <= N**3682 and
              all(P % d for d in range(2, isqrt(P)+1)), "primo de la fila")
    m = (N-1)//P+1
    f = visitantes(m)
    print("CONTROL_OK", escalas(), nominal(m, f, mutar), racional(f, m),
          pruebas(), creciente(), degeneradas())


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: python3 control.py [--self-test]")
    revisar(bool(sys.argv[1:]))
