"""C-18. Pruebas discretas exactas, independientes de los teoremas analíticos."""
import argparse
from fractions import Fraction as F
from math import isqrt


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primo(k):
    return k >= 2 and all(k % i for i in range(2, isqrt(k) + 1))


def factores(m):
    salida = []
    i = 2
    while i*i <= m:
        while m % i == 0:
            salida.append(i)
            m //= i
        i += 1
    if m > 1:
        salida.append(m)
    return salida


def intervalos(falso):
    total = 0
    for n in range(13, 69):
        altos = [p for p in range(n//4+1, n+1) if primo(p)]
        for p in altos:
            for par in (0, 1):
                ocupacion = [0]*p
                for i in range(1, n+1):
                    if i % 2 == par:
                        ocupacion[i % p] += 1
                capacidad = 1 + int(2*p <= n and not falso)
                exigir(max(ocupacion) <= capacidad, "capacidad", n, p, par,
                       max(ocupacion), capacidad)
        for y in (3, 5, 9):
            if 4*y >= n:
                continue
            medios = [p for p in range(y+1, n//4+1) if primo(p)]
            for a in sorted(set(range(0, 2*n+1)) | {n*n, n*n+1}):
                b = n+1+a if a % 2 == 0 else -a
                dist = {abs(i-b) for i in range(1, n+1)}
                exigir(dist == set(range(a+1, a+n+1)), "origen", n, b)
                ds = range(1, y+1, 2)
                lista = [d*q for d in ds
                         for q in range(max(a//d, n//4)+1, (a+n)//d+1)
                         if primo(q)]
                lisos = {m for m in dist if m % 2 and max(factores(m), default=1) <= y}
                directo = {m for m in dist if m % 2 and
                           any(m % d == 0 and 4*(m//d) > n and primo(m//d) for d in ds)}
                exigir(len(lista) == len(directo) and set(lista) == directo
                       and not lisos & directo, "extremos o solapamiento", n, a, y)
                exigir(all(m % p for m in lisos | directo for p in medios),
                       "tramo fijo", n, a, y)
                total += 1
    return total


def cortes():
    # Cada par r<=s está en una única hoja diagonal o en dos hijos hermanos.
    for r in range(1, 65):
        for s in range(1, 65):
            usos = int(r == s)
            for k in range(6):
                i, j = (r-1) >> k, (s-1) >> k
                usos += int(i % 2 == 0 and j == i+1)
            exigir(usos == int(r <= s), "orden", r, s)
    for n in (64, 101, 1000, 4096):
        R = isqrt(n)
        for y in (3, 7, 13):
            fs = {m: factores(m) for m in range(1, 3*n+1, 2)}
            suaves = {m: f for m, f in fs.items() if not f or f[-1] <= y}
            pares = [a*b for a, f in suaves.items() if a >= R and a//f[-1] < R
                     for b, g in suaves.items() if a*b <= 3*n and (not g or f[-1] <= g[0])]
            exigir(sorted(pares) == [m for m in suaves if m >= R], "factorización", n, y)


def margenes():
    S = F(0)
    for d in (1, 3):
        S += 1/F(d)
    cercano = F(1, 2) + F(3, 4) + F(1, 12) - 1
    coste = (2*S + F(1, 2))/32
    exigir(cercano - coste > F(1, 6), "margen", cercano, coste)
    for k in range(1, 101):
        beta = F(k, 100)
        exigir((beta/2 - 2*beta/32)*4/beta - 1 > F(1, 6), "lejano", beta)
    print("margen cercano conservador", cercano-coste, float(cercano-coste))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    casos = intervalos(parser.parse_args().self_test)
    cortes()
    margenes()
    print("CONTROL_OK", casos, "intervalos")
