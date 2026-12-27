#!/usr/bin/env python3
"""B-267. Contrastes enteros de las dos raíces y de los índices compartidos."""
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


class Fallo(Exception):
    pass


def check(ok, *msg):
    if not ok:
        raise Fallo(" ".join(map(str, msg)))


def distancia(k, m):
    return abs((k + m // 2) % m - m // 2)


def es_primo(p):
    return p > 1 and all(p % k for k in range(2, isqrt(p) + 1))


def fase(b):
    s, r = sorted(b)
    return Fraction(pow(s, -1, r), r)


def testigo(p, b, c, H, U, privado=False):
    a, d = fase(b), fase(c)
    escala = a.denominator * d.denominator
    x, y = p * int(a*escala), p * int(d*escala)
    for i in range(-H, H + 1):
        if not i and not privado:
            continue
        for j in range(-H, H + 1):
            if j and distancia(x*i+y*j, escala) * U**2 <= p*H*escala:
                return i, j
    return None


def clases():
    n, centro = 50000, 25000
    p, q, q2 = 101, 103, 107
    izq, der = centro-p*q, centro+p*q
    fases = {p: centro, q: centro, q2: centro, 109: centro, 113: centro,
             127: izq, 131: izq, 137: centro+p*q2, 139: centro+p*q2,
             149: der, 151: der, 157: der}
    check(all(es_primo(f) for f in fases) and min(fases)**3 > n, "primos")
    aciertos = defaultdict(list)
    for primo, a in sorted(fases.items()):
        for x in range(1+(a-1) % primo, n+1, primo):
            aciertos[x].append(primo)
    filas = defaultdict(list)
    for x, primos in aciertos.items():
        for par in combinations(primos, 2):
            filas[par].append(x)
    for (r, s), sitios in filas.items():
        check(abs(len(sitios)*r*s - n) < r*s, "longitud de fila", r, s)
        check(all((y-x) % (r*s) == 0 for x, y in combinations(sitios, 2)),
              "paso de fila", r, s)
    check(aciertos[izq] == [101, 103, 127, 131] and
          aciertos[centro] == [101, 103, 107, 109, 113], "raíces")
    return n, izq, centro, aciertos, filas


def cadenas(aciertos, filas, mutante):
    # Se trabaja con las clases reales de clases(), sin datos de incidencias prefijados.
    H, U = 6, 157
    masa, aristas = {}, {}
    total = sum(len(S)*(len(S)-1) for S in aciertos.values() if len(S) >= 4)
    for x, S in sorted(aciertos.items()):
        d = len(S)
        if d < 4:
            continue
        for p in S:
            for b in combinations([r for r in S if r != p], 2):
                v = p, x, b
                masa[v] = Fraction(d-3, comb(d-2, 2))
                aristas[v] = {}
                for q in S:
                    if q == p or q in b:
                        continue
                    fila = filas[tuple(sorted((p, q)))]
                    for y in fila:
                        R = aciertos[y]
                        if x == y or len(R) < 4:
                            continue
                        for c in combinations([r for r in R if r not in (p, q)], 2):
                            ij = testigo(p, b, c, H, U)
                            if ij is None:
                                continue
                            w = p, y, c
                            prob = Fraction(1, (d-3)*(len(fila)-1)*comb(len(R)-2, 2))
                            aristas[v][q, w] = prob, ij
    check(sum(masa.values()) == total, "masa de arranque")
    balance = Fraction()
    cubo = Fraction()
    intermedios, costos = defaultdict(set), defaultdict(Fraction)
    distintos = iguales = enlaces = 0
    for v, salidas in aristas.items():
        p, x, b = v
        f = sum(prob for prob, ij in salidas.values())
        check(f <= 1, "masa de salida")
        cubo += masa[v]*f*f
        for (q, w), (prob, (i, j)) in salidas.items():
            enlaces += 1
            check(masa[v]*prob == masa[w]*aristas[w][q, v][0], "balance", v, w)
            for (q2, z), (segunda, (k, l)) in aristas[w].items():
                balance += masa[v]*prob*segunda
                if q == q2:
                    iguales += 1
                    if not mutante:
                        continue
                else:
                    distintos += 1
                # (18) tras cancelar la fase de la pareja privada intermedia.
                residuo = p * (i*k*fase(b) - j*l*fase(z[2]))
                check(abs(residuo-round(residuo))*U**2 <= 2*H*H*p,
                      "eliminación de fase", v, w, z)
                s = intermedios[v, q, q2, z]
                s.add(w[1])
                check(len(s) <= 1, "raíz intermedia no única", (p, q, q2),
                      "sitios", sorted(s), "extremos", x, z[1])
                # Quitamos la probabilidad del primer compañero y ambos pesos K.
                n1 = len(filas[tuple(sorted((p, q)))])
                n2 = len(filas[tuple(sorted((p, q2)))])
                costos[v, q, z] += prob*segunda*(len(aciertos[x])-3)*(n1-1)*(n2-1)
    check(cubo == balance and iguales and distintos, "cuadrado de dos caminos")
    check(costos and max(costos.values()) <= 1, "masa por destino")
    return total, enlaces, iguales, distintos, len(costos), str(max(costos.values()))


def rejillas():
    # Las rejillas de (15), contando primero las diferencias por sus multiplicidades.
    H, U = 4, 43
    e = 11, 13
    alfa = fase(e)
    r1, r2 = 17, 19
    objetivos = [fase(c) for c in combinations((23, 29, 31, 37, 41, 43), 2)]
    check(len(set(objetivos)) == len(objetivos), "fases repetidas")
    pruebas = ocupadas = maximo = con_mcd = 0
    for i1, i2, j1, j2 in product(range(-H, H+1), range(-H, H+1),
                                  range(1, H+1), range(1, H+1)):
        d1, d2 = r1*j1, r2*j2
        g = gcd(d1, d2)
        con_mcd += int(g > 1)
        den = alfa.denominator * d1*d2
        offset = alfa.numerator * (i2*r2*d1-i1*r1*d2)
        # Exactitud de la rejilla trasladada de diferencias de centros.
        delta = H * (j1+j2) * den
        esc = U**2 * j1*j2
        mon = alfa.denominator
        bruto = sum(distancia(offset+mon*(a*d2-b*d1), den)*esc <= delta
                    for a in range(d1) for b in range(d2))
        predicho = g*sum(distancia(offset+mon*g*a, den)*esc <= delta
                         for a in range(d1*d2//g))
        check(g <= H and bruto == predicho, "multiplicidad de rejilla", i1, i2, j1, j2)
        check(bruto <= g+4*H*max(j1, j2), "número de arcos")
        admitidas = 0
        for a in objetivos:
            u = r1*(i1*alfa+j1*a)
            v = r2*(i2*alfa+j2*a)
            if (abs(u-round(u))*U**2 <= H*r1 and abs(v-round(v))*U**2 <= H*r2):
                admitidas += 1
        check(admitidas*max(j1, j2) <= bruto*(max(j1, j2)+2*H),
              "ocupación de intersecciones")
        pruebas += 1
        ocupadas += int(admitidas > 0)
        maximo = max(maximo, admitidas)
    check(ocupadas and con_mcd, "ensayo de intersecciones vacío")
    return pruebas, ocupadas, maximo, con_mcd



def red_dual(seis, quitado, m, nuevo_m, radio):
    # Se recorren todas las frecuencias y se toma el entero más cercano por coordenada.
    grupos = [sorted([seis[i] for i in (j, j+1) if i != quitado], reverse=True)
              for j in (0, 2, 4)]
    comunes, izq, der = grupos
    A, B = m*izq[0], nuevo_m*der[0]
    D = A*B
    libres = prod(comunes+izq[1:]+der[1:])
    def tabla(fila, factor, n):
        if len(fila) == 1:
            return [0]*n
        t = fila[1]
        return [distancia(i*factor*t, D)*(libres//t) for i in range(n)]
    L = tabla(izq, m*B, A)
    R = tabla(der, nuevo_m*A, B)
    topes = [0]*D
    for p in comunes:
        for i in range(D):
            topes[i] = max(topes[i], distancia(i*p, D)*(libres//p))
    ceros = []
    minimo = D*libres
    for a in range(A):
        for b in range(B):
            norma = max(L[a], R[b], topes[(a*B+b*A) % D])
            if not norma:
                ceros.append((a, b))
            elif norma < minimo:
                minimo = norma
    g = gcd(m, nuevo_m)
    check(ceros == [(i*A//g, (-i*B//g) % B) for i in range(g)],
          "multiplicidad del origen", quitado, m, nuevo_m, ceros)
    return Fraction(minimo*radio, D*libres), D, len(ceros)


def ternas(seis, radio):
    datos = []
    for inicio in (2, 4):
        for terna in combinations(seis[:2]+seis[inicio:inicio+2], 3):
            for c in terna:
                a, b = [m for m in terna if m != c]
                num = min(max(b*distancia(j*a, c), a*distancia(j*b, c))
                          for j in range(1, c))
                datos.append(Fraction(num*radio, a*b*c))
    return min(datos)


def contrastes_duales(seis, radio):
    frecuencias = origenes = pruebas = 0
    minimo = radio
    for m, m2 in ((1, 1), (2, 3), (2, 4)):
        for indice in range(6):
            nor, total, ceros = red_dual(seis, indice, m, m2, radio)
            frecuencias += total
            origenes += ceros
            pruebas += 1
            minimo = min(minimo, nor)
    check(0 < minimo < 1, "mínimo de las proyecciones")
    ejemplo = 101, 103, 127, 113, 137, 131
    R = 2750
    local = ternas(ejemplo, R)
    doble, _, _ = red_dual(ejemplo, 1, 1, 1, R)
    check(doble < 1 < local, "la prueba individual no controla la doble", local, doble)
    # Frecuencias no nulas explícitas para la proyección sin q.
    p, q, r, s, a, b = ejemplo
    h, k = 9, 69
    test = max(Fraction(distancia(s*h, r), s*r), Fraction(distancia(b*k, a), b*a),
               Fraction(distancia(p*(a*h+r*k), r*a), p*r*a))*R
    check(doble <= test <= 1, "relación mixta", test)
    return pruebas, frecuencias, origenes, str(minimo), str(local), str(doble)


def palabras(seis, x, y, aciertos, n, radio):
    posiciones = ((x, y), (x, y), (x,), (x,), (y,), (y,))
    letras = (-3, -2, -1, 1, 2, 3)
    buenos, fallos = [], []
    distinto = 0
    for primo, raices in zip(seis, posiciones):
        limite = radio//primo
        enteros = set(range(-limite, limite+1))
        por_raiz = []
        for centro in raices:
            validos = {z for z in enteros if z and all(
                1 <= centro+j*primo*z <= n and aciertos[centro+j*primo*z] == [primo]
                for j in letras)}
            por_raiz.append(validos)
        if len(raices) == 2:
            distinto += len(por_raiz[0] ^ por_raiz[1])
        comun = set.intersection(*por_raiz)
        buenos.append(sorted(comun))
        fallos.append(len(enteros)-len(comun))
        for origen in raices:
            for j in letras:
                for rho in set(aciertos[x]+aciertos[y]) - {primo}:
                    indices = [t for t in enteros if t and
                               rho in aciertos[origen+j*primo*t]]
                    check(len(indices) <= 1, "dos índices en un residuo", rho, indices)
    return buenos, fallos, distinto


def dos_direcciones(pareja, rangos):
    p, q = pareja
    datos = {p*a+q*b: (a, b) for a, b in product(*rangos)}
    check(len(datos) == prod(map(len, rangos)), "suma no inyectiva")
    return datos


def recuentos(seis, x, y, aciertos, n):
    R = 4800
    permitidos, perdidas, distinta = palabras(seis, x, y, aciertos, n, R)
    check(distinta > 0, "no se probó la intersección")
    grupos = [dos_direcciones(seis[i:i+2], permitidos[i:i+2]) for i in (0, 2, 4)]
    conteos = []
    for m, m2 in ((1, 1), (2, 3), (2, 4)):
        g = gcd(m, m2)
        minimo = maximo = None
        compatibles = incompatibles = 0
        for d, e in product((-m*R//2, -91, 0, 125, m*R//2),
                            (-m2*R//2, -71, 0, 143, m2*R//2)):
            grados = [defaultdict(int) for _ in seis]
            soluciones = []
            for paso, indices in grupos[0].items():
                a, i = divmod(d-paso, m)
                b, j = divmod(e-paso, m2)
                if i or j or a not in grupos[1] or b not in grupos[2]:
                    continue
                valores = indices+grupos[1][a]+grupos[2][b]
                soluciones.append(valores)
                for col, t in zip(grados, valores):
                    col[t] += 1
            if (d-e) % g:
                check(not soluciones, "congruencia de objetivos")
                incompatibles += 1
                continue
            compatibles += 1
            check(soluciones, "doble blanco vacío", d, e)
            # Un índice adversario por columna, elegido después de ver ambos blancos.
            borrados = [max(col, key=col.get) for col in grados]
            limite = sum(max(col.values()) for col in grados)
            reales = sum(all(a != b for a, b in zip(sol, borrados)) for sol in soluciones)
            check(reales > 0 and reales >= len(soluciones)-limite >= 0, "coste de borrados", d, e,
                  len(soluciones), limite, reales)
            minimo = reales if minimo is None else min(reales, minimo)
            maximo = len(soluciones) if maximo is None else max(maximo, len(soluciones))
        conteos.append((m, m2, compatibles, incompatibles, minimo, maximo))
    return perdidas, distinta, conteos


def iguales(seis, x, y, aciertos, n):
    R = 1200
    elegidos, _, _ = palabras(seis, x, y, aciertos, n, R)
    comunes, izq, der = [dos_direcciones(seis[i:i+2], elegidos[i:i+2])
                         for i in (0, 2, 4)]
    presentes = ambos = conservan = 0
    minimo = None
    for d in range(-R//2, R//2+1):
        a = {w for w in comunes if d-w in izq}
        b = {w for w in comunes if d-w in der}
        conjunto = a & b
        quitar = {comunes[w][0] for w in conjunto}
        if a and b:
            ambos += 1
        if not conjunto:
            continue
        presentes += 1
        quedan = {w for w, (t, z) in comunes.items() if t not in quitar}
        check(not (quedan & a & b), "quedó una doble representación", d)
        if quedan & a and quedan & b:
            conservan += 1
            valor = len(quitar), d, len(conjunto)
            minimo = valor if minimo is None else min(valor, minimo)
    check(conservan and presentes, "ningún blanco distingue los borrados")
    return ambos, presentes, conservan, len(elegidos[0]), minimo



def mixta_real():
    n, R = 10**9, 350000
    seis = (2137, 2237, 2239, 2089, 2281, 2081)
    p, q, r, s, a, b = seis
    x, y = n//2, n//2+p*q
    corte, tope = n**368, n**374
    check(3000**1000 > tope, "tope de búsqueda")
    primos = [k for k in range(2, 3001) if es_primo(k) and corte < k**1000 <= tope]
    check(set(seis) <= set(primos) and 2*R < min(primos)**2, "franja completa")
    origenes = ((x, y), (x, y), (x,), (x,), (y,), (y,))
    fases = {l: centros[0] % l for l, centros in zip(seis, origenes)}
    sondas = {v+l*t for l, centros in zip(seis, origenes)
              for v in centros for t in range(-(R//l), R//l+1)}
    check(min(sondas) >= 1 and max(sondas) <= n, "borde")
    vacantes = []
    for l in primos:
        if l not in fases:
            libres = set(range(l)) - {z % l for z in sondas}
            check(libres, "ninguna clase apartada", l)
            vacantes.append(len(libres))
            fases[l] = min(libres)
    impactos = {z: {l for l, c in fases.items() if z % l == c} for z in sondas}
    check(impactos[x] == {p, q, r, s} and impactos[y] == {p, q, a, b},
          "etiquetas privadas")
    elegidos = [[t for t in range(-(R//l), R//l+1) if t and
                 all(impactos[z+l*t] == {l} for z in centros)]
                for l, centros in zip(seis, origenes)]
    delta = fase((r, s))-fase((a, b))
    h = round(p*delta)
    error = 2*R*abs(delta-Fraction(h, p))+Fraction(R, r*s)+Fraction(R, a*b)
    local = ternas(seis, R)
    check(local > 1 and h % p and error < Fraction(1, 6), "frecuencia de contraste")
    # Primero se eligen los índices prohibidos por la fase, sin ver soluciones.
    quitar = {z for z in elegidos[1] if distancia(q*z*h, p) <= p*error}
    comunes, izquierda, derecha = [dos_direcciones(seis[k:k+2], elegidos[k:k+2])
                                    for k in (0, 2, 4)]
    X = {w for w in comunes if -w in izquierda}
    Y = {w for w in comunes if -w in derecha}
    restantes = {w for w, (t, z) in comunes.items() if z not in quitar}
    check(X & Y and X & restantes and Y & restantes and not (X & Y & restantes),
          "fallo en el contraste con blanco cero")
    check(5*len(quitar) < len(elegidos[1]), "coste del borrado de la fase")
    # Reconstrucción directa de los dos blancos para cada solución.
    for w in X & Y:
        t, z = comunes[w]
        i, j = izquierda[-w]
        k, l = derecha[-w]
        check(p*t+q*z+r*i+s*j == p*t+q*z+a*k+b*l == 0 and z in quitar,
              "doble blanco o filtro de fase", w)
    return (len(primos), len(sondas), min(vacantes), str(local), h, len(elegidos[1]),
            len(quitar), len(X & Y), len(X & restantes), len(Y & restantes))


def centros(aciertos, filas):
    # Recuento de (23a) a umbral finito, incluidos centros con etiquetas repetidas.
    cuenta = 0
    exceso = sum(len(S)-1 for S in aciertos.values())
    for T in (2, 3, 4):
        altos = [set(S) for S in aciertos.values() if len(S) > T]
        etiquetas = set().union(*altos)
        amplitud = sum(map(len, altos))
        check(all(len(B & C) <= 2 for B, C in combinations(altos, 2)),
              "terna repetida")
        check(amplitud**2 <= len(etiquetas)*(amplitud+2*len(altos)**2),
              "Cauchy de centros")
        repetidas = set().union(*(B & C for B, C in combinations(altos, 2)))
        check(len(repetidas) <= 2*comb(len(altos), 2), "poda de etiquetas")
        for orden in (altos, altos[::-1]):
            usados = set()
            subtotal = grados = 0
            for S in orden:
                actual = S-usados
                usados.update(S)
                grados += comb(len(actual), 2)
                subtotal += sum(len(filas[e]) for e in combinations(sorted(actual), 2))
            check(subtotal <= grados+exceso, "coste de filas completas")
            cuenta += 1
    return cuenta, exceso


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        n, x, y, aciertos, filas = clases()
        seis = (101, 103, 127, 131, 109, 113)
        rutas = cadenas(aciertos, filas, args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        grillas = rejillas()
        redes = contrastes_duales(seis, 4800)
        datos = recuentos(seis, x, y, aciertos, n)
        comun = iguales(seis, x, y, aciertos, n)
        ejemplo = mixta_real()
        poda = centros(aciertos, filas)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK cadenas", rutas, "rejillas", grillas, "redes", redes,
          "palabras", datos, "iguales", comun, "mixta", ejemplo, "poda", poda)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
