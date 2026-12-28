"""B-351. Controles exactos con enteros, racionales y pares para Q(raíz de 3)."""
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt, prod
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def exponentes():
    e0 = sum(F(1, factorial(j)) for j in range(16))
    e1 = e0 + F(17, 16 * factorial(16))
    exigir(F(".36795")*e0 > 1 and 19 < 7*e0, "extremos")
    exigir(F(".37302475") < (7-17/e0)/2 < (7-17/e1)/2 < F(".37302476"),
           "límite con primo")
    v0, b = F(".368"), F(".37")
    for v in (1/e1, v0, F(7, 19), b):
        m, t = 1-2*v, 3*v-1
        exigir(-m+(4*v-1)/2 == (8*v-3)/2 < 0, "cola", v)
        exigir(-m+t == 5*v-2 < 0, "sin primo", v)
        exigir(-m+v/2+3*t/4 == (19*v-7)/4, "con primo", v)
        exigir(-m+b/2+3*t/4 == (17*v+2*b-7)/4, "transferencia", v)
        exigir(5*t/2 < 1/e1 and 5*v/2 < 1 and t > F(".04"), "retiro", v)
        exigir(F(".39") < 3*v/2 and F(".01") < t, "grado", v)
    exigir(1-F(1, 2)-F(5, 4)-F(5, 2) == -F(13, 4), "logaritmos")
    p, q, d = 4-10*v0, (7-17*v0-2*b)/2, v0-3*(3*b-1)/2
    exigir((p, q, d) == (F(".32"), F(".002"), F(".203")), "ejemplos")
    return tuple(map(str, (p, q, d)))


def no_negativo(a, b):
    """Signo exacto de a + b sqrt(3)."""
    if b == 0:
        return a >= 0
    if b > 0:
        return a >= 0 or a*a <= 3*b*b
    return a >= 0 and a*a >= 3*b*b


def espectro(h):
    """Máximo de 2 |suma h(x) exp(2 pi i k x/12)|² sin normalización."""
    c = [(2, 0), (0, 1), (1, 0), (0, 0), (-1, 0), (0, -1),
         (-2, 0), (0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)]
    a, b = 0, 0
    sa, sb = 0, 0
    for k in range(12):
        t, w = 0, 0
        for i, j in product(range(12), repeat=2):
            u, v = c[(k*(i-j)) % 12]
            t += h[i]*h[j]*u
            w += h[i]*h[j]*v
        exigir(no_negativo(t, w), "módulo cuadrado", k)
        sa += t
        sb += w
        if no_negativo(t-a, w-b):
            a, b = t, w
    exigir((sa, sb) == (24*sum(x*x for x in h), 0), "Parseval")
    return a, b


def norma(h, fa, fb, g, r, pi, sigma):
    a, b = espectro(h)
    s = sum(fa[i]*fb[j]*g[i][j]*h[(pi[i]+sigma[j]) % 12]
            for i, j in product(range(12), repeat=2))
    t = r*sum(x*x for x in fa)*sum(y*y for y in fb)
    exigir(no_negativo(t*a-2*s*s, t*b),
           "coste de la máscara", "2S²", 2*s*s, "cota", (t*a, t*b))
    return s


def matrices():
    h = [5, -4, 1, 1, -3, 5, -6, 8, 3, -2, -1, -5]
    fa = [(i*i+1) % 7 for i in range(12)]
    fb = [(3*i+4) % 11-2 for i in range(12)]
    cuenta, maximo = 0, 0
    for p in (1, 5, 7, 11):
        pi = [(p*i+3) % 12 for i in range(12)]
        sigma = [9, 3, 11, 0, 7, 1, 5, 6, 10, 4, 2, 8]
        for r in range(1, 9):
            aviso = [(i*i+p+i//2) % r for i in range(12)]
            g = [[(j*(a+1)+a) % 3-1 for j in range(12)] for a in aviso]
            s = norma(h, fa, fb, g, r, pi, sigma)
            # La igualdad de dos clases tiene coste de factorización uno.
            mismo = [[int((i+j+2) % r == 0) for j in range(12)] for i in range(12)]
            t = norma(h, fa, fb, mismo, 1, pi, sigma)
            cuenta += 2
            maximo = max(maximo, abs(s), abs(t))
    return cuenta, espectro(h), maximo


def signos_libres():
    h = [5, -4, 1, 1, -3, 5, -6, 8, 3, -2, -1, -5]
    g = [[1 if h[(i+j) % 12] > 0 else -1 for j in range(12)] for i in range(12)]
    # Error deliberado: hacer gratis la matriz que lee el signo de h.
    norma(h, [1]*12, [1]*12, g, 1, list(range(12)), list(range(12)))


def retiro():
    n = 2003
    ps = [13, 17, 19, 23, 29, 31, 37, 41, 43]
    exigir(min(ps)**3 > n and max(ps)**2 < n, "rango")
    altos, total, antes, despues = [], 0, 0, 0
    for x in range(1, n+1):
        d = sum((x-n) % p == 0 for p in ps)
        if d > 2*isqrt(len(ps)):
            altos.append(x)
            total += d*d
        antes += d*(d-1)
        if d <= 2*isqrt(len(ps)):
            despues += d*(d-1)
    exigir(altos == [n] and total <= 2*len(ps)**2, "poda")
    exigir(antes-despues == len(ps)*(len(ps)-1), "coste exacto")
    return total, antes, despues


def leyes():
    n = 337
    ps = [7, 11, 13, 17, 19]
    exigir(min(ps)**3 > n and ps[-1]*ps[-2] < n, "dimensiones")
    registros = []
    for origen in (0, 5, 23):
        act = [()] + [tuple(p for p in ps if (x-origen*(p//2)) % p == 0)
                      for x in range(1, n+1)]
        d = list(map(len, act))
        nu = [t*(t-1) for t in d]
        exigida = sum(sum((x-origen*(p//2)) % p == (x-origen*(q//2)) % q == 0
                           for x in range(1, n+1)) for p, q in product(ps, ps) if p != q)
        exigir(sum(nu) == exigida, "cruces")
        for x in range(1, n+1):
            marcas = [int(p in act[x])*(d[x]-1) for p in ps]
            exigir(min(marcas) >= 0 and sum(marcas) == nu[x], "etiquetas")
            exigir(sum(z*z for z in marcas) <= d[x]**3, "energía de las etiquetas")
        # Transferencia desde uno a otro conjunto de pesos en el mismo grupo.
        otra = nu[:]
        for x in range(1, n+1):
            otra[x] = ((x+origen) % 4)*nu[x]+int(x % 71 == 0)
        a = [v*sum(otra) for v in nu]
        b = [v*sum(nu) for v in otra]
        minimo = [min(i, j) for i, j in zip(a, b)]
        exigir(sum(a) == sum(b) > 0, "peso")
        errores = [0, 0]
        masas = [0, 0, 0]
        ventaja = [0, 0]
        for x, y in product(range(1, n+1), repeat=2):
            z = (3*x+5*y+7-1) % n+1
            if (not a[x] and not b[x]) or (not a[y] and not b[y]):
                continue
            m = minimo[x]*minimo[y]*minimo[z]
            masas[2] += m
            for i, v in enumerate((a, b)):
                t = v[x]*v[y]*v[z]
                masas[i] += t
                cota = ((v[x]-minimo[x])*v[y]*v[z]+v[x]*(v[y]-minimo[y])*v[z]
                        +v[x]*v[y]*(v[z]-minimo[z]))
                exigir(0 <= t-m <= cota, "producto", x, y, z)
                errores[i] += cota
            if nu[x] and nu[y]:
                s = 0
                for p in act[x]:
                    for q in act[x]:
                        if p == q:
                            continue
                        j = (x*q+p) % 5
                        s += int((p*y+j) % 11 < 4)
                ventaja[0] += s*nu[y]
                ventaja[1] += s*nu[y]*nu[z]
        exigir(masas[0]+masas[1]-2*masas[2] <= sum(errores), "transferencia")
        exigir(masas[0] > 0 and masas[1] > 0, "tercer sitio")
        p0 = F(ventaja[0], sum(nu)**2)
        p1 = F(ventaja[1]*sum(otra)**3, masas[0])
        exigir(0 <= p0 <= 1 and 0 <= p1 <= 1, "probabilidad")
        registros.append((sum(nu), str(p0), str(p1)))
    return registros


def adivinar():
    n, ps = 337, [7, 11, 13, 17, 19]
    total, mayor = 0, 0
    for p in ps:
        xs = [x for x in range(1, n+1) if (x-4) % p == 0]
        for h in range(n):
            zs = [(x+h-1) % n+1 for x in xs]
            if any((z-4) % p == 0 for z in zs):
                exigir(h % p == 0 or (h-n) % p == 0, "mismo primo", p, h)
            for q in ps:
                if q == p:
                    continue
                conteo = [0]*q
                for z in zs:
                    conteo[z % q] += 1
                exigir(max(conteo)*p*q <= 2*n+2*p*q, "dos traslaciones", p, q, h)
                mayor = max(mayor, max(conteo))
                total += q
    return total, mayor


def principal():
    if sys.argv[1:] == ["--self-test"]:
        signos_libres()
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", exponentes(), matrices(), retiro(), leyes(), adivinar())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
