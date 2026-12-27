"""B-312, verificación exclusivamente entera. Python estándar.

Por defecto, controla las coberturas, las mezclas, la huella y un tramo entero.
--completo comprueba todas las exclusiones. --frontera añade las mezclas
de todos los pares supervivientes al penúltimo nivel de cada bloque.
--directo comprueba todas las exclusiones sin empaquetar
ni identificar por reflexión las fases al levantar. --historia añade los datos
de B-307 y B-309, disponibles en la copia completa del proyecto.
"""
from argparse import ArgumentParser
from array import array
from bisect import bisect_left, bisect_right
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate
from math import isqrt, prod
from pathlib import Path
import json
import lzma
import sys


HERE = Path(__file__).resolve().parent
DATA = HERE / "precios.xz"
SHA256 = "4f33f2c5edfbacb4e47b51c02f757e2c1c77fa7143c646a204c49a2c792f56fe"
BLOCKS = ((631, 726), (727, 732))
EXAMPLES = ((719, 103, 373), (727, 97, 364))
SAMPLE = 647


def require(condition, label, *context):
    if not condition:
        raise ValueError((label, *context))


def primes(a, b):
    return [p for p in range(a, b + 1)
            if p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))]


def cover(row, lower=631):
    n, q, residues = row["n"], row["q"], row["residuos"]
    require(type(n) is int and type(q) is int and lower <= n <= 738, "tamaño")
    require(q == 5 or (q == 7 and n == 733), "corte")
    P = primes(q, n)
    require(len(residues) == len(P), "primos", n)
    hits = bytearray(n)
    for p, r in zip(P, residues):
        require(type(r) is int and 0 <= r < p, "residuo", p, r)
        for i in range((r - 1) % p, n, p):
            hits[i] = 1
    require(all(hits), "hueco", n)
    return set(range(P[-1], n + 1))


def exclude_eleven():
    """Se reproduce para n=733 el descuento de la intersección con el 11 de B-306."""
    n = 733
    w = [min(x, n + 1 - x, n // 3) for x in range(1, n + 1)]
    cost = overlap = 0
    for p in primes(11, n):
        cost += max(sum(w[r::p]) for r in range(p))
        if p > 11 and 11 * p <= n:
            overlap += min(sum(w[r::11 * p]) for r in range(11 * p))
    require(cost - overlap < sum(w), "corte 11")
    return sum(w), cost, overlap


def old_level(active, b, r, fixed, rows, width=None):
    """Prueba directa de los datos de B-307 y B-309, sin importar sus programas."""
    M = prod(fixed)
    for a, w in rows:
        m = len(w)
        require(type(a) is int and 0 <= a < M and max(fixed) <= m <= b, "hoja previa")
        require(width is None or m == width, "longitud previa")
        require(all(type(v) is int and v >= 0 for v in w), "peso previo")
        for p in fixed:
            require(not any(w[(a - 1) % p::p]), "prefijo previo")
        cost = sum(max(sum(w[j::q]) for j in range(q)) for q in primes(max(fixed) + 1, r))
        require(sum(w) > cost, "precio previo")
        for h in range(b - m + 1):
            active.discard((a + h) % M)
            active.discard((h + m + 1 - a) % M)


def history():
    earlier = HERE.parent / "tabla_fija"
    short = HERE.parent / "ramas_cortas"
    positive = set()
    for row in json.loads((earlier / "coberturas.json").read_bytes()):
        require(row["q"] == 5, "corte previo")
        positive.update(cover(row, 239))
    require(positive == set(range(239, 683)), "coberturas previas")
    negative = set()
    count = 0
    for b, r, m, P, rows in json.loads((earlier / "exclusiones.json").read_bytes()):
        require(7 <= b <= r <= 598 and P == primes(7, max(P)) and max(P) <= b, "bloque previo")
        active = set(range(prod(P)))
        old_level(active, b, r, P, rows, m)
        require(not active, "fases de B-307", b)
        count += len(rows)
        negative.update(range(b, r + 1))
    require(negative == set(range(7, 599)), "exclusiones de B-307")
    prior = json.loads(lzma.decompress((short / "datos.json.xz").read_bytes()))
    for b, r, start, levels in prior:
        require(599 <= b <= r <= 630 and start == 13, "tramo de B-309")
        M = 77
        active = set(range(M))
        for p, rows in levels:
            P = primes(7, p)
            require(P[-1] == p and prod(P) == M * p and p <= b, "nivel de B-309")
            active = lift(active, M, p, True)
            M *= p
            old_level(active, b, r, P, rows)
            count += len(rows)
        require(not active, "fases de B-309", b)
        negative.update(range(b, r + 1))
    require(negative == set(range(7, 631)), "exclusiones anteriores")
    print("ANTERIORES", min(negative), max(negative), count, min(positive), max(positive))


def frontier_cases():
    # Cada par se representa una sola vez. Las cuatro últimas fases usan
    # la clase de a hasta 109 y una clase distinta r en 113.
    cases = [(719, 103, a) for a in (373, 374, 375)] + [(727, 113, 382)]
    S = prod(primes(7, 109))
    for a, r in ((346, 22), (347, 23), (381, 57), (382, 58)):
        u = a + S * ((r - a) * pow(S, -1, 113) % 113)
        cases.append((727, 113, u))
    return tuple(cases)


def frontier_phases(b, p, M, actual, direct):
    A = {a for n, k, a in frontier_cases() if n == b and k == p}
    if not A:
        raise ValueError(("falta una frontera", b, p))
    A.update((b + 1 - a) % M for a in A.copy())
    if not direct:
        c = (b + 1) // 2
        A = {min((a - c) % M, (c - a) % M) for a in A}
    require(A == actual, "frontera", b, p)


def mixture(row, allowed=EXAMPLES):
    n, k, center, d, terms = row
    require((n, k, center) in allowed and type(d) is int and d > 0, "mezcla")
    P = primes(7, k)
    needs = {i: d for i in range(1, n + 1) if all((i - center) % p for p in P)}
    reserve = dict.fromkeys(primes(k + 1, n), d)
    for q, r, value in terms:
        require(type(q) is int and type(r) is int and type(value) is int
                and q in reserve and 0 <= r < q and value > 0, "término")
        reserve[q] -= value
        require(reserve[q] >= 0, "presupuesto", q)
        for x in range(r or q, n + 1, q):
            if x in needs:
                needs[x] -= value
    deficit = sum(max(v, 0) for v in needs.values())
    free = sum(reserve.values())
    require(deficit < free, "déficit")
    return n, k, center, d, len(needs), len(reserve), len(terms), deficit, free


def get_unsigned(stream, length, size):
    require(size in (1, 2, 4), "ancho")
    raw = stream.read(length * size)
    require(len(raw) == length * size, "truncado")
    values = array({1: "B", 2: "H", 4: "I"}[size])
    if values.itemsize != size:
        return [int.from_bytes(raw[i:i + size], "little") for i in range(0, len(raw), size)]
    values.frombytes(raw)
    if sys.byteorder != "little":
        values.byteswap()
    return values


def read_row(stream, prefix, Q, modulus, sizes):
    a, m, dw, dc = map(int, stream.readline().split())
    require(0 <= a < modulus and m in sizes, "ancla", a, m)
    # Los sitios forzosamente nulos se omiten en disco.
    mask = bytearray([1]) * m
    for p in prefix:
        start = (a - 1) % p
        mask[start::p] = bytes(len(mask[start::p]))
    prices = iter(get_unsigned(stream, sum(mask), dw))
    w = [next(prices) if flag else 0 for flag in mask]
    # Si q >= m, ninguna clase puede contener más de un sitio.
    C = list(get_unsigned(stream, bisect_left(Q, m), dc))
    C.extend([max(w)] * (len(Q) - len(C)))
    return a, w, C


@lru_cache(None)
def tables(m, width, Q):
    """Máscaras para plegar y comparar las sumas por clases sin acarreos."""
    plan = []
    for p in Q:
        if p >= m:
            break
        s = p * width
        mask = (1 << s) - 1
        ones = mask // ((1 << width) - 1)
        guard = ones << (width - 1)
        folds = []
        step = 2 * p
        while step < m:
            folds.append((width * step, (1 << (width * step)) - 1))
            step *= 2
        plan.append((s, mask, ones, guard, folds[::-1]))
    return plan


def packed(w, width):
    digits = array("H" if width == 16 else "I", w)
    if digits.itemsize * 8 != width:
        return sum(x << (width * i) for i, x in enumerate(w))
    if sys.byteorder != "little":
        digits.byteswap()
    return int.from_bytes(digits, "little")


def check_prices(prefix, Q, a, w, C, direct):
    for p in prefix:
        require(not any(w[(a - 1) % p::p]), "prefijo", p, a)
    m = len(w)
    require(len(C) == len(Q) and Q, "cola")
    if direct:
        for q, cost in zip(Q, C):
            classes = [0] * q
            for i, v in enumerate(w):
                classes[i % q] += v
            require(max(classes) == cost, "máximo", q)
        return
    high = max(w)
    require(all(c == high for c in C[bisect_left(Q, m):]), "clases unitarias")
    bound = high * ((m - 1) // Q[0] + 1)
    width = 16 if bound < 1 << 15 else 32
    require(max(bound, max(C)) < 1 << (width - 1), "acarreo")
    W = packed(w, width)
    for c, (s, mask, ones, guard, folds) in zip(C, tables(m, width, Q)):
        z = W
        for shift, limit in folds:
            z = (z & limit) + (z >> shift)
        z = (z & mask) + (z >> s)
        if (guard + c * ones - z) & guard != guard:
            raise ValueError(("máximo", s // width))


def lift(active, S, p, direct):
    # En el modo directo son fases absolutas. En el otro son distancias al centro.
    if direct:
        return {x + j * S for x in active for j in range(p)}
    M = S * p
    return {min(v, M - v) for x in active for v in range(x, M, S)}


def intervals(pre, b, cost):
    """Traslaciones cuyo peso útil supera cost, incluidos los dos recortes."""
    m = len(pre) - 1
    start = 1 - bisect_left(pre, pre[-1] - cost)
    stop = b + 1 - bisect_right(pre, cost)
    for h in range(start, stop):
        if h < 0 and b - h < m and pre[b - h] - pre[-h] <= cost:
            continue
        yield h


def direct_intervals(pre, b, cost):
    """Recuento alternativo. Descarta a uno y otro lado por separado."""
    m = len(pre) - 1
    left = right = 0
    while left < m and pre[m] - pre[left + 1] > cost:
        left += 1
    while right < m and pre[m - right - 1] > cost:
        right += 1
    for h in range(-left, b - m + right + 1):
        if pre[min(m, b - h)] - pre[max(0, -h)] > cost:
            yield h


def erase(active, S, p, family, a, w, C, domains, direct):
    """Excluye solo los hijos que satisfacen la desigualdad estricta."""
    M = S * p
    pre = list(accumulate(w, initial=0))
    labels = [(0, a)]
    if family:
        labels = sorted((sum(w[(c - 1) % p::p]), c) for c in range(a, a + M, S))
    removed = 0
    for b, stop in domains:
        need = active[b]
        if not need:
            continue
        paid = sum(C[:stop])
        before = len(need)
        for value, anchor in labels:
            target = paid + value
            if target >= pre[-1]:
                break
            if direct:
                for h in direct_intervals(pre, b, target):
                    need.discard((anchor + h) % M)
                    need.discard((b + 1 - anchor - h) % M)
            else:
                center = ((b + 1) * ((M + 1) // 2)) % M
                u = anchor - center
                for h in intervals(pre, b, target):
                    t = (u + h) % M
                    need.discard(t if 2 * t <= M else M - t)
        removed += before - len(need)
    return removed


def strict(w, Q, C):
    gap = sum(w) - sum(C[:bisect_right(Q, len(w))])
    require(gap > 0, "margen")
    return gap


def done(active):
    require(not any(active.values()), "fases pendientes", [len(t) for t in active.values()])


def block(stream, expected, sample, direct, detail, frontier=False):
    low, high, nlevels, family_from, sparse = map(int, stream.readline().split())
    require((low, high) == expected and family_from >= 19 and sparse == 1, "bloque")
    sizes = [low] + primes(low + 1, high)
    targets = [sample] if sample else sizes
    require(all(b in sizes for b in targets), "muestra")
    fixed = primes(7, 17)
    S = prod(fixed)
    active = {b: set(range(S if direct else S // 2 + 1)) for b in targets}
    order = primes(19, low)
    require(0 < nlevels < len(order), "niveles")
    checked = 0
    seen_frontier = False
    for expected_p in order[:nlevels]:
        p, count = map(int, stream.readline().split())
        require(p == expected_p and count > 0, "primo nuevo", p)
        family = p >= family_from
        fixed.append(p)
        prefix = fixed[:-1] if family else fixed
        Q = tuple(primes(p + 1, high))
        M = S * p
        for b in targets:
            active[b] = lift(active[b], S, p, direct)
        initial = sum(map(len, active.values()))
        domains = [(b, bisect_right(Q, b)) for b in targets]
        folds = 0
        margins = []
        for _ in range(count):
            a, w, C = read_row(stream, prefix, Q, M, sizes)
            delta = erase(active, S, p, family, a, w, C, domains, direct)
            # En la prueba corta se pueden ignorar las filas que no borran nada.
            if delta or not sample:
                check_prices(prefix, Q, a, w, C, direct)
                margins.append(strict(w, Q, C))
                checked += 1
            if delta:
                folds += 1
        S = M
        if frontier and (low, p) in ((631, 103), (727, 113)):
            b = sizes[-1]
            frontier_phases(b, p, M, active[b], direct)
            seen_frontier = True
        if detail:
            print("NIVEL", low, high, p, initial, count, folds, min(margins or [0]),
                  [len(active[b]) for b in targets], flush=True)
        if sample and not any(active.values()):
            break
    require(not frontier or seen_frontier, "nivel de frontera ausente", low)
    done(active)
    return checked


def reject(action, expected):
    try:
        action()
    except ValueError as error:
        require(error.args[0][0] == expected, "causa distinta", expected, error.args[0])
        return
    raise RuntimeError(("se aceptó la alteración", expected))


def adverse(rows, mixes):
    entry = rows[0]
    reject(lambda: cover(dict(entry, residuos=entry["residuos"][:-1])), "primos")
    reject(lambda: cover(dict(entry, residuos=[0] * len(entry["residuos"]))), "hueco")
    reject(lambda: mixture(mixes[0][:4] + [[]]), "déficit")
    with lzma.open(DATA, "rb") as stream:
        lo, hi, _, _, _ = map(int, stream.readline().split())
        p, _ = map(int, stream.readline().split())
        fixed = primes(7, p)
        Q = tuple(primes(p + 1, hi))
        a, w, C = read_row(stream, fixed, Q, prod(fixed), primes(lo, hi))
    check_prices(fixed, Q, a, w, C, True)
    h = w.copy()
    h[(a - 1) % 7] = 1
    reject(lambda: check_prices(fixed, Q, a, h, C, False), "prefijo")
    reject(lambda: strict([0] * len(w), Q, [0] * len(C)), "margen")
    bad = [0] + C[1:]
    reject(lambda: check_prices(fixed, Q, a, w, bad, False), "máximo")
    reject(lambda: check_prices(fixed, Q, a, w, bad, True), "máximo")
    # Una sola hoja de la primera fibra no elimina todos sus hijos.
    base = prod(fixed[:-1])
    need = {len(w): lift({a % base}, base, p, True)}
    deleted = erase(need, base, p, False, a, w, C,
                    [(len(w), bisect_right(Q, len(w)))], True)
    require(a not in need[len(w)] and 0 < deleted < p, "cobertura parcial")
    reject(lambda: done(need), "fases pendientes")
    S = prod(primes(7, 53))
    children = lift({13}, S, 59, True)
    require(len(children) == 59 and max(children) > 2**64, "ensayo grande")
    reject(lambda: frontier_phases(719, 103, prod(primes(7, 103)), {13, 14}, False),
           "frontera")
    print("VIOLATION: se rechazaron nueve alteraciones de primos, clases, mezcla, precios y ramas")
    return 10


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--detalle", action="store_true")
    parser.add_argument("--completo", action="store_true")
    parser.add_argument("--directo", action="store_true")
    parser.add_argument("--historia", action="store_true")
    parser.add_argument("--frontera", action="store_true")
    args = parser.parse_args()
    require(sha256(DATA.read_bytes()).hexdigest() == SHA256, "huella")
    rows = json.loads((HERE / "coberturas.json").read_bytes())
    mixes = json.loads((HERE / "mezclas.json").read_bytes())
    if args.self_test:
        return adverse(rows, mixes)
    if args.historia:
        history()
    t, c, z = exclude_eleven()
    if args.detalle:
        print("ONCE", t, c, z)
    seen = {5: set(), 7: set()}
    for row in rows:
        hit = cover(row)
        seen[row["q"]].update(hit)
    needed = {x for lo, hi in BLOCKS for x in range(lo, hi + 1)}
    require(seen[5] == set(range(631, 739)) and seen[7] == {733}, "coberturas")
    require(tuple(tuple(m[:3]) for m in mixes) == EXAMPLES, "mezclas")
    for m in mixes:
        stats = mixture(m)
        if args.detalle:
            print("MEZCLA", *stats)
    if args.frontera:
        rows = [mixes[0]] + json.loads((HERE / "fases.json").read_bytes())
        expected = frontier_cases()
        require(tuple(tuple(m[:3]) for m in rows) == expected, "lista de la frontera")
        for m in rows:
            stats = mixture(m, expected)
            if args.detalle:
                print("FRONTERA", *stats)
    with lzma.open(DATA, "rb") as stream:
        if args.completo or args.directo or args.historia or args.frontera:
            count = sum(block(stream, t, None, args.directo, args.detalle, args.frontera)
                        for t in BLOCKS)
            require(not stream.read(1), "datos sobrantes")
            print("CONTROL_OK", "directo" if args.directo else "completo", len(needed), count)
        else:
            count = block(stream, BLOCKS[0], SAMPLE, False, args.detalle)
            print("CONTROL_OK corto", SAMPLE, 652, count, "usar --completo para todos los tamaños")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, EOFError, OSError, lzma.LZMAError) as err:
        print("VIOLATION:", str(err)[:200])
        sys.exit(10)
