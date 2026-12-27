"""Verifica finitamente las identidades de la nota sobre recurrencia cuadrática."""
from random import Random

def multiply(x, y, n, polynomial):
    r = 0
    while y:
        if y & 1:
            r ^= x
        x, y = x << 1, y >> 1
        if x >= n:
            x ^= polynomial
    return r

def linear_table(n, rng):
    table = [0]
    while len(table) != n:
        x = rng.randrange(1, n)
        if x not in table:
            table.extend([y ^ x for y in table])
    return table

def check(a, rng):
    n = len(a)
    V = range(n)
    assert sorted(a) == list(V) and a[0] == 0
    inv = [None] * n
    for x, y in enumerate(a):
        inv[y] = x
    weights = [[0] * n for d in V]
    for s in V:
        for h in V:
            t = h ^ inv[h ^ a[s ^ h]]
            weights[t ^ s][s] += 1
    sign = [1 - 2 * (x.bit_count() & 1) for x in V]
    f = [rng.randrange(2) for x in V]
    ambiguity = []
    sizes = []
    for d in V:
        B = [a[d ^ x] ^ a[d] ^ a[x] for x in V]
        for j in range(n.bit_length() - 1):
            e = 1 << j
            assert all(B[x] ^ B[e] == B[x ^ e] for x in V)
        if d:
            assert B.count(0) == 2
        image = {x ^ B[x] for x in V}
        dual = [u for u in V if all(sign[u & x] == 1 for x in image)]
        sizes.append(len(dual))
        assert len(dual) * len(image) == n
        for s in V:
            assert weights[d][s] == len(dual) * ((s ^ a[d]) in image)
            assert weights[d][s] == sum(sign[u & (s ^ a[d])] for u in dual)
        ambiguity.append([sum(f[x] * f[x ^ d] * sign[u & x] for x in V) ** 2 for u in V])
    assert sum(sizes) <= 3*n
    # Transformada de Walsh bidimensional, sin normalización, y autotransformación M.
    W = [[sum(ambiguity[d][u] * sign[e & u] for u in V) for e in V] for d in V]
    for e in V:
        for t in V:
            assert sum(W[d][e] * sign[t & d] for d in V) == n * ambiguity[e][t]
    return (sum(sizes), sum(size == 1 for size in sizes), max(sizes))

if __name__ == '__main__':
    rng = Random(810)
    print("n, prueba, suma de tamaños de núcleos, núcleos triviales, máximo")
    for m in (3, 5, 7):
        n = 1 << m
        P = n | (4 if m == 5 else 2) | 1
        cube = [multiply(x, multiply(x, x, n, P), n, P) for x in range(n)]
        for trial in range(5):
            if trial:
                a = linear_table(n, rng)
                b = linear_table(n, rng)
                alpha = [b[cube[a[x]]] for x in range(n)]
            else:
                alpha = cube
            print(n, trial, *check(alpha, rng))
