"""Unrestricted extension check at orders 4 through 12, in the complement.

Graphs have adjacency bit sets indexed by vertex. Every qualifying class
has a represented parent. We keep duplicates, so no isomorphism test is
used to prune the search.
"""
from itertools import combinations


def extension_table(m):
    """All triples of old positions with the new vertex added to them.

    For each of the eight old edge masks and eight new masks, a hit
    is characterized by sorted degrees [0, 1, 1, 2].
    """
    triples = list(combinations(range(m), 3))
    tab = [bytearray(8) for _ in range(8)]
    pairs = list(combinations(range(3), 2))
    for i in range(8):
        for j in range(8):
            d = [0] * 4
            for mask, edges in ((i, pairs), (j, [(0, 3), (1, 3), (2, 3)])):
                for k, (a, b) in enumerate(edges):
                    if mask >> k & 1:
                        d[a] += 1
                        d[b] += 1
            tab[i][j] = int(sorted(d) == [0, 1, 1, 2])
    return [(a, b, c, [
        bytes(row[(x >> a & 1) + 2 * (x >> b & 1) + 4 * (x >> c & 1)]
              for x in range(1 << m)) for row in tab
    ]) for a, b, c in triples]


def blocks(adj):
    """Recognize the disjoint union and return its unordered part sizes."""
    unused = set(range(len(adj)))
    parts, isolated = [], 0
    while unused:
        i = min(unused)
        if not adj[i]:
            isolated += 1
            unused.remove(i)
            continue
        right = adj[i]
        left = adj[(right & -right).bit_length() - 1]
        group = {v for v in range(len(adj)) if (left | right) >> v & 1}
        if (not left or left & right or i not in group or not group <= unused
                or any(adj[v] != (right if left >> v & 1 else left) for v in group)):
            raise ValueError("winner is not a union of complete bipartite components")
        unused -= group
        parts.append(sorted((left.bit_count(), right.bit_count())))
    if isolated:
        parts.append([0, isolated])
    if len(parts) != 2:
        raise ValueError("unexpected number of blocks")
    u, v = sorted(parts, key=lambda p: (sum(p), p))
    return tuple(u + v)


def check():
    cut = {12: 224}
    for n in range(12, 4, -1):
        cut[n - 1] = ((n - 4) * cut[n] + n - 1) // n
    # On four vertices only P3 plus an isolate reaches one.
    pool = [((6, 1, 1, 0), 1)]
    for n in range(4, 13):
        if n > 4:
            table = extension_table(n - 1)
            children = []
            for adj, count in pool:
                rows = [t[(adj[a] >> b & 1) + 2 * (adj[a] >> c & 1) + 4 * (adj[b] >> c & 1)]
                        for a, b, c, t in table]
                for x, col in enumerate(zip(*rows)):
                    score = count + sum(col)
                    if score >= cut[n]:
                        graph = tuple(row | ((x >> i & 1) << (n - 1))
                                      for i, row in enumerate(adj)) + (x,)
                        children.append((graph, score))
            pool = children
        high = max(score for _, score in pool)
        wins = {blocks(adj) for adj, score in pool if score == high}
        print(n, cut[n], len(pool), high, sorted(wins))
        yield n, high, wins


if __name__ == "__main__":
    list(check())
