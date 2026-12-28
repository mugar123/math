"""Cotejo independiente de los datos de Martini v0.2.0 y sus límites para P y R.

Argumento único: carpeta data del commit 09069eacd6675b970ae32a93d0a8e21119f21a6b.
No ejecuta el código del repositorio consultado.
"""
from collections import Counter
import hashlib
from itertools import combinations
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys


def require(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def read(folder, name, sha):
    raw = (folder / (name + ".json")).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == sha, name)
    return json.loads(raw)


def primes_up_to(n):
    sieve = [False, False] + [True] * (n - 1)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for x in range(p*p, n+1, p):
                sieve[x] = False
    return [p for p in range(2, n+1) if sieve[p]]


PRIMES = primes_up_to(100000)


def primes(q, n):
    return [p for p in PRIMES if q <= p <= n]


def covers(folder):
    old = read(folder, "coverings",
               "90fdb050e046d44355f8d3187320cdd556c798eaa29ce8c1ad0dcdb1e143750d")["coverings"]
    new = read(folder, "additional_coverings",
               "af163b810461eea719be6ce7ea4fad1829b557cdf7a0ee837c255264c5d55a92")
    checked = set()
    for rec in old + new:
        n, q, res = rec["n"], rec["q"], rec["residues"]
        ps = primes(q, n)
        require(1 < q <= n <= 100000 and ps and ps[0] == q, (q, n))
        if isinstance(res, dict):
            require(set(res) == set(map(str, ps)), "claves")
            res = [res[str(p)] for p in ps]
        require(len(ps) == len(res), "longitud")
        degrees = [0] * (n+1)
        low = [0] * (n+1)
        for p, r in zip(ps, res):
            require(type(r) is int and 0 <= r < p, "residuo")
            for x in range(r or p, n+1, p):
                degrees[x] += 1
                if p*p <= n:
                    low[x] += 1
        require(min(degrees[1:]) >= 1, (n, q, "huecos"))
        if q >= 13:
            checked.update((q, x) for x in range(ps[-1], n+1))
            # Para tener extremos exactos, desplazamos las potencias a los enteros.
            candidates = [p for p in ps if p <= 100]
            require(100**1000 > n**371, "tope")
            p_band = [p for p in candidates if n**368 < p**1000 <= n**369]
            r_band = [p for p in candidates if n**370 < p**1000 <= n**371]
            centre = (n+1)//2
            first = next((p for p, r in zip(ps, res) if centre % p != r), None)
            require(first is not None and 8*first > n, ("centro", q, n, first))
            print("VECTOR", q, ps[-1], n, "centro", centre, "ruptura", first,
                  "W", sum(degrees) - n,
                  "grados_bajos", dict(sorted(Counter(low[1:]).items())),
                  "P", p_band, "R", r_band)
            require(not (p_band and r_band), "ambas franjas presentes")
    require((len(old), len(new), len(checked)) == (10, 38, 122), "recuentos")
    require((37, 81973) in checked and (17, 9811) in checked, "extremos")
    require(37**20000 > 81973**6383, "epsilon_81973")
    return len(old) + len(new), len(checked)


def weighted(folder):
    certs = read(folder, "root_certs_q7",
                 "c714c2157f119850363ccb37f4e3486b38c8fd08299819a3b38c5fea40bb3124")
    seen = set()
    for rec in certs["certificates"]:
        n, q, weights = rec["n"], rec["q"], rec["weights"]
        require(q == 7 and len(weights) == n and
                all(type(v) is int and v >= 0 for v in weights), n)
        best = sum(max(sum(weights[j::p]) for j in range(p)) for p in primes(q, n))
        require(best < sum(weights) and
                (rec["lhs"], rec["rhs"], rec["margin"]) ==
                (best, sum(weights), sum(weights) - best), ("pesos", n))
        seen.add(n)
    require(seen == set(range(241, 252)), seen)
    return len(seen)


def trees(folder):
    records = read(folder, "exclusions",
                   "b3278e7508ecea5e572c03cc5f45f1d39d4f9d55c79239ec7807849443eb443a")
    seen = set()
    for q, n, s in records:
        ps = primes(q, n)
        branches = [(0, set(range(1, n+1)))]
        for bit in s:
            require(branches and bit in "01", "árbol inválido")
            j, missing = branches.pop()
            if bit == "0":
                cap = sum(max(Counter(x % p for x in missing).values(), default=0)
                          for p in ps[j:])
                require(cap < len(missing), (q, n, j, "hoja"))
            else:
                require(j < len(ps), "faltan primos")
                p = ps[j]
                for a in reversed(range(p)):
                    branches.append((j+1, {x for x in missing if x % p != a}))
        require(not branches, "árbol truncado")
        seen.add((q, n))
    expected = {(2, n) for n in (1, 2, 4, 6, 10)}
    expected.update((3, n) for n in [*range(1, 43), 45, 46])
    require(seen == expected and len(records) == 49, "árboles")
    return len(seen)


def blocks(folder):
    records = read(folder, "blocks",
                   "3179d20ec96b95ddb978fe5b1d88110ca5b43d5f1da01e77f2d9659096233699")
    for q, c, k, b in records:
        ps = primes(q, c+1)
        require(len(ps) >= k, (q, k))
        period = prod(ps[:k])
        prefix = [0]
        for j in range(period+b+1):
            prefix.append(prefix[-1] + (gcd(j, period) == 1))

        def cap(n, skip):
            return sum((n-1)//p + 1 for p in primes(q, n)[skip:])

        for n in range(1, c+2):
            require((cap(n, 0) < n) == (n <= c), (n, q, "capacidad"))
        for n in range(c+1, b+2):
            worst = min(prefix[j+n] - prefix[j] for j in range(period))
            require((cap(n, k) < worst) == (n <= b), (n, q, k, "bloque"))
    require(len(records) == 10, "bloques")
    return len(records)



def trades(folder):
    edits = read(folder, "trades",
                 "f793c8816110668aa49d15ec084d6f726f30cb93f1fd044767f1de5781e96629")
    n = 65536
    width = n//4
    ps = primes(3, n)
    rows = [set() for _ in range(n+1)]
    for p in ps:
        endpoints = range(width, n+1, width)
        require(any((u+p-2)//p != (u+2)//p for u in endpoints), ("residuo 2", p))
        for x in range(p-2, n+1, p):
            rows[x].add(p)

    def products():
        c = Counter()
        for x in range(1, n+1):
            for size in range(1, len(rows[x])+1):
                for sub in combinations(rows[x], size):
                    c[(x-1)//width, prod(sub)] += 1
        return c

    before = products()
    touched = set()
    extra = Counter()
    for h, x, y, z, p, q, r in edits:
        sites = {h, x, y, z}
        cell = (h-1)//width
        require(len(sites) == 4 and not sites & touched and
                all(1 <= i <= n and (i-1)//width == cell for i in sites), "sitios")
        require(53 <= p < q < r and q*r <= n//2 and p*q*r > 2*n, "tamaños")
        require((rows[h], rows[x], rows[y], rows[z]) ==
                (set(), {p, q}, {p, r}, {q, r}), "soportes")
        touched.update(sites)
        rows[h], rows[x], rows[y], rows[z] = {p, q, r}, {p}, {q}, {r}
        extra[cell, p*q*r] += 1
    require(all(rows[1:]), "cobertura abstracta")
    require(products() == before + extra and max(d for _, d in before) <= 2*n,
            "perfiles diferentes")
    require((len(ps), len(edits), len({d for _, d in extra}), sum(before.values())) ==
            (6541, 16, 16, 269572), "totales")
    return len(edits), sum(before.values())


if __name__ == "__main__":
    require(len(sys.argv) == 2, "indique una carpeta data")
    folder = Path(sys.argv[1])
    for check in (covers, weighted, trees, blocks, trades):
        print(check.__name__, check(folder))

