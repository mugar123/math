#!/usr/bin/env python3
"""B-336. Márgenes racionales, cuentas finitas y controles de las orientaciones."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod


class Violation(ValueError):
    pass


def require(ok, label):
    if not ok:
        raise Violation(label)


@lru_cache(maxsize=None)
def log(x):
    """Extremos racionales de la serie en (x-1)/(x+1), ambos redondeados hacia fuera."""
    x = Q(x)
    r = (x-1)/(x+1)
    require(abs(r) < Q(1, 2), "dominio de log")
    out = sum(2*r**j/j for j in range(1, 81, 2))
    tail = 2*abs(r)**81/(81*(1-r*r))
    scale = 10**24
    return Q(((out-tail)*scale)//1, scale), Q(-((-(out+tail)*scale)//1), scale)


def dilog(t):
    require(0 < t <= Q(1, 2), "dominio de Li2")
    out = sum(t**h/(h*h) for h in range(1, 66))
    return out, out+t**66/(66**2*(1-t))


c = Q(9, 25)
H = tuple(x-1 for x in log(1/c))


def margins(a, d, x=None):
    t = a/(1+a)
    s = a/(1+a-d)
    require(c <= t <= s <= Q(1, 2), "extremos")
    B = (1-d)/a
    if x is None:
        return tuple(d*log(t/c)[i]+log(s/t)[i]+B*log((1-s)/(1-t))[i]-H[1-i]
                     for i in (0, 1))
    require(t <= x <= Q(1, 2), "orden de bloques")
    return tuple(d*log(t/c)[i]+log(x/t)[i]-
                 B*(x-t+t*x*log(x*(1-t)/(t*(1-x)))[1-i])-H[1-i] for i in (0, 1))


def target(fault):
    a, d = Q(2, 3), Q(1, 7)
    s = a/(1+a-d)
    if fault == "fila omitida":
        s = Q(2, 5)
    require(s == Q(7, 16), "fila omitida")
    lo, hi = margins(a, d)
    require(Q("0.00003431478") < lo <= hi < Q("0.00003431480"), "séptima")
    require(Q("0.021685562321") < H[0]+lo < H[1]+hi < Q("0.021685562322"), "integral")
    require(log(c/Q("0.35999"))[1] < lo and log(c/Q("0.35999"))[1] < Q("0.000027779"), "corte")
    require(margins(a, Q("0.14268"))[1] < 0 < margins(a, Q("0.14269"))[0], "raíz")
    for x, y, z in (("4/5", "1/10", "0.002"), ("2/3", "3/20", "0.0014979"),
                    ("7/10", "1/8", "0.0000672")):
        require(margins(Q(x), Q(y))[0] > Q(z), "ejemplo")
    if fault == "cambio de orden":
        lo = margins(a, d)[0]
    else:
        lo = margins(a, d, s)[0]
    require(lo > Q("0.0001142") and margins(a, Q("0.1423"), s)[0] > 0, "cambio de orden")
    C = log(1/(2*c))
    require(C[1]**2/5 < Q("0.021584") < H[0], "techo")
    y = log(1/c)
    V, W = dilog(c), dilog(Q(1, 2))
    L = y[0]*C[0]+V[0]-W[1]-C[1]**2/2
    R = y[1]*C[1]+V[1]-W[0]-C[0]**2/2
    if fault == "doble cobro":
        L += C[0]**2/2
    require(Q("0.098376869711") < L <= R < Q("0.098376869712"), "doble cobro")
    require(Q("0.22008473735") < H[0]/R < H[1]/L < Q("0.22008473736"), "razón")
    require(Q("0.221")*L-H[1] > Q("0.0000900"), "cuota")
    require(log(Q(3, 2))[0]-Q(2, 7) > Q("0.11975"), "dos aciertos")
    require(log(Q(27, 20))[0]-Q(2, 7) > Q("0.01438"), "tres aciertos")
    require(Q(24, 25)*log(Q(27, 20))[0]-Q(2, 7) > Q("0.00238"), "núcleo")
    return int(10**12*L), int(10**12*(H[0]+margins(a, d)[0])), int(10**12*lo)


def optimizer(fault):
    a = Q("0.69129064")
    z = log(1/a)
    w = log(a/((1+a)*c))
    theta = Q("0.3492507")
    if fault == "tangente":
        theta = Q("0.3492509")
    dl, dh = (theta*v for v in z)

    def integral(d):
        return log((1+a-d)/((1-d)*(1+a)))

    # Para el extremo superior, uso la monotonía de J como integral en d.
    # Los dos factores (1-d-theta) y J son no negativos.
    M = margins(a, dh)[1]
    deriv = (theta*w[0]-(1-dl-theta)/a*integral(dh)[1],
             theta*w[1]-(1-dh-theta)/a*integral(dl)[0])
    Z = log((1-c)/c)[1]
    require(Z < Q("0.58") and Q("0.36")*Z < Q("0.21"), "rango")
    require(M+Z*max(map(abs, deriv)) < 0, "tangente")
    require(margins(a, Q("0.3492509")*z[0])[0] > 0, "extremo inferior")
    d, alpha = Q("0.1416"), Q("0.89")
    b0, b1 = (1/alpha-1-x for x in reversed(log((1-d)/alpha)))
    require(Q("0.15974") < b0 <= b1 < Q("0.15975") < log(Q(3, 2))[0], "escala")
    # r* < 0.131 equivale a 1 + 1.5 exp(-b) < 2 exp(0.131).
    v = Q("0.131")
    require(1+Q(3, 2)/(1+b0+b0*b0/2+b0**3/6) < 2*(1+v+v*v/2+v**3/6), "cola")
    cap = alpha*(b1*log(Q(10, 9))[1]+Q(3, 10)*b1**2-Q(1, 25)*b0**3)
    require(cap < Q("0.021649") < H[0], "orden libre")
    return int(M*10**12), int(cap*10**12)


def completion(fault):
    # Se completan las clases desconocidas por separado. Un mismo sitio
    # puede pertenecer a varias clases y se cuenta una sola vez.
    M = 57
    base = {i for i in range(1, M+1) if i % 17 == 2 or i % 19 == 3}
    missing = (23, 29)
    after = 0
    for b in product(*(range(p) for p in missing)):
        U = base | {i for i in range(1, M+1) if any(i % p == r for p, r in zip(missing, b))}
        after += M-len(U)
    expected = (M-len(base))*prod(p-1 for p in missing)
    if fault == "producto":
        expected -= M-len(base)
    require(after == expected, "producto")
    return after


def calls(fault):
    # Solo se coteja la identidad finita. No se buscan coberturas.
    n = 1597
    a = {17: 3, 19: 3, 23: 3, 29: 5, 37: 8, 41: 7}
    ordered = tuple(sorted(a, reverse=True))
    table = [{p for p in a if x % p == a[p]} for x in range(1, n+1)]
    excess = sum(max(0, len(t)-1) for t in table)
    total = distinct = pairs = 0
    done = set()
    for p in ordered:
        start = a[p] or p
        r = 1+(n-start)//p
        for i in range(r):
            x = start+i*p
            hits = {q for q in done if i % q == (a[q]-start)*pow(p, -1, q) % q}
            require(hits == table[x-1] & done, "índices")
            total += bool(hits)
            small = sum(p*q <= n for q in hits)
            distinct += small > 0
            pairs += small
        done.add(p)
    if fault == "repetición":
        total = pairs
    require(total == excess and distinct <= excess and pairs > distinct, "repetición")
    return distinct, pairs, total


def active(fault):
    # Pesos deliberadamente distintos. Los costes están expresados en
    # enteros para que se pueda verificar cada orden sin redondeo.
    t = (36, 39, 42, 47, 51, 56, 61)
    mass = (4, 3, 5, 6, 3, 4, 2)
    a = Q(2, 3)
    k = 6
    ids = tuple(range(len(t)))
    legal = {(i, j) for i in ids for j in ids if i != j and a*(100-t[i]) <= t[j] <= 100-t[i]}
    require(all((i, j) in legal for j, i in legal if i < j), "orientación")
    opt = 0
    for perm in permutations(ids):
        prev = []
        val = 0
        for i in perm:
            v = sum(mass[j] for j in prev if (i, j) in legal)
            val += mass[i]*max(0, v-k)
            prev.append(i)
        opt = max(opt, val)
    inv = 0
    for mask in range(1 << len(t)):
        U = {i for i in ids if mask & (1 << i)}
        covered = sum(mass[i]*mass[j] for i, j in combinations(ids, 2)
                      if ((i, j) in legal and i in U) or ((j, i) in legal and j in U))
        inv = max(inv, covered-k*sum(mass[i] for i in U))
    if fault == "activación":
        inv = 0
    require(opt == inv > 0, "activación")
    return opt


def charges(fault):
    # Comprobación multiplicativa de (16). R=exp(r), T=exp(kappa).
    a, T = Q(2, 3), Q(6, 5)
    require(a*T*(1+T) <= 2, "hipótesis")
    seen = set()
    for i, j in product(range(360, 501, 2), range(100, 140)):
        x, R = Q(i, 1000), Q(j, 100)
        if x*R > Q(1, 2):
            continue
        D, A = max(x, a*(1-x)), max(x, 1-x/a)
        m = min(Q(1, 2), x/a if R <= T else x*T)
        Hx = (1-x)/(1-m)
        if fault == "alto":
            Hx = 1
        score = A/D*max(1, R*x/A)*Hx
        require(score >= min(T, 2*R-1), "alto")
        seen.add((x < a/(1+a), R > T))
    require(len(seen) == 4, "ramas")
    return len(seen)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    checks = (target, optimizer, completion, calls, active, charges)
    if args.self_test:
        faults = ((target, "fila omitida"), (target, "doble cobro"),
                  (target, "cambio de orden"), (optimizer, "tangente"),
                  (completion, "producto"), (calls, "repetición"),
                  (active, "activación"), (charges, "alto"))
        for f, err in faults:
            try:
                f(err)
            except Violation as exc:
                if str(exc) != err:
                    raise
            else:
                raise RuntimeError(("se aceptó la mutación", err))
        print("VIOLATION: se rechazaron", *(err for _, err in faults))
        return 10
    print("CONTROL_OK", *(f("") for f in checks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
