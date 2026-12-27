"""B-212. Ensayo del orquestador sobre configuraciones pequeñas."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def rows(n, q):
    return [tuple(range(z or q, n+1, q)) for z in range(q)]


def score(row, primes, labels):
    return sum(all(x % p != r for p, r in zip(primes, labels)) for x in row)


def joint(first, second, primes, mutate):
    value = F(1)
    corrections = 0
    for p in primes:
        left = {x % p for x in first}
        right = {x % p for x in second}
        check(len(left) == len(first) and len(right) == len(second), "inyección", p)
        c = len(left & right)
        corrections += c
        check(c == sum((x-y) % p == 0 for x in first for y in second), "parejas", p)
        value *= 1-F(len(first)+len(second)-(0 if mutate else c), p)
    check(corrections <= 3*len(first)*len(second), "divisores")
    return value


def trial(n, low, high, q, mutate):
    # Se recorre una subfamilia de la franja alta, con un primo propio y otro visible.
    other = tuple(p for p in high if p != q)
    primes = low+other
    menu = rows(n, q)
    m = n//q
    check(max(map(len, menu)) <= min(primes), "longitud")
    status = []
    means = [dict() for _ in range(1 << len(low))]
    total_best = 0
    for a in product(*(range(p) for p in primes)):
        gains = [score(row, primes, a) for row in menu]
        total_best += max(gains)
        status.append(tuple(x == len(row) for x, row in zip(gains, menu)))
        for mask, part in enumerate(means):
            view = tuple(v for i, v in enumerate(a) if i >= len(low) or (mask >> i)&1)
            totals = part.setdefault(view, [0]*q)
            for i, g in enumerate(gains):
                totals[i] += g
    count = prod(primes)
    check(count == len(status), "configuraciones")
    for i, r in enumerate(menu):
        pr = prod(1-F(len(r), p) for p in primes)
        check(pr == F(sum(x[i] for x in status), count), "vacía", q, i)
    for i, j in combinations(range(q), 2):
        actual = F(sum(x[i] and x[j] for x in status), count)
        check(actual == joint(menu[i], menu[j], primes, mutate),
              "residuos compartidos entre clases", q, i, j, actual)
    # El máximo condicionado se calcula después de sumar por fibra de observación.
    expected = []
    for mask, part in enumerate(means):
        opt = F(sum(max(t) for t in part.values()), count)
        cap = prod(1-F(1, p) for i, p in enumerate(low) if not ((mask >> i)&1))
        check(opt <= (m+1)*cap, "óptimo condicionado", mask)
        expected.append(opt)
    best = F(total_best, count)
    check(expected[0] < best == expected[-1], "revelación completa o vacía")
    for rate in (F(0), F(1, 100), F(1, 3), F(1)):
        value = sum(y*rate**i.bit_count()*(1-rate)**(len(low)-i.bit_count())
                    for i, y in enumerate(expected))
        independent = prod(1-(1-rate)/p for p in low)
        correlated = rate+(1-rate)*prod(1-F(1, p) for p in low)
        check(value <= (m+1)*independent <= (m+1)*correlated, "mezclas")
    return count, str(best-expected[0])


def main():
    mutate = "--self-test" in sys.argv
    out = [trial(101, (5, 7), (23, 29), q, mutate) for q in (23, 29)]
    for n, q in [(13, 13), (13, 11), (11, 7)]:
        check(min(map(len, rows(n, q))) == 1, "mínimo")
        check(max(map(len, rows(n, q))) == (1 if n == q else 2), "máximo")
    print("CONTROL_OK", out, "restos 0 y positivos")


if __name__ == "__main__":
    main()
