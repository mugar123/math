"""Control independiente del revisor (R105). Aritmética exacta, clases aleatorias con semilla fija."""
import random, sys
import numpy as np
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd, log2, ceil, pi

def primes_in(a, b):
    return [p for p in range(a+1, b+1) if p > 1 and all(p % d for d in range(2, int(p**.5)+1))]

def run(n, P, seed, mutate=False):
    rnd = random.Random(seed)
    S = primes_in(P, 2*P)
    assert P**3 > n
    x0 = rnd.randrange(n//4, 3*n//4)
    keep = set(rnd.sample(S, max(4, len(S)-rnd.randrange(0, 3))))
    a = {p: (x0 if p in keep else x0 + rnd.randrange(1, p)) % p for p in S}
    Sx = [frozenset(p for p in S if (x - a[p]) % p == 0) for x in range(n+1)]
    X = {e: [x for x in range(1, n+1) if set(e) <= Sx[x]] for e in combinations(S, 2)}
    f = [0] + [max(0, len(Sx[x])-1) for x in range(1, n+1)]   # f = G
    F2 = Fr(sum(v*v for v in f), n)
    # M_m(c) por fuerza bruta (máximo sobre intervalos), escalar
    pref = [0]
    for v in f[1:]: pref.append(pref[-1]+v)
    def Mtab(m):
        out = []
        fa = np.array(f, dtype=np.int64); idx = np.arange(n+1)
        for c in range(m):
            Wk = np.cumsum(np.where((idx % m == c) & (idx >= 1), m*fa, 0) - fa)
            Wk = np.concatenate(([0], Wk[1:]))
            out.append(int(Wk.max() - Wk.min()))   # máximo exacto sobre intervalos
        return out
    viol = 0; checked = 0; budget = 0
    for b in combinations(S, 2):
        m = b[0]*b[1]; M = Mtab(m); budget += sum(v*v for v in M)
        Xb = X[b]; l = len(Xb)-1
        assert abs(l - Fr(n, m)) <= 2
        for x in Xb:
            for e in combinations(sorted(Sx[x]-set(b)), 2):
                for y in X[e]:
                    if y == x: continue
                    assert Sx[x] & Sx[y] == set(e)       # retorno exacto
                    h = y-x
                    tot = Fr(0)
                    for z in Xb:
                        if z == x: continue
                        v = z+h
                        if 1 <= v <= n:
                            assert not (Sx[v] & (set(e)|set(b)))  # pérdida de las cuatro
                            if mutate: assert set(e) <= Sx[v], "mutación detectada"
                            tot += f[v]
                    J = sum(f[i] for i in range(max(1, 1+h), min(n, n+h)+1))
                    lhs = abs(tot/l - Fr(J, n))
                    rhs = Fr(2*M[y % m] + f[y], m*l) + Fr(2*sum(f[1:]), n*l)
                    checked += 1
                    if lhs > rhs: viol += 1
    d = 1 + ceil(log2(n))
    sieve_ok = budget <= 8*d*d*P**2*(16*P**4+13*n+2*P*(4*P**2+13*n))*sum(v*v for v in f)
    return checked, viol, sieve_ok

def energy(m, K, rnd):
    units = [g for g in range(1, m) if gcd(g, m) == 1]
    a = {g: Fr(rnd.randrange(0, 5)) for g in units if rnd.random() < 0.3}
    R = {}
    for g, w in a.items():
        for t in range(1, K+1):
            R[t*g % m] = R.get(t*g % m, 0) + w
    U3 = {}
    for i in range(1, K+1):
        for j in range(1, K+1):
            for k in range(1, K+1):
                U3[i*j*k % m] = U3.get(i*j*k % m, 0) + 1
    lhs = sum(v*v for v in R.values())**3
    rhs = sum(w*w for w in a.values())**2 * sum(a.values())**2 * sum(v*v for v in U3.values())
    return lhs <= rhs

if __name__ == "__main__":
    mutate = "--self-test" in sys.argv
    tot = 0
    cases = [(n, 10, s) for n in (700, 850, 999) for s in range(4)] + [(n, 22, s) for n in (3000, 6000, 10000) for s in range(3)]
    for (n, P, s) in cases:
        c, v, ok = run(n, P, s, mutate)
        print(n, P, s, "ramas", c, "violaciones", v, "criba", ok)
        assert v == 0 and ok
        tot += c
    rnd = random.Random(7)
    for m in (11*13, 13*17, 17*19, 19*23):
        for K in (3, 6, 9):
            assert energy(m, K, rnd), (m, K)
    print("REVISOR_OK", tot)
