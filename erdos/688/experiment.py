"""Experimentos finitos de Erdős 688. Solo biblioteca estándar de Python."""
from math import isqrt, log


def primes(n):
    return [p for p in range(2, n+1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def find_cover(n, cutoff):
    """Búsqueda exhaustiva para n pequeño. El umbral es estricto."""
    ps = [p for p in primes(n) if p > cutoff]
    choices = [[sum(1 << (m-1) for m in range(1, n+1) if m % p == r)
                for r in range(p)] for p in ps]
    budget = [0]*(len(ps)+1)
    for i in reversed(range(len(ps))):
        budget[i] = budget[i+1] + (n+ps[i]-1)//ps[i]

    def visit(i, missing):
        if not missing:
            return dict.fromkeys(ps[i:], 0)
        if missing.bit_count() > budget[i]:
            return None
        # Dos clases que cubren el mismo subconjunto pendiente son equivalentes.
        blocks = {mask & missing: r for r, mask in enumerate(choices[i])}
        for mask in sorted(blocks, key=int.bit_count, reverse=True):
            if not mask:
                continue
            sol = visit(i+1, missing ^ mask)
            if sol is not None:
                return {ps[i]: blocks[mask], **sol}
        return None

    return visit(0, (1 << n)-1)


def measure(n, cutoff, residues, K=4):
    ps = [p for p in primes(n) if p > cutoff]
    assert set(ps) == set(residues)
    counts = [0]*n
    small = [0]*n
    for p, r in residues.items():
        assert 0 <= r < p
        for m in range(r or p, n+1, p):
            counts[m-1] += 1
            if p*p <= n:
                small[m-1] += 1
    pairs = sum(d*(d-1) for d in small)
    excess = sum(max(d-K, 0)*max(d-1, 0) for d in small)
    holes = counts.count(0)
    waste = sum(counts) - n + holes
    assert pairs <= K*waste + excess
    return dict(huecos=holes, redundancia=waste, pares=pairs, exceso=excess)


if __name__ == '__main__':
    a = find_cover(43, 2)
    assert a is not None and measure(43, 2, a)['huecos'] == 0
    capacity = sum((43+p-1)//p for p in primes(43) if p > 3)
    assert capacity == 41 and find_cover(43, 3) is None
    print('n = 43, residuos', a)
    print(measure(43, 2, a), 'Capacidad sin 3:', capacity)
    print('Supremo para n = 43:', log(3)/log(43))
    c = 9/25
    print('Umbral asintótico para el exceso con K = 4:', log(0.5/c)**2-4*(log(1/c)-1))
