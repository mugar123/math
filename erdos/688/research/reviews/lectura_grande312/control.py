"""Revisión B-312. Sin opciones se comprueban testigos, mezclas y últimos hijos.
--completo reconstruye además todos los árboles de B-307, B-309 y B-312.
No importa los verificadores ni la búsqueda. Solo biblioteca estándar.
"""
from argparse import ArgumentParser
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
from io import BytesIO
from math import gcd, prod
from pathlib import Path
import json
import lzma
import struct
import sys


PACK = Path(__file__).resolve().parents[2] / "packets"
A = PACK / "arbol_grande"
F = PACK / "tabla_fija"
R = PACK / "ramas_cortas"
T = PACK / "testigos_siete"
HASH = {
    A / "precios.xz": "4f33f2c5edfbacb4e47b51c02f757e2c1c77fa7143c646a204c49a2c792f56fe",
    A / "coberturas.json": "b89f333581ae44a21df71bed7ac865d64d113bfb2d596d637abaccceab915f63",
    A / "mezclas.json": "f4eb62654b2b343727e33b18d334964a93ea4886ba4cad0027ca691bb084e5e7",
    A / "fases.json": "1ea3fb5876fa3747c7a28b0254bf74415c20d8b5cf98eebde8e5ea4b287267be",
    T / "testigos.json": "662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4",
    F / "coberturas.json": "0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742",
    F / "exclusiones.json": "3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66",
    R / "datos.json.xz": "21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33",
}
# n, último primo, centro anterior, última clase excepcional, libres, cola,
# número de términos, déficit y reserva de la tabla del §5.
CASES = (
    (719, 103, 373, None, 236, 101, 266, 242240, 242880),
    (727, 97, 364, None, 254, 104, 287, 241683, 243668),
    (719, 103, 374, None, 236, 101, 255, 244810, 244997),
    (719, 103, 375, None, 236, 101, 257, 244820, 245002),
    (727, 113, 382, None, 221, 99, 255, 252596, 252776),
    (727, 113, 346, 22, 222, 99, 252, 248086, 248709),
    (727, 113, 347, 23, 222, 99, 249, 247902, 249238),
    (727, 113, 381, 57, 222, 99, 249, 248847, 250114),
    (727, 113, 382, 58, 222, 99, 257, 249757, 250130),
)
BLOCKS = ((631, 726, 107, 22), (727, 732, 127, 71))
ENDS = (23, 23, 29, 41, 47, 53, 71, 71, 79, 97, 101, 97, 101, 107, 127)


def need(ok, reason, *where):
    if not ok:
        raise ValueError(reason, *where)


def data(path):
    s = path.read_bytes()
    need(sha256(s).hexdigest() == HASH[path], "huella", path.name)
    if path.suffix == ".xz":
        s = lzma.decompress(s)
    return s if path.name == "precios.xz" else json.loads(s)


def sieve(n):
    pool = set(range(2, n + 1))
    for f in range(2, n + 1):
        pool.difference_update(range(2 * f, n + 1, f))
    return sorted(pool)


PRIMES = sieve(739)


def primes(lo, hi):
    return [p for p in PRIMES if lo <= p <= hi]


def cover(row):
    n, k, v = row["n"], row["q"], row["residuos"]
    need(type(n) is int and type(k) is int and 239 <= n <= 738, "tamaño")
    need(k == 5 or (k == 7 and n == 733), "corte")
    pp = primes(k, n)
    need(len(v) == len(pp), "lista")
    cols = list(zip(pp, v))
    need(all(type(r) is int and 0 <= r < p for p, r in cols), "residuo")
    d = [sum(x % p == r for p, r in cols) for x in range(1, n + 1)]
    need(min(d) > 0, "hueco", n)
    span = set(range(pp[-1], n + 1))
    need(all(primes(k, t) == pp for t in span), "restricción")
    return span, sum(d) - n, sum(y * (y - 1) // 2 for y in d), d


def witnesses(rows):
    for source, area in [(data(F / "coberturas.json"), (239, 682, 72)),
                         ([r for r in rows if r["q"] == 5], (631, 738, 16))]:
        seen = set()
        w = j = 0
        for e in source:
            span, waste, pairs, _ = cover(e)
            need(e["q"] == 5 and not seen.intersection(span), "tramos")
            seen.update(span)
            w += waste
            j += pairs
        b, t, count = area
        need(seen == set(range(b, t + 1)) and len(source) == count, "coberturas")
    need((w, j) == (3716, 6558), "incidencias")
    seven, = [e for e in rows if e["q"] != 5]
    need([seven] == [e for e in data(T / "testigos.json") if e["n"] == 733], "origen")
    span, w, j, d = cover(seven)
    need((span, w, j, max(d), d[352]) == ({733}, 106, 364, 24, 24), "perfil")
    # Convolución de intervalos de longitudes 244 y 490, como en B-306.
    def extrema(m):
        a, b = 244 % m, 490 % m
        base = (244 * 490 - a * b) // m
        return base + max(0, a + b - m), base + min(a, b)
    cost = sum(extrema(p)[1] for p in primes(11, 733))
    rebate = sum(extrema(11 * p)[0] for p in primes(13, 733))
    gap = 244 * 490 - cost + rebate
    need((cost, rebate, gap) == (120197, 4332, 3695) and gap > 15 * 244, "once")


def mixture(row, case):
    n, k, a, d, terms = row
    b, f, v, r, *counts = case
    need(all(type(t) is int for t in row[:4]) and (n, k, d) == (b, f, 10000), "cabecera")
    pp = primes(7, k)
    s = prod(pp)
    need(0 <= a < s and all(a % p == (r if p == k and r is not None else v % p)
                            for p in pp), "fase")
    U = [x for x in range(1, n + 1) if gcd(x - a, s) == 1]
    M = {p: [0] * p for p in primes(k + 1, n)}
    for p, j, y in terms:
        need(all(type(t) is int for t in (p, j, y)) and p in M and 0 <= j < p and y > 0,
             "término")
        M[p][j] += y
    bal = {p: d - sum(z) for p, z in M.items()}
    need(min(bal.values()) >= 0, "presupuesto")
    debts = {x: max(0, d - sum(z[x % p] for p, z in M.items())) for x in U}
    D, B = sum(debts.values()), sum(bal.values())
    need(B > D, "reserva")
    need([len(U), len(M), len(terms), D, B] == counts, "cuentas")
    # Reparto uniforme del sobrante. Las cargas se recalculan tras completar.
    kappa = len(U)
    L = d * kappa
    M = {p: [y * kappa for y in z] for p, z in M.items()}
    queue = [[p, y * kappa] for p, y in bal.items() if y]
    for x, debt in debts.items():
        pay = debt * kappa + B - D
        while pay:
            p, left = queue[-1]
            y = min(left, pay)
            M[p][x % p] += y
            pay -= y
            queue[-1][1] -= y
            if left == y:
                queue.pop()
    need(not queue, "sobrante")
    for p in pp:
        M[p] = [0] * p
        M[p][a % p] = L
    need(sorted(M) == primes(7, n), "matriz")
    labels = set()
    for u in (a, (n + 1 - a) % s):
        labels.add(u)
        for p, z in M.items():
            need(sum(z) == L and min(z) >= 0 and (p > k or z[u % p] == L), "masa")
        for x in range(1, n + 1):
            load = sum(z[x % p] for p, z in M.items())
            need(load >= L + (B - D if gcd(x - u, s) == 1 else 0), "demanda", n, u, x)
        M = {p: [z[(n + 1 - j) % p] for j in range(p)] for p, z in M.items()}
    return labels


def sums(points, p):
    z = [0] * p
    for x, v in points:
        z[x % p] += v
    return z


def prices(points, tail, stored=None):
    out = [max(sums(points, q)) for q in tail]
    if stored is not None:
        need(out == stored, "máximo")
    return out


def old_proofs():
    first = data(F / "exclusiones.json")
    later = data(R / "datos.json.xz")
    for blocks, bounds in [(first, (7, 598, 680)), (later, (599, 630, 2660))]:
        low, high, count = bounds
        seen = set()
        rows = 0
        for rec in blocks:
            b, t = rec[:2]
            need(low <= b <= t <= high, "bloque antiguo")
            if low == 7:
                m, fixed, leaves = rec[2:]
                need(fixed == primes(7, fixed[-1]), "prefijo")
                s = prod(fixed[:-1])
                levels = [(fixed[-1], leaves)]
            else:
                start, levels = rec[2:]
                need(start == 13, "inicio")
                s = 77
            active = set(range(s))
            for p, leaves in levels:
                need(p in primes(7, b) and prod(primes(7, p)) == s * p, "salto")
                # Se enumeran todas las extensiones por producto y reducción.
                active = {u + j * s for u in active for j in range(p)}
                s *= p
                for a, w in leaves:
                    z = len(w)
                    need(0 <= a < s and p <= z <= b and (low > 7 or z == m), "hoja")
                    need(all(type(v) is int and v >= 0 for v in w), "peso")
                    pts = [(x, v) for x, v in enumerate(w, 1) if v]
                    need(all(gcd(x - a, s) == 1 for x, _ in pts), "cero")
                    need(sum(w) > sum(prices(pts, primes(p + 1, t))), "margen antiguo")
                    for h in range(b - z + 1):
                        active.discard((a + h) % s)
                        active.discard((b + 1 - h - a) % s)
                    rows += 1
            need(not active, "antecedente incompleto", b)
            seen.update(range(b, t + 1))
        need(seen == set(range(low, high + 1)) and rows == count, "historia")


def windows(w, b, cost):
    """Peso útil menos el coste. Barrido central y dos colas monótonas."""
    m = len(w)
    total = sum(w) - cost
    if total <= 0:
        return
    if b >= m:
        for h in range(b - m + 1):
            yield h, total
    else:
        # Ventana de b sitios totalmente dentro de los m.
        z = sum(w[:b]) - cost
        for i in range(m - b + 1):
            if i:
                z += w[b + i - 1] - w[i - 1]
            if z > 0:
                yield -i, z
    # Solape parcial de longitud estrictamente menor que min(b,m).
    size = min(b, m) - 1
    x, y = sum(w[:size]) - cost, sum(w[m - size:]) - cost
    for t in range(size, 0, -1):
        if x <= 0 and y <= 0:
            break
        if x > 0:
            yield b - t, x
        if y > 0:
            yield t - m, y
        x -= w[t - 1]
        y -= w[m - t]


def masks(points, p, a):
    """Máscaras para V_r < z y su reflejo r -> -r, antes de trasladar."""
    groups = sorted((v, r) for r, v in enumerate(sums(points, p)) if p >= 47 or r == a % p)
    costs, pairs = [], [(0, 0)]
    for v, r in groups:
        pos, neg = pairs[-1]
        costs.append(v)
        pairs.append((pos | (1 << r), neg | (1 << (-r % p))))
    return costs, pairs, {r: v for v, r in groups}


def turn(bits, h, p):
    k = h % p
    return ((bits << k) & ((1 << p) - 1)) | (bits >> (p - k))


def audit(bits, parent, b, s, p, m, table, rank, counts):
    """Rehace para cada órbita borrada la primera prueba en el orden de §4."""
    mate = (b + 1 - parent) % s
    if parent > mate:
        return
    while bits:
        r = (bits & -bits).bit_length() - 1
        bits ^= 1 << r
        other = (b + 1 - r) % p
        if parent == mate and r > other:
            continue
        best = None
        for u, digit in ((parent, r), (mate, other)):
            if u in table:
                h, z = table[u]
                k = (digit - h) % p
                if k in rank:
                    value, j = rank[k]
                    key = (value, j, h, z)
                    if value < z and (best is None or key < best):
                        best = key
        need(best is not None, "borrado sin precio")
        val, _, h, z = best
        counts["orbitas"] += 1
        if h < 0 and h + m > b:
            counts["doble"] += 1
        if z == val + 1:
            counts["unidad"] += 1


def erase(live, s, p, b, a, w, cost, family, counts=None):
    vals, pairs, values = family
    removed = 0
    # En el dominio real s > b+m, así que cada padre identifica a lo sumo un h.
    need(s > b + len(w), "período")
    table = {(a + h) % s: (h, z) for h, z in windows(w, b, cost)}
    if counts is not None:
        inv = pow(s, -1, p)
        rank = {r: (val, (r - a) * inv % p) for r, val in values.items()}
    for u, (h, z) in table.items():
        v = (b + 1 - u) % s
        if not (live.get(u) or live.get(v)):
            continue
        direct, inverse = pairs[bisect_left(vals, z)]
        for parent, bits, shift in ((u, direct, h), (v, inverse, b + 1 - h)):
            old = live.get(parent, 0)
            if old:
                new = old & ~turn(bits, shift, p)
                live[parent] = new
                removed += (old ^ new).bit_count()
                if old != new and counts is not None:
                    audit(old ^ new, parent, b, s, p, len(w), table, rank, counts)
    return removed


def extract(live, s, p, b):
    # Se combina el padre con cada resto superviviente solo al acabar el nivel.
    inv = pow(s, -1, p)
    out = set()
    for u, bits in live.items():
        while bits:
            r = (bits & -bits).bit_length() - 1
            y = u + s * ((r - u) * inv % p)
            need(y % s == u and y % p == r and 0 <= y < s * p, "hijo")
            out.add(y)
            bits ^= 1 << r
    need(out == {(b + 1 - y) % (s * p) for y in out}, "simetría")
    return out


def read_vector(stream, n, width):
    need(width in (1, 2, 4), "ancho")
    return struct.unpack("<" + str(n) + {1: "B", 2: "H", 4: "I"}[width], stream.read(width * n))


def row(stream, s, p, targets, tail):
    a, m, dw, dc = map(int, stream.readline().split())
    need(0 <= a < s * p and m in targets, "ancla")
    modulus = s if p >= 47 else s * p
    sites = [x for x in range(1, m + 1) if gcd(x - a, modulus) == 1]
    raw = read_vector(stream, len(sites), dw)
    pts = [(x, y) for x, y in zip(sites, raw) if y]
    w = [0] * m
    for x, y in pts:
        w[x - 1] = y
    short = sum(q < m for q in tail)
    disk = list(read_vector(stream, short, dc)) + [max(w)] * (len(tail) - short)
    actual = prices(pts, tail, disk)
    need(sum(w) - sum(c for q, c in zip(tail, actual) if q <= m) >= 5, "margen")
    return a, w, actual, masks(pts, p, a)


def closed(active):
    need(not any(active.values()), "fases abiertas")


def trees(raw, front, complete):
    stream = BytesIO(raw)
    ends, tally = {}, Counter()
    for low, high, last, last_rows in BLOCKS:
        targets, order = primes(low, high), primes(19, last)
        b0, pen = targets[-1], order[-2]
        if complete:
            header = tuple(map(int, stream.readline().split()))
            need(header == (low, high, len(order), 47, 1), "bloque")
            s = prod(primes(7, 17))
            active = {b: set(range(s)) for b in targets}
        else:
            marker = f"{last} {last_rows}\n".encode()
            need(raw.count(marker) == 1, "marca")
            stream.seek(raw.index(marker))
            order = [last]
            s = prod(primes(7, pen))
            active = {b0: front[b0, pen]}
        tail_sizes = Counter()
        for p in order:
            new, count = map(int, stream.readline().split())
            need(new == p and prod(primes(7, p)) == s * p and p <= low, "nivel")
            need(count > 0 and (p != last or count == last_rows), "filas")
            tail = primes(p + 1, high)
            lengths = {b: len(primes(p + 1, b)) for b in active}
            live = {b: dict.fromkeys(group, (1 << p) - 1) for b, group in active.items() if group}
            # Antes de usar una hoja, todos los bits de todos los padres existen.
            before = sum(len(t) * p for t in live.values())
            sizes = sum((len(t) * p + 1) // 2 for t in live.values())
            previous = tail_sizes["orbitas"]
            removed = 0
            for _ in range(count):
                a, w, costs, family = row(stream, s, p, targets, tail)
                uses = 0
                for b in live:
                    x = erase(live[b], s, p, b, a, w, sum(costs[:lengths[b]]), family, tail_sizes)
                    removed += x
                    if x:
                        uses += 1
                        tally["b<m" if b < len(w) else "b>m" if b > len(w) else "b=m"] += x
                tally["varios"] += uses > 1
                need(uses > 0, "fila sin uso")
                tally["maximos"] += len(tail)
            active = {b: extract(group, s, p, b) for b, group in live.items()}
            after = sum(map(len, active.values()))
            need(after + removed == before, "balance")
            for b, survivors in active.items():
                if not survivors:
                    ends[b] = p
                if (b, p) in front:
                    if (b, p) == (727, 97):
                        need(front[b, p] <= survivors, "control central")
                    else:
                        need(survivors == front[b, p], "frontera")
            s *= p
            reps = sum((len(t) + 1) // 2 for t in active.values())
            need(tail_sizes["orbitas"] - previous == sizes - reps, "balance de órbitas")
            tail_sizes["hijos"] += before
            tail_sizes["filas"] += count
            if complete:
                print("NIVEL", low, p, before, sizes, count, after, reps, flush=True)
        closed(active)
        n = {631: (5695866, 22854), 727: (1056865, 28986)}[low] if complete else (
            {631: 642, 727: 1270}[low], last_rows)
        need((tail_sizes["hijos"], tail_sizes["filas"]) == n, "totales")
        if complete and low == 631:
            need(tail_sizes["doble"] == 1669886, "dos recortes")
        tally.update(tail_sizes)
    need(not stream.read(), "sobran datos")
    if complete:
        need(ends == dict(zip(primes(631, 732), ENDS)), "cierres")
        need(tally["varios"] == 17339 and tally["unidad"] > 0, "usos")
        need((tally["b<m"], tally["b=m"], tally["b>m"]) == (5004896, 1710201, 320),
             "tamaños objetivo")
    print("CUENTAS", dict(tally))


def geometry():
    for m in range(1, 7):
        for bits in range(1 << m):
            w = [(bits >> i) & 1 for i in range(m)]
            for b in range(1, 8):
                for cost in range(m + 1):
                    direct = {}
                    for h in range(1 - m, b):
                        val = sum(v for x, v in enumerate(w, 1) if 1 <= x + h <= b) - cost
                        if val > 0:
                            direct[h] = val
                    need(dict(windows(w, b, cost)) == direct, "recorte", m, b, bits, cost)


def adverse(rows, mixes, raw):
    rejected = []

    def reject(expected, action):
        try:
            action()
        except ValueError as exc:
            if exc.args[0] == expected:
                rejected.append(expected)
                return
            raise RuntimeError(("causa distinta", expected, exc.args)) from exc
        raise RuntimeError(("alteración aceptada", expected))

    e, = [v for v in rows if v["q"] == 7]
    residues = e["residuos"]
    for label, bad in [("lista", residues[:-1]), ("residuo", [False] + residues[1:]),
                       ("hueco", [4] + residues[1:])]:
        reject(label, lambda: cover(dict(e, residuos=bad)))
    base = mixes[0][:4]
    for label, terms in [("reserva", []), ("término", [[103, 1, 1]]),
                         ("presupuesto", [[107, 0, 9000], [107, 1, 1001]])]:
        reject(label, lambda: mixture(base + [terms], CASES[0]))
    reject("fase", lambda: mixture(mixes[5][:2] + [346] + mixes[5][3:], CASES[5]))

    # Dos recortes que por separado dejan seis unidades y juntos solo cinco.
    clip = dict(windows([1] * 7, 5, 5))
    reject("igualdad", lambda: need(-1 in clip, "igualdad"))
    pts = [(1, 1)]
    reject("máximo", lambda: prices(pts, [53], [0]))
    reject("máximo", lambda: prices(pts, [53], []))
    # En 47 solo dos de los 94 hijos conservan el precio unitario completo.
    s = prod(primes(7, 43))
    live = dict.fromkeys((0, 48), (1 << 47) - 1)
    removed = erase(live, s, 47, 47, 0, [1] + [0] * 46, 0, masks(pts, 47, 0))
    need(removed == 92 and live == {0: 2, 48: 1}, "hermanos")
    reject("fases abiertas", lambda: closed(live))
    reject("simetría", lambda: extract({0: 2}, s, 47, 47))

    # Retirar la última fila real de cada árbol, manteniendo todos sus hijos.
    for low, high, p, count in BLOCKS:
        b = primes(low, high)[-1]
        pen = primes(7, p)[-2]
        s = prod(primes(7, pen))
        parents = set()
        for item, case in zip(mixes, CASES, strict=True):
            if case[:2] == (b, pen):
                parents.update(mixture(item, case))
        live = dict.fromkeys(parents, (1 << p) - 1)
        handle = BytesIO(raw)
        handle.seek(raw.index(f"{p} {count}\n".encode()))
        handle.readline()
        for _ in range(count - 1):
            a, w, costs, family = row(handle, s, p, primes(low, high), primes(p + 1, high))
            erase(live, s, p, b, a, w, sum(costs), family)
        pending = extract(live, s, p, b)
        reject("fases abiertas", lambda: closed({b: pending}))
    print("VIOLATION:", len(rejected), "alteraciones rechazadas por su causa")
    return 10


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--completo", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    rows = data(A / "coberturas.json")
    mixes = data(A / "mezclas.json") + data(A / "fases.json")
    raw = data(A / "precios.xz")
    if args.self_test:
        return adverse(rows, mixes, raw)
    witnesses(rows)
    geometry()
    front = {}
    for item, case in zip(mixes, CASES, strict=True):
        front.setdefault(case[:2], set()).update(mixture(item, case))
    need({k: len(v) for k, v in front.items()} == {(719, 103): 6, (727, 97): 1, (727, 113): 10},
         "pares")
    if args.completo:
        old_proofs()
    trees(raw, front, args.completo)
    print("CONTROL_OK B-312", "completo 7..732" if args.completo else "corto 642+1270 hijos",
          "mezclas 9 fases 6+10")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, lzma.LZMAError, struct.error) as error:
        if "--self-test" in sys.argv:
            raise
        print("VIOLATION:", str(error)[:200])
        sys.exit(10)
