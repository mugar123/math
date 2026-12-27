"""Independent finite checks for the octahedron review. Python 3.10+."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product


def partial_latin(n, q):
    """All partial squares, with a named alphabet and -1 for a blank."""
    square = [[-1] * n for _ in range(n)]

    def extend(k):
        if k == n * n:
            yield tuple(map(tuple, square))
            return
        i, j = divmod(k, n)
        used = set(square[i][:j]) | {square[r][j] for r in range(i)}
        for color in range(-1, q):
            if color == -1 or color not in used:
                square[i][j] = color
                yield from extend(k + 1)

    yield from extend(0)


def check_square(square):
    """Compute tr((nL)^4) via common neighbours and via rectangles."""
    n = len(square)
    colors = defaultdict(list)
    for i, j in product(range(n), repeat=2):
        if square[i][j] != -1:
            colors[square[i][j]].append((i, j))
    neighbors = [0] * (n * n)
    for positions in colors.values():
        for r in (0, 1):
            assert len({pos[r] for pos in positions}) == len(positions)
        for (i, j), (k, l) in product(positions, repeat=2):
            bit = 1 << (k * n + j)
            assert not (neighbors[i * n + l] & bit)
            neighbors[i * n + l] |= bit
    for s, t in product(range(n * n), repeat=2):
        assert (neighbors[s] >> t) & 1 == (neighbors[t] >> s) & 1
    walks = sum((p & q).bit_count() ** 2 for p in neighbors for q in neighbors)

    counts = Counter()
    rainbow = True
    for i, k, j, l in product(range(n), repeat=4):
        rect = square[i][j], square[i][l], square[k][j], square[k][l]
        if -1 not in rect:
            counts[rect] += 1
            if i != k and j != l and len(set(rect)) < 4:
                rainbow = False
    ordinary = sum(v * v for v in counts.values())
    transposed = sum(v * counts[a, c, b, d] for (a, b, c, d), v in counts.items())
    assert walks == transposed <= ordinary <= n**5
    return rainbow, walks, ordinary


def test_squares():
    for n, q in ((1, 1), (2, 2), (2, 4), (3, 3)):
        total = rainbow = strict = 0
        for square in partial_latin(n, q):
            ok, walks, octahedra = check_square(square)
            total += 1
            rainbow += ok
            strict += walks < octahedra
        print(f"n={n} symbols={q} partial={total} rainbow={rainbow} strict={strict}")

    def prolong(i, j):
        if i == j:
            return 5
        if 5 in (i, j):
            return 2 * min(i, j) % 5
        return (i + j) % 5

    square = [[prolong(i, j) for j in range(6)] for i in range(6)]
    ok, walks, octahedra = check_square(square)
    assert not ok and octahedra < 6**5
    for rows, cols, corner in [((0, 1), (0, 2), 5), ((4, 0), (1, 3), 0)]:
        assert [square[i][j] for i in rows for j in cols] == [corner, 2, 1, 3]
    print(f"Z/5 prolonged: ordinary={octahedra} of {6**5}, transposed={walks}")


def test_noncommutative():
    group = tuple(permutations(range(3)))

    def mul(a, b):
        return tuple(a[b[i]] for i in range(3))

    def inv(a):
        return tuple(a.index(i) for i in range(3))

    def dist(a, b):
        return sum(x != y for x, y in zip(a, b))

    total = 0
    for a, b, c, d in product(group, repeat=4):
        left = dist(mul(a, inv(b)), mul(c, inv(d)))
        right = dist(mul(inv(a), c), mul(inv(b), d))
        assert left == right
        path = mul(mul(mul(a, b), inv(mul(c, b))), mul(c, d))
        assert path == mul(a, d)
        total += 1
    square = [[mul(a, b) for b in group] for a in group]
    _, walks, octahedra = check_square(square)
    assert walks == 3 * 6**4 < octahedra == 6**5
    print(f"S3: identities={total} ordinary={octahedra} transposed={walks}")


def test_lines():
    # Letters 0..3 encode 00,01,10,11. Letter 4 denotes a variable.
    total = 0
    for b in range(1, 6):
        for pattern in product(range(5), repeat=b):
            if 4 not in pattern:
                continue
            points = []
            data = []
            for value in range(4):
                letters = tuple(value if c == 4 else c for c in pattern)
                s = tuple(c // 2 for c in letters)
                t = tuple(c % 2 for c in letters)
                points.append((s, t))
                data.append(tuple((i, x, y) for i, (x, y) in enumerate(zip(s, t)) if x != y))
            assert len(set(points)) == 4
            assert all(len(set(coordinates)) == 2 for coordinates in zip(*points))
            assert data[0] == data[3] and data[1] != data[2]
            total += 1
    print(f"four-letter lines in dimensions 1..5: {total}")


def test_bounds():
    e, eps, step = Fraction(1, 10**20), Fraction(1, 10**10), Fraction(1, 20)
    h = 1024
    m = 8 * h
    rho = 6 * m * eps
    worst = (72 * (200 * h) + 24) * e
    assert worst < eps / 2 and 96 * e < 1
    assert 2 * rho < step and 4 * eps < step
    assert 2 * eps + max(step, 16 * eps) < Fraction(1, 4)
    assert 10 * eps < 1 and 2 * 200 <= h
    assert 2 * m + 2 <= 200 * h and 3 * (48 * h) <= 200 * h
    assert 2 * (2 * m) + 12 * h < 48 * h and 3 * h + 4 <= 4 * h
    print(f"largest cover error={worst}, 2*rho={2 * rho}, final color error<={10 * eps}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O so that assertions are checked.")
    test_bounds()
    test_squares()
    test_noncommutative()
    test_lines()
