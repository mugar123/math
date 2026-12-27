#!/usr/bin/env python3
"""B-115. Controles finitos deterministas, sin paquetes externos."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import prod, gcd

counts = Counter()


def check(ok, label, case):
    if not ok:
        print(f"VIOLATION: {label} {case}")
        raise SystemExit(10)
    counts[label] += 1


def subsets(a):
    for k in range(len(a) + 1):
        yield from combinations(a, k)


def groups(p):
    # Todas las permutaciones con sus elecciones de grupo para p=3,5.
    sizes = [3] + [2] * ((p - 3) // 2)
    for perm in permutations(range(p)):
        for chosen in product(*(range(j) for j in sizes)):
            x, y = [0] * p, [0] * p
            start = 0
            for j, a in zip(sizes, chosen):
                for i in range(j):
                    r = perm[start + i]
                    x[r] = j if i == a else 0
                    y[r] = 0 if i == a else F(j, j - 1)
                start += j
            yield x, y


def partitions(mutate):
    for p in (3, 5):
        data = list(groups(p))
        for i, j in product(range(p), repeat=2):
            mean = sum((x[i] - 1) * (y[j] - 1) for x, y in data) / F(len(data))
            target = F(1, p - 1) if i != j else -1
            if mutate and (p, i, j) == (3, 0, 1):
                target -= F(1, p - 1)
            check(mean == target, "covarianza_cruzada", (p, i, j, mean, target))
    # Producto de dos primos. Para un par concreto los valores en
    # (0,h) dependen solo de la igualdad en cada coordenada.
    laws = {}
    for p in (3, 5):
        for h in (0, 1):
            laws[p, h] = Counter((x[0] - 1, y[h] - 1) for x, y in groups(p))
    neg = 0
    for h in range(15):
        for R in (1, 3, 4, 5, 14, 15):
            num = den = 0
            for (a, b), ca in laws[3, int(h % 3 != 0)].items():
                for (u, v), cb in laws[5, int(h % 5 != 0)].items():
                    def Z(x, y):
                        return 1 + x * (R >= 3) + y * (R >= 5) + x*y*(R >= 15)
                    num += ca*cb*Z(a, u)*Z(b, v)
                    den += ca*cb
                    neg += int(Z(a, u) < 0)
                    # B={3}. Error de (6) con el primer primo ya incluido.
                    if R >= 3:
                        err = Z(a, u) - (1+a)*(1+u*(R >= 5))
                        check(err == -a*u*(5 <= R < 15), "pieza", (R, a, u))
            z3 = F(3, 2)*(h % 3 != 0) - 1
            z5 = F(5, 4)*(h % 5 != 0) - 1
            check(num == den * Z(z3, z5), "nucleo", (R, h))
    check(neg > 0, "signo", neg)


def small_cells():
    # Ley no uniforme en 3 x 5. Se compara la ley plantada de U
    # con el sesgo por masa, y el recuento inverso de V dentro de R.
    P = (3, 5)
    pts = list(product(*(range(p) for p in P)))
    mass = {z: (1 + z[0] + 2*z[1]) % 5 for z in pts}
    total = sum(mass.values())
    def boxes(sizes):
        return list(product(*(list(combinations(range(p), s)) for p, s in zip(P, sizes))))
    def inside(z, box):
        return all(x in b for x, b in zip(z, box))
    s = (1, 2)
    V = boxes(s)
    hist = Counter()
    bysize = Counter()
    for v in V:
        for z in pts:
            u = tuple(tuple(sorted(set(b) | {x})) for b, x in zip(v, z))
            hist[u] += mass[z]
            bysize[tuple(map(len, u))] += mass[z]
    for sz, cnt in bysize.items():
        grid = boxes(sz)
        for u in grid:
            w = sum(mass[z] for z in pts if inside(z, u))
            check(hist[u]*len(grid)*total*prod(sz) == cnt*w*prod(P),
                  "plantacion", (sz, u))
    for R in boxes((2, 3)):
        vs = [v for v in V if all(set(a) <= set(b) for a, b in zip(v, R))]
        for z in pts:
            if inside(z, R):
                for r in (0, 1, 2):
                    good = sum(sum(x not in b for x, b in zip(z, v)) <= r for v in vs)
                    exact = sum(prod((len(R[i])-s[i] if i in S else s[i]) for i in range(2))
                                for S in subsets(range(2)) if len(S) <= r)
                    check(good*6 == len(vs)*exact, "recuperacion", (R, z, r))
    # Ronda de fragmentación, leyes uniformes sobre todas las subfamilias
    # no vacías de las parejas del universo de cuatro elementos.
    ground = tuple(range(4))
    pairs = list(combinations(ground, 2))
    for family in subsets(pairs):
        if not family:
            continue
        for B in subsets(ground):
            for f in family:
                U = set(B) | set(f)
                representative = next(g for g in family if set(g) <= U)
                out = set(representative) - set(B)
                check(out <= set(f), "fragmento", (family, B, f))
        for U in subsets(ground):
            for f in family:
                if set(f) <= set(U):
                    # Bernoulli 1/3, denominador 3^4.
                    lhs = sum(2**(4-len(B)) for B in subsets(ground)
                              if set(B) | set(f) == set(U))
                    check(lhs == 2**(4-len(U))*3**len(f), "union", (U, f))



def moments():
    pts = list(product(range(2), range(3)))
    axes = list(subsets((0, 1)))
    def label(z, S):
        return tuple(z[i] for i in S)
    def matches(z, S):
        return [v for v in pts if label(v, S) == label(z, S)]
    cells = {(S, z): matches(z, S) for S in axes for z in pts}
    for values in product(range(2), repeat=6):
        f = dict(zip(pts, values))
        means = {(S, z): F(sum(f[v] for v in cells[S, z]), len(cells[S, z]))
                 for S in axes for z in pts}
        h = {(T, z): sum((-1)**(len(T)-len(S))*means[S, z] for S in subsets(T))
             for T in axes for z in pts}
        check(sum(v*v for v in h.values()) == sum(f.values()), "parseval", values)
        for t in (2, 4, 6):
            u = 10*t
            rhs = 0
            for S in axes:
                for z in pts:
                    H2 = sum(u**(2*(len(T)-len(S))) *
                             sum(h[T, v]**2 for v in cells[S, z])/len(cells[S, z])
                             for T in axes if set(S) <= set(T))
                    rhs += u**(t*len(S)) * H2**(t//2)
            check(sum(x**t for x in values) <= rhs, "momento", (values, t))
        # Médias exactamente sobre una progresión que recorre el CRT.
        for cutoff in (1, 2, 3, 5, 6):
            def g(z):
                return sum(h[T, z] for T in axes if prod((2, 3)[j] for j in T) <= cutoff)
            energy = sum(h[T, z]**2 for T in axes for z in pts
                         if prod((2, 3)[j] for j in T) <= cutoff)
            check(sum(f[z]*g(z) for z in pts) == energy, "energia", (values, cutoff))
            check(sum(g(((7*i+1) % 2, (7*i+1) % 3))**2 for i in range(6)) == energy,
                  "crt", (values, cutoff))


def mobius(d):
    # Solo se usa en divisores de 2*3*5*7.
    return (-1)**sum(d % p == 0 for p in (2, 3, 5, 7))


def kernel():
    # Compara producto de factores locales con sumas de Ramanujan,
    # evaluadas por la fórmula de divisores sin trigonometría aproximada.
    for h in range(210):
        for R in (1, 5, 7, 34, 35):
            local = lambda p: F(p, p-1)*(h % p != 0)
            left = local(2)*local(3)*sum(prod(local(p)-1 for p in T)
                                        for T in subsets((5, 7)) if prod(T) <= R)
            right = 0
            for T in subsets((2, 3, 5, 7)):
                d = prod(T)
                if gcd(d, 35) <= R:
                    ram = sum(prod(S)*mobius(d//prod(S)) for S in subsets(T)
                              if h % prod(S) == 0)
                    right += F(mobius(d)*ram, prod(p-1 for p in T))
            check(left == right, "ramanujan", (h, R))


def matching():
    # Familias inducidas de dos o tres saltos, sin ordenar por etiquetas
    # salvo el orden creciente de los primos.
    for n in range(8, 21):
        ps = [p for p in range(n//2+1, n+1) if all(p % j for j in range(2, p))]
        for k in (2, 3):
            for P in combinations(ps, k):
                for X in product(*(range(1, n-p+1) for p in P)):
                    Y = tuple(x+p for x, p in zip(X, P))
                    if len(set(X)) < k or len(set(Y)) < k:
                        continue
                    if any(y-x in P for i, x in enumerate(X)
                           for j, y in enumerate(Y) if i != j):
                        continue
                    extra = sum(y-x in ps for x in X for y in Y) - k
                    check(extra == sum(y-x in set(ps)-set(P) for x in X for y in Y),
                          "complemento", (n, X, P))
                    for q in (1, 2, 3):
                        for b in {p % q for p in P}:
                            cell = [p for p in ps if p % q == b]
                            selected = [p for p in P if p % q == b]
                            den = sum(cell)
                            num = sum(selected)
                            # Pesos enteros p en lugar de log p. Identidades
                            # válidas para cualquier peso positivo.
                            res = {p: p*(den*(p in P)-num) for p in cell}
                            check(sum(res.values()) == 0, "centrado", (P, cell))
                            for a in range(q):
                                ix = [i for i in range(k) if X[i] % q == a
                                      and P[i] in selected]
                                if not ix:
                                    continue
                                diffs = [Y[i]-X[j] for i in ix for j in ix]
                                check(all(d % q == b for d in diffs), "clase", (P, q, b))
                                check(sum(res.get(d, 0) for d in diffs)
                                      == den*sum(P[i] for i in ix)
                                      - num*sum(d for d in diffs if d in cell),
                                      "rectangulo", (P, q, a, b))
                            # Descomposición por umbrales de una función racional.
                            score = {p: (p % 7)-3 for p in cell}
                            levels = [sum(res[p] for p in cell if score[p] >= v)
                                      for v in range(-2, 4)]
                            corr = sum(res[p]*score[p] for p in cell)
                            check(sum(levels) == corr and 6*max(levels) >= corr,
                                  "umbrales", (P, b, q))
                    for p in (2, 3):
                        for side in (X, Y):
                            for b in set(x % p for x in side):
                                ids = [i for i in range(k) if side[i] % p == b]
                                check(all((Y[j]-X[i]) % p for i in ids for j in ids),
                                      "poda", (n, X, P, p, b))


def constants():
    # Márgenes racionales de los exponentes de (3), (8), (9), (11).
    D = 200
    for a in (1, 2, 5, 10, 100, 1000):
        a0 = 2*a + 7
        a1 = 2*a0 + 2
        f = a1 + 3
        g = 2*(f+1)
        K = a1 + 7
        C = 10 + 10*D*K
        N = 2*C + 2*D*K + 11
        T = 2*C + 2*a1 + 11
        U = 4*(T+10)+1
        H = 10*(N+U+g)
        check(H > max(2*g, 2*D*K, U), "orden", a)
        check(f*D+3*g-(D-3)*(H-g) < -(2*N+1)*D, "cola", a)
        check(N > 2*C+2*D*K+10 and T > 2*C+2*a1+10,
              "perdidas", a)
    for L in (100, 1000, 10000, 19199, 19200, 100000):
        t = 2*L
        u = 10*t
        check((max(48*u*u, 1+16*u*u) <= L**3) == (L >= 19200), "potencia", L)
        check((1+u*u)*L**4 <= L**(D-60), "vacio", L)
        # u^(t/(t-2)) <= u^2 si t>=4.
        check(2*L**4*u**2*L**30 <= L**(D//4), "seccion", L)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    partitions(args.self_test)
    small_cells()
    moments()
    kernel()
    matching()
    constants()
    print("CONTROL_OK", sum(counts.values()), dict(sorted(counts.items())))

