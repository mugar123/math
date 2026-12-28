"""Verificación determinista y exhaustiva de la construcción de marcadas.md."""

from itertools import permutations
from collections import Counter


def arista(q, x, y):
    assert q >= 4 and x != y
    if q == 4:
        z, w = sorted(set(range(q)) - {x, y})
        a = (x, y, z, w)
        if sum(u > v for j, v in enumerate(a) for u in a[:j]) % 2:
            z = w
        return frozenset((x, z))
    d = (y - x) % q
    a = -d if d in {1, q - 1} else d
    return frozenset(((x + a) % q, (x + a + 1) % q))


def familia(q):
    if q <= 2:
        return [(tuple(range(q)), x) for x in range(q)]
    if q == 3:
        return [(tuple((z, 0, 3 - z)[(y - x) % 3] for y in range(3)), x)
                for x in range(3) for z in (1, 2)]
    puntos = range(q)
    salida = []
    for x in puntos:
        vecinos = [[] for _ in puntos]
        for y in puntos:
            if x != y:
                e = arista(q, x, y)
                assert e.isdisjoint(arista(q, y, x))
                a, b = e
                vecinos[a].append((y, b))
                vecinos[b].append((y, a))
        for z in puntos:
            p = [-1] * q
            p[x] = z
            cola = [z]
            for a in cola:
                for y, b in vecinos[a]:
                    if p[y] == -1:
                        p[y] = b
                        cola.append(b)
            assert sorted(p) == list(puntos)
            salida.append((tuple(p), x))
    return salida


def maximo_pequeno(q):
    # Búsqueda directa en G_q. Sólo se ejecuta para q <= 3.
    vertices = [(p, x) for p in permutations(range(q)) for x in range(q)]
    def busca(v):
        if not v:
            return 0
        p, x = v[-1]
        return max(busca(v[:-1]), 1 + busca([(r, y) for r, y in v[:-1]
                                              if p[y] != r[x]]))
    return busca(vertices)


def comprueba(q):
    v = familia(q)
    assert len(v) == (maximo_pequeno(q) if q <= 3 else q * q)
    assert len(set((x, p[x]) for p, x in v)) == len(v)
    for j, (p, x) in enumerate(v):
        assert sorted(p) == list(range(q))
        for i in range(j):
            r, y = v[i]
            assert p[y] != r[x]
    c = Counter(p for p, x in v)
    if q >= 5:
        assert len(c) == q * q
    return q, len(v), len(c), max(c.values())


if __name__ == "__main__":
    print("q, marcas, permutaciones distintas, multiplicidad máxima")
    for q in range(1, 33):
        print(*comprueba(q))
