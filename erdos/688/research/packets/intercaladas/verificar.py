"""Controles exactos y deterministas para B-105."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def exponents():
    p, t, w = F(369, 1000), F(48, 1000), F(9475, 10000)
    k = 1 - 2*p
    energy = (7*k - 4*t + max(0, 3*k - 2*p))/3
    sieve = 2*p + max(4*p, 1+p) - 1
    gain = 1+k-(2*p+energy+sieve)/2
    check(gain == F(13, 3000) and 1-t-w > gain, gain, w)
    check(gain - F(6, 2000) > F(1, 1000), "seleccion")
    u = 1-F(9465, 10000)
    check(k > 2*F(6, 100) and p-u > k and 2*(p-u)+k == 1-2*u,
          "modelo")
    print("ahorro", gain, float(gain), "margen grados bajos", float(1-t-w))


def energy_test(m, K, weights):
    check(all(gcd(t,m) == 1 for t in range(1,K+1)), "multiplicadores")
    residues = Counter()
    masses = Counter()
    for b, a in weights.items():
        check(gcd(b, m) == 1, "unidad", b, m)
        masses[b % m] += a
        for t in range(1, K+1):
            residues[t*b % m] += a
    E = sum(v*v for v in residues.values())
    triples = Counter(i*j*l % m for i,j,l in product(range(1, K+1), repeat=3))
    exact = sum(v*v for v in triples.values())
    prodcounts = Counter(i*j*l for i,j,l in product(range(1, K+1), repeat=3))
    check(exact*m <= K**3*(m+K**3)*max(prodcounts.values()), "productos")
    check(E**3 <= sum(v*v for v in masses.values())**2 * sum(masses.values())**2 * exact,
          "energia", m, K, E)
    return residues


def balance(n, primes, blocks):
    W = sum(max(0,len(s)-1) for s in blocks)
    for r in (2,3):
        for step in (1,r):
            group = {p:(i//step)%r for i,p in enumerate(primes)}
            mass = [sum(F(1,p) for p in primes if group[p]==j) for j in range(r)]
            weights = [x/sum(mass) for x in mass]
            error = sum((sum(group[p]==j for p in s)-w*len(s))**2
                        for s in blocks if len(s)>=2 for j,w in enumerate(weights))
            check(error <= 4*W+2*len(primes)*(len(primes)-1), "equilibrio", n, r, step)


def rows(n, primes, a):
    return [tuple(p for p in primes if (x-a[p]) % p == 0) for x in range(n+1)]


def maximal(f, m):
    # Extremos de la suma parcial entre aciertos sucesivos de cada clase.
    n = len(f)-1
    pref = [0]
    for v in f[1:]:
        pref.append(pref[-1]+v)
    ans = []
    for c in range(m):
        low = high = s = 0
        for x in range(c or m, n+1, m):
            low = min(low, s-pref[x-1])
            s += m*f[x]
            high = max(high, s-pref[x])
        ans.append(high-min(low, s-pref[n]))
    return ans


def real(n, primes, a, P, mutation):
    K = n//P**2
    S = rows(n, primes, a)
    balance(n, primes, S[1:])
    f = [max(0, len(s)-1) for s in S]
    f[0] = 0
    pairs = list(combinations(primes, 2))
    X = {b: [x for x in range(1,n+1) if set(b) <= set(S[x])] for b in pairs}
    total = sum(f)
    count = valid = budget = 0
    for b in pairs:
        m = b[0]*b[1]
        M = maximal(f, m)
        budget += sum(v*v for v in M)
        weights, seen = {}, Counter()
        for x in X[b]:
            for e in combinations(sorted(set(S[x])-set(b)), 2):
                j = e[0]*e[1]
                check(j not in weights, "raiz repetida", x, b, e)
                weight = F(2, (len(S[x])-2)*(len(S[x])-3))
                weights[j] = weight
                for y in X[e]:
                    if y == x:
                        continue
                    h = y-x
                    seen[h % m] += weight
                    check(set(S[x]) & set(S[y]) == set(e), "etiquetas", x,y)
                    actual = 0
                    for z in X[b]:
                        if z == x:
                            continue
                        count += 1
                        v = z+h
                        if 1 <= v <= n:
                            valid += 1
                            check(not (set(S[v]) & (set(e)|set(b))), "perdida", x,y,z,v)
                            if mutation:
                                check(set(e) <= set(S[v]), "persistencia falsa", x,y,z,v,e,b)
                            actual += f[v]
                    target = sum(f[max(1,1+h):min(n,n+h)+1])
                    check(abs(m*actual-target) <= 2*M[y % m]+f[y], "intervalo", m,h)
                    l = len(X[b])-1
                    check(abs(F(actual,l)-F(target,n)) <= F(2*M[y % m]+f[y],m*l)+F(2*total,n*l),
                          "normalizacion", m,h)
        R = energy_test(m, K, weights)
        check(all(value <= R[c]+R[-c % m] for c,value in seen.items()), "dominacion")
    d = 1+(n-1).bit_length()
    check(budget <= 8*d*d*P**2*(16*P**4+13*n+2*P*(4*P**2+13*n))*sum(v*v for v in f),
          "criba")
    return count,valid


def model():
    Q, k, B, P = 5, 4, 2, 128
    primes = [p for p in range(P+1, 2*P) if all(p%d for d in range(2,isqrt(p)+1))][:Q*k]
    n = 8*P*P
    blocks = {}
    for i,(a,b,c) in enumerate(product(range(B),range(Q),range(Q))):
        blocks[100*(1+i)] = tuple(primes[Q*j+(a*j*j+b*j+c)%Q] for j in range(k))
    big = set(blocks)
    triples = [t for s in blocks.values() for t in combinations(s,3)]
    check(len(set(triples)) == len(triples), "triple")
    ptr = max(big)+1
    for p,q in combinations(primes,2):
        hit = sum(p in blocks[x] and q in blocks[x] for x in big)
        check(hit == B*(primes.index(p)//Q != primes.index(q)//Q), "interpolacion")
        for _ in range(n//(p*q)-hit):
            blocks[ptr] = (p,q)
            ptr += 1
    for p in primes:
        for _ in range(n//p-sum(p in s for s in blocks.values())):
            blocks[ptr] = (p,)
            ptr += 1
    check(ptr <= n+1, "espacio")
    C = Counter(t for s in blocks.values() for t in combinations(s,2))
    D = Counter(p for s in blocks.values() for p in s)
    check(all(C[p,q] == n//(p*q) for p,q in combinations(primes,2)), "pares")
    check(all(D[p] == n//p for p in primes), "marginales")
    balance(n, primes, list(blocks.values()))
    paths = hits = 0
    for x in sorted(big):
        for e in combinations(blocks[x],2):
            b = set(blocks[x])-set(e)
            y, = [v for v in big if v != x and set(e) <= set(blocks[v])]
            z, = [v for v in big if v != x and b <= set(blocks[v])]
            paths += 1
            hits += (y+z-x in big)
    check(hits*n > len(big)*paths, "contraste", hits, paths)
    print("modelo", hits, paths, F(hits,paths), "densidad", F(len(big),n))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    primes = (11,13,17,19)
    paths = valid = cases = 0
    for n in (801,905,999):
        for j in range(5):
            a = {p: n//2 + (j if p == 19 else 0) for p in primes}
            c,v = real(n, primes, a, 10, args.self_test)
            cases += 1
            paths += c
            valid += v
    for n in (4321, 5678):
        ps = (23,29,31,37,41,43)
        for j in range(3):
            a = {p: n//2 + (j if p >= 41 else 0) for p in ps}
            c,v = real(n, ps, a, 22, args.self_test)
            cases += 1
            paths += c
            valid += v
    for m in (11*13,13*17,17*19):
        for K in (2,5,8,10):
            energy_test(m,K,{i:1+i%7 for i in range(1,3*m,4) if gcd(i,m)==1})
    exponents()
    model()
    check(valid > 0, "sin paseos")
    print("CONTROL_OK", cases, paths, valid)


if __name__ == "__main__":
    main()
