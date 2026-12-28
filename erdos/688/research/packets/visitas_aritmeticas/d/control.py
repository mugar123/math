"""Cuentas exactas de (D1) a (D4), incluidas las piezas con paso excepcional."""
from fractions import Fraction as Q
import sys


def require(cond, detail):
    if not cond:
        print("VIOLATION", detail)
        raise SystemExit(10)


def test(n, offset, bad):
    P, T, S = (7, 11, 13, 17), (19, 23, 29, 31), (37, 41, 43)
    origin = {p: (5 + offset * p.bit_length()) % p for p in P + T + S}
    points = range(1, n + 1)
    pairs = [0] * (n + 1)
    allowed = pairs.copy()
    budget = Q(0)
    exceptional = 0
    pieces = 0
    for p in P:
        row = [x for x in points if x % p == origin[p]]
        q = next(u for u in P if u != p)
        step = q if p in (7, 11) else 3
        for c in range(step):
            cell = row[c::step]
            if not cell:
                continue
            pieces += 1
            L = [u for u in P if u != p and (u == q or (u + c) % 3)]
            require(sum(step % u == 0 for u in L) <= 1, "más de una excepción")
            for u in L:
                budget += Q(len(cell), u) + 1
                hits = [x for x in cell if x % u == origin[u]]
                skip = step % u == 0
                if skip:
                    exceptional += len(hits)
                if bad or not skip:
                    require(len(hits) <= Q(len(cell), u) + 1,
                            "paso no invertible en la predicción")
                for x in hits:
                    pairs[x] += 1
                    if not skip:
                        allowed[x] += 1
    require(sum(allowed) <= budget, "D3")
    for K in (2, 3, 5):
        F = Y = Z = J = V = 0
        A = A0 = Q(0)
        for x in points:
            d, t, s = [sum(x % p == origin[p] for p in group) for group in (P, T, S)]
            V += d * s
            F += d * s * (t <= K)
            Y += t * s
            Z += s * (s - 1)
            J += s * (d > 0)
            require(0 <= allowed[x] <= pairs[x] <= d * (d - 1), "parejas")
            if d >= 2:
                A += Q(s * pairs[x], d - 1)
                A0 += Q(s * allowed[x], d - 1)
        cost = F + Q(Y, K + 1)
        require(V > 0 and J <= cost, "D1")
        require(A*A <= 2 * sum(pairs) * (Z + cost), "D2")
        require(A0*A0 <= 2 * sum(allowed) * (Z + cost), "D2 sin excepciones")
        require(A <= A0 + 2 * J, "pago del paso excepcional")
        require(max(0, A - 2*cost)**2 <= 2 * budget * (Z + cost), "D4")
    return pieces, exceptional, sum(pairs), sum(allowed)


if __name__ == "__main__":
    bad = "--self-test" in sys.argv
    print("CONTROL_OK", [test(799 + k, k, bad) for k in range(10)])
