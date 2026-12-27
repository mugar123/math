"""B-160. Aritmética racional de la prueba de tres o más cortes y de la barrera."""
import argparse
import sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

C = Q(9, 25)
ALPHA = Q(4301, 10000)
BETA = Q(4599, 10000)
ONE = Q(1)
HALF = Q(1, 2)
SCALE = 10**15
BLOCK = 10_000


class Violation(Exception):
    """Una de las desigualdades del certificado no se cumple."""


def check(ok, message):
    if not ok:
        raise Violation(message)


def enclose(lo, hi):
    check(lo <= hi, "intervalo invertido")
    return Q((SCALE * lo) // 1, SCALE), Q(-((-SCALE * hi) // 1), SCALE)


@lru_cache(maxsize=None)
def log_bounds(x):
    check(isinstance(x, Q) and x >= 1, "dominio de log")
    z = (x - 1) / (x + 1)
    k = 24
    lo = 2 * sum(z**(2*i+1) / (2*i+1) for i in range(k))
    tail = 2 * z**(2*k+1) / ((2*k+1) * (1-z*z))
    return enclose(lo, lo + tail)


@lru_cache(maxsize=None)
def li2_bounds(x):
    check(isinstance(x, Q) and 0 <= x < 1, "dominio de Li2")
    k = 40
    lo = sum(x**i / (i*i) for i in range(1, k+1))
    tail = x**(k+1) / ((k+1)**2 * (1-x))
    return enclose(lo, lo + tail)


def integral(u, v, beta, z=ONE):
    check(0 < u < v and v + beta <= z, "triángulo mal orientado")
    a, b = log_bounds(z/beta)
    c, d = log_bounds(v/u)
    e, f = li2_bounds(v/z)
    g, h = li2_bounds(u/z)
    return enclose(a*c - f + g, b*d - e + h)


def good(i, j):
    return min(i, j) >= 4 and i + j >= 11


def local_weight(a, m, d):
    # Enumeración directa, una subfranja distinta por cada primo intermedio.
    total = 0
    for i in range(1, a + m + 1):
        after = m if i <= a else a + m - i
        for j in range(1, after + d + 1):
            if not good(i, j):
                total += 2 + 2 * (i <= a) + 2 * (j > after)
    return total


def check_two_middle_bands():
    # N=2, sin pasar por la fórmula que separa en subfranjas unitarias.
    for a, m, r, d in product(range(7), repeat=4):
        labels = [0]*a + [1]*m + [2]*r + [3]*d
        cuts = (a, a+m, a+m+r)
        total = -m*(m-1) - r*(r-1)
        for i, u in enumerate(labels, 1):
            if u == 3:
                break
            for j, v in enumerate(labels[cuts[u]:], 1):
                if not good(i, j):
                    total += ((0, 4, 4, 6), (0, 0, 2, 4), (0, 0, 0, 4))[u][v]
        check(total <= local_weight(a, m+r, d), f"refinamiento {(a, m, r, d)}")


def check_local(self_test):
    graph = [(i, j) for j, k in enumerate((6, 6, 6, 6, 5, 4), 1)
             for i in range(1, k+1)]
    check(len(graph) == 33 and not any(good(i, j) for i, j in graph),
          "el diagrama de 33 cruces no separa las afirmaciones")
    check(90*len(graph)+16*24-30-10*12 > 270*11, "prueba de frontera")
    check(local_weight(6, 0, 6) == 18 * 11, "falta la igualdad 6 por 6")
    budget = 17 if self_test else 18
    cases = 0
    for a, m, d in product(range(7), range(11), range(7)):
        cost = local_weight(a, m, d)
        rhs = budget * max(0, a + m + d - 1)
        check(cost <= rhs, f"tabla ({a}, {m}, {d}), {cost} > {rhs}")
        cases += 1
    check(cases == 539, "tabla incompleta")
    # En los tres bordes y en el primer paso exterior.
    for a, m, d in product(range(8), range(12), range(8)):
        for i, x, stop in ((0, a, 6), (1, m, 10), (2, d, 6)):
            if x == stop:
                new = [a, m, d]
                new[i] += 1
                check(local_weight(*new) <= local_weight(a, m, d) + 18,
                      f"incremento en {new}")
    for i, j in product(range(1, 30), repeat=2):
        if good(i, j):
            r = max(4, 11-j)
            check(4 <= r <= min(i, 7) and 4 <= 11-r <= j, "extracción de once")
    check_two_middle_bands()
    print(f"Tabla de rangos, {cases} casos, bordes y 2401 refinamientos comprobados.")


def check_positive():
    a = log_bounds(ALPHA/C)[0]
    m = log_bounds(BETA/ALPHA)[0]
    w = log_bounds(ONE/C)[1] - 1 + Q(1, 50000)
    # N, z, denominador buscado, margen inferior en millonésimas.
    for nsteps, z, den, lower in (
        (2, ONE, 7500, 1876),
        (3, ONE, 5400, 3373),
        (5, Q(999, 1000), 12000, 2321),
        (12, Q(499, 500), 50000, 1117),
        (24, Q(399, 400), 300000, 364),
    ):
        cuts = [ALPHA + (BETA-ALPHA) * j / nsteps for j in range(nsteps+1)]
        check(Q(43, 100) < cuts[0] < cuts[-1] < Q(46, 100) and 2*BETA < z,
              "extremos de las franjas")
        squares = sum(log_bounds(v/u)[1]**2 for u, v in zip(cuts, cuts[1:]))
        margin = (6*integral(C, ALPHA, BETA, z)[0]
                  + 4*integral(ALPHA, BETA, BETA, z)[0]
                  + 4*a*m + m*m - 2*squares - 18*w)
        bound = Q(lower, 10**6)
        check(margin > bound > Q(6 + 4*nsteps, den), f"margen con N={nsteps}")
        print(f"N={nsteps}, z={z}, margen > {lower}/10^6, grupos > n/{den}.")


def barrier_box(lo, hi, a, t):
    # Intervalos exteriores. Cada caja incluye ambos extremos.
    a0, a1 = log_bounds(lo/C)[0], log_bounds(hi/C)[1]
    t0, t1 = log_bounds(HALF/hi)[0], log_bounds(HALF/lo)[1]
    u0, u1 = log_bounds((1-hi)/HALF)[0], log_bounds((1-lo)/HALF)[1]
    j0 = integral(C, lo, ONE-lo)[0]
    j1 = integral(C, hi, ONE-hi)[1]
    v = 10 - a
    degree = [min(a, 10-h) for h in range(1, 7)]
    check(degree.count(a) == v and 0 < t <= v, "perfil del bloque base")
    check(not any(good(i, h) for h, stop in enumerate(degree, 1)
                  for i in range(1, stop+1)), "esquina en el bloque base")
    partial = sum(degree[v:])
    mass0, mass1 = a0*t0/(a*t), a1*t1/(a*t)
    k0 = a0*u0 - mass1*a*(v-t)
    k1 = a1*u1 - mass0*a*(v-t)
    r0 = j0 - mass1*partial
    r1 = j1 - mass0*partial
    y1 = t1*u1
    b = BLOCK
    left = a0*a0 - mass1*a*(a-1) - 2*(k1+r1)/b
    right = t0*t0 - mass1*t*(t-1) - y1*(b-1)/(b*b)
    upper = (mass1*(a+5) + (k1+r1)*(b+2)/(3*b)
             + y1*(b*b+b-1)/b**3 + (a1*a1+t1*t1)/b)
    check(min(k0, r0, left, right) > Q(1, 10000),
          f"residual demasiado pequeño en [{lo}, {hi}]")
    check(upper < Q(215, 10000), f"coste de la ley en [{lo}, {hi}]")
    return upper


def check_linear_identities(a, t):
    # Reconstruir las seis masas y el coste sobre una base de Q^6.
    # No se requiere positividad en los vectores de prueba.
    b = BLOCK
    v = 10 - a
    partial = sum(min(a, 10-h) for h in range(v+1, 7))
    for j in range(6):
        target = [Q(int(i == j)) for i in range(6)]
        aa, at, au, av, tt, tu = target
        base = at/(a*t)
        k = au-base*a*(v-t)
        r = av-base*partial
        left = aa-base*a*(a-1)-2*(k+r)/b
        right = tt-base*t*(t-1)-tu*(b-1)/(b*b)
        # Masa, tamaños de A,T,U,V, cruces AV y TU permitidos.
        blocks = [
            (base, a, t, v-t, 6-v, partial, 0),
            (k/(3*b), 3, 0, b, 0, 0, 0),
            (r/(3*b), 3, 0, 0, b, 3*b, 0),
            (tu/b**3, 0, b, b*b, 0, 0, b**3),
            (left/(b*(b-1)), b, 0, 0, 0, 0, 0),
            (right/(b*(b-1)), 0, b, 0, 0, 0, 0),
        ]
        calc, cost = [Q(0)]*6, Q(0)
        for mass, x, y, z, w, xv, yu in blocks:
            row = (x*(x-1), x*y, x*z, xv, y*(y-1), yu)
            calc = [old + mass*val for old, val in zip(calc, row)]
            cost += mass*(x+y+z+w-1)
        check(calc == target, f"identidad de masas {(a, t, j)}")
        formula = (base*(a+5) + (k+r)*(b+2)/(3*b)
                   + tu*(b*b+b-1)/b**3 + (left+right)/b)
        check(cost == formula, f"identidad de coste {(a, t, j)}")


def check_barrier():
    lower, upper = log_bounds(ONE/C)
    check(Q(215, 10000) < lower-1 <= upper-1 < Q(22, 1000), "pérdida")
    for ratio in (Q(43, 100)/C, HALF/Q(46, 100), Q(54, 100)/HALF,
                  (1-C)/Q(57, 100), ONE/(1-C)):
        check(log_bounds(ratio)[0] > Q(7, 100), "primera masa de franja")
    boxes = 0
    for begin, end, a, t in ((4300, 4410, 5, 4), (4410, 4460, 6, 4),
                              (4460, 4600, 6, 3)):
        check_linear_identities(a, t)
        for k in range(begin, end):
            barrier_box(Q(k, 10000), Q(k+1, 10000), a, t)
            boxes += 1
    check(boxes == 300, "faltan tramos del parámetro b")
    print(f"Barrera para b fijo, {boxes} intervalos cerrados comprobados.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="rebajar 18 a 17 para que falle la tabla")
    args = parser.parse_args()
    try:
        check_local(args.self_test)
        check_positive()
        check_barrier()
    except Violation as exc:
        print(f"VIOLATION: {exc}", file=sys.stderr)
        return 10
    print("CONTROL_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
