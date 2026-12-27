"""C-14. Contabilidad finita de las posiciones y de los costes de los extremos."""
from itertools import product
from fractions import Fraction as F
from math import isqrt
import random
import sys


def require(test, *witness):
    if not test:
        print("VIOLATION:", *witness)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def count_test(inject):
    rng = random.Random(217)
    frequencies, gpairs, total = 0, 0, 0
    for n in list(range(12, 38)) + [43, 61, 64, 95, 116, 117, 143]:
        P = [p for p in range(2, n+1) if prime(p)]
        Fp = [p for p in P if 4*p > n]
        cap = sum(1 + (2*p <= n) for p in Fp)
        for y in range(2, min(6, n//4)):
            small = [p for p in P if y < p and 4*p <= n]
            S = {d for d in range(1, n+1) if all(d % p for p in P if p > y)}
            R = {d for d in S if d % 2} | set(Fp)
            for radius in range(n+1):
                N = sum(d <= radius for d in S)-sum(d <= radius//2 for d in S)
                require(N == len([d for d in S if d <= radius and d % 2]), "odd", n, y, radius)
            for b in range(n+1):
                A = {x for x in range(1, n+1) if abs(x-b) in R}
                require(not any((x-b) % p == 0 for x in A for p in small), "fixed", n,y,b)
                side = sum(d <= r for r in (b, n-b) for d in R)
                need = side - (0 if inject else 1)
                require(need <= len(A) <= side, "endpoint",n,y,b,len(A),need)
                require(len(A) == side - (b in R), "left",n,y,b)
                for p in Fp:
                    counts = [0]*p
                    for x in A:
                        counts[x % p] += 1
                    require(max(counts) <= 1+(2*p<=n), "capacity", n,y,b,p)
                    frequencies += p
                for pass_id in range(3):
                    used = set()
                    costs_l, costs_r, budget = [], [], 0
                    for p in Fp:
                        rows = [[] for _ in range(p)]
                        for x in A-used:
                            rows[x%p].append(x)
                        if pass_id == 0:
                            chosen = rows[b%p]
                        elif pass_id == 1:
                            chosen = rows[rng.randrange(p)]
                        else:
                            chosen = max(rows,key=len)
                        used.update(chosen)
                        if len(chosen) == 2:
                            i,j = sorted(x if 2*b<=n else n-x for x in chosen)
                            require(2*i < n < 2*j and j-i == 2*p, "pair",n,y,b,p,i,j)
                            costs_l.append(i)
                            costs_r.append(n-j)
                            budget += n-2*p
                    holes = len(A-used)
                    require(holes >= need-cap, "lost", n,y,b)
                    k = len(costs_l)
                    require(cap-len(A)+holes >= sum(2*p<=n for p in Fp)-k, "missing pairs",n,b)
                    require(sum(costs_l)+sum(costs_r)==budget, "price",n,b)
                    W = [x if 2*b<=n else n-x for x in A]
                    for c,V in [(costs_l,W),(costs_r,[n-x for x in W])]:
                        require(sum(c)>=sum(sorted(V)[:k]),"packing",n,b)
                        bound = sum(max(0,k-sum(v<=r for v in V)) for r in range(n))
                        require(bound==sum(sorted(V)[:k]),"layers",n,b)
                    total += 1
                    gpairs += k
    print("posiciones", total,"residuos",frequencies,"parejas",gpairs)


def weights():
    for i in range(301):
        d = F(i,1800)
        q = F(1,2)-2*d
        width = F(1,4)
        rhs = F(1,6)
        c1 = width*d-F(3,4)*d*d + (width-d)*(q-d)-(q*q-d*d)/4
        c2 = width*rhs-F(3,4)*rhs*rhs
        require(c2==F(1,48),"right",d)
        require(c1==F(1,16)-d/2+F(3,2)*d*d,"left",d)
        require(48*(c1+c2-F(1,16))==72*d*d-24*d+1,"polynomial",d)
        require((72*d*d-24*d+1 <= 0) == ((2-12*d)**2 <= 2),"root",d)
    # La densidad de lisos impares se obtiene restando las dos escalas.
    for a,h,log2 in product(range(-4,5),repeat=3):
        require((a-h)-F(1,2)*(a-(h-log2))==F(1,2)*(a-h-log2),"shift",a,h,log2)
    print("geometría",301,"restas",729)


if __name__ == "__main__":
    count_test("--self-test" in sys.argv)
    weights()
    print("CONTROL_OK")
