"""Controles exactos de las fases, los cambios de índice y los pesos de B-298."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import sys


class Violation(Exception):
    pass


def require(result, *context):
    if not result:
        raise Violation(" ".join(map(str, context)))


def crt(moduli, residues):
    d = prod(moduli)
    return sum((d // p) * pow(d // p, -1, p) * x
               for p, x in zip(moduli, residues)) % d


def reduce_roots(terms, primes):
    # Descomponer una raíz de orden D en las tres raíces de órdenes primos.
    d = prod(primes)
    inv = [pow(d // p, -1, p) for p in primes]
    acc = Counter()
    for a, coefficient in terms.items():
        indices = []
        sign = 1
        for p, b in zip(primes, inv):
            c = a * b % p
            if c == p - 1:
                indices.append(range(p - 1))
                sign *= -1
            else:
                indices.append([c])
        for powers in product(*indices):
            acc[powers] += sign * coefficient
    return {k: v for k, v in acc.items() if v}


def triangular(mutant):
    # Periodizar W(a_p+p k) con periodo H en k. Multiplicar la entrada
    # del Gram por D^2. El segundo cálculo usa el representante triple.
    checked = Counter()
    ps = (3, 5, 7)
    p, q, r = ps
    H = q * r
    D = p * H
    for n, (a, b, c) in product((26, 34, 36, 70, 104, 106),
                                ((1, 2, 4), (3, 5, 7), (3, 1, 1), (2, 5, 6))):
        x0 = crt(ps, (a, b, c))
        cq = (b - a) * pow(p, -1, q) % q
        cr = (c - a) * pow(p, -1, r) % r
        for h, j in product(range(1, q), range(1, r)):
            u = j * q - h * r
            z = (u + H // 2) % H - H // 2
            checked["centrado"] += (u != z)
            checked["fuera" if n * abs(z) >= D else "dentro"] += 1
            direct = Counter()
            for k in range(H):
                phase = p * (j * q * (k - cr) - h * r * (k - cq))
                for f in range(-(D // n), D // n + 1):
                    direct[(phase + f * (p * k + a - n // 2)) % D] += D - n * abs(f)
            exponent = z * (n // 2 - x0)
            if mutant:
                exponent *= -1
            predicted = {exponent % D: H * max(0, D - n * abs(z))}
            require(reduce_roots(direct, ps) == reduce_roots(predicted, ps),
                    "fase de (21)", n, a, b, c, h, j, z)
    require(min(checked["centrado"], checked["dentro"], checked["fuera"]) > 0,
            "régimen de frecuencias", checked)
    return tuple(sorted(checked.items()))

def real_rows():
    p_set = (5, 7, 11)
    q_set = (13, 17, 19)
    q_product = prod(q_set)
    s = sum(q_product // q for q in q_set)
    n = 433
    M = n // max(q_set)
    stats = Counter()
    for test in range(10):
        center = n // 2
        a = {r: ((center if test == 0 else test * r * r + test**2 + r // 2 * test) - 1)
             % r + 1 for r in p_set + q_set}
        if test == 1:
            a = {r: r for r in a}
        total = [0] * M
        hidden = [0] * M
        used = [0] * M
        waste = sum(max(0, sum(x % r == a[r] % r for r in a) - 1)
                    for x in range(1, n + 1))
        for p in p_set:
            c = {q: (a[q] - a[p]) * pow(p, -1, q) % q for q in q_set}
            for k, x in enumerate(range(a[p], n + 1, p)):
                hits = []
                for t in range(M):
                    y = x - p * t
                    value = sum((y - a[q]) % q == 0 for q in q_set)
                    from_rows = sum((k - t - c[q]) % q == 0 for q in q_set)
                    require(value == from_rows, "cambio de coordenada", p, k, t, c)
                    hits.append(value)
                    stats["fuera de I"] += (y <= 0)
                    if test == 0:
                        if y == center:
                            total[t] += (value * q_product - s)**2
                        if not 0 <= (x - center) // p < M:
                            require(value <= 1, "centro fuera del tramo", p, k, t)
                            hidden[t] += (value * q_product - s)**2
                            stats["retenidas"] += 1
                if k < M - 1:
                    continue
                stats["filas"] += 1
                for t, d in enumerate(hits):
                    used[t] += int(d > 0)
                pairing = sum(d * q_product - s for d in hits if d)
                bound = F(q_product - s, q_product) * (M * s - q_product * len(q_set))
                require(pairing >= bound > 0, "testigo por incidencia", p, x, pairing, bound)
        require(max(used) <= waste, "pérdida y soporte", used, waste)
        if test == 0:
            require(min(total) > 0 and max(hidden) <= n * q_product**2,
                    "retirada de los centros", total, hidden)
    return tuple(sorted(stats.items()))

def partition():
    # Identidad cuadrática de (16) y recuperación de todos los pares.
    # El peso es libre en las cuatro filas. Se permite una columna repetida.
    v = [3, -1, 0, 3, 5, -2, 1, -3]
    y = [2, -3, 8, 0, 0, 1, -6, -2]
    count, nonzero = 0, 0
    for shifts in ((0, 1, 3, 5), (1, 1, 3, 3), (0, 2, 5, 6)):
        idx = range(len(shifts))
        rows = range(4)
        V = [[v[k - t] for t in shifts] for k in rows]
        Y = [[y[k - t] for t in shifts] for k in rows]
        for bits in product(range(3), repeat=len(rows)):
            h = [[sum(bits[k] * V[k][i] * Y[k][j] for k in rows)
                  for j in idx] for i in idx]
            full = sum(h[i][j]**2 for i in idx for j in idx if i != j)
            nonzero += (full != 0)
            mean = 0
            for cut in product(range(2), repeat=len(idx)):
                left = [i for i in idx if cut[i]]
                right = [j for j in idx if not cut[j]]
                direct = sum(h[i][j]**2 for i in left for j in right)
                form = sum(bits[k] * bits[l] *
                           sum(V[k][i] * V[l][i] for i in left) *
                           sum(Y[k][j] * Y[l][j] for j in right)
                           for k in rows for l in rows)
                require(form == direct, "forma de (16)", shifts, bits, cut)
                mean += form
                count += 1
            require(4 * mean == full * 2**len(idx), "corte orientado", bits)
    require(nonzero > 0, "particiones triviales", nonzero)
    return count, nonzero


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    print("CONTROL_OK", triangular(bool(sys.argv[1:])), real_rows(), partition())


if __name__ == "__main__":
    try:
        main()
    except Violation as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10)
