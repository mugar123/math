#!/usr/bin/env python3
"""B-261. Contrastes enteros de las palabras, la criba y el modelo por bloques."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, isqrt


class Fallo(Exception):
    pass


def comprobar(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def primo(x):
    return x >= 2 and all(x % t for t in range(2, isqrt(x) + 1))


def potencias():
    u, v, b, r, z, j, l, xi = (F(t, 1000) for t in
                              (368, 370, 550, 160, 730, 50, 90, 25))
    e_inferior = sum(F(1, factorial(a)) for a in range(7))
    e_superior = e_inferior + F(8, 7 * factorial(7))
    comprobar(1 / e_inferior < u < v and e_superior < F(11, 4), "corte")
    comprobar(1 + F(3, 5) + F(9, 50) > F(7, 4), "activos")
    m = 3*v - 1
    margen = (b-r, z-b-r, 2*u-z, b-m-v, F(1, 2)-m-v, 2*u-b-j-l,
              z-(2*v+j-l), z-2*v+xi, z-2*v+j-xi, z-2*v+r-l)
    comprobar(min(margen) > 0, "potencias", margen)
    return str(m), str(min(margen))


def trasladar(mascara, h, total):
    """Máscara en x de la condición en x+h, con x en el intervalo."""
    return mascara >> h if h >= 0 else (mascara << (-h)) & total


def palabra(y, p, ks, total):
    z = total
    for k in ks:
        z &= trasladar(y, k*p, total)
    return z


def cuadrado(familia):
    return sum((a & b).bit_count() for a, b in product(familia, repeat=2))


def pares_fila(n, ps, residuos, saltos):
    total = (1 << n) - 1
    clases = [sum(1 << (x-1) for x in range(1, n+1) if x % p == a)
              for p, a in zip(ps, residuos)]
    repetidos = 0
    for a, b in combinations(clases, 2):
        repetidos |= a & b
    simples = [a & ~repetidos for a in clases]
    malos = [a & repetidos for a in clases]
    w = sum(a.bit_count() for a in malos) - repetidos.bit_count()
    comprobar(sum(a.bit_count() for a in malos) <= 2*w, "exceso")
    casos = diagonales = perdidas = 0
    for h in saltos:
        coste_mixto = 0
        for i, p in enumerate(ps):
            for j, q in enumerate(ps):
                def npar(a, b):
                    return (a[i] & trasladar(b[j], h, total)).bit_count()

                z = npar(clases, clases)
                base = F(n-abs(h), p*q) if i != j else F((n-abs(h))*(h % p == 0), p)
                comprobar(abs(z-base) < 1, "CRT", n, p, q, h, z, base)
                mixto = npar(simples, malos) + npar(malos, simples)
                doble = npar(malos, malos)
                comprobar(z == mixto + npar(simples, simples) + doble,
                          "descomposición", n, p, q, h)
                coste_mixto += mixto
                diagonales += int(i == j and h != 0 and z > 0)
                casos += 1
        comprobar(coste_mixto <= 4*w, "coste de mezcla", h)
    for ks in ((0,), (-3, 1, 2), (1, 2, 3, 4, 5, 6), (-2, -1, 1, 2)):
        palabras = [palabra(y, p, ks, total) for y, p in zip(simples, ps)]
        ancho = max(map(abs, ks))*max(ps)
        extremo = total if 2*ancho >= n else ((1 << ancho)-1)*(1 + (1 << (n-ancho)))
        diferencia = []
        for p, x, z, a in zip(ps, clases, palabras, malos):
            error = 0
            for k in ks:
                error |= trasladar(a, k*p, total)
            comprobar(z & ~x == 0 and (x ^ z) & ~extremo == error & ~extremo,
                      "palabras", n, p, ks)
            diferencia.append(x ^ z)
        for k in ks:
            g = [trasladar(a, k*p, total) for a, p in zip(malos, ps)]
            cota = sum((a & b).bit_count() for a in g for b in clases)
            comprobar(cuadrado(g) <= cota, "dominación", n, k)
            # Segunda cuenta en el índice de la clase trasladada.
            directo = 0
            for p, a in zip(ps, malos):
                while a:
                    y = (a & -a).bit_length()
                    t = y - k*p
                    if 1 <= t <= n:
                        directo += sum(t % q == b for q, b in zip(ps, residuos))
                    a &= a-1
            comprobar(cota == directo, "índice", p, k, cota, directo)
        for h in saltos:
            def contar(lista):
                return sum((a & trasladar(b, h, total)).bit_count()
                           for a, b in product(lista, repeat=2))

            perdida = contar(clases)-contar(palabras)
            comprobar(0 <= perdida and perdida**2 <=
                      4*cuadrado(diferencia)*cuadrado(clases),
                      "Cauchy", n, ks, h, perdida)
            perdidas += int(perdida > 0)
    seis = [palabra(y, p, range(1, 7), total) for y, p in zip(simples, ps)]
    choques = cuadrado(seis) - sum(z.bit_count() for z in seis)
    # Dos centros del mismo par a un múltiplo del producto de sus etiquetas.
    lejos = 0
    for i, j in permutations(range(len(ps)), 2):
        pq = ps[i]*ps[j]
        u = pq*((n//5+pq-1)//pq)
        ambos = clases[i] & clases[j]
        buenos = seis[i] & seis[j]
        recorte = ambos & trasladar(total, u, total)
        en_dos = buenos & trasladar(buenos, u, total)
        comprobar(recorte == ambos & trasladar(ambos, u, total), "paso pq", u)
        comprobar(en_dos & ~recorte == 0 and
                  (recorte ^ en_dos).bit_count() <= 2*(ambos ^ buenos).bit_count(),
                  "inyección", n, pq, u)
        lejos += en_dos.bit_count()
    return casos, diagonales, perdidas, choques, lejos


def perfiles():
    resultados = []
    for a, b in product(range(3), range(5)):
        resultados.append(pares_fila(53, (3, 5, 7, 13), (a, b, a+b, 2*a+b),
                                     range(-52, 53)))
    resultados.append(pares_fila(30011, (53, 59, 61, 83), (45, 50, 11, 0),
                                 (-29999, -61, -1, 0, 1, 53, 107, 20011)))
    suma = tuple(map(sum, zip(*resultados)))
    comprobar(min(suma) > 0, "ejercicio de casos", suma)
    return suma


def cuadros():
    """Un cuadro por cada elección posible alinea exactamente la primera letra."""
    n = 30011
    ps = (53, 59, 61, 83)
    total = (1 << n) - 1
    clases = [sum(1 << (x-1) for x in range(1, n+1) if x % p == a)
              for p, a in zip(ps, (45, 50, 11, 0))]
    dobles = 0
    for a, b in combinations(clases, 2):
        dobles |= a & b
    simples = [a & ~dobles for a in clases]
    familia = tuple(product(*[(p, 2*p) for p in ps]))
    casos = pruebas = otros = referencia = 0
    for ks in product((1, 2), repeat=len(ps)):
        z = [palabra(y, p, (k, 2*k), total) for y, p, k in zip(simples, ps, ks)]
        objetivo = tuple(k*p for k, p in zip(ks, ps))
        comprobar(objetivo in familia and all(z), "cuadro", ks)
        for hs in familia:
            cuenta = sum((z[i] & trasladar(z[j], hs[i], total)).bit_count()
                         for i, j in permutations(range(len(ps)), 2))
            if hs == objetivo:
                comprobar(cuenta == 0, "primera letra", ks, cuenta)
                referencia += sum((n-hs[i])//(ps[i]*ps[j])
                                  for i, j in permutations(range(len(ps)), 2))
                casos += 1
            otros += int(cuenta > 0)
            pruebas += 1
    comprobar(casos == len(familia) and referencia and otros, "cuadros sin contraste")
    # Dos etiquetas para cubrir también las parejas en que la menor va segunda.
    pares = [(i, j) for i, j in permutations(range(len(ps)), 2) if min(i, j) < 2]
    base = sum(F(1, ps[i]*ps[j]) for i, j in pares)
    valores = []
    inversos = 0
    for ks in product((1, 2), repeat=len(ps)):
        z = [palabra(y, p, (k, 2*k), total) for y, p, k in zip(simples, ps, ks)]
        objetivo = (ks[0]*ps[0], ks[1]*ps[1])
        errores = []
        for hs in product((53, 106), (59, 118)):
            error = F(0)
            for i, j in pares:
                h = hs[i] if i < 2 else -hs[j]
                cuenta = (z[i] & trasladar(z[j], h, total)).bit_count()
                discrepancia = abs(F(cuenta, n)-F(n-abs(h), n*ps[i]*ps[j]))
                comprobar(discrepancia <= F(1, ps[i]*ps[j]), "peso máximo", i, j)
                error += discrepancia
                if hs == objetivo:
                    comprobar(cuenta == 0, "extremo segundo", ks, i, j, h)
                    inversos += int(i >= 2)
            errores.append(error)
        valores.append(max(errores))
    comprobar((1-F(118, n))*base <= min(valores) <= base and inversos,
              "juego de cuadros", min(valores), base)
    return casos, pruebas, otros, referencia, inversos


def filtros():
    ps = (3, 5, 7)
    periodo = 3*5*7
    ncasos = ceros = repetidas = 0
    for longitud in range(1, 6):
        for ks in combinations(range(-4, 5), longitud):
            centrado = [F(0)]*periodo
            suma = F(0)
            for q in ps:
                # Reconstrucción independiente por la media de la señal en un período.
                valores = [F(sum((x+k-2) % q == 0 for k in ks), longitud)-F(1, q)
                           for x in range(q)]
                varianza = sum(t*t for t in valores)/q
                eq = sum((x-y) % q == 0 for x, y in product(ks, repeat=2))
                formula = F(eq, q*longitud**2) - F(1, q*q)
                comprobar(formula == varianza, "filtro", ks, q, formula, varianza)
                if ks[-1]-ks[0] == longitud-1:
                    comprobar(formula <= F(1, q*longitud), "consecutivos")
                # Versión del filtro en el intervalo original, sin fijar h módulo p.
                p = 11
                por_traslado = [F(sum((3+p*x+h-2) % q == 0 for h in ks), longitud)
                                - F(1, q) for x in range(q)]
                comprobar(sum(t*t for t in por_traslado)/q == formula,
                          "traslados no congruentes", ks, p, q)
                repetidas += int(eq > longitud)
                ceros += int(formula == 0)
                suma += formula
                centrado = [z + valores[i % q] for i, z in enumerate(centrado)]
            comprobar(sum(t*t for t in centrado)/periodo == suma,
                      "ortogonalidad", ks)
            ncasos += 1
    comprobar(ceros > 0 and repetidas > 0, "ejercicio de máscaras")
    return ncasos, ceros, repetidas


def ventanas():
    casos = 0
    for n in range(3, 9):
        grado = lambda t: int((t-1) % 3 == 0) + int(t % 5 == 0)
        for m in range(1, n+1):
            for bits in range(1 << n):
                malos = {i for i in range(n) if bits & 1 << i}
                intervalos = [set(range(i, j)) for i in range(n) for j in range(i+m, n+1)
                              if 3*len(malos & set(range(i, j))) > j-i]
                disjuntos = set()
                union = set()
                for conjunto in sorted(intervalos, key=len, reverse=True):
                    union |= conjunto
                    if disjuntos.isdisjoint(conjunto):
                        disjuntos |= conjunto
                cola = {x+k for x in union for k in range(m)}
                comprobar(len(union) <= 3*len(disjuntos), "ampliación", n, m, bits)
                comprobar(len(cola) <= 4*len(disjuntos) <= 12*len(malos),
                          "recubrimiento", n, m, bits)
                izq = m*sum(grado(x) for x in union)
                der = sum(grado(y-k) for y in cola for k in range(m))
                comprobar(izq <= der, "ventana", n, m, bits)
                casos += 1
    return casos


def celdas():
    """Compara la frecuencia de centros racionales con el recuento por bloques."""
    ps = (11, 13, 17)
    b, z0, rr = 5, 41, 3
    bloques = []
    for z, r in product(range(z0, 2*z0), range(1, rr+1)):
        color = []
        for t in range(1, b+1):
            etiquetas = [p for p in ps if (z-r*t) % p == 0]
            comprobar(len(etiquetas) <= 1, "disjunción en las celdas")
            color.append(etiquetas[0] if etiquetas else 0)
        bloques.append(color)
    # Dos bloques independientes. El último solo usa tres de las cinco posiciones.
    n = 2*b-2
    totales = Counter()
    for uno, dos in product(bloques, repeat=2):
        palabra_completa = (uno+dos)[:n]
        for x, y in combinations(range(n), 2):
            c, d = palabra_completa[x], palabra_completa[y]
            if c and d and c != d:
                totales[y-x, c, d] += 1
    casos = casos_cruzados = 0
    for p, q in permutations(ps, 2):
        for h in range(1, n):
            valor = 0
            for x in range(n-h):
                y = x+h
                if x//b == y//b:
                    coincidencias = sum(col[x % b] == p and col[y % b] == q
                                        for col in bloques)
                    valor += coincidencias*len(bloques)
                else:
                    valor += (sum(col[x % b] == p for col in bloques)
                              * sum(col[y % b] == q for col in bloques))
                    casos_cruzados += 1
            comprobar(totales[h, p, q] == valor, "bloques independientes", h, p, q)
            casos += 1
    return casos, casos_cruzados


def signo(mutante):
    """Prueba el intervalo semiabierto tras calcular por separado las dos congruencias."""
    ps = (11, 13, 17)
    b, z0, rr = 5, 41, 3
    total = casos = extremos = 0
    for p, q in permutations(ps, 2):
        for t, u in permutations(range(1, b+1), 2):
            h = u-t
            # Mutación. Invertir el sentido del segundo desplazamiento.
            c = t + p*(((-h if mutante else h)*pow(p, -1, q)) % q)
            for r in range(1, rr+1):
                en_intervalo = [z for z in range(z0, 2*z0)
                                if (z-r*t) % p == 0 and (z-r*u) % q == 0]
                z = (r*c) % (p*q)
                por_resto = [z] if z0 <= z < 2*z0 else []
                comprobar(en_intervalo == por_resto, "signo CRT", p, q, t, h, r,
                          en_intervalo, por_resto)
                casos += 1
                extremos += int(z == z0 or z == 2*z0)
                total += len(en_intervalo)
    comprobar(total and extremos, "extremos del centro", total, extremos)
    return casos, total, extremos


def bloques():
    p, q = 311, 2081
    b, z0, x0 = 13000, 30000, 11100
    comprobar(primo(p) and primo(q) and 6*q < b and 0 < z0-2*b < 2*z0+2*b < p*p,
              "parámetros de bloques")
    z = [z0 + (x0-z0) % p, z0 + (x0-b-z0) % q]
    colores = [0]
    for centro in z:
        for i in range(1, b+1):
            lista = [a for a in (p, q) if (centro-i) % a == 0]
            comprobar(len(lista) <= 1, "disjunción", centro, i)
            colores.extend(lista or [0])
    dobles = []
    simples = 0
    for x in range(1, 2*b+1):
        vistos = []
        for a in (p, q):
            if x+6*a <= 2*b and all(colores[x+j*a] == a for j in range(1, 7)):
                bloque = (x+a-1)//b
                comprobar((z[bloque]-(x-bloque*b)) % a == 0, "extensión")
                vistos.append(a)
        if len(vistos) == 2:
            comprobar(b-q < x <= b, "frontera", x)
            dobles.append(x)
        simples += int(len(vistos) == 1)
    comprobar(x0 in dobles and simples > 0, "palabras de dos bloques", dobles)
    return simples, len(dobles), x0


def casillas():
    n = 2000
    ps = (11, 13, 17, 19, 23, 61, 71, 157)
    comprobar(all(map(primo, ps)), "primos del ejemplo")
    parejas = tuple(combinations(ps, 2))
    ternas = tuple(combinations(ps, 3))
    topes = {s: max(1, n//(s[0]*s[1])) for s in parejas}
    topes.update({s: 1 for s in ternas})
    semillas = [(11, 13, 17)]*3 + [(19, 61, 157), (19, 23, 157),
                                  (11, 13, 17, 19, 23), (23, 71), (11, 71)]
    semillas += [(61, 71)]*3 + [(13, 17)]*12
    lista = [s for s in semillas if len(s) <= 4]
    marcas = set()
    excesos = [0, 0, 0]
    for s, limite in topes.items():
        sobra = [i for i, t in enumerate(lista) if set(s) <= set(t)][limite:]
        marcas.update(sobra)
        clase = 2 if len(s) == 3 else int(s[0]*s[1] > n)
        excesos[clase] += len(sobra)
    reparadas = [t for i, t in enumerate(lista) if i not in marcas]
    nuevas = 0
    for s in parejas:
        if s[0]*s[1] <= n:
            faltan = topes[s]-sum(set(s) <= set(t) for t in reparadas)
            comprobar(faltan >= 0, "sobrantes", s)
            reparadas.extend([s]*faltan)
            nuevas += faltan
    incidencias = Counter(p for t in reparadas for p in t)
    for p in ps:
        cupo = n//p - incidencias[p]
        comprobar(cupo >= 0, "cupo", p, cupo)
        reparadas.extend([(p,)]*cupo)
    comprobar(len(reparadas) <= n, "espacio")
    for p in ps:
        comprobar(sum(p in t for t in reparadas) == n//p, "tamaño", p)
    for s in topes:
        encontrados = sum(set(s) <= set(t) for t in reparadas)
        exacto = len(s) == 2 and s[0]*s[1] <= n
        comprobar(encontrados == topes[s] if exacto else encontrados <= topes[s],
                  "reparación", s, encontrados)
    comprobar(min(excesos) > 0 and nuevas > 0, "podas", excesos, nuevas)
    return tuple(excesos), len(marcas), nuevas, len(reparadas)


def permutaciones():
    etiquetas = (0, 3, 5, 5, 7, 7)
    n = len(etiquetas)
    base = Counter(etiquetas)
    ps = list(permutations(range(n)))
    totales = [Counter() for h in range(n)]
    maximo = 0

    def cuadro(colores, h):
        return Counter(zip(colores, colores[h:]))

    for perm in ps:
        colores = [etiquetas[i] for i in perm]
        for h in range(1, n):
            original = cuadro(colores, h)
            totales[h].update(original)
            for i, j in combinations(range(n), 2):
                colores[i], colores[j] = colores[j], colores[i]
                nuevo = cuadro(colores, h)
                distancia = 2*sum((nuevo-original).values())
                maximo = max(maximo, distancia)
                comprobar(distancia <= 8, "transposición", h, perm, i, j)
                colores[i], colores[j] = colores[j], colores[i]
    for h in range(1, n):
        coste = F(0)
        for p, q in product(base, repeat=2):
            prob = F(totales[h][p, q], len(ps)*(n-h))
            comprobar(prob == F(base[p]*(base[q]-(p == q)), n*(n-1)),
                      "población finita", h, p, q)
            coste += abs(prob-F(base[p]*base[q], n*n))
        comprobar(coste <= F(2, n), "sin reemplazo", h, coste)
    return len(ps)*(n-1), maximo


def campo():
    """Bloque alternante de las dos últimas coordenadas de la dirección de §9."""
    casos = simples = 0

    def forma(v, w):
        return v[0]*w[1] - v[1]*w[0]

    for q in (3, 5):
        for v1, v2, w1, w2 in product(range(q), repeat=4):
            v, w = (v1, v2), (w1, w2)
            for t in range(1, q):
                u = tuple((t*a + t*t*b) % q for a, b in zip(v, w))
                for z, j in product(range(q), repeat=2):
                    y = (forma(u, w)-t*z) % q
                    vp, wp = (v1+t*j, v2), (w1-j, w2)
                    zp = (z+j*u[1]*pow(t, -1, q)) % q
                    up = tuple((t*a + t*t*b) % q for a, b in zip(vp, wp))
                    comprobar(up == u and (y+t*zp-forma(u, wp)) % q == 0,
                              "fila afín", q, t, j)
                    antes = (z-forma(v, w)) % q
                    comprobar(antes == (zp-forma(vp, wp)) % q, "color afín", q, t, j)
                    simples += int(antes != 0)
                    casos += 1
    comprobar(0 < simples < casos, "dos tipos de punto afín")
    return casos, simples


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        datos = (signo(args.self_test), potencias(), perfiles(), filtros(),
                 ventanas(), celdas(), bloques(), casillas(), permutaciones(),
                 cuadros(), campo())
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
