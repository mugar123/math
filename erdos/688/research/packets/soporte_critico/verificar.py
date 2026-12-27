"""Pruebas finitas de B-189. Sin paquetes externos ni aritmética en coma flotante."""
from fractions import Fraction as R
from itertools import combinations
from math import comb, factorial, floor, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def subsets(P):
    return [frozenset(e) for j in range(len(P) + 1) for e in combinations(P, j)]


def lower_log(x):
    t = (x - 1) / (x + 1)
    check(0 < t < 1, "dominio de atanh")
    return sum(2 * t**j / j for j in range(1, 16, 2))


def lower_exp(x):
    check(x > 0, "dominio de exp")
    return sum(x**j / factorial(j) for j in range(11))


def certificate():
    check(R(368, 1000) * lower_exp(R(1)) > 1, "comparación con 1/e")
    for kappa in [R(1, 2), R(1), R(5, 2), R(20, 7), R(4), R(15)]:
        ck = max(j * (kappa - R(j-2, 2)) for j in range(2, 2*floor(kappa)+4))
        for d in range(501):
            lhs = 3 * comb(d, 3) * min(1, 2*kappa/max(1, d-2))
            check(lhs >= kappa*d*(d-1)-ck*max(0, d-1), "peso", d, kappa)
        if kappa in (1, R(5, 2)):
            check(ck == 2 if kappa == 1 else ck == 6, "c_k", kappa)
    u, v = R(37, 100), R(495, 1000)
    tau = (1-v)/2
    x = (1-tau-2*u)/u
    check((x, v-tau, u-tau) == (R(3, 148), R(97, 400), R(47, 400)), "parámetros")
    b = x*x/4-x**3/6+x**4/8
    for z, c, w in [(38, R(36, 100), R(218857, 10**7)), (39, R(3599, 10000), R(2222, 10**5))]:
        check((R(5, 2)*lower_log(v/u)**2-15*b-R(3, z))/6 > w, "cota", z)
        check(c*lower_exp(1+w) > 1, "umbral", z)
        if z == 38:
            check(c*lower_exp(1+w-R(1, 50000)) > 1, "huecos")
    u, v = R(368, 1000), R(3681, 10000)
    tau = (1-v)/2
    a = v-tau
    check(2*u > 1-tau and a == R(1043, 20000), "banda fina")
    check(1-2*v > R(26, 100) and v-7*a > R(8, 4000) and v-3*a > R(2, 10), "relaciones")
    check(2*a+R(15, 100)-u+3*v-1 == -R(94, 10000), "prohibiciones")


def optimum(S, table, caps):
    # La opción de prescindir de una etiqueta se implementa en experiment().
    rows = [(y, S & hits) for y, hits in table if len(S & hits) == 3]
    best = []
    for take in subsets(tuple(rows)):
        if len(take) <= len(best):
            continue
        if any(len(x[1] & y[1]) > 1 for x, y in combinations(take, 2)):
            continue
        if all(sum(p in e for _, e in take) <= caps[p] for p in S):
            best = sorted(take)
    return best


def experiment(profile, force_full=False):
    P = (19, 23, 29, 31, 37, 41, 43)
    n, H = 2221, 17
    kappa, beta = R(1, 2), R(1, 2)
    s = sum(R(1, p) for p in P)
    Q = n * beta**2
    caps = {p: kappa*s*Q/p for p in P}
    table = []
    edges = {}
    for y in range(H+1, n-2*H+1):
        hits = frozenset(p for p, r in zip(P, profile) if (y-r) % p == 0)
        if len(hits) >= 3:
            table.append((y, hits))
            for e in combinations(sorted(hits), 3):
                check(e not in edges, "terna repetida", e)
                edges[e] = min(R(1), 2*kappa/(len(hits)-2))
    samples = subsets(P)
    best = {}
    strict = 0
    for S in samples:
        full = optimum(S, table, caps)
        best[S] = full if force_full else max([full] + [best[S-{p}] for p in S], key=len)
        strict += len(best[S]) > len(full)
        for p in S:
            change = len(best[S])-len(best[S-{p}])
            check(0 <= change <= floor(caps[p]), "incremento", S, p)
    # Recalcula la varianza condicional integrando primero las marcas de las ternas.
    for p in P:
        incidence = [(set(e), g) for e, g in edges.items() if p in e]
        mu = beta**2 * sum(g for e, g in incidence)
        loads = {q: sum(g for e, g in incidence if q in e) for q in P if q != p}
        mean, var, trim = R(0), R(0), R(0)
        for S in samples:
            if p not in S:
                continue
            marks = [g for e, g in incidence if e <= S]
            m = sum(marks)
            mean += m
            var += (m-mu)**2+sum(g*(1-g) for g in marks)
            # Polinomio generador de la suma de marcas de parámetros desiguales.
            poly = [R(1)]
            for g in marks:
                poly = [a*(1-g)+b*g for a, b in zip(poly+[0], [0]+poly)]
            trim += sum(prob * max(0, j-floor(caps[p])) for j, prob in enumerate(poly))
        num = 2**(len(P)-1)
        check(mean/num == mu and sum(loads.values()) == 2*mu/beta**2, "media", p)
        check(var/num <= mu + beta**3*sum(v*v for v in loads.values()), "varianza", p)
        extra = max(0, trim/num-max(0, mu-caps[p])-1)
        check(extra**2 <= var/num, "recorte", p)
    # Todas las realizaciones de F, con exclusiones elegidas viendo la muestra.
    changed = 0
    for S in samples:
        records = best[S]
        if not records:
            continue
        tags = sorted(set().union(*(e for y, e in records)))
        forbidden = {}
        for j, size in enumerate([1, 2, 3]):
            T = tuple(tags[-size:])
            forbidden[T] = {tuple((profile[P.index(p)]+h) % p for p in T) for h in (j, 2*j)}
        cost = sum(len(A)*(R(1, prod(T))+R(1, H))/max(T) for T, A in forbidden.items())
        lost = 0
        for t in range(H):
            remove = set()
            for T, A in forbidden.items():
                if tuple((profile[P.index(p)]+t) % p for p in T) in A:
                    remove.add(max(T))
            for y, e in records:
                if e & remove:
                    lost += 1
                else:
                    actual = {p for p in tags if p not in remove and (y+t-profile[P.index(p)]-t) % p == 0}
                    check(actual == e and 1 <= y+t <= n, "traslado")
        check(R(lost, H) <= kappa*s*Q*cost, "vetos")
        changed += lost > 0
    return len(edges), strict, changed


def negative_control():
    # Con las clases fijas, el cuarto acierto destruye el registro si es obligatorio.
    experiment((32,)*7, force_full=True)


def main():
    if sys.argv[1:] == ["--self-test"]:
        negative_control()
    check(len(sys.argv) == 1, "opciones")
    certificate()
    results = [experiment(P) for P in [(32,)*7, (32,)*4+(59,)*3, (115,)*3+(1002,)*4]]
    check(sum(v[1] for v in results) > 0 and min(v[2] for v in results) > 0, "ensayo no trivial")
    print("CONTROL_OK", "capacidades=3006", "muestras=384", "ternas,mejoras,vetos=", results)


if __name__ == "__main__":
    main()
