"""C contrasta la selección y la dilución de B-381 B §6."""
from fractions import Fraction as F
from itertools import product
from math import prod
import sys

N = 420
I = range(1, N+1)
P = {3: 1, 5: 1, 7: 1}
S = (17, 19)
L = {11: (1, 4), 13: (1, 5, 6), 23: (1,), 29: ()}


def exigir(sentencia, razon):
    if not sentencia:
        print("VIOLATION:", razon)
        raise SystemExit(10)


def masa(familia):
    return sum(F(1, p) for p in familia)


def grado(x, clases):
    return sum(x % p == b for p, b in clases.items())


def integral(probs):
    polinomio = [F(1)]
    for a in probs:
        polinomio = [x-a*y for x, y in zip(polinomio+[F(0)], [F(0)]+polinomio)]
    return sum(c / i for i, c in enumerate(polinomio, 1))


def principal(mutante):
    d = {x: grado(x, P) for x in I}
    s, sigma = masa(P), masa(S)
    baratos = {
        q: min(range(q), key=lambda b: sum(d[x] > 0 for x in I if x % q == b))
        for q in L
    }
    probs = {
        x: [F(int(x % q in bs), len(bs)) for q, bs in L.items() if bs] for x in I
    }
    m = {x: sum(probs[x]) for x in I}
    perfil, elegidas = {}, {}
    for r in S:
        for b in range(r):
            fila = [x for x in I if x % r == b]
            exacto = (F(r, N)/s) * sum(d[x] / (1+m[x]) for x in fila)
            esperado = 0
            for p, z in P.items():
                peso = F(1, len(P)) if mutante else F(1, p) / s
                esperado += peso * F(p*r, N) * sum(
                    1 / (1+m[x]) for x in fila if x % p == z
                )
            exigir(exacto == esperado, "ley de muestreo de P")
            perfil[r, b] = esperado
        elegidas[r] = min(range(r), key=lambda b: perfil[r, b])
    mu = {x: d[x] * grado(x, elegidas) / (N*s*sigma) for x in I}
    media = sum(perfil[r, elegidas[r]] / (r*sigma) for r in S)
    exigir(media == sum(mu[x] / (1+m[x]) for x in I), "normalización V0")

    def perdida(clases):
        return sum(max(0, d[x]+grado(x, clases)-1) for x in I)

    referencia = perdida(baratos)
    sorteos = 0
    for rho in [F(2, 5), F(4, 5), F(1)]:
        grupos = []
        for bs in L.values():
            if bs:
                grupos.append([(1-rho, None)] + [(rho/len(bs), b) for b in bs])
            else:
                grupos.append([(F(1), None)])
        total = coste = 0
        inversos, sorteados = dict.fromkeys(I, F(0)), dict.fromkeys(I, F(0))
        for linea in product(*grupos):
            peso = prod(x[0] for x in linea)
            parcial = {q: z for q, (_, z) in zip(L, linea) if z is not None}
            completo = {**baratos, **parcial}
            coste += peso * perdida(completo)
            total += peso
            sorteos += 1
            for x in I:
                inversos[x] += peso / (1+grado(x, completo))
                sorteados[x] += peso / (1+grado(x, parcial))
        exigir(total == 1, "probabilidad total")
        exigir(coste <= referencia + rho*(N*masa(L)+len(L)), "coste de sustitución")
        for x in I:
            valor = integral([rho*a for a in probs[x]])
            exigir(sorteados[x] == valor, "integral de dilución")
            exigir(inversos[x] <= valor <= 2 / (rho*(1+m[x])), "dilución puntual")
        exigir(sum(mu[x]*inversos[x] for x in I) <= 2*media/rho, "dilución agregada")
    print("CONTROL_OK", "columnas", len(perfil), "sorteos", sorteos, "sitios", N)


if __name__ == "__main__":
    principal("--self-test" in sys.argv)
