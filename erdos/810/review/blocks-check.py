"""Independent, exact tests. Run python3 review/blocks-check.py from erdos."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from platform import python_version


def extend(table, bits):
    m = len(table)
    return tuple(tuple(2 * table[x // 2][y // 2]
                       + ((x ^ y ^ (bits >> ((x // 2) * m + y // 2))) & 1)
                       for y in range(2 * m)) for x in range(2 * m))


def check_latin(table):
    values = set(range(len(table)))
    assert all(set(line) == values for line in table)
    assert all(set(line) == values for line in zip(*table))


def same_pairs(table, selected):
    """Output positions of an ordered pair, then its two crosses."""
    n = len(table)
    matchings = defaultdict(list)
    for i in range(n * n):
        if (selected >> i) & 1:
            x, y = divmod(i, n)
            matchings[table[x][y]].append(i)
    for cells in matchings.values():
        for i, j in product(cells, repeat=2):
            x, y = divmod(i, n)
            u, v = divmod(j, n)
            yield i, j, x * n + v, u * n + y


def crossing(table, selected):
    """Matrix of n * L_D indexed by positions."""
    size = len(table) ** 2
    matrix = [[0] * size for _ in range(size)]
    for _, _, a, b in same_pairs(table, selected):
        matrix[a][b] += 1
    assert all(list(col) == row for col, row in zip(zip(*matrix), matrix))
    return matrix


def product_matrix(a, b):
    result = [[0] * len(b[0]) for _ in a]
    for i, row in enumerate(a):
        for k, value in enumerate(row):
            if value:
                for j, other in enumerate(b[k]):
                    result[i][j] += value * other
    return result


def trace_six(matrix, divisor):
    cube = product_matrix(product_matrix(matrix, matrix), matrix)
    assert all(list(col) == row for col, row in zip(zip(*cube), cube))
    return Fraction(sum(v * v for row in cube for v in row), divisor ** 6)


def full_crossing(table):
    return crossing(table, (1 << len(table) ** 2) - 1)


def check_extension(parent, bits):
    """Test the Fourier blocks as integer matrix identities, including signs."""
    m = len(parent)
    n = m * 2
    child = extend(parent, bits)
    check_latin(child)
    small = full_crossing(parent)
    large = full_crossing(child)
    signed = [[0] * (m * m) for _ in range(m * m)]
    for i, j, a, b in same_pairs(parent, (1 << m ** 2) - 1):
        signed[a][b] += (-1) ** (((bits >> i) ^ (bits >> j)) & 1)
    for alpha, beta in product(range(2), repeat=2):
        for x, y in product(range(n), repeat=2):
            signs = [0] * (m * m)
            for cell, count in enumerate(large[n * x + y]):
                i, j = divmod(cell, n)
                signs[m * (i // 2) + j // 2] += count * (-1) ** (
                    alpha * (i & 1) + beta * (j & 1))
            old = m * (x // 2) + y // 2
            if alpha != beta:
                assert not any(signs)
            elif alpha == 0:
                assert signs == [2 * v for v in small[old]]
            else:
                factor = 2 * (-1) ** ((x ^ y) & 1)
                assert signs == [factor * v for v in signed[old]]
    child_trace = trace_six(large, n)
    assert child_trace == trace_six(small, m) + trace_six(signed, m)
    return child_trace


def expected_increment(parent, centered):
    """Exact E tr(B^6) or E tr((B-I/m)^6) by parity of the bit exponents."""
    m = len(parent)
    graph = defaultdict(list)
    for i, j, a, b in same_pairs(parent, (1 << m ** 2) - 1):
        if centered and i == j:
            continue
        graph[a].append((b, (1 << i) ^ (1 << j)))
    # B is symmetric. Two three-step paths to the same endpoint contribute
    # to the expected square iff the products of their signs are identical.
    total = 0
    for source in range(m ** 2):
        counts = defaultdict(int)
        for u, i in graph[source]:
            for v, j in graph[u]:
                for w, k in graph[v]:
                    mask = i ^ j ^ k
                    assert mask.bit_count() % 2 == 0
                    counts[w, mask] += 1
        total += sum(x * x for x in counts.values())
    return Fraction(total, m ** 6)


def check_moments():
    levels = [((0,),)]
    for m in (1, 2):
        next_level = []
        traces = []
        for parent in levels:
            vals = []
            for bits in range(1 << (m * m)):
                vals.append(check_extension(parent, bits))
                next_level.append(extend(parent, bits))
            # The fixed bit is at prefix pair (0,0).
            assert sum(vals[::2]) == sum(vals[1::2])
            assert (sum(vals) / len(vals)
                    == trace_six(full_crossing(parent), m) + expected_increment(parent, False))
            traces.extend(vals)
        levels = next_level
        assert len(set(levels)) == len(levels)
        print(f"order {2*m}: {len(levels)} distinct triangular tables, "
              f"mean trace(T^6) = {sum(traces)/len(traces)}, "
              f"range = [{min(traces)}, {max(traces)}]")
    for parent in (levels[0], levels[7], levels[-1]):
        for bits in (0x0000, 0x7B61, 0xE2B6, 0xFFFF):
            check_extension(parent, bits)
    print("order 8: 12 further exact Fourier and sixth-trace tests passed")
    for n in (1, 2, 4, 8):
        xor = tuple(tuple(x ^ y for y in range(n)) for x in range(n))
        matrix = full_crossing(xor)
        assert product_matrix(matrix, matrix) == [[n * v for v in row] for row in matrix]
        assert trace_six(matrix, n) == n
    print("xor orders 1, 2, 4, 8: T^2 = T and trace(T^6) = order")
    for n in (4, 8, 16):
        xor = tuple(tuple(x ^ y for y in range(n)) for x in range(n))
        incr = expected_increment(xor, False)
        centered = expected_increment(xor, True)
        assert centered <= Fraction(15, n)
        assert incr <= 32 * (centered + Fraction(1, n ** 4))
        print(f"xor parent {n}: exact mean trace(B^6) = {incr}, "
              f"mean trace((B-I/m)^6) = {centered}")


def check_four_blocks():
    states = [(a, h) for a, h in product(range(16), repeat=2) if a & h == a]
    assert len(states) == 81
    cases = transfers = 0
    for bit in (0, 1):
        table = extend(((0,),), bit)
        for mask in range(16):
            occupied = [i for i in range(4) if mask >> i & 1]
            matrix = crossing(table, mask)

            def contracted(a, h):
                return sum(matrix[i][j] for i in range(4) if h >> i & 1
                           for j in range(4) if a >> j & 1)

            exact_inside = contracted(mask, mask) == mask.bit_count()
            fine = [(x, y, table[x][y]) for x, y in (divmod(i, 2) for i in occupied)]
            corners = [(2*x + v, 2*u + y)
                       for x, y, z in fine for u, v, w in fine if z == w]
            for (a_u, h_u), (a_v, h_v) in product(states, repeat=2):
                direct = sum(((a_u >> i) & (h_v >> j) & 1)
                             + ((h_u >> i) & (a_v >> j) & 1)
                             for i, j in corners)
                assert direct == contracted(a_u, h_v) + contracted(a_v, h_u)
                cases += 1
                if direct:
                    continue
                assert mask & a_u & h_v == mask & a_v & h_u == 0
                if exact_inside and (mask & a_u) == mask:
                    assert not (mask & h_v)
                    assert contracted(mask, mask | h_v) == mask.bit_count()
                    transfers += 1
    print(f"2 by 2 blocks: {cases} orientations checked, "
          f"{transfers} valid exact transfers including empty masks")


def check_rainbows(table, label):
    n = len(table)
    all_masks = 1 << (n*n)
    # First method: geometric rectangles, independent of same_pairs.
    rectangles = []
    for x, u in product(range(n), repeat=2):
        for y, v in product(range(n), repeat=2):
            if x < u and y < v:
                repeated = (int(table[x][y] == table[u][v])
                            + int(table[x][v] == table[u][y]))
                if repeated:
                    rectangles.append((sum(1 << (n*a + b) for a in (x, u)
                                           for b in (y, v)), 2 * repeated))
    # Second method: count ordered crossing terms by their required support.
    contributions = defaultdict(int)
    for i, j, a, b in same_pairs(table, all_masks - 1):
        contributions[(1 << i) | (1 << j) | (1 << a) | (1 << b)] += 1
    best, total = 0, 0
    for mask in range(all_masks):
        direct = sum(count for support, count in rectangles if mask & support == support)
        spectral = sum(count for support, count in contributions.items()
                       if mask & support == support)
        assert spectral == mask.bit_count() + direct
        if not direct:
            total += 1
            best = max(best, mask.bit_count())
    print(f"{label}: {all_masks} masks, {total} rainbow, maximum size {best}/{n*n}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    print("Python", python_version(), "standard library, no randomness")
    check_four_blocks()
    check_moments()
    check_rainbows(extend(extend(((0,),), 0), 0), "xor order 4")
    check_rainbows(extend(extend(((0,),), 0), 8), "carry rule order 4")
    print("All exact checks passed.")
