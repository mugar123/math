"""C-15. Recuento por subintervalos simultáneos, signo y residuo individual."""
import argparse
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

SOURCE = Path(__file__).with_name("datos.json")
TYPES = {0: (0,), 1: (1, 5), 2: (2, 4), 3: (3,), "A": (1, 5),
         "J": (1, 5), "P": (1, 5)}


def need(ok, detail):
    if not ok:
        print("VIOLATION:", detail)
        raise SystemExit(10)


def verify(rows):
    a, loads, total, counts = {}, Counter(), Counter(), Counter()
    pieces = 0
    for line, (tag, *args, weight) in enumerate(rows, 1):
        m = Q(weight)
        need(m > 0 and all(type(x) is int or x == "A" for x in args), line)
        counts[tag] += 1
        if tag == "a":
            i, = args
            need(10 <= i < 20 and i not in a and m <= 1, line)
            a[i] = m
            continue
        if tag == "mixed":
            p, h, d, i, j, r = args
            need(d in (-1, 1) and r in (0, 2), line)
            origin, step = (p, h), (i, j)
            forms = [(1, 0), (0, 1), (1, d), (1, -d)]
            roles, signs = ["J", r, "A", r+1], [0, 1, d, -d]
        else:
            need(tag == "free", line)
            x, z, r, s = args
            need(r in (0, 2) and s in (1, 3, "A"), line)
            origin, step = (x, z), (1, 1)
            forms = [(1, 0), (0, 1), (1, 1)]
            roles, signs = [r, s, "P"], [-1, 1, 0]
        for (u, v), (w, z) in combinations(forms, 2):
            need(abs(u*z-v*w) in (1, 2), (line, "det"))
        def values(pair):
            return [u*pair[0]+v*pair[1] for u, v in forms]
        offsets, slopes = values(origin), values(step)
        cuts = {Q(0), Q(1)}
        for b, k, role in zip(offsets, slopes, roles):
            lo, hi = sorted((b, b+k))
            lower, upper = {"J": (10, 20), "A": (10, 20), "P": (20, 40)}.get(role, (0, 20))
            need(lower <= lo < hi <= upper, (line, role, lo, hi))
            cuts.update(Q(t-b, k) for t in range(lo+1, hi))
        cuts = sorted(cuts)
        admissible = []
        for pair in product(range(6), repeat=2):
            rem = tuple(v % 6 for v in values(pair))
            if all(t in TYPES[c] for t, c in zip(rem, roles)):
                admissible.append(rem)
        need(len(admissible) == 2, (line, admissible))
        for idx, role in enumerate(roles):
            for res in TYPES[role]:
                need(sum(row[idx] == res for row in admissible)*len(TYPES[role]) == 2,
                     (line, role, res))
        for left, right in zip(cuts, cuts[1:]):
            pieces += 1
            mid = (left+right)/2
            cells = [(b+k*mid)//1 for b, k in zip(offsets, slopes)]
            for b, k, cell in zip(offsets, slopes, cells):
                need(all(cell <= b+k*t <= cell+1 for t in (left, right)), (line, cell))
            for eps, residues in product((-1, 1), admissible):
                signed = [eps*sg for sg in signs]
                # Verificación de las identidades como formas lineales en ambas coordenadas.
                for column in zip(*forms):
                    pos = [sg*v for sg, v in zip(signed, column)]
                    if tag == "mixed":
                        need(pos[2]-pos[1] == pos[1]-pos[3] == eps*d*column[0], line)
                    else:
                        need(pos[1]-pos[0] == eps*column[2], line)
                mass = m*(right-left)/(40*2*len(admissible))
                total[tag] += mass
                for key in zip(roles, signed, residues, cells):
                    loads[key] += mass
    need(set(a) == set(range(10, 20)), "celdas de selección")
    slack = []
    for key, used in loads.items():
        role, sg, res, cell = key
        cap = (a[cell]/2 if role in ("J", "A") else Q(1, 2) if role == "P" else Q(1, 6))/40
        need(used <= cap, f"capacidad {key}, uso {used} > {cap}")
        slack.append(cap-used)
    A, T, F = sum(a.values())/40, total["mixed"], total["free"]
    need(len(rows) == 94 and A == T == Q(450719, 2540712) and F == Q(819637, 2540712),
         (len(rows), A, T, F))
    cost = 1+2*A-3*T-F
    need(cost == Q(1, 2), cost)
    print(dict(counts), "tramos", pieces, "cargas", len(slack), "saturadas", slack.count(0))
    print("A,T,F,coste", A, T, F, cost, "mínimo a", min(a.values()),
          "decimales", *(f"{float(t):.9f}" for t in (A, T, F, cost, min(a.values()), min(slack))))


def regularization():
    for prime in (5, 7, 11):
        for deficit in range(prime):
            deg, codeg = Counter(), Counter()
            for s, r in product(range(prime), range(deficit)):
                edge = [(j, (s+j*r) % prime) for j in range(4)]
                deg.update(edge)
                codeg.update(combinations(edge, 2))
            need(all(deg[v] == deficit for v in product(range(4), range(prime)))
                 and max(codeg.values(), default=0) <= 1, (prime, deficit))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    rows = json.loads(SOURCE.read_text(encoding="utf-8"))
    if args.self_test:
        for row in rows:
            if row[:2] == ["a", 10]:
                row[-1] = str(Q(row[-1])/2)
    verify(rows)
    regularization()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
