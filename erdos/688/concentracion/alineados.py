"""Búsqueda exhaustiva de los umbrales de E4 para residuos de un centro común."""
from math import isqrt
from collections import Counter


def primes(limit):
    marked = bytearray([1])*(limit+1)
    marked[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit)+1):
        if marked[p]:
            marked[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p in range(2, limit+1) if marked[p]]


def excess(q):
    return max(0, q-4)*max(0, q-1)


def alignment_sweep():
    # Cada p² abre un intervalo donde E4 no puede aumentar.
    ps = primes(2**20)
    j = 0
    best = last = (0, 1, 0)
    for i, p in enumerate(ps):
        while ps[j]**25 <= p**18:
            j += 1
        n = p*p
        q = i+1-j
        e = excess(q)
        if e*best[1] > best[0]*n:
            best = (e, n, q)
        if 50*e > n:
            # Cota superior válida aunque algún primo salga del intervalo.
            stop = min(50*e-1, ps[i+1]**2-1)
            last = (e, stop, q)
    # El extremo del último intervalo sí se alcanza.
    assert verify(last[1])['E4'] == last[0] and 50*last[0] > last[1]
    return best, last


def verify(n):
    ps = [p for p in primes(isqrt(n)) if p**25 > n**9]
    degree = [0]*n
    for p in ps:
        for i in range(0,n,p):  # m = i+1, todos los residuos a_p = 1
            degree[i] += 1
    histogram = dict(sorted(Counter(degree).items()))
    e = sum(excess(d) for d in degree)
    assert e == excess(len(ps)) and all(d <= 2 for d in degree[1:])
    return {'n': n, 'Q': len(ps), 'E4': e, 'frecuencias': histogram, 'E4/n': e/n}


if __name__ == '__main__':
    best, last = alignment_sweep()
    print('Máximo, última violación (E4, n, |Q|)', best, last)
    print(verify(best[1]))
    print(verify(last[1]))
    print(verify(last[1]+1))
