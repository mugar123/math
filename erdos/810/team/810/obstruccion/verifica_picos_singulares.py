"""Verifica con enteros la separación de picos_singulares.md."""

from itertools import product
from random import Random


SEED = 81028141


def parity(x):
    return x.bit_count() & 1


def sign(x):
    return 1 - 2 * parity(x)


def quadratic(x, m):
    return parity((x & ((1 << m) - 1)) & (x >> m))


def creation_contraction(m, d):
    assert d % (1 << m) == 0
    maps = []
    for remove in [False, True]:
        for j in range(m):
            maps.append([1 << (u ^ (1 << j)) if bool(u & (1 << j)) == remove
                         else 0 for u in range(d)])
    return maps


def apply(columns, x):
    y = 0
    while x:
        bit = x & -x
        y ^= columns[bit.bit_length() - 1]
        x ^= bit
    return y


def xor_sum(items):
    result = 0
    for value in items:
        result ^= value
    return result


def linear_form(maps, b):
    return [xor_sum(col for j, col in enumerate(cols) if (b >> j) & 1)
            for cols in zip(*maps)]


def check_forms(m, d):
    matrices = creation_contraction(m, d)
    for b in range(1 << (2 * m)):
        cols = linear_form(matrices, b)
        assert all(apply(cols, val) == (quadratic(b, m) << j)
                   for j, val in enumerate(cols))
    print("m", m, "d", d, "identidades de matrices", 1 << (2 * m))


def walsh(values):
    out = list(values)
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2 * step):
            for i in range(start, start + step):
                out[i], out[i + step] = out[i] + out[i + step], out[i] - out[i + step]
        step *= 2
    return out


def check_spectrum(m, d):
    matrices = creation_contraction(m, d)
    f, g = [], []
    for u, v in product(range(1 << d), repeat=2):
        p = sum(parity(u & apply(matrix, v)) << j for j, matrix in enumerate(matrices))
        for y in range(1 << (2 * m)):
            f.append(1 - 2 * quadratic(y ^ p, m))
            g.append((1 << m) * int(y == p))
    n = len(f)
    # D y Q se multiplican por dos para evitar fracciones.
    twice_d = walsh([x + y for x, y in zip(f, g)])
    twice_q = walsh([x - y for x, y in zip(f, g)])
    assert all(not x or not y for x, y in zip(twice_d, twice_q))
    assert all(not x or x*x >= 4 * (1 << d) * n for x in twice_d)
    assert all(not x or x*x == 4 * n for x in twice_q)
    assert any(twice_q)
    assert sum(x*x for x in g) == n
    assert all(not x or y == 1 for x, y in zip(g, f))
    rank = sum(bool(x) for x in twice_d)
    assert rank <= n // (1 << d)
    print("m", m, "d", d, "N", n, "rango D", rank, "soporte relativo de g",
          sum(bool(x) for x in g), "/", n)
    return f, g


def check_restriction(f, g, n, rng):
    nfull = 2 * len(f)
    rows = rng.sample(range(nfull), n)
    cols = rng.sample(range(nfull), n)
    hits = total = scalar = checksum = 0
    for i, j in product(rows, cols):
        h = sign(i & j & 1)
        z = (i >> 1) ^ (j >> 1)
        entry_f, entry_g = f[z] * h, g[z] * h
        entry_d, entry_q = entry_f + entry_g, entry_f - entry_g
        assert entry_f != 1 or entry_d >= 1
        raw = rng.randrange(2)
        a = raw if entry_f == 1 else 0
        m = rng.randrange(-2, 3)
        r = rng.randrange(-2, 3)
        large = a - m - r
        total += raw
        hits += a
        scalar += 2 * large * entry_g
        checksum += a * entry_d - m * entry_d - r * entry_d - large * entry_q
    assert scalar == checksum
    print("submáscara de orden", n, "unos previos", total, "unos posteriores", hits)


def main():
    rng = Random(SEED)
    print("semilla", SEED)
    for m, d in [(1, 2), (1, 4), (2, 4), (3, 8), (3, 24), (4, 16)]:
        check_forms(m, d)
        if 2*d + 2*m <= 12:
            f, g = check_spectrum(m, d)
            check_restriction(f, g, 77, rng)


if __name__ == "__main__":
    main()
