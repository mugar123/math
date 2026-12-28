"""Energía de restricciones y fórmulas de paridad con aritmética exacta."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random


def energy(words):
    counts = Counter(u ^ v for u in words for v in words)
    return sum(c * c for c in counts.values())


def layers(n):
    rng = Random(810280000 + n)
    board = {}
    groups = [[] for _ in range(n)]
    cells = [(x, y) for x in range(n) for y in range(n)]
    rng.shuffle(cells)
    for x, y in cells:
        z = (x + 2 * y) % n
        board[x, y] = z
        groups[z].append((x, y))
        if any((u, b) in board and (a, v) in board for edges in groups
               for (u, v), (a, b) in combinations(edges, 2)):
            del board[x, y]
            groups[z].pop()
    return board, groups


def test(n):
    board, groups = layers(n)
    masks = [sum(1 << x for x in range(n) if (x, y) in board) for y in range(n)]
    threshold = max(1, n // 3)
    delta = Fraction(threshold, n)
    Y = [y for y in range(n) if masks[y].bit_count() >= threshold]
    masks_Y = [masks[y] for y in Y]
    count = 0
    quad = Counter(u ^ v ^ a ^ b for u in masks_Y for v in masks_Y
                   for a in masks_Y for b in masks_Y)
    for k in range(1, n + 1):
        collision = 0
        negative_moments = [Fraction() for _ in Y]
        for rows in combinations(range(n), k):
            T = sum(1 << x for x in rows)
            restricted = [T & v for v in masks_Y]
            for j, v in enumerate(restricted):
                negative_moments[j] += Fraction(1, 2 ** v.bit_count())
            color_masks = [[T & masks[y] for x, y in edges if x in rows and y in Y]
                           for edges in groups]
            assert all(len(set(words)) == len(words) for words in color_masks)
            collected = [v for words in color_masks for v in words]
            assert Counter(collected) == Counter(v for v in restricted for _ in range(v.bit_count()))
            good = [v for v in restricted if 2 * v.bit_count() >= delta * k]
            assert energy(good) * (delta * k / 2) ** 4 <= energy(collected)
            for A in color_masks:
                for B in color_masks:
                    mixed = Counter(a ^ b for a in A for b in B)
                    assert sum(m * m for m in mixed.values()) ** 2 <= energy(A) * energy(B)
            biases = [sum((-1) ** (v & alpha).bit_count() for v in restricted)
                      for alpha in range(1 << n) if (alpha & T) == alpha]
            E = energy(restricted)
            assert sum(b ** 4 for b in biases) == (1 << k) * E
            collision += E
            count += 1
        assert collision == sum(m * comb(n - w.bit_count(), k) for w, m in quad.items())
        assert all(m <= comb(n, k) * (1 - delta / 2) ** k for m in negative_moments)
    print(f'n={n} cells={len(board)} columns={len(Y)} threshold={threshold}'
          f' samples={count} energy={energy(masks_Y)}')


if __name__ == '__main__':
    for size in (3, 5, 7, 9):
        test(size)
