#!/usr/bin/env python3
"""B-253. Contrastes enteros independientes de las copias y su aplicación."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, floor, isqrt, prod


class Discrepancia(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Discrepancia(" ".join(map(str, datos)))


def franja(P):
    tope = floor(2 * P)
    es_primo = bytearray([1]) * (tope + 1)
    for p in range(2, isqrt(tope) + 1):
        if es_primo[p]:
            es_primo[p*p::p] = bytes((tope-p*p)//p + 1)
    return [p for p in range(floor(P)+1, tope+1) if es_primo[p]]


def evaluacion(puntos, grado):
    return [[x**i * y**(d-i) for d in range(grado+1) for i in range(d+1)]
            for x, y in puntos]


def determinante(filas):
    """Eliminación de Bareiss, con intercambio de filas y divisiones exactas."""
    a = [fila[:] for fila in filas]
    n = len(a)
    exigir(all(len(f) == n for f in a), "matriz no cuadrada")
    anterior = signo = 1
    for j in range(n-1):
        k = next((i for i in range(j, n) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            signo *= -1
        pivote = a[j][j]
        for i in range(j+1, n):
            for h in range(j+1, n):
                a[i][h], resto = divmod(pivote*a[i][h] - a[i][j]*a[j][h], anterior)
                exigir(not resto, "división inexacta", i, j, h)
        anterior = pivote
    return signo*a[-1][-1]


def rango(filas, r):
    base = {}
    for fila in filas:
        v = [x % r for x in fila]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in base:
                inv = pow(v[j], -1, r)
                base[j] = [(x*inv) % r for x in v]
                break
            v = [(x-v[j]*y) % r for x, y in zip(v, base[j])]
    return len(base)


def menor(matriz, r, marcas, rectas, grado):
    delta = determinante(matriz)
    exigir(delta != 0, "menor nulo")
    j = rango(matriz, r)
    orden = 0
    while delta % r == 0:
        orden += 1
        delta //= r
    exigir(orden >= len(matriz)-j, "defecto de rango", r, orden, j)
    minimo = marcas - rectas*(grado+1)
    exigir(orden >= minimo, "r =", r, "rango =", j, "valoración =", orden,
           "mínimo exigido =", minimo, "con", rectas, "direcciones")
    exigir(len(matriz)-j >= minimo, "rango de las rectas", j, minimo)
    return j, orden, delta % r


def determinantes(mutante):
    # Cada pareja usa extremos exclusivos. Las clases de los extremos se fijan
    # en z. En el recorte de cada pareja se eligen primero los primos probados.
    S = franja(1000)
    r, u = S[-2:]
    y = [1, 1, 1, 1+r, 1+2*r, 1+u]
    puntos = [(S[2*i]*S[2*i+1], z) for i, z in enumerate(y)]
    grado = isqrt(len(S))//5
    exigir(grado == 2 and max(y) <= 1000**2 < min(x for x, _ in puntos), "K=1")
    a = evaluacion(puntos, grado)
    valores = [menor(a, p, sum(z % p == 1 for z in y), 1, grado) for p in (r, u)]
    exigir(valores == [(4, 2, 1012), (5, 1, 1048)], "dos primos", valores)
    exigir(determinante(a) % (r*r*u) == 0, "divisibilidad simultánea")

    P, K = 3000, 2
    S = franja(P)
    grado = isqrt(len(S)*K)//5
    r = S[-1]
    extremos = S[:8] + S[-15:-1]
    exigir(len(set(extremos)) == 22 and r not in extremos, "extremos")
    puntos, etiquetas = [], []
    for i in range(11):
        M = extremos[2*i]*extremos[2*i+1]
        t = int(i < 4)
        z = (1-t*M) % r + (i*i+1)*r
        exigir(1 <= z <= M and z+t*M <= K*P**2, "representante", M)
        for j in range(K):
            Y = z+j*M
            exigir((Y+(t-j)*M) % r == 1, "marca", M, j)
            puntos.append((M, Y))
            etiquetas.append(t-j)
    puntos.pop()
    etiquetas.pop()
    exigir(Counter(etiquetas) == {-1: 6, 0: 11, 1: 4}, "índices")
    exigir(sum(Y > K*P**2 for _, Y in puntos) == 6, "copias fuera")
    direcciones = K if mutante else 2*K-1
    valor = menor(evaluacion(puntos, grado), r, len(puntos), direcciones, grado)
    exigir(valor == (15, 8, 1289), "menor de orden 21", valor)
    return valores, valor


def polinomio(raices):
    coef = [1]
    for b in raices:
        coef = [u-b*v for u, v in zip([0]+coef, coef+[0])]
    return coef


def bezout_y_altura():
    # Rectángulo 2 por 3 de productos de primos, sin repetir extremos.
    P = Fraction(201, 2)
    S = franja(P)
    zs, bs = (1, 13), (11008, 22486, 24510)
    abscisas = [z+b for z in zs for b in bs]
    extremos = [p for x in abscisas for p in S if x % p == 0]
    exigir(len(set(extremos)) == 12 and len(set(abscisas)) == 6, "rectángulo")
    exigir(all(x in {p*q for p, q in combinations(S, 2)} for x in abscisas),
           "producto fuera de la franja")
    f = polinomio(zs)
    for x in abscisas + list(range(8)):
        g = [-c for c in polinomio(x-b for b in bs)]
        matriz = [[0]*j + v + [0]*(5-j-len(v))
                  for v in (f, g) for j in range(6-len(v))]
        exigir(determinante(matriz) == prod(x-a for a in abscisas), "Sylvester", x)

    # Diez puntos sobre las dos horizontales. El rango modular certifica
    # la cota inferior. Los seis múltiplos de f dan la superior sobre Q.
    puntos = [(S[2*i]*S[2*i+1], zs[i//5]) for i in range(10)]
    d = len(f)-1
    A = evaluacion(puntos, 2*d)
    J, m = len(A[0]), rango(A, 1009)
    exigir(J-m == comb(d+2, 2) and m == 9, "rango del palomar", m)
    N = floor(P**(48*d))
    exigir(N < P**(48*d) < N+1, "piso racional")
    exigir((2*J*N*P**(10*d)+1)**m <= ((N+1)*P**(16*d))**m < (N+1)**J,
           "palomar con piso no trivial")
    return len(abscisas), m


def multiplicidad():
    # Una raíz regular admite tres parejas. La copia elegida cae fuera de I.
    P, K, r = 40, 4, 41
    S = [41, 47, 59, 61, 67, 73, 79]
    exigir(set(S) <= set(franja(P)), "subconjunto")
    ar = (28-3000) % r
    pares = [(p, q) for p, q in combinations(S[1:], 2) if p*q % r == 28]
    exigir(len(pares) == len(S)//2 and len({p for e in pares for p in e}) == 6,
           "multiplicidad en una raíz", pares)
    for p, q in pares:
        M = p*q
        z, j, t = M-3000, 2, 0
        Y = z+j*M
        exigir(1 <= z <= K*P**2 < Y and z % r == ar and Y-3*M+3000 == 0,
               "copia exterior", M)
        raices = [x for x in range(r) if (ar-(t-j)*x-3*x+3000) % r == 0]
        exigir(raices == [M % r], "raíz ordinaria", M)
    return len(pares)


def fila_alta():
    """Una fila alta real. Las demás se acotan de una vez por sus longitudes."""
    P, K, s = 6_000_000, 600, 330_000
    n = K*P**2
    primos = franja(P)
    p, q = primos[:2]
    M = p*q
    R = [r for r in primos if 10*r > 11*P][:s-2]
    exigir(len(R) == s-2 and q < R[0] and K <= s <= K*K, "tamaño")
    largo = 1+(n-1)//(p*R[0])
    grupos = ceil(Fraction(len(R), 2*K))
    # Fuera de los centros cada grupo aporta a lo sumo dos primos. Toda
    # otra pareja contiene un primo de R y visita a lo sumo un centro.
    cota = (largo-1)*2*grupos + 2*K
    exigir(cota**2 < 23**2*s*K < len(R)**2, "umbral", cota)
    exigir(1+(K-1)*M <= n < P**3 and grupos <= K < R[0], "centros")
    l = isqrt(s*K)//5

    # G del caso excepcional. Las órbitas se codifican por Y+aX-b.
    A = set(range(K+1)) - {K//2}
    comunes = A.copy()
    for i in range(1, K):
        movidos = {a+i for a in A}
        exigir(A & movidos, "mcd de dos traslaciones", i)
        comunes.intersection_update(movidos)
    exigir(not comunes and 2*(len(A)+K) <= l, "mcd de todas")
    horizontales = {1+j*M for j in range(K)}
    exigir(len(horizontales) == K and min(horizontales) > 0, "horizontales")

    # G del caso superviviente, con un factor aislado Y-2. El signo se
    # comprueba evaluando el factor elegido en la copia, sobre los enteros.
    bloque = set(range(1-K, 1))
    comunes = bloque.copy()
    for i in range(1, K):
        comunes.intersection_update(a+i for a in bloque)
    exigir(comunes == {0} and K+1 <= l, "bloque de traslaciones")
    j = 137
    indices = [a for a in bloque if a % K == (-j) % K]
    Y = 1+j*M
    exigir(indices == [-j] and Y+indices[0]*M == 1 and Y-indices[0]*M != 1,
           "orientación", j)
    exigir(K*len(indices) <= l and K > 1, "grado seleccionado")
    exigir(1+j*M < n and j < grupos, "índices de ambas orientaciones")
    r0 = R[0]
    h = r0+1-j
    coef = (1, h-j, -j*h, -2-M, j*(1+M)-h, 1+M)
    exigir(max(map(abs, coef)) <= P**48, "altura de F")
    por_t, tipos = Counter(), Counter()
    for i, r in enumerate(R):
        grupo = i//(2*K)
        t = 1-grupo if grupo < 2 else grupo
        por_t[t] += 1
        tau = t-j
        ar = (1+t*M) % r
        exigir(-K < tau < K and (Y+tau*M) % r == ar, "índice", r)
        # F(X,ar-tau X) = (ar-1-tX)(ar-1-M+(r0+1-t)X).
        Z = (-tau-j)*(h-tau)
        exigir(Z == -t*(r0+1-t) and abs(Z) <= P**52, "forma principal", r)
        if Z == 0:
            exigir(ar == 1, "cero entero", r)
            tipos["cero"] += 1
        elif Z % r == 0:
            exigir(r == r0 and (ar-1-M) % r == (h-tau) % r == 0,
                   "reducción nula", r)
            tipos["divisor"] += 1
        else:
            exigir((ar-1-t*M) % r == 0, "raíz ordinaria", r)
            tipos["regular"] += 1
    exigir(len(por_t) == grupos and max(por_t.values()) == 2*K, "recorte efectivo")
    exigir(tipos == {"cero": 1200, "divisor": 1, "regular": 328797}, tipos)
    return M, largo, l, tuple(tipos[k] for k in ("cero", "divisor", "regular"))


def controles_de_autor():
    """Recuento directo por sitio. Se distingue cada marca de su copia de fila."""
    cuenta = Counter()
    distintos = set()
    for P in (7, 11, 13, 17, 19, 23, 29, 43):
        S = franja(P)
        casos = []
        for n in (1, P**2, P**2+1, 2*P**2, P**3-1):
            for h in (0, 1, n, n//3, 2*P**2):
                casos.append((n, tuple(h % p for p in S)))
            casos.append((n, tuple((p//2)**2 % p for p in S)))
        if P == 13:
            casos.extend((P**3-1, a) for a in product(range(3), repeat=len(S)))
        for n, a in casos:
            distintos.add((P, n, a))
            cuenta["vertical"] += comb(a.count(0), 2)
            K = ceil(Fraction(n, P**2))
            con_negativa = set()
            marcas = U = estrella = 0
            recorte = False
            for y in range(1, n+1):
                X = [p for p, ap in zip(S, a) if y % p == ap]
                x = len(X)
                if x < 3:
                    continue
                m = min(x-2, 2*K)
                recorte |= m < x-2
                estrella += x*(x-1)*m
                U += 6*comb(x, 3) if x*x <= 4*len(S) else 0
                for p, q in combinations(X, 2):
                    M = p*q
                    t = (y-1)//M
                    exigir(0 <= t < K and 1 <= y-t*M <= M, "sitio", y)
                    marcas += m
                    cuenta["negativas"] += (K-1-t)*m
                    cuenta["fuera"] += max(0, K-1-t-(n-y)//M)*m
                    con_negativa.update((M, j) for j in range(t+1, K))
            exigir(2*marcas == estrella and estrella**2 <= 24**2*len(S)**5*K,
                   "recuento por parejas", n, a)
            exigir(len(S) > K**2 or U <= estrella, "recorte", n, a)
            cuenta["recorte"] += recorte
            cuenta["marcas"] += marcas
            cuenta["casos"] += 1
            cuenta["copias"] += len(con_negativa)
    cuenta["distintos"] = len(distintos)
    exigir(cuenta == {"vertical": 489, "recorte": 22, "marcas": 4249,
                      "casos": 267, "copias": 10473,
                      "negativas": 50270, "fuera": 33728, "distintos": 241}, cuenta)
    # Bloques consecutivos completos entre los subconjuntos de 11 posiciones.
    bloques = sum((12-k)*2**(11-k) for k in range(1, 8))
    exigir(bloques == 20432, "bloques del autor", bloques)
    malas = []
    for h in (10, 11):
        Z = [(-tau-3)*(h-tau) for tau in range(-9, 10)]
        malas.append([z for z in Z if z and z % 13 == 0])
    exigir(malas == [[], [-13]], "pendientes del autor", malas)
    return dict(cuenta)


def recorte_y_coste():
    S = franja(43)
    n = 2*43**2+1
    exigir(len(S) == 9 and ceil(Fraction(n, 43**2)) == 3, "recorte exacto")

    def comparar(fin, desplazamiento):
        K = ceil(Fraction(fin, 43**2))
        U = estrella = 0
        for y in range(1, fin+1):
            x = sum((y-desplazamiento-int(i >= 6)) % p == 0 for i, p in enumerate(S))
            U += 6*comb(x, 3) if x*x <= 4*len(S) else 0
            estrella += x*(x-1)*min(max(x-2, 0), 2*K)
        return U, estrella

    antes, despues = comparar(n, 0), comparar(n, 1)
    exigir(despues[0]-antes[0] == 120 and despues[0] <= despues[1], antes, despues)
    exigir(comparar(1, 1) == (120, 60), "falta la hipótesis s <= K²")
    cota = 2*(Fraction(23, 2) + Fraction(2, 25) + Fraction(2, 5))
    exigir(cota == Fraction(599, 25) < 24, "balance", cota)
    exigir(4+2*(48+4) < 23*5, "marcas excepcionales")
    coste = Fraction(2*10**13 * 72 * isqrt(4_000_000), 10**19)
    exigir(24**2 * 8 <= 72**2 and coste == Fraction(36, 125) < 1, "interfaz", coste)
    exigir(1000 - 640*Fraction(3, 2) == 40, "transferencia")
    return antes, despues, str(coste)


def modelo_de_bloques():
    """Contraste independiente del ensayo abierto. Las clases son abstractas."""
    q = 5
    n = q**17
    b = n//4
    exigir((q**6)**100 < n**37 and n**40 < (4*q**6)**100, "extremos del modelo")
    primos = franja(q**6) + franja(2*q**6)
    A = [p for p in primos if n**37 < p**100 <= n**38]
    C = [p for p in primos if n**39 < p**100 <= n**40]
    exigir((len(A), len(C)) == (759, 1239), "primos por banda")

    def proyeccion(t):
        # Catorce entradas libres en el orden U,V,W sin la quinta de W.
        return [[int(i == j) + t*int(i+5 == j) + t*t*int(i+10 == j)
                 for j in range(14)] for i in range(5)] + [
                    [int(i+10 == j) + t*int(i+12 == j) for j in range(14)]
                    for i in range(2)]

    for t, u in combinations(range(1, q), 2):
        exigir(rango(proyeccion(t)+proyeccion(u), q) == 14, "proyección", t, u)
    for terna in combinations(range(1, q), 3):
        exigir(rango([[1, t, t*t] for t in terna], q) == 3, "terna", terna)

    etiquetas = []
    for inicial, familia in ((1, A), (3, C)):
        for i, p in enumerate(familia):
            # El valor u es la escritura de i//2 en cinco cifras. El bloque z
            # contiene los primeros h valores de dos cifras, incluido el cero.
            h = (q**8-q**7)//p
            exigir(i//2 < q**5 and 1 <= h <= q**2, "celdas", p, h)
            etiquetas.append((p, inicial+i%2, h))
    D = len(etiquetas)
    escala = 10**8
    masa = sum((escala+p-1)//p for p, _, _ in etiquetas)
    exigir(100*masa < 6*escala, "masa", masa)
    # Cada cuarto tiene b o b+1 sitios. Estas cotas enteras garantizan
    # capacidad en cada clase y espacio para la reparación en cada cuarto.
    margen = min(b//p-q**7*h-D-((b+1)*masa//(p*escala)) for p, _, h in etiquetas)
    exigir(margen > 0 and q**14+D+(b+1)*masa//escala < b, "espacio", margen)
    metas = [0]*4
    compartidas = 0
    minimo = n
    for (p, t, h), (r, u, g) in combinations(etiquetas, 2):
        m = p*r
        H = h*g if t != u else 0
        compartidas += H
        c1, c2, c3, c4 = b//m, 2*b//m, 3*b//m, n//m
        minimo = min(minimo, c1-H)
        metas[0] += c1
        metas[1] += c2-c1
        metas[2] += c3-c2
        metas[3] += c4-c3
    reparaciones = [v-compartidas for v in metas]
    exigir(minimo >= 0 and reparaciones == [166705423, 167702769, 167702912, 167703061],
           "reparación", minimo, reparaciones)
    return D, 4*comb(D, 2), minimo, sum(reparaciones)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    mutante = parser.parse_args().self_test
    try:
        menores = determinantes(mutante)
        if mutante:
            print("Mutación no detectada")
            return 1
        print("CONTROL_OK B-253", "menores", menores, "Bézout y rango", bezout_y_altura(),
              "parejas", multiplicidad(), "fila alta", fila_alta(),
              "recorte y coste", recorte_y_coste(), "autor", controles_de_autor(),
              "modelo", modelo_de_bloques())
    except Discrepancia as error:
        print("VIOLATION:", error)
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
