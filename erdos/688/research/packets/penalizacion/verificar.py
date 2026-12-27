"""B-197. Test racional de la barrera, el gradiente de la mezcla producto y el redondeo."""
from fractions import Fraction as R
from functools import lru_cache
from itertools import product
from math import isqrt, prod
import sys


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


K = R(39, 25)


def g(k):
    return max(0, k-1)


@lru_cache(None)
def h(k):
    return R(0) if k <= 1 else R(67, 100) if k == 3 else R(k-1, k)


@lru_cache(None)
def slope(k):
    t = k+2
    return R(1, 2*t) if t <= 3 else R(1, 2*(t-1))-R(1, (t-1)**3)


def deriv(x):
    j = int(x)
    return slope(j)+(x-j)*(slope(j+1)-slope(j))


def value(x):
    j = int(x)
    return (sum(slope(i)+slope(i+1) for i in range(j)) +
            (x-j)*(slope(j)+deriv(x)))/2


def slack(d, b, c, k=K):
    lead = d*g(d)*slope(d-2)*(d-2-b+R(2*c, d)) if d >= 2 else R(0)
    return (lead + (b-c)*h(b) - (d-c)*h(b+1) + R(d*b-c-d*g(d), 2)
            + k*g(d) - g(b))


def degrees(k):
    # Relajación entera de los tres contadores, no un sistema de clases.
    weights = [(0, 5, 0, 6), (1, 1, 0, 34), (1, 2, 1, 28), (4, 2, 0, 3),
               (5, 3, 0, 4), (6, 4, 0, 5), (1, 0, 0, 34)]
    def total(f):
        return sum(m*f(d, b, c) for d, b, c, m in weights)
    check(total(lambda d, b, c: d-b) == 0, "primer momento")
    check(total(lambda d, b, c: d*(d-1)) == total(lambda d, b, c: b*(b-1)) ==
          total(lambda d, b, c: d*b-c) == 266, "segundo momento")
    check(total(lambda d, b, c: abs(d*g(d)*(d-2-b)) + c*g(d)) == 0, "anclas")
    for j in range(1, 7):
        check(total(lambda d, b, c: (b-c)*(b == j)-(d-c)*(b+1 == j)) == 0,
              "incremento", j)
    lossa = total(lambda d, b, c: g(d))
    lossb = total(lambda d, b, c: g(b))
    check(lossb <= k*lossa, "barrera puntual", lossb, k*lossa)
    check((lossa, lossb) == (50, 78), "costes")
    check(total(lambda d, b, c: b*c-d*c) == 28, "límite aritmético")
    seen = 0
    for d in range(91):
        for b in range(61):
            for c in set([0, min(d, b)]):
                check(slack(d, b, c, k) >= 0, "déficit local", d, b, c)
                seen += 1
        check(slope(d) > slope(d+1) > 0, "derivadas", d)
    return seen


def law(probs):
    # Coeficientes de la generatriz del número de aciertos.
    a = [R(1)]
    for p in probs:
        a = [v*(1-p)+w*p for v, w in zip(a+[0], [0]+a)]
    return a


def indicators(P, labels, x):
    return {p: int(labels[p] == x % p) for p in P}


def word(P, labels, n, delta):
    # Ambas listas tienen las mismas multiplicidades enteras, con longitud exacta.
    L = ((2*n)**10-1).bit_length()
    m2 = R((256*L)**2*max(P)**3, n)/delta**4
    m = 1+isqrt((m2.numerator-1)//m2.denominator)
    check((m-1)**2 < m2 <= m*m, "techo")
    s = sum(R(1, p) for p in P)
    counts = {p: int(m/(s*p)) for p in P}
    for p in P[:m-sum(counts.values())]:
        counts[p] += 1
    check(sum(counts.values()) == m, "longitud")
    pairs = []
    for p, q in product(P, repeat=2):
        if p == q:
            continue
        mass = s*s*R(p*q*counts[p]*counts[q], m*m)
        for x in range(1, n+1):
            if x % p == labels[p] and x % q == labels[q]:
                pairs.append((x, p, q, mass))
    return m, pairs


def sample(P, labels, n, pairs, delta):
    D = [0]+[sum(indicators(P, labels, x).values()) for x in range(1, n+1)]
    check(all(D[x] >= 2 for x, p, q, _ in pairs), "soporte")
    def k(d):
        return slope(d-2) if d >= 2 else 0
    empirical = sum(w*(D[x]-2)*k(D[x]) for x, p, q, w in pairs)/n
    correct = R(sum(d*g(d)*(d-2)*k(d) for d in D), n)
    check(empirical >= correct-delta, "término constante")
    for p in P:
        for a in range(p):
            first = sum(w*k(D[x]) for x, q, r, w in pairs
                        if x % p == a and p not in (q, r))
            other = sum((D[x]-j)*(D[x]-j-1)*k(D[x]) for x in range(1, n+1)
                        if x % p == a for j in [int(a == labels[p])])
            check(p*(first-other) <= 2*delta*n, "consulta", p, a)
    return D


def potential(P, z, n, pairs):
    H = [sum(h(k) for k in range(1, i+1)) for i in range(len(P)+1)]
    first = sum(w*value(sum(z[r, x % r] for r in P if r not in (p, q)))
                for x, p, q, w in pairs)
    second = sum(sum(a*b for a, b in zip(H, law(z[r, x % r] for r in P)))
                 for x in range(1, n+1))
    return (first-second)/n


def gradient(P, z, n, pairs):
    grad = dict.fromkeys(z, R(0))
    for x, p, q, w in pairs:
        free = [r for r in P if r not in (p, q)]
        f = sum(z[r, x % r] for r in free)
        for r in free:
            grad[r, x % r] += w*deriv(f)
    for x in range(1, n+1):
        for r in P:
            st = law(z[p, x % p] for p in P if p != r)
            grad[r, x % r] -= sum(v*h(i+1) for i, v in enumerate(st))
    return {k: v/n for k, v in grad.items()}


def risk(P, z, n):
    return sum(sum(g(j)*v for j, v in enumerate(law(z[p, x % p] for p in P)))
               for x in range(1, n+1))/n


def decode(P, n, pairs, delta):
    # Esta función solo recibe la palabra. No conoce el perfil verdadero.
    z = {(p, i): R(int(i == 0)) for p in P for i in range(p)}
    hist = []
    for j in range(48):
        G = gradient(P, z, n, pairs)
        y = {p: max(range(p), key=lambda i: G[p, i]) for p in P}
        change = {k: int(y[k[0]] == k[1])-v for k, v in z.items()}
        gap = sum(G[k]*change[k] for k in z)
        check(gap >= 0, "dirección")
        hist.append(gap)
        if gap <= delta:
            break
        f0 = potential(P, z, n, pairs)
        lam = R(1)
        while lam > delta/(3*len(P)**2):
            new = {k: z[k]+lam*change[k] for k in z}
            if potential(P, new, n, pairs) >= f0+lam*gap/2:
                break
            lam /= 2
        else:
            lam = delta/(3*len(P)**2)
            new = {k: z[k]+lam*change[k] for k in z}
        check(potential(P, new, n, pairs) >= f0+lam*gap/2, "subida")
        z = new
    else:
        check(False, "límite del ejemplo")
    z0 = dict(z)
    before = risk(P, z, n)
    for p in P:
        # Producto condicionado, incluso en los empates se usa solo el soporte.
        candidates = [i for i in range(p) if z[p, i] > 0]
        def score(i):
            return sum(1-prod(1-z[q, x % q] for q in P if p != q)
                       for x in range(i if i else p, n+1, p))
        pick = min(candidates, key=score)
        for j in range(p):
            z[p, j] = R(int(j == pick))
        after = risk(P, z, n)
        check(after <= before, "redondeo", p)
        before = after
    return z0, hist, before


def example(labels, delta):
    P, n = tuple(labels), 512
    m, pairs = word(P, labels, n, delta)
    D = sample(P, labels, n, pairs, delta)
    z, hist, result = decode(P, n, pairs, delta)
    active = [[a for a in range(p) if z[p, a]] for p in P]
    G = gradient(P, z, n, pairs)
    gap = sum(v*(int(labels[p] == i)-z[p, i]) for (p, i), v in G.items())
    check(gap <= hist[-1] <= delta, "parada")
    mixloss, mixdir, mixother = R(0), R(0), R(0)
    for choice in product(*active):
        old = dict(zip(P, choice))
        prob = prod(z[p, old[p]] for p in P)
        for x in range(1, n+1):
            y, u = indicators(P, labels, x), indicators(P, old, x)
            b = sum(u.values())
            c = sum(u[p]*y[p] for p in P)
            d = D[x]
            mixloss += prob*g(b)/n
            mixdir += prob*((b-c)*h(b)-(d-c)*h(b+1))/n
            mixother += prob*(d*b-c-d*(d-1))/n
    direct = R(0)
    for x, p, q, weight in pairs:
        free = [r for r in P if r not in (p, q)]
        f = sum(z[r, x % r] for r in free)
        direct += weight*(D[x]-2-f)*deriv(f)/n
    check(mixdir+direct == gap, "dirección de producto")
    orig = R(sum(map(g, D)), n)
    check(result <= mixloss == risk(P, z, n), "riesgo")
    check(abs(mixother) <= R(2*len(P)*(len(P)-1), n), "parejas")
    check(mixloss <= K*orig+gap+3*delta+mixother/2, "transferencia")
    return len(hist)-1, m, len(pairs), str(orig), str(result)


def main():
    seen = degrees(K-R(1, 100000) if "--self-test" in sys.argv else K)
    ex = [example(dict(zip((11, 13, 17, 19), t)), R(1, 1000))
          for t in ((1, 1, 1, 1), (6, 12, 0, 3))]
    print("CONTROL_OK", seen, ex)


if __name__ == "__main__":
    main()
