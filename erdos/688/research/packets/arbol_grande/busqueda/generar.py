"""Buscador de B-312. El control de los datos no importa este programa."""
from argparse import ArgumentParser
from array import array
from bisect import bisect_left, bisect_right
from math import isqrt, prod
from pathlib import Path
from time import monotonic
import lzma
import subprocess
import sys


def primes(low, high):
    return [p for p in range(low, high + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def center(b, M):
    return (b + 1) * ((M + 1) // 2) % M


def leaf(proc, m, P, Q, a, target, steps, passes, family=False):
    # Ningún producto ni ancla potencialmente grande sale de Python.
    print(m, len(P), steps, passes, target, int(family), *P,
          *(a % p for p in P), file=proc.stdin, flush=True)
    opt, *values = proc.stdout.readline().split()
    if not values:
        return None, None, float(opt)
    raw = list(map(int, values))
    w = raw[:m]
    C = raw[m:] + [max(w)] * (len(Q) - bisect_right(Q, m))
    if len(C) != len(Q):
        raise ValueError(("costes", m, P, a))
    return w, C, float(opt)


def prefix(w, slack):
    losses = [0]
    total = 0
    for v in w:
        total += v
        if total >= slack:
            break
        losses.append(total)
    return losses


def erase(active, M, T, a, w, C, n0, p, family):
    """Recorre primero los traslados y solo después las clases del nuevo primo."""
    m = len(w)
    margin = sum(w) - sum(C[:n0])
    if margin <= 0:
        raise ValueError("margen inicial no positivo")
    jobs = [(0, 0)]
    if family:
        jobs = sorted((sum(w[(a + offset - 1) % p::p]), offset)
                      for offset in range(0, M, M // p))
        if jobs[0][0] >= margin:
            return 0
    L = prefix(w, margin)
    R = prefix(reversed(w), margin)
    count = 0
    for b in T:
        if margin <= 0:
            break
        need = active[b]
        initial = len(need)
        if initial:
            left = bisect_left(L, margin) - 1
            right = bisect_left(R, margin) - 1
            c = center(b, M)
            for h in range(-left, b - m + right + 1):
                gap = margin
                if h < 0:
                    gap -= L[-h]
                if m + h > b:
                    gap -= R[m + h - b]
                for score, offset in jobs:
                    if score >= gap:
                        break
                    t = (a + h + offset - c) % M
                    need.discard(t if 2*t <= M else M - t)
        count += initial - len(need)
        # Cada objetivo después del primero incorpora un solo primo.
        if n0 < len(C):
            margin -= C[n0]
            n0 += 1
    return count


def little(values, width):
    arr = array({1: "B", 2: "H", 4: "I"}[width], values)
    if arr.itemsize != width:
        return b"".join(v.to_bytes(width, "little") for v in values)
    if sys.byteorder != "little":
        arr.byteswap()
    return arr.tobytes()


def encode(a, w, C, prefix, Q):
    m = len(w)
    high = max(w)
    if any(c != high for q, c in zip(Q, C) if q >= m):
        raise ValueError("coste de clase unitaria")
    C = C[:bisect_left(Q, m)]
    mask = bytearray([1]) * m
    for p in prefix:
        start = (a - 1) % p
        if any(w[start::p]):
            raise ValueError(("sitio ya cubierto", p, a))
        mask[start::p] = bytes(len(mask[start::p]))
    prices = [v for i, v in enumerate(w) if mask[i]]
    dw = 1 if high < 256 else 2 if high < 65536 else 4
    dc = 2 if max(C) < 65536 else 4
    return (f"{a} {m} {dw} {dc}\n".encode() + little(prices, dw) + little(C, dc))


def run(proc, low, high, family_from=47):
    T = [low] + primes(low + 1, high)
    P = primes(7, 17)
    M = prod(P)
    active = {b: set(range(M // 2 + 1)) for b in T}
    levels = []
    print("BLOQUE", T, flush=True)
    for p in primes(19, 173):
        t0 = monotonic()
        P.append(p)
        family = p >= family_from
        fixed = P[:-1] if family else P
        Q = primes(p + 1, high)
        n0 = bisect_right(Q, low)
        S = M
        M *= p
        records = []
        for b in T:
            active[b] = {min(u, M-u) for x in active[b] for u in range(x, M, S)}
        initial = sum(map(len, active.values()))
        if p >= 53:
            # Una propuesta para varias clases del nuevo primo a la vez.
            for b in reversed(T):
                need = active[b]
                c = center(b, M)
                parents = {min(u, S-u) for u in (x % S for x in need)}
                previous = -99
                for t in sorted(parents):
                    if t < previous + 8:
                        continue
                    if not any(min(y, M-y) in need for y in range(t, M, S)):
                        continue
                    a = (c + t) % M
                    previous = t
                    w, C, _ = leaf(proc, b, P, Q, a, 6, 14, 8, True)
                    if w and erase(active, M, T, a, w, C, n0, p, True):
                        records.append(encode(a, w, C, fixed, Q))
        # Para los casos restantes se fija también la última clase.
        for b in reversed(T):
            need = active[b]
            c = center(b, M)
            for t in sorted(need):
                if t not in need:
                    continue
                a = (c + t) % M
                goal = 4.0 if p == 19 else 2.2
                if t + 1 not in need and t + 2 not in need:
                    goal = .1
                w, C, g = leaf(proc, b, P, Q, a, goal, 14, 5 if p == 19 else 14)
                if not w and p >= 101 and g > -.25:
                    w, C, g = leaf(proc, b, P, Q, a, .05, 30, 14)
                    if not w and p >= 107 and g > -.025:
                        w, C, g = leaf(proc, b, P, Q, a, .01, 64, 14)
                if not w:
                    continue
                records.append(encode(a, w, C, fixed, Q))
                erased = erase(active, M, T, a, w, C, n0, p, family)
                if t in need or not erased:
                    raise ValueError(("ancla", b, p, t))
        print("NIVEL", p, initial, len(records), [len(active[b]) for b in T],
              round(monotonic() - t0, 2), flush=True)
        levels.append(f"{p} {len(records)}\n".encode() + b"".join(records))
        if not any(active.values()):
            header = f"{low} {high} {len(levels)} {family_from} 1\n".encode()
            return header + b"".join(levels)
        if max(map(len, active.values())) > 30000:
            break
    raise RuntimeError(("fases sin excluir", [len(active[b]) for b in T]))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, default=Path("precios"))
    parser.add_argument("--out", type=Path, default=Path("precios.xz"))
    parser.add_argument("--bloque", type=int, nargs=2, action="append")
    args = parser.parse_args()
    blocks = args.bloque or ((631, 726), (727, 732))
    with subprocess.Popen([str(args.solver.resolve())], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, text=True, bufsize=1) as proc:
        with lzma.open(args.out, "xb", preset=3) as out:
            for low, high in blocks:
                out.write(run(proc, low, high))
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("error del optimizador")


if __name__ == "__main__":
    main()
