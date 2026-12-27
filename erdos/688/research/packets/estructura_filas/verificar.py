"""B-152. Comprobaciones exactas de levantamientos, centrado y residuos."""
from argparse import ArgumentParser
from fractions import Fraction as Fr
from itertools import product
from math import prod


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def rep(x, m):
    """Representante entero centrado módulo m."""
    return (x + m // 2) % m - m // 2


def parity_lift(naive):
    # Marca (-1)^x. En la fila de paso impar tiene frecuencia 1/2.
    a = (3, 5, 7)
    q = 11
    n = 2 * prod(a) * q
    values = [(x, sum(x % p == 0 for p in a)) for x in range(q, n + 1, q)]
    total = sum(v for x, v in values)
    s = sum(Fr(1, p) for p in a)
    for p in a:
        count = n // (p * q)
        # En alfa=1/(2p) queda un carácter no trivial módulo p.
        # Si las casillas no nulas pesan igual, la suma vale hist[0]-hist[1].
        hist = [sum(v for x, v in values if x % p == j) for j in range(p)]
        check(len(set(hist[1:])) == 1, "histograma no uniforme", hist)
        partial = hist[0] - hist[1]
        check(partial == count < total, "frecuencia de la rama inicial", p, partial, total)
        # En alfa=1/2 se alcanza el máximo por el triángulo.
        chosen = partial if naive else total
        check(count == chosen / (p * s), "levantamiento de paridad", p, count, chosen / (p * s))


def representatives(anchors):
    p, q, r = anchors
    result = []
    for y in range(r):
        candidates = [
            (i, j, (y - i * p - j * q) // r)
            for i, j in product(range(-10, 11), repeat=2)
            if (y - i * p - j * q) % r == 0
        ]
        check(candidates, "falta representante", anchors, y)
        h = min(candidates, key=lambda a: max(map(abs, a)))
        check(sum(v * b for v, b in zip(h, anchors)) == y, "corrección entera", h, y)
        result.append(h)
    return result


def anchor_test():
    anchors = (37, 41, 43)
    neighbors = (67, 71, 73, 79)
    h = representatives(anchors)
    d = anchors[-1]
    n = 11 * 10**10
    period = n * d
    radius = 30
    edges = systems = 0
    for theta, offsets in product((0, n // 11, 6 * n // 11, n - 2), product((-9, 0, 7), repeat=3)):
        shift = dict(zip(anchors + neighbors, offsets + (2, -4, 5, 11)))
        lifts = {p: (theta + shift[p]) % n for p in shift}
        beta = {p: p * lifts[p] % n for p in shift}
        # f0 y el defecto real se miden en unidades de 1/(n*d).
        f = [(d * sum(z * beta[p] for z, p in zip(row, anchors)) - y * beta[d]) % period
             for y, row in enumerate(h)]
        g = []
        for y in range(d):
            defects = [rep(f[y] + f[z] - f[(y + z) % d], period) for z in range(d)]
            check(4 * max(map(abs, defects)) < period, "defecto demasiado grande", y)
            g.append(sum(defects))
        j, rem = divmod((d * f[1] - g[1]) % (d * period), period)
        check(rem == 0, "fallo en el carácter", theta, offsets)
        for y in range(d):
            check((d * f[y] - g[y] - j * y * period) % (d * period) == 0, "corrección", y)
        recovered = beta[d] + j * n  # escala 1/(n*d)
        check((recovered - d * lifts[d]) % period == 0, "ángulo recuperado", theta, offsets)
        for p in shift:
            check(abs(rep(d * lifts[p] - recovered, period)) <= d * radius, "distancia", p)
        for p, q in product(anchors, neighbors):
            check(abs(rep(q * beta[p] - p * beta[q], n)) <= radius * p * q, "compatibilidad", p, q)
            matches = []
            for i in range(p):
                # Si el levantamiento de p está fijado, el más próximo de q
                # se obtiene redondeando. Sólo él puede estar dentro del radio.
                b = beta[p] + i * n
                l = (q * b - p * beta[q] + p * n // 2) // (p * n)
                c = beta[q] + l * n
                if abs(q * b - p * c) <= radius * p * q:
                    matches.append((b % (n * p), c % (n * q)))
            check(matches == [(p * lifts[p], q * lifts[q])], "unicidad de la malla", p, q, matches)
            edges += 1
        systems += 1
    return systems, edges


def profile(n, residues):
    # A={3,5}, B={7,11}. Se conserva el índice que empieza en cero.
    primes = (3, 5, 7, 11)
    rows = [set(range(b, n + 1, p)) for p, b in zip(primes, residues)]
    support = sorted(rows[0] | rows[1] | rows[2] | rows[3])
    psi = [{x: int((x - residues[i]) // primes[i] % 2 == 0) for x in rows[i]}
           for i in range(2)]
    cost = sum(sum(t.values()) for t in psi)
    mass = sum(len(rows[i] & rows[j]) for i, j in product(range(2), range(2, 4)))
    detected = 0
    discrepancy = Fr(0)
    for i, j in product(range(2), range(2, 4)):
        count = sum(psi[i][x] for x in rows[i] & rows[j])
        detected += count
        discrepancy += abs(count - Fr(sum(psi[i].values()), primes[j]))
    lost = 0
    residual = [0] * 5
    marked = [0] * 5
    signs = [0] * 5
    # h_3=1, h_5=(-1)^x y 8h_* = 5h_3+3h_5.
    quadr = diag = cross = norm = lhs = 0
    for x in support:
        i, j, l, r = (int(x in row) for row in rows)
        da, db = i + j, l + r
        degree = da + db
        lost += degree - 1
        missed = db * (da - psi[0].get(x, 0) - psi[1].get(x, 0))
        color = int(x % 4 < 2)
        for t in range(2, degree):
            residual[t] += missed
            marked[t] += color * missed
            signs[t] += (2 * color - 1) * missed
        left = 3 * (1 - (-1)**x)
        right = -5 * (1 - (-1)**x)
        check(5 * left + 3 * right == 0, "centrado", x)
        if degree >= 2:
            z = i * left + j * right
            quadr += z * z
            diag += i * left**2 + j * right**2
            f = (2 * color - 1) * db
            norm += f * f
            lhs += z * f
        # Se retira la máscara únicamente en los términos cruzados.
        cross += 2 * i * j * left * right
    check(quadr == diag + cross and lhs**2 <= norm * quadr, "energía", n, residues)
    sa, sb = Fr(8, 15), Fr(18, 77)
    check(abs(n * sa * sb - mass) <= 4, "redondeo", n, residues)
    check(detected <= sb * cost + discrepancy, "coste de prueba", n, residues)
    for t in (2, 3, 4):
        k = Fr(t * t, 4 * (t - 1))
        check(mass <= k * lost + residual[t] + detected, "grado bajo", n, residues, t)
        check(2 * marked[t] - residual[t] == signs[t], "residual de parte", n, residues, t)
        check(n * sa * sb <= k * lost + sb * cost + residual[t] + discrepancy + 4,
              "desigualdad de coste", n, residues, t)
    return abs(signs[2])


def arcs():
    count = 0
    for p in (3, 5, 7, 11, 13, 17):
        for start, width, multiplier in product(range(p), range(p + 1), range(1, p)):
            values = [int((multiplier * t - start) % p < width) for t in range(p)]
            check(sum(values) == width, "arco, ciclo", p, start, width, multiplier)
            partial = 0
            for r, value in enumerate(values, 1):
                partial += value
                check(abs(p * partial - r * width) <= p * min(r, p - r, width, p - width),
                      "arco, borde", p, r)
            count += 1
    return count


def dispersion():
    primes = (17, 19, 23, 29, 31)
    hits = diffs = 0
    for n, denominator in product((2009, 104729), (401, 4096)):
        for j in range(denominator):
            good = []
            for p in primes:
                distance = min(abs(rep(p * p * j - m * denominator, p * denominator))
                               for m in range(1, p))
                if n * distance > p * p * denominator:
                    continue
                good.append(p)
                hits += 1
                check(n * abs(rep(p * p * j, denominator)) <= p * p * denominator,
                      "dispersión, condición cuadrática", p, j, denominator)
                check(n * p * abs(rep(p * j, denominator)) >= (n - p * p) * denominator,
                      "dispersión, condición lineal", p, j, denominator)
            for p, q in product(good, repeat=2):
                if p < q:
                    h = q - p
                    diffs += 1
                    check(n * abs(rep((2 * h * p + h * h) * j, denominator))
                          <= (p * p + q * q) * denominator,
                          "dispersión, diferencias", n, p, q, j)
    check(hits > 0 and diffs > 0, "dispersión sin parejas")
    return hits, diffs


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    parity_lift(args.self_test)
    systems, edges = anchor_test()
    arc_count = arcs()
    hits, diffs = dispersion()
    cases = [profile(n, residues) for n in (11, 71, 350)
             for residues in product(range(1, 4), range(1, 6), range(1, 8), range(1, 12))]
    check(max(cases) > 0, "controles sin residual firmado")
    print(f"CONTROL_OK sistemas={systems} aristas={edges} perfiles={len(cases)} "
          f"presupuestos={3*len(cases)} max_residuo_firmado={max(cases)} "
          f"arcos={arc_count} aciertos={hits} diferencias={diffs}")


if __name__ == "__main__":
    main()
