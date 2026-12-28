"""Verificación finita para A. Todos los cálculos son enteros."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, product
from random import Random


def require(good, reason):
    if not good:
        raise ValueError(reason)


def wave(i, h):
    return int(0 <= i < h) - int(h <= i < 2 * h)


def test_sign(mutate):
    for h in (1, 2, 4, 8, 16, 32):
        total = 0
        for ell in range(-2 * h, 2 * h + 1):
            direct = sum(wave(i, h) * wave(i + ell, h) for i in range(2 * h))
            u = abs(ell)
            expected = 2 * h - 3 * u if u <= h else u - 2 * h
            if mutate and ell == h:
                expected *= -1
            require(direct == expected, "signo en el cambio de mitad")
            total += direct
        require(total == 0, "suma de ambas orientaciones")


def inspect_points(points, p, q, m, h, flags):
    size = len(points)
    for (i, a), (j, b) in combinations(points, 2):
        k, rem = divmod(j - i, p)
        t = b - a
        require(rem == 0 and k and t and (p * k + t) % q == 0, "vector")
        require(abs(p * k + t) < m + 4 * h, "altura del divisor")
    if size < 2:
        return
    flags.add("dos contactos")
    i0, v0 = points[0]
    vectors = [((i - i0) // p, v - v0) for i, v in points[1:]]
    det = [a * d - b * c for (a, b), (c, d) in combinations(vectors, 2)]
    require(all(x % q == 0 for x in det), "determinante")
    if any(det):
        flags.add("triángulo")
        require((size - 2) * q <= 8 * m * h, "área")
    else:
        flags.add("recta")
        diffs = [(j - i, b - a) for (i, a), (j, b) in zip(points, points[1:])]
        require(len(set(diffs)) == 1, "consecutividad")
        dx, dy = diffs[0]
        require(dx * (size - 1) <= m and abs(dy) * (size - 1) <= 4 * h,
                "paso corto")


def row_check(m, h, residues, flags):
    primes = sorted(residues)
    require(min(primes) ** 2 > m + 4 * h and min(primes) > 4 * h, "tamaños")
    degrees = [sum(i % p == a for p, a in residues.items()) for i in range(m)]
    prefix = [0]
    for d in degrees:
        prefix.append(prefix[-1] + d)
    direct, from_pairs = Counter(), Counter()
    for j in range(m - 2 * h + 1):
        mass = prefix[j + 2 * h] - prefix[j]
        difference = 2 * prefix[j + h] - prefix[j] - prefix[j + 2 * h]
        direct[mass] += difference ** 2
        from_pairs[mass] += mass
    for p, q in product(primes, repeat=2):
        if p == q:
            continue
        points = []
        for v in range(1 - 2 * h, 2 * h):
            i = residues[p] + p * (((residues[q] - v - residues[p]) *
                                    pow(p, -1, q)) % q)
            if i >= m or not 0 <= i + v < m:
                continue
            points.append((i, v))
            if v == 0:
                flags.add("mismo sitio")
            lo = max(0, max(i, i + v) - 2 * h + 1)
            hi = min(m - 2 * h, min(i, i + v))
            if hi - lo + 1 < 2 * h - abs(v):
                flags.add("borde")
            for j in range(lo, hi + 1):
                mass = prefix[j + 2 * h] - prefix[j]
                from_pairs[mass] += wave(i - j, h) * wave(i + v - j, h)
        inspect_points(sorted(points), p, q, m, h, flags)
    require(direct == from_pairs, "coeficientes por masa incorrectos")
    for p in primes:
        for k in range(1, m // p + 1):
            for t in range(1 - 4 * h, 4 * h):
                require(sum((p * k + t) % q == 0 for q in primes if q != p) <= 1,
                        "divisor único")


def cross_rows(center, flags):
    n, radius, bound = 18000, 5, 15
    p_set, r_set = [31, 37, 41], [43, 47, 53]
    require(min(p_set) * min(r_set) ** 2 > n, "unicidad CRT")
    require(min(p_set) ** 2 > bound + 2 * radius * max(r_set), "dos divisores")
    rows = {r: list(range(1 + (center - 1) % r, n + 1, r)) for r in r_set}
    seen = set()
    for r, s in product(r_set, repeat=2):
        if s == r:
            continue
        for x in rows[r]:
            for y in range(max(1, x - bound), min(n, x + bound) + 1):
                if (y - center) % s:
                    continue
                k = y - x
                for a, b in product(range(-radius, radius + 1), repeat=2):
                    u, v = x + a * r, y + b * s
                    if not (1 <= u <= n and 1 <= v <= n) or (k == a == b == 0):
                        continue
                    for q in p_set:
                        if (u - center) % q or (v - center) % q:
                            continue
                        delta = k + b * s - a * r
                        require(delta == v - u and delta % q == 0, "desplazamiento")
                        if delta:
                            flags.add("no nulo")
                            key = (1, r, s, k, a, b)
                        else:
                            flags.add("nulo")
                            key = (0, r if b else s, q, k, a, b)
                        require(key not in seen, "clave entre filas repetida")
                        seen.add(key)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    test_sign(parser.parse_args().self_test)
    rng = Random(688)
    flags = set()
    cases = 0
    for m, primes in [(701, (29, 31, 37, 41)), (1370, (101, 103, 107, 109)),
                      (19, (37, 43, 47))]:
        for h in (1, 2, 4):
            for anchor in (0, 1, m // 2, m - 1, None, None):
                u = {p: rng.randrange(p) if anchor is None else anchor % p for p in primes}
                row_check(m, h, u, flags)
                cases += 1
    for center in (1590, 7322, 16300):
        cross_rows(center, flags)
    required = {"mismo sitio", "borde", "recta", "triángulo", "dos contactos", "nulo", "no nulo"}
    require(required <= flags, f"faltan casos {required - flags}")
    print(f"CONTROL_OK filas={cases} comprobaciones={len(flags)}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"VIOLATION {exc}")
        raise SystemExit(10) from None
