#!/usr/bin/env python3
"""B-255. Contraste del orquestador. Cuentas exactas de pares y cobertura."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import comb, isqrt


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def signature(columns, keys):
    ordered = [columns[p] for p in keys]
    count = Counter(x for group in ordered for x in group)
    marginals = tuple(map(len, ordered))
    intersections = tuple(len(l & r) for l, r in combinations(ordered, 2))
    hits = sum(count.values())
    pairs = sum(comb(t, 2) for t in count.values())
    check(pairs == sum(intersections), "doble conteo")
    triples = sum(comb(t, 3) for t in count.values())
    return marginals, intersections, (hits, pairs, triples, len(count), hits-len(count))


def actual(mutant):
    n = 4401
    primes = [p for p in range(2, n+1) if p**25 > n**9
              and all(p % q for q in range(2, isqrt(p)+1))]
    band = [p for p in primes if n**368 < p**1000 <= n**499]
    check(band == [23, 29, 31, 37, 41, 43, 47, 53, 59, 61], "banda")
    check(all(n**485 < p**1000 <= n**490 for p in (59, 61))
          and n**390 < 29**1000 <= n**470, "P y Q")
    choices = [set(range(i, n+1, 29)) for i in (1, 2)]
    columns = {}
    for p in primes:
        if p == 29:
            continue
        residues = [Counter(x % p for x in row) for row in choices]
        options = [a for a in range(1, p+1) if residues[0][a % p] == residues[1][a % p]]
        check(options, "sin opción", p)
        columns[p] = set(range(options[0], n+1, p))
    check(columns[59] & columns[61] == {1, 3600}, "filas fijas")
    results = []
    for keys in (band, primes):
        first, second = [signature(columns | {29: row}, keys) for row in choices]
        check(first[:2] == second[:2], "momentos distintos")
        if mutant:
            check(first[2][-1] == second[2][-1],
                  "pares idénticos con pérdidas distintas", first[2][-1], second[2][-1])
        results.append((len(keys), len(first[1]), first[2], second[2]))
    check(results == [(10, 45, (1142, 139, 29, 1022, 120), (1142, 139, 19, 1018, 124)),
                      (591, 174345, (4449, 92059, 11866937, 2836, 1613),
                       (4449, 92059, 11865732, 2820, 1629))], results)
    check([len(row & columns[59] & columns[61]) for row in choices] == [1, 0],
          "triple local")
    return results


def profile(groups, labels):
    singles = Counter(p for g in groups for p in g)
    pairs = Counter(a for g in groups for a in combinations(g, 2))
    triples = Counter(a for g in groups for a in combinations(g, 3))
    check(all(v <= 1 for v in triples.values()), "terna repetida")
    for p in labels:
        check(singles[p] <= labels[p], "cuota superada", p)
    excess = sum(len(g)-1 for g in groups)
    occupied = len(groups)+sum(labels[p]-singles[p] for p in labels)
    check(occupied+excess == sum(labels.values()), "huecos")
    return pairs, excess


def split_test():
    # Un grupo por grado. El universo de etiquetas cambia en cada grupo.
    total = 0
    for d in range(3, 10):
        jump = comb(d-1, 2)
        groups = [tuple(range(i*d, (i+1)*d)) for i in range(jump+1)]
        labels = {p: d+1 for g in groups for p in g}
        pairs, cost0 = profile(groups, labels)
        top = sum(pairs.values())
        check(top-cost0 == jump*len(groups), "incrementos")
        for refund in range(jump):
            rows = []
            for i, g in enumerate(groups):
                if i < refund:
                    rows.append(g[:3])
                    rows.extend(pair for pair in combinations(g, 2) if pair[1] > g[2])
                else:
                    rows.extend(combinations(g, 2))
            new_pairs, cost = profile(rows, labels)
            check(new_pairs == pairs and cost == top-refund, "ajuste", d, refund)
            total += 1
    return total


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        witness = actual(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        num = split_test()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK clases", witness, "ajustes", num)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
