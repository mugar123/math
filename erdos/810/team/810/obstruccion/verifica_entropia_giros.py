"""Leyes finitas y recuentos de entropia_giros.md. Sin dependencias externas."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, exp, factorial, log
from random import Random

from verifica_giros_completos import EXAMPLES, conflicts, verify_proper
from verifica_giros_escasos import turns
from verifica_potencias_giros import DATA

SEED = 81028659
TOL = 1e-9
rng = Random(SEED)


def entropy(weights):
    total = sum(weights.values())
    return log(total) - sum(w*log(w) for w in weights.values())/total


def complete(A, e, f):
    return (e[0], f[1]) in A and (f[0], e[1]) in A


def check_class(n, A, s):
    weights = Counter()
    for _ in range(12):
        E = tuple(sorted(rng.sample(A, s)))
        weights[E] += rng.randrange(1, 21)
    total = sum(weights.values())
    b = sum(w*sum(complete(A, e, f) for e, f in combinations(E, 2))
            for E, w in weights.items())/total
    collision = b/comb(s, 2) if s > 1 else 0
    values = []
    means = []
    for j in range(s):
        by_prefix = defaultdict(Counter)
        for E, w in weights.items():
            for S in combinations(E, j):
                for e in E:
                    if e not in S:
                        by_prefix[S][e] += w
        normalizer = total*comb(s, j)*(s-j)
        assert normalizer == sum(sum(z.values()) for z in by_prefix.values())
        avg_h = avg_M = 0.0
        for items in by_prefix.values():
            t = sum(items.values())
            marginals = Counter()
            for (_, y), w in items.items():
                marginals[y] += w
            M = sum(items[e]*items[f] for e in items for f in items
                    if complete(A, e, f))/t**2
            h = entropy(items)
            assert M + TOL >= exp(2*(h-entropy(marginals)))/n**2
            avg_h += h*t/normalizer
            avg_M += M*t/normalizer
        values.append(avg_h)
        means.append(avg_M)
        assert avg_h <= 2*log(n) - .5*log(j+1) + .5*log(1+2*collision*(j+1)) + TOL
    for j in range(s-1):
        assert means[j] + TOL >= exp(2*values[j])/n**4
        assert values[j+1] <= values[j] - (1-exp(-1))*means[j] + collision + TOL
    H = entropy(weights)
    assert abs(sum(values)-log(factorial(s))-H) < TOL
    assert H <= s*(2*log(n)+1.5-1.5*log(s)+.5*log(1+8*b/s)) + TOL
    return s


def check_table(n, A):
    a = len(A)
    m = rng.randrange(1, 2*n+1)
    weights = Counter()
    for _ in range(30):
        colors = tuple(rng.randrange(m) for _ in A)
        weights[colors] += rng.randrange(1, 21)
    V = sum(w*len(conflicts(dict(zip(A, t))))
            for t, w in weights.items())/sum(weights.values())
    bound = log(comb(a+m-1, m-1)) + a*(2*log(n)+1.5-1.5*log(a/m)+.5*log(1+8*V/a))
    assert entropy(weights) <= bound + TOL


def families(n, X, Y, *unused):
    t = {((x+i) % n, (y+i) % n): i for i in range(n) for x, y in zip(X, Y)}
    verify_proper(t)
    assert not conflicts(t)
    omega = [roles for roles, _ in turns(t)]
    for a in range(4):
        assert len({(w[a], t[w[2 if a in (0, 1) else 0]]) for w in omega}) == len(omega)
    s = 4 if n == 7 else 2
    count = 0
    for family in combinations(omega, s):
        if all(len({w[a] for w in family}) == s for a in range(4)):
            count += 1
            for z in (2, 3):
                verify_proper({w[z]: t[w[0]] for w in family})
    print("Orden", n, "giros", len(omega), "tamaño", s, "familias", count)


if __name__ == "__main__":
    steps = 0
    for _ in range(250):
        n = rng.randrange(2, 9)
        A = rng.sample(list(product(range(n), repeat=2)), rng.randrange(1, n*n+1))
        steps += check_class(n, A, rng.randrange(1, min(6, len(A))+1))
        check_table(n, A)
    print("Semilla", SEED, "clases y tablas", 250, "pasos", steps)
    for example in DATA + EXAMPLES:
        families(*example)
