"""Comprobaciones finitas de B-56. Solo biblioteca estándar."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def log_lower(t, terms):
    y = (t - 1) / (t + 1)
    return 2 * sum(y ** j / j for j in range(1, 2 * terms, 2))


def constants():
    alpha, eta, k = F(97, 100), F(59, 2000), 33
    check(sum(F(1, m) for m in range(1, 6)) < log_lower(F(10), 20), "gamma")
    loss = 2 * F(5, 4) * F(1, 200) / F(49, 100)
    mass = log_lower(alpha / F(3, 4), 3) * (1 - loss)
    margin = mass - F(1, 4) - F(1, 10000)
    check(margin > F(1, 2000), "masa", margin)
    check(F(2, 9) * margin / 3 > F(1, 27000) > F(2, 100000), "poda")
    theta = F(1, 2000)
    check(alpha / k < eta <= 1 - alpha - theta, "exponentes")
    check(F(1, 27000) - F(1, 50000) > F(1, 100000), "clases densas")
    check(F(1, 50000) > F(1, 200000) + F(1, 100000), "borrado en clases")
    check(F(99, 100) / 105 < F(19, 2000) == 1 - F(99, 100) - theta,
          "exponentes de la franja completa")
    y = F(4, 29)  # (33/25 - 1)/(33/25 + 1)
    mu = log_lower(F(33, 25), 3)
    upper = mu + 2 * y ** 7 / (7 * (1 - y ** 2))
    check((mu - F(1, 4)) / 3 > F(92, 10000), "ternas necesarias")
    check(upper ** 3 / 6 < F(36, 10000), "esperanza de ternas")
    check(F(92, 10000) > F(5, 2) * F(36, 10000), "razón de ternas")
    print("ternas", float((mu - F(1, 4)) / 3), "azar", float(upper ** 3 / 6))
    print("masa_inferior", mass, float(mass), "margen_tras_borrado", float(margin))
    print("ahorro_exponente", eta - alpha / k)


def sieve():
    # z=7. Las fracciones reducidas usan d=1,2,3,5,6,7.
    primes = (2, 3, 5, 7)
    z = 7
    ds = [d for d in range(1, z + 1) if 210 % d == 0]
    phi = {d: sum(gcd(a, d) == 1 for a in range(d)) for d in ds}
    G = sum(1 / F(phi[d]) for d in ds)
    cost = z * z * sum(F(1, r) for r in range(1, z * z + 1))
    count = 0
    for target in product(*(range(p) for p in primes)):
        c = next(x for x in range(210) if all(x % p == a for p, a in zip(primes, target)))
        S = [x for x in range(210) if all(x % p != a for p, a in zip(primes, target))]
        for d in ds:
            for x in S:
                ram = sum(e * (-1) ** sum((d // e) % p == 0 for p in primes)
                          for e in ds if d % e == 0 and (x - c) % e == 0)
                check(ram == (-1) ** sum(d % p == 0 for p in primes), "Ramanujan", c, d, x)
        for M in (1, 49, 209, 210, 211, 21007):
            n = M // 210 * len(S) + sum(x < M % 210 for x in S)
            check(n * G <= M + cost, "criba", M, c, n)
            count += 1
    print("criba", count, "G", G)


def traces(planted):
    # T=D^(-1)A es semejante a P. El peso de un paseo cerrado coincide.
    pairs = list(combinations(range(4), 2))
    graphs = cases = 0
    for mask in range(1, 1 << len(pairs)):
        adj = [[] for _ in range(4)]
        for bit, (u, v) in enumerate(pairs):
            if mask >> bit & 1:
                adj[u].append(v)
                adj[v].append(u)
        deg = list(map(len, adj))
        if min(deg) == 0:
            continue
        graphs += 1
        den = lcm(*deg)
        for length in (4, 6, 8):
            # Color propio por xor y color con repeticiones por paridad.
            colors = (lambda u, v: u ^ v, lambda u, v: (u + v) % 2)
            bounds = [max(F(sum(f(u, v) == f(u, w) for w in adj[u]), deg[u])
                          for u in range(4) for v in adj[u]) for f in colors]
            total = [0, 0]
            vertex = [0] * length
            repeat = [[0] * length for _ in colors]
            bad = [0]
            # Una transición prohibida si el siguiente vecino es el sucesor cíclico.
            def visit(path, weight):
                u = path[-1]
                n = len(path) - 1
                if u == path[0] and n == length - 2:
                    total[0] += weight
                if n < length:
                    for v in adj[u]:
                        visit(path + [v], weight * (den // deg[u]))
                    return
                if u != path[0]:
                    return
                total[1] += weight
                if path[2] == adj[path[1]][(adj[path[1]].index(u) + 1) % deg[path[1]]]:
                    bad[0] += weight
                for i in range(1, length):
                    vertex[i] += weight * (path[i] == u)
                    for j, f in enumerate(colors):
                        if f(u, path[1]) == f(path[i], path[i + 1]):
                            repeat[j][i] += weight
            for start in range(4):
                visit([start], 1)
            base = total[0] * den ** 2
            check(total[1] >= den ** length and total[0] ** length <=
                  4 ** 2 * total[1] ** (length - 2), "Hölder", mask, length)
            check(max(vertex[2:-1]) * min(deg) <= base, "vértice", mask, length)
            check(bad[0] * min(deg) <= base, "transición", mask, length)
            for j, bound in enumerate(bounds):
                if planted and j == 0:
                    bound /= 2
                check(max(repeat[j]) <= bound * base, "color", mask, length, j,
                      "observado", F(max(repeat[j]), base), "cota", bound)
            cases += 1
    print("grafos", graphs, "casos_traza", cases)


def residue_checks():
    cases = 0
    for q in (7, 11, 13):
        for m in range(1, q):
            for start in range(1, q + 1):
                row = range(start, 501, q)
                for a in range(m):
                    xs = [x for x in row if x % m == a]
                    check(len(xs) <= F(500, q * m) + 1, "clase", q, m, start, a)
                    for H in (1, 7, 15, 63):
                        for x, y in combinations(xs, 2):
                            check((y - x) % (m * q) == 0, "paso", x, y)
                            if y - x < H:
                                check(any((x + t) // (2 * H) == (y + t) // (2 * H)
                                          for t in (0, H)), "bandas", x, y)
                        for t in (0, H):
                            bins = [(x + t) // (2 * H) for x in xs]
                            check(all(bins.count(b) <= 1 + F(2 * H, q * m)
                                      for b in set(bins)), "multiplicidad")
                        cases += 1
    print("clases_y_bandas", cases)


def arithmetic_cycle():
    # Test de la identidad entera y de las ternas, sin la separación asintótica.
    L = 10 ** 8
    def prime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
    primes = [n for n in range(1000001, 1010000, 2) if prime(n)]
    pool = set(primes)
    twins = [p for p in primes if p + 2 in pool][:32]
    check(len(twins) == 32, "gemelos")
    qs = [q for p in twins for q in (p + 2, p)]
    s = next(p for p in primes if p > max(qs) and p + 64 in pool)
    qs.extend((s, s + 64))
    aux = [p for p in primes if p > s + 64][:66]
    check(len(set(qs + aux)) == 132 and all(L ** 3 < p ** 4 and p ** 100 <= L ** 97
          for p in qs + aux), "franja")
    xs = [1]
    for j, q in enumerate(qs):
        xs.append(xs[-1] + (-1) ** j * q)
    check(xs[0] == xs[-1] and len(set(xs[:-1])) == 66 and min(xs) >= 1 and
          max(xs) <= L, "cierre")
    residues = {q: x % q for q, x in zip(qs, xs)}
    residues.update({r: x % r for r, x in zip(aux, xs[1:])})
    for j, x in enumerate(xs[1:]):
        check(all(x % p == residues[p] for p in (qs[j], qs[(j + 1) % 66], aux[j])),
              "terna", j)
    print("ciclo_aritmetico", len(qs), "amplitud", max(xs) - min(xs))


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    traces(args.self_test)
    constants()
    sieve()
    residue_checks()
    arithmetic_cycle()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
