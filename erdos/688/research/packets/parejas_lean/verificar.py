"""B-226. Control entero de restricciones, omisiones, pesos y testigos."""
import ast
from hashlib import sha256
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def central():
    source = Path(__file__).resolve().parents[1] / "paresfinales" / "verificar.py"
    check(sha256(source.read_bytes()).hexdigest() ==
          "984e342ee701631f6b95a902bf29706e1a423a716f34dc300a427a97ed77d677",
          "fuente de los nudos")
    table, = [ast.literal_eval(node.value) for node in ast.parse(source.read_text()).body
              if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
              and node.targets[0].id == "PROF"]
    check(12500 in dict(table) and 50000 in dict(table), "extremos del tramo central")
    global_min = min(y for x, y in table)
    center_min = min(y for x, y in table if 12500 <= x <= 50000)
    check((global_min, center_min) == (1297514, 9016248)
          and global_min+center_min > 10000000, "mínimos de A")
    print("A", global_min, center_min, global_min+center_min)


def parts(S):
    for k in range(len(S) + 1):
        for t in combinations(sorted(S), k):
            yield frozenset(t)


def assignments(n):
    primes = tuple(p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1)))
    for P in sorted({primes, tuple(p for p in primes if 2*p > n)}):
        for a in product(*(range(p) for p in P)):
            yield dict(zip(P, a))


UNIT = 6
counts = dict(classes=0, deals=0, restrictions=0, weights=0, mixed=0, double=0,
              empty=0, overlap=0, omitted=0, lost=0, exactly_one=0, positive=0)


def test(n, a, mutate=False):
    counts["classes"] += 1
    I = frozenset(range(1, n+1))
    P = frozenset(a)
    U = frozenset(p for p in P if 2*p > n)
    row = {p: {i for i in I if i % p == a[p]} for p in P}
    before = {T: I.difference(*(row[p] for p in P - T)) for T in parts(U)}
    never = before[frozenset()]
    H = before[U]
    usable = sorted(H - never)
    options = [[None] + [p for p in sorted(U) if i in row[p]] for i in usable]
    weights = [{i: val for i in I} for val in (0, 3, 6)]
    weights.append({i: 1 + (5*i + n) % UNIT for i in I})
    prices = [{p: max(sum(w[i] for i in I if i % p == r) for r in range(p))
               for p in P} for w in weights]
    for choice in product(*options):
        counts["deals"] += 1
        f = {i: p for i, p in zip(usable, choice) if p is not None}
        F = H - f.keys()
        orig = {p: {i for i in f if f[i] == p} for p in U}
        for p, E in orig.items():
            check(len(E) < 2 or E == {min(E), min(E)+p}, "geometría", n, a, f, p)
        for T, HT in before.items():
            counts["restrictions"] += 1
            g = {i: f[i] for i in HT - F}
            if mutate and T == {11, 13} and f == {1: 11, 3: 17, 12: 11, 14: 13}:
                g[1] = 13
            check(all(p in T and i in row[p] for i, p in g.items()), "clase", n, a, T, f)
            E = {p: {i for i in g if g[i] == p} for p in T}
            V = len(HT & F)
            check(F != never or V == len(never), "huecos finales", n, a, T, f)
            for p in T:
                if len(E[p]) >= 2:
                    counts["double"] += 1
                    check(E[p] == orig[p], "pareja cambiada", n, a, T, f, p, g)
            N0 = sum(not E[p] for p in T)
            W = sum(max(0, sum(i in row[p] for p in P-T)-1) for i in I)
            counts["empty"] += N0 > 0
            counts["mixed"] += bool(P-U and T)
            counts["overlap"] += any(len(opt) > 2 for opt in options)
            counts["omitted"] += V > len(never)
            counts["lost"] += W > 0
            for w, M in zip(weights, prices):
                counts["weights"] += 1
                mass = sum(w[i] for i in HT)
                score = {p: sum(w[i] for i in E[p]) for p in T}
                gain = sum(max(0, s-UNIT) for s in score.values())
                positive = {p for p in T if score[p] > UNIT}
                b = sum(w.values())-sum(M[p] for p in P-T)-UNIT*len(T)+min(w.values(), default=0)*W
                check(UNIT*len(T)+b <= mass <= UNIT*len(HT), "peso", n, a, T, f, w)
                check(b+UNIT*N0 <= gain+UNIT*V, "ganancia", n, a, T, f, w)
                check(gain <= UNIT*len(positive), "cuenta", n, a, T, f, w)
                check(all(len(E[p]) == 2 for p in positive), "fibra", n, a, T, f, w)
                counts["exactly_one"] += any(score[p] == UNIT and len(E[p]) == 2 for p in T)
                counts["positive"] += bool(positive)


if __name__ == "__main__":
    test(17, {11: 1, 13: 1, 17: 3}, "--self-test" in sys.argv)
    central()
    for n in range(12):
        for residues in assignments(n):
            test(n, residues)
    check(all(counts.values()), "falta un caso", counts)
    print(counts)
    print("CONTROL_OK B-226")
