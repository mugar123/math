"""B-237. Revisión por enumeración de sucesos y determinantes enteros."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations, permutations, product
from math import comb, isqrt, lcm
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(hasta):
    vivos = bytearray([1]) * (hasta+1)
    for p in range(2, isqrt(hasta)+1):
        if vivos[p]:
            for i in range(p*p, hasta+1, p):
                vivos[i] = 0
    return [p for p in range(2, hasta+1) if vivos[p]]


def banda(n):
    return [p for p in primos(isqrt(n)) if n**3 < p**8 and p**16 <= n**7]


def perfil(n, centros, umbral, malla):
    """Reconstruye el grado antes de asignar las etiquetas del recorte."""
    ps = banda(n)
    exigir(len(centros) == len(ps), "banda", n, ps)
    d = bytearray(n+1)
    for p, c in zip(ps, centros):
        for x in range(1+(c-1) % p, n+1, p):
            d[x] += 1
    w = F(sum(d) - n + d[1:].count(0), n)
    sitios = [x for x in range(1, n+1) if d[x] >= umbral]
    grados = [d[x] for x in sitios]
    tablas = {}
    escala = n**7999
    for p, c in zip(ps, centros):
        k, giro = malla.get(p, (1, 0))
        exigir(1 <= k <= p and (k*p*p)**8000 <= escala, "presupuesto", p)
        if p in malla:
            exigir(escala < ((k+1)*p*p)**8000, "redondeo", p)
        bordes = [giro + j*p//k for j in range(k+1)]
        for a, b in zip(bordes, bordes[1:]):
            inc = [int(x % p == c % p and ((x-1)//p-a) % p < b-a)
                   for x in sitios]
            tablas[p, a, b-a] = inc
    exigir([sum(col) for col in zip(*tablas.values())] == grados, "malla", sitios)
    return sitios, grados, tablas, w


def leyes(sitios, d, filas):
    """Gram con denominador común, una columna por llegada."""
    z = sum(v*v for v in d)
    s = {i: sum(v*f for v, f in zip(d, fila)) for i, fila in filas.items()}
    usados = [i for i in s if s[i]]
    factor = lcm(z, *(s[i] for i in usados))
    u = [v*v for v in d]
    t = range(len(d))
    conjunta = [[d[x]*d[y]*sum(factor//s[i] for i in usados
                                if filas[i][x] and filas[i][y]) for x in t] for y in t]
    exigir([sum(col) for col in conjunta] == [factor*v for v in u],
           "marginal", sitios)
    dif = [[conjunta[y][x]-u[x]*u[y]*(factor//z) for x in t] for y in t]
    # Para H pequeño, toda unión sobre I se comprime en una máscara sobre H.
    mascaras = range(1 << len(d))
    grupos = [(a & ~(a << 1)).bit_count() for a in mascaras]
    conjuntos = [[x for x in t if a >> x & 1] for a in mascaras]
    masa = [sum(u[x] for x in xs) for xs in conjuntos]
    flujo = []
    error = []
    for a, xs in enumerate(conjuntos):
        f = sum(conjunta[y][x] for x in xs for y in t if not a >> y & 1)
        var = 0
        for i in usados:
            total = sum(d[x]*filas[i][x] for x in xs)
            var += (z*total - masa[a]*s[i])**2 * (factor//s[i])
        exigir(z*z*(masa[a]*(z-masa[a])*(factor//z)-f) == var,
               "flujo y varianza", sitios, a)
        flujo.append(F(f, factor*z))
        error.append([abs(sum(col[x] for x in xs)) for col in dif])
    maximos = {}
    for b in (1, 2, len(d)):
        adm = [e for e, r in zip(error, grupos) if r <= b]
        maximos[b] = (F(sum(max(col) for col in zip(*adm)), factor*z),
                      F(max(map(sum, adm)), factor*z))
    tv = F(sum(sum(map(abs, col)) for col in dif), 2*factor*z)
    exigir(maximos[1][0] <= maximos[2][0] <= maximos[len(d)][0] == tv,
           "orden de las ventajas", sitios)
    return z, s, factor, conjunta, masa, flujo, maximos


def cubrir(sitios, pesos, b, radio):
    """Un óptimo que cubre el primer sitio puede empezar exactamente en él."""
    m = len(sitios)
    sig = [bisect_right(sitios, x+2*radio) for x in sitios]
    pref = list(accumulate(pesos, initial=0))
    previo = [0]*(m+1)
    for _ in range(b):
        actual = [0]*(m+1)
        for i in reversed(range(m)):
            j = sig[i]
            actual[i] = max(actual[i+1], pref[j]-pref[i]+previo[j])
        previo = actual
    return previo[0]


def ventanas(n, sitios, d, filas, datos, radio):
    """Máximo exacto de (26) y comparación con el valor marginal."""
    z, s, factor, conjunta, masa, _, maximos = datos
    t = range(len(sitios))
    exigir(2**8 <= n < 3**8, "rango de B", n)
    b = 2
    # Los dos centros pueden coincidir. La ventana vacía también interviene.
    cambios = {x+h for x in sitios for h in (-radio, radio+1)}
    mascaras = {0: ()}
    for c in sorted(cambios):
        a = sum(1 << j for j in t if abs(sitios[j]-c) <= radio)
        if a:
            mascaras[a] = (c,)
    for i, j in combinations(list(mascaras), 2):
        mascaras.setdefault(i | j, mascaras[i]+mascaras[j])
    optimo = separado = diagonal = 0
    for y in t:
        acierto, a = max((sum(conjunta[y][x] for x in t if m >> x & 1), m)
                         for m in mascaras)
        exigir(acierto == cubrir(sitios, conjunta[y], b, radio),
               "programación de ventanas", y, radio)
        optimo += acierto
        centros = [c-sitios[y] for c in mascaras[a]]
        for i, fila in filas.items():
            if fila[y]:
                for x in t:
                    if fila[x] and any(abs(sitios[x]-sitios[y]-r) <= radio for r in centros):
                        peso = d[x]*d[y]*(factor//s[i])
                        separado += peso
                        diagonal += peso*(x == y)
    marginal = F(max(masa[m] for m in mascaras), z)
    exigir(marginal*z == cubrir(sitios, [h*h for h in d], b, radio),
           "máximo marginal", radio)
    mejor = F(optimo, z*factor)
    partes = (n+2*radio)//(2*radio+1)
    exigir(optimo == separado and 0 < diagonal <= optimo and
           min(1, F(b, partes)) <= marginal <= mejor <= marginal+maximos[b][0],
           "ventanas y retornos", n, radio, marginal, mejor, diagonal)
    return marginal, mejor


def tiras(n, x, d, filas, datos):
    """Saltos reales. Se comprueba el levantamiento además de la unión."""
    z, _, factor, conjunta, _, _, _ = datos
    casos = cruces = 0
    for limite, sub in product((1, 2, 3), ([], banda(n)[:2], banda(n))):
        acierto = obligado = 0
        for y, llegada in enumerate(x):
            tiras_y = []
            if d[y] <= limite:
                tiras_y = [i for i in filas if i[0] in sub and filas[i][y]]
            obligado += d[y]*len(tiras_y)
            for j, salida in enumerate(x):
                dentro = False
                for p, a, ancho in tiras_y:
                    resto = (salida-llegada) % (p*p)
                    toca = min(resto, p*p-resto) <= p*(ancho-1)
                    dentro |= toca
                    if filas[p, a, ancho][j]:
                        u, v = (salida-1)//p, (llegada-1)//p
                        r = (u-a) % p - (v-a) % p
                        exigir(toca and abs(r) < ancho and
                               (salida-llegada-p*r) % (p*p) == 0,
                               "tira", p, a, j, y)
                        cruces += abs(u % p - v % p) >= ancho
                acierto += dentro*conjunta[y][j]
        exigir(obligado*factor <= acierto <= z*factor, "detector", sub, limite)
        casos += 1
    return casos, cruces


def recorte(n, sitios, d, filas, datos):
    """Piezas con masa nula, etiquetas pequeñas, retirada y norma de (16)."""
    z, s, _, conjunta, _, _, _ = datos
    ref = sum(F(1, p) for p in banda(n))
    mu = [F(v*v, z) for v in d]
    t = range(len(d))
    recortes = clips = malos = vacios = 0
    for bordes in [(0, 1, n//3, n), (0, n//2, n), (0, n//4, n//2, 3*n//4, n)]:
        k = len(bordes)-1
        piezas = [[x for x in t if a < sitios[x] <= b]
                  for a, b in zip(bordes, bordes[1:])]
        longitud = [F(b-a, n) for a, b in zip(bordes, bordes[1:])]
        pesos = [l+F(1, k) for l in longitud]
        for tope, c in product(banda(n), (F(1, 6), F(1, 2), F(1))):
            escala = F(tope**2, n)
            v = {}
            coste = 0
            for i, fila in filas.items():
                p, _, ancho = i
                m = F(s[i], z)
                alfa = F(ancho, p*p)/ref
                if p > tope or 2*m < alfa:
                    malos += int(p <= tope and 0 < 2*m < alfa)
                    vacios += int(m == 0)
                    coste += m
                    v[i] = [F(0)]*k
                    continue
                v[i] = []
                for pieza, l in zip(piezas, longitud):
                    joint = F(sum(d[x]*fila[x] for x in pieza), z)
                    coste += max(0, joint-c*alfa*(l+F(p*p, n)))
                    vi = min(joint/m, 2*c*(l+escala))
                    clips += int(vi < joint/m)
                    v[i].append(vi)
                exigir(sum(w*w/h for w, h in zip(v[i], pesos)) <= 2*c*(1+k*escala),
                       "norma del vector", i, tope, c)
            media = [sum(F(s[i], z)*vi[j] for i, vi in v.items()) for j in range(k)]
            r = 1-sum(media)
            var = tv = inicial = 0
            for y in t:
                for j, pieza in enumerate(piezas):
                    antes = F(sum(conjunta[y][x] for x in pieza), sum(conjunta[y]))
                    ahora = sum(vi[j] for i, vi in v.items() if filas[i][y])/d[y]
                    exigir(ahora <= antes, "positividad del resto", y, j)
                    inicial += mu[y]*abs(antes-sum(mu[x] for x in pieza))/2
                    tv += mu[y]*abs(ahora-media[j])/2
                    var += mu[y]*(ahora-media[j])**2/pesos[j]
            exigir(0 <= r <= coste and inicial <= tv+r and 2*tv*tv <= var,
                   "recorte", bordes, tope, c, r)
            recortes += 1
    return recortes, clips, malos, vacios


def probar_leyes(mutar):
    n = 2**20
    centros = [1]*12+[1+191**2]*13+[1+193**2]*15
    malla = {}
    escala = n**7999
    for p in banda(n):
        k = n//(p*p)
        while (k*p*p)**8000 > escala:
            k -= 1
        malla[p] = k, 0
    x, d, filas, w = perfil(n, centros, 12, malla)
    # Los dos saltos compartidos tienen resto cero con cualquier partición.
    z, _, _, _, masas, flujos, _ = leyes(x, d, filas)
    p = F(masas[2], z)
    exigir(x == sorted(set(centros)) and d == [12, 14, 16] and z == 596
           and w == F(591, 65536) and 24*w > F(1, 36)
           and p == F(49, 149) and flujos[2] == F(21, 1937)
           and flujos[2]/p == F(3, 91), "tres centros", x, d, w, p, flujos[2])
    n = 2600
    resumen = []
    totales = Counter()
    for c in (1, 1300, 2600):
        for malla in ({}, {23: (4, 2), 29: (3, 4), 31: (2, 7)}):
            x, d, filas, w = perfil(n, [c]*3, 2, malla)
            datos = leyes(x, d, filas)
            adaptada, comun = datos[-1][1]
            exigir(adaptada >= comun, "orden de supremos", c)
            if adaptada > comun:
                totales["separaciones"] += 1
            # Por otra vía, el óptimo en un intervalo es la oscilación de prefijos.
            z, _, factor, conjunta, _, _, _ = datos
            oscilacion = 0
            for y, columna in enumerate(conjunta):
                inc = [v-(factor//z)*d[y]**2*h**2 for v, h in zip(columna, d)]
                prefijos = list(accumulate(inc, initial=0))
                oscilacion += max(prefijos)-min(prefijos)
            propuesta = comun if mutar else adaptada
            exigir(propuesta == F(oscilacion, z*factor),
                   "intervalo elegido antes de Y", propuesta, F(oscilacion, z*factor))
            casos, cruces = tiras(n, x, d, filas, datos)
            totales["tiras"] += casos
            totales["ciclicos"] += cruces
            for radio in (0, 61, 260):
                marginal, acierto = ventanas(n, x, d, filas, datos, radio)
                totales["ventajas"] += int(marginal < acierto)
            cuenta = recorte(n, x, d, filas, datos)
            totales.update(dict(zip(("costes", "clips", "malos", "vacios"), cuenta)))
            resumen.append((str(adaptada), str(comun)))
    exigir(all(totales[k] for k in ("separaciones", "ventajas", "clips",
                                    "malos", "vacios", "ciclicos")),
           "faltan ejemplos", totales, resumen)
    claves = ("separaciones", "tiras", "ciclicos", "ventajas", "costes",
              "clips", "malos", "vacios")
    return tuple(totales[k] for k in claves), resumen[3]


def variantes():
    """Todas las clases en n=370 y todos los recortes de un centro en n=2600."""
    for a, b in product(range(1, 12), range(1, 14)):
        for malla in ({}, {11: (3, a), 13: (2, b)}):
            x, d, filas, _ = perfil(370, (a, b), 2, malla)
            yield 370, x, d, filas, (0, 1, 71, 72, 142, 143, 184, 370)
    for malla in ({}, {23: (4, 2), 29: (3, 4), 31: (2, 7)}):
        x, d, filas, _ = perfil(2600, [1300]*3, 2, malla)
        for mascara in range(1, 1 << len(x)):
            def tomar(valores):
                return [v for i, v in enumerate(valores) if mascara >> i & 1]

            sub = {i: tomar(fila) for i, fila in filas.items()}
            yield 2600, tomar(x), tomar(d), sub, (0, 22, 23, 61, 260, 2600)


def bordes():
    perfiles = entradas = ensayos = nulas = unicos = 0
    for n, x, d, filas, radios in variantes():
        datos = leyes(x, d, filas)
        z, s, factor, conjunta, _, flujos, maximos = datos
        nulas += sum(not m for m in s.values())
        perfiles += 1
        for y, t in product(range(len(x)), repeat=2):
            directo = sum(F(d[t]**2, z)*F(1, d[t])*F(d[y], sum(h*i for h, i in zip(d, f)))
                          for f in filas.values() if f[y] and f[t])
            exigir(directo == F(conjunta[y][t], factor*z), "paso por etiqueta", n, y, t)
            entradas += 1
        for radio in radios:
            m, acierto = ventanas(n, x, d, filas, datos, radio)
            exigir(radio < n or m == acierto == 1, "ventana completa", n, radio)
            ensayos += 1
        if len(x) == 1:
            exigir(not any(flujos) and maximos[1] == (0, 0), "un solo átomo", x)
            unicos += 1
    exigir(nulas and unicos, "faltan degeneraciones", nulas, unicos)
    return perfiles, entradas, ensayos, nulas, unicos


def det(m):
    """Eliminación de Bareiss con pivote por filas y divisiones exactas."""
    a = [list(fila) for fila in m]
    signo = anterior = 1
    for j in range(len(a)-1):
        for i in range(j, len(a)):
            if a[i][j]:
                break
        else:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            signo *= -1
        for i in range(j+1, len(a)):
            for h in range(j+1, len(a)):
                num = a[j][j]*a[i][h]-a[i][j]*a[j][h]
                a[i][h], r = divmod(num, anterior)
                exigir(r == 0, "división del determinante", i, j, h)
        anterior = a[j][j]
    return signo*a[-1][-1]


def orden(delta, r):
    exigir(delta != 0, "rango insuficiente", r)
    k = 0
    while delta % r == 0:
        k += 1
        delta //= r
    return k


def niveles(v, ancho):
    return sum(i//ancho for i in range(v))


def parejas():
    """Grado dos en el plano con puntos reales (pq, z_pq) de un bloque."""
    n, q = 16384, 31
    ps = [p for p in primos(2*q) if p > q]
    s = len(ps)
    r, a, b = ps[0], ps[1:4], ps[4:]
    exigir(q**3 > n and 4*q*q <= n and len(a) == len(b) == 3, "bloque", ps)
    parciales = completos = podados = 0
    for h in (0, 1, 7, 23):
        marcas = {e: {} for e in combinations(ps, 2)}
        matriz = {}
        cola = factorial = 0
        for y in range(1, n+1):
            activos = [p for p in ps if (y-1-(r*h if p in b else 0)) % p == 0]
            d = len(activos)
            if d*d > 4*s:
                cola += d*d
                podados += 1
                continue
            factorial += d*(d-1)*(d-2)
            for e in combinations(activos, 2):
                x = e[0]*e[1]
                t, resto = divmod(y-1, x)
                z = resto+1
                matriz[e] = [1, x, z, x*x, x*z, z*z]
                for p in activos:
                    if p in e:
                        continue
                    exigir(p not in marcas[e] and t < (n+q*q-1)//(q*q),
                           "unicidad de la marca", e, p, y)
                    marcas[e][p] = t
        exigir(cola <= 2*s*s and factorial == 2*sum(map(len, marcas.values())),
               "segundo momento y tercer factorial", h, cola, factorial)
        if not h:
            exigir(cola == s*s and factorial == 0, "centro podado", cola)
            continue
        ricas = list(combinations(a, 2))+list(combinations(b, 2))
        exigir(all(marcas[e].get(r) == 0 for e in ricas), "pendiente común", h)
        for grupo in combinations(ricas, 5):
            for cols in combinations(range(6), 5):
                menor = det([[matriz[e][i] for i in cols] for e in grupo])
                exigir(menor % (r**niveles(5, 3)) == 0, "menor del grupo", h, cols)
                parciales += bool(menor)
            for extra in product(a, b):
                elegidas = grupo+(extra,)
                delta = det([matriz[e] for e in elegidas])
                for p in ps:
                    por_t = Counter(marcas[e][p] for e in elegidas if p in marcas[e])
                    cota = sum(niveles(v, 3) for v in por_t.values())
                    exigir(orden(delta, p) >= cota, "determinante plano", h, p, cota)
                completos += 1
    exigir(parciales and completos and podados, "bloques sin contraste")
    return completos, parciales, podados


def conicas():
    """Hipérbolas enteras. La recta puede ser factor tras reducir módulo r."""
    r = 13
    fallos = []
    for grado in range(2, 6):
        j = 2*grado+1
        cota = niveles(j, 2)
        for mala in (False, True):
            if mala:
                indices = list(range(1, j+1))
                m = lcm(*indices)*(r+1)**3
                puntos = [(m//i, 1+r*i) for i in indices]
                constante, t, a = r*m, 0, 1
            else:
                indices = [1+i % 2 + r*(i//2) for i in range(j)]
                m = lcm(*indices)
                m *= (2*pow(m, -1, r)) % r
                puntos = [(m//i, 1+i) for i in indices]
                constante, t, a = m, 1, 4
            exigir(all(x*(y-1) == constante and x % r and (y+t*x-a) % r == 0
                       for x, y in puntos), "incidencia sobre cónica", grado, mala)
            # Sustitución Y=a-tX en X(Y-1)-constante.
            factor = not any(z % r for z in (-t, a-1, -constante))
            exigir(factor == mala, "factor modular", grado, constante)
            delta = det([[1]+[x**i for i in range(1, grado+1)]
                         +[y**i for i in range(1, grado+1)] for x, y in puntos])
            v = orden(delta, r)
            esperado = comb(grado+1, 2) if mala else grado**2
            exigir(v == esperado and (v < cota) == mala, "niveles en cónica", grado, v)
            if 4*v < j*j-4*j:
                fallos.append((grado, v))
    exigir(fallos, "la poda de rectas no se ha puesto a prueba")
    return tuple(fallos)


def frecuencias():
    """Dos órdenes distintos de suma en (12), con exponentes en Z/(a p²)."""
    total = distintos = estrictos = diagonales = 0
    for p in (7, 11, 13):
        for a, b, h in product(range(1, p), range(3), (-3, -1, 1, 3)):
            modulo = a*p*p
            original, reducido, sin_signo = Counter(), Counter(), Counter()
            for q in range(b*p, (b+1)*p):
                centro = h*q//p
                for m in range(centro-2, centro+3):
                    fase = a*a*(h*q*q-m*p*q)
                    original[fase % modulo] += 3-abs(m-centro)
            for z in range(-(p//2), p//2+1):
                r0 = (-pow(p, -1, a)*z) % a
                r = a if z < 0 and not r0 else r0
                t, sobra = divmod(r*p+z, a)
                exigir(not sobra and 0 <= t < p, "representante de signo", p, z, a)
                for j in range(-2, 3):
                    fase = h*r*r*p*p+h*z*(a*b+r)*p+a*z*((h*t) % p)-j*a*p*z
                    reducido[fase % modulo] += 3-abs(j)
                    sin_signo[(fase+h*z*(r0-r)*p) % modulo] += 3-abs(j)
            exigir(original == reducido, "expansión por residuos", p, a, b, h)
            distintos += sin_signo != original
            total += 1
        for d, h, y in product(range(1, p//2+1), (-3, -1, 1, 3),
                               (F(0), F(1, p), F(2, p), F(1, 2))):
            limite = p-1
            reales = set()
            for a in range(1, limite):
                v = (2*d*h*pow(p, -1, a)**2) % a
                if min(v, a-v) <= a*y:
                    reales.add(a)
            candidatos = set()
            radio = limite*y//1
            for j in range(-radio, radio+1):
                entero = 2*d*h-p*p*j
                exigir(entero != 0, "divisor nulo", p, d, h, j)
                candidatos.update(a for a in range(1, limite) if entero % a == 0)
            exigir(reales <= candidatos, "denominadores perdidos", p, d, h, y)
            estrictos += reales != candidatos
            diagonales += y == 0 and bool(reales)
    exigir(distintos and estrictos and diagonales, "frecuencias sin casos límite")
    return total, distintos, estrictos, diagonales


def permutar():
    """Cuatro sitios en seis posiciones. En una fila se elige qué índice aislar."""
    comunes = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (1, 4, 5)]
    h, k, n = len(comunes), 3, 6
    base = lcm(*range(1, h+1))
    escala = 3*base
    costes = []
    movimientos = 0
    for aislado in (0, 1):
        ids = [{(i, i == 0 and x == aislado) for i in fila}
               for x, fila in enumerate(comunes)]
        cuenta = Counter(i for fila in ids for i in fila)
        matriz = [[sum(base//cuenta[i] for i in a & b) for a in ids] for b in ids]
        diagonal = sum(matriz[i][i] for i in range(h))
        resto = sum(v*v for i, fila in enumerate(matriz) for j, v in enumerate(fila)
                    if i != j)
        exigir(all(sum(fila) == escala for fila in matriz) and
               diagonal == base*len(cuenta) and resto <= 2*base**2*len(cuenta),
               "estimación de masas de (23)", aislado)
        coste = {}
        for pi in permutations(range(n), h):
            coste[pi] = sum(abs(sum(v for v, j in zip(fila, pi) if j//2 == b)
                                - escala//k) for fila in matriz for b in range(k))
        for pi, valor in coste.items():
            for a, b in combinations(range(n), 2):
                otra = tuple(b if i == a else a if i == b else i for i in pi)
                exigir(abs(valor-coste[otra]) <= 4*escala, "transposición", a, b, pi)
                movimientos += 1
        media = F(sum(coste.values()), len(coste))
        exigir(max(0, media-2*diagonal)**2 <= k*h*resto, "media permutada", media)
        costes.append(coste)
    fijos = max(sum(c.values()) for c in costes)
    posterior = sum(max(c[pi] for c in costes) for pi in costes[0])
    normal = 2*escala*h*len(costes[0])
    exigir(fijos < posterior, "orden de la elección de las mallas", fijos, posterior)
    return movimientos, str(F(fijos, normal)), str(F(posterior, normal))


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: control.py [--self-test]")
    medidas = probar_leyes(bool(sys.argv[1:]))
    print("CONTROL_OK leyes", medidas, "bordes", bordes(), "plano", parejas(),
          "cónicas", conicas(), "frecuencias", frecuencias(), "órdenes", permutar())


if __name__ == "__main__":
    main()
