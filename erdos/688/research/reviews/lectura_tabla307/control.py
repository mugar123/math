"""Revisión independiente B-307. Solo datos del autor, sin buscador ni verificador."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product, zip_longest
import json
from math import prod
from pathlib import Path
import sys


SOURCE = Path(__file__).resolve().parents[2] / "packets" / "tabla_fija"
DIGESTS = {
    "informe.md": "1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c",
    "coberturas.json": "0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742",
    "exclusiones.json": "3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66",
    "barrera.json": "f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a",
}


class Violation(ValueError):
    pass


def check(ok, label, *case):
    if not ok:
        raise Violation(label, *case)


def read(name):
    data = (SOURCE / name).read_bytes()
    check(sha256(data).hexdigest() == DIGESTS[name], "versión", name)
    return json.loads(data) if name.endswith(".json") else data.decode("utf-8")


def sieve(top):
    alive = [False, False] + [True] * (top - 1)
    for i in range(2, top + 1):
        if alive[i]:
            for k in range(i * i, top + 1, i):
                alive[k] = False
    return tuple(i for i, prime in enumerate(alive) if prime)


PRIMES = sieve(683)


def primes(lo, hi):
    check(2 <= lo and hi <= 683, "límites de la criba", lo, hi)
    return [p for p in PRIMES if lo <= p <= hi]


def integers(*values):
    return all(type(a) is int for a in values)


def cover(row):
    check(set(row) == {"n", "q", "residuos"}, "campos")
    top, q, choices = row["n"], row["q"], row["residuos"]
    check(integers(top, q) and q == 5 and 239 <= top <= 682, "corte")
    check(top + 1 in PRIMES, "extremo", top)
    first = primes(q, top)[-1]
    sizes = range(first, top + 1)
    for n in sizes:
        ps = primes(q, n)
        check(len(choices) == len(ps), "faltan clases", n)
        unhit = set(range(1, n + 1))
        for p, c in zip(ps, choices):
            check(type(c) is int and 0 <= c < p, "residuo", n, p, c)
            unhit.difference_update(range(c or p, n + 1, p))
        check(not unhit, "hueco", n, min(unhit, default=None))
    if top in (240, 250):
        center = 140 if top == 240 else 120
        check(all(center % p == c for p, c in zip(primes(q, 41), choices)), "centro")
    return sizes


def cost(w, ps):
    # La columna j de las filas de longitud p representa la clase j+1 módulo p.
    # Si p>len(w), las columnas ausentes solo aportarían ceros.
    total = 0
    for p in ps:
        rows = [w[j:j + p] for j in range(0, len(w), p)]
        total += max(map(sum, zip_longest(*rows, fillvalue=0)))
    return total


def leaf(m, prefix, tail, a, w):
    check(type(a) is int and 0 <= a < prod(prefix), "ancla")
    check(len(w) == m and all(type(v) is int and 0 <= v <= 2048 for v in w),
          "peso", m, a)
    for p in prefix:
        check(not any(w[(a - 1) % p::p]), "sobre prefijo", m, a, p)
    lhs, rhs = cost(w, tail), sum(w)
    check(lhs < rhs, "precio", m, a, lhs, rhs)
    return rhs - lhs


def window_checks(b, m, prefix, leaves):
    # Recorrer las elecciones originales, y buscar la preimagen sin usar CRT.
    available = {tuple(a % p for p in prefix) for a, _ in leaves}
    count = reflected = 0
    for choice in product(*(range(p) for p in prefix)):
        count += 1
        for sign in (1, -1):
            for h in range(b - m + 1):
                offset = h if sign == 1 else h + m + 1
                pulled = tuple(sign * (c - offset) % p for c, p in zip(choice, prefix))
                if pulled in available:
                    reflected += sign < 0
                    break
            else:
                continue
            break
        else:
            raise Violation("tupla ausente", b, choice)
    return count, reflected


def block(b, r, m, prefix, leaves):
    check(integers(b, r, m, *prefix) and 7 <= m <= b <= r <= 598, "tamaños")
    check(prefix and 7 <= prefix[-1] <= b and prefix == primes(7, prefix[-1]),
          "prefijo", b)
    tail = primes(prefix[-1] + 1, r)
    gaps = [leaf(m, prefix, tail, a, w) for a, w in leaves]
    count, reflected = window_checks(b, m, prefix, leaves)
    return gaps, count, reflected


def exclusions(blocks, report):
    expected = [tuple(map(int, row.strip("|").split("|"))) for row in report.splitlines()
                if row.startswith("| ") and row[2].isdigit()]
    rows, sizes, gaps = [], Counter(), []
    tuples = mirrors = weights = maxima = total = 0
    largest = 0
    for b, r, m, prefix, leaves in blocks:
        delta, count, reflected = block(b, r, m, prefix, leaves)
        sizes.update(range(b, r + 1))
        gaps.extend(delta)
        tuples += count
        mirrors += reflected
        weights += m * len(leaves)
        maxima += len(leaves) * len(primes(prefix[-1] + 1, r))
        total += sum(sum(w) for a, w in leaves)
        largest = max(largest, max(max(w) for a, w in leaves))
        rows.append((b, r, m, prefix[-1], len(leaves), min(delta)))
        if b == 293:
            check(leaves[0][0] == 0 and sum(leaves[0][1]) == 4493 and delta == [18],
                  "ejemplo")
        if b == 593:
            a, w = leaves[0]
            check((a, sum(w), delta[0], max(w)) == (297, 36779, 33, 128),
                  "antes del 599")
    check(rows == expected and len(rows) == 28, "tabla")
    check((maxima, total, largest, mirrors) == (65561, 9006737, 2048, 4749),
          "detalle")
    check((len(gaps), sum(gaps), weights, tuples) == (680, 7751, 372661, 9632),
          "totales")
    check(sizes == Counter(range(7, 599)) + Counter(range(293, 311)), "tramos")
    return set(sizes), mirrors


def mixture(data):
    n, k, a, d, terms = data
    check(integers(n, k, a, d) and (n, k, a, d) == (599, 13, 300, 100000),
          "cabecera")
    mass = {p: [0] * p for p in primes(7, n)}
    tail = primes(k + 1, n)
    for p in primes(7, k):
        mass[p][a % p] = d
    for p, c, f in terms:
        check(integers(p, c, f) and p in tail and 0 <= c < p and f > 0, "término")
        mass[p][c] += f
    pool = {p: d - sum(mass[p]) for p in tail}
    check(min(pool.values()) >= 0, "sobregasto")

    def loads():
        return {x: sum(v[x % p] for p, v in mass.items()) for x in range(1, n + 1)}

    initial = loads()
    free = [x for x in initial if all((x - a) % p for p in primes(7, k))]
    missing = {x: max(0, d - initial[x]) for x in free}
    deficit, reserve = sum(missing.values()), sum(pool.values())
    check(reserve > deficit, "déficit")
    check((len(free), len(tail), len(terms), deficit, reserve) ==
          (430, 103, 463, 2296780, 2300235), "cuentas")
    # Completar una matriz explícita. A cada sitio libre le damos ocho unidades
    # adicionales incluso si ya tenía toda su cuota. Los efectos cruzados suman.
    extra, rem = divmod(reserve - deficit, len(free))
    for x, needed in missing.items():
        amount = needed + extra
        while amount:
            p = next((p for p in tail if pool[p]), None)
            check(p is not None, "reserva agotada", x)
            add = min(amount, pool[p])
            pool[p] -= add
            mass[p][x % p] += add
            amount -= add
    check((extra, rem) == (8, 15) and sum(pool.values()) == rem, "sobrante")
    for p in tail:
        mass[p][0] += pool[p]
    check(all(sum(v) == d and min(v) >= 0 for v in mass.values()), "presupuestos")
    final = loads()
    check(min(final.values()) >= d and min(final[x] for x in free) >= d + extra,
          "carga final")
    return min(final[x] for x in free)


def extra_prices():
    # Anexo independiente. No se restringe ningún primo del prefijo.
    for q, spans in [
        (7, [(239, 268, 14951, 42), (269, 276, 18890, 60), (277, 280, 20159, 10)]),
        (11, [(239, 418, 14951, 49), (419, 576, 45904, 65), (577, 658, 87383, 154),
              (659, 682, 113934, 427)]),
    ]:
        last = 238
        for b, r, total, gap in spans:
            check(b == last + 1 and b <= r, "intervalos", b)
            last = r
            d, t = (b + 1) // 25, (b + 1) // 3
            w = [d + min(x, b + 1 - x, t) for x in range(1, b + 1)]
            check(sum(w) == total and total - cost(w, primes(q, r)) == gap > 0,
                  "anexo", b, r)
        check(last == {7: 280, 11: 682}[q], "extremo del anexo")
    ps = primes(7, 347)
    check(sum(10**6 // p for p in ps) == 1001186 and
          sum(Fraction(1, p) for p in ps) > Fraction(1001, 1000), "uniforme")


def self_test(covers, blocks, mix):
    # Probar la aritmética después de leer los ficheros, sin recurrir a sus huellas.
    faults = []

    def reject(label, fn, *args):
        try:
            fn(*args)
        except Violation as err:
            if err.args[0] == label:
                faults.append(label)
                return
            raise RuntimeError(("otro motivo", label, err.args)) from err
        raise RuntimeError(("se aceptó la alteración", label))

    first = covers[0]
    c = first["residuos"]
    reject("faltan clases", cover, dict(first, residuos=c[:-1]))
    reject("hueco", cover, dict(first, residuos=c[:-1] + [0]))
    reject("residuo", cover, dict(first, residuos=[5] + c[1:]))
    reject("residuo", cover, dict(first, residuos=[False] + c[1:]))
    reject("corte", cover, dict(first, q=7))
    b, r, m, pref, leaves = next(t for t in blocks if t[0] == 449)
    reject("tupla ausente", block, b, r, m, pref, leaves[:-1])
    reject("prefijo", block, b, r, m, [11], leaves)
    reject("tupla ausente", block, 10, *blocks[1][1:])
    reject("precio", block, 11, 11, 8, [7], [[6, [1] + [0] * 7]])
    reject("sobre prefijo", leaf, 7, [7], [], 0, [1] * 7)
    reject("peso", leaf, 7, [7], [], 0, [-1] + [1] * 5 + [0])
    _, _, m, pref, leaves = blocks[-1]
    reject("precio", leaf, m, pref, primes(17, 599), *leaves[0])
    reject("término", mixture, mix[:4] + [[[21, 0, 1]]])
    reject("sobregasto", mixture, mix[:4] + [[[17, 1, 50001], [17, 2, 50000]]])
    reject("déficit", mixture, mix[:4] + [[]])
    print("VIOLATION:", len(faults), "alteraciones rechazadas por la causa prevista")
    return 10


def main(args):
    check(args in ([], ["--self-test"]), "opción")
    report = read("informe.md")
    covers, blocks, mix = (read(name + ".json") for name in
                           ("coberturas", "exclusiones", "barrera"))
    positive = Counter()
    for row in covers:
        positive.update(cover(row))
    check(len(covers) == 72 and positive == Counter(range(239, 683)), "testigos")
    negative, mirrors = exclusions(blocks, report)
    exact = positive.keys() & negative
    check(exact == set(range(239, 599)), "intersección")
    load = mixture(mix)
    extra_prices()
    if args:
        return self_test(covers, blocks, mix)
    print("CONTROL_OK", len(positive), len(negative), len(exact),
          "solo_reflejo", mirrors, "carga_libre_minima", load)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        print("VIOLATION:", str(exc)[:180])
        sys.exit(10)
