"""C-24. Ensayos finitos de ventanas, factorización y capacidad."""
import sys
from fractions import Fraction as F
from math import isqrt


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def factors(m):
    result = []
    for p in range(2, isqrt(m) + 1):
        while m % p == 0:
            result.append(p)
            m //= p
    if m > 1:
        result.append(m)
    return result


def parity(test):
    count = 0
    for n in range(21, 64):
        for a in list(range(2*n+1)) + [n*n, n*n+1]:
            for sign in (-1, 1):
                b = -a if sign == 1 else a+n+1
                distances = [sign*(i-b) for i in range(1, n+1)]
                check(sorted(distances) == list(range(a+1, a+n+1)), n, a, sign)
                odd = [m for m in distances if m % 2]
                for p in range(n//4+1, n+1):
                    if factors(p) != [p]:
                        continue
                    cap = 1 if test or 2*p > n else 2
                    bins = [0]*p
                    for m in odd:
                        bins[m % p] += 1
                    check(max(bins) <= cap, 'capacidad', n, a, p, max(bins), cap)
                count += 1
    return count


def exchange():
    count = 0
    for y in (28, 52, 124):
        for w in (120, 401, 2000, 10001):
            bases = set()
            for m in range(w//3+1, w//2+1):
                p = factors(m)[-1]
                if 3 < p and 4*p <= y:
                    bases.add(m//p)
            for h in (w//100, w//8, w//3):
                seen = set()
                for l in bases:
                    for q in range(w//l+1, (w+h)//l+1):
                        if factors(q) == [q]:
                            m = l*q
                            check(w < m <= w+h and factors(m)[-1] == q <= y
                                  and m not in seen and q > max(factors(l), default=1),
                                  'intercambio', w, h, l, q)
                            seen.add(m)
                            count += 1
    return count


def boxes():
    count = 0
    for n in (256, 511, 1024):
        for a in (0, n, 4*n, 16*n):
            x = 2*a+n
            y = 7
            for m in range(a+9*n//16+1, a+11*n//16+1):
                fs = sorted(factors(m), reverse=True)
                if not (11 <= fs[0] <= 13 and fs[1] <= y):
                    continue
                A = fs[0]
                for j in fs[1:]:
                    A *= j
                    if A*A >= x:
                        break
                k = m//A
                check((A//j)**2 < x <= A*A and max(factors(k), default=1) <= j,
                      'cruce', x, m, A, k)
                # Celda racional de anchura relativa <= n/(16x).
                step = F(A*n, 64*x)
                R, U = A-step, A+step
                check(2*R*k > x and 4*U*k <= 2*x+n, 'ventana', m, R, U)
                check(all(k % p for p in (11, 13)), 'coprimalidad', m, k)
                valid = [d for d in range(1, isqrt(m)+1) if m % d == 0
                         and (m//d)**2 >= x and (m//d//min(factors(m//d)))**2 < x
                         and max(factors(d), default=1) <= min(factors(m//d))]
                check(valid == [k], 'unicidad', m, valid, k)
                count += 1
    return count


def main():
    check(sys.argv[1:] in ([], ['--self-test']), 'argumentos')
    p = parity(bool(sys.argv[1:]))
    e, c = exchange(), boxes()
    check(min(p, e, c) > 0, 'dominio', p, e, c)
    margin = F(1, 2)+F(3, 4)+F(1, 12)-1
    check(margin == 1+F(1, 3)-1 == F(1, 3), 'margen', margin)
    print('CONTROL_OK', p, e, c, 'margen', margin, float(margin))


if __name__ == '__main__':
    main()
