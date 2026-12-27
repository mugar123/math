"""Revisión B-160. Control racional independiente, solo biblioteca estándar."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import sys


class Fallo(Exception):
    """Falsación de una igualdad o desigualdad exigida."""


def exigir(condicion, texto):
    if not condicion:
        raise Fallo(texto)


def plazas(i, n):
    """Número de índices de 1 a n que no completan 11 en la fila i."""
    return n if i < 4 else min(n, 10 - min(i, 7))


def tabla(alterar):
    # Se calcula el máximo entre todas las particiones en intervalos.
    casos = composiciones = empates = 0
    for a, m, d in sorted(product(range(7), range(11), range(7)), key=sum):
        fijas = sum(6 * plazas(i, m+d) - 2 * plazas(i, m) for i in range(1, a+1))
        mejor = [(0, ())]
        caminos = [1]
        unitarias = 0
        for t in range(1, m+1):
            s = m-t
            prefijo = [0]
            for i in range(a+1, a+t+1):
                prefijo.append(prefijo[-1] + 4*plazas(i, s+d) - 2*plazas(i, s))
            unitarias += prefijo[-1] - prefijo[-2]
            candidatos = []
            for r, (valor, partes) in enumerate(mejor):
                coste = 0 if alterar else (t-r)*(t-r-1)
                candidatos.append((valor + prefijo[-1] - prefijo[r] - coste,
                                   partes+(t-r,)))
            mejor.append(max(candidatos))
            caminos.append(sum(caminos))
        maximo = fijas + mejor[-1][0]
        tope = 18 * max(0, a+m+d-1)
        exigir(maximo <= tope, f"(a,m,d)={(a,m,d)}, franjas {mejor[-1][1]}, "
                               f"{maximo} > {tope}")
        if not alterar:
            exigir(mejor[-1][0] == unitarias, f"separación en {(a,m,d)}")
        casos += 1
        composiciones += caminos[-1]
        empates += maximo == tope
    exigir((casos, composiciones, empates) == (539, 50176, 26), "recuento local")
    print(f"{casos} ternas, {composiciones} particiones, {empates} igualdades.")


def bloque(i, j):
    r = max(4, 11-j)
    return (tuple(range(i-r+1, i+1)), tuple(range(j-(11-r)+1, j+1)))


def diagramas():
    # Determinar los máximos alcanzables por enumeración de subconjuntos,
    # sin utilizar la suma de rangos como criterio de factibilidad.
    posibles = []
    for r in range(4, 8):
        for bajos in combinations(range(1, 8), r):
            for altos in combinations(range(1, 8), 11-r):
                posibles.append((bajos, altos))
    formas = 0
    for hs in combinations_with_replacement(range(8), 7):
        alturas = hs[::-1]
        validos = {(bajos[-1], altos[-1]) for bajos, altos in posibles
                   if all(max(bajos) <= alturas[h-1] for h in altos)}
        previstos = {(i, j) for j, k in enumerate(alturas, 1)
                     for i in range(1, k+1) if j > plazas(i, 7)}
        exigir(validos == previstos, f"extremos en {alturas}")
        extraidos = set()
        for i, j in previstos:
            left, right = bloque(i, j)
            exigir(len(left)+len(right) == 11 and min(len(left), len(right)) >= 4
                   and min(left+right) > 0 and max(left) == i and max(right) == j
                   and all(k <= alturas[h-1] for k in left for h in right), "producto")
            extraidos.add((left, right))
        exigir(len(extraidos) == len(previstos), "repetición")
        formas += 1
    exigir(formas == 3432, "faltan diagramas")

    for modulos in ((7,)*7, (4, 4, 4, 4, 7, 6, 5)):
        usados = set()
        colores = set()
        for i, j in product(range(4, 37), repeat=2):
            if i+j < 11:
                continue
            left, right = bloque(i, j)
            color = (j % 7, i % modulos[j % 7])
            colores.add(color)
            for x, y in product(left, right):
                exigir((color, x, y) not in usados, f"dos bloques de color {color}")
                usados.add((color, x, y))
        exigir(len(colores) == sum(modulos), "número de colores")
    comunes = [(i, j) for i in range(4, 14) for j in range(4, 11)
               if i+j >= 11 and 7 in bloque(i, j)[0] and 4 in bloque(i, j)[1]]
    exigir(len(comunes) == 34, "bloques que usan el mismo cruce")
    print(f"{formas} diagramas de 7 por 7 y recortes con 49 y 34 colores.")


C = Q(9, 25)
ALFA = Q(4301, 10000)
BETA = Q(4599, 10000)
MITAD = Q(1, 2)
ESCALA = 10**16
TERMINOS = 80
PARTES = 32


@lru_cache(maxsize=None)
def logaritmo(x):
    # -log(1-q) por Horner. El error de los suelos es < 1/(1-q)
    # unidades de ESCALA y la cola es menor que una unidad.
    exigir(1 <= x <= 1/C, f"argumento de log {x}")
    q = 1 - 1/x
    num, den = q.numerator, q.denominator
    acum = 0
    for i in range(TERMINOS, 0, -1):
        acum = (num * (ESCALA + i*acum)) // (i*den)
    return Q(acum, ESCALA), Q(acum+4, ESCALA)


@lru_cache(maxsize=None)
def area(u, v, b, z=Q(1)):
    # Taylor de grado 3 integrado en cada parte alrededor de su centro.
    exigir(C <= u < v <= MITAD and z-v >= b >= C and z <= 1, "dominio de área")
    h = (v-u)/PARTES
    inferior = superior = 0
    for j in range(PARTES):
        t = u + (2*j+1)*h/2
        y = z-t
        l, r = logaritmo(y/b)
        coef = h/t + h**3/(12*t**3)
        resto = h**3/24 * (2/(t*t*y)-1/(t*y*y))
        inferior += (ESCALA * (coef*l + resto)) // 1
        superior -= (-ESCALA * (coef*r + resto)) // 1
    error = 20000 * PARTES * h**5 / 1920
    return Q(inferior, ESCALA)-error, Q(superior, ESCALA)+error


def variantes():
    q = 1-C
    exigir(ESCALA*q**(TERMINOS+1) < (TERMINOS+1)*(1-q)
           and 1/C < 3 and 120/C**5 < 20000, "restos")
    exigir(logaritmo((1-C)/C)[1] < 1, "cota logarítmica")
    for n, z, d, mill, potencia in (
            (2, Q(1), 7500, 1876, 50000),
            (3, Q(1), 5400, 3373, 50000),
            (5, Q(999, 1000), 12000, 2321, 50050),
            (12, Q(499, 500), 50000, 1117, 50100),
            (24, Q(399, 400), 300000, 364, 50125)):
        cortes = [((n-j)*ALFA+j*BETA)/n for j in range(n+1)]
        exigir(2*BETA < z and 1-z/2 == Q(potencia, 100000) > C, "potencia")
        if n == 2:
            exigir(cortes == [ALFA, Q(89, 200), BETA], "tres cortes")
        # Sumar pesos de rectángulos distintos en vez de usar M_0^2.
        a = logaritmo(ALFA/C)
        medios = [logaritmo(y/x) for x, y in zip(cortes, cortes[1:])]
        ah = area(C, ALFA, BETA, z)
        mh = area(ALFA, BETA, BETA, z)
        w = logaritmo(1/C)
        cotas = []
        for k in (0, 1):
            m = [v[k] for v in medios]
            valor = (6*ah[k] + 4*mh[k] + 4*a[k]*sum(m)
                     + 2*sum(x*y for x, y in combinations(m, 2))
                     - sum(v[1-k]**2 for v in medios)
                     - 18*(w[1-k] - 1 + Q(1, 50000)))
            cotas.append(valor)
        inf, sup = cotas
        exigir(sup >= inf > Q(mill, 10**6) > Q(6+4*n, d), f"margen con {n} pasos")
        print(f"N={n}, 10^9 F en [{inf*10**9//1}, {-(-sup*10**9//1)}], D={d}.")


B = 10000


def columna(tamanos, av=0, tu=0):
    a, t, u, v, _ = tamanos
    return (a*(a-1), a*t, a*u, av, t*(t-1), tu, sum(tamanos)-1, *tamanos)


def principal(a, t, b):
    # Etiquetas afines en b. Verificar por los dos extremos del intervalo.
    hueco = MITAD-b
    bajos = [C+(b-C)*i/(a+1) for i in range(1, a+1)]
    medios = [MITAD-hueco*i/(4*(t+1)) for i in range(t, 0, -1)]
    u = [MITAD+hueco/2] * (10-a-t)
    v = [1-(bajos[k-1]+bajos[k])/2 for k in range(a-1, 3, -1)]
    altos = medios+u+v
    cortes = [C, b, MITAD, 1-b, 1-C]
    for j, conjunto in enumerate((bajos, medios, u, v)):
        exigir(all(cortes[j] < x < cortes[j+1] for x in conjunto), "extremos")
    exigir(len(altos) == 6 and bajos+altos == sorted(set(bajos+altos)), "etiquetas")
    grados = [sum(x+y < 1 for x in bajos) for y in altos]
    exigir(grados == [min(a, 10-j) for j in range(1, 7)], "grados")
    exigir(all(x+y != 1 for x, y in combinations(bajos+altos, 2)), "empate")
    exigir(all(x+y > 1 for x, y in product(medios, u)), "TU en posición principal")
    exigir(all(j <= plazas(i, 6) for j, h in enumerate(grados, 1)
               for i in range(1, h+1)), "esquina en posición principal")
    return columna((a, t, len(u), len(v), 0), sum(grados[t+len(u):]))


def inversa(columnas):
    # Gauss-Jordan sobre los momentos de los doce tipos de posiciones.
    n = len(columnas)
    unidad = [[Q(i == j) for j in range(n)] for i in range(n)]
    mat = [list(map(Q, fila))+ident for fila, ident in zip(zip(*columnas), unidad)]
    for i in range(n):
        k = next((j for j in range(i, n) if mat[j][i]), None)
        exigir(k is not None, "matriz singular")
        mat[i], mat[k] = mat[k], mat[i]
        pivote = mat[i][i]
        mat[i] = [x/pivote for x in mat[i]]
        for j in range(n):
            if i != j:
                mat[j] = [x-mat[j][i]*y for x, y in zip(mat[j], mat[i])]
    res = [fila[n:] for fila in mat]
    exigir([[sum(x*y for x, y in zip(fila, col)) for col in columnas]
            for fila in res] == unidad, "inversa")
    exigir([sum(fila) for fila in zip(*res)] == [0]*6+[-1]+[1]*5, "normalización")
    return res


def sistema(a, t):
    centro = principal(a, t, Q(43, 100))
    exigir(principal(a, t, Q(46, 100)) == centro, "variación del perfil")
    columnas = [centro, columna((3, 0, B, 0, 0)), columna((3, 0, 0, B, 0), av=3*B),
                columna((0, B, B*B, 0, 0), tu=B**3), columna((B, 0, 0, 0, 0)),
                columna((0, B, 0, 0, 0)), columna((0, 0, 0, 0, 2))]
    for i in range(5):
        columnas.append(columna(tuple(int(j == i) for j in range(5))))
    return inversa(columnas)


@lru_cache(maxsize=None)
def datos(b):
    a, t, u, v, e = (logaritmo(y/x) for x, y in (
        (C, b), (b, MITAD), (MITAD, 1-b), (1-b, 1-C), (1-C, Q(1))))
    return (a, t, u, v, e, area(C, b, 1-b), area(b, MITAD, MITAD))


def objetivos(l, r):
    # Primeras masas y las dos integrales monótonas en el intervalo cerrado.
    izq, der = datos(l), datos(r)
    a, t, u, v, e, j, y = [(izq[k][0], der[k][1]) if k in (0, 3, 4, 5)
                            else (der[k][0], izq[k][1]) for k in range(7)]
    w = tuple(s-1 for s in logaritmo(1/C))

    def prod(x, z):
        return x[0]*z[0], x[1]*z[1]

    return prod(a, a), prod(a, t), prod(a, u), j, prod(t, t), y, w, a, t, u, v, e


def barrera():
    coste = logaritmo(1/C)
    exigir(Q(215, 10000) < coste[0]-1 <= coste[1]-1 < Q(22, 1000), "pérdida")
    for inicio, fin, a, t in ((430, 441, 5, 4), (441, 446, 6, 4), (446, 460, 6, 3)):
        inv = sistema(a, t)
        pendientes = [(Q(inicio, 1000), Q(fin, 1000))]
        tramos = 0
        residual, gasto, menor = Q(1), Q(0), Q(1)
        while pendientes:
            l, r = pendientes.pop()
            obj = objetivos(l, r)
            exigir(all(0 < x <= y for x, y in obj), "intervalos de momentos")
            exigir(min(x for x, _ in obj[-5:]) > Q(7, 100), "primera masa")
            minimos = [sum(c*v[int(c < 0)] for c, v in zip(fila, obj)) for fila in inv]
            sobrante = min(minimos[1]*3*B, minimos[2]*3*B,
                           minimos[4]*B*(B-1), minimos[5]*B*(B-1))
            maximo = obj[6][1]-minimos[6]
            if (min(minimos) <= 0 or sobrante <= Q(1, 10000)
                    or maximo >= Q(215, 10000)):
                exigir(r-l > Q(1, 10**6), f"ley sin certificar en [{l}, {r}]")
                medio = (l+r)/2
                pendientes.extend([(medio, r), (l, medio)])
                continue
            tramos += 1
            residual = min(residual, sobrante)
            gasto = max(gasto, maximo)
            menor = min(menor, *minimos)
        print(f"Perfil {a},{t} en {tramos} intervalos. "
              f"10^9 residuo >= {residual*10**9//1}, 10^6 E <= {-(-gasto*10**6//1)}, "
              f"10^15 masa mínima >= {menor*10**15//1}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="omitir la penalización por primos de la misma franja")
    try:
        tabla(parser.parse_args().self_test)
        diagramas()
        variantes()
        barrera()
    except Fallo as error:
        print(f"VIOLATION: {error}", file=sys.stderr)
        return 10
    print("CONTROL_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
