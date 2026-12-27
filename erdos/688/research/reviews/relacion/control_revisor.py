"""Control independiente del revisor (no forma parte del paquete)."""
import random, sys
from itertools import combinations
from math import isqrt
from mpmath import mp, log, sqrt, exp, quad, mpf
mp.dps = 40
r = log(mpf(25)/9) - 1 + mpf(1)/50000
print("r", r, "corte critico", mpf(9)/25*exp(sqrt(3*r)))
for b, eta in [(.49,0),(.49,.05),(.48,.03),(.47,.01),(.465,.0002),(.465,.0009),(.4646,0)]:
    s = log(mpf(b)/mpf("0.36")) - eta
    print("tabla", b, eta, (s*s-3*r)/4)
L = sum(log(mpf(i+1)/i)*log(mpf(min(980,1739-i))/720) for i in range(720,980))
exact = quad(lambda u: log(min(mpf("0.49"), mpf("0.87")-u)/mpf("0.36"))/u, [0.36, 0.38, 0.49])
print("L", L, "region exacta", exact, "c", (L-2*log(mpf(49)/36)/5000-3*r)/4)
print("log^2(49/36)", log(mpf(49)/36)**2, "7(log(25/9)-1)", 7*(log(mpf(25)/9)-1))

def primes_upto(m):
    s = bytearray([1])*(m+1); s[0]=s[1]=0
    for i in range(2, isqrt(m)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(m+1) if s[i]]

def trial(n, seed, bexp=0.49, prodexp=None):
    rnd = random.Random(seed)
    P = [p for p in primes_upto(n) if p**25 > n**9]
    band = [p for p in P if p <= n**bexp]
    res = {p: rnd.randrange(p) for p in P}
    H = {}
    for p in P:
        for x in range(res[p] or p, n+1, p):
            H.setdefault(x, []).append(p)
    holes = n - len(H); R = sum(len(h)-1 for h in H.values())
    bs = set(band); M = 0; edges = {}
    for x, h in H.items():
        hb = sorted(q for q in h if q in bs)
        rows = [e for e in combinations(hb, 2) if prodexp is None or e[0]*e[1] <= n**prodexp]
        M += 2*len(rows)
        left = set(rows)
        for u, v in combinations(rows, 2):
            if u in left and v in left and not set(u) & set(v):
                left -= {u, v}
                key = frozenset((u, v))
                assert key not in edges, "arista repetida"
                edges[key] = x
        assert 2*len(left) <= 3*max(0, len(h)-1)
    m = len(edges)
    assert 4*m >= M - 3*R, (m, M, R)
    nb = {}
    for key, x in edges.items():
        u, v = tuple(key)
        for a, c in ((u, v), (v, u)):
            nb.setdefault(a, []).append((x, c))
    for a, L_ in nb.items():
        cols = [x for x, _ in L_]; assert len(set(cols)) == len(cols)
        labs = [set(a)] + [set(c) for _, c in L_]
        tot = sum(map(len, labs)); assert len(set().union(*labs)) == tot, "vecindad"
    return holes, m, M, R

for n, seeds in [(20000, range(20)), (200000, range(3))]:
    for sd in seeds:
        out = trial(n, sd)
        out2 = trial(n, sd, prodexp=0.87)
    print("simulacion", n, "ultima", out, out2)
print("CONTROL_REVISOR_OK")
