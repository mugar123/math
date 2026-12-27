"""Comprobaciones finitas de C-25. Todas las decisiones son exactas."""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import isqrt
from itertools import product


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def levels(A, plant):
    first = A < F(5, 3) or plant
    c, cap = (F(1, 2), F(2, 5)) if first else (F(9, 20), F(5, 12))
    limit = 1 - (1-c)*A
    s = limit*F(49, 100)
    H = (2*s + limit)/2
    eta = min((cap - (1-1/A))/2, (limit-H)/6)
    check(eta > 0, "rama sin holgura", A, c, eta)
    check(2*s < H < limit and A/2 + H < 1, "nivel", A, s, H)
    B = A
    count = 0
    margin = 1
    while B > 1:
        delta = 1 - 1/B + eta
        theta = c - delta - eta
        allowed = F(1, 2) if delta < F(2, 5) else F(9, 20)
        check(0 < delta < F(5, 12) and 0 < theta < allowed-delta,
              "Timofeev", A, B, delta, theta)
        margin = min(margin, 1-B*(1-delta), (B-eta)*theta-H)
        check(margin > 0, "caja", A, B, margin)
        B -= eta
        count += 1
    print("A", A, "sup", limit/2, float(limit/2), "cajas", count,
          "margen minimo", float(margin))


def branches(h, v, upper, used, root):
    check(used+h == root and h >= 0 and (upper or h >= v), "rama", h, v, used)
    if upper and h <= 2*v:
        check(used+2*(h//2) <= root and h//2 <= v, "Selberg", h, v)
        return 1
    if not upper and 200*h+301 <= 400*v:
        return 1
    return 1+sum(branches(h-a, a, not upper, used+a, root)
                 for a in range(1, v+1))


def geometry():
    # Umbrales de juguete K, Y, Z. Se agotan todas las clases inferiores.
    cases = 0
    for n in (100, 103, 128):
        K, Y, Z = 5, 5, 13
        low = [p for p in range(Y+1, Z+1) if prime(p)]
        mid = [p for p in range(Z+1, n//4+1) if prime(p)]
        for a in (n*K, n*K+1, n**2):
            rows = {}
            for k in range(1, K+1, 2):
                for q in range(a//k+1, (a+n)//k+1):
                    if not prime(q):
                        continue
                    d = k*q
                    check(q > n and d not in rows and all(d % p for p in mid),
                          "producto", n, a, k, q)
                    rows[d] = (k, q)
            direct = {d for d in range(a+1, a+n+1)
                      if any(d % k == 0 and prime(d//k) for k in (1, 3, 5))}
            check(direct == rows.keys() and direct, "intervalos", n, a)
            for sign in (-1, 1):
                b = -a if sign == 1 else a+n+1
                for residues in product(*(range(p) for p in low)):
                    cases += 1
                    table = {k: [sign*(c-b)*pow(k, -1, p) % p
                                 for c, p in zip(residues, low)] for k in (1, 3, 5)}
                    for d, (k, q) in rows.items():
                        i = b+sign*d
                        check(1 <= i <= n and (i-b)%2, "orientacion", b, d)
                        hits = [i % p == c for p, c in zip(low, residues)]
                        inv = [q % p == r for p, r in zip(low, table[k])]
                        check(hits == inv and sum(hit and not any(inv[:j])
                              for j, hit in enumerate(inv)) == int(any(hits)),
                              "primer acierto", i, residues)
                        if any(inv):
                            check(all(r for hit, r in zip(inv, table[k]) if hit), "unidad", k, q)
    return cases


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    levels(F(5, 3), args.self_test)
    for height in (F(101, 100), F(3, 2), F(1666, 1000), F(1667, 1000),
                   F(17, 10), F(1714, 1000)):
        levels(height, False)
    nodes = sum(branches(h, v, False, 0, h)
                for h in range(3, 25) for v in range(1, (h+1)//2))
    print("CONTROL_OK", "nodos", nodes, "clases con orientacion e intervalo", geometry())
