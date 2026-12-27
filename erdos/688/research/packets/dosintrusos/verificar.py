"""B-151. Pruebas exactas de proyecciones, impactos laterales y codegrados."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
import sys


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(r):
    return r > 1 and all(r % a for a in range(2, isqrt(r)+1))


def smooth(t):
    if not t:
        return False
    r = abs(t)
    for p in (2, 3, 5, 7):
        while not r % p:
            r //= p
    return r == 1


def projection():
    # Cada entrada es (izquierda del intervalo, pendiente, ancho del parámetro).
    quarter = F(1, 4)
    lines = [((-2*quarter, 1), (-quarter, 2)), ((quarter, -2), (2*quarter, -1))]
    total = 0
    for k in (F(1, 4), F(7, 16), F(49, 100), F(49999, 100000)):
        endpoint = Counter()
        difference = Counter()
        for (u, a), (v, b) in lines:
            for initial, slope, store in ((u, a, endpoint), (v, b, endpoint), (v-u, b-a, difference)):
                lo, hi = sorted((initial, initial + slope*quarter))
                for cell in range(-2, 2):
                    left, right = cell*quarter, (cell+1)*quarter
                    overlap = max(F(0), min(hi, right)-max(lo, left))
                    store[cell] += k*overlap/abs(slope)
        check(all(endpoint[q] == k/4 for q in range(-2, 2)), "capacidad por posición")
        check(difference[1] == k/2 and sum(difference.values()) == k/2, "masa de diferencias")
        check(2*k <= 1 and k/2 > k-F(1, 4), "margen de emparejamiento")
        total += 1
    check(F(1, 2)/2 == F(1, 2)-quarter, "extremo sin margen")
    return total


def orbit(i, p, protected, omit):
    shifts = (-2, -1, 2) if omit else (-2, -1, 2, 3)
    return {i+h*p for h in shifts} & protected


def test_graph(n):
    left = 1 - n//2
    J = set(range(left, left+n))
    P = [p for p in range(n//4+1, n//2) if prime(p)]
    protected = set(P) | {-p for p in P}
    S = {t for t in J if smooth(t)}
    codegrees = Counter()
    edges = []
    bad = 0
    for i in sorted(S):
        for p in P:
            j = i+p
            if j not in S:
                continue
            impacts = orbit(i, p, protected, False)
            raw = {c for c in protected if (c-i) % p == 0}
            check(raw == impacts, "reserva lateral", n, i, p)
            if impacts:
                bad += 1
                continue
            edge = (("pos", i), ("pos", j), ("prime", p))
            edges.append(edge)
            codegrees.update(tuple(sorted(pair)) for pair in combinations(edge, 2))
    check(bad > 0 and edges and max(codegrees.values()) <= 2, "codegrados", n)
    chosen = []
    blocked = set()
    for edge in edges:
        if blocked.isdisjoint(edge):
            chosen.append(edge)
            blocked.update(edge)
    check(len(blocked) == 3*len(chosen), "recurso reutilizado", n)
    for pos1, pos2, prime_id in chosen:
        p = prime_id[1]
        hits = {x for x in J if (x-pos1[1]) % p == 0}
        check(pos2[1] in hits and protected.isdisjoint(hits), "clase protegida", n)
    return len(edges), bad, len(chosen)


def local_fibres():
    count = 0
    for m in (6, 30, 210):
        phi = sum(gcd(i, m) == 1 for i in range(m))
        for h in (-2, -1, 2, 3):
            for q in range(m):
                check(sum(gcd(i+h*q, m) == 1 for i in range(m)) == phi, "sección de la criba", m, h, q)
                count += 1
    return count


def main():
    # En J=[-99,100] los lisos -98 y -45 se encuentran al paso 53.
    # El tercer salto toca el primo de reserva 61. Omitirlo falsea la limpieza.
    check(smooth(-98) and smooth(-45) and prime(53) and prime(61), "testigo")
    check(orbit(-98, 53, {61, -61}, "--self-test" in sys.argv) == {61}, "tercer salto +61")
    count = projection()
    graphs = [test_graph(n) for n in (200, 211, 400, 700, 1400, 2650)]
    print("CONTROL_OK", "márgenes", count, "fibras", local_fibres(), "grafos", graphs)


if __name__ == "__main__":
    main()
