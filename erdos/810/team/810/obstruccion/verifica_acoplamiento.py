"""Finite exact transport check. An integral sample of all local types for k=3."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import prod
from random import Random

SEED = 810271230
rng = Random(SEED)
k = 3
n = 1024
s = n//4
indices = range(k)
Q = [[9, 2, 1], [2, 0, 0], [1, 0, 1]]  # 16 times the kernel with d=1/4 and a=1/2.
types = list(product(range(3), repeat=k-1))
zero = (0,)*(k-1)


def labels():
    result = []
    for inclusion in product(range(2), repeat=k):
        A = [i for i in indices if inclusion[i]]
        pairs = list(combinations(A, 2))
        repeat = n*3**(k-len(A))//(4**k * 2**len(pairs))
        for arrows in product(range(2), repeat=len(pairs)):
            F = {(i, j) if direction else (j, i)
                 for (i, j), direction in zip(pairs, arrows)}
            T = {i: tuple(0 if j not in A else 2 if (i, j) in F else 1
                          for j in indices if j != i) for i in A}
            result.extend([T]*repeat)
    assert len(result) == n
    rng.shuffle(result)
    return result


def group(labels, i):
    bins = defaultdict(list)
    for x, val in enumerate(labels):
        if i in val:
            bins[val[i]].append(x)
    for v in bins.values():
        rng.shuffle(v)
    return bins


def construct(Y, Z, targets, i):
    left, right = group(Y, i), group(Z, i)
    F = {(u, v): prod(Q[a][b] for a, b in zip(u, v))
         for u, v in product(types, repeat=2)}
    assert sum(F.values()) == s
    for bit, j in enumerate(j for j in indices if j != i):
        e = tuple(2 if t == bit else 0 for t in range(k-1))
        actual = sum(count for (u, v), count in F.items() if u[bit] == v[bit] == 2)
        shift = targets[i, j]-actual
        F[e, e] += shift
        F[zero, zero] += shift
        F[e, zero] -= shift
        F[zero, e] -= shift
    assert min(F.values()) >= 0
    M = {}
    for (u, v), count in F.items():
        if count:
            assert all(a*b in (0, 4) for a, b in zip(u, v))
        for _ in range(count):
            M[left[u].pop()] = right[v].pop()
    assert not any(left.values()) and not any(right.values())
    assert len(M) == len(set(M.values())) == s
    return M


def verify(M, targets):
    for i, j in combinations(indices, 2):
        U, V = set(M[i]) & set(M[j]), set(M[i].values()) & set(M[j].values())
        assert len(U) == len(V) == 64
        A = [(y, M[i][y]) for y in U if M[i][y] in V]
        B = [(y, M[j][y]) for y in U if M[j][y] in V]
        assert len(A) == targets[i, j] and len(B) == targets[j, i]
        assert all(y != u and z != v for y, z in A for u, v in B)
        assert not set(M[i].items()).intersection(M[j].items())
        assert set(M[i][y] for y in U).isdisjoint(M[j][y] for y in U)
        print(f'pair {(i,j)}, internal counts {(len(A),len(B))}, strongly compatible.')


if __name__ == '__main__':
    print(f'Seed {SEED}. Exact finite check with k={k}, n={n}, s={s}.')
    Y, Z = labels(), labels()
    targets = {(i, j): 16 + rng.randrange(-4, 5)
               for i, j in product(indices, repeat=2) if i != j}
    M = [construct(Y, Z, targets, i) for i in indices]
    verify(M, targets)
