"""Verificación local de las identidades de la prueba de energía por cocientes."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
from random import Random


def scale(counter):
    return prod(v ** v for v in counter.values())


def norm2(counter):
    return sum(v * v for v in counter.values())


def test(p, k):
    pts = list(product(range(p), repeat=k))
    zero = pts[0]
    sub = {(x, y): tuple((a - b) % p for a, b in zip(x, y))
           for x in pts for y in pts}
    neg = {x: sub[zero, x] for x in pts}
    add = {(x, y): sub[x, neg[y]] for x in pts for y in pts}
    seed = 810280000 + 10 * p + k
    rng = Random(seed)

    def difference(A, B):
        return Counter(sub[x, y] for x in A for y in B)

    def span(xs, initial=(zero,)):
        V = set(initial)
        basis = []
        for x in xs:
            if x not in V:
                basis.append(x)
                dx = x
                base = list(V)
                for _ in range(p - 1):
                    V.update(add[v, dx] for v in base)
                    dx = add[dx, x]
        assert len(V) == len(initial) * p ** len(basis)
        return V, basis

    def quotient(A, V):
        return {x: min(sub[x, v] for v in V) for x in A}

    stats = Counter()
    for mask in range(1, 1 << len(pts)):
        S = [v for j, v in enumerate(pts) if (mask >> j) & 1]
        m = len(S)
        reps = difference(S, S)
        Q = [(i, a, b, sub[b, sub[i, a]]) for i, a, b in product(S, repeat=3)
             if sub[b, sub[i, a]] in S]
        assert len(Q) == norm2(reps)
        stats['sets'] += 1
        stats['quadruples'] += len(Q)
        R = [t for t in Q if len(set(t)) == 4]
        assert len(Q) - len(R) <= 6 * m * m
        signs = set(S) | {neg[x] for x in S}
        freq = difference(signs, signs)
        for L in range(1, len(signs) + 1):
            V, _ = span(d for d, r in freq.items() if r > L)
            if 1 < len(V) < len(pts):
                stats['proper_nonzero_quotients'] += 1
            q = quotient(S, V)
            classes = defaultdict(list)
            for x in S:
                classes[q[x]].append(x)
            low = [(i, a, b, c) for i, a, b, c in R
                   if sub[i, a] not in V and sub[i, b] not in V and add[i, c] not in V]
            for j, l in combinations(range(4), 2):
                counts = Counter((t[j], t[l]) for t in low)
                assert max(counts.values(), default=0) <= L
            # Las dos direcciones y la suma se contabilizan por separado.
            sums = Counter(add[x, y] for x in S for y in S)
            d_total = sum(reps[v] ** 2 for v in V)
            s_total = sum(sums[v] ** 2 for v in V)
            assert len(R) - len(low) <= 2 * d_total + s_total
            pieces = list(classes.values())
            energies = [norm2(difference(A, A)) for A in pieces]
            # Comprobación entera de cada Cauchy y del cambio de signo de clase.
            for j, A in enumerate(pieces):
                for l, B in enumerate(pieces):
                    assert norm2(difference(A, B)) ** 2 <= energies[j] * energies[l]
            negative = quotient(pts, V)
            s_alt, d_alt = Counter(), Counter()
            for g, A in classes.items():
                opposite = classes.get(negative[neg[g]], ())
                s_alt.update(add[x, y] for x in A for y in opposite)
                d_alt.update(difference(A, A))
            assert norm2(s_alt) == s_total and norm2(d_alt) == d_total

        # Una cadena de muestras y la cota condicional (3a), incluso con
        # etiquetas repetidas. La entropía se comprueba por potencias enteras.
        T = list(S)
        rng.shuffle(T)
        T.reverse()
        old, _ = span(T)
        while T:
            previous = T
            T = previous[:len(previous) // 2]
            new, _ = span(T)
            check, basis = span(previous, new)
            assert check == old
            fine, coarse = quotient(S, new), quotient(S, old)
            before, after = scale(Counter(coarse.values())), scale(Counter(fine.values()))
            arcs = [(i, b, c) for i, a, b, c in R if i in basis and a in T]
            for i, b, c in arcs:
                assert sub[sub[b, c], i] in new and coarse[b] == coarse[c]
            deg = max((max(Counter((t[0], t[j]) for t in arcs).values(), default=0)
                       for j in (1, 2)), default=0)
            assert (1 << len(arcs)) * after ** (2 * deg) <= before ** (2 * deg)
            stats['quotient_steps'] += 1
            stats['arcs'] += len(arcs)
            old = new
    print(f'p={p} k={k} seed={seed}', dict(sorted(stats.items())))


if __name__ == '__main__':
    test(2, 3)
    test(3, 2)
