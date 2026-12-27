"""B-121, comprobaciones finitas exactas sin paquetes externos.

Para 6<=n<=10 y p=3,5,7 se enumeran muestras, soluciones y ramas
codiciosas para tres umbrales. En [1,7] se prueban todas las consultas
de la criba 3,5 y todos los estados de una ronda 5,7, incluidas todas
las subconsultas vivas. Se comprueban momentos en dos densidades y
dos inclinaciones, por enumeración Bernoulli. El test de la ronda usa
7/10 como tope racional ligeramente superior a log 2 y verifica la
desigualdad de borrado con ese tope. No prueba límites asintóticos.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def subsets(X):
    for k in range(len(X)+1):
        for A in combinations(X, k):
            yield frozenset(A)


def sieve(X, planted):
    primes = (3, 5)
    outcomes = [frozenset(x for x in X if all(x % q != b for q, b in zip(primes, R)))
                for R in product(*map(range, primes))]
    s = prod(F(q-1, q) for q in primes)
    for A in subsets(X):
        exact = F(sum(A <= U for U in outcomes), len(outcomes))
        predicted = prod(1-F(len({x % q for x in A}), q) for q in primes)
        if planted and A == {1, 2}:
            predicted = s**len(A)
        check(exact == predicted, "criba", sorted(A), exact, predicted)
    return len(outcomes)


def conditioning(n, bound):
    X = range(1, n+1)
    primes = (3, 5, 7)
    covers = [(R, {x for x in X if any(x % p == b for p, b in zip(primes, R))})
              for R in product(*map(range, primes))]
    E = {}
    for S in subsets(X):
        for R, H in covers:
            if S <= H:
                E[S] = R
                break
    initial = len(E)
    fixed = {}
    while True:
        candidates = [(count, i, a) for i in range(len(primes)) if i not in fixed
                      for a, count in Counter(R[i] for R in E.values()).items()]
        if not candidates or max(candidates)[0] <= bound*len(E):
            break
        count, i, a = max(candidates)
        fixed[i] = a
        E = {S: R for S, R in E.items() if R[i] == a}
        check(len(E) == count, "rama", n, i)
    check(len(E) >= initial*bound**len(fixed), "coste", n, bound)
    B = set()
    for x in X:
        if any(x % primes[i] == a for i, a in fixed.items()):
            continue
        hits = sum(x % p == R[i] for R in E.values() for i, p in enumerate(primes)
                   if i not in fixed)
        check(hits >= sum(x in S for S in E), "carga", n, x)
        if 8*hits < len(E):
            B.add(x)
    check(8*sum(len(S & B) for S in E) <= len(B)*len(E), "B", n)
    check(sum(F(1, 2)**len(S & B) for S in E) <= 2**n*F(3, 4)**len(B), "Laplace", n)
    return len(fixed), len(B)


def tilt(R, U, s, t):
    return (1+t)**len(R & U)/(1+t*s)**len(R)


def moments(X, rows, s, t):
    H = (1+t)/(1+t*s)
    K = 1+t*t*s*(1-s)/(1+t*s)**2
    table = [(s**len(U)*(1-s)**(len(X)-len(U)), U,
              {R: tilt(R, U, s, t) for R in rows}) for U in subsets(X)]
    for R in rows:
        check(sum(m*Z[R] for m, U, Z in table) == 1, "media", R)
        check(sum(m*Z[R]**2 for m, U, Z in table) == K**len(R), "segundo", R)
        for x in R:
            check(sum(m*Z[R]**2 for m, U, Z in table if x in U)
                  == s*H**2*K**(len(R)-1), "diagonal", R, x)
    for R, S in combinations(rows, 2):
        A = R & S
        check(len(A) <= 1, "interseccion", R, S)
        check(sum(m*Z[R]*Z[S] for m, U, Z in table if A <= U)
              == (s*H**2)**len(A), "cruzado", R, S)


def round_check(X, classes):
    s, t, cap, h = F(1, 4), F(4), F(5, 2), F(7, 10)
    total = 0
    worst = F(0)
    for U in subsets(X):
        P = {}
        for p, rows in classes.items():
            raw = [tilt(R, U, s, t)/p for R in rows]
            cut = [min(z, cap/p) for z in raw]
            P[p] = [z/max(1, sum(cut)) for z in cut]
            check(sum(P[p]) <= 1 and sum(raw)-sum(P[p]) <=
                  sum(z*z*p/cap for z in raw)+max(0, sum(raw)-1), "recorte", p, U)
        delta = max(map(max, P.values()))
        v, aux = {}, {}
        for x in U:
            D = sum(P[p][x % p] for p in P)
            for p in P:
                v[p, x] = P[p][x % p]*min(1, h/D)
            g = prod(1-v[p, x] for p in P)
            aux[x] = min(1, F(1, 2)/g)
            check(g*(1-aux[x]) <= max(0, h-D), "auxiliar", x, U)
        for A in subsets(U):
            total += 1
            joint = separate = F(1)
            for p, rows in classes.items():
                real = 1-sum(P[p])
                for i, R in enumerate(rows):
                    real += P[p][i]*prod(1-v[p, x]/P[p][i] for x in A & R)
                independent = prod(1-v[p, x] for x in A)
                error = sum(v[p, x]*v[p, y]*(1+(1/P[p][x % p] if (x-y) % p == 0 else 0))
                            for x, y in combinations(A, 2))
                check(abs(real-independent) <= error, "inclusion", p, U, A)
                joint *= real
                separate *= independent
            gap = abs(joint-separate)*prod(aux[x] for x in A)
            check(gap <= len(A)*(len(A)-1)*delta*(1+h)/2, "pares", U, A)
            worst = max(worst, gap)
    return total, worst


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    X = tuple(range(1, 8))
    count = sieve(X, args.self_test)
    branches = [conditioning(n, b) for n in range(6, 11)
                for b in (F(1, 4), F(1, 2), F(3, 4))]
    classes = {p: [frozenset(x for x in X if x % p == a) for a in range(p)]
               for p in (5, 7)}
    rows = [R for group in classes.values() for R in group]
    for s, t in product((F(1, 5), F(2, 3)), (F(3, 2), F(6))):
        moments(X, rows, s, t)
    cases, worst = round_check(X, classes)
    print("CONTROL_OK", "cribas", count, "ramas", branches, "consultas", cases,
          "discrepancia_maxima", worst, float(worst))


if __name__ == "__main__":
    main()
