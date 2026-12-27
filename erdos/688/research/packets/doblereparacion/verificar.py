"""B-122. Pruebas deterministas finitas. Sin dependencias externas."""
import sys
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from collections import Counter


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(n):
    return [p for p in range(2, n + 1) if all(p % i for i in range(2, p))]


def row(n, p, a):
    return {i for i in range(1, n+1) if i % p == a}


def repair(n, rows, new, extra=0):
    left = set(range(1, n+1))
    owners = {}
    for p, r in rows.items():
        owners[p] = left & r
        left -= r
    holes = left - new
    free = {p for p in rows if not owners[p] - new}
    eligible = {p for p in rows if len(owners[p] - new) <= 1}
    chosen = {}
    used = set()
    for x, y in combinations(sorted(holes), 2):
        p = y-x
        if p in eligible and p not in chosen and not used.intersection((x,y)):
            chosen[p] = row(n, p, x % p)
            used.update((x,y))
    singles = free - chosen.keys()
    covered = new.copy()
    for p in rows.keys() - singles:
        covered.update(chosen.get(p, rows[p]))
    for p in sorted(singles):
        x = next((i for i in range(1,n+1) if i not in covered), 1)
        covered.update(row(n, p, x % p))
    bound = max(0, len(holes)-len(free)-len(chosen)-extra)
    check(n-len(covered) <= bound, 'reparacion', n, rows, new, n-len(covered), bound)
    return (len(chosen), len(chosen.keys()-free), len(free), len(holes))


def cases(plant):
    totals = Counter()
    for n in range(7, 17):
        ps = primes(n)[2:]
        for residues in product(*map(range,ps)):
            rows = {p: row(n,p,a) for p,a in zip(ps,residues)}
            for j in range(3):
                new = row(n,3,j)
                m, one, free, h = repair(n, rows, new, int(plant))
                totals.update(cases=1, pairs=m, moved_one=one, free=free, left=h)
    check(totals['moved_one'] > 0, 'sin casos de coste uno')
    print(dict(totals))


def constants():
    smallest = F(1)
    for i in range(1,20):
        a = F(i,20)
        t = 1-a
        m = 180
        log = sum(t**k/k for k in range(1,m+1))
        err = t**(m+1)/((m+1)*a)
        r = sum(t**(k+1)/(k*(k+1)) for k in range(1,m+1))
        g = 2*sum((t**(k+1)+(k+1)*a*t**k)/(k*(k+1)) for k in range(2,m+1))
        check(t-a*(log+err) <= r + t**(m+2)/a and r <= t-a*log, 'R', a)
        # G - R = a (log(1/a) - t).
        lower = a*(log-t)
        upper = lower + a*err
        check(lower - 2*t**(m+1)/a <= g-r <= upper + t**(m+2)/a, 'G', a)
        check(g > t-a*log, 'truncacion', a)
        smallest = min(smallest, g-(t-a*log))
        for k in range(2,10):
            weights = [t**(j+1)+(j+1)*a*t**j for j in range(2,k+2)]
            area = sum((1-F(2,j))*(weights[j-3]-weights[j-2]) for j in range(3,k+2))
            check(area == 2*sum(weights[j-2]/(j*(j+1)) for j in range(2,k+1))
                  - (1-F(2,k+1))*weights[-1], 'capas', a, k)
    print("minimum finite margin", float(smallest))


def energy():
    for n in range(2,10):
        for bits in product((0,1), repeat=n):
            f = [n*x-sum(bits) for x in bits]
            ps = primes(n-1)
            g = [int(x in ps) for x in range(n)]
            def corr(u,v):
                return [sum(u[i]*v[i+d] for i in range(n) if 0<=i+d<n)
                        for d in range(1-n,n)]
            def norm(v):
                return sum(x*x for x in v)
            check(norm(corr(f,g))**2 <= norm(corr(f,f))*norm(corr(g,g)),
                  'energia', bits)
            check(norm(corr(g,g)) <= sum(g)**3, 'soporte', n)


def round_test():
    # Todas las subfamilias no vacías del cuadrado latino de orden dos.
    universe = [frozenset((i,2+j,4+(i^j))) for i,j in product(range(2),repeat=2)]
    tau = F(1,5)
    s = 1-tau
    for mask in range(1,16):
        edges = [e for i,e in enumerate(universe) if mask >> i & 1]
        w = F(1,2)
        q = tau*w
        loads = [sum(w for e in edges if v in e) for v in range(6)]
        pad = [s/(1-q)**int(d/w) for d in loads]
        check(all(0 <= z <= 1 for z in pad), 'relleno', mask)
        isolated = F(0)
        for bits in product(range(2),repeat=len(edges)):
            marks = [e for e,b in zip(edges,bits) if b]
            isolated += q**sum(bits)*(1-q)**(len(bits)-sum(bits))*sum(
                all(e==f or e.isdisjoint(f) for f in marks) for e in marks)
        check(isolated >= tau*(1-3*tau)*w*len(edges), 'aisladas', mask)
        for k in range(1,7):
            for subset in combinations(range(6),k):
                r = sum(not e.isdisjoint(subset) for e in edges)
                exact = (1-q)**r * prod(pad[v] for v in subset)
                check(s**k <= exact <= s**k/(1-q)**(k*(k-1)//2),
                      'supervivencia', mask, subset)


def main():
    if sys.argv[1:] not in ([], ['--self-test']):
        raise SystemExit(2)
    cases(bool(sys.argv[1:]))
    constants()
    energy()
    round_test()
    print('CONTROL_OK')


if __name__ == '__main__':
    main()
