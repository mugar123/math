#!/usr/bin/env python3
"""Reconstrucción independiente del ensayo de una sola fila. No prueba optimalidad global."""
from argparse import ArgumentParser
from collections import Counter
from math import isqrt, comb
from pathlib import Path


def check(ok, *data):
    if not ok:
        raise ValueError(" ".join(map(str, data)))


def primes(n):
    # No se usan los extremos redondeados de la búsqueda.
    return [p for p in range(2, n+1)
            if p**5 > n**3 and p**20 <= n**17
            and all(p % j != 0 for j in range(2, isqrt(p)+1))]


def replay(mutant):
    src = Path(__file__).with_name("perfiles.tsv")
    rows = src.read_text().splitlines()
    cases, tested = 0, 0
    check(len(rows) == 45, "número de testigos")
    for pos, n in enumerate((1000, 10000, 30000, 100000, 300000)):
        ps = primes(n)
        volume = []
        data = rows[9*pos:9*(pos+1)]
        win = min(range(9), key=lambda k: int(data[k].split()[4]))
        for seed, row in enumerate(data):
            fields = row.split()
            m, s, pcount, start, end, passes, I, P = map(int, fields[:8])
            hist, classes = (list(map(int, a.split(","))) for a in fields[8:])
            check((m, s, pcount) == (n, seed, len(ps)) and len(classes) == pcount,
                  "tamaño", n, seed)
            if mutant and n == 1000 and seed == 0:
                classes[0] = (classes[0]+1) % ps[0]
            levels = [0]*(n+1)
            for p, r in zip(ps, classes):
                check(0 <= r < p, "residuo", p, r)
                for x in range(r or p, n+1, p):
                    levels[x] += 1
            by_degree = Counter(levels[1:])
            check(hist == [by_degree[d] for d in range(1+max(by_degree))],
                  "histograma de incidencias", n, seed)
            check(end == n-by_degree[0] <= start <= n and passes >= 1, "unión", n, seed)
            check(sum(levels) == I and sum(comb(d, 2)*cnt for d, cnt in by_degree.items()) == P,
                  "pares", n, seed)
            check(I*I <= end*(I+2*P), "Cauchy", n, seed)
            # Todos los residuos en N=1000, una selección en los ganadores mayores.
            if n == 1000 or seed == win:
                sample = range(len(ps)) if n == 1000 else (0, len(ps)//4, len(ps)//2, -1)
                for idx in sample:
                    p, r = ps[idx], classes[idx]
                    current = sum(levels[x] == 1 for x in range(r or p, n+1, p))
                    for a in range(p):
                        if a != r:
                            cost = sum(levels[x] == 0 for x in range(a or p, n+1, p))
                            check(cost >= current, "descenso posible", n, seed, p, a)
                            tested += 1
            cases += 1
            volume.append((end, seed, passes, I, P, max(by_degree)))
        print(n, len(ps), min(volume), max(x[0] for x in volume))
    print("CONTROL_OK", cases, "testigos", tested, "alternativas")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        replay(args.self_test)
    except ValueError as exc:
        print("VIOLATION:", exc)
        return 10
    return int(args.self_test)


if __name__ == "__main__":
    raise SystemExit(main())
