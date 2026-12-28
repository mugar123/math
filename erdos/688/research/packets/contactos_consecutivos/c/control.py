"""Control exacto de convenciones de C. Los exponentes asintóticos quedan fuera."""
from collections import Counter
from itertools import permutations
import sys

L, M, r = 127, 6, 53
n = L * M
P = {3: 0, 5: 1}
Q = {7: 120, 11: 120, 13: 120, 17: 279, 19: 279, 23: 279}


def exigir(condicion, texto):
    if not condicion:
        raise ValueError(texto)


def tramo(x):
    return (x - 1) // L


def mover(x, orden):
    j = tramo(x)
    return x + (orden[j] - j) * L


def comprobar(mutacion):
    exigir(max(P) * max(Q) < L < min(P) * r, "pasos")
    exigir(n < min(P) * min(Q) * r, "un solo encuentro triple")
    marcas = {x for x in range(1, n + 1)
              if sum((x - a) % q == 0 for q, a in Q.items()) >= 3}
    exigir({120, 279} <= marcas, "extremos genuinos")
    visitas = [(p, x) for p, a in P.items()
               for x in range(1, n + 1) if (x - a) % p == 0]
    T = Counter((x % r, tramo(x)) for p, x in visitas)
    base = Counter(x % r for p, x in visitas if x in marcas)
    original = tuple(range(M))
    inverso = original[::-1]
    exigir(T[(14, 0)] == T[(14, 2)] == 1, "grados de tramos")
    exigir(all(not any(mover(y, inverso) - mover(x, inverso) == p * r
                       for q, y in visitas if q == p and (y - x) % r == 0)
               for p, x in visitas), "inversión total")
    enlaces = [(p, x, x + p * r) for p, x in visitas if x + p * r <= n]
    histograma = Counter()
    mixtas = 0
    for orden in permutations(original):
        movidas = {mover(x, orden) for x in marcas}
        N = Counter((x % r, tramo(x)) for p, x in visitas if x in movidas)
        grados = Counter()
        for p, x, y in enlaces:
            b = x % r
            if (x in movidas and y in movidas and
                    all(4 * N[b, tramo(z)] >= 3 * T[b, tramo(z)] for z in (x, y))):
                grados[b] += 1
        histograma[max(grados.values(), default=0)] += 1
        if orden == original:
            exigir(grados[14] >= 1, "enlace original 120–279")
        juntas = Counter((mover(x, orden) if mutacion else x) % r
                         for p, x in visitas if x in marcas)
        exigir(juntas == base, "cambiar el nombre de la columna al transportar tramos")
        mixtas += sum(N.values())
    exigir(len(histograma) > 1, "cambio de las marcas")
    print("CONTROL_OK", "marcas", len(marcas), "visitas", len(visitas),
          "máximos", sorted(histograma.items()), "masa mezclada", mixtas)


if __name__ == "__main__":
    try:
        comprobar("--self-test" in sys.argv)
    except ValueError as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10)
