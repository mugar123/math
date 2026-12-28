#!/usr/bin/env python3
"""B-362. Listas, covarianza, seis consultas y propagación por sitios."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod


class Violation(ValueError):
    pass


def check(ok, msg):
    if not ok:
        raise Violation(msg)


def margins(bad=None):
    a, b, r, eta = map(F, ("0.582", "0.5821", "0.7905", "0.0001"))
    d, t, k = 2*r-1, r-b, 1-a
    e2, second = 2*(k+eta+k)-a, k+eta+b-a+b
    freq = e2-4*t
    var = max(2*k, b+k)-1-2*t
    x = F("0.02")
    raw = 2*k+b-2*a-2*t
    height = F("1.09" if bad == "altura" else "1.08")
    last = F("0.061" if bad == "cola" else "0.066")
    theta = F("0.13" if bad == "arco" else "0.07")
    saved = F("0.4155")-2*x-freq-2*x
    checks = [
        d < a, 2*a > 1, 2*t < 1-b,
        2*r-1 == F("0.581"), 1-r-t == F("0.0011"),
        e2 == F("1.0902"), second == F("1.0003"), second < e2,
        freq == F("0.2566"), raw == -F("0.1627"),
        var < -F("0.4155"), saved > theta, 1-2*t-theta < d,
        1-r+eta-t == F("0.0012"),
        1-r+eta-t-x < -2*F("0.006"),
        1-r+eta-t+raw < -2*last,
        2*(1-r-t)-2*F("0.006") < 0, freq < 4*last,
        2*b-1 < F("0.1644"),
        height+F("0.1644")/2 < 2*a*F(999, 1000),
    ]
    check(all(checks), "fallo en los márgenes de exponentes")
    return len(checks), str(saved), str(2*a*F(999, 1000)-height-F("0.1644")/2)


def crossing(bad=None):
    def sites(p, a, q, b):
        return {x for x in range(1, 101) if x % p == a and x % q == b}
    z = 6 if bad == "ternas" else 7
    check(sites(13, 1, 17, 1) == sites(11, 1, 13, 1)
          == sites(11, 1, 17, 1) == {1}, "falta un cruce triple")
    check(sites(11, z, 13, 1) == {40} and sites(11, z, 17, 1) == {18},
          "el mismo grafo debe permitir el cambio de la terna")
    return 40, 18


def exact_lists(bad=None):
    M, p = 83, 13
    P = (17, 19, 23, 29, 31, 37)
    D = set(range(1, p))
    R = {q: {m*q % p: m for m in range(-M//q-1, M//q+1)
             if 0 < abs(m*q) < M} for q in P}
    lists = {d: {q for q in P if d in R[q]} for d in D}
    check(not set.intersection(*(set(R[q]) for q in P)), "falta la sextupla")
    for q in P:
        for i in range(-M+1, M):
            if i and i % q == 0:
                check(R[q][i % p]*q == i, "un testigo no es único")
    totals = [0, 0]
    for d, e in product(D, repeat=2):
        Q = lists[d] & lists[e]
        if not Q:
            continue
        h, u, v = min((max(abs(u), abs(v)), u, v)
                      for u, v in product(range(-7, 8), repeat=2)
                      if u*v and (v*e-u*d) % p == 0)
        check(gcd(u, v) == 1, "dirección no primitiva")
        for q in Q:
            m, n = R[q][d], R[q][e]
            det = v*n-u*m
            if det == 0:
                t = m//v
                ok = m == t*v and n == t*u and t*q % p == d*pow(v, -1, p) % p
                check(ok and 0 < abs(t*q)*h < M, "testigo de la lista corta")
            else:
                check(det % p == 0 and abs(det)*min(P) < 2*h*M,
                      "término transversal")
            totals[int(det != 0)] += 1
    check(min(totals) > 0, "faltan ramas de la dicotomía")
    weights = {q: i+1 for i, q in enumerate(P)}
    total = sum(weights.values())
    failure = 0
    union = sum(sum(weights[q] for q in lists[d])**6 for d in D)
    for block in product(P, repeat=6):
        if set.intersection(*(set(R[q]) for q in block)):
            failure += prod(weights[q] for q in block)
    if bad == "riesgo":
        union = failure-1
    check(0 < failure <= union and failure < total**6, "unión de fallos")
    xs = [2+p*i for i in range(len(P))]
    answers = [{x % p for x in range(1, M+1) if (x-x0) % q == 0}
               for x0, q in zip(xs, P)]
    check(set.intersection(*answers) == {2}, "clase determinada")
    return tuple(totals), failure, union, total**6


def covariance(bad=None):
    def cell(i, s, h, den):
        j = ((2*i+1)*s) % (2*den)
        return min(j, 2*den-j)*h <= 2*den
    H = 17
    pairs = list(combinations((11*4, 11*5, 11*6, 13*4, 13*5, 13*6), 2))
    peak = F()
    for s, t in pairs:
        den = lcm(s, t)*H
        meeting = sum(cell(i, s, H, den) and cell(i, t, H, den)
                      for i in range(den))
        delta = abs(F(meeting, den)-F(2, H)**2)
        g = 1 if bad == "covarianza" else gcd(s, t)
        ratio = delta*H*max(s, t)/(4*g)
        check(ratio <= 1, "malla condicionada incorrecta")
        peak = max(peak, ratio)
    return len(pairs), str(peak)


def grouping(bad=None):
    # Hipergrafo lineal de ternas. No se asignan las posiciones de [1,M].
    V = set(range(1, 16))
    X = set(tuple(sorted((a, b, a ^ b))) for a, b in combinations(V, 2))
    L = 3
    k = min(sum(p in x for x in X) for p in V)
    B = L*k
    if bad == "sitio":
        X.add((1, 2, 4))
    check(all(len(set(x) & set(y)) <= 1 for x, y in combinations(X, 2)),
          "una pareja se ha cobrado dos veces")
    check(k == 7 and len(X) == 35, "grados de la prueba")
    X = list(map(set, sorted(X)))

    def close(S):
        S = set(S)
        used = []
        change = True
        while change:
            change = False
            for i, x in enumerate(X):
                if len(x & S) >= 2 and x-S:
                    used.append((i, sorted(x & S)[:2]))
                    S.update(x)
                    change = True
        return S, used

    def potential(S):
        comps = {v: {v} for v in V-S}
        for x in X:
            if len(x & S) == 1:
                a, b = x-S
                c = comps[a] | comps[b]
                for t in c:
                    comps[t] = c
        sizes = {v: B if v in S else min(len(comps[v]), B) for v in V}
        return sizes, prod(sizes.values())

    S, seeds, steps = set(), [], []
    while S != V:
        old, before = potential(S)
        gains = []
        for v in sorted(V-S):
            new, used = close(S | {v})
            sizes, after = potential(new)
            check(all(sizes[p] >= old[p] for p in V), "pérdida de potencial")
            gains.append((after, v, new, used, sum(sizes[p] >= 2*old[p] for p in V-S)))
        if all(2*old[p] < B for p in V-S):
            check(8*sum(g[4] for g in gains) >= len(V-S)*B, "dobles insuficientes")
        after, v, S, used, _ = max(gains)
        check(after > before, "no aumenta el potencial")
        seeds.append(v)
        steps.extend(used)
    known = set(seeds)
    pivots = {p: min(i for i, x in enumerate(X) if p in x) for p in known}
    ordered = list(dict.fromkeys(pivots.values()))
    for i, pair in steps:
        check(set(pair) <= known and set(pair) <= X[i], "testigos anteriores")
        if i not in ordered:
            ordered.append(i)
        for p in X[i]-known:
            pivots[p] = i
        known.update(X[i])
    check(known == V, "falta propagación")
    ordered.extend(i for i in range(len(X)) if i not in ordered)
    primes = dict(zip(sorted(V), (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)))
    # Para cada prefijo, una matriz diagonal más la matriz de unos.
    # Su determinante se obtiene por multilinealidad. Se controla cada potencia.
    diag = []
    cost = 1
    used = set()
    for j, i in enumerate(ordered, 1):
        pset = X[i]
        val = prod(primes[p] for p in pset)
        diag.append(val)
        repeat = sorted(pset & used)
        if j > len(seeds):
            check(len(repeat) >= 2, "falta segundo representante de etiqueta")
        cost *= prod(primes[p] for p in repeat)
        used.update(pset)
        total = prod(diag)
        det = total + sum(total//v for v in diag)
        check(det and det % cost == 0, "el menor prefijo no paga los primos")
    return len(seeds), len(steps), len(ordered), len(str(cost))


def run(bad=None):
    return margins(bad), crossing(bad), exact_lists(bad), covariance(bad), grouping(bad)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        names = ("altura", "cola", "arco", "ternas", "riesgo", "covarianza", "sitio")
        for name in names:
            try:
                run(name)
            except Violation:
                continue
            raise RuntimeError(f"No se detectó la alteración de {name}")
        print("VIOLATION:", ", ".join(names))
        return 10
    print("CONTROL_OK", *run())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
