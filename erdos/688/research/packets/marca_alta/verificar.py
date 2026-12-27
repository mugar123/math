"""B-231. Ensayos finitos de las identidades, por enteros y fracciones."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, isqrt, lcm, prod
import sys


def exigir(ok, *datos):
    if not ok:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(hasta):
    return [p for p in range(2, hasta + 1)
            if all(p % i for i in range(2, isqrt(p) + 1))]


def cola(m, t):
    """Probabilidad de al menos t éxitos con m monedas de parámetro 1/3."""
    return Q(sum(comb(m, i) * 2**(m-i) for i in range(t, m + 1)), 3**m)


def incidencias(n, filas, clases):
    puntos = []
    for x in range(1, n + 1):
        celda = {}
        for p, r in zip(filas, clases):
            if (x-r) % p == 0:
                j = ((x-r)//p) % p
                celda[p] = int(n >= 2*p*p and j > p//2)
        if len(celda) >= 2:
            puntos.append(celda)
    return puntos


def matriz(n, puntos, a, b, c, t):
    """(1) y (2) en valores enteros después de eliminar denominadores."""
    def malla(grupo):
        masa = sum(Q(1, p) for p in grupo)
        pesos = {}
        for p in grupo:
            tamanos = [(p+1)//2, p//2] if n >= 2*p*p else [p]
            for j, tam in enumerate(tamanos):
                pesos[p, j] = Q(tam, p*p) / masa
        den = lcm(*(x.denominator for x in pesos.values()))
        enteros = [int(x*den) for x in pesos.values()]
        exigir(sum(enteros) == den, "masa de malla", grupo, enteros, den)
        return dict(zip(pesos, range(len(pesos)))), enteros, den

    izquierda, alfa, da = malla(a)
    derecha, beta, db = malla(b)
    ii, jj = range(len(alfa)), range(len(beta))
    r = Counter()
    activas = []
    for sitio in puntos:
        if sum(p in sitio for p in c) < t:
            continue
        u = [izquierda[p, sitio[p]] for p in a if p in sitio]
        v = [derecha[p, sitio[p]] for p in b if p in sitio]
        if u and v:
            activas.append((u, v))
            r.update(product(u, v))
    total = sum(r.values())
    filas = [sum(r[i, j] for j in jj) for i in ii]
    cols = [sum(r[i, j] for i in ii) for j in jj]
    centrada = [[r[i, j]*da*db-beta[j]*da*filas[i]-alfa[i]*db*cols[j]
                 +alfa[i]*beta[j]*total for j in jj] for i in ii]
    exigir(all(sum(row) == 0 for row in centrada)
           and all(sum(col) == 0 for col in zip(*centrada)), "suma centrada", r)
    ensayos = 0
    for g in product((-1, 1), repeat=len(beta)):
        mg = sum(x*y for x, y in zip(g, beta))
        respuestas = [sum(z*w for z, w in zip(row, g)) for row in centrada]
        mejor = 0
        for f in product((-1, 1), repeat=len(alfa)):
            mf = sum(x*y for x, y in zip(f, alfa))
            valores = [sum(f[i]*da-mf for i in u)*sum(g[j]*db-mg for j in v)
                       for u, v in activas]
            valor = sum(valores)
            exigir(valor == sum(f[i]*respuestas[i] for i in ii),
                   "doble centrado", n, r, f, g)
            positivo = sum(max(0, z) for z in valores)
            exigir(2*max(positivo, positivo-valor) == abs(valor)+sum(map(abs, valores)),
                   "norma uno", n, valores)
            mejor = max(mejor, valor)
            ensayos += 1
        exigir(mejor == sum(map(abs, respuestas)), "dualidad", n, respuestas)
    return ensayos, total


def umbrales(mutar):
    casos = comparaciones = signos = peso = 0
    for n in (397, 523, 640):
        ps = [p for p in primos(isqrt(n)) if p**100 > n**37 and p**1000 <= n**499]
        exigir(len(ps) >= 4, "tamaño de banda", n, ps)
        for clases in (tuple(1 for _ in ps), tuple(ps),
                       tuple(1+(2*i*i+3*i) % p for i, p in enumerate(ps))):
            puntos = incidencias(n, ps, clases)
            for sitio in puntos:
                d = len(sitio)
                valores = [(-1)**(p//2+j)*(p+j) for p, j in sitio.items()]
                x = sum(valores)
                v = sum(y*y for y in valores)
                for t in range(1, d+1):
                    real = 0
                    for colores in product(range(3), repeat=d):
                        if colores.count(2) >= t:
                            ya, yb = (sum(y for y, h in zip(valores, colores) if h == h0)
                                      for h0 in (0, 1))
                            real += ya*yb
                    esperado = cola(d-(1 if mutar else 2), t)*(x*x-v)/9
                    exigir(Q(real, 3**d) == esperado, "descuento de los extremos",
                           n, d, t, Q(real, 3**d), esperado)
                    comparaciones += 1
            for t in (0, 1):
                ensayos, total = matriz(n, puntos, ps[:2], ps[2:4], ps[4:], t)
                signos += ensayos
                peso += total
            casos += 1
    return casos, comparaciones, signos, peso


def bloques():
    """Orden, relleno, reparto exacto y fórmula de (8)."""
    ensayos = sitios = 0
    for k in (2, 4, 6, 8):
        for largo in range(1, k+1):
            ps = primos(100)[-largo:]
            masas = [Q(1, p) for p in ps]
            medias = [Q((p % 7)-3, 3) for p in ps]
            b = sum(x*y for x, y in zip(masas, medias))/sum(masas)
            orden = sorted(range(largo), key=lambda i: (medias[i]-b)*masas[i])
            pesos = [(medias[i]-b)*masas[i] for i in orden]+[Q(0)]*(k-largo)
            opciones = list(combinations(range(k), k//2))
            for mitad in opciones:
                e = sum(pesos[i] for i in mitad)
                exigir(abs(e) <= k*(max(pesos)-min(pesos)), "oscilación", k, e)
                ensayos += 1
            for d in range(1, largo+1):
                y = [(1 if i % 2 else -1)-b if i < d else Q(0) for i in orden]
                y.extend([Q(0)]*(k-largo))
                x = sum(y)
                v = sum(z*z for z in y)
                y1 = [sum(y[i] for i in mitad) for mitad in opciones]
                num = sum((2*z-x)**2 for z in y1)
                exigir((k-1)*num == (k*v-x*x)*len(opciones),
                       "covarianza de mitad", k, largo, d)
                exigir(sum(z*(x-z) for z in y1)*4 == len(opciones)*x*x-num,
                       "producto de mitades", k, largo, d)
                exigir(v <= (1-b*b)*d-2*b*x, "diagonal", x, v, b)
                sitios += 1
    return ensayos, sitios


def cuadrados():
    """Complemento de (9b) en dimensión uno, incluidas las saturaciones."""
    opciones = []
    for d, b, j in product(range(5), range(-4, 5), range(5)):
        if j > d:
            continue
        x = j*(4-b)+(d-j)*(-4-b)
        v = j*(4-b)**2+(d-j)*(-4-b)**2
        opciones.append((d, x, v))
    pruebas = iguales = rotos = 0
    for (d, x, v), (e, y, w) in product(opciones, repeat=2):
        sobrante = 16*(d+e)-v-w+x*x+y*y
        exigir(2*sobrante >= abs(x*y), "coste del complemento", d, e, x, y)
        pruebas += 1
        if x*y and 2*sobrante == abs(x*y):
            iguales += 1
        if sobrante < abs(x*y):
            rotos += 1
    exigir(iguales and rotos, "falta contraste", iguales, rotos)
    return pruebas, iguales, rotos


def retornos():
    """Retornos de paso pr sobre la malla de p y triángulos del §4.2."""
    parejas = casos = lineas = 0
    for n in (640, 10000, 100003, 1000003):
        ps = [p for p in primos(isqrt(n)) if p**100 > n**37 and p**100 <= n**49]
        for p, r in product(ps, repeat=2):
            if p == r:
                continue
            parejas += 1
            alto = p**3//n
            ancho = (n-1)//(p*r)
            nube = sorted((h*r % p, h) for h in range(ancho+1))
            for i, (z0, h0) in enumerate(nube):
                grupo = [(z, h) for z, h in nube[i:] if z < z0+alto]
                k = len(grupo)
                if k < 3:
                    continue
                z1, h1 = grupo[1]
                det = [(z-z0)*(h1-h0)-(z1-z0)*(h-h0) for z, h in grupo[2:]]
                exigir(all(v % p == 0 for v in det), "determinante", p, r, det)
                casos += 1
                if (k-2)*p <= 2*ancho*(alto-1):
                    continue
                exigir(not any(det), "área", n, p, r, grupo)
                orden = sorted((h, z) for z, h in grupo)
                dh, dz = min((b[0]-a[0], b[1]-a[1]) for a, b in zip(orden, orden[1:]))
                exigir(dh*(k-1) <= ancho and abs(dz)*(k-1) < alto
                       and dz != 0 and (dh*r-dz) % p == 0, "paso menor", p, r, dh, dz)
                if abs(dz) < r:
                    exigir((dh*r-dz)//p > 0, "multiplicador", p, r, dh, dz)
                lineas += 1
    exigir(lineas > 0 and casos > lineas, "faltan ambas regiones", casos, lineas)
    return parejas, casos, lineas


def celdas_completas():
    """Construcción de (14a) con una reserva que puede rebasar los extremos."""
    grafos = aristas = vistas = 0
    for n in (640, 10000, 100003):
        ps = [p for p in primos(isqrt(n)) if p**100 > n**37 and p**100 <= n**49]
        for centros in (False, True):
            hits = {}
            for p in ps:
                a = 1 if centros else 1 + (p*p//7 + 4) % p
                for x in range(a, n+1, p):
                    hits.setdefault(x, {})[p] = ((x-a)//p) % p
            for limite in (len(ps), (len(ps)+1)//2):
                extremos = set(ps[:limite])
                l0 = sum(extremos)
                for reserva in (set(ps), set(ps[::2])):
                    bloques0 = {}
                    cubica = 0
                    unicos = {}
                    for x, sitio in hits.items():
                        e = extremos.intersection(sitio)
                        grado = len(e)
                        cubica += grado**3
                        if grado < 2:
                            continue
                        m = 1 << (grado.bit_length()-1)
                        for p, q in product(e, repeat=2):
                            if p == q:
                                continue
                            monedas = reserva.intersection(sitio)-{p, q}
                            if not monedas:
                                continue
                            d = 1 << (len(monedas).bit_length()-1)
                            lista = bloques0.setdefault((m, d), [])
                            lista.append((x, monedas, (p, sitio[p]), (q, sitio[q])))
                    coste = 0
                    for (m, d), lista in bloques0.items():
                        masa = len(lista)
                        coste += m*masa
                        grafos += 1
                        aristas += masa
                        for lado in (0, 1):
                            salidas = Counter()
                            local = Counter()
                            por_moneda = Counter()
                            for x, monedas, i, j in lista:
                                v = (i, j)[lado]
                                salidas[v] += 1
                                local[v, x] += 1
                                for r in monedas:
                                    exigir(unicos.setdefault((v, r), x) == x,
                                           "dos sitios por residuo", n, v, r)
                                    por_moneda[v, r] += 1
                                    vistas += 1
                            exigir(len(salidas) <= l0 and sum(salidas.values()) == masa,
                                   "normalización", n, m, d, lado)
                            for contador in (local, por_moneda):
                                for (v, _), cantidad in contador.items():
                                    exigir(cantidad <= 2*m and
                                           cantidad*masa <= 2*m*(masa+l0*salidas[v]),
                                           "probabilidad", n, v, cantidad, masa)
                    exigir(coste <= cubica, "coste de grafos", n, coste, cubica)
    exigir(grafos and aristas and vistas, "grafos vacíos")
    return grafos, aristas, vistas


def caminos():
    """Contraste de la traza por multiplicación y por recorridos orientados."""
    aristas = [(0, 2, 0, (0, 1), 2), (0, 2, 1, (1, 2), 1),
               (0, 3, 2, (2, 3), 3), (1, 3, 3, (3, 0), 2),
               (1, 2, 4, (4, 5), 1), (1, 3, 5, (0, 5), 2),
               (1, 3, 0, (1, 6), 1)]
    raiz = (4, 5, 6, 7)
    escala = lcm(*raiz)**2
    vertices = range(len(raiz))
    salidas = [[] for _ in vertices]
    for e, (i, j, x, r, b) in enumerate(aristas):
        salidas[i].append((j, e, escala*b//raiz[i]**2))
        salidas[j].append((i, e, escala*b//raiz[j]**2))

    def recorrer(inicio, i, peso, lista, faltan):
        if not faltan:
            if i == inicio:
                yield peso, lista
            return
        for j, e, p in salidas[i]:
            yield from recorrer(inicio, j, peso*p, lista+(e,), faltan-1)

    def adelante(lista, simples):
        vistos = set()
        solapes = 0
        for e in lista:
            rs = set(aristas[e][3])
            if e in simples and rs & vistos:
                solapes += 1
            vistos.update(rs)
        return solapes

    controles = paseos = aislados = giros = 0
    for t in (1, 2):
        sorteos = []
        trazas = Counter()
        for bits in product(range(2), repeat=7):
            peso = 2**bits.count(0)
            g = []
            matriz0 = [[0]*len(raiz) for _ in vertices]
            for i, j, x, r, b in aristas:
                valor = 9*int(sum(bits[h] for h in r) >= t)-int(9*cola(len(r), t))
                g.append(valor)
                matriz0[i][j] += escala*b*valor//(raiz[i]*raiz[j])
                matriz0[j][i] = matriz0[i][j]
            sorteos.append((peso, g))
            potencia = matriz0
            for largo in range(2, 7):
                potencia = [[sum(potencia[i][k]*matriz0[k][j] for k in vertices)
                             for j in vertices] for i in vertices]
                if largo in (4, 6):
                    trazas[largo] += peso*sum(potencia[i][i] for i in vertices)

        @lru_cache(maxsize=None)
        def esperanza(lista):
            return sum(peso*prod(g[e] for e in lista) for peso, g in sorteos)

        for largo in (4, 6):
            traza = 0
            for i in vertices:
                for peso, lista in recorrer(i, i, 1, (), largo):
                    media = esperanza(tuple(sorted(lista)))
                    traza += peso*media
                    sitios = Counter(aristas[e][2] for e in lista)
                    simples = [e for e in lista if sitios[aristas[e][2]] == 1]
                    exigir(2*(largo-len(sitios)) >= largo-len(simples),
                           "repeticiones", lista)
                    aislada = any(all(not set(aristas[e][3]) & set(aristas[f][3])
                                      for f in lista if e != f) for e in simples)
                    if aislada:
                        exigir(media == 0, "monedas privadas", t, lista, media)
                        aislados += 1
                    if media:
                        s1 = adelante(lista, simples)
                        s2 = adelante(lista[::-1], simples)
                        exigir(2*max(s1, s2) >= len(simples), "orientación", lista, s1, s2)
                        giros += int(2*s1 < len(simples))
                    paseos += 1
            exigir(traza == trazas[largo], "traza normalizada", t, largo, traza, trazas[largo])
            controles += 1
    exigir(aislados and giros, "casos de inversión", aislados, giros)
    return controles, paseos, aislados, giros


def extension(tabla):
    """Cuerpo cuadrático sobre la tabla dada, raíz de z²+z+c."""
    orden = len(tabla)
    imagen = {tabla[i][i] ^ i for i in range(orden)}
    c = next(i for i in range(orden) if i not in imagen)
    nuevo = range(orden**2)

    def multiplicar(i, j):
        b, a = divmod(i, orden)
        d, z = divmod(j, orden)
        bd = tabla[b][d]
        lo = tabla[a][z] ^ tabla[c][bd]
        hi = tabla[a][d] ^ tabla[b][z] ^ bd
        return orden*hi + lo

    salida = [[multiplicar(i, j) for j in nuevo] for i in nuevo]
    for i in range(1, orden**2):
        exigir(len(set(salida[i])) == orden**2, "cuerpo", orden, c, i)
    return salida


def reparacion(tipo):
    """Gráficos sobre el cuerpo de 16 elementos con ocho abscisas."""
    pares = Counter()
    ternas = set()
    sitios = 0
    for a, b, c in product(range(4), range(16), range(16)):
        grupo = [(x, tipo[a][tipo[x][x]] ^ tipo[b][x] ^ c) for x in range(8)]
        pares.update(combinations(grupo, 2))
        for terna in combinations(grupo, 3):
            exigir(terna not in ternas, "segunda terna parabólica", terna)
            ternas.add(terna)
        sitios += 1
    for pareja in combinations(product(range(8), range(16)), 2):
        comun = pareja[0][0] == pareja[1][0]
        exigir(pares[pareja] == (0 if comun else 4), "parábolas", pareja)
        if comun:
            pares[pareja] += 4
    exigir(set(pares.values()) == {4}, "reparación incompleta", len(pares))
    return sitios, len(pares), len(ternas)


def modelo(tabla):
    """§6.3 con q=65536. Elimina las dos coordenadas de V por recuentos."""
    r = len(tabla)
    q = r*r
    todo = range(r)
    c = next(i for i in todo if i not in {tabla[j][j] ^ j for j in todo})
    # El carácter en x+yb usa el bit bajo de y. Se impone b²=b+c.
    def signo(y):
        return 1-2*(y & 1)

    def complemento(a):
        return next(x for x in todo if x not in a)

    def trasladar(a, t):
        return {x ^ t for x in a}

    def ampliar(a):
        t = complemento(a)
        return a | trasladar(a, t), t

    k = set(range(16))
    u0 = {y for y in todo if all(signo(tabla[y][z]) == 1 for z in k)}
    u1, tau = ampliar(u0)
    u2, tau2 = ampliar(u1)
    t0 = complemento(u2)
    tt = trasladar(u2, t0)
    a = trasladar(u0, t0)
    b = trasladar(a, tau)
    aa = trasladar(u1, t0)
    bb = trasladar(aa, tau2)
    exigir(aa == a | b and not a & b and tt == aa | bb and not aa & bb
           and 0 not in tt and len(tt)*r == q//4, "clases laterales")
    negativos = [w for w in k if signo(tabla[tau][w]) < 0]
    exigir(2*len(negativos) == len(k), "mitades del carácter", negativos)
    auxiliares = sorted(tt-a-b)
    grupos = dict(zip(negativos, auxiliares))
    extra = auxiliares[len(negativos)]
    fijos = (len(tt)-len(a)-len(b)-len(grupos))*r-2
    umbral = fijos+len(grupos)+1
    exigir(3 <= umbral <= q//4, "umbral del modelo", umbral)

    # La suma en la coordenada baja de cada parámetro se anula si W tiene
    # coordenada alta no nula. Queda la suma en la coordenada alta del parámetro.
    def caracter(filas):
        return [r*sum(signo(tabla[y][w]) for y in filas) for w in todo]

    ca, cb = caracter(a), caracter(b)
    caa, cbb = caracter(aa), caracter(bb)
    exigir({i for i in todo if ca[i]} == k, "soporte del carácter")
    for alto in todo:
        suma = sum(signo(tabla[x][alto]) for x in todo)
        exigir(suma == (0 if alto else r), "ortogonalidad", alto, suma)
    # Contraste directo de las soluciones en la coordenada baja de V.
    pruebas = 0
    for omega, y in grupos.items():
        for alto in (0, 1, r-1):
            termino = tabla[c][tabla[y][alto]]
            for bajo in todo:
                coef = bajo ^ omega
                hist = Counter(termino ^ tabla[x][coef] for x in todo)
                if coef:
                    exigir(len(hist) == r, "pendiente no nula", omega, bajo, alto)
                else:
                    exigir(hist == {termino: r}, "pendiente nula", omega, bajo, alto)
                pruebas += 1
    marcados = firmado = sin_marca = norma = 0
    for bajo, alto in product(todo, todo):
        # Si bajo coincide con un grupo, hay r soluciones del grupo en
        # un valor de V_bajo y cero en los restantes. Los demás aportan uno.
        casos = ((len(grupos), r),)
        if bajo in grupos:
            casos = ((len(grupos)-1+r, 1), (len(grupos)-1, r-1))
        aceptados = 0
        for bit in (0, 1):
            # t* de coordenadas (0,extra), a*=1, omega*=b.
            aciertos = sum(signo(bit ^ tabla[x][alto ^ 1]
                                 ^ tabla[extra][bajo ^ alto ^ 1]) == 1 for x in (0, 1))
            for aportes, veces in casos:
                if fijos+aportes+aciertos >= umbral:
                    aceptados += veces*(r//2)
        marcados += aceptados
        if not alto:
            firmado += ca[bajo]*cb[bajo]*aceptados
            sin_marca += ca[bajo]*cb[bajo]*q
            norma += abs(caa[bajo]*cbb[bajo])*q
    exigir(sin_marca == 0, "producto sin marca", sin_marca)
    exigir(2*norma == (q//4)*q*q, "constante mitad", norma)
    exigir(2*firmado*r == len(a)*r*(r-1)*q*q, "constante para marca", firmado)
    cuota = Q(marcados, q*q)
    exigir(abs(cuota-Q(3, 4)) <= Q(len(grupos), r), "cuantil", cuota)
    return q, pruebas, umbral, str(cuota), str(Q(firmado, q**4))


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("Uso: verificar.py [--self-test]")
    medidas = umbrales("--self-test" in sys.argv)
    dieciseis = extension(extension([[0, 0], [0, 1]]))
    print("CONTROL_OK umbrales", medidas, "bloques", bloques(), "cuadrados", cuadrados(),
          "retornos", retornos(), "mallas", celdas_completas(), "trazas", caminos(),
          "gráficos", reparacion(dieciseis), "modelo", modelo(extension(dieciseis)))


if __name__ == "__main__":
    main()
