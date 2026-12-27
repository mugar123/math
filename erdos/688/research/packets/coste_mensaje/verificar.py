"""B-215. Prefijo congelado, un bit y ley de borrado por enumeración."""
from itertools import combinations, product
from math import isqrt, log
from fractions import Fraction as F
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def primes(n):
    return [p for p in range(2, n+1) if all(p % i for i in range(2, isqrt(p)+1))]


def rounding(mutate):
    cases = 0
    for n in list(range(5, 245))+[331, 1001, 2376, 3317, 10007, 10473]:
        p = primes(n)
        L = log(n)
        k = int(L)
        high = [q for q in p if n/L < q]
        actual = sum((n+q-1)//q for q in high)
        floors = sum(sum(j*q <= n for q in high) for j in range(1, k+1))
        divisors = sum(n % q == 0 for q in high)
        predicted = floors+len(high)-(0 if mutate else divisors)
        check(predicted == actual, "redondeo", n, predicted, actual)
        check(divisors <= 1, "divisores", n)
        cases += 1
    return cases


def rows(n, q):
    return [sum(1 << (x-1) for x in range(1, n+1) if x % q == a) for a in range(q)]


def solve(n, p, h, q, r):
    # Dos primos en cada familia, en vez de exigir todas las etiquetas de la banda.
    check(p < h <= n/log(n) < q < r <= n < q*r, "bandas", n)
    check(all(k in primes(n) for k in (p, h, q, r)), "primos", n)
    P, H, Q, R = [rows(n, i) for i in (p, h, q, r)]
    base = (1 << n)-1
    free = [base ^ (i | j) for i, j in product(P, H)]
    # Cada palabra se puntúa contra cada configuración del prefijo.
    pairs = list(product(Q, R))
    unions = [a | b for a, b in pairs]
    scores = [[(u & z).bit_count() for z in free] for u in unions]
    by_label = list(zip(*scores))
    best = [max(col) for col in by_label]
    full = sum(best)
    partial = sum(max((u & ~i).bit_count() for u in unions) for i in P)
    zero = max(map(sum, scores))
    check(zero == (p-1)*(h-1)*max(map(int.bit_count, unions)), "sin mensaje")
    check(full >= (h-1)*partial >= zero, "valores anidados")
    for u, row in zip(unions, scores):
        for i, mask in enumerate(P):
            check(sum(row[i*h:(i+1)*h]) == (h-1)*(u & ~mask).bit_count(), "esperanza")
        check(sum(row) == (p-1)*(h-1)*u.bit_count(), "esperanza total")
    # Una pareja de palabras. Verificar la maximización de las dos por distancia.
    relevant = sorted(set(map(tuple, scores)))
    one = zero
    for a, b in combinations(relevant, 2):
        raised = sum((x+y+abs(x-y))//2 for x, y in zip(a, b))
        one = max(one, raised)
    check(zero <= one <= full, "libros")
    # Cada intersección se descuenta una sola vez. Una fila óptima por
    # separado en cada primo puede contar dos veces el mismo punto.
    joint_loss = 0
    collisions = 0
    for z, col, optimum in zip(free, by_label, best):
        left = [(z & a).bit_count() for a in Q]
        right = [(z & b).bit_count() for b in R]
        joint_loss += max(left)+max(right)-optimum
        for (i, j), (a, b), value in zip(product(range(q), range(r)), pairs, col):
            meet = (a & b & z).bit_count()
            check(meet <= 1 and value+meet == left[i]+right[j], "unión")
            collisions += meet
    check(collisions == n*(p-1)*(h-1), "choques totales")
    print("n", n, "P", p, h, "Q", q, r, "medias",
          *(str(F(v, p*h)) for v in (zero, one, full, joint_loss)))
    return int(zero < one < full), joint_loss, len(unions)*len(free)


def check_overlap():
    # Las dos familias comparten el primer punto. Condicionar a su estado.
    total = 0
    for w in (F(1, 7), F(2, 5), F(7, 8), F(1)):
        law = [(sum(row[:4]), row[0]+sum(row[4:]),
                w**sum(row)*(1-w)**(7-sum(row))) for row in product((0, 1), repeat=7)]
        for i, j in product(range(5), repeat=2):
            x = sum(t for a, b, t in law if a >= i)
            y = sum(t for a, b, t in law if b >= j)
            z = sum(t for a, b, t in law if a >= i and b >= j)
            check(x*y <= z and w*z <= x*y, "sitio compartido", w, i, j)
            total += 1
    return total


def main():
    cnt = rounding("--self-test" in sys.argv)
    cases = [(23, 3, 5, 11, 13), (31, 5, 7, 11, 13), (37, 5, 7, 11, 13),
             (41, 5, 7, 13, 17), (47, 5, 7, 13, 17), (53, 5, 7, 17, 19)]
    result = [solve(*case) for case in cases]
    strict, losses, count = [sum(t) for t in zip(*result)]
    check(strict > 0 and losses > 0, "sensibilidad", strict, losses)
    print("CONTROL_OK", cnt, "redondeos", check_overlap(), "umbrales",
          strict, "libros estrictos", losses, "duplicados inevitables", count, "puntuaciones")


if __name__ == "__main__":
    main()
