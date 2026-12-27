"""C-19. Controles de los pasos discretos y de los coeficientes."""
from fractions import Fraction as F
from math import gcd, isqrt, factorial
from itertools import product, combinations
from functools import reduce
from operator import mul
from collections import defaultdict
import sys


def check(ok, *msg):
    if not ok:
        print('VIOLATION:', *msg)
        raise SystemExit(10)


def prod(v):
    return reduce(mul, v, 1)


def factors(n):
    k, fac = 2, []
    while k*k <= n:
        while n % k == 0:
            n //= k
            fac.append(k)
        k += 1
    return tuple(fac + ([n] if n > 1 else []))


def order_tree(left, right, inject=False):
    """Rectángulos que resuelven f(a) ≤ g(k)."""
    keys = sorted(set(left.values()) | set(right.values()))
    cuts = [(0, len(keys))]
    output = []
    pos = {k: i for i, k in enumerate(keys)}
    while cuts:
        pieces, nxt = [], []
        for lo, hi in cuts:
            if hi-lo == 1:
                if inject:
                    continue
                ix, iy = hi, lo
            else:
                ix = iy = (lo+hi)//2
                nxt.extend([(lo, ix), (iy, hi)])
            u = {a for a, va in left.items() if lo <= pos[va] < ix}
            v = {k for k, vk in right.items() if iy <= pos[vk] < hi}
            if u and v:
                pieces.append((u, v))
        output.append(pieces)
        cuts = nxt
    return output


def crossing(inject):
    trials, tests, equal = 0, 0, 0
    for X in (3600, 4096, 10000):
        h = isqrt(X)
        low = next(t for t in range(X) if (t+1)**10 > X**9)
        for y in (5, 7):
            for subset in (set(), {11, 13}, {11, 13, 17}):
                for e in (1, 11, 143):
                    P = {p for p in subset if gcd(p, e) == 1}
                    expected = []
                    for b in range(low+1, X+1):
                        large = [q for q in factors(b) if q > y]
                        if (not subset and not large) or (len(large) == 1 and large[0] in P):
                            expected.append(b)
                    left, right = {}, {}
                    for a in range(h, h*y):
                        large = [q for q in factors(a) if q > y]
                        small = [q for q in factors(a) if q <= y]
                        if small and a//small[-1] < h and (
                           (not subset and not large) or (len(large) == 1 and large[0] in P)):
                            left[a] = small[-1]
                    for k in range(1, h+1):
                        f = factors(k)
                        if not f or f[-1] <= y:
                            right[k] = min(f, default=y+1)
                    blocks = order_tree(left, right, inject)
                    output = defaultdict(int)
                    for U, sign in ((X, 1), (low, -1)):
                        hyper = order_tree({a:a for a in left}, {k:U//k for k in right})
                        for lev1, lev2 in product(blocks, hyper):
                            u, v = set(), set()
                            for (a0, k0), (a1, k1) in product(lev1, lev2):
                                A, K = a0 & a1, k0 & k1
                                if A and K:
                                    check(not (u & A or v & K), 'disjoint', X, y)
                                    u.update(A)
                                    v.update(K)
                                    tests += 1
                                    for a, k in product(A, K):
                                        output[a*k] += sign
                                        if left[a] == right[k]:
                                            equal += sign
                    check({b:count for b,count in output.items() if count} ==
                          {b:1 for b in expected}, 'order', X, y, sorted(subset), e,
                          sorted(b for b in expected if output[b] != 1)[:5])
                    trials += 1
    check(equal > 0, 'equality unused')
    print('cortes', trials, 'rectángulos dobles', tests, 'igualdades', equal)


def constants():
    lam = F(301, 200)
    q = F(57, 100)
    check(q * sum(q**k / factorial(k) for k in range(5)) > 1, 'exp')
    check(q * (1+lam/2) < 1 and q * (2+lam/2) < 1+F(2, 3), 'chord')
    check(F(4,3)*F(7,100) < (1-lam/2)/2, 'oscillation')
    for u in range(16, 300):
        r = F(1, u)
        H, z = F(1,2)-r/400, F(1,4)+3*r/4
        check(z <= F(3,10) and z < H and H + lam*r-2*z == r/400, 'margin', u)
    print('márgenes', 284)


def subsets(S):
    return [frozenset(c) for k in range(len(S)+1) for c in combinations(S, k)]


def sieve():
    # Niveles expresados en unidades de r. Los tamaños de los primos
    # sirven solo para calcular g y las probabilidades del modelo finito.
    primes = (5, 7, 11, 13, 17, 19, 23)
    v = dict(zip(primes, (2, 3, 5, 7, 8, 11, 14)))
    time = lambda T: sum(v[q] for q in T)
    g = lambda T: prod(F(1, q-1) for q in T)
    a = lambda T: prod(F(1, q-2) for q in T)
    leaves = [0, 0, 0]
    def pol(S, h, z, upper):
        if not S:
            return {frozenset():F(1)}
        if not upper:
            check(h >= z, 'invalid lower')
            if h+F(301,200) <= 2*z:
                leaves[0] += 1
                return {}
        if upper and h <= 2*z:
            leaves[1] += 1
            D = [d for d in subsets(S) if 2*time(d) <= h]
            G = sum(a(d) for d in D)
            lamb = {d:(-1)**len(d)*sum(a(j) for j in D if d <= j)/G/g(d) for d in D}
            res = defaultdict(F)
            for d, e in product(D, repeat=2):
                res[d | e] += lamb[d]*lamb[e]
            check(sum(w*g(d) for d,w in res.items()) == 1/G, 'quadratic')
            return res
        leaves[2] += 1
        res = defaultdict(F)
        res[frozenset()] = F(1)
        for i,q in enumerate(S):
            for d, w in pol(S[:i], h-v[q], v[q], not upper).items():
                res[d | {q}] -= w
        return res
    tests = 0
    for upper in (True, False):
        for h in range(0 if upper else 14, 43):
            P = pol(primes, h, 14, upper)
            check(all(time(T) <= h for T in P), 'level', h)
            total = F()
            for word in subsets(primes):
                p = g(word)*prod(1-F(1, q-1) for q in primes if q not in word)
                value = sum(w for T,w in P.items() if T <= word)
                exact = int(not word)
                check((value-exact)*(1 if upper else -1) >= 0, 'indicator', h, upper, word)
                total += p*value
                tests += 1
            check(total == sum(g(T)*w for T,w in P.items()), 'mean')
    check(all(leaves), 'missing branch', leaves)
    print('palabras', tests, 'ramas', leaves)


if __name__ == '__main__':
    crossing('--self-test' in sys.argv)
    constants()
    sieve()
    print('CONTROL_OK')

