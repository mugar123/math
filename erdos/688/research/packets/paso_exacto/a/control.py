#!/usr/bin/env python3
"""Control de los pasos finitos de A, fuera de las bandas asintóticas."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product


class Violation(Exception):
    pass


def check(ok, where):
    if not ok:
        raise Violation(where)


N = 5**5
P = (17, 19, 23)
S = (29, 31)
T = (37, 41, 43)
V = P + S + T
I = set(range(1, N + 1))
X = {v: {x for x in I if x % v == 1} for v in V}


def scales():
    # Márgenes utilizados en (A3) y (A5).
    h = F(56, 1000)
    check(2 * F(369, 1000) + (1 - F(369, 1000)) / 2 < 1 + F(55, 1000),
          "cola de grados de P")
    limits = []
    for i in (1, 2, 3):
        exp = 1 - (3 - i) * F(368, 1000) - i * F(490, 1000) + (3 + i) * h
        limits.append(exp)
    check(limits == [F(-2, 1000), F(-68, 1000), F(-134, 1000)], "ternas")
    check(1 - F(493, 1000) - F(199, 400) == F(95, 10000), "parejas")


def anchors():
    # 0 es presencia en la base, 1 indica adición. Contar patrones
    # de ternas repetidas que contienen como mínimo una adición en x.
    patterns = 0
    for at_x in product((0, 1), repeat=3):
        for at_y in product((0, 1), repeat=3):
            k = sum(at_x)
            if not k:
                continue
            common = sum(a == b == 0 for a, b in zip(at_x, at_y))
            i = 3 - common
            prescribed = sum(a == 0 and b == 1 for a, b in zip(at_x, at_y))
            check(1 <= k <= i <= 3 and prescribed == i-k, "anclajes comunes")
            check((3-k) + prescribed + k + k == 3+i, "potencia de H")
            patterns += 1
    check(patterns == 56, "cobertura de patrones")


def repeated(rows):
    return [frozenset(triple) for triple in combinations(V, 3)
            if len(set.intersection(*(rows[v] for v in triple))) > 1]


def attempt(self_test):
    check(not repeated(X), "unicidad en la base")
    # Se vacían las tres distinguidas de T. Se activan dos sitios
    # de la misma trayectoria y uno de otra, todos con el mismo q.
    base = {v: X[v].copy() if v in P + S else set() for v in V}

    def pair_only(p, r):
        return sorted(x for x in X[p] & X[r] if sum(x in X[v] for v in P + S) == 2)

    q = T[0]
    x, y = pair_only(P[0], S[0])[:2]
    z = pair_only(P[1], S[1])[0]
    check((x - y) % (P[0] * S[0]) == 0, "paso original")
    base[q].update((x, y, z))
    bad = repeated(base)
    check(bad == [frozenset((P[0], S[0], q))], "terna de prueba")
    if not self_test:
        for triple in bad:
            sites = set.intersection(*(base[v] for v in triple))
            base[q].difference_update(sites)
    check(not repeated(base), "terna repetida no cancelada")
    check(z in base[q], "se perdió la activación admisible")
    # Añadir las parejas faltantes y después los sitios exclusivos.
    pairs = [(u, v) for u, v in combinations(V, 2) if v in T]

    def empty():
        return I - set.union(*base.values())

    repaired = 0
    for u, v in pairs:
        need = N // (u * v) - len(base[u] & base[v])
        check(need >= 0, "sobrecarga")
        if u in T:
            allowed = empty()
        else:
            allowed = base[u] - set.union(*(base[w] for w in V if w != u))
        check(len(allowed) >= need, "falta espacio para reparar pares")
        add = sorted(allowed)[:need]
        base[u].update(add)
        base[v].update(add)
        repaired += need
    for v in T:
        need = len(X[v]) - len(base[v])
        check(0 <= need <= len(empty()), "falta espacio para longitudes")
        base[v].update(sorted(empty())[:need])
    for u, v in pairs:
        check(len(base[u] & base[v]) == N // (u * v), "piso de parejas")
    check(not repeated(base), "la reparación creó una terna")
    for p in P:
        for r in S:
            check(X[p] & X[r] == base[p] & base[r], "trayectoria cambiada")

    # Intercambiar los nombres y comprobar tamaños y cambios por pares.
    old = {v: {j: {x for x in I if x % v == j} for j in range(v)} for v in V}
    new = {v: {j: cells[j].copy() for j in cells} for v, cells in old.items()}
    changed = {v: X[v] ^ base[v] for v in V}
    for v in T:
        for i, j in zip(sorted(base[v] - X[v]), sorted(X[v] - base[v])):
            new[v][1].remove(j)
            new[v][1].add(i)
            new[v][i % v].remove(i)
            new[v][i % v].add(j)
        check(new[v][1] == base[v], "distinguida de tamaño incorrecto")
        check(set.union(*new[v].values()) == I, "falta una posición")
        for j in range(v):
            check(len(new[v][j]) == len(old[v][j]), "celda de tamaño incorrecto")
    tested = 0
    for u, v in combinations(V, 2):
        for i in range(u):
            for j in range(v):
                old_u, old_v = old[u][i], old[v][j]
                diff = (old_u & old_v) ^ (new[u][i] & new[v][j])
                support = ((changed[u] & old_v) | (changed[v] & old_u)
                           | (changed[u] & changed[v]))
                check(diff <= support, "cambio fuera del soporte del §4")
                tested += 1
    return repaired, tested


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        scales()
        anchors()
        repairs, cells = attempt(args.self_test)
        print(f"CONTROL_OK A, {repairs} reparaciones y {cells} parejas de celdas")
    except Violation as exc:
        print("VIOLATION", exc)
        raise SystemExit(10)
