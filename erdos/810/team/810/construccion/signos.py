"""Búsqueda exacta de cuadrados latinos con paridad antisimétrica.

Ejemplo reproducible
    python3 signos.py 300000 5000 3 7 11 19 23 3d 3dd 7d 11d

q representa el núcleo de Paley sobre el primo q. Cada d indica una
duplicación antes de normalizar. Sin aleatoriedad.
"""
import itertools
from math import isqrt
import resource
import sys
import time

resource.setrlimit(resource.RLIMIT_AS, (1450 * 1024**2, 1450 * 1024**2))
wall_start = time.monotonic()
cpu_start = time.process_time()


def budget():
    delay = (time.process_time() - cpu_start) / 0.53 - (time.monotonic() - wall_start)
    if delay > 0.0:
        time.sleep(delay)


def paley(q):
    assert q % 4 == 3 and not any(q % u == 0 for u in range(2, isqrt(q) + 1))
    residues = {j * j % q for j in range(1, q)}
    H = [[1] * (q + 1)]
    for x in range(q):
        H.append([-1] + [1 if (x == y or (y - x) % q in residues) else -1 for y in range(q)])
    return H


def double(H):
    n = len(H)
    T = [list(t) for t in zip(*H)]
    return [r + r for r in H] + [[-a for a in r] + r for r in T]


def normalize(H):
    # Se parte de una matriz H+Hᵀ=2I con primera fila toda +1.
    n = len(H)
    assert all(H[i][j] + H[j][i] == (2 if i == j else 0)
               for i in range(n) for j in range(n))
    assert all(H[0][j] == 1 for j in range(n))
    H = [[r[0] * a for a in r] for r in H]
    assert all(sum(a * b for a, b in zip(r, s)) == 0
               for r, s in itertools.combinations(H, 2))
    return H


def candidates(H, z, max_nodes, max_count):
    n = len(H)
    # plus[s] contiene las columnas i con signo + en H_{{s,i}} H_{{s,z}}.
    # H almacena aquí la tabla traspuesta, índice i antes de s.
    plus = [sum(1 << i for i in range(n) if H[i][s] == H[z][s]) for s in range(n)]
    full = (1 << n) - 1
    domains = [1 << z] + [full ^ plus[s] for s in range(1, n)]
    values = [z] + [-1] * (n - 1)
    results = []
    visited = 0

    def assign(left, masks):
        nonlocal visited
        visited += 1
        if not visited % 256:
            budget()
        if visited > max_nodes or len(results) >= max_count:
            raise TimeoutError
        if not left:
            assert len(set(values)) == n
            results.append(tuple(values))
            return
        r = min(left, key=lambda a: masks[a].bit_count())
        choices = masks[r]
        reduced = left - {r}
        while choices:
            bit = choices & -choices
            k = bit.bit_length() - 1
            choices ^= bit
            more = masks.copy()
            for s in reduced:
                more[s] &= ~plus[r] if plus[s] & bit else plus[r]
                if not more[s]:
                    break
            else:
                values[r] = k
                assign(reduced, more)
                values[r] = -1

    try:
        assign(set(range(1, n)), domains)
        complete = True
    except TimeoutError:
        complete = False
    return results, complete, visited


def latin(options, max_nodes):
    n = len(options)
    table = [None] * n
    nodes = 0

    def choose(opts):
        nonlocal nodes
        nodes += 1
        if nodes % 256 == 0:
            budget()
        if nodes > max_nodes:
            raise TimeoutError
        if not opts:
            return tuple(table)
        z = min(opts, key=lambda t: len(opts[t]))
        for option in opts[z]:
            table[z] = option
            reduced = {}
            for zz in opts:
                if zz != z:
                    candidates_left = [o for o in opts[zz] if all(a != b for a, b in zip(option, o))]
                    if not candidates_left:
                        break
                    reduced[zz] = candidates_left
            else:
                result = choose(reduced)
                if result:
                    return result

    try:
        return choose(dict(enumerate(options))), True, nodes
    except TimeoutError:
        return None, False, nodes


def verify(H, table):
    n = len(table)
    assert all(sorted(t) == list(range(n)) for t in list(table) + list(zip(*table)))
    # Una fila r y un color z determinan la columna table[z][r].
    for t in table:
        for r, s in itertools.combinations(range(n), 2):
            a, b = t[r], t[s]
            assert H[a][r] * H[b][r] * H[a][s] * H[b][s] == -1
    # Verificación directa de la tabla levantada.
    cells = {}
    for z, t in enumerate(table):
        for r, a in enumerate(t):
            for e in (-1, 1):
                cells[(r, e), (a, H[a][r] * e)] = z
    assert len(cells) == 2 * n * n
    for z in range(n):
        positions = [pair for pair, color in cells.items() if z == color]
        assert len(positions) == 2 * n
        for (r, a), (s, b) in itertools.combinations(positions, 2):
            assert r != s and a != b and ((r, b) not in cells or (s, a) not in cells)


def run(name, max_nodes, max_count):
    q = int(name.rstrip('d'))
    H = paley(q)
    for _ in range(name.count('d')):
        H = double(H)
    H = normalize(H)
    n = len(H)
    print(f'{name} order={n}', flush=True)
    opts = [[tuple(range(n))]]
    complete = True
    counts = []
    for z in range(1, n):
        choices, exhausted, nodes = candidates(H, z, max_nodes, max_count)
        counts.append((len(choices), exhausted, nodes))
        complete &= exhausted
        relevant = [f for f in choices if all(a != b for a, b in enumerate(f))]
        if not relevant:
            print(f'  failed z={z} before_filter={counts[-1]}', flush=True)
            return
        opts.append(relevant)
        budget()
    ans, exhausted, nodes = latin(opts, max_nodes)
    print(f'  counts={counts}')
    print(f'  Latin solution={bool(ans)} exhausted={complete and exhausted} nodes={nodes}')
    if ans:
        verify(H, ans)
        print(f'  witness={ans}')
    budget()


if __name__ == '__main__':
    max_nodes, max_count = map(int, sys.argv[1:3])
    for name in sys.argv[3:]:
        run(name, max_nodes, max_count)
