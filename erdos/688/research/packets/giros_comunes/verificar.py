"""Contrastes finitos de B-257. Solo enteros y fracciones de la biblioteca estándar."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def enteros():
    """Filas de primos verdaderos. Se conservan las tiras de cada extremo."""
    primos = (3, 5, 7)
    escala = prod(primos)
    masa = sum(escala // p for p in primos)
    casos = comparaciones = bordes = pagos = 0
    for n in (23, 71, 151):
        for k in range(11):
            a = {p: (k*k + p*k + 2*k + i) % p for i, p in enumerate(primos)}
            x = {p: [int(i % p == a[p]) for i in range(1, n+1)] for p in primos}
            d = [sum(col) for col in zip(*x.values())]
            g = [max(0, v-1) for v in d]
            exigir(all(z*z+z == y*(y-1) for y, z in zip(d, g)), "exceso", n, k)
            saltos = [(0, 0, 0), (1, 1, 1), (-2, -2, 4), (3, 5, 7),
                      (1-n, n-1, 8), (2, 4, 6), (0, -5, -5)]
            for offsets in saltos:
                grupos = defaultdict(list)
                for p, h in zip(primos, offsets):
                    grupos[h].append(p)
                for h, bloque in grupos.items():
                    r = sum(escala // p for p in bloque)
                    m = [sum(x[p][i] for p in bloque) for i in range(n)]
                    gh = [g[i+h] if 0 <= i+h < n else 0 for i in range(n)]
                    bruto = sum(u*v for u, v in zip(m, gh))
                    grado = coste = tira = 0
                    for p in bloque:
                        for i in range(n):
                            if (i+1-a[p]-h) % p:
                                continue
                            sin_p = d[i]-x[p][i]
                            grado += sin_p
                            coste += int(h % p != 0 and sin_p > 0)
                            if i-h < 0 or i-h >= n:
                                tira += g[i]
                    exigir(bruto == grado-coste-tira, "precio y bordes", n, k, h)
                    bordes += int(tira != 0)
                    for limite in (1, 2, 5):
                        clip = [min(v, limite*u) for u, v in zip(g, gh)]
                        alto = sum(z*(v-w) for z, v, w in zip(m, gh, clip))
                        exigir(bruto == alto+sum(z*w for z, w in zip(m, clip)),
                               "descomposición (8)", k, h, limite)
                        pagos += int(alto > 0)
                        dif = [masa*z-r*u for z, u in zip(m, g)]
                        izq = sum(abs(v)*c for v, c in zip(dif, clip))
                        aislado = sum(v*v for v, y in zip(dif, d) if y >= 2)
                        energia = sum(c*c for c in clip)
                        exigir(izq*izq <= aislado*energia, "Cauchy restringida", k, h)
                        exigir(energia <= limite*sum(u*v for u, v in zip(g, gh)),
                               "mayorante cruzado", n, k, h)
                        resto = sum(u*(v-w) for u, v, w in zip(g, gh, clip))
                        exigir(limite*resto <= sum(y*y for y in gh), "cola", k, h)
                        comparaciones += 1
                casos += 1
    exigir(bordes > 0 and pagos > 0, "casos de borde o saltos vacíos")
    return casos, comparaciones, bordes, pagos


def afines():
    """Comprueba los dos cambios de variable de §1.4 y la selección por signo."""
    primos = (5, 7, 11, 13)
    escala = prod(primos)
    masa = sum(escala//p for p in primos)
    capas = desplazamientos = mixtas = 0
    for n in (37, 71, 113):
        for j in range(10):
            # Se numeran de 0 a n-1 también los extremos en la igualdad de las capas.
            origen = {p: (i*j+j*j+3*i*i) % p for i, p in enumerate(primos)}
            x = {p: [int(i % p == origen[p]) for i in range(n)] for p in primos}
            d = [sum(v) for v in zip(*x.values())]
            g = [max(0, v-1) for v in d]
            mapas = {}
            for a, c in ((1, 1), (-1, 1), (2, 3), (-3, 2)):
                inverso = pow(c, -1, n)
                for b in (0, 1, n//2, n-1):
                    t = [(a*i+b)*inverso % n for i in range(n)]
                    exigir(len(set(t)) == n, "permutación", n, a, b, c)
                    mapas[a, b, c] = t
                    for p in primos:
                        residuos = set()
                        for i, y in enumerate(t):
                            if x[p][i]:
                                l = (c*y-a*i-b)//n
                                z = (a*origen[p]+b+l*n)*pow(c, -1, p) % p
                                exigir(y % p == z, "llegada por capas", n, p, a, b, c)
                                residuos.add(z)
                                capas += 1
                        exigir(len(residuos) <= 2+abs(a)+c, "número de clases", n, p)
                    diferencia = b*inverso % n
                    control = sum(d[i]*d[(i+diferencia) % n] for i in range(n))
                    calculo = sum(d[u]*d[v] for u, v in zip(mapas[a, 0, c], t))
                    exigir(calculo == control, "traslado relativo", n, a, b, c)
                    desplazamientos += 1
            for limite in (1, 2, 7):
                m = {k: [min(g[v], limite*g[i]) for i, v in enumerate(t)]
                     for k, t in mapas.items()}
                eco = {k: sum(g[i]*g[v] for i, v in enumerate(t)) for k, t in mapas.items()}
                grupos = defaultdict(list)
                total = 0
                for p in primos:
                    def firmado(k):
                        suma = sum(u*v for u, v in zip(x[p], m[k]))
                        return p*masa*suma-escala*eco[k]
                    k = max(mapas, key=lambda a: abs(firmado(a)))
                    delta = firmado(k)
                    grupos[1 if delta >= 0 else -1, k].append(p)
                    total += abs(delta)*(escala//p)
                reagrupado = variacion = 0
                for (signo, k), bloque in grupos.items():
                    r = sum(escala//p for p in bloque)
                    for i, v in enumerate(mapas[k]):
                        z = sum(x[p][i] for p in bloque)
                        valor = escala*(masa*z*m[k][i]-r*g[i]*g[v])
                        reagrupado += signo*valor
                        variacion += abs(valor)
                exigir(total == reagrupado <= variacion, "máximo por signos", n, j, limite)
                mixtas += int(len({signo for signo, k in grupos}) == 2)
    exigir(mixtas > 0, "faltan signos opuestos")
    return capas, desplazamientos, mixtas


def mascaras():
    """Dos cuentas exactas del Parseval de (10), antes de quitar la constante."""
    casos = diagonales = 0
    for p in (5, 7, 11):
        for c in range(p):
            for saltos in ((-12, -9, 0, 7, 8, 12), (-6, -1, 5, 6), (0, 1)):
                for r in (3, 5, 7, 11):
                    if p == r:
                        continue
                    f = [sum((c+p*(i+j)) % r == 1 for j in saltos) for i in range(r)]
                    pares = sum((j-k) % r == 0 for j in saltos for k in saltos)
                    exigir(sum(f) == len(saltos) and sum(x*x for x in f) == pares,
                           "Parseval de la máscara", p, r, c, saltos)
                    exigir(sum((r*x-len(saltos))**2 for x in f) ==
                           r*(r*pares-len(saltos)**2), "centrado", p, r, c)
                    casos += 1
                    diagonales += int(pares > len(saltos))
    exigir(diagonales > 0, "colisiones de máscaras sin probar")
    return casos, diagonales


def opciones():
    """Comprueba duplicados, combinaciones enteras y la cifra de (11c)."""
    x = Fraction(131, 867)
    inferior = 2*sum(x**i/i for i in range(1, 12, 2))
    superior = inferior+2*x**13/(13*(1-x**2))
    def margen(s, c):
        return ((1+c)*s)**2-1-(4*s-1)**2
    exigir(Fraction(3, 10) < inferior < superior < Fraction(1, 2), "banda")
    exigir(margen(inferior, Fraction(2361012, 10**6)) > 0 and
           margen(superior, Fraction(23610118, 10**7)) < 0, "redondeo de (11c)")
    primos = (5, 7, 11, 13, 17)
    escala = prod(primos)
    masa = sum(escala//p for p in primos)
    casos = repeticiones = imprescindibles = ventanas = 0
    for n in (31, 57, 123, 241):
        for j in range(21):
            a = {p: (i*j+j*j+3*i*i) % p for i, p in enumerate(primos)}
            d = [sum(i % p == a[p] for p in primos) for i in range(n)]
            g = [max(0, v-1) for v in d]
            u = [int(v > 0) for v in d]
            gg = sum(v*v for v in g)
            for h in (-3, -1, 1, 2, 3):
                def suma_cuatro(v):
                    return sum(sum(v[(i+k*h) % n] for k in range(4))**2 for i in range(n))
                solapamiento = sum(g[i]*g[(i+h) % n] for i in range(n))
                cota = suma_cuatro(g)
                exigir(cota >= 16*gg-40*(gg-solapamiento), "ventana inferior", n, j, h)
                exigir(n*cota+16*sum(u)**2 <= n*suma_cuatro(d), "ventana superior", n, j, h)
                ventanas += 1
            m = [0]*n
            bruto = pago = dobles = union_dobles = 0
            for p in primos:
                lista = []
                for h in range(-(p//2), p//2+1):
                    if h == 0:
                        continue
                    completo = sum(g[i] for i in range(n) if (i-a[p]-h) % p == 0)
                    recorte = sum(min(g[i], g[i+h]) for i in range(n)
                                  if i % p == a[p] and 0 <= i+h < n)
                    exigir(recorte <= completo, "clase de llegada", n, j, p, h)
                    if abs(h) <= 3 and 20*p*completo*escala >= 19*n*masa:
                        lista.append((completo, 1, h))
                    lista.append((recorte, 0, h))
                primeras = sorted(lista, reverse=True)[:3]
                vistos = set()
                for valor, entera, h in primeras:
                    bruto += valor
                    z = (a[p]+h) % p
                    if z in vistos:
                        exigir(not entera and (h in (-3, -2, -1, 1, 2, 3)),
                               "duplicado imposible", n, j, p)
                        pago += valor
                        # Selección alternativa, solo las parejas repetidas de las tres ofertas.
                        origen = next(r for r, tipo, k in primeras if k == h and tipo == 1)
                        dobles += origen+valor
                        union_dobles += sum(g[i] for i in range(z, n, p))
                        repeticiones += 1
                    else:
                        vistos.add(z)
                        for i in range(z, n, p):
                            m[i] += 1
            alpha = sum(v*w for v, w in zip(m, g))
            exigir(bruto <= alpha+pago, "presupuesto tras quitar duplicados", n, j)
            exigir(dobles == union_dobles+pago, "segunda selección", n, j)
            imprescindibles += int(dobles > union_dobles)
            incremento = [max(0, x+y-1)-z for x, y, z in zip(d, m, g)]
            exigir(sum(v*w for v, w in zip(incremento, g)) == alpha,
                   "producto con el exceso", n, j)
            exigir(sum(v*v+v for v in incremento) ==
                   sum(v*(v-1)+2*v*w for v, w in zip(m, u)), "segundo momento", n, j)
            exigir(sum((v*gg-alpha*w)**2 for v, w in zip(incremento, g)) >=
                   gg**2*sum(v for v, w in zip(incremento, g) if w == 0),
                   "desigualdad entera", n, j)
            casos += 1
    exigir(repeticiones and imprescindibles, "prueba degenerada de duplicados",
           repeticiones, imprescindibles)
    return casos, repeticiones, imprescindibles, ventanas


def consultas():
    """Reconstruye la identidad de intervalos de §3.5 tras omitir cada primo."""
    primos = (5, 7, 11, 13, 17)
    escala = prod(primos)
    masa = sum(escala//p for p in primos)
    casos = partidos = 0
    for omitido in primos:
        resto = tuple(p for p in primos if p != omitido)
        intervalos = [resto[a:b] for a in range(len(resto)) for b in range(a+1, len(resto)+1)]
        for x in range(151):
            d = sum(x % p == 0 for p in primos)
            g = max(0, d-1)
            alto = int(d >= 2)
            def datos(intervalo):
                s = sum(escala//p for p in intervalo)
                y = sum(x % p == 0 for p in intervalo)
                return s, y, alto*(masa*y-s*g)
            tabla = {i: datos(i) for i in intervalos}
            for i, j in product(intervalos, repeat=2):
                if not set(i).isdisjoint(j):
                    continue
                si, di, ri = tabla[i]
                sj, dj, rj = tabla[j]
                izq = sj*(masa*di*dj-si*(1+dj)*g)
                der = sj*ri*dj-si*(masa*alto*dj-rj)
                exigir(izq == der, "intervalos", omitido, x, i, j)
                casos += 1
                partidos += int(i[0] < omitido < i[-1] and alto)
    exigir(partidos > 0, "omisión de primo interior")
    return casos, partidos


def rango(filas, q):
    a = [list(f) for f in filas]
    r = 0
    for j in range(len(a[0])):
        k = next((i for i in range(r, len(a)) if a[i][j] % q), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        inv = pow(a[r][j], -1, q)
        a[r] = [(inv*x) % q for x in a[r]]
        for i in range(r+1, len(a)):
            b = a[i][j] % q
            if b:
                a[i] = [(y-b*x) % q for x, y in zip(a[r], a[i])]
        r += 1
    return r


def phi(x, y):
    return sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(0, len(x)-1, 2))


def psi(x, y, mutar=False):
    return 0 if mutar else x[-1]*y[0]-x[0]*y[-1]


def lineal(q, mutar):
    """Dimensiones de las direcciones completas en el espacio de veinte cifras."""
    base = [tuple(int(i == j) for j in range(7)) for i in range(7)]
    cero = (0,)*7
    dominio = [(b, cero, cero) for b in base[2:6]]
    dominio += [(cero, b, cero) for b in base]+[(cero, cero, b) for b in base]
    columnas = []
    for a, b, c in dominio:
        col = []
        for u, v, w in dominio:
            col += [phi(a, w)+psi(b, w, mutar)+phi(u, c)+psi(v, c, mutar),
                    phi(b, w)+phi(v, c)]
        columnas.append(col)
    r = rango(columnas, q)
    exigir(r == len(dominio), "rango de la restricción de traslaciones (15)", q, r,
           "esperado", len(dominio))
    familias = {}
    for t in range(1, q):
        inv = pow(t, -1, q)
        b = tuple((i+t*t+3*t*i) % q for i in range(7))
        vt = tuple((base[6][i]+inv*base[1][i]) % q for i in range(7))
        def forma(z, w):
            return (phi(z, w)+inv*psi(z, w, mutar)) % q
        exigir(all(forma(vt, w) == 0 for w in base), "radical", q, t)
        exigir(rango([[forma(z, w) for w in base] for z in base], q) == 6,
               "dimensión del radical", q, t)
        lam = paso(q, t)[1][1] % q
        mu = paso_doble(q, t, b[0])[1][2] % q
        cambio = -t*lam*pow(mu, -1, q) % q
        filas = [[u[i]+t*v[i]+t*t*w[i]-cambio*(w[1]+w[2])*vt[i]
                  for u, v, w in dominio]+[0, 0] for i in range(7)]
        filas.append([-forma(b, w) for u, v, w in dominio]+[1, t])
        exigir(rango(filas, q) == 8, "rango de fila", q, t)
        familias[t] = filas
    dobles = triples = 0
    for t, u in combinations(familias, 2):
        par = familias[t]+familias[u]
        exigir(rango(par, q) == 16, "rango de pareja", q, t, u)
        en_h = [[row[i] for i in (5, 10, 12, 19)] for row in par]
        exigir(rango(en_h, q) >= 3, "rango en H", q, t, u)
        for v in familias:
            if v > u:
                exigir(rango(par+familias[v], q) == 20, "terna", q, t, u, v)
                triples += 1
        dobles += 1
    return dobles, triples


def paso(q, t):
    """Múltiplo de (t^{-1},1) con signo y dos cifras pequeñas."""
    opciones = []
    for s in range(1, q):
        d = tuple((z+q//2) % q-q//2 for z in (s*pow(t, -1, q), s))
        h = d[0]+q*d[1]
        if h > 0:
            opciones.append((max(map(abs, d)), h, d))
    radio, h, d = min(opciones)
    exigir(radio <= (q-1)//isqrt(q)+1 and (t*d[0]-d[1]) % q == 0,
           "representantes", q, t, d)
    return h, d


def paso_doble(q, t, c):
    opciones = []
    for mu in range(1, q):
        d = tuple((z+q//2) % q-q//2
                  for z in (-mu*t, 0, mu, mu*c*pow(t, -1, q)))
        h = sum(k*q**i for i, k in enumerate(d))
        if h > 0:
            opciones.append((max(map(abs, d)), h, d))
    radio, h, d = min(opciones)
    exigir((t*d[2]+d[0]) % q == 0 and (t*d[3]-c*d[2]) % q == 0,
           "subgrupo", q, t, c, radio)
    return h, d


def traslados():
    """Verifica las dos imágenes y la diferencia de los excesos en el modelo completo."""
    casos = distintos = 0
    for q in (3, 5, 7, 11, 17):
        for t in range(1, q):
            inv = pow(t, -1, q)
            radical = (0, inv, 0, 0, 0, 0, 1)
            lam = paso(q, t)[1][1] % q
            for c in range(q):
                mu = paso_doble(q, t, c)[1][2] % q
                r = -t*lam*pow(mu, -1, q) % q
                for m in range(2*q):
                    u = (0, 0, m % q, t, c, (t*c) % q, 0)
                    w = tuple((m+m*i+t*i*i+3*c*i) % q for i in range(7))
                    v = ((c*inv-t*w[0]) % q, m % q, t, c, m % q, c, t)
                    y = (phi(u, w)+psi(v, w)) % q
                    z = phi(v, w) % q
                    def etiqueta(vv, ww, zz):
                        b = tuple((ui+t*vi+t*t*wi-r*(ww[1]+ww[2])*ri) % q
                                  for ui, vi, wi, ri in zip(u, vv, ww, radical))
                        exigir(b[0] == c and (y+t*zz-phi(b, ww)-inv*psi(b, ww)) % q == 0,
                               "segunda ecuación", q, t, c, m, b)
                        return b
                    b = etiqueta(v, w, z)
                    for j in (1, 2):
                        v_a = tuple((vi+j*lam*ri) % q for vi, ri in zip(v, radical))
                        v_b, w_b = list(v), list(w)
                        v_b[1] = (v_b[1]-j*t*mu) % q
                        w_b[1] = (w_b[1]+j*mu) % q
                        z_b = (z+j*mu*c*inv) % q
                        b_a = etiqueta(v_a, w, z)
                        b_b = etiqueta(v_b, w_b, z_b)
                        esperado = tuple((bi+j*t*lam*ri) % q for bi, ri in zip(b, radical))
                        exigir(b_a == b_b == esperado and b_a != b, "destino común", q, t, c)
                        eco_a = ((phi(v_a, w)-z) % q == 0 and
                                 (phi(u, w)+psi(v_a, w)-y) % q == 0)
                        eco_b = ((phi(v_b, w_b)-z_b) % q == 0 and
                                 (phi(u, w_b)+psi(v_b, w_b)-y) % q == 0)
                        exigir(eco_b and eco_a == (w[0] == 0), "ecos contrapuestos", q, t, c)
                        casos += 1
                        distintos += int(not eco_a)
    return casos, distintos


def cifras():
    total = casos = 0
    for q in (17, 29, 43, 61, 97):
        usados = set()
        for t in range(1, q):
            h, (a, b) = paso(q, t)
            for c in range(q):
                k, d = paso_doble(q, t, c)
                exigir(k not in usados and 2*k not in usados, "duplicado en subgrupo", q, t, c)
                usados.update((k, 2*k))
            for j in (1, 2):
                exigir(j*h not in usados, "saltos distintos", q, t, j, h)
                usados.add(j*h)
                sin = 0
                for v0, v1 in product(range(q), repeat=2):
                    w0, w1 = v0+j*a, v1+j*b
                    if 0 <= w0 < q and 0 <= w1 < q:
                        exigir(w0+q*w1 == v0+q*v1+j*h, "suma corta", q, t)
                        sin += 1
                exigir(sin == (q-abs(j*a))*(q-abs(j*b)), "tiras", q, t)
                casos += 1
                total += q*q-sin
    return casos, total


def miniatura(q):
    """En dimensión ocho, V,W de tres componentes y U=0. Cada pareja cuesta uno."""
    particiones = (q-1)*q*q
    tam = q**4
    n = q**8
    vectores = tuple(product(range(q), repeat=3))
    def indice(v, w, y, z):
        return v[1]+q*(v[2]+q*(v[0]+q*(w[0]+q*(w[1]+q*(w[2]+q*(y+q*z))))))
    nucleo = {indice(v, w, psi(v, w) % q, phi(v, w) % q)
              for v in vectores for w in vectores}
    exigir(len(nucleo) == q**6, "tamaño del núcleo", q)
    opciones = {}
    por_sitio = defaultdict(list)
    saltos = {t: paso(q, t) for t in range(1, q)}
    ecos = 0
    for t in range(1, q):
        inv = pow(t, -1, q)
        h, (a, c) = saltos[t]
        for u, v0 in product(range(q), repeat=2):
            fila = (t, u, v0)
            for j in range(3):
                etiqueta = (fila, j)
                b = (u, (v0+j*t*a) % q, (j*t*c) % q)
                puntos = set()
                for w in vectores:
                    v = tuple((inv*bi-t*wi) % q for bi, wi in zip(b, w))
                    for z in range(q):
                        y = (phi(b, w)+inv*psi(b, w)-t*z) % q
                        x = indice(v, w, y, z)
                        exigir((x in nucleo) == (z == phi(v, w) % q),
                               "sustitución", q, t, b, x)
                        puntos.add(x)
                        por_sitio[x].append(etiqueta)
                opciones[etiqueta] = puntos
                exigir(len(puntos) == tam and len(puntos & nucleo) == q**3,
                       "clase y núcleo", q, t, b)
                if j:
                    eco = 0
                    for x in opciones[fila, 0]:
                        v2, v3 = x % q, x//q % q
                        if 0 <= v2+j*a < q and 0 <= v3+j*c < q:
                            exigir(x+j*h in puntos, "alternativa", q, fila, j, x)
                        if x in nucleo:
                            dx = ((v2+j*a) % q-v2)+q*((v3+j*c) % q-v3)
                            eco += int(x+dx in nucleo)
                    exigir(eco == q**2, "eco de núcleo", q, fila, j, eco)
                    ecos += 1
    exigir(all(len(l) == 1 or x in nucleo for x, l in por_sitio.items()),
           "fuera del núcleo", q)
    if q == 3:
        # Cuenta directa de todas las diferencias vectoriales entre sitios del núcleo.
        dig = [tuple(x//q**k % q for k in range(8)) for x in nucleo]
        hist = Counter(tuple((v-u) % q for u, v in zip(a, b)) for a in dig for b in dig)
        exigir(hist.pop((0,)*8) == q**6 and max(hist.values()) <= q**5,
               "intersección con el núcleo", q)
    etiquetas = sorted(opciones)
    cruces = Counter()
    for x, etiquetas_x in por_sitio.items():
        if len(etiquetas_x) > 1:
            cruces.update(combinations(sorted(etiquetas_x), 2))
    for e, f in combinations(etiquetas, 2):
        exigir(cruces[e, f] == int(e[0][0] != f[0][0]), "antes de reparar", e, f)
    if q == 3:
        return len(opciones), ecos, len(cruces), 0
    evitar = set(nucleo)
    for h, _ in saltos.values():
        for j in (-2, -1, 1, 2):
            evitar.update(x+j*h for x in nucleo if 0 <= x+j*h < n)
    reservas = (x for x in range(n) if x not in evitar and x not in por_sitio)
    borrados = 3*(q*q-1)
    for e in etiquetas:
        h = saltos[e[0][0]][0]
        libres = [x for x in sorted(opciones[e]) if x not in nucleo and
                  (e[1] or (x+h not in nucleo and x+2*h not in nucleo))]
        exigir(len(libres) >= borrados, "borrados", q, e)
        for x in libres[:borrados]:
            opciones[e].remove(x)
            del por_sitio[x]
    anadidos = 0
    for e, f in combinations(etiquetas, 2):
        if e[0] != f[0] and e[0][0] == f[0][0]:
            x = next(reservas, None)
            exigir(x is not None, "reservas agotadas", q, e, f)
            opciones[e].add(x)
            opciones[f].add(x)
            por_sitio[x] = [e, f]
            anadidos += 1
    exigir(anadidos == 9*(q-1)*q*q*(q*q-1)//2, "cuota de reparaciones", q)
    exigir(all(len(opciones[e]) == tam for e in etiquetas), "cuotas individuales", q)
    despues = Counter()
    grados = Counter()
    for x, etiquetas_x in por_sitio.items():
        grados[sum(j == 0 for f, j in etiquetas_x)] += 1
        if len(etiquetas_x) > 1:
            despues.update(combinations(sorted(etiquetas_x), 2))
    for e, f in combinations(etiquetas, 2):
        exigir(despues[e, f] == int(e[0] != f[0]), "reparación", q, e, f)
    exigir(sum(d*c for d, c in grados.items()) == particiones*tam,
           "masa global", q)
    return len(opciones), ecos, len(cruces), anadidos


def orientaciones():
    # Miniatura de (18), con H de dimensión dos y cociente de dimensión dos.
    q = 3
    puntos = list(product(range(q), repeat=4))
    fuera = [x for x in puntos if x[2:] != (0, 0)]
    tipos = Counter()
    for k in puntos[1:]:
        veces = sum(sum(a*b for a, b in zip(k, x)) % q == 0 for x in fuera)
        prob = Fraction(veces, len(fuera))
        exacta = Fraction(1, q) if k[:2] != (0, 0) else Fraction(q-1, q*q-1)
        exigir(prob == exacta, "carácter que anula la imagen", k, prob)
        tipos[str(prob)] += 1
    return dict(sorted(tipos.items()))


def principal():
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos", sys.argv[1:])
    mutar = sys.argv[1:] == ["--self-test"]
    rangos = [lineal(q, mutar) for q in (3, 5, 7)]
    print("CONTROL_OK enteros", enteros(), "afines", afines(), "máscaras", mascaras(),
          "opciones", opciones(),
          "consultas", consultas(), "rangos", rangos,
          "traslados", traslados(), "cifras", cifras(), "modelos", [miniatura(q) for q in (3, 5)],
          "orientaciones", orientaciones())


if __name__ == "__main__":
    principal()
