"""Contraste de B-311 desde las constantes Lean, con enteros y sin dependencias externas."""
from collections import Counter
from hashlib import sha256
from itertools import product, zip_longest
from math import prod
from pathlib import Path
from struct import unpack
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
B, G, LIMIT = 2**32, 2**31, 2**20
PRIMES = [p for p in range(7, 599) if all(p % d for d in range(2, p))]
MOD = [B**p - 1 for p in range(599)]
UNIT = [v // (B - 1) for v in MOD]
GUARDS = [G * u for u in UNIT]
# Nombres, extremos y remisiones se comparan también en la aplicación de exclude.
HEADER = re.compile(
    r"(?P<r>\d+) : List ℕ := (?P<front>\[[\d, ]+\])\n"
    r"private def rest(?P=r) : List ℕ := (?P<rest>\[[\d, ]*\])\n"
    r"private def table(?P=r) : List Ticket :=\n  \[(?P<rows>[^\]]+)\]\n\n"
    r"theorem exclude_(?P<b>\d+)_(?P=r) \(n : ℕ\) \(hb : (?P=b) ≤ n\) \(hr : n ≤ (?P=r)\) :\n"
    r"    ¬Feasible 7 n := by\n"
    r"  apply exclude \(S := (?P<s>\d+)\) \(front := front(?P=r)\) \(rest := rest(?P=r)\)"
    r" \(vs := table(?P=r)\) _ _ _ hb hr\n"
    r"  · unfold Prefix\n    decide \+kernel\n"
    r"  · apply complete_of_check \(k := (?P<k>\d+)\)\n    decide \+kernel\n  · decide \+kernel"
)
TICKET = re.compile(r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩")


def require(ok, cause):
    if not ok:
        raise ValueError(cause)


def parse(text):
    blocks = []
    for group in text.split("private def front")[1:]:
        g = HEADER.fullmatch(group.removesuffix("end Erdos688.Price\n").strip())
        require(g is not None, "enlace del bloque")
        b, r, s, k = map(int, g.group("b", "r", "s", "k"))
        front, rest = map(json.loads, g.group("front", "rest"))
        require(7 <= b <= r <= 598 and front and front[-1] <= b, "extremos")
        require(front + rest == [p for p in PRIMES if p <= r], "lista de primos")
        require(s == prod(front), "periodo")
        candidates = [p for p in range(7, r + 1)
                      if all(p % d for d in range(2, min(k, p - 2) + 2))]
        require(candidates == front + rest, "divisores")
        entries = []
        for term in g["rows"].split(",\n   "):
            hit = TICKET.fullmatch(term)
            require(hit is not None, "literal")
            entries.append(tuple(int(t, 0) for t in hit.groups()))
        blocks.append((b, r, s, front, rest, entries))
    return blocks


def digits(z, size):
    require(0 <= z and z.bit_length() <= 32 * size, "cifras sobrantes")
    return unpack(f"<{size}I", z.to_bytes(4 * size, "little"))


def prices(ticket, b, s, front, rest, complete):
    m, z, a, caps = ticket
    require(1 <= m <= b and m < 2048, "ventana")
    require(0 <= a < s, "ancla")
    w = digits(z, m)
    require(max(w) < LIMIT and z & ((LIMIT - 1) * UNIT[m]) == z, "máscara de pesos")
    total = sum(w)
    require(total < G and z % MOD[1] == total, "suma total")
    for p in front:
        loads = digits(z % MOD[p], p)
        require(loads == tuple(sum(w[j::p]) for j in range(p)), "cifras del prefijo")
        require(loads[(a - 1) % p] == 0, "peso en el prefijo")
    raw = z.to_bytes(4 * m, "little")
    bounds = digits(caps, len(rest))
    for p, t in zip(rest, bounds):
        require(t < G, "guarda")
        # Las columnas de la matriz de ancho p representan 1, 2, ..., p-1, 0.
        matrix = [w[i:i+p] for i in range(0, m, p)]
        columns = tuple(map(sum, zip_longest(*matrix, fillvalue=0)))
        if m < p:
            columns += (0,) * (p - m)
        # Cada entero de 4p bytes multiplica una potencia de B^p, congruente con 1.
        width = 4 * p
        value = sum(int.from_bytes(raw[i:i+width], "little") for i in range(0, len(raw), width))
        require(value < MOD[p] and digits(value, p) == columns, "cifras de clase")
        if complete:
            require(value == z % MOD[p], "resto directo")
        require(t == max(columns), "máximo de clase")
        guards = GUARDS[p]
        require(((G + t) * UNIT[p] - value) & guards == guards, "cota")
        if t:
            require(((G + t - 1) * UNIT[p] - value) & guards != guards, "cota inferior")
    margin = total - sum(bounds)
    require(margin > 0, "desigualdad estricta")
    return w, margin, max(bounds, default=0)


def masks(b, s, front, entries):
    # Se identifican directamente los vectores, sin suponer biyectiva la tabla.
    indices = {tuple(j % p for p in front): j for j in range(s)}
    require(set(indices) == set(product(*(range(p) for p in front))), "tuplas")
    direct, reflected, truncated = set(), set(), set()
    for m, z, a, _ in entries:
        w = digits(z, m)
        for flip, found in ((False, direct), (True, reflected)):
            base = m + 1 + s - a if flip else a
            word = ((1 << (b - m + 1)) - 1) << (base % s)
            mask = (word | (word >> s)) % (1 << s)
            expected = 0
            oriented = w[::-1] if flip else w
            for h in range(b - m + 1):
                vector = []
                for p in front:
                    # Imagen de un representante real del prefijo en la ventana.
                    x = (a - 1) % p + 1
                    require(1 <= x <= m, "representante")
                    y = h + (m + 1 - x if flip else x)
                    require(1 <= h + 1 <= y <= h + m <= b, "traslado")
                    r = y % p
                    require(not any(oriented[(r-h-1) % p::p]), "imagen positiva")
                    vector.append(r)
                j = indices[tuple(vector)]
                expected |= 1 << j
                found.add(j)
                # Falsación de la variante sin +S antes de la resta en naturales.
                truncated.add(((max(0, m + 1 - a) if flip else a) + h) % s)
            require(mask == expected, "bits de la orientación")
    require(len(direct | reflected) == s, "fase ausente")
    return len(reflected - direct), len(direct - reflected), s - len(truncated)


def ranges(blocks, exact):
    intervals = [(b, r) for b, r, *_ in blocks]
    refs = [(int(b), int(r)) for b, r in re.findall(r"exact exclude_(\d+)_(\d+) n", exact)]
    require(refs == intervals, "llamadas de no_seven")
    cases = [int(r) for r in re.findall(r"by_cases h(\d+) : n ≤ \1\n", exact)]
    require(cases + [598] == [r for _, r in refs], "casos del intervalo")
    previous = 6
    for b, r in refs:
        require(b <= previous + 1 <= r, "salto de tamaños")
        previous = r
    cover = (ROOT / "CoverData.lean").read_text(encoding="utf-8")
    yes = set()
    for lo, hi in re.findall(r"private theorem block\d+ : ∀ n : ℕ, (\d+) ≤ n → n ≤ (\d+) → Feasible 5 n", cover):
        yes.update(range(int(lo), int(hi) + 1))
    require(yes == set(range(239, 683)), "intervalo de B-310")
    require("cover_239_682 : ∀ n : ℕ, 239 ≤ n → n ≤ 682 → Feasible 5 n" in cover, "tipo de B-310")
    require(yes.intersection(range(1, previous + 1)) == set(range(239, 599)), "intersección")


def verify(source, exact, complete):
    blocks = parse(source)
    ranges(blocks, exact)
    original = json.loads((ROOT / "research/packets/tabla_fija/exclusiones.json").read_bytes())
    require(len(original) == len(blocks) == 28, "número de bloques")
    count = Counter()
    gaps = []
    maxima = [0, 0, 0]
    for (b, r, s, front, rest, entries), (lo, hi, length, prefix, rows) in zip(blocks, original):
        require([b, r, front] == [lo, hi, prefix] and len(rows) == len(entries), "bloque de B-307")
        for ticket, (anchor, values) in zip(entries, rows):
            m, _, a, _ = ticket
            weights, gap, bound = prices(ticket, b, s, front, rest, complete)
            require((a, m, weights) == (anchor, length, tuple(values)), "pesos de B-307")
            gaps.append(gap)
            maxima = list(map(max, maxima, (max(weights), sum(weights), bound)))
            count.update(weights=m, classes=sum(rest), caps=len(rest), negative=int(a > m + 1))
        rev, fwd, lost = masks(b, s, front, entries)
        count.update(phases=s, reflected=rev, direct=fwd, lost=lost)
    require(count == Counter(weights=372661, classes=17574755, caps=65561, negative=264,
                             phases=9632, reflected=4749, direct=4749, lost=1912), "recuentos")
    require(len(gaps) == 680 and (min(gaps), max(gaps), gaps.count(1)) == (1, 63, 29), "márgenes")
    require(maxima == [2048, 571851, 44277], "máximos")
    # Identidad de la edición leída (también distingue enteros de booleanos en el JSON).
    files = {
        "PriceBlocks.lean": "e39dc31c41fc035ba8371682e131ba7864528342816e2785a5e296bd739607ec",
        "PriceExact.lean": "6da254cf5bd88c4c613b414b43deded4243118c08878c683ce3e007907097171",
        "CoverData.lean": "1e6cd096f40174947fd15dea0abb83d347d0673eb103f09f4effcfcd4129966f",
        "research/packets/tabla_fija/exclusiones.json":
            "3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66",
    }
    for file, digest in files.items():
        require(sha256((ROOT / file).read_bytes()).hexdigest() == digest, file)
    print("CONTROL_OK", len(gaps), "hojas", count["classes"], "cargas", count["phases"],
          "tuplas", gaps.count(1), "márgenes de uno", "239..598", "completo" if complete else "ordinario")


def negative(source, exact):
    blocks = parse(source)
    b, _, s, front, rest, entries = blocks[1]
    m, z, a, c = entries[0]  # En 11..30, suma 7 y seis máximos iguales a 1.
    require(prices(entries[0], b, s, front, rest, True)[1] == 1, "control inicial")
    tests = [
        ("enlace del bloque", lambda: parse(source.replace("vs := table10", "vs := table30", 1))),
        ("lista de primos", lambda: parse(source.replace("23, 29]", "23, 28]", 1))),
        ("periodo", lambda: parse(source.replace("S := 7)", "S := 6)", 1))),
        ("divisores", lambda: parse(source.replace("k := 3)", "k := 0)", 1))),
        ("llamadas de no_seven", lambda: ranges(blocks, exact.replace("exclude_593_598", "exclude_594_598"))),
        ("fase ausente", lambda: masks(b - 1, s, front, entries)),
        ("imagen positiva", lambda: masks(b, s, front, [(m, z, a - 1, c)])),
        ("casos del intervalo", lambda: ranges(blocks, exact.replace("n ≤ 310", "n ≤ 309"))),
    ]
    changes = [
        ("ventana", (b + 1, z, a, c)),
        ("ancla", (m, z, s, c)),
        ("cifras sobrantes", (m, z + B**m, a, c)),
        ("cifras sobrantes", (m, z, a, c + B**len(rest))),
        ("máscara de pesos", (m, z + LIMIT, a, c)),
        ("guarda", (m, z, a, c + G)),
        ("peso en el prefijo", (m, z, a - 1, c)),
        ("peso en el prefijo", (m, z + B**(a - 1), a, c)),
        ("máximo de clase", (m, z, a, c - 1)),
        ("desigualdad estricta", (m, z - 1, a, c)),
    ]
    for cause, ticket in changes:
        tests.append((cause, lambda t=ticket: prices(t, b, s, front, rest, True)))
    for cause, case in tests:
        try:
            case()
        except ValueError as exc:
            if str(exc) != cause:
                raise RuntimeError(f"Se esperaba {cause}, se obtuvo {exc}") from exc
        else:
            raise RuntimeError(f"Alteración aceptada en {cause}")
    print("VIOLATION:", len(tests), "alteraciones rechazadas por su causa")
    return 10


def main():
    source = (ROOT / "PriceBlocks.lean").read_text(encoding="utf-8")
    exact = (ROOT / "PriceExact.lean").read_text(encoding="utf-8")
    if "--self-test" in sys.argv:
        return negative(source, exact)
    verify(source, exact, "--completo" in sys.argv)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        print("VIOLATION:", str(exc)[:160])
        sys.exit(10)
