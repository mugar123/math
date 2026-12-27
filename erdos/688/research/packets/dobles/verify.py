"""Segundo recuento exacto del certificado de 120 celdas, por proyecciones y CRT.

Para cada fila se comprueban condiciones locales por separado en F_2, F_3 y F_5.
La distribución global es el producto de las tres. Las celdas de cada
proyección se acumulan mediante diferencias de cargas, no por muestreo.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import json
import subprocess
import sys

FILE = Path(__file__).with_name("dobles120.json")
DIGEST = "f8e45742309ae5d58aeb57646749f76a4225a3d5a90326e554f60f3d3d89b77c"
N = 120
DEN = 10**10
K = Q(282629, 250000)
KAPPA = Q(22609, 20000)
SLACK = Q(1, 50000)
INDICES = {"A3": (-1, 0, 1), "A4": (-2, -1, 0, 1),
           "B5": (-2, -1, 0, 1, 2), "B6": (-3, -2, -1, 0, 1, 2)}
PRIMES = (2, 3, 5)


def need(condition, reason):
    if not condition:
        print("VIOLATION: " + json.dumps({"case": reason}, sort_keys=True))
        raise SystemExit(10)


def tag(value):
    if isinstance(value, str):
        need(value in {"A", "B"}, "papel de primo")
        return value
    need(isinstance(value, list) and len(value) == 3, "terna de liso")
    i, j, k = value
    need(i in (0, 1, 2) and j in (0, 1) and k in (0, 1), "tipo de liso")
    return (int(i), int(j), int(k))


def factor(t):
    if isinstance(t, str):
        return 2 if t == "B" else 1
    return 1 if t[0] == 1 else 2


def local(t, p):
    if isinstance(t, tuple):
        divides = {2: t[0] == 0, 3: bool(t[1]), 5: bool(t[2])}[p]
        if divides:
            return {0}
    return set(range(1, p))


def check_crt(forms):
    vectors = {(a, b) for a, b, t in forms}
    need((1, 0) in vectors and (0, 1) in vectors, "coordenadas de base")
    for a, b, _ in forms:
        need(gcd(a, b) == 1, "forma no primitiva")
    for (a, b, _), (c, d, _) in combinations(forms, 2):
        det = abs(a*d-b*c)
        need(det > 0, "formas proporcionales")
        for p in PRIMES:
            while det % p == 0:
                det //= p
        need(det == 1, "factor primo de determinante")
    for p in PRIMES:
        allowed = [local(t, p) for a, b, t in forms]
        counts = [Counter() for _ in forms]
        for x in range(p):
            for y in range(p):
                vals = [(a*x+b*y) % p for a, b, _ in forms]
                if all(t in s for t, s in zip(vals, allowed)):
                    for c, v in zip(counts, vals):
                        c[v] += 1
        for c, goal in zip(counts, allowed):
            need(c.keys() == goal and min(c.values()) == max(c.values()), "uniformidad local")


def band(t):
    if t == "P":
        return N, 2*N
    if isinstance(t, str):
        return N//3, N//2 if t == "B" else N
    return 0, N//factor(t)


def cap(t, j, retired):
    if t == "P":
        return Q(1, 2)
    if t == "I":
        return retired[j // 2] / 2
    if isinstance(t, str):
        return retired[j // 2]
    return K * prod(Q(len(local(t, p)), p) for p in PRIMES)


def verify(rows, target, min_gap):
    need(1 < target < K, "intervalo de kappa")
    retired = defaultdict(Q)
    flows = defaultdict(lambda: defaultdict(Q))
    incentive = Counter()
    n_rows = 0
    mass_b = Q(0)
    for record in rows:
        kind, *params, units = record
        need(type(units) is int and units > 0, "peso")
        m = Q(units, DEN)
        incentive[kind] += m/N
        if kind == "a":
            (j,) = params
            need(type(j) is int and N//6 <= j < N//2, "intervalo de retiro")
            retired[j] += m
            continue
        if kind == "F":
            x, y, l, r = params
            t, u = tag(l), tag(r)
            need(factor(t) == 2 and factor(u) == 1, "paridad de F")
            forms = [(1, 0, t), (0, 1, u), (2, 1, "P")]
            endpoints = [(i*(2 if t == "B" else 1), j*2) for i, j in ((x, y), (x+1, y+1))]
        else:
            need(kind in INDICES, "familia de cadena")
            p, h, dp, dh, labels = params
            tags = [tag(x) for x in labels]
            steps = INDICES[kind]
            need(len(tags) == len(steps) and dp > 0, "tamaño y sentido de cadena")
            start = int(factor(tags[-steps[0]]) == 1)
            endpoints = []
            for b, a in ((p, h), (p+dp, h+dh)):
                need(0 <= a <= b, "desplazamiento")
                need((N//6 <= b <= N//4) if kind.startswith("B")
                     else (N//4 <= b <= N//2), "banda del paso")
                endpoints.append((2*b, a+start*b))
            forms = [(1, 0, "I")]
            for i, t in zip(steps, tags):
                sign = 1 if i >= 0 else -1
                div = factor(t)
                need((i-start) % 2 == 2-div, "paridad de la forma")
                forms.append((sign*(i-start)//div, sign*2//div, t))
            if "B" in tags:
                mass_b += m/N
        check_crt(forms)
        n_rows += 1
        for a, b, t in forms:
            left, right = sorted(a*x+b*y for x, y in endpoints)
            lo, hi = band(t)
            need(lo <= left < right <= hi, "intervalo de proyección")
            flows[t][left] += m/(right-left)
            flows[t][right] -= m/(right-left)
    need(all(0 <= m <= 1 for m in retired.values()), "probabilidad de retiro")
    for t, flow in flows.items():
        level = Q(0)
        for j in range(2*N):
            level += flow[j]
            need(0 <= level <= cap(t, j, retired), "capacidad")
        need(level + flow[2*N] == 0, "cierre de proyección")
    charge = sum(m*(2 if i >= N//4 else 4) for i, m in retired.items()) / N
    gain = sum(len(s)*incentive[t] for t, s in INDICES.items()) + incentive["F"]
    gap = Q(1, 2) - target * (K + charge - gain) / K
    need(gap > min_gap, "margen insuficiente")
    need(mass_b > Q(217, 10000), "masa de dobles")
    return {"registros": len(rows), "formas": n_rows, "margen": str(gap),
            "masa_B": str(mass_b), "kappa": str(target), "K": str(K),
            "capacidad": True, "uniformidad": True, "geometria": True, "datos": DIGEST}


def self_test(rows):
    for case, reason in [("margen", "margen insuficiente"), ("retiro", "probabilidad de retiro"),
                         ("paridad", "paridad de la forma")]:
        result = subprocess.run([sys.executable, "-O", __file__, "--mutate", case],
                                capture_output=True, text=True, timeout=9)
        line = "VIOLATION: " + json.dumps({"case": reason}, sort_keys=True)
        if result.returncode != 10 or result.stdout.strip() != line:
            raise SystemExit(f"Calibración incorrecta de {case}: {result}")
        print(line)
    verify(rows, KAPPA, SLACK)
    print("CONTROL_OK")


def main():
    raw = FILE.read_bytes()
    need(sha256(raw).hexdigest() == DIGEST, "identidad del certificado")
    rows = json.loads(raw)
    if sys.argv[1:] == ["--self-test"]:
        self_test(rows)
        return
    threshold = SLACK
    if sys.argv[1:] == ["--mutate", "margen"]:
        threshold = Q(1, 30000)
    elif sys.argv[1:] == ["--mutate", "retiro"]:
        rows[0][-1] += 1
    elif sys.argv[1:] == ["--mutate", "paridad"]:
        rows[1][-2][0] = [1, False, True]
    elif sys.argv[1:] not in ([], ["--json"]):
        raise SystemExit("Uso: verify.py [--self-test|--json]")
    report = verify(rows, KAPPA, threshold)
    if "--json" not in sys.argv:
        val = Q(report["margen"])
        print(f"Margen exacto {val} ≈ {float(val):.12g}")
        constants = {"script": "verify.py", "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                     "constants": {"margen": str(val), "kappa": str(KAPPA), "registros": str(len(rows))}}
        Path(__file__).with_name("constants.json").write_text(json.dumps(constants, indent=2, sort_keys=True)+"\n")
    print(json.dumps(report, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main()
