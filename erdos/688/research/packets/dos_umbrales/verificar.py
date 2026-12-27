"""Controles de índices, pesos de criba y concurrencia de las ramas de B-302."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import gcd, prod, lcm, comb
from collections import Counter
import sys


class Violation(Exception):
    pass


def require(result, *context):
    if not result:
        raise Violation(" ".join(map(str, context)))


def row_coordinates():
    # Calcular las dos llegadas en coordenadas independientes.
    stats = Counter()
    band = (7, 11, 13, 17, 31)
    for n, shift in product((834, 887, 946), (1, 0, 3, 5)):
        classes = {p: (p**2 + (p // 2 + 3) * shift) % p for p in band}
        def labels(x):
            if x > n or x < 1:
                return frozenset()
            return frozenset(p for p in band if (x - classes[p]) % p == 0)
        data = [labels(i) for i in range(n + 1)]
        for p, q in permutations(band, 2):
            c = next(i for i in range(1, p * q + 1) if p in data[i] and q in data[i])
            row_p = {i: len(data[y]) - 1 for y in range(1, n + 1) if p in data[y]
                     for i in [(y - c) // p]}
            row_q = {i: len(data[z]) - 1 for z in range(1, n + 1) if q in data[z]
                     for i in [(z - c) // q]}
            for sigma in (-1, 1):
                direct = via_indices = 0
                for j, x in enumerate(range(c, n + 1, p * q)):
                    for r in range(5, 23):
                        i = q * j + sigma * r
                        y, z = x + sigma * p * r, x + sigma * q * r
                        A, B = labels(y), labels(z)
                        d, e = max(0, len(A) - 1), max(0, len(B) - 1)
                        require(y == c + i * p and z == c + q * (i + (p-q)*j),
                                "cambio de coordenada", p, q, j, r)
                        require(d == row_p.get(i, 0) and e == row_q.get(i + (p-q)*j, 0),
                                "grados", n, p, q, x, r, sigma)
                        stats["interior" if A and B else "exterior"] += 1
                        if d and e:
                            stats["doble"] += 1
                            for h in ((A | B) & data[x]) - {p,q}:
                                require(r % h == 0, "etiqueta original", h, x, p, q, r)
                            for h in (A & B) - data[x]:
                                require((p-q) % h == 0 and r % h != 0,
                                        "etiqueta nueva", h, p, q, x, r)
                                stats["nueva común"] += 1
                        weight = (x % 5 - 2) * (y % 3 - 1) * ((r % 2) - (r % 3))
                        direct += weight * d * e
                for j, x in enumerate(range(c, n + 1, p*q)):
                    for i, d in row_p.items():
                        r = sigma * (i - q * j)
                        if 5 <= r <= 22:
                            weight = (x % 5 - 2) * ((c + i*p) % 3 - 1) * ((r % 2) - (r % 3))
                            via_indices += weight * d * row_q.get(i + (p-q)*j, 0)
                require(direct == via_indices, "sumas con dos marcas", direct, via_indices)
    require(min(stats["exterior"], stats["doble"]) > 0, "frontera insuficiente", stats)
    return tuple(sorted(stats.items()))

def sieve():
    # Truncaciones breves para activar varias capas del resto de Bonferroni.
    blocks = ((2, 3, 5, 7), (11,))
    period = prod(p for group in blocks for p in group)
    checked = gaps = 0
    for orders in ((2, 0), (0, 0), (2, 2)):
        lower, upper = {}, {}
        selections = [sum((list(combinations(group, k)) for k in range(len(group)+1)), [])
                      for group in blocks]
        for choice in product(*selections):
            exponents = [len(c) for c in choice]
            d = prod(p for group in choice for p in group)
            excess = [max(0, e-o) for e, o in zip(exponents, orders)]
            coefficient = (-1)**sum(exponents)
            if sum(excess) == 0:
                upper[d] = coefficient
            if sum(excess) <= 1:
                lower[d] = coefficient
        def weight(i, coeffs):
            return sum(c for d, c in coeffs.items() if not i % d)
        values = [weight(i, upper) for i in range(period)]
        for i, u in enumerate(values):
            low = weight(i, lower)
            exact = int(gcd(i, period) == 1)
            require(low <= exact <= u, "cotas de criba", i, low, exact, u)
            gaps += int(low < 0 and u > 1)
            checked += 1
        require(F(sum(values), period) == sum(F(c,d) for d,c in upper.items()),
                "media de la mayorante", orders)
        for h in (1, 2, 3, 6, 8, 15, 21, 35, 2310):
            both = F(sum(v * values[(i-h) % period] for i,v in enumerate(values)), period)
            expanded = sum(F(a*b, lcm(d,e)) for d,a in upper.items()
                           for e,b in upper.items() if h % gcd(d,e) == 0)
            require(both == expanded, "segundo momento con residuos", h, orders, both, expanded)
    require(gaps > 0, "ninguna capa de resto efectiva", gaps)
    return checked, gaps


def add(x, y, Q):
    return tuple((a+b) % Q for a,b in zip(x,y))


def scale(a, v, Q):
    return tuple(a*b % Q for b in v)


def alt(x, y, Q):
    return sum(x[i]*y[i+1] - x[i+1]*y[i] for i in (0,2,4)) % Q


def diagonal(w):
    return w[:5] + (-w[5],)


def finite_consultations(mutant):
    count = successes = common = off = 0
    for Q in (3, 5, 7):
        S = range(1, Q)
        m = len(S)
        for seed in range(6):
            def vector(j):
                return tuple((3*i**2 + (seed+j+1)*i + seed*j + j**2) % Q for i in range(6))
            V, W, w = vector(1), vector(2), vector(3)
            Z = alt(V, W, Q)
            Yw = add(W, w, Q)
            Lv = diagonal(w)
            t, u = 1, Q-1
            C = add(V, scale(t+u, W, Q), Q)
            hist = Counter()
            pair_count = 0
            for v1, f in product(range(Q), repeat=2):
                v0 = (v1,) + vector(4)[1:5] + (0,)
                C1 = (f - alt(V, w, Q) - alt(v0, Yw, Q)) % Q
                C2 = (v1 - alt(Lv, Yw, Q)) % Q
                hit = []
                for b in S:
                    delta = add(v0, scale(b, Lv, Q), Q)
                    new_v = add(V, delta, Q)
                    new_z = (Z + f + b*v1) % Q
                    require((delta[-1]+b*w[-1]) % Q == 0, "sexta coordenada", b, Q)
                    actual = new_z == alt(new_v, Yw, Q)
                    predicted = (C1 + b*C2) % Q == 0
                    require(actual == predicted, "rama", Q, seed, b, C1, C2)
                    if actual:
                        hit.append(b)
                    count += 1
                    if b == t and actual:
                        aW = (Yw[1], -Yw[0], Yw[3], -Yw[2], Yw[5], -Yw[4])
                        linear = sum(W[i] * aW[i] for i in range(5)) + (2*t+u)*W[0]
                        sign = -1 if mutant else 1
                        offset = -new_v[0]+C[0]+t*Yw[0]+alt(diagonal(Yw), Yw, Q)+sign*W[5]*aW[5]
                        require((linear - offset) % Q == C2,
                                "hiperplano de (19)", Q, seed, v1, f, (linear-offset)%Q, C2)
                        other = (Z+f+u*v1) % Q == alt(add(V,add(v0,scale(u,Lv,Q),Q),Q),Yw,Q)
                        require(other == ((linear-offset) % Q == 0),
                                "doble llegada", t, u, Q)
                        off += 1
                hist[len(hit)] += 1
                pair_count += len(hit)*(len(hit)-1)
                successes += len(hit)
                if len(hit) >= 2:
                    common += 1
            require(hist[m] == 1 and hist[1] == (Q-1)*m and pair_count == m*(m-1),
                    "ley de activación simultánea", Q, hist, pair_count)
    return count, successes, common, off


def bilinear_kernel():
    # Reducir las dos filas del Gram por diferencia X-X' y sumar b exactamente.
    Q = 3
    space = list(product(range(Q), repeat=5))
    counts = Counter()
    for delta in space:
        parallel = 0
        for a,b,c,d,e in space:
            x,y,z,t,u = delta
            parallel += int((a*x+b*y+c*z+d*t+e*u) % Q == 0)
        gram = F(parallel * Q, len(space)) - 1
        require(gram == (Q-1 if not any(delta) else 0), "Gram (19)", delta, gram)
        counts[gram] += 1
    return tuple(sorted(counts.items()))


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    result = finite_consultations(sys.argv[1:] == ["--self-test"])
    print("CONTROL_OK", result, bilinear_kernel(), sieve(), row_coordinates())


if __name__ == "__main__":
    try:
        main()
    except Violation as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10)
