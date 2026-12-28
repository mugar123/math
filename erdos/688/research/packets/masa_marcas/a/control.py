"""Controles finitos independientes de B-385 A. No certifican el límite."""
from fractions import Fraction as Q
from itertools import product
import sys


class Violation(Exception):
    pass


def check(ok, what):
    if not ok:
        raise Violation(what)


def lists_test(mutant):
    # Niveles en milésimas, con empates en los tres umbrales.
    pairs = ((50, 50), (80, 80), (25, 25), (100, 100),
             (50, 101), (51, 25), (51, 26), (49, 99), (120, 10), (110, 110))
    seen = set()
    for data in product(pairs, repeat=3):
        length = sum(h <= 50 for h, k in data)
        inner = sum(k <= 25 for h, k in data)
        outer = sum(k <= 100 for h, k in data)
        cost = Q()
        for h, k in data:
            mark = Q(int(h <= 50), max(1, length))
            proxy = Q(int(k <= 100), max(1, outer if mutant else inner))
            charge = mark if (inner > length or k > 100) else Q()
            seen.add((inner > length, k > 100, bool(charge)))
            check(mark <= proxy + charge, "A3, comparar las dos tallas")
            cost += charge
        check(cost <= sum(abs(h-k) >= 25 for h, k in data), "A3, coste")
    check(len(seen) >= 6, "ramas insuficientes")
    return len(pairs)**3


def finite_test():
    n = 5**6
    P, T = (2, 3, 5, 7, 11), (13, 17, 19, 23, 29)
    a, b = [sum(Q(1, p) for p in primes) for primes in (P, T)]
    rows = range(1, n+1)
    d = [sum(x % p == 0 for p in P) for x in rows]
    minim = {q: min(range(q), key=lambda z: sum(bool(d[i-1])
                  for i in rows if i % q == z)) for q in T}
    count = 0
    for choice in (minim, dict.fromkeys(T, 1)):
        t = [sum(x % q == choice[q] for q in T) for x in rows]
        f = lambda v: v if v <= 3 else 0
        diff = [Q(u-f(u))/a - Q(v-f(v))/b for u, v in zip(d,t)]
        norm = sum(r*r for r in diff)/n
        self_h = self_k = Q()
        h, k = {}, {}
        for q in T:
            for z in range(q):
                idx = range((z-1) % q, n, q)
                h[q,z] = Q(q * sum(f(d[i]) for i in idx), n)/a
                k[q,z] = Q(q * sum(f(t[i]-(z == choice[q]))
                                    for i in idx), n)/b
            self_h += h[q,choice[q]]/q
            self_k += k[q,choice[q]]/q
        check(self_h <= 3*Q(sum(v for u,v in zip(d,t) if u), n)/a,
              "A1, propia de P")
        check(self_k <= 4*Q(sum(max(v-1, 0) for v in t), n)/b,
              "A1, propia de T")
        for sign in (-1, 1):
            delta = Q(1,40)
            selected = {(q,z) for q,z in h if z != choice[q] and
                        sign*(h[q,z]-k[q,z]) >= delta}
            if not selected:
                continue
            count += 1
            y = [sum((q,x%q) in selected for q in T) for x in rows]
            beta = sum(Q(1,q) for q,z in selected)
            loss = sum(Q(1,q*q) for q,z in selected)/b
            crt = (len(P)/a + len(T)/b)*len(selected)/n
            moments = Q(sum(v*v for v in y),n)
            check(max(0, delta*beta-loss-crt)**2 <= norm*moments,
                  "A1, Cauchy con error de redondeo")
            check(moments <= beta + beta**2 + Q(len(selected)**2,n),
                  "A1, segundo momento")
        g = [max(u-1,0) for u in d]
        uy = [v if u else 0 for u,v in zip(d,t)]
        lhs = sum((b*u-a*v)**2 for u,v in zip(g,uy))
        bound = (b*b*sum(u*u for u in g) +
                 a*a*(sum(v*(v-1) for v in t)+sum(uy)) -
                 2*a*b*(sum(u*v for u,v in zip(d,t))-sum(uy)))
        check(lhs <= bound, "A4, sincronía del subgrado")
    check(count > 0, "ninguna familia discrepante")
    check(2*Q(95,100)**2-1 == Q(805,1000), "A6, coeficiente")
    return count


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    try:
        cases = lists_test(bool(sys.argv[1:]))
        contacts = finite_test()
        check(not sys.argv[1:], "mutación no detectada")
    except Violation as exc:
        print("VIOLATION", exc)
        return 10
    print("CONTROL_OK", cases, "listas,", contacts, "familias discrepantes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
