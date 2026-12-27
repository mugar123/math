"""Pruebas exactas de fases, ciclos de cuatro, bordes y optimización de B-275."""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, prod
import sys


class Violation(Exception):
    pass


def check(ok, *message):
    if not ok:
        raise Violation(*message)


def triangle(length, layers):
    d = {0: 1}
    for _ in range(layers):
        a = {}
        for j, mass in d.items():
            for i in range(1 - length, length):
                a[i + j] = a.get(i + j, 0) + mass * (length - abs(i))
        d = a
    check(sum(d.values()) == length ** (2 * layers), "masa triangular")
    check(all(d[j] == d[-j] for j in d), "simetría")
    return d


def cycle_test():
    primes = (5, 7, 11, 13)
    # Hay dos tablas distintas, una para filas y otra para columnas.
    row = dict(zip(primes, (1, 0, 8, 10)))
    col = dict(zip(primes, (3, 5, 1, 3)))
    kernel = triangle(4, 2)
    mass = sum(kernel.values())
    m = prod(primes)
    tuples = [(p, q, r, l) for p, q, r, l in product(primes, repeat=4)
              if p != q and q != r and r != l and l != p]
    residues = {}
    for p, q in permutations(primes, 2):
        residues[p, q], = [j for j in range(p*q)
                           if j % p == row[p] and j % q == col[q]]
    distinct, repeat, times = 0, 0, 0
    for t in range(-9, 185):
        a = {(p, p): 0 for p in primes}
        for (p, q), z in residues.items():
            x = sum(w for j, w in kernel.items()
                    if (t-j) % p == row[p] and (t-j) % q == col[q])
            y = sum(kernel.get(t-z-k*p*q, 0) for k in range(-3, 8))
            check(x == y, "intersección periódica", t, p, q, x, y)
            a[p, q] = p*q*x - mass
        # traza multiplicada por (producto de primos)^4 * masa^4.
        trace = sum((m//p)*(m//r)*sum((m//q)*a[p, q]*a[r, q] for q in primes)**2
                    for p in primes for r in primes)
        two = [0, 0]
        for p, q, r, l in tuples:
            term = a[p, q]*a[r, q]*a[r, l]*a[p, l] * (m**4//(p*q*r*l))
            two[int(p == r or q == l)] += term
        check(trace == sum(two) and trace >= 0, "traza", t, trace, two)
        distinct += two[0]
        repeat += two[1]
        times += 1
    check(repeat > 0 and distinct != 0, "dos tipos de ciclos")
    hlist = (-3, -2, -1, 1, 2, 3)
    count, close, best, exact = 0, 0, m, 0
    for p, q, r, l in permutations(primes):
        for h1, h2, h3, h4 in product(hlist, repeat=4):
            z = h2*l + h3*q
            linear = r*(h1*l + h4*q) + p*z
            brute = (h1*m//(p*q) + h2*m//(q*r)
                     + h3*m//(r*l) + h4*m//(l*p))
            check(z and linear == brute, "frecuencia del ciclo", p, z, linear, brute)
            count += 1
            close += int(101*abs(linear) <= m)
            if linear:
                best = min(best, abs(linear))
            else:
                exact += 1
    check(0 < exact < close and best == 1, "resonancias próximas", close, best)
    return times, len(tuples), count, close, best, exact, distinct, repeat


def representations():
    levels, maxcount = 0, 0
    for q0, s0 in ((8, 8), (16, 8), (8, 32), (32, 16)):
        for i, j in product(range(-7, 8), repeat=2):
            if i*j == 0:
                continue
            d = gcd(i, j)
            buckets = {}
            for q in range(q0+1, 2*q0+1):
                for l in range(s0+1, 2*s0+1):
                    z = i*l + j*q
                    if z:
                        buckets[z] = buckets.get(z, 0)+1
            limit = 1+min((q0-1)*d//abs(i), (s0-1)*d//abs(j))
            check(max(buckets.values()) <= limit, "representación", i, j, q0, s0)
            maxcount = max(maxcount, max(buckets.values()))
            levels += len(buckets)
    return levels, maxcount


def phases(mutate):
    n = 288
    interval = range(1, n+1)
    lo, hi = (7, 11, 13), (5, 17, 19, 2)
    low = [sum(x % q == 0 for q in lo) for x in interval]
    active = [x for x in interval if low[x-1] >= 2]
    check(max(low) == 2 and len(active)*36 == n, "normalización", active)
    kernel = triangle(8, 2)
    mass = sum(kernel.values())
    times = range(1-16, n+17)
    minima, energies, moving, adjacent = [], [], [], []
    for p in hi:
        costs = [sum(x % p == a and low[x-1] > 0 for x in interval) for a in range(p)]
        minima.append(min(costs))
        table = []
        for a in range(p):
            sites = [x for x in active if x % p == a]
            values = [6*p*sum(kernel.get(t-x, 0) for x in sites) for t in times]
            # Coeficiente real tras sumar todas las raíces, incluido el índice cero.
            roots = sum(6*(p if (x-a) % p == 0 else 0) for x in active)
            check(sum(values) == mass*roots, "centros y bordes", p, a)
            table.append(values)
            mixed = sum(2*sum(w*kernel.get(x+j-y, 0) for j, w in kernel.items())
                        for x in sites for y in sites if x < y)
            diag = len(sites)*sum(w*w for w in kernel.values())
            check(sum(v*v for v in values) == 36*p*p*(diag+mixed),
                  "dos sitios distintos", p, a)
            if sites:
                adjacent.append((p, a, mixed))
        fixed = max(sum(y*y for y in values) for values in table)
        free = sum(max(y*y for y in column) for column in zip(*table))
        chosen = free if mutate else fixed
        check(any(sum(y*y for y in values) == chosen for values in table),
              "el residuo depende del tramo", p, chosen, fixed)
        check(fixed < free, "separación estricta", p)
        energies.append(str(F(fixed, n*mass*mass)))
        moving.append(str(F(free, n*mass*mass)))
    check(sum(t[2] for t in adjacent) > 0, "sin producto desplazado")
    all_cost, least_loss = n, n
    for choice in product(*(range(p) for p in hi)):
        vals = [0]*n
        for p, a in zip(hi, choice):
            for x in range(a or p, n+1, p):
                vals[x-1] += 1
        cost = sum(i for i, j in zip(vals, low) if j)
        loss = sum(max(0, i+j-1) for i, j in zip(vals, low))
        err = sum((i-j)**2-i-j for i, j in zip(vals, low))
        check(cost <= loss and 2*loss <= 6*cost+err, "coste conjunto", choice)
        all_cost, least_loss = min(all_cost, cost), min(least_loss, loss)
    check(all_cost == sum(minima), "separación de mínimos", minima, all_cost)
    return active, energies, moving, all_cost, least_loss


def integers():
    equal = 0
    for i, j in product(range(35), repeat=2):
        gap = 6*i*int(j > 0)+(i-j)**2-i-j-2*max(0, i+j-1)
        check(gap >= 0, "factor tres", i, j)
        if j:
            check(gap == (j-i-1)*(j-i-2), "holgura entera", i, j)
        equal += int(gap == 0)
    # Incidencias abstractas de dos colores con primeros y segundos momentos fijos.
    for k in range(1, 21):
        n = 100*k*(k+1)
        points = {(k, k+1): 1, (2, 0): k,
                  (1, 0): n//10-3*k, (0, 1): n//10-k-1}
        points[0, 0] = n-sum(points.values())
        check(min(points.values()) >= 0, "modelo negativo")
        def total(f):
            return sum(c*f(i, j) for (i, j), c in points.items())
        check(total(lambda i, j: i) == total(lambda i, j: j) == n//10,
              "primeros momentos")
        check(total(lambda i, j: i*(i-1)) == total(lambda i, j: j*(j-1))
              == total(lambda i, j: i*j) == n//100, "segundos momentos")
        check(total(lambda i, j: max(0, i+j-1)) == 3*total(lambda i, j: i*int(j>0)),
              "factor límite")
    return equal, k


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    try:
        p = phases(len(sys.argv) > 1)
        print("CONTROL_OK centros", p, "ciclos", cycle_test(),
              "niveles", representations(), "enteros", integers())
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
