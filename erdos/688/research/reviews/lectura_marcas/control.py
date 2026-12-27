"""Contrastes independientes de B-231 con aritmética exacta."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, isqrt, prod
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def cuadrado(v):
    return sum(x*x for x in v)


def semidefinida(matriz):
    """Eliminación simétrica racional, incluidas las diagonales nulas."""
    a = [list(map(Q, fila)) for fila in matriz]
    for i, fila in enumerate(a):
        if fila[i] < 0:
            return False
        if not fila[i]:
            if any(fila[i+1:]):
                return False
            continue
        for j in range(i+1, len(a)):
            factor = a[j][i] / fila[i]
            for k in range(i+1, len(a)):
                a[j][k] -= factor*fila[k]
    return True


def reparto(mutar):
    """(9c), h=2 y epsilon=1/2. Columnas (1,+1) y (1,-1)."""
    grupos = (1,)*6 + (-1,)*3
    n = len(grupos)
    finales = Counter()
    pasos = asimetricos = 0

    def caminar(x, prob):
        nonlocal pasos, asimetricos
        activos = [j for j in range(n) if abs(x[j]) < 1]
        exigir(sum(x) == sum(a*b for a, b in zip(x, grupos)) == 0,
               "restricciones antes del redondeo", x)
        if len(activos) <= 6:
            for signos in product((-1, 1), repeat=len(activos)):
                z = list(x)
                p = prob
                for j, s in zip(activos, signos):
                    z[j] = s
                    p *= (1+s*x[j])/2
                finales[tuple(map(int, z))] += p
            return
        ids = max(([j for j in activos if grupos[j] == t] for t in (1, -1)), key=len)
        k = len(ids)
        exigir(k >= 4, "grupo activo", ids)
        # Base ortogonal del subespacio de suma nula en el grupo mayor.
        # La descomposición espectral es la del proyector dividido por k-1.
        ramas = []
        for j in range(1, k):
            v = (1,)*j + (-j,) + (0,)*(k-j-1)
            a, b = [min((1-(1 if s*c > 0 else -1)*x[i])/abs(c)
                        for i, c in zip(ids, v) if c) for s in (1, -1)]
            peso = Q(1) if mutar else 1/(a*b*cuadrado(v))
            ramas.append((v, a, b, peso))
        total = sum(r[-1] for r in ramas)
        cov = [[sum(p*a*b*v[i]*v[j] for v, a, b, p in ramas)/total
                for j in range(k)] for i in range(k)]
        tr = sum(cov[j][j] for j in range(k))
        for i, j in product(range(k), repeat=2):
            exigir(cov[i][j]*k*(k-1) == tr*(k*(i == j)-1),
                   "covarianza condicional de (9c)", k, i, j, cov[i][j], tr)
        exigir(semidefinida([[(Q(3, 2)*(i == j)-1)*cov[i][j] for j in range(k)]
                              for i in range(k)]), "dominación local", k)
        for v, a, b, peso in ramas:
            pasos += 1
            asimetricos += int(a != b)
            for t, u in ((a, b), (-b, a)):
                z = list(x)
                for i, c in zip(ids, v):
                    z[i] += t*c
                exigir(max(map(abs, z)) == 1 and any(abs(z[i]) == 1 for i in ids),
                       "borde del cubo", x, z)
                caminar(z, prob*peso*u/((a+b)*total))

    caminar([Q(0)]*n, Q(1))
    exigir(sum(finales.values()) == 1 and asimetricos > 0, "ley de signos")
    for i in range(n):
        exigir(sum(s[i]*p for s, p in finales.items()) == 0, "sesgo", i)
    cov = [[sum(s[i]*s[j]*p for s, p in finales.items())
            for j in range(n)] for i in range(n)]
    exigir(semidefinida([[Q(3, 2)*(i == j)-cov[i][j] for j in range(n)]
                         for i in range(n)]), "dominación final")
    error2 = max(sum(s)**2+sum(a*b for a, b in zip(grupos, s))**2 for s in finales)
    exigir(error2 <= 12**2*2, "discrepancia", error2)
    return pasos, asimetricos, len(finales), error2


def complemento():
    """Vectores bidimensionales de norma a lo sumo 5, sin decimales."""
    valores = ((5, 0), (-5, 0), (0, 5), (0, -5), (3, 4), (-3, -4), (0, 0))
    centros = valores + ((-2, 1), (1, 2))
    casos = set()
    for d in range(4):
        for datos in combinations_with_replacement(valores, d):
            for b, c in centros:
                x = sum(u-b for u, _ in datos)
                y = sum(v-c for _, v in datos)
                v2 = sum((u-b)**2+(v-c)**2 for u, v in datos)
                h = 25*d+x*x+y*y-v2
                exigir(h >= 0 and d*(v2-25*d) <= x*x+y*y, "diagonal", d, datos)
                casos.add((x, y, h, b == c == 0))
    iguales = fallos = nulos = 0
    for (x, y, h, a), (z, t, k, b) in product(casos, repeat=2):
        valor = abs(x*z+y*t)
        exigir(2*(h+k) >= valor, "complemento a 1/4", x, y, z, t)
        iguales += int(valor > 0 and valor == 2*(h+k))
        fallos += int(3*(h+k) < 2*valor)
        if a and b:
            exigir(h+k >= 2*valor, "centros nulos")
            nulos += 1
    exigir(iguales and fallos and nulos, "frontera escalar y vectorial")
    return len(casos)**2, iguales, fallos, nulos


def escalas(p, j, n):
    """Todos los intervalos diádicos admisibles que contienen j."""
    h = 1
    while n*h <= p**3:
        if j//h*h+h <= p:
            yield p, j//h*h, h
        h *= 2


def mascaras(filas, semilla, n):
    """Partición cíclica tras conocer todos los resultados de la reserva."""
    den = num = 0
    base = prod(p*p for p in filas)
    por_residuo = {}
    por_nodo = {}
    vueltas = 0
    for p in filas:
        h = n//p**2
        ancho = p**3//n
        celdas = [((j-semilla) % p)*h//p for j in range(p)]
        valores = [1-2*((s+semilla//p) % 2) for s in celdas]
        den += base//p
        num += sum(valores)*(base//p**2)
        vueltas += int(h > 1 and celdas[0] == celdas[-1])
        cortes = [0]+[j for j in range(1, p) if
                      j % ancho == 0 or celdas[j] != celdas[j-1]]+[p]
        exigir(len(cortes)-1 <= 6*h, "troceado", p, cortes)
        for inicio, fin in zip(cortes, cortes[1:]):
            cont = Counter()
            x = inicio
            while x < fin:
                paso = 1
                while x % (2*paso) == 0 and x+2*paso <= fin:
                    paso *= 2
                por_nodo[p, x, paso] = valores[x]
                cont[paso] += 1
                for j in range(x, x+paso):
                    por_residuo[p, j] = valores[j]
                x += paso
            exigir(max(cont.values()) <= 2, "piezas maximales", p, inicio, fin)
        for j in range(p):
            vista = [por_nodo[i] for i in escalas(p, j, n) if i in por_nodo]
            exigir(vista == [valores[j]], "expansión de la máscara", p, j)
    return ({i: den*v-num for i, v in por_residuo.items()},
            {i: den*v-num for i, v in por_nodo.items()}, vueltas)


def subfamilias(filas):
    return [frozenset(p for p, bit in zip(filas, bits) if bit)
            for bits in product(range(2), repeat=len(filas))]


def grafo(n, filas, clases, reserva):
    """Aristas sobre todas las escalas antes de consultar la muestra."""
    sitios, aristas = [], []
    retornos = {}
    for x in range(1, n+1):
        ind = {p: (x-clases[p])//p % p for p in filas if (x-clases[p]) % p == 0}
        if len(ind) < 3:
            continue
        sitios.append(ind)
        for p, q in permutations(ind, 2):
            monedas = reserva.intersection(ind)-{p, q}
            if not monedas:
                continue
            for r in monedas:
                exigir(retornos.setdefault((p, ind[p], r), x) == x,
                       "moneda repetida en vértice individual", p, r)
            for i, j in product(escalas(p, ind[p], n), escalas(q, ind[q], n)):
                aristas.append((i, j, monedas))
    return sitios, aristas, len(retornos)


def adaptativas():
    n = 2107
    filas = tuple(p for p in range(2, isqrt(n)+1)
                  if n**37 < p**100 <= n**49 and
                  all(p % j for j in range(2, isqrt(p)+1)))
    exigir(len(filas) == 7, "franja de ensayo", filas)
    muestras = tests = activos = vueltas = nodos = retornos = 0
    for reserva in map(frozenset, (filas, filas[::2])):
        grupos = subfamilias(reserva)
        m = len(reserva)
        pesos = {c: 2**len(c)*3**(m-len(c)) for c in grupos}
        escala = 5**m
        for clases in ({p: 1 for p in filas}, {p: 2 if p % 3 == 1 else 11 for p in filas}):
            sitios, aristas, consultas = grafo(n, filas, clases, reserva)
            nodos += len(aristas)
            retornos += consultas
            for t in range(1, m+2):
                # Cola por enumeración de todas las monedas o por fórmula binomial.
                referencia = {s: sum(pesos[c] for c in grupos if len(s & c) >= t)
                              for s in grupos}
                cola = [5**(m-d)*sum(comb(d, j)*2**j*3**(d-j) for j in range(t, d+1))
                        for d in range(m+1)]
                exigir(all(referencia[s] == cola[len(s)] for s in grupos),
                       "colas parciales", t, m)
                for c in grupos:
                    libres = [p for p in filas if p not in c]
                    if len(libres) < 2:
                        continue
                    semilla = sum(p*p for p in c)+17*t
                    libres.sort(key=lambda p: (semilla*p % 113, p))
                    a, b = libres[::2], libres[1::2]
                    u, f, r = mascaras(a, semilla, n)
                    v, g, s = mascaras(b, semilla+23, n)
                    vueltas += r+s
                    total = real = aproximado = 0
                    grados = Counter()
                    for ind in sitios:
                        for p, q in product(a, b):
                            if p not in ind or q not in ind:
                                continue
                            z = u[p, ind[p]]*v[q, ind[q]]
                            real += z*escala*(len(c.intersection(ind)) >= t)
                            d = len(reserva.intersection(ind))-int(p in reserva)-int(q in reserva)
                            aproximado += z*cola[d]
                            grados[len(ind)] += z
                    for i, j, monedas in aristas:
                        if i in f and j in g:
                            total += f[i]*g[j]*(escala*(len(c & monedas) >= t)-referencia[monedas])
                    exigir(real-aproximado == total, "referencia adaptativa", reserva, c, t)
                    if m == len(filas):
                        por_corte = sum((cola[j-2]-cola[j-3])*sum(z for d, z in grados.items()
                                        if d >= j) for j in range(t+2, m+1))
                        exigir(por_corte == aproximado, "telescopado de (15)", t, c)
                        tests += 1
                    muestras += 1
                    activos += int(total != 0)
    exigir(activos and vueltas and retornos, "falta un cruce activo")
    return muestras, activos, vueltas, nodos, retornos, tests


def tres_colores():
    """Cuenta por número de terceros, sin recorrer las 3**d coloraciones."""
    polinomio = [(1, 0, 0, 0)]
    x = v = pruebas = 0
    for d in range(1, 65):
        y = 3-2*(d % 5)
        x += y
        v += y*y
        nuevo = []
        for j in range(d+1):
            n, a, b, ab = polinomio[j] if j < d else (0, 0, 0, 0)
            m, e, f, ef = polinomio[j-1] if j else (0, 0, 0, 0)
            nuevo.append((2*n+m, 2*a+y*n+e, 2*b+y*n+f, 2*ab+y*(a+b)+ef))
        polinomio = nuevo
        exigir(sum(z[0] for z in polinomio) == 3**d, "recuento por colores", d)
        if d < 2:
            continue
        for t in range(1, d+2):
            cola = sum(comb(d-2, j)*2**(d-2-j) for j in range(t, d-1))
            exigir(sum(z[3] for z in polinomio[t:]) == (x*x-v)*cola,
                   "diagonal en (16)", d, t)
            if d >= 12 and t == d//4:
                exigir((3**(d-2)-cola)*(d-8)**2 <= 32*(d-2)*3**(d-2),
                       "cola en el umbral", d)
            pruebas += 1
    return pruebas


def transformada(q, soporte):
    """Suma de signos de todos los funcionales binarios de 16 variables."""
    a = [int(i in soporte) for i in range(q)]
    paso = 1
    while paso < q:
        for i in range(0, q, 2*paso):
            for j in range(i, i+paso):
                a[j], a[j+paso] = a[j]+a[j+paso], a[j]-a[j+paso]
        paso *= 2
    return a


def modelo():
    """Construcción directa de F_65536 y suma completa de caracteres."""
    r, q = 256, 65536
    exp = []
    a = 1
    for _ in range(q-1):
        exp.append(a)
        a = (a << 1) ^ (0x1100B if a & 32768 else 0)
    # Todo elemento no nulo es potencia de una unidad del cociente.
    exigir(a == 1 and set(exp) == set(range(1, q)), "campo binario")
    log = [0]*q
    for i, a in enumerate(exp):
        log[a] = i
    fr = {0, *exp[::r+1]}
    k = {0, *exp[::(q-1)//15]}
    exp = exp+exp

    def mul(a, b):
        return exp[log[a]+log[b]] if a and b else 0

    def traza(x):
        y = 0
        for _ in range(16):
            y ^= x
            x = mul(x, x)
        return y

    tr = [traza(x) for x in range(q)]
    exigir(set(tr) == {0, 1} and sum(tr) == q//2 and not any(tr[x] for x in fr)
           and len(k) == 16 and len(fr) == r and k < fr, "traza y subcuerpos")

    def mover(u, a):
        return {x ^ a for x in u}

    def fuera(u):
        return next(x for x in range(q) if x not in u)

    u0 = {x for x in range(q) if not any(tr[mul(x, a)] for a in k)}
    tau = fuera(u0)
    u1 = u0 | mover(u0, tau)
    tau2 = fuera(u1)
    u2 = u1 | mover(u1, tau2)
    t0 = fuera(u2)
    exigir(fr < u0 and len(u0) == q//16 and len(u1) == q//8 and len(u2) == q//4,
           "espacios ortogonales")
    a, b = mover(u0, t0), mover(u0, t0 ^ tau)
    aa, bb = mover(u1, t0), mover(u1, t0 ^ tau2)
    ta, tb, taa, tbb = [transformada(q, s) for s in (a, b, aa, bb)]
    omega = {x for x in k if tr[mul(x, tau)]}
    exigir(len(omega) == 8 and aa == a | b and not aa & bb, "soporte")
    libres = bb.copy()
    for _ in omega:
        grupo = mover(fr, min(libres))
        exigir(grupo <= libres, "parámetros insuficientes")
        libres -= grupo
    t = min(libres)
    estrella = tr.index(1)
    exigir(t ^ 1 in libres, "dos parámetros adicionales")
    m0 = len(libres)-2
    bfr = {mul(2, x) for x in fr}
    proy = {x ^ y: x for x in fr for y in bfr}
    exigir(len(proy) == q and sum(tr[y] for y in bfr) == r//2,
           "proyección sobre F_r y traza en las fibras")
    # El histograma de la fibra depende solo de la proyección de w-omega.
    for d in fr:
        mult = Counter(proy[mul(x, d)] for x in fr)
        exigir((len(mult) == r if d else mult == {0: r}), "fibra", d)
    marcados = firmado = norma = sin_marca = 0
    excepciones = Counter()
    for w in range(q):
        j = sum(tr[mul(1 << i, w)] << i for i in range(16))
        ab, cd = ta[j]*tb[j], taa[j]*tbb[j]
        exigir(ab == len(a)**2*((w in k)-2*(w in omega)), "carácter inicial", w)
        exigir(cd == len(aa)**2*(w in k-omega)*(1-2*tr[mul(tau2, w)]),
               "segundo carácter", w)
        sin_marca += ab
        norma += abs(cd)
        ex = proy[w] in omega
        excepciones[ex, tr[w]] += 1
        aciertos = 0
        for bit in (0, 1):
            extras = sum(tr[mul(s, w ^ estrella)] == bit for s in (t, t ^ 1))
            for aporte, num in ([(8, q//2)] if not ex else [(7+r, r//2), (7, (q-r)//2)]):
                aciertos += num*(m0+aporte+extras >= m0+9)
        marcados += aciertos
        firmado += aciertos*ab
    exigir(sin_marca == 0 and norma == q*len(aa), "constante 1/2")
    exigir(excepciones[True, 1] == excepciones[True, 0] == 4*r,
           "equilibrio de las excepciones")
    cuota, correlacion = Q(marcados, q*q), Q(firmado, q**4)
    exigir(cuota == Q(3, 4)-Q(4, r)+Q(6, r*r), "proporción exacta", cuota)
    exigir(correlacion == Q(r-1, 32*r*q), "constante 1/4", correlacion)
    return q, m0+9, str(cuota), str(correlacion)


def potencias():
    alfa, beta, intermedio = Q(368, 1000), Q(3685, 10000), Q(3682, 10000)
    ahorro = (3-7*beta)/4
    perdida = (3*intermedio-1)/2
    exigir(alfa < intermedio <= beta < Q(37, 100)
           and ahorro-2*perdida == Q(21, 40000), "margen de (14b)")
    for q in (2**8, 2**16, 2**24):
        l, m, n = q//4, 4*q**5, q**19
        alto = q**17+l*q**5*m*m
        dobles = l*l*comb(m, 2)*q**5
        filas = l*q**6
        exigir(alto*comb(l, 2)+dobles == comb(filas, 2)*q**5,
               "parejas tras la reparación", q)
        simples = filas*(q**12-q**11-(2*m-1)*q**5)
        exigir(simples >= 0 and simples+alto+dobles <= n and
               simples+alto*l+2*dobles == filas*q**12, "incidencias", q)
        w = Q((l-1)*alto+dobles, n)
        exigir(w == Q(1, 4*q)+Q(1, 2*q*q)-Q(4, q**3)-Q(1, 8*q**7),
               "exceso exacto", q)
    return str(ahorro), str(perdida), str(ahorro-2*perdida)


def privadas():
    """Seis pasos, cuatro monedas por arista y umbral dos con delta=1/2."""
    datos = [(0, 2, 0, (0, 1, 2, 3)), (1, 3, 0, (0, 1, 2, 4)),
             (1, 2, 1, (0, 1, 5, 6)), (0, 3, 2, (1, 3, 7, 8)),
             (0, 2, 3, (0, 4, 7, 9)), (1, 3, 4, (2, 5, 8, 9)),
             (0, 2, 5, (4, 5, 6, 9))]
    adj = defaultdict(list)
    for h, (a, b, _, _) in enumerate(datos):
        adj[a].append((b, h))
        adj[b].append((a, h))
    sitio = [x for _, _, x, _ in datos]
    monedas = [sum(1 << i for i in s) for _, _, _, s in datos]
    for i, j in permutations(range(len(datos)), 2):
        exigir(sitio[i] == sitio[j] or (monedas[i] & monedas[j]).bit_count() <= 2,
               "intersección de sitios", i, j)
    muestras = [[16*((b & s).bit_count() >= 2)-11 for s in monedas]
                for b in range(1024)]

    @lru_cache(maxsize=None)
    def media(lista):
        bruto = sum(prod(g[i] for i in lista) for g in muestras)
        rep = Counter(sitio[i] for i in lista)
        simples = {i for i in lista if rep[sitio[i]] == 1}
        propios = {}
        for i in simples:
            m = monedas[i]
            for j in lista:
                if i != j:
                    m &= ~monedas[j]
            propios[i] = m
        todos = sum(propios.values())
        condicionado = 0
        for b in range(1024):
            if b & todos:
                continue
            z = 1
            for i in lista:
                if i in simples:
                    p = propios[i].bit_count()
                    r = (b & monedas[i]).bit_count()
                    k = sum(comb(p, l) for l in range(max(0, 2-r), p+1))
                    valor = (k << (4-p))-11
                    exigir(abs(valor) <= (4-p)*comb(p, p//2)*(1 << (4-p)),
                           "átomo privado", lista, i, b)
                    z *= valor
                else:
                    z *= muestras[b][i]
            condicionado += z
        exigir(bruto == condicionado*(1 << todos.bit_count()),
               "integración de monedas privadas", lista)
        aislada = any(m == monedas[i] for i, m in propios.items())
        exigir(not aislada or bruto == 0, "simple aislada", lista)
        return bruto, simples, aislada

    def recorridos(i, actual, lista):
        if len(lista) == 6:
            if actual == i:
                yield lista
            return
        for j, h in adj[actual]:
            yield from recorridos(i, j, lista+(h,))

    def anteriores(camino, simples):
        vistos = cuenta = 0
        for i in camino:
            cuenta += int(i in simples and bool(monedas[i] & vistos))
            vistos |= monedas[i]
        return cuenta

    total = giros = anuladas = impares = 0
    for v in adj:
        for camino in recorridos(v, v, ()):
            z, simples, aislada = media(tuple(sorted(camino)))
            total += 1
            anuladas += int(aislada)
            if z:
                s = len(simples)
                impares += s % 2
                a = anteriores(camino, simples)
                b = anteriores(camino[::-1], simples)
                exigir(2*max(a, b) >= s, "inversión", camino, simples)
                giros += int(2*a < s)
    exigir(giros and anuladas and impares, "casos del paseo", giros, anuladas, impares)
    return total, media.cache_info().currsize, giros, anuladas, impares


def marca_adicional():
    """Una marca exterior fija y la misma marca recortada tras el sorteo."""
    n = 2107
    franjas = ((17, 19), (23, 29), (31, 37, 41))
    filas = sum(franjas, ())
    exigir(all(n**37 < p**100 <= n**49 for p in filas) and
           all(2*p*p <= n for p in filas[:4]), "presupuesto de dos celdas")
    sorteos = subfamilias(filas)
    totales = positivos = sitios = 0
    for z in range(2, 2001, 53):
        # Evitar que una fila del segundo centro también alcance x=1.
        if any((z-1) % p == 0 for p in (19, 29, 37)):
            continue
        centros = dict(zip(filas, (1, z, 1, z, 1, z, 41)))
        incidencias = defaultdict(list)
        for p in filas:
            a = (centros[p]-1) % p+1
            for x in range(a, n+1, p):
                incidencias[x].append((p, (x-a)//p % p))
        u = []
        for fila in incidencias.values():
            if len(fila) != 3 or not all(p in f for (p, _), f in zip(fila, franjas)):
                continue
            valor = prod(Q(1) if j < p//2 else -Q(p-1, p+1) for p, j in fila[:2])
            if valor > 0:
                u.append((fila[0][0], fila[1][0], fila[2][0], valor))
        exigir(u, "sitio común de tres bandas", z)
        sitios += len(u)
        fijo = adaptado = Q(0)
        for c in sorteos:
            local = Q(0)
            for p, q, r, valor in u:
                if p in c or q in c:
                    continue
                fijo += valor*((r in c)-Q(1, 2))
                local += valor*(r in c)*Q(1, 2)
            adaptado += local
            positivos += int(local > 0)
            totales += 1
        exigir(fijo == 0 and 16*adaptado == len(sorteos)*sum(t[-1] for t in u),
               "marca adicional en (10)", z, fijo, adaptado)
    return totales, positivos, sitios


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("Uso: control.py [--self-test]")
    balance = reparto(bool(sys.argv[1:]))
    print("CONTROL_OK reparto", balance, "vectores", complemento(),
          "mallas", adaptativas(), "privadas", privadas(), "colores", tres_colores(),
          "potencias", potencias(), "modelo", modelo(), "extra", marca_adicional())


if __name__ == "__main__":
    main()
