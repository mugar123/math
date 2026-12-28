#!/usr/bin/env python3
"""B-359. Comprobaciones exactas de arcos, términos, repeticiones y rango."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, prod


class Violation(ValueError):
    pass


def check(ok, msg):
    if not ok:
        raise Violation(msg)


def margins(bad=None):
    a, b, r, eta = map(F, ("0.582", "0.5821", "0.7905", "0.0001"))
    d, t, T = 2*r-1, r-b, r-a
    beta, gamma = F("0.0004"), F("0.0003")
    delta = F("0.004")
    if bad == "pasos":
        r = F("0.7911")
        d = 2*r-1
    e0 = sum(F(1, factorial(i)) for i in range(10))
    conditions = [
        a*(e0-1)-1, b-a, a-d, a-2*eta, d-2*eta, d-eta-F(1, 2),
        d-eta-T, a-T, 1-r, a-d-beta, T-beta, t-2*beta-gamma,
        beta-gamma, gamma-2*eta, T/3-b/9-delta,
        2*a-1-eta-F("0.0079"),
        F("0.0079")-3*eta-2*(T-t)-F("0.007"),
        2*t-d*F("0.717"), t-(d+T)*F("0.263"), 1-d-T]
    check(2*delta-(b-a) == F("0.0079"), "ahorro en (14)")
    check(min(conditions) > 0, "pasos")
    return len(conditions), min(conditions)


M, R, D, c = 12000, 1200, 120, F(1, 10)
P = [131, 137, 139, 149, 151]
eps = c/M


def mult(p):
    return range((R-1)//p+1, (2*R-1)//p+1)


def slopes(p):
    pool = sorted(F(h, p*t) for t in mult(p)
                  for h in range(1, p*t) if gcd(h, p*t) == 1)
    check(all(v-u > 2*eps for u, v in zip(pool, pool[1:])), "separación")
    return pool


def count_by_scan(left, right):
    """Enumerar las fracciones primero, sin calcular inversos."""
    out = set()
    for x in left:
        lo = bisect_left(right, x-2*eps)
        hi = bisect_left(right, x)
        for y in right[lo:hi]:
            s, u = x.denominator, y.denominator
            if gcd(s, u) != 1:
                continue
            d = x.numerator*u-y.numerator*s
            if c*D/4 <= d <= c*D/2:
                out.add((s, u, d, x, y))
    return out


def count_by_mod(p, q):
    out = set()
    for t, w in product(mult(p), mult(q)):
        s, u = t*p, w*q
        if gcd(s, u) != 1:
            continue
        for d in range(3, 7):
            if gcd(d, s*u) != 1:
                continue
            h = d*pow(u, -1, s) % s
            g, rem = divmod(h*u-d, s)
            check(rem == 0 and 0 < g < u, "numeradores")
            out.add((s, u, d, F(h, s), F(g, u)))
    return out


def segment(x, s, h, theta):
    x0 = (x-1) % s+1
    row = list(range(x0, M+1, s))
    vals = [theta*z-i*h for i, z in enumerate(row)]
    limits = {0, 1, (-min(vals)) % 1, (-max(vals)) % 1}
    check(max(vals)-min(vals) <= c, "anchura vertical")
    return row, limits


def evaluate(row, h, s, theta, rho):
    terms = [h*z-s*((theta*z+rho)//1) for z in row]
    if len(set(terms)) > 1:
        return None
    w = terms[0]
    check(abs(w) <= 2*s and (w-h*row[0]) % s == 0, "altura")
    return w


def cuts(x, y, theta, contact, bad):
    h, g = x.numerator, y.numerator
    s, u = x.denominator, y.denominator
    d = h*u-g*s
    a, ca = segment(contact, s, h, theta)
    b, cb = segment(contact, u, g, theta)
    stops = sorted(ca | cb)
    keep = 0
    wraps = 0
    for lo, hi in zip(stops, stops[1:]):
        rho = (lo+hi)/2
        w = evaluate(a, h, s, theta, rho)
        z = evaluate(b, g, u, theta, rho)
        if w is None or z is None:
            wraps += 1
            continue
        keep += hi-lo
        if bad == "contenido":
            z += 1
        check(w*u-z*s == d*contact and
              w*g-z*h == d*((theta*contact+rho)//1) and
              gcd(d, w*u-z*s, w*g-z*h) == d and gcd(d, s*u) == 1,
              "contenido")
    check(keep >= 1-2*c, "medida vertical")
    return wraps


def arcs(bad=None):
    check(R*R == D*M and P[0] > 8*c*D, "escala")
    pools = {p: slopes(p) for p in P}
    total = wraps = thirds = 0
    for p, q in combinations(P, 2):
        pairs = count_by_scan(pools[p], pools[q])
        ref = count_by_mod(p, q)
        if bad == "arcos":
            ref.discard(min(ref))
        check(pairs == ref and pairs, "arcos")
        spans = []
        for s, u, d, x, y in sorted(pairs):
            begin, end = x-eps, y+eps
            spans.append((begin, end))
            check(end-begin == 2*eps-F(d, s*u) >= F(3, 2)*eps,
                  "longitud de arco")
            theta = (begin+end)/2
            total += 1
            site = 1+(91*total+27) % M
            wraps += cuts(x, y, theta, site, bad)
            for ell in P:
                if ell in (p, q):
                    continue
                pool = pools[ell]
                low = bisect_left(pool, begin-eps)
                high = bisect_right(pool, end+eps)
                for z in pool[low:high]:
                    e = x.numerator*z.denominator-s*z.numerator
                    v = d*(z.denominator//ell)
                    check((ell*v-u*e) % s == 0 and abs(e) <= 8*c*D,
                          "tercera etiqueta")
                    thirds += 1
        spans.sort()
        check(all(a[1] < b[0] for a, b in zip(spans, spans[1:])),
              "arcos superpuestos")
    check(wraps > 0 and thirds > 0, "casos no vacíos")
    return total, wraps, thirds


def repeated(bad=None):
    """Contar (15) primero por t conocido y luego recuperando t por división."""
    terms = (-2, -1, 1, 2)
    old = set()
    new = set()
    for p in P:
        other = sorted(set(P)-{p})
        counts = Counter(q*j % p for q in other for j in range(1, 17))
        ref = sum(n*n for n in counts.values())
        for u, v in product(terms, repeat=2):
            lhs = Counter(u*q*j % p for q in other for j in range(1, 17))
            rhs = Counter(v*q*j % p for q in other for j in range(1, 17))
            check(sum(n*rhs[a] for a, n in lhs.items()) <= ref, "pares en (13)")
        for q, qq in combinations(other, 2):
            for i, j in product(mult(q), mult(qq)):
                for u, v in product(terms, repeat=2):
                    diff = v*q*i-u*qq*j
                    key = (p, q, qq, i, j, u, v)
                    check(diff != 0, "coeficiente cero")
                    for t in mult(p):
                        if diff % (p*t) == 0:
                            old.add((key, t))
                    if diff % p == 0:
                        for k in range(-8, 9):
                            if k == 0:
                                continue
                            t, rem = divmod(diff, p*k)
                            if rem == 0 and t in mult(p):
                                new.add((key, t))
    if bad == "repetición":
        new.discard(min(new))
    check(old == new and new, "repetición")
    return len(new)


def projection_rank(bad=None):
    """Menores de cuatro columnas en un grafo bipartito de seis vértices."""
    labels = [5, 7, 11]
    edges = [(i, 3+j, labels[(i+j) % 3]) for i, j in product(range(3), repeat=2)]
    vertices = list(range(6))
    z = [1, 2, 3]
    for j in range(3, 6):
        z.append(next(t for t in range(4, 4+prod(labels))
                      if all((t-z[i]) % p == 0 for i, k, p in edges if k == j)))
    check(len(set(z)) == 6, "coordenadas distintas")
    # Cada fila (1, z, z², z³) se multiplica por un entero no nulo
    # para comprobar también las proporcionalidades con unidades.
    scales = [1, 2, 3, 4, 6, 8]
    rows = [[s*w**e for e in range(4)] for s, w in zip(scales, z)]
    for i, j, p in edges:
        unit = scales[i]*pow(scales[j], -1, p) % p
        check(all((a-unit*b) % p == 0 for a, b in zip(rows[i], rows[j])),
              "proporcionalidad")
    total = doubled = 0
    for size in range(7):
        for chosen in combinations(vertices, size):
            for basis in combinations(chosen, min(size, 4)):
                rest = sorted(set(vertices)-set(chosen))
                for extra in combinations(rest, 4-len(basis)):
                    order = basis+extra
                    det = prod(scales[k] for k in order)
                    det *= prod(z[j]-z[i] for i, j in combinations(order, 2))
                    pay = [p for i, j, p in edges if (i in chosen and j in extra)
                           or (j in chosen and i in extra)]
                    if bad == "menor" and pay:
                        det += 1
                    check(det != 0 and det % prod(pay) == 0, "menor")
                    doubled += int(len(set(pay)) < len(pay))
                    total += 1
    check(doubled > 0, "sin factores repetidos")
    # K_{200,200} con un solo primo y filas (1,23 e_i).
    n, prime, side = 500, 23, 200
    bound = 32*(1+2)
    alpha = F(bound, side)
    check(prime**2 >= n >= 2*side and side*alpha >= bound and
          0 <= alpha <= 1 and 2*side > 2*(2*side)*alpha,
          "necesidad de distinguir colores")
    return total, doubled, (2*side, 2*(2*side)*alpha)


def self_test():
    failures = []
    for label in ["pasos", "arcos", "contenido", "repetición", "menor"]:
        try:
            if label == "pasos":
                margins(label)
            elif label in ("arcos", "contenido"):
                arcs(label)
            elif label == "repetición":
                repeated(label)
            else:
                projection_rank(label)
        except Violation as exc:
            if str(exc) != label:
                raise RuntimeError(label) from exc
            failures.append(label)
        else:
            raise RuntimeError("no se detectó " + label)
    raise Violation(", ".join(failures))


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    args = cli.parse_args()
    try:
        if args.self_test:
            self_test()
        print("CONTROL_OK", margins(), arcs(), repeated(), projection_rank())
    except Violation as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10) from exc
