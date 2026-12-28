"""Check the gluings and entropy bounds. Only standard Python 3."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from random import Random

from verifica_lecturas import direct_rectangles


class LogSum(Counter):
    """Integer-prime logarithm combinations with rational coefficients."""
    def add(self, x, coeff):
        x = Fraction(x)
        for arg, sign in ((x.numerator, 1), (x.denominator, -1)):
            assert arg > 0
            p = 2
            while p*p <= arg:
                while arg % p == 0:
                    self[p] += sign * coeff
                    arg //= p
                p += 1
            if arg > 1:
                self[arg] += sign * coeff

    def add_form(self, other, coeff):
        for p, q in other.items():
            self[p] += q * coeff

    def certify_nonnegative(self):
        if all(c == 0 for c in self.values()):
            return "equality"
        val = sum(c * interval_log(p)[0 if c > 0 else 1]
                  for p, c in self.items() if c)
        assert val > 0
        return "strict"


_cache = {}
def interval_log(m):
    if m not in _cache:
        k = m.bit_length() - 1
        def reduced(x):
            z = (x - 1) / (x + 1)
            assert 0 <= z <= Fraction(1, 3)
            lo = sum(2 * z**(2*i+1) / (2*i+1) for i in range(22))
            hi = lo + 2 * z**45 / (45*(1-z*z))
            return lo, hi
        a, b = reduced(Fraction(2))
        u, v = reduced(Fraction(m, 1 << k))
        _cache[m] = k*a+u, k*b+v
    return _cache[m]


def entropy(dist):
    h = LogSum()
    for prob in dist.values():
        h.add(prob, -prob)
    return h


def project(law, fn):
    q = Counter()
    for x, p in law.items():
        q[fn(x)] += p
    return q


def duplicate(law, keys, fresh):
    kept = [k for k in keys if k not in fresh]
    expanded = kept + [k + str(i) for k in fresh for i in (0, 1)]
    by_fixed = defaultdict(list)
    for data, prob in law.items():
        vals = dict(zip(keys, data))
        by_fixed[tuple(vals[k] for k in kept)].append(
            (tuple(vals[k] for k in fresh), prob))
    new_law = Counter()
    for stationary, options in by_fixed.items():
        mass = sum(p for _, p in options)
        for (u, a), (v, b) in product(options, repeat=2):
            new_law[stationary + sum(zip(u, v), ())] += a*b/mass
    assert sum(new_law.values()) == 1
    diff = entropy(new_law)
    diff.add_form(entropy(project(law, lambda x: tuple(x[keys.index(k)] for k in kept))), 1)
    diff.add_form(entropy(law), -2)
    assert diff.certify_nonnegative() == "equality"
    return new_law, expanded


def check(n, private, selection, restrict, rnd):
    table = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
    if restrict:
        del table[n-1, n-1]
    def readings(a, b, c, u, v, w):
        return (b+c+u) % n, (a-c+v) % n, (a+b+w) % n
    sizes = n, n, n, private, private, 1
    data = Counter()
    for vals in product(*(range(d) for d in sizes)):
        x, y, z = readings(*vals)
        if table.get((x, y)) == z:
            data[vals] = rnd.randrange(1, 4) if selection else 1
    mass = sum(data.values())
    p = {x: Fraction(w, mass) for x, w in data.items()}
    keys = list('abcuvw')
    law, names = p, keys
    for new in (['a', 'v', 'w'], ['b', 'u', 'w0', 'w1'], ['c', 'u0', 'u1', 'v0', 'v1']):
        law, names = duplicate(law, names, new)
    for i, j, k in product('01', repeat=3):
        subset = ('a'+i, 'b'+j, 'c'+k, 'u'+j+k, 'v'+i+k, 'w'+i+j)
        recovered = project(law, lambda t: tuple(t[names.index(l)] for l in subset))
        assert recovered == p
    octa = direct_rectangles(table)
    gap = LogSum()
    gap.add(octa, 1)
    gap.add(n**3 * private**2, 8)
    gap.add_form(entropy(p), -8)
    for parent, delta, mult in ((2, 0, 2), (2, 1, 2), (1, 0, 1)):
        gap.add_form(entropy(project(p, lambda a: (a[parent], readings(*a)[delta]))), -mult)
        gap.add_form(entropy(project(p, lambda a: a[parent])), mult)
    print("order", n, "coins", private, "weighted", selection, "restricted", restrict,
          "atoms", len(p), "glued", len(law), "bound", gap.certify_nonnegative())


def power(n, k, restrict, rnd):
    table = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
    if restrict:
        del table[0, 0]
    points = list(product(range(n), repeat=k))
    data = Counter()
    for a, b, c in product(points, repeat=3):
        x = tuple((B+C) % n for B,C in zip(b,c))
        y = tuple((A-C) % n for A,C in zip(a,c))
        d = tuple((B+C-A) % n for A,B,C in zip(a,b,c))
        assert x == tuple((A+D) % n for A,D in zip(a,d))
        assert y == tuple((B-D) % n for B,D in zip(b,d))
        if all(table.get((X,Y)) == (A+B) % n for X,Y,A,B in zip(x,y,a,b)):
            W = x[0] if restrict else 0
            data[a,b,c,d,W,x,y] = rnd.randrange(1,4) if restrict else 1
    mass = sum(data.values())
    p = {x: Fraction(w, mass) for x,w in data.items()}
    gap = LogSum()
    gap.add(direct_rectangles(table)**k, 2)
    for indices, mult in (((0,1,2),9), ((0,1,3),9), ((1,2,3),4), ((0,2,3),4)):
        gap.add(n**(3*k) * (n if restrict else 1), mult)
        gap.add_form(entropy(project(p, lambda a: tuple(a[j] for j in (*indices, 4)))), -mult)
    for j in (5,6):
        gap.add_form(entropy(project(p, lambda a: (a[j],a[4]))), -5)
        gap.add_form(entropy(project(p, lambda a: a[4])), 5)
    print("order", n, "power", k, "restricted", restrict, "atoms", len(p),
          "bound", gap.certify_nonnegative())


def main():
    seed = 810280906
    rnd = Random(seed)
    print("seed", seed)
    for n, private in ((2, 1), (2, 2), (3, 1)):
        for weighted, restricted in product((False, True), repeat=2):
            check(n, private, weighted, restricted, rnd)
    for n,k,restricted in product((2,3), (1,2), (False,True)):
        power(n,k,restricted,rnd)


if __name__ == "__main__":
    main()
