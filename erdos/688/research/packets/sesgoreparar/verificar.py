"""B-137. Controles exactos de reparto, correlaciones y reparación."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def capacity(a, k):
    return (1-a)**k * (1+k*a)


def split(a, s, lam, extra=0):
    k = int(1/s)
    f = capacity(a, k)
    first = capacity(a, int(1/min(s, 1-s)))
    tail = capacity(a, max(4, int(1/min(s, 1-s))))
    second = capacity(a, int(1/min(s, F(1, 2)-s))) if s < F(1, 2) else 0
    demand = first - lam * tail + (lam+extra)*second
    check(0 <= demand <= f, "presupuesto", a, s, lam, demand, f)


def layers(plant):
    split(F(1, 2), F(2, 9), F(1), int(plant))
    cases = 0
    for i in range(1, 20):
        a = F(i, 20)
        t = 1-a
        g, j, h = t*t, t**4/2, t**4*(1+2*a)
        check(0 < j < h < g, "orden", i)
        for k in range(2, 31):
            f = capacity(a, k)
            check(f / (k*(k+1)) == t**k/k-t**(k+1)/(k+1), "serie", i, k)
        low = sum((capacity(a,k)-capacity(a,k+1))*(1-F(2,k+1)) for k in (2,3))
        check(low == g-h and h == j+capacity(a,4)/2, "capas", i)
        for den in (29, 61, 127):
            for num in range(2, den-1):
                for lam in (0, F(2,5), 1):
                    split(a, F(num, den), lam)
                    cases += 1
        for m in range(2, 13):
            for r in range(1,m):
                if gcd(r,m) != 1:
                    continue
                ds = [next(d for d in range(1,m+1) if d*r % m == v)
                      for v in range(m)]
                check(sorted(ds) == list(range(1,m+1)), "residuos", m, r)
                check(all(t**(2*d)/d >= t**(2*m)/m for d in ds), "masa", i,m,r)
        for v in [g*F(l,40) for l in range(51)]+[g-h,g]:
            optimum = min(g, v+j, v+(g-v)*j/h)
            lam = max(0,min(1,(g-v)/h))
            for x in [lam]+[F(k,40) for k in range(41)]:
                val = min(v,g-h*x)+j*x
                check(val <= optimum and (x != lam or val == optimum), "máximo", i,v,x)
    print("repartos", cases, "ganancia mínima c para a_rel=1/2", float(F(1,16)))


def corr(x, y, z):
    return sum(x[i]*y[i+z] for i in range(len(x)) if 0 <= i+z < len(y))


def energy(x):
    return sum(corr(x,x,z)**2 for z in range(1-len(x),len(x)))


def correlations():
    count = 0
    for n in range(3,10):
        for h in product((0,1), repeat=n):
            for d in (1,2,3):
                b = [v if i%2 == 0 else 0 for i,v in enumerate(h)]
                j = d%2
                size = len(h[j::2])
                g = [(size*v-sum(h[j::2])) if i%2 == j else 0 for i,v in enumerate(h)]
                ps = [p for p in (2,3,5,7) if d*p < n]
                err = sum(v*abs(sum(g[i+d*p] for p in ps if i+d*p<n))
                          for i,v in enumerate(b))
                check(err**4 <= len(ps)**2*energy(b)*energy(g), "extremo", n,h,d)
                count += 1
    print("correlaciones", count)


def repairs():
    cases = pairs = 0
    for n in range(11, 17):
        primes = [p for p in (5,7,11,13) if p <= n]
        rows = {p:[{x for x in range(1,n+1) if x%p==r} for r in range(p)]
                for p in primes+[3]}
        universe = set(range(1,n+1))
        for old in product(*(rows[p] for p in primes)):
            left = universe.copy()
            owners = {}
            for p,row in zip(primes,old):
                owners[p] = row & left
                left -= row
            for new in rows[3]:
                holes = left-new
                free = {p for p in primes if not owners[p]-new}
                eligible = {p for p in primes if len(owners[p]-new)<=1}
                changed = {}
                used = set()
                for x,y in combinations(sorted(holes),2):
                    for p in eligible-changed.keys():
                        if y-x in (p,2*p) and used.isdisjoint((x,y)):
                            pairs += int(y-x==2*p)
                            used.update((x,y))
                            changed[p] = rows[p][x%p]
                            break
                singles = free-changed.keys()
                remain = universe-new
                for p,row in zip(primes,old):
                    if p not in singles:
                        remain -= changed.get(p,row)
                for p in sorted(singles):
                    if remain:
                        remain -= rows[p][min(remain)%p]
                check(len(remain)<=max(0,len(holes)-len(free)-len(changed)),
                      "reparación", n,old,new)
                cases += 1
    check(pairs>0,"sin salto doble")
    print("reparaciones", cases, "saltos dobles", pairs)


def main():
    layers("--self-test" in sys.argv)
    correlations()
    repairs()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
