"""B-326. Lectura de literales y comprobación aritmética independiente."""

import argparse
import hashlib
import json
import lzma
import re
import struct
import sys
from itertools import zip_longest
from math import isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "research/packets"
END = (1970, 2038, 2128, 2190, 2238, 2280, 2310, 2340, 2360, 2380, 2398, 2410, 2502)


class Failure(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Failure(reason)


def sieve(n):
    live = [True] * (n + 1)
    for p in range(2, n + 1):
        if live[p]:
            yield p
            for x in range(p * p, n + 1, p):
                live[x] = False


PRIMES = tuple(sieve(2521))


def primes(b, r):
    return [p for p in PRIMES if b <= p <= r]


def data(name):
    raw = (DATA / name).read_bytes()
    if name.endswith(".xz"):
        raw = lzma.decompress(raw)
    return json.loads(raw)


def lean(name):
    return (ROOT / (name + ".lean")).read_text(encoding="utf-8")


def witness(b, r, pairs):
    need([p for p, _ in pairs] == primes(11, b) == primes(11, r), "primos del testigo")
    remaining = set(range(1, r + 1))
    for p, a in pairs:
        need(type(a) is int and 0 <= a < p, "representante")
        remaining.difference_update(range(a, r + 1, p))
    need(not remaining, "hueco del testigo")


def positive(src, name, b, r, record):
    lo = f"private def {name} : List (ℕ × ℕ) :=\n  ["
    need(src.count(lo) == 1, "nombre de lista")
    raw = src.split(lo)[1].split("]")[0]
    pairs = [(int(p), int(a)) for p, a in re.findall(r"\(([0-9]+),([0-9]+)\)", raw)]
    need("".join(raw.split()) == ",".join(f"({p},{a})" for p, a in pairs), "sintaxis de lista")
    witness(b, r, pairs)
    need(record == dict(q=11, n=r, residuos=[a for _, a in pairs]), "testigo original")
    if name == "ending":
        header = f"theorem cover_{b}_{r} (n : ℕ) (h : {b} ≤ n) (hr : n ≤ {r}) : Feasible 11 n :=\n  "
        tail = "h hr"
    else:
        header = (f"private theorem b11_{r} : ∀ n : ℕ, {b} ≤ n → n ≤ {r} → Feasible 11 n :=\n"
                  "  fun _ ha hb => ")
        tail = "ha hb"
    use = (f"check_ok (q := 11) (b := {b}) (r := {r}) (k := {isqrt(r) - 1}) (ps := {name})\n"
           f"    (by decide +kernel) {tail}\n")
    need(src.count(header + use) == 1, "prueba de lista")
    return len(pairs)


def positives(table, exact):
    basis = primes(1871, 2477)
    count = 0
    for b, stop, record in zip(basis, basis[1:] + [2478], data("testigos_once/testigos.json"), strict=True):
        r = stop - 1
        count += positive(table, f"w11_{r}", b, r, record)
    tree = table.split("theorem cover_1871_2477 :")[1]
    need([int(v) for v in re.findall(r"b11_(\d+)", tree)] == [p - 1 for p in basis[1:]] + [2477],
         "ensamblaje de listas")
    n = positive(exact, "ending", 2477, 2502, data("once_lean/2502.json"))
    need((count, n) == (26445, 363), "conteo positivo")


def endpoint(src):
    need("· exact Tables.cover_1871_2477 n h hu\n  · exact cover_2477_2502 n (by omega) hr" in src,
         "empalme")
    b = 1871
    for r in END:
        case = f"by_cases h{r} : n ≤ {r}\n  · " if r < 2502 else ""
        hi = f"h{r}" if r < 2502 else "hr"
        need(src.count(f"{case}exact exclude_{b}_{r} n (by omega) {hi}\n") == 1, "rama del 13")
        b = r + 1
    need("¬Feasible 12 n := by\n  rintro ⟨a,ha⟩\n  apply no_thirteen h hr" in src
         and "¬Nat.Prime 12" in src, "paso por el 12")
    for n in ("n", "2477"):
        for rhs in (f"Erdos688Prop {n} c ↔ c <", f"epsilonFunction {n} ="):
            need(src.count(f"{rhs} Real.log 11 / Real.log {n} := by") == 1, "supremo estricto")
    need(src.count("(cover_1871_2502 h hr) (no_twelve h hr)") == 2, "uso del 12")


def decode(token, n):
    # La última palabra hexadecimal es la primera posición. Se prohíbe ignorar cifras altas.
    need(0 < n < 4096 and 2 < len(token) <= 2 + 8 * n and token.startswith("0x"), "longitud")
    raw = bytes.fromhex(token[2:].zfill(8 * n))
    return list(reversed(struct.unpack(f">{n}I", raw)))


def maximum(w, p):
    # Filas consecutivas de p entradas. Las columnas son clases, incluido el último tramo corto.
    rows = (w[i:i + p] for i in range(0, len(w), p))
    return max(map(sum, zip_longest(*rows, fillvalue=0)))


def leaf(a, w, c, front, rest, b, full, exact=True):
    need(0 <= a < prod(front), "ancla")
    need(0 < len(w) <= b and len(w) < 4096, "ventana")
    need(0 <= min(w) and max(w) < 2**19 and sum(w) < 2**31, "peso")
    need(len(c) == len(rest) and 0 <= min(c) and max(c) < 2**31, "cotas")
    for p in front:
        need(sum(w[(a - 1) % p::p]) == 0, "peso del prefijo")
    ids = range(len(rest)) if full else sorted({0, len(rest) // 2, len(rest) - 1})
    for j in ids:
        v = maximum(w, rest[j])
        need(v == c[j] if exact else v <= c[j], "máximo")
    need(sum(c) < sum(w), "desigualdad estricta")
    return len(ids)


def phases(rows, b, front):
    tuples = set()
    for a, w, _ in rows:
        m = len(w)
        for t in range(b - m + 1):
            for start in (a, m + 1 - a):
                tuples.add(tuple((start + t) % p for p in front))
    need(len(tuples) == prod(front), "tuplas sin excluir")


def block(src, b, r, k, rows, full):
    front, rest = primes(13, k), primes(k + 1, r)
    head, body = src.split(" :=\n  [", 1)
    need(head == (f"{r} : List ℕ := {front}\nprivate def rest{r} : List ℕ := {rest}\n"
                  f"private def table{r} : List Ticket"), "listas del 13")
    raw, proof = body.split("]\n\n", 1)
    need(proof.strip() == f"""theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :
    ¬Feasible 13 n := by
  apply exclude19 (S := {prod(front)}) (front := front{r}) (rest := rest{r}) (vs := table{r}) _ _ _ hb hr
  · unfold Prefix
    decide +kernel
  · apply complete_of_check (k := {isqrt(r)})
    decide +kernel
  · decide +kernel""", "asociación de tabla")
    count = 0
    for literal, row in zip(raw.split(",\n   "), rows, strict=True):
        need(literal.startswith("⟨") and literal.endswith("⟩"), "ticket")
        m, z, anchor, caps = literal[1:-1].split(",")
        a, w, c = int(anchor), decode(z, int(m)), decode(caps, len(rest))
        need([a, w, c] == row, "literal original")
        count += leaf(a, w, c, front, rest, b, full)
    phases(rows, b, front)
    return count

def fingerprint():
    names = ("CoverMask CoverCut RealBridge SevenExact TableEleven PricePack PriceCyclic PriceOrder "
             "PricePrime PriceLeaf PriceWindow PriceCover WidePrice WideThirteen WideMiddle WideLast WideExact")
    value = hashlib.sha256()
    for name in names.split():
        value.update(hashlib.sha256((ROOT / (name + ".lean")).read_bytes()).digest())
    return value.hexdigest()

def extension(rows):
    # Ensayo externo a Lean. Se aplaza el interior salvo en las cinco filas difíciles.
    front, rest = primes(13, 23), primes(29, 2520)
    need(rest[-2:] == [2477, 2503] and 2521 in PRIMES, "primer primo nuevo")
    extended = []
    failed = []
    for i, (a, w, c) in enumerate(rows):
        for retry in (0, 1):
            z = [0] * 46 + w + [0] * 46
            caps = [u + (31 if retry and j < 10 else 0) for j, u in enumerate(c)] + [max(w)]
            order = [*range(45, -1, -1), *range(len(z) - 46, len(z))]
            if retry:
                order.extend(range(46, len(z) - 46))
            for y in order:
                if any((y + 1 - a - 46) % p == 0 for p in front):
                    continue
                extra = caps[-1] - z[y]
                for p, cap in zip(rest, caps, strict=True):
                    extra = min(extra, cap - sum(z[y % p::p]))
                    if not extra:
                        break
                z[y] += extra
            if sum(z) > sum(caps):
                break
            failed.append(i)
        leaf(a + 46, z, caps, front, rest, 2503, True, exact=False)
        extended.append((a + 46, z, caps))
    need(failed == [0, 1, 2, 4, 5], "ampliación")
    phases(extended, 2503, front)
    yes = data("buscar_trece/testigos.json")[1]
    need(yes["q"] == 11 and yes["n"] == 2520, "testigo siguiente")
    witness(2503, 2520, list(zip(primes(11, 2520), yes["residuos"], strict=True)))
    return min(sum(w) - sum(c) for _, w, c in extended)


def audit(full):
    table, exact = lean("TableEleven"), lean("WideExact")
    positives(table, exact)
    endpoint(exact)
    old, _ = data("once_trece/datos.json.xz")
    blocks = [t for t in old if t[0] == 13 and t[1] >= 1871]
    blocks.append(data("cuatro_trece/datos.json.xz"))
    count = weights = classes = phases_total = leaves = 0
    b = 1871
    for name, lo, hi in (("WideThirteen", 0, 9), ("WideMiddle", 9, 12), ("WideLast", 12, 13)):
        chunks = lean(name).split("\nend Erdos688.Wide")[0].split("private def front")[1:]
        for raw, r, (q, start, end, k, rows) in zip(chunks, END[lo:hi], blocks[lo:hi], strict=True):
            need((q, start, end) == (13, b, min(r, 2477)), "límites originales")
            need(primes(13, end) == primes(13, r), "extensión sin primos")
            count += block(raw, b, r, k, rows, full)
            weights += sum(len(w) for _, w, _ in rows)
            classes += len(rows) * sum(primes(k + 1, r))
            phases_total += prod(primes(q, k))
            leaves += len(rows)
            b = r + 1
    need(len(blocks) == 13 and b == 2503 and leaves == 1226 and phases_total == 139009, "total")
    need(count == (423992 if full else 3678), "máximos revisados")
    need(fingerprint() == "942656f1232fba273ecf2ea688909e9701f25ffa5652968e4350b9f9547f64f6", "fuentes Lean")
    extra = f" anexo_2503..2520_margen={extension(blocks[-1][-1])}" if full else ""
    print(f"CONTROL_OK 1871..2502 listas=83 bloques=13 hojas={leaves} pesos={weights} "
          f"tuplas={phases_total} máximos={count}/423992 clases_totales={classes}{extra}")


def self_test():
    errors = []

    def reject(expected, f, *args):
        try:
            f(*args)
        except Failure as err:
            if str(err) == expected:
                errors.append(expected)
                return
            raise RuntimeError(f"otra causa para {expected}") from err
        raise RuntimeError(f"mutación aceptada en {expected}")

    text = lean("WideExact")
    record = data("once_lean/2502.json")
    pairs = list(zip(primes(11, 2502), record["residuos"], strict=True))
    witness(2477, 2502, pairs)
    reject("primos del testigo", witness, 2477, 2502, pairs[:-1])
    reject("representante", witness, 2477, 2502, [(11, 11)] + pairs[1:])
    reject("hueco del testigo", witness, 2477, 2502, pairs[:-1] + [(2477, 2476)])
    reject("prueba de lista", positive, text.replace("ps := ending", "ps := otra"),
           "ending", 2477, 2502, record)
    reject("supremo estricto", endpoint, text.replace("↔ c <", "↔ c ≤"))
    reject("paso por el 12", endpoint, text.replace("¬Feasible 12", "¬Feasible 13"))
    reject("rama del 13", endpoint, text.replace("exclude_2411_2502", "exclude_2399_2410"))
    src = lean("WideThirteen").split("private def front", 2)[1]
    _, b, r, k, rows = next(t for t in data("once_trece/datos.json.xz")[0] if t[:2] == [13, 1871])
    block(src, b, r, k, rows, True)
    for reason, before, after in (("asociación de tabla", "vs := table1970", "vs := table2038"),
                                  ("listas del 13", "[13, 17]", "[11, 17]"),
                                  ("listas del 13", "[19, 23,", "[23, 19,"),
                                  ("literal original", "⟨1841,0xa", "⟨1841,0xb")):
        reject(reason, block, src.replace(before, after, 1), b, r, k, rows, False)
    front, rest = primes(13, k), primes(k + 1, r)
    a, w, c = rows[0]
    reject("tuplas sin excluir", phases, rows[1:], b, front)
    reject("máximo", leaf, a, w, [c[0] - 1] + c[1:], front, rest, b, True)
    reject("peso", leaf, a, [2**19] + w[1:], c, front, rest, b, True)
    reject("cotas", leaf, a, w, [2**31] + c[1:], front, rest, b, True)
    reject("peso del prefijo", leaf, (a + 1) % prod(front), w, c, front, rest, b, True)
    reject("desigualdad estricta", leaf, a, w, [c[0] + sum(w) - sum(c)] + c[1:],
           front, rest, b, True, False)
    for m in (2047, 2048, 4095, 4096):
        w = [2**19 - 1 if x % 13 else 0 for x in range(1, m + 1)]
        args = 0, w, [max(sum(w[j::17]) for j in range(17))], [13], [17], m, True
        if m < 4096:
            leaf(*args)
        else:
            reject("ventana", leaf, *args)
    print(f"VIOLATION: {len(errors)} mutaciones rechazadas por su causa")
    return 10


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--completo", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        sys.exit(self_test())
    try:
        audit(args.completo)
    except (Failure, OSError, ValueError, IndexError, KeyError, TypeError, struct.error, lzma.LZMAError) as err:
        print("VIOLATION:", str(err)[:160])
        sys.exit(10)
