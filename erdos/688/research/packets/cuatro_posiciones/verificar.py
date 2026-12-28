#!/usr/bin/env python3
"""B-355. Cuatro posiciones, criba y falsación del recorte inferior."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod
import sys


def comprobar(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(a, b):
    return [p for p in range(a + 1, b + 1)
            if p > 1 and all(p % d for d in range(2, isqrt(p) + 1))]


def clase(n, p, a):
    return range(1 + (a - 1) % p, n + 1, p)


def cruce(n, p, a, r, b):
    x = a + p * ((b - a) * pow(p, -1, r) % r)
    return clase(n, p * r, x)


def piso_potencia(n, a, b):
    objetivo = n**a
    lo, hi = 0, 1
    while hi**b <= objetivo:
        hi *= 2
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**b <= objetivo:
            lo = m
        else:
            hi = m
    return lo


def potencias():
    u, v, a, b = map(F, ('.3679', '.3682', '.583', '.590'))
    ell, h = a * (1 - v), b * (1 - u)
    km, kM = (1 - b) * (1 - v), 1 - u - ell
    w = (2 - 3 * b) * (1 - v)
    ga = (2 * b - 1) * (1 - u)
    rho, xi = 1 - 2 * h, 1 - 2 * h - ga
    comprobar(v < ell and h / ell - 1 < F('.0125') and 3*u > 1,
              "bandas originales")
    for p, q, r, s in product((u, v), (a, b), (a, b), (a, b)):
        m = 1 - p
        comprobar(ell <= m*q <= h and km <= m*(1-r) <= kM
                  and (s+r-1)*m <= ga and p+r*m < 2*h, "uniformidad", p, q, r, s)
    comprobar(F('.22') + 2*b - 1 == F('.40') and 2*F('.22') > 1-a
              and (3-4*b)*(1-v)-F('.38') == F('.024352'), "diagonal")
    comprobar((rho, xi, ga) == (F('.254122'), F('.140344'), F('.113778')),
              "presupuestos de rango")
    comprobar(rho+kM > rho+km == F(".513160") and rho+km-h == F(".140221")
              and xi+km == F(".399382") and xi+km-h == F(".026443")
              and rho+2*km == F(".772198") and rho+2*km-2*h == F(".026320")
              and F(".44")+rho+km < 1 and F(".44")+ga+xi+km < 1,
              "rangos por etiqueta")
    comprobar(v-rho == F(".114078") and h-(1-u)*(1+b-a)/2 == F(".05467665"),
              "compresión por filas")
    comprobar(v+h+kM < F('1.005') < 3*ell and v+h+kM-F('.44') < F('.566')
              and (F('.566')-km)/ell < F('.84'), "altura y factoriales")
    comprobar(F('4.1') / 80 < F('.052') and 18*F('4.1') / 80 < F('.95')
              and F('.44')+kM+ga-1 < -xi, "rectas y curvas")
    beta, eta, tau = F('.13'), F('.006'), F('.001')
    j = beta+1-u-2*ell
    ganancia = 1+2*km-v-beta-2*kM + 4*ell-3*(1-u)
    comprobar(beta < xi and beta > v+2*h-1 and 2*j < beta < ell
              and 1+beta < 4*u and beta+kM < 2*ell, "centro racional")
    comprobar(max(w, 2*eta+h-beta, kM+tau-eta) < km and 1+km > v+beta+2*kM
              and ganancia == F('.0694124'), "pares apartados y ciclos")
    return str(rho), str(xi), str(ganancia)


def verificar_cupos(m, primeros):
    for q, lista in sorted(primeros.items()):
        xs = [x for r, x in lista]
        rs = [r for r, x in lista]
        comprobar(len(set(xs)) == len(set(rs)) == len(lista), "salida repetida", q)
        cupo = m // (16*q)
        comprobar(len(lista) <= cupo, "cupo compartido", q, len(lista), ">", cupo)


def caminos(p, m, f, primeros, segundas, radio, prohibidos=None):
    """Cuadrado agrupado por (s,y) frente a la enumeración ordenada."""
    verificar_cupos(m, primeros)
    pago, diagonal, distintos = F(0), F(0), F(0)
    dobles = ciclos = 0
    por_residuo = Counter()
    normalizador = sum(F(m, q) for q in f)
    masa_f = sum(F(1, q) for q in f)
    for q, lista in primeros.items():
        por_s = defaultdict(list)
        for r, x in lista:
            for s, y in segundas[r]:
                if abs(x-y) <= radio*p*r or (prohibidos and (q, s) in prohibidos):
                    continue
                comprobar(s not in (q, r) and (y-x) % (p*r) == 0,
                          "segunda marca", p, q, r, s)
                por_s[s].append((r, x, y))
        sigma, lam = masa_f-F(1, q), F(m, q)
        a = b = c = valor = 0
        for s, viajes in por_s.items():
            pesos = Counter()
            for r, x, y in viajes:
                pesos[y] += r
                valor += r
            a += s * sum(pesos.values())**2
            b += s * sum(u*u for u in pesos.values())
            for (r, x, y), (t, z, w) in combinations(viajes, 2):
                comprobar(r != t and z != x, "primera repetida", p, q, s)
                if y == w:
                    dobles += 2
                    continue
                comprobar(len({p, q, r, t, s}) == 5 and len({x, y, z, w}) == 4,
                          "cuatro posiciones", p, q)
                i, ri = divmod(z-x, p*q)
                j, rj = divmod(w-y, p*s)
                d, e = (y-x)//(p*r), (w-z)//(p*t)
                comprobar(i*j and ri == rj == 0 and j*s == i*q+e*t-d*r
                          and min(abs(d), abs(e)) > radio, "desplazamientos", q, s)
                ciclos += 2
                c += 2*s*r*t
                por_residuo[p, q, s, r, t] += 2
        comprobar(a == b+c and valor**2 <= sigma*a, "cuadrado", p, q)
        pago += F(valor, m)
        diagonal += sigma*b/(m*m*lam)
        distintos += sigma*c/(m*m*lam)
    comprobar(pago**2 <= normalizador*(diagonal+distintos), "Cauchy ponderada", p)
    return pago, dobles, ciclos, por_residuo


def proyectar(p, vivos, sitios, z):
    # La recta pasa por una posición interior de dos progresiones distintas.
    if len(vivos) < 2:
        return 0
    marcas_miradas = 0
    for r, t in combinations(sorted(vivos), 2):
        x1, x2 = p*r, p*t
        i1, i2 = len(sitios[r])//2, len(sitios[t])//2
        y1, y2 = sitios[r][i1], sitios[t][i2]
        g = gcd(x2-x1, y2-y1)
        b, d = (y2-y1)//g, (x2-x1)//g
        a = d*y1-b*x1
        for etiqueta, i in ((r, i1), (t, i2)):
            x = p*etiqueta
            y = sitios[etiqueta][i]
            comprobar(d*y == a+b*x and gcd(b, d) == 1, "recta de la pareja")
            for q, u in vivos[etiqueta]:
                j = (u-y)//x
                if (b+j*d) % q:
                    c = (d*z[q]-a)*pow(b+j*d, -1, q) % q
                    comprobar(x % q == c and u == y+j*x, "predicción del producto")
                else:
                    comprobar((d*z[q]-a) % q == 0, "recta degenerada")
                marcas_miradas += 1
    return marcas_miradas


def anexo():
    # Misma instancia que lectura_compartidas350. Reconstrucción por CRT.
    n, pp = 1_300_000, (131, 137, 139)
    f = primos(250, 970)
    centro = 131*137*30
    z = {131: centro, 137: centro, 139: centro+11*131}
    for i, q in enumerate(f):
        if i < 49:
            r = (607, 613)[i % 2]
            xs = [x for x in clase(n, 131*r, centro) if x != centro]
            z[q] = xs[(i//2) % len(xs)]
        elif i < 59:
            z[q] = centro
        elif i < 75:
            z[q] = centro + 11*131
        elif i < 91:
            z[q] = centro + 257*131
        else:
            z[q] = 73*i*i + 18
    z[293] = centro
    z[857] = clase(n, 131*607, centro)[5]
    grados = Counter(x for q in f for x in clase(n, q, z[q]))
    h = {x for x, d in grados.items() if d**100 > n**19}
    comprobar(h == {539851, 572077}, "centros del anexo", h)
    ancho = piso_potencia(n, 145, 1000)
    comprobar(ancho == piso_potencia(n, 146, 1000) == 7, "ventana")
    ini = fin = minimas = dobles = ciclos = controles = 0
    for p in pp:
        m = len(clase(n, p, z[p]))
        sitios = {r: cruce(n, p, z[p], r, z[r]) for r in f}
        compras, vistos = [], set()
        for r in [607, 613] + [t for t in f if t not in (607, 613)]:
            if 16*r*len(vistos.intersection(sitios[r])) <= m:
                compras.append(r)
                vistos.update(sitios[r])
        comprobar(m*sum(F(1, r) for r in compras) <= 2*len(vistos), "masa terminal")
        vivas = {}
        for r in compras:
            lista = [(q, x) for x in sitios[r] if x not in h for q in f
                     if q != r and (x-z[q]) % q == 0]
            a, b = (1 << (i.bit_length()-1) for i in (p, r))
            k = (n+a*b-1)//(a*b)
            if r*len(lista) > m and len(lista)**200*a**59 <= k**100*n**59:
                vivas[r] = lista
        controles += proyectar(p, vivas, sitios, z)
        primeros, propios = defaultdict(list), defaultdict(list)
        for q in f:
            if q in compras or h.intersection(sitios[q]):
                continue
            opciones = {}
            for r in compras:
                t = (z[r]-sitios[q][0])*pow(p*q, -1, r) % r
                if t < len(sitios[q]):
                    opciones.setdefault(sitios[q][t], r)
            k = m // (16*q)
            comprobar(len(opciones) > k, "parada terminal", q)
            ini += k
            for x, r in list(opciones.items())[:k]:
                if r in vivas:
                    primeros[q].append((r, x))
                    propios[r].append((q, x))
                    fin += 1
        btotal = 0
        for r, lista in propios.items():
            bmin = min(sum(not (y <= x < y+ancho*p*r) for q, x in lista)
                       for y in sitios[r])
            minimas += bmin
            btotal += bmin
        pago, d, c, claves = caminos(p, m, f, primeros, vivas, (ancho-1)//2)
        propio = caminos(p, m, f, primeros, propios, (ancho-1)//2)[0]
        comprobar(btotal**2 <= propio*sum(F(m, r) for r in propios)
                  and propio <= pago, "ventanas con segundas propias", p)
        for (fila, q, s, r, t) in claves:
            comprobar((fila, q, s, {r, t}) == (131, 277, 857, {607, 613}),
                      "ciclo del anexo")
        dobles += d
        ciclos += c
    salida = ini, fin, minimas, dobles, ciclos
    comprobar(salida == (78, 31, 11, 18, 2), "reconstrucción del anexo", salida)
    comprobar(controles > 0, "ninguna recta")
    return salida, controles


def rango():
    # Ortogonalización racional, periodos completos y productos sin repetir.
    qs = (5, 7, 11, 13)
    indices = [(q, a) for q in qs for a in range(q)]
    lineas = [[int(a in {(j+j*j+t*a0) % q for t in range(2)})
               for q, a in indices] for j, a0 in ((2, 1), (3, 5), (5, 3))]
    lineas.append([i-j for i, j in zip(lineas[0], lineas[1])])

    def esc(f, g):
        return sum(F(i*j, q) for (q, _), i, j in zip(indices, f, g))

    base = []
    for fila in lineas:
        g = list(fila)
        for b in base:
            c = esc(g, b)/esc(b, b)
            g = [x-c*y for x, y in zip(g, b)]
        if any(g):
            base.append(g)
    comprobar(len(base) == 3 and all(esc(b, c) == 0 for b, c in combinations(base, 2)),
              "rango y pesos")
    n = prod(qs)
    xx = {p*r for p in primos(13, 30) for r in primos(30, 45)}
    izquierda = traza = F(0)
    for b in base:
        media = {q: sum(x for (p, _), x in zip(indices, b) if p == q)/F(q) for q in qs}
        bloques = {q: [x-media[q] for (p, _), x in zip(indices, b) if p == q] for q in qs}
        total = sum(sum(bloques[q][x % q] for q in qs)**2 for x in range(1, n+1))
        norma = esc(b, b)
        comprobar(total == n*(norma-sum(x*x for x in media.values())),
                  "energía exacta en periodo")
        traza += total/norma
    for x in sorted(xx):
        fila = lineas[x % len(lineas)]
        coste = esc(fila, fila)
        v = [q*int(x % q == a)-1 for q, a in indices]
        pr = sum(esc(v, b)**2/esc(b, b) for b in base)
        valor = esc(v, fila)
        comprobar(valor**2 <= coste*pr, "proyección puntual", x)
        izquierda += valor**2/coste
    comprobar(0 < izquierda <= traza <= len(base)*n, "traza")
    # El ejercicio con dos etiquetas usa una proyección independiente por par.
    # En cada pareja se elige un subespacio de dimensión uno.
    ponderado = suma = norma_pesos = F(0)
    pares = set()
    for x in sorted(xx):
        etiquetas = [i for i in range(3) if (x+i) % 4]
        l, k = len(etiquetas), (x % 5 + 2)**2
        norma_pesos += F(1, k)
        v = [q*int(x % q == a)-1 for q, a in indices]
        for i, j in product(etiquetas, repeat=2):
            pares.add((i, j))
            b = lineas[(i+2*j) % 3]
            valor, coste = esc(v, b), esc(b, b)
            suma += valor**2/coste
            ponderado += abs(valor)/F(l*isqrt(k))
    maximo = max(esc(t, t) for t in lineas[:3])
    comprobar(0 < ponderado**2 <= suma*maximo*norma_pesos
              and suma <= n*len(pares) and len(pares) == 9, "dos etiquetas")
    columnas = (47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107)
    choques = casillas({(p, r): columnas for p in (17, 19, 23, 29)
                       for r in (31, 37, 41, 43)})
    comprobar(choques == (214, 10, 2), "colisiones entre filas", choques)
    return n, len(base), len(xx), str(izquierda), len(pares), choques


def formas():
    cantidad = ceros = 0
    for d, b, j, k in product(range(1, 15), range(-9, 10), (-5, 0, 3), (3, 8, 15)):
        if gcd(b, d) != 1:
            continue
        valores = [abs(b+d*i) for i in range(j, j+k)]
        total = prod(x for x in valores if x)
        if 0 in valores:
            i = valores.index(0)
            comprobar(d == 1 and total == factorial(i)*factorial(k-i-1),
                      "pendiente nula", b, d)
            ceros += 1
        else:
            den = factorial(k)
            while gcd(den, d) != 1:
                den //= gcd(den, d)
            comprobar(total % den == 0, "factorial sin primos propios", b, d)
        cantidad += 1
    # Parábola singular en la reducción. En la recta retirada hay q raíces.
    retiradas = 0
    for q in (7, 11, 13, 17):
        for j in range(-4, 5):
            for z in range(q):
                raices = [x for x in range(q) if ((z-j*x-2)**2-17**2*x) % q == 0]
                if len(raices) > 2:
                    comprobar((q, j, z) == (17, 0, 2), "factor modular", q, j, z)
                    retiradas += 1
    comprobar(retiradas == 1 and ceros, "rectas que hay que apartar")
    return cantidad, ceros, retiradas


def casillas(propias):
    # Se conserva la etiqueta, no solo el residuo. Se comprueba (18).
    usos, pares = Counter(), set()
    por_fila = set()
    matrices = defaultdict(list)
    for (p, r), lista in propias.items():
        for s in lista:
            a = p*r % s
            comprobar(r < s and (p, s, a) not in por_fila, "inyectividad en fila")
            por_fila.add((p, s, a))
            usos[s, a] += 1
            matrices[s, a].append(p*r)
    for (s, a), xs in matrices.items():
        for x, y in combinations(sorted(xs), 2):
            comprobar(x != y and (x, y) not in pares and (y-x) % s == 0,
                      "dos coincidencias para un par de productos")
            pares.add((x, y))
    media = sum(F(1, s) for s, a in usos)
    cuadrado = sum(len(t)**2 for t in propias.values())
    tope = max(map(len, propias.values()))*max(s for s, a in usos)*max(usos.values())
    comprobar(cuadrado <= media*tope and
              len(pares)*2 == sum(d*(d-1) for d in usos.values()), "casillas")
    return len(usos), len(pares), max(usos.values())


def ejemplo(alterar):
    # Bandas de prueba. Un solo resto por primo para todas las filas.
    n, b = 5_400_000, 16
    pp = (101, 103, 107)
    f = primos(500, 970)
    radio = (piso_potencia(n, 145, 1000)-1)//2
    comprobar(radio == (piso_potencia(n, 146, 1000)-1)//2, "radio de prueba")
    etiquetas = range(1, b, 2)
    marcas = {a: Counter() for a in etiquetas}
    for p in pp:
        for r, q in combinations(f, 2):
            paso = p*r*q
            comprobar(paso > n and (b*n+b)//paso <= 3, "cociente único")
            for j in range(1, 4, 2):
                a = j*paso % b
                if j*paso-a <= b*n:
                    marcas[a][p, r, q] += 1
    a = max(etiquetas, key=lambda a: sum(marcas[a].values()))
    z = {r: -a*pow(b, -1, r) % r for r in (*pp, *f)}
    comprobar(pp[0]*prod(f[:3]) > b*n+a, "cuarta etiqueta")
    total = retiradas = lejos = rep = ciclos = comunes = 0
    propias = {}
    for p in pp:
        m = len(clase(n, p, z[p]))
        primero = defaultdict(list)
        segundo = defaultdict(list)
        for q in f:
            opciones = []
            for r in f:
                if r >= q:
                    break
                xs = cruce(n, p, z[p], r, z[r])
                ys = [x for x in xs if x % q == z[q]]
                comprobar(len(ys) == marcas[a][p, r, q], "CRT y producto", p, q, r)
                for x in ys:
                    j, resto = divmod(b*x+a, p*q*r)
                    comprobar(0 < j <= 3 and resto == 0 and j % 2, "multiplicador")
                    opciones.append((r, x))
            cap = m // (16*q)
            # La mutación cobra el cupo de nuevo para cada auxiliar.
            elegidas = opciones[:cap] if not alterar else opciones*int(cap > 0)
            primero[q].extend(elegidas)
            for r, x in elegidas:
                segundo[r].append((q, x))
            total += len(elegidas)
        verificar_cupos(m, primero)
        for r in f:
            xs = cruce(n, p, z[p], r, z[r])
            mult = Counter(x for x in xs for q in f if r != q and x % q == z[q])
            c, resto = divmod(b*xs[0]+a, p*r)
            comprobar(resto == 0 and 1 <= c < b and
                      all((c+b*i) % q == 0 for i, x in enumerate(xs) for q in f
                          if q != r and x % q == z[q]), "rectas del ejemplo", p, r)
            comprobar(xs[0] not in mult and max(mult.values(), default=0) <= 1
                      and r*sum(mult.values()) <= m, "corte inferior", p, r)
        grados = Counter()
        for r, lista in segundo.items():
            propias[p, r] = [q for q, x in lista]
            for (q, x), (s, y) in product(lista, repeat=2):
                if abs(x-y) > radio*p*r:
                    grados[q, s] += 1
        vetos = {(q, max((s for s in f if s != q), key=lambda s: grados[q, s]))
                 for q in f}
        agrupado = Counter()
        cocientes = {}
        for r, lista in segundo.items():
            for (q, x), (s, y) in product(lista, repeat=2):
                if abs(x-y) <= radio*p*r:
                    continue
                lejos += 1
                j, k = (b*x+a)//(p*q*r), (b*y+a)//(p*s*r)
                coc = F(j, k)
                comprobar(cocientes.setdefault((q, s), coc) == coc,
                          "cocientes incompatibles", q, s)
                if (q, s) in vetos:
                    retiradas += 1
                else:
                    agrupado[r % b, q, s] += 1
        _, diag, todos, datos = caminos(p, m, f, primero, segundo, radio, vetos)
        rep += diag
        ciclos += todos
        comunes += sum(t*(t-1) for t in agrupado.values())
        comprobar(sum(t*(t-1) for t in agrupado.values())
                  == sum(num for (_, _, _, r, v), num in datos.items() if (r-v) % b == 0),
                  "agrupación de auxiliares", p)
    cuentas = [sum(t.values()) for t in marcas.values()]
    comprobar(cuentas == [838, 820, 847, 853, 862, 856, 822, 818] and rep == 0
              and ciclos >= comunes > 0 and lejos > retiradas > 0, "falsación", cuentas)
    return a, total, lejos, retiradas, ciclos, comunes, casillas(propias)


def main():
    if sys.argv[1:] not in ([], ['--self-test']):
        raise SystemExit("uso: python3 verificar.py [--self-test]")
    print("CONTROL_OK", potencias(), anexo(), rango(), formas(), ejemplo(bool(sys.argv[1:])))


if __name__ == "__main__":
    main()
