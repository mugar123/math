"""B-310. Lee las declaraciones de Lean y las coteja por congruencias y por el TCR."""
from collections import Counter
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
PACKETS = ROOT / "research" / "packets"
HASHES = {
    "CoverMask.lean": "abfb8666c36a774344b850f1e864fff4c5a2de8413df9dd1bc74d64af80c970c",
    "CoverCut.lean": "656bb7e407bf905ab78a126ba63d4674bc6191f172402f6d0d4294f105dd3f33",
    "CoverData.lean": "1e6cd096f40174947fd15dea0abb83d347d0673eb103f09f4effcfcd4129966f",
    "CoverRecords.lean": "0b2fe9672d377bdf309ee4ccf6e51105803e3a31c2a540249b3a9c0d6759407f",
    "RealBridge.lean": "61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc",
    "tabla_fija/coberturas.json": "0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742",
    "mascara_primos/ejemplos.json": "0ad28fb38d8b2825445224235384aa98f3d9c9938c714619d6ca5063d14eb726",
}
# Juan Beltran, Mandrilsquad1441/erdos-resultados a9e07e6, erdos688/datos/coberturas.txt.
# Valores originales de las entradas distintas y huellas de las líneas completas con LF.
BELTRAN = {
    240: (140, {197:108, 199:124, 211:128, 223:131, 227:136, 229:139, 233:143, 239:164},
          "f9e7eea50b967bc3deefbfb4e1aae3ef40fb0c9928c05fd7e9851852cf5eea23"),
    250: (120, {193:88, 197:116, 211:117, 223:122, 229:124, 233:126, 239:129, 241:132},
          "629ab611b18980af37883ed6059d603d9a0955be6cda59cf1b10865bfda5e4a8"),
}
# Por definición, sin usar la cota de raíz ni la criba del autor.
PRIMES = tuple(p for p in range(2, 1880) if all(p % d for d in range(2, p)))


def check(test, why, *details):
    if not test:
        raise ValueError(why, *details)


def sources():
    files = {}
    for name, digest in HASHES.items():
        data = ((PACKETS if "/" in name else ROOT) / name).read_bytes()
        check(sha256(data).hexdigest() == digest, "fuente", name)
        files[name] = data.decode("utf-8")
    return files


def declarations(src):
    # Lector del formato exacto del paquete, no un analizador general de Lean.
    lists = re.findall(r"private def w(\d+) : List \(ℕ × ℕ\) :=\s*\[([^]]+)\]", src)
    calls = re.findall(r"check_ok \(q := (\d+)\) \(b := (\d+)\) \(r := (\d+)\) "
                       r"\(k := (\d+)\) \(ps := w(\d+)\)\s*\(by decide \+kernel\)", src)
    check(len(calls) == len(lists) == src.count("check_ok"), "llamadas")
    for (name, body), args in zip(lists, calls):
        q, b, r, k, ref = map(int, args)
        check(int(name) == ref == r, "lista", r)
        matches = re.findall(r"\((\d+),(\d+)\)", body)
        check("".join(body.split()) == ",".join(f"({p},{a})" for p, a in matches), "sintaxis", r)
        yield q, b, r, k, [(int(p), int(a)) for p, a in matches]


def tree(src, starts):
    # Un nodo de join5 une los dos dominios contiguos y explicita la frontera.
    body = src.split("theorem cover_239_682 :")[1].split(":=\n", 1)[1]
    body = body.split("theorem exponent_239_682")[0].strip()
    tokens = re.findall(r"\(join5 \(b := \d+\)|block\d+|\)", body)
    check("".join(body.split()) == "".join(tokens).replace(" ", ""), "árbol")
    stream = iter(tokens)

    def visit():
        token = next(stream, "")
        if token.startswith("block"):
            r = int(token[5:])
            check(r in starts, "hoja", r)
            return starts[r], r
        check(token.startswith("(join5 "), "nodo", token)
        middle = int(token.split()[-1][:-1])
        a, b = visit()
        c, d = visit()
        check(b == middle == c - 1, "unión", b, middle, c)
        check(next(stream, "") == ")", "cierre")
        return a, d

    check(visit() == (239, 682) and next(stream, None) is None, "intervalo")


def beltran(r, pairs):
    center, earlier, digest = BELTRAN[r]
    check(all(a == center % p for p, a in pairs if p <= 41), "centro", r)
    old = [(p, earlier.get(p, a)) for p, a in pairs]
    line = f"{r} 5 {pairs[-1][0]} " + " ".join(f"{p}:{a}" for p, a in old) + "\n"
    check(sha256(line.encode()).hexdigest() == digest, "Beltran", r)
    changed = [(p, a, earlier[p]) for p, a in pairs if p in earlier and a != earlier[p]]
    check(len(changed) == 8 and all(0 < min(a, x) and min(a, x) + p > r
                                  for p, a, x in changed), "sitios únicos", r)
    check(sorted(a for p, a, x in changed) == sorted(earlier.values()), "permutación", r)


def trial_limits():
    # Compara la condición truncada con divisibilidad completa y raíz entera.
    primes = set(PRIMES)
    for k in range(44):
        for p in range(1880):
            t = min(k, max(0, p - 2))
            accepted = 2 <= p < (t + 2)**2 and all(p % d for d in range(2, t + 2))
            check(accepted == (p in primes and isqrt(p) <= k + 1), "ensayo", p, k)


def coverage(q, b, r, k, pairs):
    check(2 <= q <= b <= r <= 1879 and k >= 0, "dominio")
    prev, shift, modulus = q - 1, 0, 1
    for p, a in pairs:
        check(type(p) is int and p in PRIMES, "primo", p)
        check(prev < p <= b, "orden o cotas", p, prev, b)
        check(type(a) is int and 0 <= a < p, "representante", p, a)
        check(p < (min(k, p - 2) + 2)**2, "cota de ensayo", p, k)
        prev = p
        shift += modulus * ((-a - shift) * pow(modulus, -1, p) % p)
        modulus *= p
    check(all((shift + a) % p == 0 for p, a in pairs), "traslación", r)
    for n in range(b, r + 1):
        # Contar por posición, sin máscaras ni enumeración de progresiones.
        degrees = [sum(x % p == a for p, a in pairs) for x in range(1, n + 1)]
        if 0 in degrees:
            raise ValueError("hueco", n, degrees.index(0) + 1)
    check(all(gcd(shift + x, modulus) > 1 for x in range(1, r + 1)), "TCR", r)
    return degrees


def audit(files):
    trial_limits()
    table = files["CoverData.lean"]
    blocks = list(declarations(table))
    records = list(declarations(files["CoverRecords.lean"]))
    rows = json.loads(files["tabla_fija/coberturas.json"])
    extra = json.loads(files["mascara_primos/ejemplos.json"])
    check(len(blocks) == len(rows) == 72 and len(extra) == len(records) == 2, "cantidad")
    check(all(t[0] == 5 for t in blocks), "corte")
    check([t[:3] for t in records] == [(7, 733, 733), (11, 1879, 1879)], "ejemplos")
    tree(table, {r:b for q, b, r, k, pairs in blocks})
    sizes, npairs, zeros, sites = [], 0, 0, 0
    for (q, b, r, k, pairs), row in zip(blocks + records, rows + extra):
        check(set(row) == {"q", "n", "residuos"} and type(row["q"]) is type(row["n"]) is int
              and (q, r) == (row["q"], row["n"]), "cabecera JSON", r)
        check(all(type(a) is int for a in row["residuos"])
              and [a for p, a in pairs] == row["residuos"], "residuos JSON", r)
        ps = [p for p, a in pairs]
        check(ps == [p for p in PRIMES if q <= p <= r] and ps[-1] == b, "lista completa", r)
        if r in BELTRAN:
            beltran(r, pairs)
        d = coverage(q, b, r, k, pairs)
        if r == 733:
            check(Counter(d) == {1:654, 2:73, 3:5, 24:1} and d[352] == 24, "perfil 733")
        if r == 1879:
            check(Counter(d) == {1:1672, 2:195, 3:11, 47:1} and d[913] == 47, "perfil 1879")
        sizes.extend(range(b, r + 1))
        npairs += len(pairs)
        zeros += sum(a == 0 for p, a in pairs)
        sites += len(d)
    check(sizes == list(range(239, 683)) + [733, 1879], "partición")
    check((npairs, zeros, sites, sum(sizes)) == (6568, 76, 35872, 207074), "totales")
    return len(sizes), sum(sizes), npairs, sites


def reject(reason, action, *args):
    try:
        action(*args)
    except ValueError as exc:
        if exc.args[0] == reason:
            return 1
        raise RuntimeError("rechazo imprevisto", reason, exc.args) from exc
    raise RuntimeError("alteración aceptada", reason)


def self_test(files):
    good = [(2, 1), (3, 2), (5, 4)]
    check(coverage(2, 5, 5, 1, good) == [1, 1, 1, 1, 2], "positivo pequeño")
    coverage(2, 13, 13, 2, [(2, 1), (3, 1), (5, 2), (7, 1), (11, 6)])
    changes = [
        ("orden o cotas", 2, 5, 5, 1, [(2, 0), (2, 1)]),
        ("primo", 2, 5, 5, 1, good[:2] + [(4, 0)]),
        ("hueco", 2, 5, 5, 1, good[:2] + [(5, 3)]),
        ("hueco", 2, 5, 6, 1, good),
        ("hueco", 2, 5, 5, 1, [(2, 1), (3, 1), (5, 3)]),
        ("orden o cotas", 3, 5, 5, 1, good),
        ("orden o cotas", 2, 4, 5, 1, good),
        ("cota de ensayo", 2, 5, 5, 0, good),
        ("representante", 2, 5, 5, 1, good[:2] + [(5, 9)]),
        ("representante", 2, 5, 5, 1, [(2, True)] + good[1:]),
    ]
    nbad = sum(reject(label, coverage, *args) for label, *args in changes)
    table = files["CoverData.lean"]
    blocks = list(declarations(table))
    starts = {r:b for q, b, r, k, pairs in blocks}
    nbad += reject("unión", tree, table.replace("b := 456", "b := 455"), starts)
    nbad += reject("hueco", coverage, 5, 238, 238, 14, blocks[0][4][:-1])
    pairs240 = blocks[0][4]
    nbad += reject("permutación", beltran, 240, pairs240[:-2] + [(233, 109), (239, 128)])
    nbad += reject("Beltran", beltran, 240, [(p, a + int(p == 193)) for p, a in pairs240])
    for q, b, r, k, pairs in declarations(files["CoverRecords.lean"]):
        nbad += reject("hueco", coverage, q + 1, b, r, k, pairs[1:])
        nbad += reject("hueco", coverage, q, b - 1, r - 1, k, pairs[:-1])
    return nbad


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        print("VIOLATION:", self_test(sources()), "alteraciones rechazadas por su causa")
        sys.exit(10)
    if sys.argv[1:]:
        sys.exit("Uso: control.py [--self-test]")
    try:
        sizes, points, classes, crt = audit(sources())
    except ValueError as err:
        print("VIOLATION:", err)
        sys.exit(10)
    print("CONTROL_OK", sizes, "tamaños", points, "sitios", classes, "clases", crt, "pruebas TCR")
