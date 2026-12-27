#!/usr/bin/env python3
"""B-334. Cuentas exactas de los pasos finitos del manuscrito."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


class Violation(ValueError):
    pass


def require(ok, label):
    if not ok:
        raise Violation(label)


def exponents(fault):
    N = 100000
    u, v, b = 36790, 36795, 36800
    H, M, B, K, D = 99900, 200, 36610, 10500, 26000
    beta, k, L = (b-N)//2, 100, b
    near, V, gap = 95000, 12000, 600
    require(3*u > N and 2*b < H < N and v < b, "franjas")
    require(sum(F(1, factorial(i)) for i in range(9))*u > N, "Euler")
    lo = -b-gap-3*(M+b-v)
    hi = 3*M-v+3*(b-v)
    require(lo == -38015 and hi == -36180, "derivadas")
    if fault == "curvatura":
        V += 1000
    bounds = (b-V, b+F(V+hi, 2), -F(lo+V, 2))
    require(2*b-near < -V and bounds[0] == 24800 and
            bounds[1] == 24710 and bounds[2] <= 13010, "curvatura")
    far = 4*M-2*(H-near)+N-2*u
    require(far == 17420 and max(far, 4*M+max(bounds)) < 25700 < N-2*v, "momento")
    require(N-u-v <= 26420 and beta+M+26420+2000 < 0 and
            L == N+2*beta and beta+v > 0 and beta+b == 5200, "monedas")
    if fault == "ventana":
        B = b-M
    require(B < v and b-M-B < 0 and 2*b+2*beta+M-v < 0, "ventana")
    costs = (2*b+2*M-gap+2*beta, 2*b+3*B+2*K+3*beta+3*M-H,
             b+2*B+K+D+2*beta+2*M-2*v)
    if fault == "colisiones":
        costs = (costs[0], costs[1]+M, costs[2])
    require(costs == (10200, 10330, 10130) and
            max(costs) < 10350 < L-N+2*v, "colisiones")
    cost1 = 3*beta+3*M+26420+N
    cost2 = 4*beta+4*M+2*N-2*u
    require(cost1 == L-4580 and cost2 == 820 and
            max(cost1+2*k, cost2+4*k, 3*(beta+b)) < L, "borrado")
    return (lo, hi, far, costs, cost1, cost2)


def kernel(fault):
    # Trabajamos en el anillo de grupo de Q/Z. Sustituimos el carácter
    # de frecuencia r por una variable formal de índice r mod 1.
    M, H, B = 2, 4, 3
    r = {5: 1, 7: 6, 11: 4, 13: 3}
    pairs = ((5, 7), (7, 11), (11, 13))
    weights = (F(1, 3), F(1, 2), F(1, 5))
    expanded, direct = defaultdict(F), defaultdict(F)
    modes = list(range(1-M, M))
    for e, a in zip(pairs, weights):
        for f, b in zip(pairs, weights):
            for h in product(modes, repeat=4):
                if h[:2] == (0, 0) or (h[2:] == (0, 0) and fault != "constante"):
                    continue
                coeff, phase, freq = a*b, F(0), F(0)
                for q, j in zip(e+f, h):
                    coeff *= 1-F(abs(j), M)
                    phase += (r[q]-F(B, 2))*F(j, q)
                    freq += F(j, q)
                for T in range(1-H, H):
                    wt = F(H-abs(T), H*H)
                    if fault == "traslado":
                        wt = F(1, 2*H-1)
                    expanded[(phase+freq*T)%1] += coeff*wt
    # Fórmula original mediante cuadrados y diferencia de dos uniformes.
    for i, j in product(range(H), repeat=2):
        terms = defaultdict(F)
        for (q, l), a in zip(pairs, weights):
            t = (r[q]+i-j-F(B, 2))/q
            s = (r[l]+i-j-F(B, 2))/l
            for h1, h2, h3, h4 in product(range(M), repeat=4):
                terms[((h1-h2)*t+(h3-h4)*s)%1] += a/(M*M)
            terms[0] -= a
        for t, a in terms.items():
            for s, b in terms.items():
                direct[(t+s)%1] += a*b/(H*H)
    require(direct == expanded and len(direct) > 10, fault or "Fejer")
    return len(direct)


def subsets(items):
    return [frozenset(s) for i in range(len(items)+1) for s in combinations(items, i)]


def matrix(fault):
    # Datos racionales de incidencias abstractas. Se comprueba (11)
    # en coordenadas z_p/sqrt(p), y la partición aleatoria de (12).
    colors = (5, 7, 11, 13)
    edges = ((1, 2), (1, 3), (2, 3), (3, 4))
    rows = (colors[:3], colors[1:], colors[::2], colors)
    mass = (F(3, 5), F(1, 7), F(4, 11), F(2))
    checked = 0
    for keep in subsets(colors):
        cap = max((p*sum(a/len(row) for a, row in zip(mass, rows) if p in row)
                   for p in keep), default=F(0))
        for z in product((-1, 0, 1), repeat=len(keep)):
            d = dict(zip(sorted(keep), z))
            vals = [a*(F(sum(d.get(p, 0) for p in row), len(row)))**2
                    for a, row in zip(mass, rows)]
            require(sum(vals) <= cap*sum(F(u*u, p) for p, u in d.items()), "norma")
            cuts = subsets((1, 2, 3, 4))
            crossing = sum(v for S in cuts for e, v in zip(edges, vals)
                           if len(S.intersection(e)) == 1)
            coeff = 1 if fault == "partición" else 2
            require(coeff*crossing == len(cuts)*sum(vals), "partición")
            checked += 1
    return checked


def coloring(fault):
    colors = (5, 7, 11, 13)
    rows = (colors[:3], colors[1:], colors)
    edges = ((1, 2), (2, 3), (4, 5))
    k, m = 2, len(rows)
    draws = [list(map(frozenset, combinations(row, k))) for row in rows]
    sw = sum(F(1, p) for p in colors)
    outcomes = cnt1 = cnt2 = 0
    sets = subsets(colors)
    for outcome in product(*draws):
        outcomes += 1
        for i, j in combinations(range(m), 2):
            c = len(outcome[i] & outcome[j])
            if set(edges[i]) & set(edges[j]):
                cnt1 += c
            else:
                cnt2 += c*(c-1)//2
        for Y in subsets(tuple(range(m))):
            err = {p: sum(p in outcome[i] for i in Y)-F(len(Y)*k, p)/sw
                   for p in colors}
            mass = max(sum(err[p] for p in U) for U in sets)
            require(sum(err.values()) == 0 and 2*mass == sum(map(abs, err.values())), "cuotas")
    expected = F(k**2*len(set(rows[0]) & set(rows[1])), len(rows[0])*len(rows[1]))
    pairs = sum(F(1, len(draws[2])) for _ in rows[:2])
    if fault == "sin reposición":
        pairs = sum(F(k*k, len(rows[2])**2) for _ in rows[:2])
    require(F(cnt1, outcomes) == expected and F(cnt2, outcomes) == pairs, "sin reposición")
    return outcomes, cnt1, cnt2


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    checks = (exponents, kernel, matrix, coloring)
    if args.self_test:
        faults = ("curvatura", "ventana", "colisiones", "constante", "traslado",
                  "partición", "sin reposición")
        for f, err in zip((exponents,)*3 + (kernel, kernel, matrix, coloring), faults):
            try:
                f(err)
            except Violation as exc:
                if str(exc) != err:
                    raise
            else:
                raise RuntimeError(("se aceptó la mutación", err))
        print("VIOLATION: se rechazaron", *faults)
        return 10
    print("CONTROL_OK", *(f("") for f in checks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
