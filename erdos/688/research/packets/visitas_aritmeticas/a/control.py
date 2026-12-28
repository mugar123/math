"""B-380 A. Contraste finito de la inyección y las dos sumas de cuadrados."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

def check(ok, err):
    if not ok:
        print("VIOLATION", err)
        raise SystemExit(10)

def test(mutate):
    n = 19361
    P, T, S = (29,31,37,41,43), (67,71,73,79), (103,107,109,113)
    b = 1 + P[0]*S[0]
    primes = P+T+S
    check(all(all(p%i for i in range(2,isqrt(p)+1)) for p in primes), "primos")
    check(len(set(primes)) == len(primes) and P[0]**3 > n, "tres etiquetas")
    cls = {p: (1 if p in P[:3]+T[:2]+S[:2] else b) % p for p in primes}
    rows = {p: set(range(cls[p] or p,n+1,p)) for p in primes}
    degrees = {}
    for family in (P,T,S):
        dn = [0]*(n+1)
        for p in family:
            for x in rows[p]:
                dn[x] += 1
        check(sum(v*(v-1) for v in dn) == 2*sum(
            len(rows[p]&rows[q]) for p,q in combinations(family,2)), "parejas")
        check(sum(max(v-1,0)**2 for v in dn) <= sum(v*(v-1) for v in dn), "exceso")
        degrees[family] = dn
    E = {x for x in range(1,n+1) if min(v[x] for v in degrees.values()) >= 2}
    check({1,b} <= E, "centros")
    Q, R = max(P), max(S)
    shifts = (1,2,-1)
    events = sources = arrivals = 0
    for p in P:
        L = len(rows[p])
        check(2*R <= L < min(P)**2, "longitud")
        Z = rows[p] & E
        f = len(Z)
        for k in shifts:
            deviation = F(0)
            energy = F(0)
            for q in P:
                if p == q:
                    continue
                dd = {c: F(q*sum(x%q==c for x in Z)-f,L) for c in range(q)}
                energy += sum(F(L*L,q)*u*u for u in dd.values())
                seen, counts = set(), [0]*q
                for r in S:
                    pair = rows[p]&rows[r]
                    check(len(pair)-1 >= F(L,3*R), "peso")
                    for x in sorted(pair&rows[q]):
                        for y in sorted(pair if mutate else pair-{x}):
                            h = (y-x)//p
                            check(h not in seen, "diferencia repetida")
                            seen.add(h)
                            check(h%r==0 and (not h or h%q), "divisibilidad")
                            c = (cls[q]+k*(y-cls[q]))%q
                            counts[c] += 1
                            deviation += dd[c]**2/(len(pair)-1)
                            events += 1
                            sources += int(x in E)
                            arrivals += int(c in {z%q for z in Z})
                check(max(counts) <= F(3*L,q), "cupo por clase")
            check(energy <= (Q*Q+13*L)*f, "criba")
            check(deviation <= F(9*R,L*L)*energy, "transferencia")
    check(0 < arrivals < sources <= events, "caso no discriminante")
    print("CONTROL_OK",len(E),events,sources,arrivals)

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    test(parser.parse_args().self_test)
