"""Exact finite checks for the projective and triangular reductions."""
from collections import Counter, defaultdict
from itertools import product


def run(p):
    # Use F_p[t]/(t^2 - m t - n) in the encoding a + bp for a + bt.
    q = p * p
    F = range(q)
    m, n = {2: (1, 1), 3: (0, 2), 5: (0, 2)}[p]

    def encode(a, b):
        return a % p + p * (b % p)

    def multiply(x, y):
        b, a = divmod(x, p)
        d, c = divmod(y, p)
        return encode(a * c + n * b * d, a * d + b * c + m * b * d)

    M = [[multiply(x, y) for y in F] for x in F]
    S = [[encode(x % p + y % p, x // p + y // p) for y in F] for x in F]
    N = [row.index(0) for row in S]
    inverse = [0] + [row.index(1) for row in M[1:]]

    def power(x, k):
        a = 1
        for _ in range(k):
            a = M[a][x]
        return a

    fr = [power(x, p) for x in F]
    assert [i for i in F if i == fr[i]] == list(range(p))

    def scale(u, A):
        return tuple(M[u][x] for x in A)

    def det(A):
        a, b, c, d = A
        return S[M[a][d]][N[M[b][c]]]

    def inv(A):
        a, b, c, d = A
        return scale(inverse[det(A)], (d, N[b], N[c], a))

    def mul(X, Y):
        a, b, c, d = X
        e, f, g, h = Y
        return (S[M[a][e]][M[b][g]], S[M[a][f]][M[b][h]],
                S[M[c][e]][M[d][g]], S[M[c][f]][M[d][h]])

    def norm(A):
        return scale(inverse[next(filter(bool, A))], A)

    def conj(h, g):
        return mul(mul(inv(h), g), h)

    def twisted(g):
        return norm(mul(g, inv(tuple(fr[x] for x in g))))

    def comm(g, h):
        return mul(inv(g), conj(h, g))

    G = [g for g in product(F, repeat=4) if det(g) and next(filter(bool, g)) == 1]
    H = [g for g in G if max(g) < p]
    assert len(G) == q ** 3 - q and len(H) == p ** 3 - p

    cosets = defaultdict(list)
    for g in G:
        cosets[twisted(g)].append(g)
    for key, block in cosets.items():
        assert set(block) == {norm(mul(block[0], h)) for h in H}
        assert len(block) == len(H)
        # One full image of this block under a representative from another coset.
        g = G[(17 * key[0] + 11 * key[1] + key[2] + 139 * key[3]) % len(G)]
        image = norm(mul(mul(g, key), inv(tuple(fr[x] for x in g))))
        assert {twisted(mul(g, h)) for h in block} == {image}

    I = (1, 0, 0, 1)
    lift = [X for h in H for a in range(1, q) if det(X := scale(a, h)) == 1]
    spectrum, witnesses = Counter(), {}
    special = {1, p, p + 1}
    for g in G:
        if max(g) < p:
            continue
        a, b, c, d = g
        trace = S[a][d]
        count = sum(S[S[M[a][e]][M[b][w]]][S[M[c][f]][M[d][h]]] == trace
                    for e, f, w, h in lift)
        assert 1 <= count <= 4 * p
        spectrum[count] += 1
        witnesses.setdefault((count, trace == 0), g)
    for x in special:
        witnesses['unipotent', x] = (1, x, 0, 1)

    def invertible_line(g):
        line = {I}
        for t in F:
            a, b, c, d = g
            B = (S[a][t], b, c, S[d][t])
            if det(B):
                line.add(norm(B))
        return line

    checked, good = 0, 0
    for g in sorted(set(witnesses.values())):
        line = invertible_line(g)
        fibres = defaultdict(set)
        for h in G:
            D = comm(g, h)
            assert det(D) == 1
            if max(norm(D)) < p:
                fibres[D].add(h)
            checked += 1
        if max(g) >= p:
            assert len(fibres) <= 4 * p
        for D, solutions in fibres.items():
            h = min(solutions)
            assert D in lift
            assert solutions == {norm(mul(t, h)) for t in line}
            good += len(solutions)

    # Matrix check before passing to any particular action.
    def translate(b):
        return (1, b, 0, 1)

    def rows():
        for t in range(1, q):
            d = (t, 0, 0, inverse[t])
            u = inverse[M[t][t]]
            for b in F:
                A = mul(translate(b), d)
                yield A, d, inv(A), inv(d), u, M[b][u]

    triangular = list(rows())
    for A, d, ai, _, x, y in triangular:
        for B, _, _, ei, u, v in triangular:
            area = S[M[x][v]][N[M[y][u]]]
            assert mul(mul(ei, ai), mul(B, d)) == translate(area)
    print(f'q={q}, subfield={p}, cosets={len(cosets)}, '
          f'trace bound counts={sorted(spectrum.items())}')
    print(f'  pairs checked for fibres={checked}, pairs in subfield={good}, '
          f'triangular identity pairs={len(triangular)**2}')


if __name__ == '__main__':
    for prime in (2, 3, 5):
        run(prime)

