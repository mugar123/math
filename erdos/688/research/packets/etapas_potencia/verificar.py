"""B-203. Comprobaciones racionales de la reducción por pesos y de las propuestas."""
from fractions import Fraction as R
from itertools import product, permutations
from math import comb, prod
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def cheb(t, y):
    a, b = 1, y
    for _ in range(t):
        a, b = b, 2*y*b-a
    return a


def moments():
    tests = 0
    for t, K in ((4, 8), (9, 6), (19, 3)):
        def G(x):
            return cheb(t, 1+R(2*(1-x), 8*K-1))/cheb(t, 1+R(2, 8*K-1))
        scale = 1/cheb(t, 1+R(2, 8*K-1))
        for d in range(0, 12*K+1):
            check(abs(G(d)-int(d == 0)) <= scale*(1+R(d, K)**t), "Chebyshev", t, d)
        for g in (G, lambda x: R(x**t)):
            # Diferencias finitas. Los coeficientes multiplican binomiales.
            row = [g(i) for i in range(t+1)]
            coefs = []
            while row:
                coefs.append(row[0])
                row = [v-u for (u, v) in zip(row, row[1:])]
            for theta in (R(1, 4), R(2, 7), R(3, 5)):
                pieces = [v*theta**(-i) for i, v in enumerate(coefs)]
                tab = [sum(v*comb(j, i) for i, v in enumerate(pieces))
                       for j in range(33)]
                for d in range(33):
                    mean = sum(tab[j]*comb(d, j)*theta**j*(1-theta)**(d-j)
                               for j in range(d+1))
                    check(mean == g(d), "exclusión y momentos", t, theta, d)
                    tests += 1
    return tests


def stage(k, wrong=False):
    # Menú unitario por primo, todos los aciertos comunes en x=1.
    # θ=1 da la tabla exacta. Cada par es ordenado.
    P = (2, 3, 5, 7, 11, 13, 17, 19)
    n = 43 if k == 1 else 389
    r = K = 4
    s = sum(R(1, p) for p in P)
    X = range(n)
    d = [sum(x % p == 0 for p in P) for x in X]
    rows = list(permutations(P, k))
    q = {i: prod(i) for i in rows}
    idx = {i: list(range(0, n, q[i])) for i in rows}
    F = [R(1)]*n

    def Z(f):
        return sum(f[x]*d[x]**r for x in X)/n

    def M(i, f):
        return q[i]*sum(f[x]*(d[x]-k)**r for x in idx[i])/n

    # Detecta la mutación que olvida retirar los primos consultados.
    for i in rows:
        lhs = sum(F[x]*(d[x]-(0 if wrong else k))**r for x in idx[i])/n
        check(lhs == M(i, F)/q[i], "grado sin retirar", k, i)
    T = K**r
    while T < n**r:
        T *= 2
    iters = 0
    while T >= K**r:
        initial = F
        active = [i for i in rows if M(i, F) >= T]
        while active:
            mass = sum(R(1, q[i]) for i in active)
            C = [sum(x % q[i] == 0 for i in active) for x in X]

            def trial(j):
                g = [F[x]*(1-R(j, 4*n))**C[x] for x in X]
                passed = sum(R(1, q[i]) for i in active if M(i, g)*4 >= T)
                return g, passed
            lo, hi = 0, 4*n
            while hi-lo > 1:
                mid = (lo+hi)//2
                if 2*trial(mid)[1] > mass:
                    lo = mid
                else:
                    hi = mid
            G, passed = trial(hi)
            old, before = trial(lo)
            step = R(hi, 4*n)
            check(lo >= 1 and 2*passed <= mass < 2*before, "cruce")
            charge = R(lo, 4*n)*sum(old[x]*C[x]*d[x]**r for x in X)/n
            check(Z(F)-Z(G) >= charge >= step*mass*T/32, "cargo", T)
            check((sum(F)-sum(G))/n <= 2*step*mass, "peso")
            active = [i for i in active if M(i, G) >= T]
            check(sum(R(1, q[i]) for i in active) <= mass/2, "mitad")
            F = G
            iters += 1
        check(max(M(i, F) for i in rows) <= 2*T, "tope")
        check((sum(initial)-sum(F))/n <= 64*Z(initial)/T, "telescopado")
        const = 10*s if k == 1 else 2*s+66*s*s
        check(Z(F)**r <= const**r*T**(r-k), "momento", k, T)
        T //= 2
    check(iters > 0 and F[0] < F[1], "etapa activa", k)
    return iters


def changes():
    # Promedio sobre TODAS las semillas afines. Ensayo de (11)
    # incluso cuando la selección de tres etiquetas no es independiente.
    tags, l, a = range(5), 7, 3
    alpha = R(a, l)
    seeds = [tuple((u*p+v) % l < a for p in tags)
             for u, v in product(range(l), repeat=2)]
    for p, q in permutations(tags, 2):
        check(sum(m[p]*m[q] for m in seeds) == a*a, "pareja", p, q)
    check(R(sum(all(m) for m in seeds), l*l) != alpha**5, "producto accidental")
    cases = 0
    for state in product(range(4), repeat=len(tags)):
        D = [z // 2 for z in state]
        B = [z % 2 for z in state]
        d, b = sum(D), sum(B)
        loss = int(d > 0)-R(sum(any(B[i] if m[i] else D[i] for i in tags)
                                 for m in seeds), l*l)
        diff = sum((D[i]-B[i])*(d == D[i]) for i in tags)
        check(loss <= alpha*diff+alpha**2*(d*d+b*b)/2, "sustitución", state)
        cases += 1
    return cases


def threshold():
    def bounds(a, b):
        x = R(a-b, a+b)
        val = 2*sum(x**j/j for j in range(1, 56, 2))
        return val, val+2*x**57/(57*(1-x*x))
    lo, hi = bounds(25, 9)
    u, v = bounds(4, 3)
    check(R(2193892960, 10**11) < lo-1+u/1000 < hi-1+v/1000
          < R(2193892961, 10**11) < R(21939, 10**6), "umbral")


def main():
    if "--self-test" in sys.argv:
        stage(2, wrong=True)
        raise SystemExit(11)
    threshold()
    print("CONTROL_OK", moments(), stage(1), stage(2), changes())


if __name__ == "__main__":
    main()
