#!/usr/bin/env python3
"""B-338. Contrastes exactos independientes en ciclos y productos finitos."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import gcd, isqrt, lcm


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def cotas_exp(x):
    exigir(0 < x <= 2, "argumento de exp")
    total = termino = Q(1)
    for k in range(1, 26):
        termino *= x / k
        total += termino
    return total, total + termino * x / (26 - x)


def margenes():
    # Comparamos exponenciales de racionales. No se evalúan logaritmos.
    valor = Q(10, 9) * Q(35, 32)**7 * Q(15, 16)**9
    t, u = 21685562321, 21679025695
    base = 10**12
    exigir(cotas_exp(Q(7*t, base))[1] < valor < cotas_exp(Q(7*(t+1), base))[0],
           "integral de los dos tramos")
    exigir(cotas_exp(1 + Q(u, base))[1] < Q(100000, 35999)
           < cotas_exp(1 + Q(u+1, base))[0], "coste al bajar el corte")
    # Exponentes respecto de N en (10) y de m en (19).
    d, k, z = Q(1, 50000), Q(1, 10**6), Q(1, 40000)
    exigir(min(2*z-d-k, d-k) > Q(1, 100000), "dos tamaños de divisor")
    a, v, b = Q(51, 50), Q(1, 2500), Q(1, 40)
    ganancia = (b*(4-Q(29, 10)-a)-2*v)/4
    exigir(min(ganancia, b*(a-1)) == Q(3, 10000) > Q(1, 5000) and b*a > 2*v,
           "amplificación")
    return t-u-1


def traslaciones():
    # Tras escalar por p^(-1), recorremos q/p y todos los orígenes relativos.
    casos = saltos = 0
    for h in range(4, 27):
        for k in range(3, h):
            r = (k+1)//2
            t = range(1-r, r)
            for s in range(h):
                if gcd(s, h) != 1:
                    continue
                comunes = Counter((i-j*s) % h for i in range(k) for j in range(k))
                pares = sum((u-v*s) % h == 0 for u in range(1, k)
                            for v in range(1-k, k) if v)
                exigir(max(comunes.values()) <= 1+pares, "ancla", h, k, s)
                saltos += int(pares == 0)
                c = Counter()
                for i, j in product(t, repeat=2):
                    c[(i-j*s) % h] += (r-abs(i)) * (r-abs(j))
                exigir(c[0] == max(c.values()), "centros triangulares", h, k, s)
                casos += h
    exigir(saltos > 0, "caso sin diferencia común")
    exigir({(1+67*i) % 320 for i in range(4)} & {(1+71*i) % 320 for i in range(4)}
           == {1} and all((67*i-71*j) % 320 != 0 for i in range(1, 4)
                         for j in range(-3, 4) if j), "frontera de cinco cuadrados")
    return casos, saltos


def suma(exponentes):
    """Suma de potencias de i, con None para cero."""
    c = Counter(exponentes)
    return c[0]-c[2], c[1]-c[3]


def giro(v, k):
    x, y = v
    return ((x, y), (-y, x), (-x, -y), (y, -x))[k % 4]


def norma(exponentes):
    x, y = suma(exponentes)
    return x*x + y*y


@lru_cache(maxsize=None)
def dual(m):
    # Todas las unidades de módulo 240 y su dual mediante C2 x C4 x C2 x C4.
    exigir(240 % m == 0, "módulo del dual")
    datos = list(product(range(2), range(4), range(2), range(4)))
    unidades = [x for x in range(240) if gcd(x, 240) == 1]
    por_crt = {(x % 16, x % 3, x % 5): x for x in unidades}
    bases = {z: por_crt[(-1)**z[0] * 3**z[1] % 16, (-1)**z[2] % 3,
                        2**z[3] % 5] for z in datos}
    lista = []
    for a, b, c, d in datos:
        chi = [None] * m
        for (i, j, k, l), x in bases.items():
            valor = (2*a*i + b*j + 2*c*k + d*l) % 4
            if chi[x % m] not in (None, valor):
                break
            chi[x % m] = valor
        else:
            lista.append(tuple(chi))
    exigir(len(set(lista)) == len(lista) == sum(gcd(x, m) == 1 for x in range(m)),
           "tamaño del dual", m)
    return lista


def estratos(h, pasos, indices, mutar=False):
    # Las repeticiones representan pesos enteros. Comparamos el cuadrado
    # directo con todas las frecuencias, incluidas las inducidas.
    cuentas = Counter(t*p % h for t in indices for p in pasos)
    total = len(indices)*len(pasos)
    directo = Q(h*sum(x*x for x in cuentas.values()), total**2)-1
    principal = resto = Q(0)
    for d in divisores(h):
        m = h//d
        caracteres = dual(m)
        phi = len(caracteres)
        js = [t//d for t in indices if t % d == 0]
        masa = sum(gcd(j, m) == 1 for j in js)
        principal += Q(h, phi)*(Q(masa, len(indices))-Q(phi, h))**2
        if mutar and d > 1:
            continue
        for chi in caracteres[1:]:
            a = norma(chi[p % m] for p in pasos)
            b = norma(chi[j % m] for j in js)
            resto += Q(h*a*b, phi*total**2)
    exigir(principal + resto == directo, "estratos", h, principal+resto, directo)
    return directo


def proyecciones(mutar):
    p = [67, 71, 73]
    e = estratos(12, p, [1, 2, 3], mutar)
    exigir(e == Q(25, 27), "ejemplo compacto", e)
    casos = 0
    for n, k in ((8, 4), (13, 9), (15, 10), (28, 19)):
        ps = [q for q in range(n*n+1, n**3//k+1)
              if all(q % j for j in range(2, isqrt(q)+1))]
        pasos = ps + ps[::3]
        exigir(pasos and all(gcd(q, 240) == 1 and q*k <= n**3 for q in pasos), "filas")
        r = (k+1)//2
        positivos = [i-j for i in range(r) for j in range(i)]
        for h in divisores(240):
            eu = estratos(h, pasos, range(1, k))
            et = estratos(h, pasos, positivos)
            c = Counter((p*t) % h for p in pasos for t in positivos)
            c0 = r*len(pasos)
            centro = [c[x]+c[-x % h]+(c0 if not x else 0) for x in range(h)]
            calculo = Q(h*sum(x*x for x in centro), (len(pasos)*r*r)**2)
            mezcla = Q(h, r*r) + Q((r-1)**2, r*r)*(1+et)
            cruce = Q(4*h*c0*c[0], (len(pasos)*r*r)**2)
            exigir(calculo <= mezcla+cruce and eu >= 0, "átomo", h, n, k)
            exigir(bool(cruce) == (h < r), "múltiplos del período", h, r)
            casos += 2
    return casos, e


def potencias():
    # Caracteres primitivos escritos como exponentes de una raíz de orden o.
    estacionarios = cancelaciones = polinomios = 0
    probados = set()
    for p, l in ((2, 2), (2, 3), (2, 6), (3, 2), (3, 3), (3, 4), (5, 3), (7, 2)):
        m, r = p**l, l//2
        q = p**r
        if q not in probados:
            probados.add(q)
            salto = p**((r+1)//2)
            for a, b, c in product(range(q), repeat=3):
                if gcd(a, b, c, p) == 1:
                    clases = {x % salto for x in range(q) if (a*x*x+b*x+c) % q == 0}
                    exigir(len(clases) <= 2, "raíces", q, a, b, c)
                    polinomios += 1
        if p == 2:
            o = max(2, m//4)
            chi = {s*pow(5, j, m) % m: (j+(s < 0)*(o//2)) % o
                   for s in (1, -1) for j in range(m//4)}
        else:
            o = m-m//p
            g = 3 if p == 7 else 2
            chi = {pow(g, j, m): j for j in range(o)}
        exigir(len(chi) == m-m//p and chi[1+m//p] != 0, "primitividad", m)
        for b in ((0, 0, 2, 4), (0, 2, 4, 6), (1, 3, 3, 7), (0, 1, 2, 3), (1, 1, 2, 3)):
            for x in range(m//q):
                if any((x+y) % p == 0 for y in b):
                    continue
                a0, a1, a2, a3 = [x+y for y in b]
                R = (a0+a1)*a2*a3-(a2+a3)*a0*a1
                valores = Counter()
                for z in range(0, m, m//q):
                    i, j, k, t = (chi[(x+y+z) % m] for y in b)
                    valores[(i+j-k-t) % o] += 1
                if R % q:
                    paso = o//len(valores)
                    exigir(len(valores) > 1 and len(set(valores.values())) == 1
                           and len({j % paso for j in valores}) == 1 and o % len(valores) == 0,
                           "órbita no estacionaria", m, x, b)
                    cancelaciones += 1
                else:
                    exigir(len(valores) == 1, "órbita estacionaria", m, x, b)
                    estacionarios += 1
    exigir(estacionarios*cancelaciones > 0, "órbitas de los dos tipos")
    return polinomios, estacionarios, cancelaciones


def polo(p, j):
    # Carácter de orden cuatro. Comparamos las sumas complejas mismas.
    g = next(a for a in range(2, p) if len({pow(a, k, p) for k in range(p-1)}) == p-1)
    chi = {pow(g, k, p): k % 4 for k in range(p-1)}
    f = [suma((chi[y*(y-1) % p]-chi[(y-t) % p]) % 4
              for y in range(2, p) if y != t) for t in range(p)]
    jacobi = norma(chi[y*(1-y) % p] for y in range(2, p))
    exigir(jacobi == p and sum(a*a+b*b for a, b in f) == p*(p-2)-jacobi,
           "segundo momento", p)
    polos = {}
    for b in permutations(range(j), 4):
        i, k, l, h = b
        u, v, w = k-i, l-i, h-i
        razon = Q(v*(u-w), w*(u-v))
        a, c = razon.numerator, razon.denominator
        t = c * pow(c-a, -1, p) % p
        infinito = (u-v)*pow(u, -1, p) % p
        factor = (infinito-t)*pow(infinito*(infinito-1), -1, p) % p
        valor = suma((chi[(z-i)*(z-k) % p]-chi[(z-l)*(z-h) % p]) % 4
                     for z in range(p) if z not in b)
        exigir((valor[0]+1, valor[1]) == giro(f[t], chi[factor]), "punto omitido", b, p)
        polos[razon] = t
    return polos


def razones():
    a, b = polo(101, 8), polo(113, 8)
    imagen = {(a[r], b[r]) for r in a}
    exigir(len(set(a.values())) < len(a) == len(imagen), "colisión en un solo factor")
    return len(a), len(set(a.values())), len(imagen)


def mobius(d):
    # Sólo se usa en los divisores de 240.
    return 0 if d % 4 == 0 else (-1)**sum(d % p == 0 for p in (2, 3, 5))


def conductores():
    m = 240
    ds = divisores(m)
    pruebas = 0
    primitiva = None
    for chi in dual(m)[1:]:
        r, prim = next((r, c) for r in ds for c in dual(r)
                       if all(u is None or u == c[x % r] for x, u in enumerate(chi)))
        exigir(r > 1, "conductor", r)
        terminos = [(d, prim[d % r] + 2*(mobius(d) < 0)) for d in ds
                    if mobius(d) and prim[d % r] is not None]
        prefijos = [suma(prim[x % r] for x in range(1, k+1)) for k in range(m+1)]
        for k in range(m+1):
            pares = [giro(prefijos[k//d], ex) for d, ex in terminos]
            exigir(tuple(map(sum, zip(*pares))) == suma(chi[x % m] for x in range(1, k+1)),
                   "inclusión y exclusión", r, k)
            pruebas += 1
        if r == m:
            for t in range(m):
                corr = suma((chi[(x+t) % m]-chi[x]) % 4 for x in range(m)
                            if chi[x] is not None and chi[(x+t) % m] is not None)
                ramanujan = sum(d*mobius(m//d) for d in ds if t % d == 0)
                exigir(corr == (ramanujan, 0), "completado", t)
            primitiva = chi
    # Miniatura de la amplificación con parámetros finitos elegidos aparte.
    exigir(primitiva is not None, "carácter de conductor 240")
    a, v, j = 7, 15, 3
    pares = [(u, t) for u in range(1, a+1) if gcd(u, m) == 1 for t in range(1, v+1)]
    w = Counter(t*pow(u, -1, m) % m for u, t in pares)
    cuadrado = sum(z*z for z in w.values())
    exigir(cuadrado == sum(t*y == u*s for (u, t), (y, s) in product(pares, repeat=2)),
           "igualdad entera")
    exigir(15*17 != 15 and (15*17-15) % m == 0 and gcd(17, m) == 1, "caso con vuelta")
    momento = sum(norma(primitiva[(x+b) % m] for b in range(1, j+1))**2 for x in range(m))
    cuarto = norma(primitiva[(t+u*b) % m] for u, t in pares for b in range(1, j+1))**2
    exigir(cuarto <= len(pares)**2 * cuadrado * momento, "Hölder")
    return pruebas, cuadrado, momento


def mascaras():
    m = 1000
    puntos = [((q % 7)+1)+i*q for q in (101, 103, 107, 109, 113, 127) for i in range(5)]
    a, b = 40, 100
    c = Counter(x % a for x in puntos)
    d = Counter(x % b for x in puntos)
    cuenta = sum(x % a in c and x % b in d for x in range(1, m+1))
    e = Q(a*sum(z*z for z in c.values()), len(puntos)**2)
    f = Q(b*sum(z*z for z in d.values()), len(puntos)**2)
    exigir(cuenta*e*f >= m, "intersección")
    # Con sólo un testigo en 6, H1=2, H2=3, la cuenta exacta falla en [1,8].
    exigir(sum(x % 2 == x % 3 == 0 for x in range(1, 9))*2*3 < 8, "recorte")
    # M=25^3, L=16620. La primera máscara lee solamente un bit módulo 4.
    m = 25**3
    h = (554, 12, 15)
    l = lcm(*h)
    exigir(m < l <= 2*m and max(h) <= 25**2, "cotas de los períodos")
    coef = {d: (l//d)*pow(l//d, -1, d) for d in (4, 3, 5, 277)}
    arcos = Counter()
    exteriores = set()
    for x in range(l):
        digitos = (x % 2, x % 4 - x % 2, x % 3, x % 5, x % 277)
        trozos = [y*coef[d] % l for y, d in zip(digitos, (4, 4, 3, 5, 277))]
        exigir(sum(trozos) % l == x, "fase", x)
        for t, indices in zip(h, ((0, 4), (0, 1, 2), (2, 3))):
            exigir((sum(trozos[i] for i in indices)-x) % t == 0, "lectura parcial", t, x)
        clave = tuple(160*y//l for y in trozos)
        if m <= 8*x <= 7*m:
            arcos[clave] += 1
        if not 1 <= x <= m:
            exteriores.add(clave)
    exigir(max(arcos.values()) > 1 and exteriores.isdisjoint(arcos), "arcos de borde")
    # (15) puede fallar antes de refinar las etiquetas por debajo de S.
    triples = list(product(range(2), repeat=3))
    f = [x == y for x, y, z in triples]
    condicion = [x == z and y == z for x, y, z in triples]
    correlacion = sum((2*u-1)*v for u, v in zip(f, condicion))
    exigir(Q(correlacion, 2*len(triples)) == Q(1, 8), "sin refinar")
    return cuenta, len(arcos), max(arcos.values())


def principal():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true")
    casos, prueba = proyecciones(cli.parse_args().self_test)
    print("CONTROL_OK", casos, prueba, traslaciones(), potencias(), razones(),
          conductores(), mascaras(), margenes())


if __name__ == "__main__":
    principal()
