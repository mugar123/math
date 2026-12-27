"""Finite exact checks for primitivas.md. Uses only Python's standard library."""
from itertools import combinations
from math import isqrt
from random import Random

SEED = 810271228
rng = Random(SEED)


def compose(a, b):
    return tuple(a[i] for i in b)


def check_no_overlap(maps, S):
    for u, v in combinations(maps, 2):
        assert {u[v[x]] for x in S}.isdisjoint({v[u[x]] for x in S})


def cyclic_table():
    # y-x in {0,1,2,4} and symbol y-2x (mod 7).
    X, A = 7, (0, 1, 2, 4)
    N = 2*X + len(A)
    maps = []
    for i in range(X):
        row = list(range(N))
        for s, d in enumerate(A):
            y, z = len(A) + (i+d) % X, len(A) + X + (d-i) % X
            row[s], row[y], row[z] = y, z, s
        assert sorted(row) == list(range(N))
        assert compose(row, compose(row, row)) == tuple(range(N))
        maps.append(tuple(row))
    return maps, range(len(A))


def prime_above(lower):
    return next(i for i in range(lower+1, 2*lower)
                if all(i % j for j in range(2, isqrt(i)+1)))


def lift(maps):
    r, n = len(maps), len(maps[0])
    P = prime_above(3*n + 2*r)
    M = P + 2
    pairs = [(3*n+2*j, 3*n+2*j+1) for j in range(r)]
    lifted = []
    for g, (p, q) in zip(maps, pairs):
        h = [None] * M
        chains = [(x, n + g[x], 2*n + g[g[x]]) for x in range(n)]
        chains += [(d,) for d in range(3*n, M) if d not in (p, q)]
        rng.shuffle(chains)
        cycle = [x for chain in chains for x in chain]
        assert len(cycle) == P
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            h[x] = y
        h[p], h[q] = q, p
        assert sorted(h) == list(range(M))
        hp = tuple(range(M))
        for _ in range(P):
            hp = compose(h, hp)
        assert hp[p] == q and hp[q] == p and sum(i != v for i, v in enumerate(hp)) == 2
        lifted.append(tuple(h))
    # Check all length-two compositions on the full initial layer.
    for i in range(r):
        for j in range(r):
            assert all(lifted[i][lifted[j][x]] == 2*n + maps[i][maps[j][x]]
                       for x in range(n))
    # The edges of the transpositions obtained by conjugating h_i^P by h_j^l
    # (and vice versa) span a connected graph, hence generate Sym(M).
    for i, j in combinations(range(r), 2):
        graph = [set() for _ in range(M)]
        for (u, v), h in [(pairs[i], lifted[j]), (pairs[j], lifted[i])]:
            for _ in range(P):
                graph[u].add(v)
                graph[v].add(u)
                u, v = h[u], h[v]
        seen = set()
        stack = [0]
        while stack:
            w = stack.pop()
            if w not in seen:
                seen.add(w)
                stack.extend(graph[w] - seen)
        assert len(seen) == M
    return lifted


if __name__ == '__main__':
    print(f'Seed {SEED}. Finite checks only.')
    initial, S = cyclic_table()
    check_no_overlap(initial, S)
    r = len(initial)
    for _ in range(20):
        h = lift(initial)
        check_no_overlap(h, S)
    M = len(h[0])
    print(f'Initial family r={r}, N={len(initial[0])}, |S|={len(S)}.')
    print(f'20 lifts, M={M}, all {20*r*r} two-step compositions correct on layer 0.')
    print(f'All {20*r*(r-1)//2} pairs have disjoint products on S and generate Sym({M}).')
