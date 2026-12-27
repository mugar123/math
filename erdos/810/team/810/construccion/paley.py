"""Emparejamientos compatibles en grafos de diferencias de potencias.

Ejemplo reproducible (CPython 3.12)
    python3 paley.py 2 300000 3 5 7 11 13 17 19 23 29 31

No hay aleatoriedad. El límite cuenta nodos del árbol de búsqueda, no horas.
En una ejecución truncada se imprime solo una cota inferior con testigo.
"""
from __future__ import annotations

import itertools
from math import isqrt
import resource
import sys
import time

# Tope de memoria y uso medio de CPU por proceso.
resource.setrlimit(resource.RLIMIT_AS, (1450 * 1024**2, 1450 * 1024**2))
wall_start = time.monotonic()
cpu_start = time.process_time()


def budget():
    delay = (time.process_time() - cpu_start) / 0.53 - (time.monotonic() - wall_start)
    if delay > 0.0:
        time.sleep(delay)


def search(p: int, k: int, limit: int):
    assert p >= 3 and not any(p % u == 0 for u in range(2, isqrt(p) + 1))
    assert k >= 2 and (p - 1) % k == 0
    S = {pow(j, k, p) for j in range(1, p)}
    assert len(S) == (p - 1) // k

    def occupied(x, y):
        return (y - x) % p in S

    def compatible(pair, other):
        x, y = pair
        u, v = other
        return not (occupied(x, v) and occupied(u, y))

    # Por transitividad, una arista se puede llevar a (0, 1).
    base = (0, 1)
    pairs = [
        (x, y)
        for x in range(p)
        for y in range(p)
        if occupied(x, y) and compatible(base, (x, y))
    ]
    n = len(pairs)
    neighbors = []
    for i, a in enumerate(pairs):
        neighbors.append(sum(1 << j for j, b in enumerate(pairs) if compatible(a, b)))
        if not i % 8:
            budget()
    assert all(not ((bitset >> i) & 1) for i, bitset in enumerate(neighbors))

    best = [base]
    nodes = 0

    def color_order(mask):
        # Colorear vorazmente el grafo de compatibilidad. Dentro de cada
        # clase de color solo cabe una arista del emparejamiento.
        out = []
        color = 0
        while mask:
            color += 1
            rest = mask
            while rest:
                bit = rest & -rest
                v = bit.bit_length() - 1
                mask ^= bit
                rest &= mask & ~neighbors[v]
                out.append((v, color))
        return out

    def expand(chosen, mask):
        nonlocal best, nodes
        nodes += 1
        if nodes % 512 == 0:
            budget()
        if nodes > limit:
            raise TimeoutError
        if len(chosen) > len(best):
            best = chosen.copy()
        if len(chosen) + mask.bit_count() <= len(best):
            return
        for v, color in reversed(color_order(mask)):
            if len(chosen) + color <= len(best):
                return
            chosen.append(pairs[v])
            expand(chosen, mask & neighbors[v])
            chosen.pop()
            mask ^= 1 << v

    try:
        expand([base], (1 << n) - 1)
        status = '='
    except TimeoutError:
        status = '>='
    assert len(set(x for x, _ in best)) == len(set(y for _, y in best)) == len(best)
    assert all(occupied(x, y) for x, y in best)
    assert all(compatible(a, b) for a, b in itertools.combinations(best, 2))
    print(f'p={p} k={k} M{status}{len(best)} nodes={nodes} witness={best}', flush=True)
    budget()


if __name__ == '__main__':
    k, limit, *ps = map(int, sys.argv[1:])
    for p in ps:
        search(p, k, limit)
