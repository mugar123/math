"""B-68. Control exacto de las cifras, las fibras y el recuento acoplado."""
from collections import defaultdict
from itertools import combinations
from math import isqrt, prod
import sys


def check(ok, where):
    if not ok:
        print(f"VIOLATION: {where}")
        raise SystemExit(10)


def primes(lo, hi):
    return [p for p in range(lo, hi + 1)
            if all(p % k for k in range(2, isqrt(p) + 1))]


def example(m, u, small, dilation, left, right, negative=False):
    indices = [0, m] + [j for j in range(1, 2*m) if j != m]
    bases = [u, u] + small
    size = prod(bases)
    tail = prod(small)
    shift = 2*m*size
    check(len(bases) == 2*m and u % m == 0 and dilation % 2, 'parámetros')
    check(max(left) < min(right) and max(left)*max(right) < size, 'bandas')
    check(min(left) > u and all(dilation % p for p in left+right), 'unidades')
    layers = [set() for _ in indices]
    starts = {}
    for d in range(1, size, 2):
        rem, weight, x = d, 1, shift
        for j, base in zip(indices, bases):
            rem, digit = divmod(rem, base)
            x -= j*weight*digit
            weight *= base
        starts[d] = x*dilation
        for j, layer in enumerate(layers):
            y = dilation*(x+j*d)
            check(0 < y <= 4*m*size*dilation, ('intervalo', d, j))
            check((y % m == 0) == (j in (0, m)), ('ancla', d, j))
            layer.add(y)
    for j, base in zip(indices, bases):
        check(len(layers[j]) <= size//base, ('cifra omitida', j))
    union = set.union(*layers)
    anchors = {x for x in union if x % m == 0}
    check(anchors == layers[0] | layers[m], 'extracción de anclas')
    directions = {}
    for q in right:
        for jump in range(1, min(right), 2):
            key = jump*q
            check(directions.setdefault(key, q) == q, ('salto variable', q, jump))
    peak = 0
    score = 0
    optimal = 0
    for p in left:
        buckets = defaultdict(list)
        for x in anchors:
            buckets[x % p].append(x)
        best = 0
        for residue, bucket in buckets.items():
            f = len(bucket)
            peak = max(peak, f)
            check(f <= (0 if negative else 2*tail),
                  f'fibra p={p} clase={residue} tamaño={f}')
            if f < 2:
                continue
            # Todas las clases de p. Para q se permite optimizar incluso por pareja.
            good = set()
            for a, b in combinations(sorted(bucket), 2):
                q, mod = divmod(b-a, m*dilation*p)
                if mod or q not in right:
                    continue
                step = dilation*p*q
                if any(all(a+(j-k)*step in union for j in range(2*m))
                       for k in range(m)):
                    good.add(q)
            check(len(good) <= f*(f-1)//2, ('inyección', p, residue))
            score += len(good)
            best = max(best, len(good))
        optimal += best
    # El recuento anterior suma todas las clases de p. Se verifica además
    # directamente el máximo por p mediante los bloques testigo construidos.
    witness_max = 0
    for p in left:
        counts = defaultdict(int)
        for q in right:
            d = p*q
            z = starts[d]
            check(all(z+j*dilation*d in union for j in range(2*m)), ('fila', p, q))
            counts[z % p] += 1
        witness_max += max(counts.values())
    bound = len(left)*tail*(2*tail-1)
    check(witness_max <= optimal <= bound and score >= len(left)*len(right), 'cobertura')
    print(f'm={m} U={u} t={dilation} |E|={len(union)} pico={peak}/{2*tail} '
          f'libres={len(left)*len(right)} máximo_unilateral={optimal} cota={bound}')


def scales():
    # n=2^k. Se calcula el primer entero b con 2^b > n^(1479/2000).
    for k in (20000, 20001, 99999, 100000, 1000000):
        b = 1479*k//2000 + 1
        a = 9*k//25
        h = b-2*a
        ceil_log = (b-1).bit_length()
        m = 1 << ((h//(12*ceil_log)).bit_length()-1)
        check(m >= 2, ('número de índices', k))
        digit, remainder = divmod(h, 2*m-2)
        check(digit >= 6*ceil_log and (2*m-2)*digit+remainder == h,
              ('reparto', k))
        check(2*a + h == b and a >= digit and 4*m < 2**(k-b), ('altura', k))
        check(370*k+2000*h < 410*k, ('exponente', k))
        print(f'k={k} m={m} bits_mínimos={digit} exponente_fibras={0.37+2*h/k:.7f}')


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--self-test']):
        raise SystemExit(2)
    example(2, 256, [2, 2], 3, primes(257, 317), primes(331, 823),
            negative=len(sys.argv) > 1)
    example(4, 8, [2]*6, 1, primes(11, 23), primes(29, 173))
    scales()
    print('CONTROL_OK')
