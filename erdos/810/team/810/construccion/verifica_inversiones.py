"""Comprobaciones exactas deterministas para inversiones_dos_tiempos.md."""

from fractions import Fraction as Q
from itertools import product


def action(t, x):
    return tuple((1 if j > 0 else -1) * x[abs(j) - 1] for j in t)


def transpose(t):
    inverse = [0] * len(t)
    for i, j in enumerate(t, 1):
        inverse[abs(j) - 1] = i if j > 0 else -i
    return tuple(inverse)


def times(x, y):
    return tuple(a * b for a, b in zip(x, y))


def swap(j, x, y):
    if j == 0:
        return x, y
    u = actions[j]
    return action(transpose(u), y), action(u, x)


def swap_word(word, x, y):
    for j in reversed(word):
        x, y = swap(j, x, y)
    return x, y


def signed(j):
    u = actions[j]
    return tuple(-l if j and l == k else abs(k) for l, k in enumerate(u, 1))


def signed_word(word):
    t = actions[0]
    for j in reversed(word):
        t = action(signed(j), t)
    return t


def fixed(j):
    return {l for l, h in enumerate(signed(j), 1) if h < 0}


def weight(word, weights):
    v = Q(1)
    for j in word:
        v *= weights[j]
    return v


def detection(word, step, l, indices):
    t = signed_word(word)
    prefix = signed_word(word[:step])
    s = transpose(prefix)[l - 1]
    if abs(s) not in indices or abs(t[abs(s) - 1]) not in indices:
        return False
    return s * t[abs(s) - 1] < 0


D = 5
positions = tuple(range(1, D + 1))
actions = (positions, (1, 2, -4, 3, 5), (1, 5, 3, 4, -2))
X = tuple(tuple((-1) ** ((l & x).bit_count()) for l in positions)
          for x in range(8))
Y = tuple(action(actions[1], x) for x in X)

for family in (X, Y):
    assert len(set(family)) == len(family)
    for i, j in product(range(D), repeat=2):
        assert sum(x[i] * x[j] for x in family) == 8 * (i == j)

for i in (1, 2):
    assert set(action(actions[i], x) for x in X) == set(Y)
    assert len({tuple(x[l - 1] for l in fixed(i)) for x in X}) == len(X)
    for l, k in enumerate(actions[i], 1):
        assert l == k or actions[i][abs(k) - 1] == (-l if k > 0 else l)
for x in X:
    assert action(actions[1], x) != action(actions[2], x)
print("listas", len(X), len(Y), "coordenadas", D,
      "fijas", sorted(fixed(1)), sorted(fixed(2)))

checks = moments = 0
for L in range(6):
    for word in product(range(3), repeat=L):
        t = signed_word(word)
        parity = (-1) ** sum(j != 0 for j in word)
        for x, y in product(X, Y):
            a, b = swap_word(word, x, y)
            assert a in X and b in Y
            assert action(t, times(x, y)) == tuple(parity * z for z in times(a, b))
            checks += 1
        for step in range(L):
            full = signed_word(word[step:])
            for l in positions:
                assert detection(word, step, l, positions) == (full[l - 1] < 0)
                moments += 1
print("productos en pares", checks, "lecturas tras prefijo", moments)

for rare in (Q(1, 2), Q(1, 16384)):
    weights = (Q(1, 2), (1 - rare) / 2, rare / 2)
    a = [sum(2 * weights[j] for j in (1, 2) if l in fixed(j))
         for l in positions]
    assert sum(t * t for t in a) <= 8 * max(1 - rare, rare)
    q = [Q(0)] * D
    for s in range(5):
        direct = [Q(0)] * D
        for word in product(range(3), repeat=s):
            for l, u in enumerate(signed_word(word)):
                if u < 0:
                    direct[l] += weight(word, weights)
        assert direct == q
        assert sum(u ** 2 for u in q) <= s ** 2 * sum(t * t for t in a) / 4
        old = q
        q = [a[l] / 2 + sum(
            weights[j] * old[abs(signed(j)[l]) - 1] *
            (1 if signed(j)[l] > 0 else -1) for j in range(3))
             for l in range(D)]
        assert all(u <= v <= Q(1, 2) for u, v in zip(old, q))
    print("probabilidad del giro menor", rare, "q4", [str(u) for u in old])

epsilon = Q(1, 8)
eta = epsilon ** 2 / 100
# En 3 y 4 la primera permutación permuta el par, la segunda lo fija.
# Por (3) q_t=(1−(1−rare)^t)/2. Con t=1/rare la fracción es >=1/4
# pues (1−rare)^(−t) >= 1+t*rare=2.
S = {3, 4}
assert all(old[l - 1] < eta for l in S)
for step in range(4):
    for l in S:
        pos = [Q(0), Q(0)]
        tot = [Q(0), Q(0)]
        for word in product(range(3), repeat=4):
            bit = int(l in fixed(word[step]))
            w = weight(word, weights)
            tot[bit] += w
            if detection(word, step, l, S):
                pos[bit] += w
        assert pos[1] >= epsilon * (epsilon - eta) * tot[1]
        assert pos[0] <= 2 * eta * tot[0]
print("detecciones con registro restringido", 4 * len(S))
