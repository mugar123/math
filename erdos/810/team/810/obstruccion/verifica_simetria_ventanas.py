"""Control finito de simetria_ventanas.md. Ejecutar python3 -B verifica_simetria_ventanas.py."""
from itertools import combinations, product
from random import Random

SEED = 810281019
rng = Random(SEED)


def parity(a):
    return a.bit_count() & 1


def solve_affine(rows, variables):
    basis = {}
    for value, rhs in rows:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value, rhs
                break
            v, b = basis[pivot]
            value ^= v
            rhs ^= b
        else:
            if rhs:
                return None
    point = rng.getrandbits(variables)
    for pivot in sorted(basis):
        value, rhs = basis[pivot]
        point ^= (parity(value & point) ^ rhs) << pivot
    return point


def family(d, length):
    m, K = 1 << d, 1 << length

    def form(x, y):
        return sum(y << (j * length) for j in range(d) if (x >> j) & 1)

    attempts = 0
    while attempts < 100000:
        attempts += 1
        g = [0] + rng.sample(range(1, K), m - 1)
        H = {}
        for i in range(1, m):
            equations = [(form(i, 1 << j), 0) for j in range(length)]
            equations += [(form(1 << j, g[i]), 0) for j in range(d)]
            equations += [(form(k, g[k]), 1) for k in range(1, m) if k != i]
            sol = solve_affine(equations, length * d)
            if sol is None:
                break
            H[i] = [sum(parity(sol & form(x, 1 << j)) << j
                        for j in range(length)) for x in range(m)]
        else:
            if all(H[i][x] ^ H[j][x] ^ H[k][x] ^ H[r][x]
                   for i, j, k, r in combinations(H, 4)
                   for x in range(1, m)):
                return g, H, attempts
    raise AssertionError("no se encontraron funciones")


def verify(d, length):
    g, H, attempts = family(d, length)
    m, K = 1 << d, 1 << length
    n = m * K
    vertices = range(n)
    permutations = []
    masks = [0] * n
    for i, h in H.items():
        assert h[i] == 0 and not any(parity(a & g[i]) for a in h)
        for k in range(1, m):
            assert parity(g[k] & h[k]) == (k != i)
            assert all(h[x ^ k] == h[x] ^ h[k] for x in range(m))
        for c in range(K):
            if parity(c & g[i]):
                continue
            p = [(x ^ i) * K + (a ^ h[x] ^ c)
                 for x in range(m) for a in range(K)]
            for u, v in enumerate(p):
                assert u != v and p[v] == u and not (masks[u] >> v) & 1
                masks[u] |= 1 << v
            permutations.append(p)
    assert len(permutations) == (m - 1) * K // 2
    bias = [1 + sum(1 - 2 * parity(a & w) for w in g[1:]) for a in range(K)]
    for u in vertices:
        x, a = divmod(u, K)
        assert masks[u].bit_count() == len(permutations)
        for v in vertices:
            y, b = divmod(v, K)
            assert ((masks[u] >> v) & 1) == (x != y and not parity((a ^ b) & g[x ^ y]))
            assert n - 2 * (masks[u] ^ masks[v]).bit_count() == (
                K * bias[a ^ b] if x == y else 0)
    tests = 0
    for p in permutations:
        for u in vertices:
            candidates = vertices if n <= 64 else [rng.randrange(n) for _ in range(4)]
            for v in candidates:
                diff = ((masks[u] >> v) ^ (masks[p[u]] >> p[v])) & 1
                assert diff == ((u ^ v) // K not in {0, (u ^ p[u]) // K})
                tests += 1
    oct_count = 0
    for i, j, k in product(H, repeat=3):
        r = i ^ j ^ k
        if r:
            kernel = sum(not (H[i][x] ^ H[j][x] ^ H[k][x] ^ H[r][x])
                         for x in range(m))
            count_shifts = (K // 2) ** 3 if i == j == k else K ** 3 // 16
            oct_count += m * kernel * K ** 2 * count_shifts
    assert oct_count * m <= 4 * n ** 5
    if n <= 64:
        direct = sum(sum(a[b[c[q[u]]]] == u for u in vertices)**2
                     for a, b, c, q in product(permutations, repeat=4))
        assert direct == oct_count
    print(f"d={d} l={length} n={n} intentos={attempts} colores={len(permutations)} "
          f"tests={tests} octaedros={oct_count} producto_max={max(map(abs, bias[1:])) * K}")


if __name__ == "__main__":
    print(f"semilla={SEED}")
    verify(2, 3)
    verify(3, 6)
