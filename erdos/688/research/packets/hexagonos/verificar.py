"""B-69. Controles exactos locales, sin dependencias externas."""
import argparse
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def log_bounds(num, den):
    z = F(num-den, num+den)
    check(0 <= z < 1, "dominio de la serie")
    lo = 2*sum(z**i/i for i in range(1, 24, 2))
    return lo, lo+2*z**25/(25*(1-z*z))


def pointwise(t, b, coeff):
    e = max(t-1, 0)*max(t-2, 0)//2
    paid = max(0, t+b-1)
    lhs = 2*(t*(t-1)+t*b-2*paid)-b*(b-1)
    check(lhs <= 2*coeff*e, f"capacidad t={t} b={b} coef={coeff}")
    if t >= 2:
        k = t-2
        y = b-k
        check(6*e-lhs == y*(y-1), "identidad cuadrática")
    return e


def layers(t):
    edges = [(q, j, j+1, j % 2) for q in range(t) for j in range(q-1)]
    check(len(edges) == pointwise(t, 0, 3), "número de aristas")
    for q in range(t):
        d = q
        check(sum(j % 2 == 0 for j in range(q-1)) == d//2, "emparejamiento")
    rows = [(q, p, k) for q, i, j, k in edges for p in (i, j)]
    check(len(rows) == len(set(rows)), "reutilización de fila")


def upper_log(x):
    # Cota superior redondeada hacia arriba en unidades de 10^-14.
    z = (x-1)/(x+1)
    check(0 <= z < 1, "dominio de log")
    upper = 2*sum(z**i/i for i in range(1, 12, 2))+2*z**13/(13*(1-z*z))
    return F(-(-upper*10**14//1), 10**14)


def constants():
    a, au = log_bounds(450, 360)
    _, b = log_bounds(500, 450)
    _, base = log_bounds(25, 9)
    r = base-1+F(1, 50000)
    e = (a*log_bounds(500, 360)[0]-2*r-b*b/2)/3
    c = F(968*3, 7)
    step = (450-c)/1000
    forbidden = F(0)
    random_upper = upper_log(c/360)**3/6
    tails = {cut: upper_log(c/cut)**2/2 for cut in (400, 414)}
    for j in range(1000):
        v = c+j*step
        p = 3*(968-v)/4
        forbidden += step/v*upper_log((v+step)/(p-3*step/4))
        random_upper += step/v*upper_log(p/360)**2/2
        for cut in tails:
            if p > cut:
                tails[cut] += step/v*upper_log(p/cut)
    good = e-forbidden
    check(good > F(222133, 10**8) and random_upper < F(981, 10**6), "separación")
    holes = F(1, 50000)+3*(good-random_upper)/2
    check(holes > F(1880, 10**6), "huecos")
    print(f"E={float(e):.10f}, prohibidas<={float(forbidden):.10f}, admisibles>={float(good):.10f}")
    print(f"aleatorio <= {float(random_upper):.10f}, huecos >= {float(holes):.10f} (límites)")
    for cut, bound in [(400, 2412), (414, 10031)]:
        left = (good-tails[cut])/2-F(1, 10000)*(1+au**2)
        check(left > F(bound, 10**7), f"resto {cut}")
        print(f"corte {cut}, cola <= {float(tails[cut]):.10f}, resto >= {float(left):.10f}")
    low, high = log_bounds(414, 360)
    triples = (1-high)*low**3/6
    check(triples-F(1, 10000)*(1+high**2) > F(280, 10**6), "triples aislados")
    check(high**2/2 < F(1, 100), "redundancia subbanda")
    tau, eps, ell, delta, z = [F(i, 10000) for i in (110, 1, 120, 5, 9680)]
    cost = z+tau+2*eps+5*ell/3+delta
    f = F(206, 10000)
    check(cost < 1 and z+tau+2*eps+f < 1, "coste de las celdas")
    check(5*f-6*delta+2*F(360, 1000)/3 >= F(34, 100), "exponente de ciclos")
    check(2*ell+F(75, 1000) < 1-2*F(450, 1000), "traslaciones de familias")
    print(f"coste={float(cost):.9f}, margen={float(1-cost):.9f}")
    check(20000 < 2**15 and 30*log_bounds(2, 1)[1] < 30 and 10**6*log_bounds(2, 1)[0] > 11*60000, "muestreo")


def witness():
    n, q = 10**8, 2447
    ps = (1009, 1013, 1019, 1021, 1031, 1033)
    h = (-3, 1, 3, 1, -1, -1)
    x = []
    pos = 10**7
    for p, k in zip(ps, h):
        pos += q*p*k
        x.append(pos)
    check(x[-1] == 10**7 and len(set(x)) == 6, "cierre")
    check((ps[-1]-ps[0])**500*n <= ps[0]**500, "anchura de la celda")
    band = [p for p in range(2, 2501) if p**25 > n**9 and p**125 <= n**53
            and all(p % d for d in range(2, isqrt(p)+1))]
    check(2501**125 > n**53 and set(ps+(q,)) <= set(band), "banda y primalidad")
    chosen = {q: x[0] % q, **{p: x[i] % p for i, p in enumerate(ps)}}
    wanted = {z: {q, ps[i], ps[(i+1) % 6]} for i, z in enumerate(x)}
    for i, p in enumerate(ps):
        for u in ((9, 13) if i % 2 == 0 else (20, 24)):
            for z in (x[i-1], x[i]):
                y = z+u*q*p
                check(y not in wanted and 1 <= y <= n, "traslaciones distintas")
                wanted[y] = {q, p}
    for y in list(wanted)[6:]:
        r = next((p for p in band if ps[-1] < p < q and p not in chosen
                  and all((z-y) % p for z in wanted if z != y)), None)
        check(r is not None, "etiqueta auxiliar")
        chosen[r] = y % r
        wanted[y].add(r)
    for p in band:
        if p not in chosen:
            used = {z % p for z in wanted}
            chosen[p] = next(j for j in range(p) if j not in used)
    for z, labels in wanted.items():
        check(all((q**3*p**4)**125 <= n**363 for p in labels if p != q), "fila permitida")
        check(1 <= z <= n and {p for p in band if z % p == chosen[p]} == labels, "aciertos exactos")
    print("testigo", x, "posiciones", len(wanted))


def finite_sets():
    # Familias de subconjuntos de tamaño >= 2 con intersecciones <= 1.
    for n in range(2, 8):
        blocks = [set(s) for k in range(2, n+1) for s in combinations(range(n), k)]
        for family in combinations(blocks, 3):
            if any(len(s & t) > 1 for s, t in combinations(family, 2)):
                continue
            total = sum(map(len, family))
            check(total**2 <= n*(total+6), "intersecciones de bloques")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    pointwise(6, 4, 2 if args.self_test else 3)
    for t in range(101):
        layers(t)
        for b in range(501):
            pointwise(t, b, 3)
    finite_sets()
    constants()
    witness()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
