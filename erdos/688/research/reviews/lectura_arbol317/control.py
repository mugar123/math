"""Revisión independiente de B-317. Ejecutar en el árbol del proyecto, sin Lean."""
from hashlib import sha256
from functools import cache
from itertools import zip_longest
from math import prod
from operator import add
from pathlib import Path
import json
import lzma
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[3]
PACKETS = ROOT / "research/packets"
ARCHIVE = PACKETS / "ramas_cortas/datos.json.xz"
FULL = "--completo" in sys.argv[1:]
# r, número de fases pendientes tras cada nivel, comenzando en el 13.
BLOCKS = [(600, [13, 0]), (606, [125, 0]), (612, [173, 0]),
          (616, [237, 15, 0]), (618, [373, 73, 0]), (630, [601, 135, 4, 0])]
TABLE = re.compile(r"^private def table(\d+)p(\d+) : List Ticket :=\n  \[([^\]]+)\]$", re.M)
ITEM = re.compile(r"⟨(\d+),0x([a-f0-9]+),(\d+),0x([a-f0-9]+)⟩")
DEFS = re.compile(r"^private def ((?:primes|front|rest)\d+(?:p\d+)?) : List ℕ := (\[.*\])$", re.M)
HASH = {
    "PriceLift": "b2fccb98e5bc1ac2c33346326dcec7d6c7ada99ed53626d3c02d7f65b8c3ccb9",
    "PriceBranch": "5969fdb6b303298a17c48fe3bb6b20d6ee3366fc7bfb33007381824169a59c83",
    "PriceMore": "9d479db4e04278f7135449a9af9f5266551ec965427c26035de96f6b245f7cb4",
    "PriceBlocks": "e39dc31c41fc035ba8371682e131ba7864528342816e2785a5e296bd739607ec",
    "PriceExact": "6da254cf5bd88c4c613b414b43deded4243118c08878c683ce3e007907097171",
    "CoverData": "1e6cd096f40174947fd15dea0abb83d347d0673eb103f09f4effcfcd4129966f",
}


def need(test, cause):
    if not test:
        raise ValueError(cause)


def sieve(n):
    ok = [False, False] + [True] * (n - 1)
    for d in range(2, n + 1):
        if ok[d]:
            for i in range(d * d, n + 1, d):
                ok[i] = False
    return [p for p in range(5, n + 1) if ok[p]]


def digits(raw, size):
    need(len(raw) <= 8 * size, "longitud codificada")
    return struct.unpack(f">{size}I", bytes.fromhex(raw.zfill(8 * size)))[::-1]


def tables(code):
    result = {}
    for r, p, data in TABLE.findall(code):
        key = int(r), int(p)
        need(key not in result, "tabla duplicada")
        result[key] = data.split(",\n   ")
    need(sum(map(len, result.values())) == code.count("⟨") == 2660, "delimitadores")
    return result


def compare_size(rows, source):
    need(len(rows) == len(source), "frontera entre tablas")


def maximum(w, p, largest):
    # Partir la lista en filas de longitud p. Cada columna es una clase.
    if p >= len(w):
        return largest
    if 2 * p >= len(w):
        return max(largest, max(map(add, w, w[p:])))
    rows = (w[i:i + p] for i in range(0, len(w), p))
    return max(map(sum, zip_longest(*rows, fillvalue=0)))


@cache
def units(p, width):
    one = ((1 << (8 * p * width)) - 1) // ((1 << (8 * width)) - 1)
    return one, one << (8 * width - 1)


def exact_maximum(raw, width, p, t):
    # Sumar directamente las filas como naturales, incluso la última incompleta.
    # Cada columna suma menos de media base por la elección previa de width.
    if t >= 1 << (8 * width - 1):
        return False
    step = p * width
    sums = sum(int.from_bytes(raw[i:i + step], "little") for i in range(0, len(raw), step))
    one, guards = units(p, width)
    diff = guards + t * one - sums
    # Todas las columnas son ≤ t y alguna de ellas es > t - 1.
    return diff & guards == guards and (diff - one) & guards != guards


def prices(w, a, front, rest, caps):
    largest = max(w)
    need(largest < 2**20 and sum(w) < 2**31, "guarda")
    need(all(not any(w[(a - 1) % f::f]) for f in front), "clase ya cubierta")
    height = (len(w) + min(rest) - 1) // min(rest) if rest else len(w)
    width = 2 if largest * height < 2**15 else 4
    raw = struct.pack(f"<{len(w)}" + ("H" if width == 2 else "I"), *w)
    for p, cap in zip(rest, caps, strict=True):
        need(exact_maximum(raw, width, p, cap), "máximo por primo")
        if FULL:
            need(maximum(w, p, largest) == cap, "máximo por columnas")
    margin = sum(w) - sum(caps)
    need(margin > 0, "margen")
    return margin


def leaf(text, source, b, front, rest):
    fields = ITEM.fullmatch(text)
    need(fields, "sintaxis de hoja")
    length, code, anchor, costs = fields.groups()
    m, a = int(length), int(anchor)
    need(front[-1] <= m <= b < 2048 and 0 <= a < prod(front), "ventana o fase")
    w = digits(code, m)
    u, v = source
    need(type(u) is int and a == u and all(type(x) is int for x in v) and
         w == tuple(v), "fila de B-309")
    return a, m, prices(w, a, front, rest, digits(costs, len(rest)))


def lift(s, z, p):
    # Réplica literal de spread. El argumento z puede tener bits de índice ≥ s.
    v = 0
    low = z & ((1 << s) - 1)
    for _ in range(p):
        v = (v << s) | low
    return v


def strip(s, start, length):
    z = ((1 << length) - 1) << (start % s)
    return z | (z >> s)


def children(s, pending, p):
    # Resolver en cada rama el sistema j = u (mod s), j = d (mod p).
    inv = pow(s, -1, p)
    out = {u + s * ((d - u) * inv % p) for u in pending for d in range(p)}
    need(len(out) == len(pending) * p, "hijos CRT")
    return out


def complement(s, z, pending):
    raw = (z & ((1 << s) - 1)).to_bytes((s + 7) // 8, "little")
    need(sum(map(int.bit_count, raw)) + len(pending) == s and
         all(0 <= j < s and not (raw[j // 8] >> (j % 8) & 1) for j in pending),
         "complemento de fases")


def remove(pending, s, b, a, m):
    # Reflejar toda la ventana en el intervalo [1,b], recorriendo h al revés.
    for h in range(b - m + 1):
        pending.discard((a + h) % s)
        pending.discard((b + 1 - (a + h)) % s)


def redundancy(b, levels):
    # Contar hojas distintas por fase final, incluyendo todas las fases del padre.
    freq = bytearray(77)
    records = []
    for s, p, rows in levels:
        freq *= p
        need(len(freq) == s, "periodo de los recuentos")
        for i, (a, m) in enumerate(rows, 1):
            marks = {(x + h) % s for x in (a, m + 1 - a) for h in range(b - m + 1)}
            for u in marks:
                freq[u] += 1
            records.append((s, p, i, marks))
    singletons = freq.count(1)
    need(singletons + freq.count(2) == len(freq), "multiplicidad de las hojas")
    unused = {(b, p, i) for s, p, i, marks in records
              if not any(1 in freq[u::s] for u in marks)}

    # Prescindir de todas ellas a la vez podría reabrir una fase múltiple.
    pending = set(range(77))
    for s, p, rows in levels:
        pending = children(s // p, pending, p)
        for i, (a, m) in enumerate(rows, 1):
            if (b, p, i) not in unused:
                remove(pending, s, b, a, m)
    need(not pending, "eliminación conjunta")
    return unused, singletons


def audit_branch(code, data):
    groups = tables(code)
    defs = DEFS.findall(code)
    lists = {name: json.loads(raw) for name, raw in defs}
    need(len(lists) == len(defs) == 38, "listas")
    need(len(groups) == 16 and len(data) == 6, "niveles")
    first = 599
    count = weights = caps = expansions = tails = private = 0
    redundant = set()
    for (r, sizes), (b, end, start, levels) in zip(BLOCKS, data, strict=True):
        need((b, end, start) == (first, r, 13) and len(levels) == len(sizes), "tramo")
        need(f"theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :\n"
             "    ¬Feasible 7 n := by" in code, "tipo de exclusión")
        all_p = sieve(r)[1:]
        need(lists[f"primes{r}"] == all_p, "primos del bloque")
        s, pending, z = 77, set(range(77)), 0
        history = []
        for i, (p, source) in enumerate(levels, 3):
            label = f"{r}p{p}"
            front, rest = lists["front" + label], lists["rest" + label]
            need(front == all_p[:i] and p == front[-1] and rest == all_p[i:], "partición")
            rows = groups[r, p]
            compare_size(rows, source)
            s0 = s
            s = prod(front)
            need(s == p * s0 and f"Prefix {s} front{label} := by" in code, "periodo")
            pending = children(s0, pending, p)
            z = lift(s0, z, p)
            complement(s, z, pending)
            expansions += len(pending)
            if (r, p) == (600, 17):
                need({j % 17 for j in pending if j % 1001 == 300} == set(range(17)),
                     "extensiones del centro")
            margins = []
            recorded = []
            for row, item in zip(rows, source, strict=True):
                a, m, margin = leaf(row, item, b, front, rest)
                margins.append(margin)
                d = b - m + 1
                marks = strip(s, a, d) | strip(s, m + 1 + s - a, d)
                recorded.append((a, m))
                z |= marks
                remove(pending, s, b, a, m)
                count += 1
                weights += m
                caps += len(rest)
            history.append((s, p, recorded))
            tails += (z >> s).bit_count()
            complement(s, z, pending)
            need(min(margins) == 1 and len(pending) == sizes[i - 3], "resumen de nivel")
            if (r, p) == (630, 19):
                need(pending == {307, 309, 311, 313}, "penúltimas fases")
        need(not pending and z % (1 << s) == (1 << s) - 1, "cierre")
        unused, singletons = redundancy(b, history)
        redundant.update(unused)
        private += singletons
        first = r + 1
    need((count, weights, caps, expansions, tails) == (2660, 1616275, 281125, 36209, 14), "totales")
    need(private == 7745180 and redundant == {
        (601, 13, 1), (601, 13, 2), (613, 13, 1), (613, 13, 5), (613, 13, 126),
        (613, 13, 127), (619, 13, 25), (619, 17, 2), (619, 19, 2)
    }, "fases exclusivas")
    return count, weights, caps, expansions, tails, count - len(redundant), private


def covered(n, pairs):
    need([p for p, _ in pairs] == sieve(n), "primos del testigo")
    need(all(0 <= a < p for p, a in pairs), "residuo")
    return {x for p, a in pairs for x in range(a or p, n + 1, p)}


def positives(code):
    rows = re.findall(r"^private def w(\d+) : List \(ℕ × ℕ\) :=\n  \[([^\]]+)\]$", code, re.M)
    sizes = set()
    for right, raw in rows:
        n = int(right)
        pairs = [(int(p), int(a)) for p, a in re.findall(r"\((\d+),(\d+)\)", raw)]
        need(covered(n, pairs) == set(range(1, n + 1)), "testigo incompleto")
        b = pairs[-1][0]
        need(f"block{n} : ∀ n : ℕ, {b} ≤ n → n ≤ {n} → Feasible 5 n" in code, "tipo positivo")
        sizes.update(range(b, n + 1))
    need(len(rows) == 72 and sizes == set(range(239, 683)), "unión positiva")


def seam(old, new):
    pattern = r"^theorem exclude_(\d+)_(\d+) "
    old_blocks = [(int(b), int(r)) for b, r in re.findall(pattern, old, re.M)]
    need(len(old_blocks) == 28 and
         {n for b, r in old_blocks for n in range(b, r + 1)} == set(range(7, 599)),
         "unión heredada")
    need("exact no_seven h h598" in new and
         re.findall(r"exact exclude_(\d+_\d+) n", new) ==
         ["599_600", "601_606", "607_612", "613_616", "617_618", "619_630"], "empalme")
    need("Erdos688Prop n c ↔ c < Real.log 5 / Real.log n := by" in new, "extremo")


def mixture():
    n, last, u, scale, rows = json.loads((PACKETS / "tabla_fija/barrera.json").read_bytes())
    need((n, last, u, scale) == (599, 13, 300, 100000), "prefijo central")
    funds = dict.fromkeys((p for p in sieve(n) if p > last), scale)
    demand = {x: scale for x in range(1, n + 1) if all((x-u) % p for p in (7, 11, 13))}
    for p, a, f in rows:
        need(p in funds and 0 <= a < p and type(f) is int and 0 < f <= funds[p], "presupuesto")
        funds[p] -= f
        for x in range(a or p, n + 1, p):
            if x in demand:
                demand[x] = max(0, demand[x] - f)
    need((len(demand), sum(demand.values()), sum(funds.values())) == (430, 2296780, 2300235),
         "mezcla de 599")


def wrong_boundary(code, data):
    # Mover la última fila de table600p13 a la cabeza de table600p17.
    pattern = (r",\n   (⟨589,0x[0-9a-f]+,800,0x[0-9a-f]+⟩)"
               r"(\]\n\nprivate def front600p17[^\n]*\nprivate def rest600p17[^\n]*"
               r"\nprivate def table600p17[^\n]*\n  \[)")
    moved, edits = re.subn(pattern, r"\2\1,\n   ", code)
    groups = tables(moved)
    before, after = groups[600, 13], groups[600, 17]
    need(edits == 1 and (len(before), len(after)) == (115, 25) and
         ITEM.findall(code) == ITEM.findall(moved) and DEFS.findall(code) == DEFS.findall(moved),
         "construcción adversaria")
    b, _, _, levels = data[0]
    a, w = levels[0][1][-1]
    need((a, len(w), sum(w[(a-1) % 17::17])) == (800, 589, 493), "cobro de la fila movida")
    pending = set(range(1001))
    for u, v in levels[0][1][:-1]:
        remove(pending, 1001, b, u, len(v))
    pending = children(1001, pending, 17)
    for u, v in levels[1][1]:
        remove(pending, 17017, b, u, len(v))
    need(pending == {v + i * 1001 for v in (800, 801) for i in range(17)}, "34 fases libres")
    compare_size(before, levels[0][1])


def adversary(code, data, more):
    w = (1, 1, 1, 1, 1, 1, 0)
    need(prices(w, 0, [7], [11], [1]) == 5, "hoja de referencia")
    need(lift(2, 8, 3) == 0 and lift(2, 9, 3) == 21, "bits altos")
    need(all(x % 2 == 1 or x % 3 == 2 or x % 5 == 4 for x in range(1, 6)),
         "contraejemplo con fase 5")
    need(all(any(x % 2 != u and x % 3 != v for x in range(1, 6))
             for u in range(2) for v in range(3)), "lista incompleta")
    cases = [
        ("frontera entre tablas", lambda: wrong_boundary(code, data)),
        ("clase ya cubierta", lambda: prices(w, 1, [7], [11], [1])),
        ("máximo por primo", lambda: prices(w, 0, [7], [11], [0])),
        ("máximo por primo", lambda: prices(w, 0, [7], [11], [2])),
        ("margen", lambda: prices((1,) + (0,) * 6, 0, [7], [11], [1])),
        ("guarda", lambda: prices((2**20,) + (0,) * 6, 0, [7], [], [])),
        ("complemento de fases", lambda: complement(6, 8 | 32, set(range(6)))),
        ("complemento de fases", lambda: complement(6, 8 | 32, {1, 2, 3, 5})),
        ("complemento de fases", lambda: complement(6, lift(2, 1, 2), {1, 3, 5})),
        ("eliminación conjunta", lambda: redundancy(1013, [(1001, 13, [(0, 13)] * 2)])),
        ("primos del testigo", lambda: covered(7, [(5, 0), (5, 1)])),
        ("extremo", lambda: seam((ROOT / "PriceBlocks.lean").read_text(),
                                 more.replace("↔ c <", "↔ c ≤"))),
    ]
    for expected, probe in cases:
        try:
            probe()
        except ValueError as exc:
            if str(exc) != expected:
                raise RuntimeError(f"otra causa para {expected}") from exc
        else:
            raise RuntimeError(f"alteración aceptada en {expected}")
    print("VIOLATION:", len(cases), "alteraciones detectadas, 34 fases en la tabla alterada")
    return 10


def main():
    code = (ROOT / "PriceBranch.lean").read_text(encoding="utf-8")
    more = (ROOT / "PriceMore.lean").read_text(encoding="utf-8")
    archive = ARCHIVE.read_bytes()
    data = json.loads(lzma.decompress(archive))
    options = [arg for arg in sys.argv[1:] if arg != "--completo"]
    if options == ["--self-test"]:
        return adversary(code, data, more)
    need(not options, "argumentos")
    summary = audit_branch(code, data)
    seam((ROOT / "PriceBlocks.lean").read_text(encoding="utf-8"), more)
    positives((ROOT / "CoverData.lean").read_text(encoding="utf-8"))
    mixture()
    for name, expected in HASH.items():
        need(sha256((ROOT / (name + ".lean")).read_bytes()).hexdigest() == expected, name)
    need(sha256(archive).hexdigest() ==
         "21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33", "archivo B-309")
    print("CONTROL_OK", *summary, "599..630")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, IndexError, KeyError, struct.error, lzma.LZMAError) as err:
        if "--self-test" in sys.argv:
            raise
        print("VIOLATION:", str(err)[:160])
        sys.exit(10)
