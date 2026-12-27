"""Comprobaciones exactas de las fórmulas de latentes.md, semilla 810271231."""

from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random


SEED = 810271231
random_source = Random(SEED)


def verify(board, labels):
    n = len(board)
    cells = list(product(range(n), repeat=2))
    matching = defaultdict(list)
    for i, j in cells:
        if board[i][j] is not None:
            matching[board[i][j]].append((i, j))
    neighbors = {h: set() for h in cells}
    for edges in matching.values():
        for (i, j), (u, v) in product(edges, repeat=2):
            assert (u, j) not in neighbors[i, v]
            neighbors[i, v].add((u, j))
    for h in cells:
        assert len({k[0] for k in neighbors[h]}) == len(neighbors[h])
        assert len({k[1] for k in neighbors[h]}) == len(neighbors[h])
    fourth_trace = sum(len(neighbors[h] & neighbors[k]) ** 2 for h, k in product(cells, repeat=2))
    rect = Counter()
    for i, j, u, v in product(range(n), repeat=4):
        a, b, c, d = board[i][j], board[u][j], board[u][v], board[i][v]
        if None not in [a, b, c, d]:
            rect[a, b, c, d] += 1
    transposed = sum(count * rect[a, d, c, b] for (a, b, c, d), count in rect.items())
    assert fourth_trace == transposed <= sum(count**2 for count in rect.values())
    xi = sum(
        sum(count**2 for count in Counter(labels[k] for k in neighbors[h]).values())
        for h in cells
    )
    trace_product = sum(
        len(neighbors[h] & neighbors[k]) for h, k in product(cells, repeat=2) if labels[h] == labels[k]
    )
    trace_q2 = sum(c**2 for c in Counter(labels.values()).values())
    assert xi == trace_product
    assert xi**2 <= fourth_trace * trace_q2
    return fourth_trace


def symmetric_group(k):
    group = list(permutations(range(k)))
    index = {x: j for j, x in enumerate(group)}
    return [[index[tuple(x[y[i]] for i in range(k))] for y in group] for x in group]


def main():
    print('semilla', SEED)
    count = 0
    for n in range(1, 10):
        for _ in range(16):
            p, q = (random_source.sample(range(n), n) for _ in range(2))
            board = [[(i + j) % n if random_source.randrange(4) else None for j in q] for i in p]
            labels = {(i, j): random_source.randrange(n) for i, j in product(range(n), repeat=2)}
            verify(board, labels)
            count += 1
    print('tablas parciales', count)
    for k, expected_classes in ((2, 2), (3, 3), (4, 5)):
        table = symmetric_group(k)
        n = len(table)
        labels = {(i, j): table[i][j] for i, j in product(range(n), repeat=2)}
        trace = verify(table, labels)
        assert trace == n**4 * expected_classes
        print('grupo S', k, 'orden', n, 'traza cuarta normalizada', trace // n**4)


if __name__ == '__main__':
    main()
