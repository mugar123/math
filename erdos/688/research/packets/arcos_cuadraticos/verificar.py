"""Comprobaciones exactas e independientes de las fórmulas de B-303."""
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product


class Violation(Exception):
    pass


def check(ok, *info):
    if not ok:
        raise Violation(" ".join(map(str, info)))


def divides(poly, factor, p):
    a = list(poly)
    while len(a) >= len(factor):
        lead = a[-1]
        for j, b in enumerate(reversed(factor), 1):
            a[-j] = (a[-j] - lead * b) % p
        a.pop()
    return not any(a)


class Extension:
    """F_p[x]/f, coeficientes en orden de grado creciente."""

    def __init__(self, p, d):
        check(p in (3, 5) and d in (3, 7), "campo", p, d)
        self.p = p
        self.d = d
        self.size = p ** d
        all_factors = [c+(1,) for j in range(1, d//2+1)
                       for c in product(range(p), repeat=j)]
        self.mod = next(c+(1,) for c in product(range(p), repeat=d)
                        if c[0] and not any(divides(c+(1,), g, p) for g in all_factors))
        self.vectors = [tuple((a//p**j) % p for j in range(d))
                        for a in range(self.size)]
        self.index = {x: i for i, x in enumerate(self.vectors)}

    @lru_cache(maxsize=16384)
    def sub(self, a, b):
        return self.index[tuple((x-y) % self.p for x, y in
                               zip(self.vectors[a], self.vectors[b], strict=True))]

    def add(self, a, b):
        return self.sub(a, self.sub(0, b))

    @lru_cache(maxsize=16384)
    def mul(self, a, b):
        d, p = self.d, self.p
        z = [0] * (2*d-1)
        for i, x in enumerate(self.vectors[a]):
            if x:
                for j, y in enumerate(self.vectors[b]):
                    z[i+j] += x*y
        for i in range(2*d-2, d-1, -1):
            t = z[i] % p
            if t:
                for j in range(d):
                    z[i-d+j] -= t*self.mod[j]
        return self.index[tuple(r % p for r in z[:d])]

    @lru_cache(maxsize=4096)
    def inv(self, a):
        check(a != 0, "denominador nulo")
        k, x, y = self.size-2, a, 1
        while k:
            if k % 2:
                y = self.mul(x, y)
            x, k = self.mul(x, x), k//2
        check(self.mul(a, y) == 1, "inversa", a)
        return y

    def div(self, x, y):
        return self.mul(x, self.inv(y))

    def arc(self, theta, t):
        return self.add(t*t % self.p, self.mul(theta, t))


def choose(field, count):
    # Eliminación exhaustiva de todas las relaciones bilineales.
    p, N = field.p, field.size
    excluded, selected = set(range(p)), []
    for x in range(p, N):
        if x in excluded:
            continue
        selected.append(x)
        for a, b, c in product(range(p), repeat=3):
            if a or b or c:
                v = field.add(field.mul(field.add(field.mul(a, x), b), x), c)
                check(v, "relación cuadrática", x, a, b, c)
        for a, b, c, d in product(range(p), repeat=4):
            if a or c:
                y = field.div(field.sub(0, field.add(field.mul(b, x), d)),
                              field.add(field.mul(a, x), c))
                excluded.add(y)
        if len(selected) == count:
            break
    check(len(selected) == count, "faltan parámetros")
    return selected


def ratios(field, parameters, K):
    seen = {}
    for x in parameters:
        f = {a: field.arc(x, a) for a in K}
        check(len(set(f.values())) == len(K), "arco no inyectivo", x)
        for a, b, c in permutations(K, 3):
            r = field.div(field.sub(f[c], f[a]), field.sub(f[b], f[a]))
            term = (x, a, b, c)
            check(r not in seen, "terna repetida", r, seen.get(r), term)
            seen[r] = term
    return len(seen)


def full_table(field, theta, K):
    p, N, k = field.p, field.size, len(K)
    base = {t: field.arc(theta, t) for t in K}
    labels, pairs, triples, hist = Counter(), Counter(), Counter(), Counter()
    for b in range(1, N):
        for c in range(N):
            arc = {t: field.add(c, field.mul(b, value)) for t, value in base.items()}
            for x, y in product(range(p), repeat=2):
                at = sorted(i for t, i in arc.items() if y == t*x % p)
                hist[len(at)] += 1
                labels.update(at)
                pairs.update(combinations(at, 2))
                triples.update(combinations(at, 3))
    check(len(labels) == N and set(labels.values()) == {(N-1)*k*p}, "etiquetas")
    check(len(pairs) == N*(N-1)//2 and set(pairs.values()) == {k*(k-1)}, "parejas")
    check(max(triples.values()) == 1, "ternas")
    check(set(hist) <= {0, 1, k} and hist[k] == N*(N-1), "grados")
    loss = sum(max(0, a-1)*b for a, b in hist.items())
    check(loss == (k-1)*(N-1)*N and p*loss <= sum(hist.values()), "pérdida")
    return sum(hist.values()), len(pairs), len(triples), loss


def translated(field, theta, dim):
    # La miniatura usa proyección sobre una o dos coordenadas del dual.
    sub, add, mul, div = field.sub, field.add, field.mul, field.div
    p, N = field.p, field.size
    check((p, N) == (3, 27), "tamaño de la miniatura")
    form = lambda coeff, x: mul(coeff, x) % p
    frob = lambda a: mul(mul(a, a), a)
    restriction = lambda v, h, a: add(mul(v, a), mul(h, frob(a)))
    m = p**dim
    U = range(m)
    W = {a for a in range(N) if all(form(v, a) == 0 for v in U)}
    check(len(W)*m == N, "ortogonal")
    k = p
    size = Fraction(p*(N-1), k-1)
    s = N/size
    weights = [k-1-s] + [-s]*(p-1)
    corr = [sum(weights[t]*weights[(t+d) % p] for t in range(p))/p for d in range(p)]
    mu2 = 1/(size*size)
    var = corr[0]-mu2
    check(sum(corr)/p == mu2, "independencia en la recta")
    cases, identities = [0, 0, 0], 0
    for B in range(1, N):
        a = mul(B, theta)
        beta, R = div(frob(B), B), div(a, B)
        star = sub(frob(a), mul(a, beta))
        check(star, "dependencia")
        coeffs = [[] for _ in range(p)]
        for alpha, tau in product(range(1, m), U):
            v1 = sub(0, mul(alpha, beta))
            v2 = sub(div(mul(alpha, star), B), mul(tau, beta))
            m1a, m2a = restriction(v1, alpha, a), restriction(v2, tau, a)
            check(restriction(v1, alpha, B) == 0 and
                  restriction(v2, tau, B) == m1a != 0, "formas")
            for t in range(p):
                i = add(mul(t, a), mul(t*t % p, B))
                first = add(restriction(v1, alpha, i), m2a)
                second = restriction(v2, tau, i)
                check(second == mul(t, first) and
                      first == mul(star, add(tau, mul(add(t, R), alpha))), "fibra")
                coeffs[t].append(first)
                identities += 1
        for delta in range(1, N):
            w = mul(delta, star)
            case = 0 if w not in W else 1 if mul(w, R) not in W else 2
            cases[case] += 1
            expected = mu2 + var * (0, Fraction(-1, m-1), 1)[case]
            for row in coeffs:
                total = sum(corr[form(v, delta)] for v in row)
                check(total == len(row)*expected, "covarianza", case, delta)
    return identities, tuple(cases)


def check_sizes(p, k):
    v = p**7
    lam = p**3*k*(k-1)
    P = Fraction(p*(v-1), k-1)
    n0 = p*p*p**3*(v-1)*v
    n = -((-lam*P*P)//1)
    rho, s = lam*P*P/n, v/P
    loss = Fraction(p**3*(v-1)*v*(k-1), n)
    h = rho*s/p
    C = rho*s*(Fraction((k-1)**2, p) - 2*s*(k-1)/p + s*s)
    check(n >= n0 and 1-rho*s+loss == Fraction(n - n0//(p*p)*(1+k*(p-1)), n),
          "relleno", p, k)
    check(C*h == (rho*s)**2*((1-Fraction(1, p))*Fraction((k-1)**2, p*p)
                              + 1/(p*P*P)), "segundo momento", p, k)
    check(loss*p <= 1, "exceso", p, k)
    return int(n == n0 or n % p**5 == 0)


def main(test):
    large = Extension(3, 7)
    params = choose(large, 27)
    if test:
        # El cambio de variable t -> t+1 preserva la terna salvo traslación.
        params = [params[0], large.add(params[0], 2)]
    count = ratios(large, params, range(3))
    check(not test, "el mutante sobrevivió")
    small = Extension(3, 3)
    x = choose(small, 1)[0]
    other = Extension(5, 3)
    extra = ratios(other, choose(other, 1), [0, 1, 3, 4])
    sizes = [check_sizes(p, k) for p in (3, 5, 7, 11, 13, 17, 19, 23, 101, 1009)
             for k in range(3, p+1)]
    print("CONTROL_OK", large.mod, count, extra, full_table(small, x, range(3)),
          translated(small, x, 1), translated(small, x, 2), len(sizes), sum(sizes))


if __name__ == "__main__":
    try:
        main("--self-test" in sys.argv)
    except Violation as issue:
        print("VIOLATION:", issue)
        sys.exit(10)
