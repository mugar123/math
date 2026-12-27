"""B-215. Control independiente con probabilidades exactas y libros óptimos."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import sys


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def row(n, q, j):
    return sum(1 << x for x in range(j or q, n+1, q))


def survivors(n, primes):
    masks = [(2 << n)-2]
    for p in primes:
        masks = [z & ~row(n, p, a) for z in masks for a in range(p)]
    return masks


def tail(m, w, k):
    return sum(comb(m, i)*w**i*(1-w)**(m-i) for i in range(max(k, 0), m+1))


def rate(m, w, k):
    # exp(-m D(k/m || w)), con 0^0 = 1.
    left = (m*w/k)**k if k else 1
    right = (m*(1-w)/(m-k))**(m-k) if k < m else 1
    return left*right


def binomials():
    tested = 0
    for m in range(1, 23):
        for w in (F(1, 11), F(1, 3), F(1, 2), F(4, 5), F(1)):
            for k in range(m+1):
                mass = tail(m, w, k)
                if k <= m*w:
                    check((m+1)*mass >= 1, "moda", m, w, k)
                else:
                    value = rate(m, w, k)
                    check(mass <= value <= (m+1)*mass, "tipo", m, w, k)
                tested += 1
    # r(m/log n, 1/h) alcanza uno justamente en n=h^m.
    # Probamos la malla i/M para M=m+1 sin evaluar logaritmos.
    borders = 0
    for h, m, delta in product((2, 3, 5), range(2, 18), (-1, 0, 1)):
        n, M = h**m+delta, m+1
        bounds = [n**M*rate(M, F(1, h), i)**m
                  for i in range((M+h-1)//h, M+1)]
        check(all(a > b for a, b in zip(bounds, bounds[1:])), "orden", h, m, n)
        check((bounds[-1] >= 1) == (delta >= 0), "transición", h, m, n)
        check((bounds[-1] == 1) == (delta == 0), "igualdad", h, m, n)
        borders += 1
    return tested, borders


def increasing_pairs():
    n, primes = 60, (11, 13)
    free = survivors(n, primes)
    w = prod(1-F(1, p) for p in primes)
    a = row(n, 17, 1)
    count = exceptional = common = positive = 0
    for q, j in [(17, 2), (17, 4), (19, 1), (19, 5), (23, 1), (59, 1)]:
        b = row(n, q, j)
        h = (a & b).bit_count()
        check(h <= 1, "geometría", q, j)
        common += h
        sites = [x for x in range(1, n+1) if ((a | b) >> x) & 1]
        k = len(sites)
        factor = F(1)
        for p in primes:
            check(k < p, "número de sitios", p, k)
            if len({x % p for x in sites}) < k:
                tv = F(k, p)
                exceptional += 1
            else:
                tv = F(k, p)*(1-(1-F(1, p))**(k-1))
            factor *= 1 + tv/(1-F(k, p))
        xlen, ylen = a.bit_count(), b.bit_count()
        counts = [((a & z).bit_count(), (b & z).bit_count()) for z in free]
        for i, t in product(range(xlen+2), range(ylen+2)):
            actual = F(sum(x >= i and y >= t for x, y in counts), len(free))
            independent = sum(w**s*(1-w)**(h-s)
                              * tail(xlen-h, w, i-s)*tail(ylen-h, w, t-s)
                              for s in range(h+1))
            separate = tail(xlen, w, i)*tail(ylen, w, t)
            check(w**h*independent <= separate, "punto compartido", q, j, i, t)
            check(independent <= factor*actual and actual <= factor*independent,
                  "sustitución", q, j, i, t, actual, independent)
            positive += int(independent > separate)
            count += 1
    check(0 < exceptional < 12 and 0 < common < 6 and positive > 0,
          "faltan casos en el contraste doble")
    return count, exceptional, common, positive


def collisions(mutate):
    # En los dos tamaños P es la banda completa con u=2/5.
    # Se estresa (5) incluso para pares que se descartarían por s pequeño.
    tests = active = omitted = 0
    witness = None
    for n, high in ((60, (59, 53, 31, 23, 19, 17)), (67, (37, 31, 23, 19, 17))):
        free = survivors(n, (7, 11, 13))
        total = len(free)
        for slack in (0, 1):
            histories = {}
            means = {}
            for q in high:
                s = n % q
                long_rows = [row(n, q, i) for i in range(1, s+1)]
                threshold = n//q+1-slack
                seq = []
                for z in free:
                    hits = [a for a in long_rows if (a & z).bit_count() >= threshold]
                    seq.append((len(hits), sum(hits)))
                mu = F(sum(c for c, _ in seq), total)
                check(mu > 0, "sin éxitos", n, q, slack)
                variance = F(sum(c*c for c, _ in seq), total)-mu*mu
                losses = sum(2*c < mu for c, _ in seq)
                check(losses*mu*mu <= 4*total*variance, "segundo momento", n, q)
                omitted += losses
                histories[q] = [(c, a, 2*c >= mu) for c, a in seq]
                # Mutación: hacer pasar las q filas por largas en el denominador.
                means[q] = mu*F(q, s) if mutate else mu
            for q, r in combinations(high, 2):
                weighted = [F(0)]*(n+1)
                potential = [0]*(n+1)
                for (a, u, keep), (b, v, use) in zip(histories[q], histories[r]):
                    both = u & v
                    while both:
                        bit = both & -both
                        x = bit.bit_length()-1
                        potential[x] += 1
                        if keep and use:
                            weighted[x] += F(1, a*b)
                        both ^= bit
                for x in range(1, n+1):
                    prob = weighted[x]/total
                    bound = 4*potential[x]/(total*means[q]*means[r])
                    check(prob <= bound, "filas largas", n, q, r, x, prob, ">", bound)
                    if (n, q, r, x, slack) == (60, 59, 53, 1, 0):
                        witness = str(prob)
                        check(prob*q*r > 100, "escasez insuficiente", prob)
                    tests += 1
                    active += int(prob > 0)
    check(witness is not None and omitted > 0 and active > 0, "casos truncados")
    return tests, active, omitted, witness


def books(n):
    # u=1/4, P={2,3}, todas las clases de todos los primos en Q.
    free = survivors(n, (2, 3))
    high = (5, 7) if n < 11 else (5, 7, 11)
    words = [0]
    for q in high:
        words = [a | row(n, q, z) for a in words for z in range(q)]
    scores = {tuple((u & f).bit_count() for f in free) for u in words}
    # Óptimo con un único mensaje en cualquier subconjunto de etiquetas.
    opt = [max(sum(s[i] for i in range(6) if (mask >> i) & 1) for s in scores)
           for mask in range(64)]
    values = [opt[-1]]
    for _ in range(3):
        # El primer bit divide los prefijos en dos fibras arbitrarias.
        opt = [max(opt[t]+opt[t ^ mask] for t in range(64) if t & mask == t)
               for mask in range(64)]
        values.append(opt[-1])
    check(values[0] == 2*max(w.bit_count() for w in words), "libro ciego", n)
    check(values[1] == max(sum(map(max, a, b)) for a, b in product(scores, repeat=2)),
          "doble enumeración", n)
    check(values[3] == sum(map(max, zip(*scores))), "libro completo", n)
    for visible, hidden in ((2, 3), (3, 2)):
        gain = 0
        for z in range(visible):
            chosen = max(words, key=lambda a: (a & ~row(n, visible, z)).bit_count())
            base = chosen & ~row(n, visible, z)
            actual = sum((base & ~row(n, hidden, j)).bit_count() for j in range(hidden))
            check(actual == (hidden-1)*base.bit_count(), "borrado", n, visible)
            gain += actual
        check(values[0] <= gain <= values[(visible-1).bit_length()], "prefijo", n)
    check(values == sorted(values) and values[0] < values[-1], "cuantificadores", n)
    return values


def main():
    pairs = collisions("--self-test" in sys.argv)
    table = [books(n) for n in range(8, 13)]
    check(any(len(set(values)) == 4 for values in table), "sin transiciones estrictas")
    print("CONTROL_OK colisiones", pairs, "sustitución", increasing_pairs(),
          "binomiales", binomials(), "libros por seis prefijos", table)


if __name__ == "__main__":
    main()
