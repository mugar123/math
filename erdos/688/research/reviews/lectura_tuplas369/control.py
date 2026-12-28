#!/usr/bin/env python3
"""Lectura B-369. Cotejo de firmas y pruebas independientes de fronteras finitas."""

from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import factorial, isqrt
from pathlib import Path
import json
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[3]
CUT = ROOT / "research/statement_checks/lectura33"


class Failure(Exception):
    pass


def require(ok, label):
    if not ok:
        raise Failure(label)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def sources(fault=""):
    """Comparar cada recorte con su ámbito local y el final de su encabezamiento."""
    sealed = {
        "lectura.md": "51b5f9639b82c382e6c0f0e4586551aa85a0ed8433f33913d42b0aaf2c198709",
        "tipos.txt": "43d266b8e902f782f80f5bc4bb432fad598d086dc56699c126fe5daf91c4e89b",
        "premisas.txt": "c82b05616692f793755312643dd3933131933b15994bd0d1ea6559d6820444dc",
        "extraer.py": "1b4474d136a871f4d3e9d947018071cde9fe6c0c352ea5613b772c018346922a",
        "fuentes.sha256": "cfc2eaa3ba99d0fa98874ce69be352342db1c8792fa8b8e449a732dca58ba055",
        "premisas.sha256": "6724bb3620f67fedbdfb40d694cbf28ef1e44175ad09f99f0c93c272586bf935",
    }
    for file, value in sealed.items():
        require(digest(CUT / file) == value, file)
    catalogue = json.loads((ROOT / "docs/research/priority-state.json").read_text())
    card, = (c for c in catalogue["cards"] if c["id"] == "B-369")
    hand, = (h for h in catalogue["handoffs"]
             if h["id"] == "B-369" and h["role"] == "producer")
    for group in (card["sources"], hand["evidence"]):
        require(len(group) == 12, "catálogo")
        for file, value in group.items():
            require(digest(ROOT / file) == value, file)
    modules = {name for name in hand["evidence"] if name.endswith(".lean")}
    require(len(modules) == 10, "módulos")
    declarations = re.compile(r"^(?:noncomputable )?(def|theorem) (\w+)\b", re.M)
    signatures = set()
    counts = [0, 0, 0, 0]
    for title, manifest in (("tipos.txt", "fuentes.sha256"), ("premisas.txt", "premisas.sha256")):
        hashes = {}
        for line in (CUT / manifest).read_text().splitlines():
            value, file = line.split()
            location = CUT if file == title else ROOT
            require(digest(location / file) == value, file)
            hashes[file] = value
        header, *blocks = (CUT / title).read_text().rstrip().split("\n\n")
        fields = [line.split(" · ") for line in header.splitlines()[1:]]
        require(set(hashes) == {title, *(f for f, _, _ in fields)}, "manifiesto")
        parts = iter(blocks)
        for file, namespace, names in fields:
            src = (ROOT / file).read_text()
            if file in modules:
                require(namespace == "Erdos688.Tuple", "ámbito")
                require([n for _, n in declarations.findall(src)] == names.split(), "inventario")
                require(not re.search(r"\b(?:sorry|admit|axiom|unsafe|native_decide)\b", src), file)
            for name in names.split():
                block = next(parts)
                if name == "transfer" and fault == "firma":
                    block = block.replace("∀ z", "∃ z")
                start, = (m for m in declarations.finditer(src) if m[2] == name)
                prefix = src[:start.start()]
                require(re.findall(r"^namespace (\S+)", prefix, re.M)[-1] == namespace, "ámbito")
                suffix = src[start.start():]
                require(suffix.startswith(block), "firma")
                rest = suffix[len(block):]
                if start[1] == "def":
                    require(re.match(r"\n(?:\n|\S)", rest), "definición incompleta")
                    counts[0 if file in modules else 1] += 1
                else:
                    require(re.match(r" :=(?: by)?\n", rest), "firma incompleta")
                    if file in modules:
                        signatures.add(name)
                        counts[2] += 1
                        require(src.count("\n#print axioms " + name + "\n") == 1, "axiomas")
                    else:
                        counts[3] += 1
        require(next(parts, None) is None, "sobrantes")
    require(counts == [14, 18, 45, 6] and len(signatures) == 45, "conteos")
    log = (ROOT / "research/lean/10-tuplas.log").read_text()
    pattern = r"^'Erdos688\.Tuple\.(\w+)' depends on axioms: \[propext, Classical.choice, Quot.sound\]$"
    require(sorted(re.findall(pattern, log, re.M)) == sorted(signatures), "registro")
    for file in ("auditar.py", "research/lean/compuerta.sh"):
        listed = re.findall(r"Erdos688\.Tuple\.(\w+)", (ROOT / file).read_text())
        require(sorted(listed) == sorted(signatures), file)
    lake = tomllib.loads((ROOT / "lakefile.toml").read_text())
    for file in modules:
        mod = Path(file).stem
        require(mod in lake["defaultTargets"] and mod in {x["name"] for x in lake["lean_lib"]},
                "Lake")
        require(f"{digest(ROOT / file)}  {file}\n" in log and f"replaying {mod}\n" in log, "registro")
    return "/".join(map(str, counts))


def algebra(fault=""):
    """Tras y=(p−1)r hay grados parciales a lo sumo 2,2,1,2,3."""
    def score(l, x, v):
        return l*l + l*x - 11*((x-l/25)**2 + v)

    total = 0
    grid = (Q(-1), Q(0), Q(2))
    for l, x, v, r, p in product(grid, grid, (0, 1), grid, (Q(3, 2), 2, 4, 7)):
        new_v = v + (p - int(fault == "varianza"))*r*r
        lhs = p*score(l, x+r, new_v)
        rhs = (p-1)*score(l, x, v) + score(l, x+p*r, new_v)
        require(lhs == rhs, "varianza")
        total += 1
    # X=2L/5+d. El término constante, el mixto y ambos cuadrados son no positivos.
    require(score(Q(1), Q(2, 5), 0) == -Q(16, 625) and 1-22*Q(9, 25) < 0, "signo")
    # X=L/25−3+d, d en [0,8]. La corrección lineal y cuadrática en d es positiva.
    lo = 100000
    require(Q(14, 25)*lo + 55 - 11*8 > 0, "extremo")
    loss = Q(999, 1000)
    goal = Q(1022 if fault == "margen" else 1021, 1000)
    a = loss*Q(639, 625)-goal
    b = -loss*Q(53, 25)
    c = -66*loss
    require(min(a, 2*a*lo+b, a*lo*lo+b*lo+c) > 0, "margen")
    # Resta en el peor origen a=2W y absorción de log 3.
    d = Q(9997 if fault == "ventana" else 9998, 10000)
    require(d*30002 <= Q(9999, 10000)*30000 and 3*d - 2*Q(10001, 10000) >= loss,
            "ventana")
    return total


def primes(m):
    return [p for p in range(2, m+1) if all(p % j for j in range(2, isqrt(p)+1))]


def blocks(fault=""):
    """Potencias en el corte exacto y extremos de todas las ventanas pequeñas."""
    powers = windows = 0
    for p in primes(31):
        m = p**25
        # x=0, h=M, t=2. Quito p una y otra vez, incluso si p ya divide a t.
        for j in range(25):
            t = 2*p**j
            k, residue = divmod(2*m, t)
            require(not residue and k % p == 0 and k == p**(25-j), "potencias")
            allowed = set() if fault == "potencias" else {p}
            require(k//p == 1 or p in allowed, "potencias")
            if t < m:
                require(max(m-t*p, 0) < m-t, "descenso")
            else:
                require(p == 2 and j == 24 and t == m, "caso base")
            powers += 1
    ps = primes(3*60)
    for m in range(1, 61):
        for x in range(m+1):
            for t in range(1, m+1):
                if (x+m)**5 < m**3*t**5:
                    break
                a, b = (x+m)//t, (x+2*m)//t
                candidates = {t*p-x-m for p in ps if a < p <= b}
                observed = {h for h in range(1, m + (fault != "extremo"))
                            if (x+m+h) % t == 0 and (x+m+h)//t in ps}
                require(observed == candidates, "extremo")
                require(all(((x+m+h)//t)**5 > m**3 for h in candidates), "corte")
                windows += 1
    return powers, windows


def omissions(fault=""):
    """Todas las partes de [1,M] y todas las clases de la banda alta, M≤11."""
    cases = assignments = 0
    for m in range(1, 12):
        points = list(range(1, m+1))
        ps = primes(m)
        low = [p for p in ps if p**5 <= m**3]
        high = [p for p in ps if p not in low]
        masks = {p: [sum(1 << (x-1) for x in points if x % p == r)
                     for r in range(p)] for p in ps}
        full = (1 << m) - 1
        # Las condiciones del extremo superior se ensayan incluso cuando p=M.
        free = set()
        for z in product(*(range(p) for p in high)):
            taken = 0
            for p, r in zip(high, z):
                if p != m or fault != "banda":
                    taken |= masks[p][r]
            rest = full ^ taken
            require(all(rest & masks[p][r] == 0 for p, r in zip(high, z)), "banda")
            free.add(rest)
            assignments += 1
        # Exploro además todas las divisiones auxiliares del tramo bajo.
        for cut in range(len(low)+1):
            small, mid = low[:cut], low[cut:]
            cols = [sum(1 << (x-1) for x in points if all((x+m+h) % p for p in mid))
                    for h in points]
            row_count = [sum(all((x+m+h) % p for p in mid) for h in points) for x in points]
            for R in range(full+1):
                x_total = sum(v for i, v in enumerate(row_count) if R >> i & 1)
                h, chosen = max(enumerate((R & c for c in cols), 1), key=lambda t: t[1].bit_count())
                require(sum((R & c).bit_count() for c in cols) == x_total <= m*chosen.bit_count(),
                        "traslado")
                for p in mid:
                    forbidden = (-m-h + int(fault == "residuo")) % p
                    require(not (chosen & masks[p][forbidden]), "residuo")
                goal, den = chosen.bit_count(), 1
                for p in small:
                    pick = max if fault == "poda" else min
                    discard = pick(masks[p], key=lambda mask: (chosen & mask).bit_count())
                    chosen &= ~discard
                    goal *= p-1
                    den *= p
                    require(chosen.bit_count()*den >= goal, "poda")
                tested = ps if R in free else low
                require(chosen & ~R == 0 and all(any(not (chosen & c) for c in masks[p])
                                               for p in tested), "omisión")
                cases += 1
    return cases, assignments


def charge(fault=""):
    """Se induce la clase local. Un sitio al final y un cobro por fila como máximo."""
    cases = last = triple = 0
    for n, p in ((19, 3), (75, 5)):
        require(n**46 < p**125 and p**8 <= n**3, "fila")
        m = n//p+1
        partners = [q for q in primes(m) if m**3 < q**5]
        require(all(p < q <= n for q in partners), "socios")
        for values in product(*(range(q) for q in [p, *partners])):
            z = {q: v+2*q for q, v in zip([p, *partners], values)}
            start = 1 + (z[p]-1) % p
            y = {q: (1+(z[q]-start)*pow(p, -1, q)) % q for q in partners}
            induced = {start+p*(i-1) for i in range(1, m+1)
                       if any(i % q == y[q] for q in partners)}
            actual = {x for x in range(start, n+1, p) if any((x-z[q]) % q == 0 for q in partners)}
            require(induced & set(range(1, n+1)) == actual, "índices")
            require(len(induced)-len(actual) <= int(fault != "último"), "último")
            last += len(induced)-len(actual)
            lost = charged = 0
            for x in range(1, n+1):
                hits = [q for q in z if (x-z[q]) % q == 0]
                lost += max(0, len(hits)-1)
                triple += int(len(hits) >= 3)
                for q in hits:
                    bigger = sum(t > q for t in hits)
                    charged += bigger if fault == "pares" else int(bigger > 0)
            require(charged == lost, "pares")
            cases += 1
    require(last > 0 and triple > 0, "testigos")
    return cases, last, triple


def constants(fault=""):
    gain, upper = Q(1021, 1000), Q(102, 100)
    delta = Q(1, 1020 if fault == "densidad" else 1021)
    require(gain*(1-delta) >= upper, "densidad")
    floor = Q(98 if fault == "diámetro" else 99, 100)
    require(floor*Q(999, 1000)*upper > 1, "diámetro")
    u, v = Q(46, 125), Q(3, 8)
    base = sum(Q(1, factorial(i)) for i in range(11))
    upper_e = base + Q(1, 10*factorial(10))
    require(1/base < u < v and v/u == Q(375, 368), "banda")
    # 1−1/x ≤ log x ≤ x−1, y 1+d ≤ exp d ≤ 1/(1−d) para 0≤d<1.
    d_min, d_max = delta*(1-u/v), delta*(v/u-1)
    lo, hi = (1-d_max)/upper_e, 1/(base*(1+d_min))
    bound = Q(367872 if fault == "decimal" else 367873, 10**6)
    require(Q(367872, 10**6) < lo < hi < bound < 1/upper_e, "decimal")
    # Corolario escrito de la revisión. Descontar las tuplas ya extraídas.
    rate = Q(203, 200)
    rounds = Q(1, 200 if fault == "retiradas" else 250)
    margin = gain*(1-delta-rate*rounds)-rate
    require(margin > 0 and floor*Q(999, 1000)*rate > 1, "retiradas")
    harmonic = Q(0)
    reciprocal = Q(1)
    ps = primes(256)
    for t in range(1, 257):
        harmonic += Q(1, t)
        if t in ps and not (fault == "producto" and t == 2):
            reciprocal *= Q(t, t-1)
        require(reciprocal >= harmonic, "producto")
    shared = gain*(1-delta) - rate*rounds - rate
    require(shared == Q(47, 50000), "comunes")
    return str(lo), str(hi), str(margin), str(shared)


def main(args):
    groups = ((sources, ["firma"]), (algebra, ["varianza", "margen", "ventana"]),
              (blocks, ["potencias", "extremo"]), (omissions, ["banda", "residuo", "poda"]),
              (charge, ["último", "pares"]), (constants, ["densidad", "diámetro", "decimal", "retiradas", "producto"]))
    if args not in ([], ["--self-test"]):
        return 2
    checks = [str(test()) for test, _ in groups]
    if not args:
        print("CONTROL_OK", *checks)
        return 0
    caught = []
    for test, faults in groups:
        for fault in faults:
            try:
                test(fault)
            except Failure as err:
                require(str(err) == fault, "diagnóstico distinto")
                caught.append(fault)
            else:
                raise RuntimeError(f"No se detectó {fault}")
    print("VIOLATION:", ", ".join(caught))
    return 10


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
