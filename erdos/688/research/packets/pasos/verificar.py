"""B-82. Controles finitos exactos. Ejecutar sin argumentos o con --self-test."""
import argparse
from fractions import Fraction as F
from itertools import combinations
from math import gcd


def exigir(ok, caso):
    if not ok:
        print("VIOLATION:", caso)
        raise SystemExit(10)


def producto():
    base = (1, 2, 3, 5, 6, 9, 10, 15, 30, 45)
    primos = (2, 3, 5)
    for mask in range(1, 1 << len(base)):
        D = {d for i, d in enumerate(base) if (mask >> i) & 1}
        B = {d*p for d in D for p in primos}
        V = B | D
        E = sum(v*p in V for v in V for p in primos)
        exigir(len(D)*len(primos) <= E and 2**E <= len(V)**len(V), (D, E))
    print("productos 1023 familias")


def etiquetas():
    cuenta = 0
    for s, S, L, K in [(3, 2, 2, 8), (5, 4, 2, 11), (3, 2, 3, 11)]:
        for a in range(1, s):
            for e in (-1, 0, 1):
                paso = F(a, s) + F(e, s*K)
                for origen in (F(0), F(1, 7), F(99, 100)):
                    celdas = [int(((origen+t*paso) % 1)*S) for t in range(K)]
                    for mask in range(1, 1 << K):
                        masa = mask.bit_count()
                        buenas = []
                        for r in range(s):
                            fila = range(r, K, s)
                            if 2*K*sum((mask >> t) & 1 for t in fila) >= masa*len(fila):
                                buenas.append(r)
                        exigir(4*K*len(buenas) >= masa*s, ("densidad", s, mask))
                        tags = {celdas[r] for r in buenas}
                        exigir(6*len(tags) >= len(buenas), ("etiquetas", s, mask))
                        for r in buenas:
                            exigir(all(min((celdas[t]-celdas[r]) % S,
                                           (celdas[r]-celdas[t]) % S) <= 2
                                       for t in range(r, K, s)), ("ventana", r, mask))
                        cuenta += 1
    print("etiquetas", cuenta, "casos")


def proyeccion(fallo):
    casos = 0
    for p in (5, 7, 11):
        for u in range(1, 14):
            for x in range(-4, 5):
                for d in (1, 2, 7, 21, 1001):
                    for t in range(5):
                        imagen = lambda y: (p*u*y // 13) % p
                        error = (imagen(x+t*d)-imagen(x)-t*imagen(d)) % p
                        exigir(error <= (0 if fallo else t),
                               ("acarreo", p, u, x, d, t, error))
                        casos += 1
        for D in combinations(range(1, 10), 4):
            # La malla de 2520*p subdivide cada salto de floor(p*d*theta).
            m = 2520*p
            # Para cada pareja se integra solo sobre su propia malla.
            for d, e in combinations(D, 2):
                k = p*d*e//gcd(d, e)
                exigir(m % k == 0, "malla")
                c = sum((p*d*i//k - p*e*i//k) % p == 0 for i in range(k))
                exigir(c*p <= 2*k, ("colisión", p, d, e))
    print("acarreos", casos, "y colisiones exactas")


def levantar():
    casos = 0
    for p in (7, 11, 13, 17):
        for q in range(2, p):
            m = p//q
            for b in range(p):
                fila = [1+(b+t*q) % p for t in range(m)]
                for mask in range(1 << m):
                    A = {x for t, x in enumerate(fila) if (mask >> t) & 1}
                    mejor = max(sum(x % q == r for x in A) for r in range(q))
                    exigir(2*mejor >= len(A), ("corte", p, q, b, mask))
                    casos += 1
    print("retornos", casos, "casos")


def margenes():
    beta = F(641, 1000)
    b = F(596968, 10**6)
    x = 1/b
    exigir(x > F(3, 2) and x**3-4*x+2 > 0, "raíz")
    for eta in [F(1, 10**i) for i in range(2, 8)]:
        eps = eta*(1-beta)/2
        exigir(1-(1-eta)*(1-beta+eps) > beta, ("margen", eta))
    for delta in [F(1, 10**i) for i in range(1, 7)]:
        lam = delta/10
        margen = delta-(2+2*beta)*lam
        exigir(margen > 0 and lam/4 < F(1, 10) and 1-lam/2 > F(89,100), ("inversa", delta))
    print("beta", float(beta), "corte", float(1-beta), "brecha", float(beta-b))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    proyeccion(parser.parse_args().self_test)
    producto()
    etiquetas()
    levantar()
    margenes()
    print("CONTROL_OK")
