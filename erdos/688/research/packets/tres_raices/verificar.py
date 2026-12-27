#!/usr/bin/env python3
"""B-269. Controles enteros de réplicas, raíces y tres sumandos."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import isqrt, prod


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def autocorrelacion(v):
    c = Counter()
    for i, a in v.items():
        for j, b in v.items():
            c[j-i] += a*b
    return c


def convolucion(a, b):
    c = Counter()
    for x, u in a.items():
        for y, v in b.items():
            c[x+y] += u*v
    return c


def replicas(mutante):
    n = 313
    a, b = (7, 11, 13, 17, 19), (23, 29, 31, 37, 41)
    s = sum(Q(1, r) for r in b)
    casos = crecen = bajan = recortes = 0
    for j in range(9):
        clases = {r: (1+j*(r//3)) % r for r in a+b}
        filas = {r: [x for x in range(1, n+1) if x % r == clases[r]]
                 for r in a+b}
        grado = Counter(x for r in a+b for x in filas[r])
        db = Counter(x for r in b for x in filas[r])
        for q in a:
            # Fila q en coordenada de índice. Se quita el denominador de D_B-s_B.
            e0 = {i: db[x]*s.denominator-s.numerator for i, x in enumerate(filas[q])}
            for tope in (3, 10):
                e = {i: e0[i] if grado[x] <= tope else -s.numerator
                     for i, x in enumerate(filas[q])}
                c, c0 = autocorrelacion(e), autocorrelacion(e0)
                perdida = sum(abs(e[i]-e0[i]) for i in e)
                recortes += int(perdida > 0)
                check(sum(abs(c[k]-c0[k]) for k in c) <=
                      perdida*sum(abs(e[i])+abs(e0[i]) for i in e), "cola", j, q)
                for p in a:
                    if p == q:
                        continue
                    u = {x: 1+db[x]*(grado[x] <= tope) for x in filas[p]}
                    v = {x: e[i] for i, x in enumerate(filas[q])}
                    conv = convolucion(u, v)
                    directo = sum(t*t for t in conv.values())
                    cp = autocorrelacion(u)
                    # Integrar el producto de los cuadrados equivale a conservar
                    # todos los retardos de q cuyo índice es múltiplo de p.
                    retenidos = [k for k in c if k % p == 0]
                    plegado = sum(cp[q*k]*c[k] for k in retenidos)
                    check(plegado == directo, "réplicas", "p", p, "q", q,
                          "directo", directo, "plegado", plegado)
                    diagonal = cp[0]*c[0]
                    cotados = [0] if mutante else retenidos
                    cota = cp[0]*sum(abs(c[k]) for k in cotados)
                    check(directo <= cota, "cota por réplicas", "p", p, "q", q,
                          "directo", directo, "cota", cota)
                    crecen += int(directo > diagonal)
                    bajan += int(directo < diagonal)
                    casos += 1
    check(crecen and bajan and recortes, "faltan signos o recortes")
    return casos, crecen, bajan, recortes


def potencia_entera(n, a, b):
    meta = n**a
    lo, hi = 0, 1 << ((meta.bit_length()+b-1)//b)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**b <= meta:
            lo = mid
        else:
            hi = mid
    check(lo**b <= meta < (lo+1)**b, "extremo", n, a, b)
    return lo


def crt(primos, clases):
    x, m = 0, 1
    for p in primos:
        x += m*((clases[p]-x)*pow(m, -1, p) % p)
        m *= p
    sitio = x or m
    check(1 <= sitio <= m and all(sitio % p == clases[p] for p in primos),
          "crt", primos)
    return sitio


def sitios(n, a, b, clases, tope):
    raices = {crt(t, clases) for t in combinations(a, 3)}
    raices = {x: tuple(p for p in a if x % p == clases[p])
              for x in sorted(raices) if x <= n}
    filas, eliminados = {}, set()
    for p in a:
        puntos = {crt((p, q, r), clases) for q, r in combinations(b, 2)}
        filas[p] = {}
        for y in puntos:
            if y > n:
                continue
            da = sum(y % t == clases[t] for t in a)
            db = sum(y % t == clases[t] for t in b)
            check(da and db >= 2, "soporte")
            if da+db <= tope:
                filas[p][y] = db-1
            else:
                eliminados.add(y)
    return raices, filas, eliminados


def transferencia(n, a, raices, filas, elegir):
    # F = s_B f_* y V es una prueba no negativa de los objetivos parciales.
    def prueba(p, q, t):
        return abs((11*t+7*p-3*q) % 13-6)

    def m2(p):
        return Q(p*sum(v*v for v in filas[p].values()), n)

    directo = via_pares = diagonal = por_raiz = Q(0)
    choques = reusos = cantidad = 0
    for p, q in permutations(a, 2):
        k = Q(n, p*q)
        vistos, columnas = set(), []
        for x, lista in raices.items():
            if p not in lista or q not in lista:
                continue
            g = len(lista)-2
            for r in lista:
                if r in (p, q):
                    continue
                check(r not in vistos, "tercera etiqueta repetida", x, p, q, r)
                vistos.add(r)
                d = elegir(x, p, q, r)
                cant = sum(f*prueba(p, q, d-y) for y, f in filas[r].items())
                directo += Q(cant*r, g*n*n)
                col = {d-y: Q(r*f, g)/k for y, f in filas[r].items()}
                columnas.append(col)
                diagonal += (1+m2(p))*Q(r, g*g)*m2(r)/(k*k*p*q)
                cantidad += 1
        w = Counter()
        for col in columnas:
            w.update(col)
        via_pares += sum((z*prueba(p, q, t) for t, z in w.items()), Q(0))/(n*p*q)
        cruzado = Q(0)
        for col, otra in combinations(columnas, 2):
            comun = col.keys() & otra.keys()
            choques += len(comun)
            cruzado += sum((col[t]*otra[t] for t in comun), Q(0))
        reusos += int(len(columnas) >= 2)
        coste = sum((z*z for z in w.values()), Q(0))
        diag = sum((z*z for col in columnas for z in col.values()), Q(0))
        check(coste == diag+2*cruzado, "diagonal y cruces", p, q)
        por_raiz += (1+m2(p))*diag/(n*p*q)
    check(via_pares == directo and directo > 0, "ley de raíz", via_pares, directo)
    check(diagonal == por_raiz, "normalización diagonal")
    check(cantidad == sum(len(v)*(len(v)-1)*(len(v)-2) for v in raices.values()),
          "ternas")
    return cantidad, reusos, choques


def tres_focos(n, a, b, tope):
    centros = (47*n//100, 52*n//100, 51*n//100)
    check(sum(centros) == 3*n//2, "objetivo fijo")
    grupos = (a[:3], a[3:6], a[6:])
    otros = (b[:6], b[6:12], b[12:])
    clases = {p: y % p for y, ga, gb in zip(centros, grupos, otros) for p in ga+gb}
    sb = sum(Q(1, r) for r in b)
    db = tuple(sum(y % r == clases[r] for r in b) for y in centros)
    check(min(db) > tope, "focos sin recortar")
    muestras = []
    for terna in product(*grupos):
        x = crt(terna, clases)
        if x in centros or x > n:
            continue
        grado = sum(x % p == clases[p] for p in a)
        check(3 <= grado <= 6, "raíz de tres grupos")
        muestra = Q(prod(terna)*prod(db), n*n) / sb**3
        muestras.append(muestra)
    check(len(muestras) > 1 and min(muestras) > 11, "focos insuficientes")
    return len(muestras), int(min(muestras)*1000), int(max(muestras)*1000)


def banda():
    n = 10**12
    lo = potencia_entera(n, 46, 125)
    hi = potencia_entera(n, 921, 2500)
    tope = potencia_entera(n, 3, 50)
    primos = tuple(r for r in range(lo+1, hi+1)
                   if all(r % t for t in range(2, isqrt(r)+1)))
    check(len(primos) == 29 and prod(primos[:3]) > n, "banda")
    a, b = primos[:10], primos[10:]
    p, q, r = a[:3]
    x = n//2
    x1, x2, x3 = (x+j*p*q for j in (1, -2, 3))
    t = (-p*pow(q, -1, r)) % r
    destinos = (x+p, x+q*t, x-p-q*t)
    check(sum(destinos) == 3*x and len(set(destinos+(x,))) == 4, "salidas")
    centros_a = (x,)*3+(x1,)+(x2,)*2+(x3,)*4
    centros_b = ((x,)*2+(x1,)*2+(x2,)*2+(x3,)*3
                 + tuple(y for y in destinos+(x1+p*2, x2+a[4]*5) for _ in range(2)))
    clases = {s: y % s for s, y in zip(primos, centros_a+centros_b, strict=True)}
    raices, filas, borrados = sitios(n, a, b, clases, tope)
    check(x in raices and x1 in raices and x2 in borrados and x3 in borrados,
          "grados de prueba")
    check(all(y in filas[s] for y, s in zip(destinos, a)), "terna no trivial")
    comparaciones = extra = 0
    for raiz, lista in raices.items():
        for i, j, k in permutations(lista, 3):
            primera = convolucion(filas[i], filas[j])
            completa = convolucion(primera, filas[k])
            tres = Counter()
            for u, v, w in product(filas[i], filas[j], filas[k]):
                tres[u+v+w] += filas[i][u]*filas[j][v]*filas[k][w]
            check(tres == completa, "cuenta ordenada", raiz, i, j, k)
            repetida = convolucion(convolucion(filas[i], filas[i]), filas[j])
            restringida = {z: f for z, f in filas[j].items() if z % i == clases[i]}
            reducida = convolucion(convolucion(filas[i], filas[i]), restringida)
            for d, peso in repetida.items():
                if (d-3*raiz) % i == 0:
                    check(peso == reducida[d], "congruencia repetida")
            falsa = convolucion(primera, {z: f for z, f in filas[k].items()
                                          if z % i == clases[i]})
            extra += int(tres[3*raiz] > falsa[3*raiz])
            comparaciones += 1
    check(extra > 0, "misma congruencia en tres filas")
    centrada = transferencia(n, a, raices, filas, lambda z, i, j, k: 3*z)

    def alinear(z, i, j, k):
        return 2*x+min(filas[k], default=z)

    alineada = transferencia(n, a, raices, filas, alinear)
    check(alineada[2] > centrada[2], "objetivos adaptados")
    return (lo, hi, tope, len(raices), len(borrados), comparaciones, extra,
            centrada, alineada, tres_focos(n, a, b, tope))


def limites():
    u = Q(46, 125)
    cuenta = 0
    for v in [Q(i, 100000) for i in range(36801, 37500)] + [Q(7, 19)]:
        h, m, tau = 3*v-1, 1-2*v, 3-8*v
        k = Q(5, 2)*h-m
        check(h-u < h/2-m and tau > 0, "cotas de frecuencias", v)
        check((k <= 0) == (v <= Q(7, 19)), "cambio de signo", v)
        for gamma in (h/2, m/4):
            check(h+2*gamma-m < 0, "fuera de diagonal", v)
            check(h/2-m+2*h-k == 0 and h/2-m+h+tau+h/2 == 0,
                  "exponentes críticos", v)
            check(v+3*gamma < 1 and 2-3*v-3*gamma > 0, "degeneradas")
            cuenta += 1
    return cuenta


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        grados = limites()
        aritmetica = banda()
        energia = replicas(args.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    if args.self_test:
        print("Mutación no detectada")
        return 1
    print("CONTROL_OK", "límites", grados, "banda", aritmetica, "réplicas", energia)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
