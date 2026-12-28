"""Verificación de las dos imágenes y del muestreo compartido de huecos."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product

from verifica_giros_completos import verify_proper, conflicts

DATA = [
    (7, [0, 2, 6], [0, 3, 2]),
    (11, [0, 9, 2, 5, 10], [0, 10, 1, 8, 5]),
]


def exact(n, X, Y):
    m = len(X)
    t = m//2
    assert 2*t+1 == m
    table = {((X[a]+j) % n, (Y[a]+j) % n): j
             for a in range(m) for j in range(n)}
    assert len(table) == m*n
    verify_proper(table)
    assert not conflicts(table)
    U = {((X[a]+j) % n, (Y[a]+j) % n):
         ((X[(a+1) % m]+j) % n, (Y[(a+1) % m]+j) % n)
         for a in range(m) for j in range(n)}
    assert set(U) == set(U.values()) == set(table)
    assert all(table[e] == table[U[e]] for e in table)
    H = None
    V = dict(zip(table, table))
    for k in range(m):
        load = Counter((x, V[x, y][1]) for x, y in table)
        assert len(load) == m*n
        if k <= t:
            assert load == Counter(table.keys())
        elif H is None:
            H = set(load)
        else:
            assert set(load) == H
        V = {e: U[z] for e, z in V.items()}
        assert all((V[e] == e) == (k == m-1) for e in V)
    assert H and not H.intersection(table)
    print("Orden", n, "pasos por sentido", t, "tamaños", len(table), len(H),
          "diferencias en H", sorted({(y-x) % n for x, y in H}))


def sampling():
    # Cada lista contiene m*t huecos distintos por inyección.
    # Para la comprobación de momentos sólo importa el patrón de coincidencias.
    for k, sets in [
        (5, [(0, 2, 3), (2, 1, 4), (0, 3, 4)]),
        (12, [tuple(range(10)), tuple(range(2, 12)), tuple(reversed(range(10)))])
    ]:
        probabilities = [Fr(1+(2*j+1) % 4, 4) for j in range(k)]
        weights = [Fr(1, 6), Fr(1, 5), Fr(1, 11)]
        expected = Counter()
        for bits in product(range(2), repeat=k):
            p = Fr(1)
            for x, b in zip(probabilities, bits):
                p *= x if b else 1-x
            if p == 0:
                continue
            values = []
            for i, marks in enumerate(sets):
                w = weights[i]
                for z in marks:
                    w *= bits[z]/probabilities[z]
                values.append(w)
                expected[i] += p*w
                for z in marks:
                    expected[i, z] += p*w*bits[z]
            for i, j in product(range(len(sets)), repeat=2):
                expected['prod', i, j] += p*values[i]*values[j]
        for i, marks in enumerate(sets):
            assert expected[i] == weights[i]
            for z in marks:
                assert expected[i, z]/probabilities[z] == weights[i]/probabilities[z]
        for i, j in product(range(len(sets)), repeat=2):
            val = weights[i]*weights[j]
            for z in set(sets[i]).intersection(sets[j]):
                val /= probabilities[z]
            assert expected['prod', i, j] == val
        print("Huecos", k, "subconjuntos enumerados", 2**k,
              "primer y segundo momento exactos")


if __name__ == "__main__":
    for data in DATA:
        exact(*data)
    sampling()
