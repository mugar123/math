"""Ensayos independientes, exactos y finitos para el dictamen de B-302."""
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def exigir(valor, *datos):
    if not valor:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def potencia(n, k):
    """Parte entera exacta de n elevado a k/1000."""
    bajo, alto = 0, n
    cota = n**k
    while alto - bajo > 1:
        m = (bajo + alto) // 2
        if m**1000 > cota:
            alto = m
        else:
            bajo = m
    return bajo


def franja(mutante):
    n = 500_000_000
    inferior, superior, M, tope = [potencia(n, k) for k in (368, 369, 631, 110)]
    M //= 16
    primos = tuple(p for p in range(inferior + 1, superior + 1)
                   if all(p % l for l in range(2, isqrt(p) + 1)))
    exigir(primos == (1597, 1601, 1607, 1609, 1613, 1619, 1621), "extremos", primos)
    a = dict(zip(primos, (435, 583, 1058, 1326, 1421, 514, 1299)))
    # Bastan los puntos múltiples. Se generan una vez por pareja, sin ordenar.
    sitios = defaultdict(set)
    cruces = 0
    for p, q in combinations(primos, 2):
        c = a[p] + p * ((a[q]-a[p]) * pow(p, -1, q) % q)
        cantidad = len(range(c, n+1, p*q))
        exigir(abs(n - p*q*cantidad) < p*q, "resto chino", p, q, c)
        cruces += 2*cantidad
        for x in range(c, n+1, p*q):
            sitios[x].update((p, q))
    filas = {p: [] for p in primos}
    d = {x: len(s)-1 for x, s in sitios.items()}
    for x in sorted(sitios):
        exigir(sitios[x] == {p for p in primos if x % p == a[p]}, "sitio", x)
        for p in sitios[x]:
            filas[p].append(x)
    exigir(cruces == sum(h*(h+1) for h in d.values()), "normalización", cruces)
    marcas = {sigma: defaultdict(dict) for sigma in (-1, 1)}
    masa = Counter()
    extremos = completos = 0
    # T=1, alfa=1/1000. Se descarta el fragmento final. h admite empates.
    for p, fila in filas.items():
        largo = 1 + (n-a[p])//p
        i = 0
        for inicio in range(0, largo-8*M+1, 8*M):
            j = bisect_right(fila, a[p] + p*(inicio+8*M-1))
            bloque = fila[i:j]
            total = sum(d[x] for x in bloque)
            niveles = sorted((d[x] for x in bloque for _ in range(d[x])), reverse=True)
            h = niveles[(total-1)//1000]
            exigir(1000*sum(d[x] for x in bloque if d[x] > h) < total
                   <= 1000*sum(d[x] for x in bloque if d[x] >= h), "cuantil", p, inicio)
            for x in bloque:
                if h <= d[x] <= tope:
                    k = (x-a[p])//p
                    sigma = 1 if k-inicio < 4*M else -1
                    exigir(inicio <= k+sigma*2*M < inicio+8*M, "borde", p, x)
                    marcas[sigma][x][p] = h
                    masa[sigma] += d[x]
            completos += total
            i = j
        extremos += sum(d[x] for x in fila[i:])
    exigir(completos+extremos == cruces and extremos > 0, "extremos incompletos")
    signo = max(masa, key=masa.get)
    activas = marcas[signo]
    pares = sum(len(ps)*(len(ps)-1) for ps in activas.values())
    exigir(pares*cruces >= masa[signo]**2 - sum(d.values())*cruces, "Jensen")
    x0, r0 = 79_202_053, 26_357
    leyes = (1, 30)
    pruebas = Counter()
    con_mu = Counter()
    exito = Counter()
    propio = Counter()
    for x, ps in activas.items():
        if len(ps) < 2:
            continue
        llegadas = defaultdict(dict)
        for p, h in ps.items():
            f = filas[p]
            lo, hi = sorted((x+signo*p*(M+1), x+signo*p*2*M))
            for y in f[bisect_right(f, lo-1):bisect_right(f, hi)]:
                r = abs(y-x)//p
                exigir(M < r <= 2*M and x+signo*p*r == y, "paso", x, p, y)
                if (d[y] < h if mutante else d[y] <= h):
                    if sitios[y] & sitios[x] == {p}:
                        llegadas[r][p] = y
        for r, destinos in llegadas.items():
            if len(destinos) < 2:
                continue
            # Primero se pondera por mu, luego se quita un único divisor D*d.
            valor = sum(2*d[y]*d[z] for y, z in combinations(destinos.values(), 2)
                        if sitios[y].isdisjoint(sitios[z]))
            for mod in leyes:
                if gcd(mod, r) == 1:
                    con_mu[mod] += Fraction(valor, (d[x]+1)*d[x]) * Fraction((d[x]+1)*d[x], cruces)
                    if valor:
                        exito[mod] += d[x]*(d[x]+1)
                    if (x, r) == (x0, r0):
                        propio[mod] = valor
    for mod in leyes:
        exigir(propio[mod] == 8, "empate del cuantil", x0, r0, "peso", propio[mod],
               "esperado", 8)
    # Recuento independiente por parejas de ramas, sin formar mapas de pasos.
    malas = 0
    for x, ps in activas.items():
        for p, q in combinations(ps, 2):
            f = filas[p]
            for y in f:
                r = signo*((y-x)//p)
                if not M < r <= 2*M:
                    continue
                z = x + signo*q*r
                if z not in d or d[y] > ps[p] or d[z] > ps[q]:
                    continue
                if (sitios[x] & sitios[y] != {p} or sitios[x] & sitios[z] != {q}
                        or sitios[y] & sitios[z]):
                    malas += 1
                    exigir(any(r % t == 0 for t in sitios[x])
                           or any((p-q) % t == 0 for t in sitios[y] & sitios[z]),
                           "prohibición", x, p, q, r)
                    continue
                for mod in leyes:
                    if gcd(mod, r) == 1:
                        pruebas[mod] += 2*d[y]*d[z]
    resumen = []
    for mod in leyes:
        cantidad = sum(gcd(r, mod) == 1 for r in range(M+1, 2*M+1))
        exigir(pruebas[mod] == cruces*con_mu[mod] > 0, "medida de los pares", mod)
        resumen.append((cantidad, pruebas[mod], exito[mod]))
    return (len(sitios), cruces, sum(d.values()), extremos, masa[1], masa[-1],
            pares, malas, resumen)


def fourier():
    # En el ciclo primo de longitud L se usa Z[zeta_L], con la relación
    # 1+zeta+...+zeta^(L-1)=0. Se acumulan exponentes sin aproximar fases.
    L = 23
    p, q = 3, 5
    A = {0: 1, 1: -1, 2: -1, 3: 1}
    B = {i: (i % 3-1)*(1 + i % 4) for i in range(-2, 16)}
    C = {k: 2*(k % 3 == 2) + 5*(k % 7 == 4) - 1 for k in range(-1, 11)}
    nu = {3: -1, 4: 2}
    for j in A:
        for i in B:
            exigir(all(abs(i+(p-q)*j-k) < L for k in C), "vuelta en k")
            exigir(all(abs(i-q*j-s*r) < L for s in (-1,1) for r in nu), "vuelta en r")

    def dividir(fases, funcion, frecuencia):
        nuevo = Counter()
        for u, c in fases.items():
            if c:
                for i, d in funcion.items():
                    nuevo[(u+frecuencia*i) % L] += c*d
        return nuevo

    reales = []
    for sigma in (1, -1):
        total = sum(a*v*B.get(q*j+sigma*r, 0)*C.get(p*j+sigma*r, 0)
                    for j, a in A.items() for r, v in nu.items())
        polinomio = Counter()
        for alfa, beta in product(range(L), repeat=2):
            fase = {0: 1}
            for datos, frecuencia in ((nu, -beta), (A, (p-q)*alfa-q*sigma*beta),
                                      (C, -alfa), (B, alfa+sigma*beta)):
                fase = dividir(fase, datos, frecuencia)
            polinomio.update(fase)
        exigir(all(polinomio[0]-polinomio[i] == L*L*total for i in range(1, L)),
               "inversión doble", sigma, total)
        reales.append(total)
    exigir(reales[0] != reales[1] and all(reales), "signos indistintos", reales)
    return reales


def criba():
    # Cada patrón indica los primos que dividen la diferencia de desplazamientos.
    # Se suman residuos por número de divisores en ambas entradas, por bloque.
    bloques = ((17, 19, 23, 29), (2, 3, 5, 7, 11, 13))
    casos = []
    for bloque, k in zip(bloques, (2, 4)):
        opciones = []
        for divide in product((False, True), repeat=len(bloque)):
            cuentas = {(0, 0): 1}
            for p, mismo in zip(bloque, divide):
                siguiente = Counter()
                for (i, j), n in cuentas.items():
                    siguiente[i, j] += (p-(1 if mismo else 2))*n
                    if mismo:
                        siguiente[i+1, j+1] += n
                    else:
                        siguiente[i, j+1] += n
                        siguiente[i+1, j] += n
                cuentas = siguiente
            # Productos locales de G, U y el término de error de Bonferroni.
            g = u = eu = media = falta = 0
            for (i, j), n in cuentas.items():
                a = sum((-1)**s*comb(i, s) for s in range(k+1))
                b = sum((-1)**s*comb(j, s) for s in range(k+1))
                e = comb(i, k+1)
                exigir(a-e <= int(i == 0) <= a, "criba local", i, k)
                g += n*(i == j == 0)
                u += n*a*b
                eu += n*e*b
                media += n*a
                falta += n*e
            exigir(sum(cuentas.values()) == prod(bloque), "ley independiente")
            ideal = prod(p-(1 if f else 2) for p, f in zip(bloque, divide))
            exigir(ideal == g, "compatibilidad", bloque, divide)
            opciones.append((g, u, eu, media, falta, divide[0]))
        casos.append(opciones)
    periodo = prod(prod(b) for b in bloques)
    tam = prod(p-1 for b in bloques for p in b)
    minimo, pares, todos = periodo, 0, 0
    for (g, u, e, m, f, _), (h, v, t, l, j, par) in product(*casos):
        todos += 1
        exigir(99*tam <= 100*(m*l-f*l-m*j) <= 100*tam <= 100*m*l <= 101*tam,
               "cotas de una entrada", m, l, f, j)
        bajo, alto = u*v - 2*(e*v+u*t), u*v
        exigir(bajo <= g*h <= alto, "cotas de dos entradas", g*h, bajo, alto)
        if par:
            pares += 1
            minimo = min(minimo, bajo)
            exigir(2*bajo*periodo >= tam**2, "cota par", bajo)
        else:
            exigir(g*h == 0, "la paridad impide la doble criba")
    return todos, pares, Fraction(minimo*periodo, tam**2)


def caminos():
    # Caminos dentro de una fila con cómputo directo del número de intermediarios.
    clases = ((7, 2), (11, 4), (13, 1), (17, 7), (19, 3), (23, 9),
              (29, 0), (31, 5), (37, 14), (41, 12))

    def peso(i):
        return sum(i % p == a for p, a in clases)

    # A escala menor falla la existencia de un intermediario en el tramo prefijado.
    indice = 16*240 - 1 - 7
    prueba = [peso(indice-r) for r in range(301, 316) if gcd(r, 30) == 1]
    exigir(peso(indice) and prueba == [0]*4, "tramo corto de contraste", prueba)
    M = 480

    def paso(r):
        return M < abs(r) <= 2*M and gcd(r, 30) == 1

    d = {i: peso(i) for i in range(16*M)}
    cortos = largos = 0
    for sentido, inicio in ((1, 0), (-1, 16*M-1)):
        def punto(i):
            return inicio + sentido*i

        @cache
        def dos(i, j):
            return sum(d[punto(k)] for k in range(max(i, j)+M+1, min(i, j)+2*M+1)
                       if paso(k-i) and paso(k-j))

        for i, j in product(range(M//16), repeat=2):
            if (i-j) % 2 == 0:
                medida = dos(i, j)
                exigir(medida > 0, "ciclo de dos saltos", inicio, i, j)
                cortos += 1
            else:
                exigir(dos(i, j) == 0, "paridad", i, j)
                cuenta = sum(d[punto(k)]*d[punto(l)]*dos(k, l)*dos(l, j)
                             for k in range(i+20*M//16+1, i+21*M//16+1)
                             if paso(k-i) and d[punto(k)]
                             for l in range(i+10*M//16+1, i+11*M//16+1)
                             if not (l-j) % 2 and d[punto(l)])
                exigir(cuenta > 0, "cinco saltos", inicio, i, j)
                largos += 1
    return cortos, largos


def alterna(v, w):
    return sum(v[i]*w[i+1]-v[i+1]*w[i] for i in (0, 2, 4))


def tabla():
    # Se fija una raíz y se recorren por completo v_0 y f en cada sección de b_0.
    q = 5
    parametros = tuple(range(1, q))
    U, V, W = (4, 1, 3, 0, 4, 0), (3, 1, 2, 1, 0, 2), (4, 1, 3, 0, 1, 2)
    Y, Z = alterna(U, W), alterna(V, W)

    def codigo(t, u, v, w):
        return tuple((a+t*b+t*t*c) % q for a, b, c in zip(u, v, w))

    originales = {t: codigo(t, U, V, W) for t in parametros}
    hist = Counter()
    prohibidas = ordenadas = 0
    for b in ((0,)*6, (1, 0, 0, 0, 0, 0), (1, 2, 3, 4, 2, 3)):
        w = tuple((s+t) % q for s, t in zip(W, b))
        Lb = b[:5]+(-b[5],)
        restricciones = Counter()
        for libre in product(range(q), repeat=5):
            v0 = libre+(0,)
            parejas = []
            for t, a in originales.items():
                v = tuple((r+s+t*h) % q for r, s, h in zip(V, v0, Lb))
                u = tuple((r-t*(s-l)-t*t*h) % q for r, s, l, h in zip(U, v, V, b))
                exigir(u[5] == 0 and codigo(t, u, v, w) == a, "fila", b, libre, t)
                solicitud = (alterna(v, w)-Z-t*libre[0]) % q
                y = Y+alterna(a, b)-t*(solicitud+t*libre[0])
                exigir((y-alterna(u, w)) % q == 0, "ecuación de Y", t, libre)
                parejas.append((t, solicitud, u, v))
            por_f = Counter(s for _, s, _, _ in parejas)
            for f in range(q):
                n = por_f[f]
                hist[n] += 1
                ordenadas += n*(n-1)
                if n < 2:
                    continue
                exigir(n == q-1, "solo parte de las ramas", b, libre, f)
                restricciones[libre[1:]] += 1
                ramas = []
                admitida = True
                for t, _, u, v in parejas:
                    nuevos = {(a, codigo(a, u, v, w)) for a in parametros}
                    admitida &= (nuevos & set(originales.items())) == {(t, originales[t])}
                    admitida &= all(nuevos.isdisjoint(otra) for otra in ramas)
                    ramas.append(nuevos)
                prohibidas += int(not admitida)
        exigir(len(restricciones) == q**4 and set(restricciones.values()) == {1},
               "uniformidad de las dos formas", b)
    consultas = sum(hist.values())
    exigir(q*sum(i*m for i, m in hist.items()) == (q-1)*consultas
           and q*q*ordenadas == (q-1)*(q-2)*consultas
           and q*q*hist[q-1] == consultas and 0 < prohibidas < hist[q-1], "ley (18)")
    return consultas, hist[1], hist[q-1], ordenadas, prohibidas


def gram():
    # Gram completo a partir de llegadas. En la sección de y, W_5=1 y
    # V_2,...,V_5=0. Las cinco normales y el término independiente son libres.
    q, t, u = 3, 1, 2
    W6, C1 = 1, 2
    espacio = list(product(range(q), repeat=5))
    columnas = []
    planos = set()
    for a, b, c, d, e in espacio:
        for v in range(q):
            w = (a, b, c, d, 1, e)
            normal = (2*t+u+b, -a, d, -c, e)
            nivel = (-v+C1+t*a+2*e-W6) % q
            columnas.append((w, v, normal, nivel))
            planos.add((normal, nivel))
    exigir(len(planos) == q**6, "falta un plano")
    filas = []
    for x in espacio:
        aciertos = 0
        for j, (w, v, normal, nivel) in enumerate(columnas):
            # La segunda llegada respecto de la primera cambia V en
            # (u-t)L_0(W_y-W_x) y Z en (u-t)(v_0)_1.
            b = tuple(a-c for a, c in zip(w, x+(W6,)))
            v01 = v - (C1-(t+u)*x[0]) - t*b[0]
            segundo = (v01-alterna(b[:5]+(-b[5],), w)) % q
            exigir(segundo == (sum(l*z for l, z in zip(normal, x))-nivel) % q,
                   "hiperplano", x, w, v)
            if segundo == 0:
                aciertos |= 1 << j
        exigir(aciertos.bit_count() == q**5, "densidad de una fila", x)
        filas.append(aciertos)
    diagonales = 0
    for i, a in enumerate(filas):
        for j, b in enumerate(filas):
            valor = q*q*(a & b).bit_count() - q*(a.bit_count()+b.bit_count()) + len(columnas)
            exigir(valor == (q-1)*(i == j)*len(columnas), "Gram", i, j, valor)
            diagonales += int(valor > 0)
    return len(columnas), len(filas)**2, diagonales


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    print("CONTROL_OK", "franja", franja(bool(sys.argv[1:])), "Fourier", fourier(),
          "criba", criba(), "caminos", caminos(), "tabla", tabla(), "Gram", gram())
