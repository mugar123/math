#!/usr/bin/env python3
"""Control entero y racional de A. Los ejemplos no representan una cobertura crítica."""
import argparse
from fractions import Fraction as F
from math import comb, prod


class Violation(Exception):
    pass


def check(ok, where):
    if not ok:
        raise Violation(where)


def thinning():
    for length in range(2, 15):
        for d in range(40):
            p = F(1, length)
            g = length * (1 - (1 - p) ** d)
            phi = sum(length * (x - 1) * comb(d, x) * p**x
                      * (1 - p) ** (d - x) for x in range(2, d + 1))
            check(g + phi == d, "esperanza de adelgazamiento")
            check(min(d, length) >= g >= F(min(d, length), 2), "cotas de g")
            check(0 <= phi <= F(d * (d - 1), 2 * length), "cotas de phi")
            check(d < length or 4 * phi >= d, "cola de phi")


def compare_laws(rows, tband, rband):
    v = sum(d * len(rr) for d, tt, rr in rows)
    y = sum(len(tt) * len(rr) for d, tt, rr in rows)
    if not v or not y:
        return 0
    full = F(0)
    site = 0
    joint = {(q, r): 0 for q in tband for r in rband}
    for d, tt, rr in rows:
        t = len(tt)
        site += len(rr) * abs(d * y - t * v)
        for r in rr:
            if not t:
                full += F(d, v)
            for q in tt:
                full += abs(F(d, v * t) - F(1, y))
                joint[q, r] += 1
    check(full == F(site, v * y), "variación en sitio y testigos, A5")
    for (q, r), count in joint.items():
        check(abs(count * q * r - len(rows)) < q * r, "redondeo CRT, A6")
    return 1


def windows(self_test):
    n = 3481
    pband = (2, 3, 5, 7)
    tband = (11, 13, 17, 19)
    qband = (23, 29, 31)
    universe = pband + tband + qband
    families = [
        (125, pband[:3], tband[:2], (23,)),
        (625, pband[1:], tband[1:3], (29,)),
        (3125, pband[2:], tband[2:], ((29, 31) if self_test else (31,))),
    ]
    residues = {p: (i * i + 2 * i + 1) % p for i, p in enumerate(universe)}
    den = prod(universe)

    def mass(band):
        return sum(den // p for p in band)

    def intervals(band):
        return [band[i:j] for i in range(len(band))
                for j in range(i + 1, len(band) + 1)]

    total = mass(universe)
    prefixes = [universe[:i] for i in range(len(universe) + 1)]
    squares = [0] * len(prefixes)
    w = 0
    tables = [[] for _ in families]
    cases = set()
    for x in range(1, n + 1):
        hits = {p for p in universe if x % p == residues[p]}

        def deg(band):
            return len(hits.intersection(band))

        degree = len(hits)
        w += max(degree - 1, 0)
        prefix = [(total * deg(b) - mass(b) * degree) * (degree >= 2)
                  for b in prefixes]
        for i, value in enumerate(prefix):
            squares[i] += value**2
        radius = max(prefix) - min(prefix)
        charged = 0
        for i, (length, pset, tset, rset) in enumerate(families):
            tt = hits.intersection(tset)
            rr = hits.intersection(rset)
            d = deg(pset)
            charged += len(rr)
            tables[i].append((d, tt, rr))
            if rr:
                cases.add((bool(d), bool(tt)))
                for b in intervals(pset) + intervals(tset):
                    dev = abs(mass(pset) * deg(b) - mass(b) * d)
                    check(total * dev <= (mass(pset) + mass(b)) * radius,
                          "control por intervalos, A3")
            h = ((x - 1) // length) * length
            for p in pset + tset + rset:
                check(((x - h) % p == (residues[p] - h) % p) == (p in hits),
                      "traslado de clases de la ventana")
        check(charged <= deg(qband), "doble cobro de r entre longitudes, A3")
    check(max(squares) <= total**2 * (2 * w + len(universe)**2), "A1")
    check((False, True) in cases and (True, False) in cases, "sitios de masa unilateral")
    tested = 0
    for table, (length, _, tset, rset) in zip(tables, families):
        for h in range(0, n - length + 1, length):
            tested += compare_laws(table[h:h + length], tset, rset)
    check(tested >= 3, "faltan ejemplos con V,Y positivos")
    return tested


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    check(5**199 > 2**400, "separación de bloques")
    for b in (F(9998, 10000), F(9999, 10000)):
        check(F(496, 1000) < b * F(199, 400) < F(499, 1000), "inclusión en Q")
    thinning()
    tested = windows(args.self_test)
    print(f"CONTROL_OK A, {tested} ventanas con ambas leyes")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Violation as exc:
        print("VIOLATION", exc)
        raise SystemExit(10)
