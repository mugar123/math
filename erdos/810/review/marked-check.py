"""Verificación independiente del conjunto marcado de team/810/obstruccion.

Python estándar. Se compara al final con la implementación del autor.
"""

from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import runpy
import subprocess
import sys


BASE = Path(__file__).resolve().parents[1] / "team/810/obstruccion"
AUTHOR = BASE / "verifica_marcadas.py"


def independent_counts(q):
    """Probar todos los subconjuntos, sin usar la partición en cliques."""
    V = [(p, x) for p in permutations(range(q)) for x in range(q)]
    edges = [(1 << i) | (1 << j) for j, (p, x) in enumerate(V)
             for i, (t, y) in enumerate(V[:j]) if p[y] == t[x]]
    counts = Counter()
    for subset in range(1 << len(V)):
        if not any(subset & edge == edge for edge in edges):
            counts[subset.bit_count()] += 1
    assert max(counts) == [0, 1, 2, 6][q]
    print("G", q, "vertices", len(V), "aristas", len(edges),
          "independientes por tamaño", [counts[t] for t in range(max(counts) + 1)])


def direct_family(q):
    X = range(q)
    if q <= 2:
        return [(tuple(X), x) for x in X]
    if q == 3:
        return [(p, x) for p in permutations(X) for x in X if p[(x + 1) % q] == 0]
    result = []
    for x, z in product(X, repeat=2):
        if q == 4:
            # Ciclos escritos explícitamente. Cambiar la raíz permuta dos imágenes.
            i, j, k = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)][x]
            base = {i: j, j: k, k: i, x: x}
            p = tuple({x: z, z: x}.get(base[y], base[y]) for y in X)
        else:
            # Camino lineal x+1, x+2, ..., x. En el corte h se escoge
            # el extremo situado en la componente que no contiene a z.
            path = [(x + h + 1) % q for h in X]
            root = path.index(z)
            def value(y):
                if x == y:
                    return z
                h = path.index(y)
                h = {0: q - 2, q - 2: 0}.get(h, h)
                return path[h + int(root <= h)]
            p = tuple(map(value, X))
        result.append((p, x))
    return result


def check_rows(q, vertices):
    """Criterio exacto por conjuntos de imágenes, también en potencias."""
    images = [[0] * q for _ in range(q)]
    rows = Counter()
    for p, x in vertices:
        assert len(p) == q and set(p) == set(range(q))
        rows[p] += 1
        assert not images[x][x] & (1 << p[x])
        for y, z in enumerate(p):
            images[x][y] |= 1 << z
    assert all(not images[x][y] & images[y][x]
               for x, y in combinations(range(q), 2))
    if q >= 4:
        assert all(images[x][x].bit_count() == q for x in range(q))
    return rows


def power(q, k):
    n = q ** k
    X = list(product(range(q), repeat=k))
    code = {x: j for j, x in enumerate(X)}
    def vertices():
        for word in product(direct_family(q), repeat=k):
            p, x = zip(*word)
            row = tuple(code[tuple(u[v] for u, v in zip(p, y))] for y in X)
            yield row, code[x]
    rows = check_rows(n, vertices())
    assert sum(rows.values()) == n * n
    assert len(rows) == (10 if q == 4 else q * q) ** k
    assert max(rows.values()) == (2 if q == 4 else 1) ** k
    print("producto", q, k, "marcas", sum(rows.values()), "filas", len(rows),
          "multiplicidad máxima", max(rows.values()))


def all_maxima_four():
    """Si hay 16 marcas, cada S_xy tiene tamaño 2 y S_yx es su complemento.

    Para cada una de las seis parejas no ordenadas se prueban las seis
    opciones. Al fijar x y sus tres conjuntos se enumeran las 24 permutaciones
    sin ninguna hipótesis de árbol o de simetría.
    """
    X = range(4)
    pairs = list(combinations(X, 2))
    masks = [sum(1 << x for x in e) for e in pairs]
    admissible = [{} for _ in X]
    for x in X:
        Y = [y for y in X if x != y]
        for triple in product(masks, repeat=3):
            block = [p for p in permutations(X)
                     if all(mask & (1 << p[y]) for y, mask in zip(Y, triple))]
            if {p[x] for p in block} == set(X):
                assert len(block) == 4  # unívoca, constatado por enumeración
                admissible[x][triple] = block
    counts, peak = Counter(), 0
    for choice in product(masks, repeat=6):
        directed = dict(zip(pairs, choice))
        directed.update({(y, x): 15 ^ m for (x, y), m in zip(pairs, choice)})
        family = []
        for x in X:
            key = tuple(directed[x, y] for y in X if x != y)
            block = admissible[x].get(key)
            if block is None:
                break
            family.extend((p, x) for p in block)
        else:
            rows = check_rows(4, family)
            counts[len(rows)] += 1
            peak = max(peak, max(rows.values()))
    assert sum(counts.values()) == 2112 and min(counts) == 10 and peak == 2
    print("G 4 sistemas ensayados", 6 ** 6, "óptimos", sum(counts.values()),
          "por número de filas", sorted(counts.items()), "multiplicidad máxima", peak)


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    for q in range(1, 4):
        independent_counts(q)
    all_maxima_four()
    for q in range(1, 65):
        rows = check_rows(q, direct_family(q))
        if q == 4:
            assert Counter(rows.values()) == {1: 4, 2: 6}
        if q >= 5:
            assert len(rows) == q * q
    print("construcción directa y disyunción de soportes para 1 <= q <= 64")
    for q in (4, 5):
        power(q, 3)
    author = runpy.run_path(str(AUTHOR))
    for q in range(1, 33):
        assert sorted(author["familia"](q)) == sorted(direct_family(q))
    out = subprocess.check_output([sys.executable, "-B", str(AUTHOR)], cwd=BASE)
    assert out == (BASE / "verificacion_marcadas.txt").read_bytes()
    print("coincidencia exacta con las familias del autor para 1 <= q <= 32")
    print("salida original reproducida byte a byte")


if __name__ == "__main__":
    main()
