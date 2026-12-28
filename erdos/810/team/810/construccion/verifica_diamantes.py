"""Comprueba los dos órdenes del producto en grupos no conmutativos."""
from itertools import combinations, permutations, product


def compose(a, b):
    return tuple(a[j] for j in b)


def inverse(a):
    return tuple(a.index(j) for j in range(len(a)))


def diff(a, b):
    return compose(inverse(a), b)


def verify_group(order):
    group = list(permutations(range(order)))
    count = 0
    noncommuting = 0
    for b, bp, c, cp in product(group, repeat=4):
        x = compose(b, c)
        u = compose(bp, c)
        v = compose(b, cp)
        y = compose(bp, cp)
        assert compose(diff(x, u), diff(x, v)) == diff(x, y)
        assert compose(diff(y, v), diff(y, u)) == diff(y, x)
        count += 1
        if compose(diff(x, v), diff(x, u)) != diff(x, y):
            noncommuting += 1
    print(f"S_{order}   casos={count}   orden_inverso_falla={noncommuting}")


def verify_intervals():
    # R(3,3)=6 permite comprobar todas las pinturas binarias de los intervalos.
    intervals = list(combinations(range(6), 2))
    for bits in range(1 << len(intervals)):
        table = {frozenset(range(i, j)): (bits >> k) & 1
                 for k, (i, j) in enumerate(intervals)}
        for i, j, k in combinations(range(6), 3):
            h, l = frozenset(range(i, j)), frozenset(range(j, k))
            if table[h] == table[l] == table[h | l]:
                break
        else:
            raise AssertionError(bits)
    print(f"intervalos   pinturas_binarias={1 << len(intervals)}")


if __name__ == "__main__":
    verify_group(3)
    verify_group(4)
    verify_intervals()
