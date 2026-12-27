"""Orquestador. Reproduce el ejemplo de 16 sitios del revisor lectura_cruce.

Distingue un único traslado con dos propiedades simultáneas de dos medias
separadas, incluyendo la mutación de heredar el tope inicial de ternas.
"""
from fractions import Fraction as Q
import sys


def require(ok, message):
    if not ok:
        print("VIOLATION:", message)
        sys.exit(10)


S, T = (3, 5, 7), (11, 13)
I = range(1, 17)
W = {i: Q(int(4 <= i <= 14) + int(6 <= i <= 12), 18) for i in I}


def verify():
    altered = sys.argv[1:] == ["--self-test"]
    require(altered or not sys.argv[1:], "opción desconocida")
    initial = dict(zip((2,) + S + T, (0, 0, 1, 0, 2, 5)))
    require(all(any(i % p == a for p, a in initial.items()) for i in I), "antes del salto")
    prices = [max(sum(W[i] for i in I if i % p == a) for a in range(p)) for p in S+T]
    require(sum(W.values()) == 1 and sum(prices) == Q(17, 18)
            and [18*z for z in prices] == [6, 4, 3, 2, 2], "certificado estricto")
    alpha, beta = [sum(Q(1, p) for p in band) for band in (S, T)]
    target = alpha * beta - Q(6, 54)
    average_cap = beta**2 + Q(4, 54)
    uniform_cap = max(W.values()) * (16 * beta**2 + 4)
    require(target == Q(107, 45045) and average_cap == Q(56450, 552123)
            and uniform_cap == Q(91012, 184041), "umbrales")

    rows = []
    for j in range(55):
        x, y = [{i: sum((i+18-j) % p == 0 for p in band) for i in I} for band in (S, T)]
        product = sum(W[i] * x[i] * y[i] for i in I)
        second = sum(W[i] * y[i] * (y[i] - 1) for i in I)
        triples = sum(v*(v-1)*(v-2) for v in x.values() if v*v <= 4*len(S))
        rows.append((j, product, second, triples))
    first = rows.pop(0)
    require(first[1] == first[3] == 0, "origen")
    good = [row for row in rows if row[1] >= target]
    require([r[0] for r in good] == list(range(22, 33)), "traslados")
    require(sum(r[1] for r in rows) >= 54*target, "media del cruce")
    require(sum(r[2] for r in rows)/54 == Q(1, 27) < average_cap, "media de parejas")
    require(all(r[2] <= uniform_cap for r in rows), "cota uniforme de parejas")
    require(all(r[2] > average_cap and r[3] == 6 for r in good), "frontera simultánea")
    if altered:
        require(any(r[3] <= first[3] for r in good), "el tope inicial no sobrevive al traslado")
    print("CONTROL_OK n 16 favorables 11 pares_media 1/27 ternas 0 -> 6")


if __name__ == "__main__":
    verify()
