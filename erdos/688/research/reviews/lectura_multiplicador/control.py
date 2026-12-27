#!/usr/bin/env python3
"""B-270. Contrastes enteros de la concentración y de la dualidad compleja."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt, prod
import sys


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def banda(n, a, b, d):
    """Primos del intervalo de exponentes (a/d,b/d] por comparación entera."""
    low, high = n**a, n**b
    return tuple(p for p in range(2, isqrt(n)+1)
                 if low < p**d <= high and all(p % j for j in range(2, isqrt(p)+1)))


def triangular(N, A):
    # N² K, sin extremos de peso cero.
    return {j: (N-abs(j))*sum(p*(j % p == 0)-1 for p in A)
            for j in range(1-N, N)}


def dilataciones():
    # r=5/2. En un residuo, k=(a+ib)|a+ib|² con |a+ib| entero.
    casos = iguales = invalidos = 0
    direcciones = [(1, 0), (0, 1), (-1, 0), (0, -1), (3, 4), (-4, 3)]
    for p in (5, 7, 11, 13, 17, 19, 23):
        bases = [[(int(x == 1), 0) for x in range(p)], [(0, 1)]*p]
        for c in range(p):
            bases.append([direcciones[(x*x+c*x+3*c) % 6] for x in range(p)])
        for base in bases:
            fila = [(a*(a*a+b*b), b*(a*a+b*b)) for a, b in base]
            masa = sum(isqrt(a*a+b*b)**5 for a, b in base[1:])
            real, imag = [0]*p, [0]*p
            for L in range(1, p+1):
                for x, (a, b) in enumerate(fila):
                    real[x*L % p] += a
                    imag[x*L % p] += b
                origen = (real[0], imag[0]) == (L*fila[0][0], L*fila[0][1])
                if L == p:
                    invalidos += int(not origen)
                    continue
                check(origen, "origen", p, L)
                energia = sum(a*a+b*b for a, b in zip(real[1:], imag[1:]))
                check(energia**5 <= L**9*masa**6, "(6)", p, L, energia, masa)
                iguales += int(energia**5 == L**9*masa**6)
                casos += 1
    check(invalidos and iguales, "extremos de las dilataciones")
    return casos, iguales, invalidos


def separacion(n, P, k, fases, imagen):
    # Misma entrada equilibrada de (7), elegida ahora en cuatro perfiles.
    # Parte no central reconstruida independientemente en cada periodo.
    Qmax = max(P)**2
    B = sum(p-1 for p in P)
    cota = Qmax*sum(Q(1, j) for j in range(1, B))
    media = tuple(sum(t) for t in zip(*imagen))
    ensayos = 0
    faltas = 0
    for L in (1, 2, 3, 6):
        borde = L*max(map(abs, k))
        J = range(1+borde, n+1-borde)
        datos = []
        energia = 0
        for p, (a, b), (u, w) in zip(P, fases, imagen):
            resto = []
            for t in range(p):
                # L T^[L](p I - 1) antes de multiplicar por la fase.
                x, y = [sum(z[i]*(p*((h*j-t) % p == 0)-1)
                            for h in range(1, L+1) for j, z in k.items())
                        for i in range(2)]
                s = L*(p*(t == 0)-1)
                resto.append((a*x-b*y-s*u, a*y+b*x-s*w))
            check(all(sum(t) == 0 for t in zip(*resto)), "centro por primo", p, L)
            datos.append(resto)
            energia += Q(sum(x*x+y*y for x, y in resto), p)
        for t in range(4):
            clases = [t*(p+t*t+i) % p for i, p in enumerate(P)]
            def fila(x, z):
                return tuple(sum(p*h[i] for p, a, h in zip(P, clases, z)
                                 if x % p == a) for i in range(2))
            f = {x: fila(x, fases) for x in range(1, n+1)}
            e = 0
            for x in J:
                real, imag = 0, 0
                for h in range(1, L+1):
                    for j, (a, b) in k.items():
                        u, v = f[x-h*j]
                        real += a*u-b*v
                        imag += a*v+b*u
                u, v = fila(x, imagen)
                error = real-L*(u-media[0]), imag-L*(v-media[1])
                previsto = tuple(sum(datos[i][(x-z) % p][j]
                                     for i, (p, z) in enumerate(zip(P, clases)))
                                 for j in range(2))
                check(error == previsto, "(9) complejo", x, t, L, error, previsto)
                e += sum(r*r for r in error)
                faltas += int((real-L*u, imag-L*v) != previsto)
                ensayos += 1
            check(abs(e-len(J)*energia) <= cota*energia, "Gram", t, L)
    check(faltas == ensayos, "omitir la constante", faltas, ensayos)
    return ensayos


def perfiles():
    # Una sola clase por primo. Máscaras de conjuntos de enteros en I.
    n, R, L = 529, 22, 6
    P = banda(n, 75, 82, 200) + banda(n, 86, 94, 200)
    check(P == (11, 13, 17, 19) and 4*R*L <= n, "dos bandas", P)
    k = {j: ((2*j+1) % 7 - 3, (j*j-j+5) % 11 - 5)
         for j in range(-R, R+1)}
    # (2) en un núcleo complejo que no es par. La conjugación se toma en x.
    corr = {}
    for x, (a, b) in k.items():
        for y, (c, d) in k.items():
            f, g = corr.get(y-x, (0, 0))
            corr[y-x] = f+a*c+b*d, g+a*d-b*c
    fases = ((1, 0), (0, 1), (-1, 0), (0, -1))
    imagen = []
    for p, (a, b) in zip(P, fases):
        plegado = [[sum(z[i] for j, z in k.items() if j % p == t)
                    for i in range(2)] for t in range(p)]
        periodico = sum(x*x+y*y for x, y in plegado)
        retardos = [sum(z[i] for h, z in corr.items() if h % p == 0)
                    for i in range(2)]
        check(retardos == [periodico, 0], "(2)", p, retardos)
        x, y = plegado[0]
        imagen.append((a*x-b*y, a*y+b*x))
    check(any(y for x, y in corr.values()), "autocorrelación compleja")
    J = ((1 << (n-2*R*L))-1) << (R*L)
    m = J.bit_count()
    mascara = [[sum(1 << (x-1) for x in range(a or p, n+1, p))
                for a in range(p)] for p in P]
    pares = list(combinations(range(4), 2))
    pruebas = []
    # Cada vector z se usa con coeficientes p z_p. Se retira el
    # denominador común max |p z_p| en las dos partes de (7).
    for z in (fases, imagen):
        norma = [a*a+b*b for a, b in z]
        tope = max(p*p*v for p, v in zip(P, norma))
        media = sum(sum(t)**2 for t in zip(*z))
        cruz = [2*(z[i][0]*z[j][0]+z[i][1]*z[j][1]) for i, j in pares]
        tabla = [sum(sum(P[i]*z[i][d] for i in range(4) if bits >> i & 1)**2
                     for d in range(2)) for bits in range(16)]
        pruebas.append((norma, tope, media, cruz, tabla))
    check(pruebas[0][2] == 0 < pruebas[1][2], "separación de medias")
    vistos = cuadruples = 0
    for filas in product(*mascara):
        U = H = 0
        for fila in filas:
            H |= U & fila
            U |= fila
        W = sum(x.bit_count() for x in filas) - U.bit_count()
        E = H & J
        check(E.bit_count() <= W, "tamaño del conjunto")
        activos = []
        tmp = E
        while tmp:
            bit = tmp & -tmp
            activos.append(sum(1 << i for i in range(4) if bit & filas[i]))
            tmp ^= bit
        cuadruples += int(15 in activos)
        diagonal = [p*p*(E & fila).bit_count() for p, fila in zip(P, filas)]
        resto = [P[i]*P[j]*(filas[i] & filas[j] & J).bit_count()-m for i, j in pares]
        for norma, tope, media, cruz, tabla in pruebas:
            valor = sum(tabla[t] for t in activos)
            pred = m*(media-sum(norma)) + sum(a*b for a, b in zip(diagonal, norma))
            pred += sum(a*b for a, b in zip(resto, cruz))
            check(valor == pred, "CRT y diagonal en H", vistos, valor, pred)
            check(abs(valor-m*media) <= (2*W+12)*tope+m*sum(norma), "(7)", vistos)
        vistos += 1
    check(vistos == prod(P) and cuadruples == m, "cuádruples", vistos, cuadruples)
    return vistos, cuadruples, pruebas[1][2], separacion(n, P, k, fases, imagen)


def divisores():
    # En (12) probar también el coste de sustituir dos divisores por uno.
    n = 597
    R = n//4
    P = banda(n, 75, 98, 200)
    base = prod(P)
    series = [[base//p for p in P if j % p == 0] for j in range(1, R+1)]
    check(max(map(len, series)) == 2, "multiplicidad")
    for r in (2, 4):
        izq = sum(sum(v)**r for v in series)*base
        der = R * sum((base//p)**(r+1) for p in P)
        check(der < izq <= 2**(r-1)*der, "(12)", r, izq, der)
    return sum(len(v) == 2 for v in series), Q(izq, der)


def centros():
    n, N = 2**17, 2**14
    A = banda(n, 75, 82, 200)
    k = triangular(N, A)
    masa = sum(map(abs, k.values()))
    centros = list(range(N, n+2-N, 2*N))
    f = {x-j: (v > 0)-(v < 0) for x in centros for j, v in k.items()}
    check(len(f) == len(centros)*len(k) and 1 <= min(f) <= max(f) <= n, "soporte")
    for x in centros:
        check(sum(v*f[x-j] for j, v in k.items()) == masa, "centro", x)
    for p in A:
        check(p*sum(v for j, v in k.items() if j % p == 0) >= (p-1)*N*N,
              "media de los numeradores", p)
    check(100*len(centros)*masa**2 < n*N**4, "masa cuadrática en los centros")
    check(len(centros)*masa**4 > n*N**8, "cuarto momento en los centros")
    return len(A), len(centros), Q(masa, N*N)


def interior():
    # Dos bandas no vacías, alpha=17/20. |J|=pq exactamente.
    n, N = 597, 228
    p, = banda(n, 75, 78, 200)
    q, = banda(n, 80, 82, 200)
    J = range(N, n+2-N)
    check(N**20 <= n**17 < (N+1)**20 and len(J) == p*q, "ventana")
    k = triangular(N, (p,))
    mu = sum(k.values())
    def residuo(d):
        return [d*sum(v for j, v in k.items() if j % d == t)-mu
                - (N*N*(d*(t == 0)-1) if d == p else 0) for t in range(d)]
    A, B = residuo(p), residuo(q)
    check(sum(A) == sum(B) == 0 and mu != 0, "centrado", mu)
    pred = q*sum(a*a for a in A)+p*sum(b*b for b in B)
    valores = set()
    for a, b in product(range(p), range(q)):
        # q D_alpha = p I_p - q I_q. Cálculo en I sin plegado.
        f = {y: p*(y % p == a)-q*(y % q == b) for y in range(1, n+1)
             if y % p == a or y % q == b}
        H = {y for y in f if f[y] == p-q}
        x0, = H.intersection(J)
        energia = 0
        for x in J:
            salida = sum(v*k.get(x-y, 0) for y, v in f.items())
            err = salida-N*N*(p*(x % p == a)-1)
            check(err == A[(x-a) % p]-B[(x-b) % q], "referencia de (17)", x, a, b)
            energia += err*err
        check(energia == pred, "energía de las frecuencias distintas", a, b)
        y0 = sum(v*k.get(x0-y, 0) for y, v in f.items() if y not in H)
        valores.add(Q(y0, q*N*N))
    check(len(valores) == 1 and min(valores) > Q(3, 4), "entrada recortada", valores)
    return len(J), pred, min(valores)


def maximo_real(columnas):
    # Las rectas ortogonales a cada columna delimitan los sectores
    # de signos. Se toma un lado y el otro con una perturbación formal.
    mejor = 0
    for a, b in columnas:
        for lado in (-1, 1):
            x = y = 0
            for c, d in columnas:
                signo = 1 if (b*c-a*d, lado*(a*c+b*d)) > (0, 0) else -1
                x += signo*c
                y += signo*d
            mejor = max(mejor, x*x+y*y)
    # Contraste por la forma primal real. Guardar solo la mayor
    # ordenada por abscisa basta por la simetría central del conjunto.
    extremos = {0: 0}
    for a, b in columnas:
        siguientes = {}
        for x, y in extremos.items():
            for signo in (-1, 1):
                u, w = x+signo*a, y+signo*b
                siguientes[u] = max(siguientes.get(u, w), w)
        extremos = siguientes
    primal = max(x*x+y*y for x, y in extremos.items())
    check(mejor == primal, "máximo real por dos vías", mejor, primal)
    return mejor


def dualidad(solo_reales):
    # (18) con h=2/n. Se calcula n N^4 U_n(h)^2. No se usa la banda C.
    n, N = 60, 30
    A = banda(n, 15, 16, 40)
    check(N**6 <= n**5 < (N+1)**6 and A == (5,), "parámetros de (18)")
    k = triangular(N, A)
    v = [(k.get(N-j, 0), k.get(N+1-j, 0)) for j in range(1, n+1)]
    check(all(a*a+b*b > 0 for a, b in v), "columnas no nulas")
    real = maximo_real(v)
    # Testigo complejo alineado con (965,124+957i), redondeando hacia cero.
    L = 10**6
    f, pesos = [], []
    for a, b in v:
        x, y = 965*a+124*b, 957*b
        r = x*x+y*y
        pesos.append(isqrt(r))
        u, w = [((j > 0)-(j < 0))*isqrt(L*L*j*j//r) for j in (x, y)]
        check(u*u+w*w <= L*L, "entrada compleja")
        f.append((u, w))
    inferior = Q(sum(sum(col[i]*z[j] for col, z in zip(v, f))**2
                     for i in range(2) for j in range(2)), L*L)
    d, e, c = [sum(Q(col[i]*col[j], t) for col, t in zip(v, pesos))
               for i, j in [(0, 0), (1, 1), (0, 1)]]
    check(d == e, "reflexión", d, e)
    superior = real if solo_reales else sum(pesos)*(d+abs(c))
    check(inferior <= superior, "(18) en J", (N, N+1), "inferior", inferior,
          "superior", superior)
    check(real < inferior and superior-inferior < 200, "separación de fases")
    return real, inferior.numerator//inferior.denominator, -(-superior//1)


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    dual = dualidad(bool(sys.argv[1:]))
    print("CONTROL_OK dual", *dual, "dilataciones", *dilataciones(),
          "perfiles", *perfiles(), "divisores", *divisores(),
          "centros", *centros(), "interior", *interior())


if __name__ == "__main__":
    main()
