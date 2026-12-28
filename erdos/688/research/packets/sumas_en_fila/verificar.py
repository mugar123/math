"""B-352. Contrastes enteros de las sumas dentro de una fila."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def exponente():
    for v in [F(46, 125), F(37, 100), F(3, 8)]:
        m, k, r = 1-v, 1-2*v, 3*v-1
        exigir(r+k == v and k+v == m, "escala", v)
        exigir((3*m-5*v)/2 == k/2-r == (3-8*v)/2 >= 0, "principal")
        exigir(v/2-k+r/4-(r-k/2) == -r/4 < 0, "media")
        exigir(r-k+r/2-(r-k/2) == (r-k)/2 < 0, "diagonal")
        exigir(2*(r-k) < r-k/2 and m/2 < 2*k, "retirada y suma")
        exigir(v/m <= F(3, 5), "límite")
    exigir(216*64*2 < 300**2 and 5*64*16 < 300**2, "copia")
    return str((3-8*F(37, 100))/2)


def primos(a, b):
    return [p for p in range(a+1, b+1)
            if p > 1 and all(p % i for i in range(2, isqrt(p)+1))]


def sitios(m, p, a):
    return list(range(1+(a-1) % p, m+1, p))


def pruebas_copias():
    cuentas = Counter()
    for P, m in [(37, 89), (127, 1491), (1024, 2251), (2048, 2051)]:
        S = primos(P, 2*P)
        s, k = len(S), (m+P-1)//P
        h = (k+1)//2
        exigir(P*P > m and 2*(k-h+1) >= k, "réplicas")
        for a in [lambda p: 1, lambda p: m-(p % 9),
                  lambda p: (3*p*p+5*p+17) % (m//2)+1]:
            X = {p: sitios(m, p, a(p)) for p in S}
            Y = {i: [] for i in range(1, m+1)}
            for p in S:
                for i in X[p]:
                    Y[i].append(p)
            H = [i for i in Y if len(Y[i])**2 > 4*s]
            A = sum(len(Y[i]) for i in H)
            exigir(A*A <= s*(A+len(H)**2) and 3*A <= 4*s, "grado alto")
            cuentas["grado alto"] += A
            marcas = 0
            for p in S:
                usadas = set()
                for t, i in enumerate(X[p]):
                    opciones = [r for r in Y[i] if r != p]
                    cuentas["recortadas"] += max(0, len(opciones)-2*k)
                    for r in opciones[:2*k]:
                        exigir(t < k and r not in usadas, "marca", p, r)
                        usadas.add(r)
                        marcas += 1
                        for j in range(k):
                            y, tau = X[p][0]+j*p, t-j
                            exigir((y+tau*p-a(r)) % r == 0 and abs(tau) < k, "traslado")
                            cuentas["negativas"] += int(tau < 0)
                for j0, b in product(range(k-h+1), range(-1, h+2)):
                    for clase in range(h):
                        c = b-(b-clase) % h
                        exigir(j0 <= j0+b-c < k and c % h == clase, "selección")
                        cuentas["selección"] += 1
            exigir(marcas == sum(len(v)*min(max(len(v)-1, 0), 2*k)
                                 for v in Y.values()), "balance (15)")
            cuentas["marcas"] += marcas
    exigir(len(cuentas) == 5 and min(cuentas.values()) > 0, "cobertura")
    return tuple(cuentas[t] for t in sorted(cuentas))


def absoluto4(f):
    """Suma sobre las 12 frecuencias de |F(j)|^4 sin normalizar.
    En Z[t]/(t^4-t^2+1), |F(j)|^2 es a+b*sqrt(3)."""
    dos_cos = [(2, 0), (0, 1), (1, 0), (0, 0), (-1, 0), (0, -1),
               (-2, 0), (0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)]
    a4 = b4 = 0
    for j in range(12):
        a, b = sum(x*x for x in f), 0
        for x in range(12):
            for y in range(x):
                u, v = dos_cos[(j*(x-y)) % 12]
                a += u*f[x]*f[y]
                b += v*f[x]*f[y]
        a4 += a*a+3*b*b
        b4 += 2*a*b
    exigir(b4 == 0, "parte irracional")
    return a4


def correlaciones():
    n = 12
    F0 = [1+(i*i+3*i) % 7 for i in range(n)]
    W = [sum(F0[x]**2*F0[(x+d) % n]**2 for x in range(n)) for d in range(n)]
    exigir(sum(W) == sum(x*x for x in F0)**2, "media de W")
    ocupados = Counter()
    energia = 0
    for p in (5, 7, 11):
        f = [F0[x]*((p*x+p+1) % 3-1) for x in range(n)]
        C = [sum(f[x]*f[(x+d) % n] for x in range(n)) for d in range(n)]
        exigir(absoluto4(f) == n*sum(x*x for x in C), "Parseval (14)", p)
        for d in range(-n+1, n):
            if d and d % p == 0:
                ocupados[d % n] += 1
                energia += W[d % n]
                exigir(C[d % n]**2 <= n*W[d % n], "mayorante")
    exigir(max(ocupados.values()) == 2 and energia <= 2*sum(W), "diferencias (13)")
    return sum(ocupados.values()), energia


def dibujos(repetir=False):
    m = 60
    total, mayor, testigos = 0, 0, 0
    for p, q in ([(11, 11)] if repetir else [(11, 13), (13, 19), (17, 11)]):
        X, Y = sitios(m, p, 2), sitios(m, q, 2)
        for e, h, t in product((1, -1), (1, -1), range(m)):
            z = lambda x, y: 1+(e*x+h*y+t-1) % m
            hist = Counter(z(x, y) for x in X for y in Y)
            exigir(max(hist.values()) <= 2, "más de dos parejas", p, q, e, h, t,
                   max(hist.values()))
            total += sum(hist.values())
            # (12) para el producto de dos marcas con signo, sin dividir.
            f = lambda x, y: (z(x, y)**2+5*t) % 17-8
            izq = sum((-1)**(x+y)*f(x, y) for x in X for y in Y)
            der = sum(abs(sum(f(x, y)*f(w, y) for y in Y)) for x in X for w in X)
            exigir(izq**2 <= len(Y)*der, "Cauchy (12)")
            for c in (23, 29, 31, 17 if p == 13 else 37):
                I = [[i for i, x in enumerate(X) if (z(x, y)-2) % c == 0] for y in Y]
                mayor = max(mayor, max(map(len, I)))
                exigir(mayor <= 2, "lista")
                a = sum(map(len, I))
                if not a or t % 7:
                    continue
                no_vacias = sum(bool(g) for g in I)
                con = sin = 0
                for xi in product((1, -1), repeat=len(X)):
                    doble = [2*sum(xi[i] for i in g)//max(1, len(g)) for g in I]
                    con += sum(sum(xi[i] for i in g)*s for g, s in zip(I, doble))
                    sin += sum(xi)*sum(doble)
                escala = 2*2**len(X)
                exigir(con == sin == escala*no_vacias, "promedio de signos")
                exigir(2*con >= escala*a and sin <= escala*len(Y), "ventaja")
                testigos += 1
    exigir(mayor == 2 and testigos > 0, "extremos de las listas")
    return total, mayor, testigos


def principal():
    if sys.argv[1:] == ["--self-test"]:
        dibujos(True)
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", exponente(), pruebas_copias(), correlaciones(), dibujos())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
