"""B-384 B. Controles exactos de tamaños, cupos y clases entre filas."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt
import sys


def exigir(hecho, texto):
    if not hecho:
        print("VIOLATION:", texto)
        raise SystemExit(10)


def primo(q):
    return q >= 2 and all(q % p for p in range(2, isqrt(q)+1))


def margenes():
    # Exponentes en diezmilésimos.
    bajo, alto, lista = 3690, 4975, 4900
    grado, opciones, grupo, bloque = 540, 130, 3, 1200
    N, T = 10000-alto, 4930
    pos = N-bloque
    base = 4*(bloque+N-T)
    primeros = pos+7*(grupo+N-3680-bloque)
    segundos = pos+7*(grupo+(grado+opciones)//2)
    exigir((base-primeros, base+8*opciones-segundos) == (319, 29),
           "conteo de caminos")
    exigir(2*T+140 == 10000 and N-lista == 125, "parejas y filas")
    exigir(max(opciones, N-lista)+grupo < 135 and 135+grupo < 139,
           "elección sin solapes")
    exigir(10000-alto-bajo+135-(10000-3680-lista)-49 == 1,
           "compañeros en muchos índices")
    exigir(10000-3680-lista+alto < min(2*lista, 3680+lista),
           "determinante")


def cupos():
    # Conjunto común de 32, s=64, h=1 y tres opciones por visita.
    opciones = [{i % 32, (i+7) % 32, (i+13) % 32} for i in range(64)]
    casos = peor = 0
    for tam in range(3):
        for retiro in combinations(range(32), tam):
            afectados = sum(len(A.difference(retiro)) < 2 for A in opciones)
            peor = max(peor, afectados)
            casos += 1
    exigir(casos == 529 and 0 < peor <= 4, "retirada de opciones")
    return casos, peor


def filas(alterar):
    x, p, q, r, n = 1500, 7, 23, 101, 10000
    llegadas = {1: 29, 3: 41}
    datos = [(0, 0), (1, 6), (2, 26 if alterar else 12), (6, -22)]
    clases = {Q: (x+k*p*r) % Q for k, Q in llegadas.items()}
    exigir(all(primo(j) for j in (p, q, r, *clases)), "primos básicos")
    sitios = set()
    racionales = []
    aciertos = 0
    for t, B in datos:
        y, s = x+p*q*t, r+B
        exigir(primo(s) and p*q*s > n, "fila")
        exigir(y % p == x % p and y % q == x % q, "clases iniciales")
        exigir(sum((u-y) % s == 0 for u in range(x % (p*q), n+1, p*q)) == 1,
               "unicidad en la fila")
        if t:
            Z = x-Fraction(p*q*r*t, B)
            racionales.append(Z)
        for k, Q in llegadas.items():
            z = y+k*p*s
            exigir(1 <= y <= n and 1 <= z <= n and z not in sitios,
                   "extremos")
            sitios.add(z)
            exigir((z-y) % (p*s) == 0 and k < Q and Q != q, "salto")
            marca = z % Q == clases[Q]
            exigir(marca == (t != 6 or k == 1), "columna de llegada común")
            exigir(marca == ((q*t+k*B) % Q == 0), "equivalencia modular")
            if marca and t:
                aciertos += 1
                for m, objetivo in ((q,x), (p,x), (r,x), (s,y), (Q,z)):
                    exigir(gcd(m, Z.denominator) == 1 and
                           (Z.numerator - objetivo*Z.denominator) % m == 0,
                           "centro racional")
    for (a, b), (c, d) in combinations(datos[1:], 2):
        det = a*d-b*c
        exigir(abs(det) < 29*41, "caja del determinante")
        comunes = [Q for k, Q in llegadas.items()
                   if (q*a+k*b) % Q == (q*c+k*d) % Q == 0]
        exigir(all(det % Q == 0 for Q in comunes), "determinante modular")
        exigir(len(comunes) < 2 or det == 0, "dos índices")
    exigir(racionales[0] == racionales[1] != racionales[2], "contraste")
    return aciertos, len(set(racionales))


if __name__ == "__main__":
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    margenes()
    print("CONTROL_OK retiros", cupos(), "aciertos y centros", filas(len(sys.argv)>1))
