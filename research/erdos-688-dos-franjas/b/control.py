"""Control finito de B1, B2 y B7 sobre progresiones enteras."""
from decimal import Decimal as D, getcontext
from itertools import product
from sys import argv

getcontext().prec = 48
EPS = D("1e-32")
P = (11, 13, 17, 19, 23)
R = (29, 31)
N = 2003


def check(ok, label):
    if not ok:
        print("VIOLATION:", label)
        raise SystemExit(10)


def incidence(p, x):
    return int((x - 3 - p // 3) % p == 0)


def examine(xs, mask, mutate):
    entries = [[incidence(p, x) for p in P] for x in xs]
    d = [D(sum(row)) for row in entries]
    g = [D(2 * sum(a * b for a, b in zip(row, mask))) for row in entries]
    f, ref = ([D(0)] * len(d) for _ in range(2))
    energy = dot = error = D(0)
    for h in (1, 2, 4):
        size = D(2 * h)
        signs = [1] * h + [-1] * h
        for start in range(len(xs) - 2 * h + 1):
            idx = range(start, start + 2 * h)
            for k in range(len(P)):
                check(sum(entries[j][k] for j in idx) <= 1, "periodo")
            m, z = (sum(vec[i] for i in idx) / size for vec in (d, g))
            u, v = (sum(vec[i] * a for i, a in zip(idx, signs)) / size
                    for vec in (d, g))
            a, b = (-m).exp(), (-z).exp()
            error += m * m * abs(a - b) + m * abs(a * u - b * v)
            energy += b * v * v
            dot += b * v * u
            for i, sign in zip(idx, signs):
                ref[i] += sign * a * u / size
                f[i] += (abs(sign) if mutate else sign) * b * v / size
    check(abs(sum(f)) < EPS, "media de la fila")
    by_prime = sum(y * row[k] for k in range(len(P))
                   for y, row in zip(f, entries))
    check(abs(dot - by_prime) < EPS, "primer signo por clases")
    check(sum(y*y for y in f) <= energy + EPS, "ortogonalidad")
    check(sum(t*y*y for t, y in zip(d, ref)) <= 18 * sum(d) + EPS,
          "medida de las visitas")
    cap = D("0.04")
    clipped = [max(-cap, min(cap, x)) for x in f]
    mean = sum(clipped) / len(f)
    check(abs(sum(x - mean for x in clipped)) < EPS, "centrado final")
    check(abs(mean) * len(f) * cap <= energy + EPS, "coste del centrado")
    return sum(d), error


def main():
    check(argv[1:] in ([], ["--self-test"]), "opciones")
    count = 0
    for r in R:
        for b in (0, 3, 17):
            xs = list(range(b or r, N + 1, r))
            err = D(0)
            for mask in product((0, 1), repeat=len(P)):
                total, e = examine(xs, mask, len(argv) > 1)
                err += e
                count += 1
            check(err / 2**len(P) <= 5 * total, "error medio de muestra")
    print("CONTROL_OK", count)


if __name__ == "__main__":
    main()
