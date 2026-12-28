"""Control exacto de (B8), (B9) y (B11) fuera de las bandas de exponentes."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
import sys


def exigir(condicion, mensaje):
    if not condicion:
        print("VIOLATION:", mensaje)
        raise SystemExit(10)


def primo(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def comprobar():
    # Exponentes en cienmilésimos.
    fila, techo, saltos = 50250, 36900, 12000
    Fourier = techo - fila // 2
    fallo = 2 * (Fourier + 100) - saltos
    exigir(Fourier + 100 < saltos and fallo == 11750, "absorción")
    exigir(techo + fallo + 90 - fila == -1510, "unión de colores")
    exigir(90 + max(49300 - fila, -100, saltos + techo - fila) == -10,
           "errores de intervalo")

    # Dos filas reales. Cada salto del centro queda en alguna columna.
    n, v, J = 18000, 13, 3
    P, S = (17, 19, 23, 29, 31), (71, 73)
    T = [q for q in range(199, 500) if primo(q)][:len(S) * len(P) * J]
    pasos = list(product(S, P, range(1, J + 1)))
    exigir(len(T) == len(pasos), "suficiencia de etiquetas")
    opciones = {q: (v + k*p*r) % q for q, (r, p, k) in zip(T, pasos)}
    b = sum(F(1, q) for q in T)
    htotal = 0
    verdadera, cambiada, cuenta = F(0), F(0), 0
    for r in S:
        N = (n-v)//r + 1
        exigir(2 * J * max(P) < N < P[0] * P[1], "longitud de fila")
        def marca(i):
            return sum((v+i*r) % q == z for q, z in opciones.items())
        f = {i: int(marca(i) >= 1) for i in range(-N, 2*N+1)}
        aciertos = [[p for p in P if (v+i*r-v) % p == 0] for i in range(N)]
        pares = Counter(q-p for A in aciertos for p in A for q in A if p != q)
        exigir(max(pares.values()) <= len(P), "repetición de una diferencia")
        # Recuperación de un producto a partir del residuo de llegada.
        for q in T:
            valores = {}
            for p, h, k in product(P, pares, range(1, J+1)):
                D = k*(p+h)
                z = (v + r*D) % q
                exigir(valores.setdefault(z, D) == D, "producto ambiguo")
        for color in range(2):
            intervalos, visitas = {}, []
            for p in P:
                indices = [i for i in range(N)
                           if p in aciertos[i] and (i >= N//2) == color]
                intervalos[p] = range(indices[0], indices[-1]+1)
                visitas.extend((i, p) for i in indices)
            ley = Counter()
            originales = {}
            for i, p in visitas:
                H = [q-p for q in aciertos[i] if q != p] or [0]
                originales[i, p] = H
                for h in H:
                    ley[h] += F(1, len(visitas)*len(H))
            exigir(sum(ley.values()) == 1, "marginal de h")
            directo, intercambio, por_h = F(0), F(0), F(0)
            for i, p in visitas:
                H = originales[i, p]
                for h in H:
                    for k in range(1, J+1):
                        directo += F(f[i+k*(p+h)], J*len(H))
                # Ley condicional de la diferencia de un segundo origen.
                for j, t in visitas:
                    Z = originales[j, t]
                    for h in Z:
                        for k in range(1, J+1):
                            intercambio += F(f[i+k*(p+h)], len(visitas)*J*len(Z))
            for h in range(-max(P), max(P)+1):
                htotal += 1
                suma = sum(f[i+k*(p+h)] for i, p in visitas for k in range(1, J+1))
                por_h += ley[h] * F(suma, J)
                media, coste = F(0), F(0)
                for p, I in intervalos.items():
                    sin_peso = sum(f[i+k*h] for i in I for k in range(1, J+1))
                    con_peso = sum(f[i+k*h] for i in I if i % p == 0
                                   for k in range(1, J+1))
                    exigir(F(sin_peso, J) <= len(I)*b+len(T), "columnas")
                    media += F(sin_peso, p)
                    coste += abs(con_peso - F(sin_peso, p))
                exigir(suma <= media + coste + J*(J+1)*len(P), "borde")
            if "--self-test" in sys.argv:
                intercambio = directo
            exigir(intercambio == por_h, "intercambio dentro del color")
            verdadera += directo
            cambiada += intercambio
            cuenta += len(visitas)
    exigir(verdadera > cambiada > 0, "detección del centro")
    print("CONTROL_OK", htotal, "cortes", cuenta, "visitas",
          verdadera/cuenta, cambiada/cuenta)


if __name__ == "__main__":
    comprobar()
