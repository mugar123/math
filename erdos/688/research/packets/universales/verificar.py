"""B-75. Controles finitos exactos. La opción --self-test planta una falsa independencia."""
from fractions import Fraction as F
from itertools import product
from math import factorial
import sys


def need(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def threshold():
    z = F(8, 17)  # (25/9 - 1)/(25/9 + 1)
    m = 24
    lo = 2*sum(z**(2*j+1)/(2*j+1) for j in range(m))
    hi = lo + 2*z**(2*m+1)/((2*m+1)*(1-z*z))
    a, b = F(21908193, 10**9), F(21908194, 10**9)

    def test(t, order, base):
        e = sum((-t)**j/factorial(j) for j in range(order+1))
        return (1+t)*(e-F(1, 50000))+t-base

    left, right = test(a, 10, lo), test(b, 9, hi)
    need(left < 0 < right, "acotación de la raíz")
    need(b < lo*F(21444, 10**6), "fracción de coincidencias")
    print("raíz", float(a), float(b), "márgenes", float(-left), float(right),
          "cambio mínimo", float(1-b/lo))


def g(beta, d):
    return (1-(1-beta)**d)/beta


def samples(negative):
    # Cada segmento válido tiene paso primo y longitud inferior a 5.
    seg = [range(1, 9, 2), range(1, 13, 3), range(2, 16, 7), range(8, 16, 2)]
    if negative:
        seg[0] = range(1, 17, 5)
    I = set(range(1, 17))
    Wlist = [I]+[{x for x in I if x % 3 != a} for a in range(3)]
    cases = 0
    for p, r, W, cap, beta in product([5, 11], range(11), Wlist, [1, 2, 4], [F(1, 4), F(2, 3)]):
        if r >= p:
            continue
        row = sorted(x for x in W if x % p == r)
        ids = [[i for i, S in enumerate(seg) if x in S] for x in row]
        expected = [1-(1-beta)**min(len(v), cap) for v in ids]
        mean, second, union = F(0), F(0), F(0)
        for mask in product([0, 1], repeat=len(seg)):
            prob = beta**sum(mask)*(1-beta)**mask.count(0)
            a = sum(any(mask[i] for i in v[:cap]) for v in ids)
            u = sum(any(mask[i] for i in v) for v in ids)
            need(a <= u, "dominación por unión")
            mean += prob*a
            second += prob*a*a
            union += prob*u
        need(mean == sum(expected), "esperanza truncada")
        need(union == beta*sum(g(beta, len(v)) for v in ids), "esperanza total")
        need(second-mean**2 == sum(t*(1-t) for t in expected),
             f"varianza sin covarianzas p={p} r={r} fila={row} tope={cap}")
        cases += 1
    print("muestras y varianza", cases)


def chain():
    # Todas las asignaciones de una fecha de borrado (o supervivencia) a tres puntos.
    bs = [F(1, 5), F(1, 3), F(1, 2)]
    ss = [F(1, 3), F(1, 6), F(1, 4)]
    rho = F(1)
    for s in ss:
        rho *= 1-s
    cases = 0
    for D, dates, cap in product(product(range(4), repeat=3), product(range(4), repeat=3), [1, 2]):
        cost, tail, final = sum(D), sum(max(d-cap, 0) for d in D), sum(
            d > 0 and j == 3 for d, j in zip(D, dates))
        err = F(0)
        for i, (b, s) in enumerate(zip(bs, ss)):
            before = sum(g(b, min(d, cap)) for d, j in zip(D, dates) if j >= i)
            spent = sum(g(b, d) for d, j in zip(D, dates) if j == i)
            err += max(0, s*before-spent)
        need((1+sum(ss))*final <= cost+err, "suma sin multiplicidad")
        need(final <= rho*cost+(1-rho)*tail+err, "transferencia exponencial")
        cases += 1
    print("cadenas", cases)


def quantifiers():
    # Para cada elección completa y cada retención, evaluar la implicación simultánea.
    primes = (5, 7)
    n = 9
    tests = []
    for bits in product([0, 1], repeat=n):
        rows = [[p*sum(bits[x-1] for x in range(1, n+1) if x % p == a)
                 for a in range(p)] for p in primes]
        for t in range(n+1):
            bad = [{i for i, v in enumerate(row) if v < t} for row in rows]
            if sum(F(len(z), p) for z, p in zip(bad, primes)) <= F(1, 3):
                tests.append((bad, rows, t))
    count = 0
    for residues in product(range(5), range(7)):
        for bad, rows, t in tests:
            for chosen in ((), (0,), (1,), (0, 1)):
                misses = sum(residues[i] in bad[i] for i in chosen)
                hits = sum(F(rows[i][residues[i]], primes[i]) for i in chosen)
                need(hits >= t*(sum(F(1, primes[i]) for i in chosen)-F(misses, 5)),
                     "déficit para retención adaptativa")
                count += 1
    print("pruebas y retenciones", count)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    samples(bool(sys.argv[1:]))
    threshold()
    chain()
    quantifiers()
    print("CONTROL_OK")
