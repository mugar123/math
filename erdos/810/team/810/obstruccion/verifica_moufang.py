"""Comprobaciones exactas de las fórmulas de moufang.md. Sólo biblioteca estándar."""

import itertools
import platform
import random

SEED = 810271227
rng = random.Random(SEED)


def table(elements, multiply):
    indices = {g: i for i, g in enumerate(elements)}
    return [[indices[multiply(g, h)] for h in elements] for g in elements]


def compose(s, t):
    return tuple(s[i] for i in t)


def inverse(s):
    r = list(range(len(s)))
    for i, j in enumerate(s):
        r[j] = i
    return tuple(r)


def chein(order):
    # M(G,2) para el grupo diédrico de orden 2*order.
    r = tuple((i + 1) % order for i in range(order))
    f = tuple(-i % order for i in range(order))
    a = tuple(range(order))
    group = []
    for _ in range(order):
        group.extend((a, compose(a, f)))
        a = compose(a, r)

    def multiply(left, right):
        x, i = left
        y, j = right
        if (i, j) == (0, 0):
            return compose(x, y), 0
        if (i, j) == (0, 1):
            return compose(y, x), 1
        if (i, j) == (1, 0):
            return compose(x, inverse(y)), 1
        return compose(inverse(y), x), 0

    return table(list(itertools.product(group, range(2))), multiply)


def commutative81():
    def multiply(x, y):
        twist = (x[1] - y[1]) * (x[2] * y[3] - x[3] * y[2])
        return tuple((x[i] + y[i] + twist * (i == 0)) % 3 for i in range(4))

    return table(list(itertools.product(range(3), repeat=4)), multiply)


def check_moufang(t, unit):
    r = range(len(t))
    assert all(t[x][unit] == t[unit][x] == x for x in r)
    assert all(sorted(row) == list(r) for row in t)
    assert all(sorted(column) == list(r) for column in zip(*t))
    failures = 0
    for a, x, y in itertools.product(r, repeat=3):
        assert t[t[a][x]][t[y][a]] == t[t[a][t[x][y]]][a]
        failures += t[t[a][x]][y] != t[a][t[x][y]]
    assert failures
    return failures


def check_isotopes(t):
    r = range(len(t))
    left = [tuple(row) for row in t]
    right = list(zip(*t))
    for z in r:
        l, h = left[z], right[z]
        p = compose(l, h)
        assert p == compose(h, l)
        for first, second, third in (
            (l, h, p), (p, inverse(l), l), (h, inverse(p), inverse(h))
        ):
            assert all(t[first[x]][second[y]] == third[t[x][y]] for x in r for y in r)
        for u in r:
            x = t[u][z]
            assert compose(right[x], inverse(h)) == compose(p, compose(right[u], inverse(p)))
    origins = list(itertools.product(r, r))
    if len(r) > 20:
        origins = rng.sample(origins, 6)
    for a, b in origins:
        R = inverse(right[b])
        L = inverse(left[a])
        isotope = [[t[R[x]][L[y]] for y in r] for x in r]
        check_moufang(isotope, t[a][b])
    return len(origins)


def check_triality():
    # G=S3^3 con sigma=(12), rho=(123), B=A3^3.
    base = list(itertools.permutations(range(3)))
    e = base[0]
    one = (e, e, e)
    rho = lambda m: (m[1], m[2], m[0])
    sigma = lambda m: (m[1], m[0], m[2])
    mul = lambda x, y: tuple(compose(a, b) for a, b in zip(x, y))
    inv = lambda x: tuple(inverse(a) for a in x)
    operation = lambda m, n: mul(mul(inv(rho(m)), n), inv(rho(rho(m))))
    parity = lambda x: tuple(compose(compose(a, a), a) != e for a in x)
    loop = {mul(inv(g), sigma(g)) for g in itertools.product(base, repeat=3)}
    assert len(loop) == 6
    for x in loop:
        assert mul(mul(x, rho(x)), rho(rho(x))) == one
    for x0, y0 in itertools.product(loop, repeat=2):
        z0 = operation(x0, y0)
        assert z0 in loop
        X = {x for x in loop if parity(x) == parity(x0)}
        Y = {y for y in loop if parity(y) == parity(y0)}
        H = {mul(z, inv(z0)) for z in loop if parity(z) == parity(z0)}
        U = {x: mul(operation(x, y0), inv(z0)) for x in X}
        V = {y: mul(operation(x0, y), inv(z0)) for y in Y}
        assert len(H) == 3 and set(U.values()) == set(V.values()) == H
        assert all(mul(a, b) == mul(b, a) and mul(a, b) in H for a in H for b in H)
        for x, y in itertools.product(X, Y):
            assert mul(operation(x, y), inv(z0)) == mul(U[x], V[y])


if __name__ == "__main__":
    print("Python", platform.python_version(), "semilla", SEED)
    for t in (chein(3), chein(4), commutative81()):
        print("orden", len(t), "ternas no asociativas", check_moufang(t, 0),
              "isótopos comprobados", check_isotopes(t))
    check_triality()
    print("Trialidad en S3^3 y bloques módulo A3^3. OK")
