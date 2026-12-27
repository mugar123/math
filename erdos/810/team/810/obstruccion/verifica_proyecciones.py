"""Comprobaciones finitas de tetraedros.md y proyecciones.md, semilla 810271232."""

from collections import Counter
from itertools import product, permutations, combinations
from random import Random


SEED = 810271232
rng = Random(SEED)


def is_rainbow(board):
    n = len(board)
    for (x, u), (y, v) in product(combinations(range(n), 2), repeat=2):
        labels = {board[x][y], board[x][v], board[u][y], board[u][v]}
        if None not in labels and len(labels) != 4:
            return False
    return True


def coordinates(board):
    n = len(board)
    grid = list(product(range(n), repeat=2))
    positions = [(x, y) for x, y in grid if board[x][y] is not None]
    p = {(board[x][y], x): y for x, y in positions}
    ip = {(board[x][y], y): x for x, y in positions}
    assert len(positions) == len(p) == len(ip)
    neighbors = {h: set() for h in grid}
    weights = Counter()
    for x, y in grid:
        labels = [a for a in range(n) if (a, x) in p and (a, y) in ip]
        for a in labels:
            neighbors[x, y].add((ip[a, y], p[a, x]))
        for a, b in product(labels, repeat=2):
            weights[ip[b, y], p[a, x], ip[a, y], p[b, x]] += 1
    for u, c, v, d in product(range(n), repeat=4):
        assert weights[u, c, v, d] == len(neighbors[v, c] & neighbors[u, d])
    return p, ip, weights


def check(board, p, weights, q, r, s, rainbow):
    n = len(board)
    mass = sum(weights[q[c], c, r[d], d] for c, d in product(range(n), repeat=2))
    count = 0
    solutions = set()
    for a, b, x in product(range(n), repeat=3):
        if (a, x) not in p or (b, x) not in p:
            continue
        c, d = p[a, x], p[b, x]
        y = p.get((b, q[c]))
        if y is None or y != p.get((a, r[d])):
            continue
        count += 1
        if p.get((s[a, b], x)) == y:
            solutions.add((a, b, c, d))
    assert count == mass
    faces = [{t[:i] + t[i + 1:] for t in solutions} for i in range(4)]
    assert all(len(f) == len(solutions) for f in faces)
    if rainbow:
        for t in product(range(n), repeat=4):
            if all(t[:i] + t[i + 1:] in faces[i] for i in range(4)):
                assert t in solutions
    return mass, len(solutions)


def main():
    nboards = ntests = nrainbow = nsols = 0
    for n in range(1, 7):
        for trial in range(12):
            board = [[(i + j) % n if rng.randrange(3) else None for j in range(n)] for i in range(n)]
            if trial % 2 == 0:
                for x, y in product(range(n), repeat=2):
                    if not is_rainbow(board):
                        board[x][y] = None
            rainbow = is_rainbow(board)
            nboards += 1
            nrainbow += rainbow
            p, _, weights = coordinates(board)
            for k in range(n + 2):
                if k < n:
                    q = r = [(k - t) % n for t in range(n)]
                    s = {(a, b): (a + b - k) % n for a, b in product(range(n), repeat=2)}
                else:
                    q = [rng.randrange(n) for _ in range(n)]
                    r = [rng.randrange(n) for _ in range(n)]
                    s = {(a, b): rng.randrange(n) for a, b in product(range(n), repeat=2)}
                _, hits = check(board, p, weights, q, r, s, rainbow)
                nsols += hits
                ntests += 1
    print('semilla', SEED, 'tablas', nboards, 'arcoíris', nrainbow, 'mapas', ntests, 'soluciones', nsols)
    for k in [2, 3]:
        group = list(permutations(range(k)))
        n = len(group)
        idx = {p: i for i, p in enumerate(group)}
        table = [[idx[tuple(a[b[t]] for t in range(k))] for b in group] for a in group]
        inv = [idx[tuple(p.index(t) for t in range(k))] for p in group]
        p, _, weights = coordinates(table)
        q = r = inv
        s = {(a, b): table[a][b] for a, b in product(range(n), repeat=2)}
        mass, hits = check(table, p, weights, q, r, s, False)
        print('grupo S', k, 'orden', n, 'masa', mass, 'soluciones', hits)
        assert mass == hits == n**2 * (2 if k == 2 else 3)


if __name__ == '__main__':
    main()
