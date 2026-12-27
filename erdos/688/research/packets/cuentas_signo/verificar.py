"""B-296. Identidades finitas y controles de fallo con aritmética exacta."""

import argparse
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def slopes(q):
    h = isqrt(q)
    pairs = [(d, e) for d in range(1, h + 1) for e in range(1, h + 1)
             if gcd(d, e) == 1]
    check(len({d * pow(e, -1, q) % q for d, e in pairs}) == len(pairs),
          "cocientes", q)
    return pairs


def fourier(mutate):
    # La DFT sobre el cuerpo auxiliar solo compara identidades algebraicas.
    # Para los signos y los autovalores se trabaja aparte, sobre los racionales.
    n, q = 72, 19
    A, B = (5, 7), (11, 13)
    root, mod = 23, 6846841
    order = prod((n, q, *A, *B))
    check(prime(mod) and pow(root, order, mod) == 1, "cuerpo", mod)
    for p in (2, 3, q, *A, *B):
        check(pow(root, order // p, mod) != 1, "orden", p)

    def inv(t):
        return pow(t, -1, mod)

    def wave(m, t):
        return pow(root, (order // m) * (t % m), mod)

    field = range(q)
    rows = range(1, n + 1)
    Q = [wave(q, i) for i in field]

    def dft(f):
        return [inv(q) * sum(f[x] * Q[-x*j % q] for x in field) % mod
                for j in field]

    a = {5: 1, 7: 4, 11: 2, 13: 9}
    # Ventana de soporte finito. En el modelo pequeño se incluyen TODOS los k.
    weight = {x: sum(3 <= x - y <= n - 2 for y in range(-2, 3)) for x in rows}
    seq, coeff = {}, {}
    entries = (-2, -1, 0, 1, 2)
    for p in A:
        for i in entries:
            y = [q*inv(n)*sum(weight[x]*wave(n, i*x) *
                               (int(x % p == a[p]) - inv(p))
                               for x in rows if x % q == t) % mod for t in field]
            seq[p, i] = y
            spec = dft(y)
            for l in field:
                val = sum(wave(p, -k*a[p])*weight[x]*wave(n, i*x) *
                          wave(p, k*x)*Q[-l*x % q]
                          for k in range(1, p) for x in rows)
                check(spec[l] == inv(n*p)*val % mod, "expansión", p, i, l)
            coeff[p, i] = spec

    count = mixed = rotated = 0
    for z in (0, 3, q-1):
        for mask in (set(field), {1, 2, 5, q-1, q-2, q-5}):
            def phase(r, h):
                m = h*pow(r, -1, q) % q
                return (h*a[r]*pow(q, -1, r)*q + m*z*r) % (q*r)

            mass = [F(0)]*4
            for r in B:
                L = (r - 3) // 2
                for m in mask:
                    h = (m*r + q//2) % q - q//2
                    if 0 < abs(h) < L:
                        sector = 4*phase(r, h)//(r*q)
                        mass[sector] += F(L-abs(h), r*L*L)
            keep = max(range(4), key=mass.__getitem__)
            check(4*mass[keep] >= sum(mass) > 0, "peso del sector", z)
            b, G, conj = {}, {}, {}
            for r in B:
                L = (r - 3) // 2
                for m in field:
                    h = (m*r + q//2) % q - q//2
                    val = 0
                    if 0 < abs(h) < L and m in mask and 4*phase(r, h)//(r*q) == keep:
                        val = (L-abs(h))*inv(r*L*L) * (
                            wave(r, h*a[r]*pow(q, -1, r))*Q[m*z % q])
                    b[r, m] = val % mod

                # Cálculo por diferencias de índices. Incluye la forma conjugada.
                for sign, dest in ((1, G), (-1, conj)):
                    raw = []
                    for t in field:
                        w = 0
                        for i1, i2 in product(range(L), repeat=2):
                            h = i1-i2
                            m = h*pow(r, -1, q) % q
                            if h and m in mask and 4*phase(r, h)//(r*q) == keep:
                                w += wave(q*r, sign*(phase(r, h)+r*m*t))
                        raw.append(w*inv(r*L*L) % mod)
                    dest[r] = raw
                check(dft(G[r]) == [b[r, m] for m in field], "triángulo", r, z)
            check(sum(G[r][0] for r in B) % mod != 0, "normalización", z)
            for d, e in slopes(q):
                for i in entries:
                    mat, opposite = {}, {}
                    for p, r in product(A, B):
                        direct = dft([seq[p, i][(z+d*t) % q]*G[r][e*t % q] % mod
                                      for t in field])
                        dual = dft([seq[p, -i][(z+d*t) % q]*conj[r][e*t % q] % mod
                                    for t in field])
                        for j in field:
                            opposite[p, r, j] = dual[-j % q]
                            # La mutación invierte el signo de la traslación de A.
                            arg = -z if mutate else z
                            total = sum(coeff[p, i][l] * Q[l*arg % q] *
                                        b[r, (j-d*l)*pow(e, -1, q) % q]
                                        for l in field) % mod
                            check(total == direct[j], "orientación", z, d, e, i,
                                  p, r, j, total, direct[j])
                            mat[p, r, j] = total
                            count += 1
                            rotated += int(d != e and z != 0 and total != 0)
                    if i != 0:
                        continue
                    for j in field:
                        def norm(vals):
                            return sum(mat[p, r, j] for p, r in vals) * sum(
                                opposite[p, r, j] for p, r in vals) % mod

                        labels = list(product(A, B))
                        total = norm(labels)
                        first = sum(norm([(p, r) for r in B]) for p in A)
                        second = sum(norm([(p, r) for p in A]) for r in B)
                        diag = sum(norm([pair]) for pair in labels)
                        literal = sum(mat[p, r, j]*opposite[u, v, j]
                                      for p, r in labels for u, v in labels
                                      if p != u and r != v)
                        check((total-first-second+diag-literal) % mod == 0,
                              "cuatro etiquetas", j)
                        mixed += 1
    check(rotated > 0, "orientaciones vacías")
    return count, mixed, rotated


def divisors():
    cnt = pos = neg = several = excluded = 0
    for q in (19, 23, 29, 31):
        for j in range(q):
            bound = 4
            choices = [((i*j + q//2) % q-q//2, i) for i in range(1, bound+1)]
            J, c = min(choices, key=lambda pair: abs(pair[0]))
            check(abs(J)*bound <= q and (c*j-J) % q == 0, "aproximación", q, j)
            for d, e in slopes(q):
                for p, r in product((5, 7), (11, 13)):
                    if d >= p or e >= r:
                        excluded += 1
                        continue
                    for h in (-2, -1, 1, 2):
                        for l in (-3, -2, -1, 1, 2, 3):
                            N = c*d*h*r + c*e*l*p - J*p*r
                            test = (d*h*pow(p, -1, q)+e*l*pow(r, -1, q)-j) % q
                            check(gcd(N, p*r) == 1 and (N % q == 0) == (test == 0),
                                  "numerador", p, r, q, N)
                            if test:
                                continue
                            factors = [v for v in (19, 23, 29, 31) if N % v == 0]
                            if abs(N) < 19**2:
                                check(factors == [q], "unicidad", N, factors)
                            several += len(factors) > 1
                            pos += N > 0
                            neg += N < 0
                            cnt += 1
    check(min(pos, neg, several) > 0, "bordes del divisor", pos, neg, several)
    return cnt, pos, neg, several, excluded


def mixing():
    cnt = 0
    for q in (5, 7, 11, 17, 19, 23, 47, 53):
        pairs = slopes(q)
        g = [(x*x + 2*x + 1) % 13 - 6 for x in range(q)]
        a = [(x**3 + 5*x) % 17 - 8 for x in range(q)]
        for z in range(q):
            seen = set()
            energy = 0
            for d, e in pairs:
                for t in range(1, q):
                    i, j = (z + d*t) % q, e*t % q
                    check((i, j) not in seen and i != z and j != 0, "pendiente", z)
                    seen.add((i, j))
                    energy += (a[i]*g[j])**2
            check(energy <= (sum(x*x for x in a)-a[z]**2)*sum(x*x for x in g[1:]),
                  "energía", z, q)
            cnt += len(seen)
    return cnt


def inertia(mat):
    # Número de autovalores positivos por congruencia exacta de matrices reales.
    a = [list(map(F, row)) for row in mat]
    pos = 0
    while a:
        n = len(a)
        i = next((i for i in range(n) if a[i][i]), None)
        if i is None:
            pair = next(((i, j) for i in range(n) for j in range(i)
                         if a[i][j]), None)
            if pair is None:
                break
            i, j = pair
            a[i] = [x+y for x, y in zip(a[i], a[j])]
            for row in a:
                row[i] += row[j]
        pivot = a[i][i]
        pos += pivot > 0
        rest = [t for t in range(n) if t != i]
        a = [[a[u][v]-a[u][i]*a[i][v]/pivot for v in rest] for u in rest]
    return pos


def spectral():
    # Las cuatro ondas de un ciclo de cuatro sitios, en coordenadas reales.
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    cnt = single = zero = 0
    for k in range(1, 5):
        d = 2*k
        for deg in product(range(3), repeat=4):
            support = sum(v > 0 for v in deg)
            mat = []
            for u in range(d):
                row = []
                for v in range(d):
                    # Entrada compleja multiplicada por i^(columna-fila).
                    val = sum(deg[x]*roots[((u % k-v % k)*x+v//k-u//k) % 4][0]
                              for x in range(4))
                    row.append(F(val, 4))
                mat.append(row)
            rank = inertia(mat)
            check(rank == 2*min(k, support), "rango de sitios", deg, k, rank)
            zero += rank == 0
            single += support == 1 and sum(deg) > 1
            for delta in (F(0), F(1, 5), F(-1, 2)):
                eta = F(1, 4)
                shifted = [[mat[i][j] + delta*(i+j == 0)-eta*(i == j)
                            for j in range(d)] for i in range(d)]
                above = inertia(shifted)
                err = delta*delta
                check((above-rank)*eta**2 <= err, "cota de rango", deg, k)
                excess = max(F(support, 4)-eta-F(above, d), F(0))
                check(d*excess**2 <= err, "cota de sitios", deg, k)
                cnt += 1
    return cnt, single, zero


def planting():
    q, n, z = 29, 168, 17
    labels = (7, 11, 13, 17)
    cases = 0
    for x in range(1, n+1):
        p_hit = {}
        for p in labels:
            ways = sum((x-z-q*i) % p == 0 for i in range(1, 4))
            p_hit[p] = F(ways, 3)
        left = (1-p_hit[7])*(1-p_hit[11])
        right = (1-p_hit[13])*(1-p_hit[17])
        counts = [0, 0]
        for assignment in product(range(1, 4), repeat=4):
            hits = [(x-z-q*i) % p == 0 for p, i in zip(labels, assignment)]
            if any(hits):
                counts[0 if any(hits[:2]) else 1] += 1
            cases += 1
        check(counts[0] == 81*(1-left) and counts[1] == 81*left*(1-right),
              "sitios ocupados", x)
    return cases


def adaptive():
    # Pares de etiqueta y frecuencia intercalados en un solo orden previo.
    labels = [(j % 3, (5*j+1) % 7) for j in range(12)]
    size = 16
    weights = [max(0, 5-abs(m-3))*(r+1) for r, m in labels]
    sector = [(r*3+2*m) % 4 for r, m in labels]
    vectors = [(w*(m-r), w*(r*r-m), w) for (r, m), w in zip(labels, weights)]

    def vector(bits, s):
        return tuple(sum(vectors[i][j] for i in range(len(labels))
                         if (bits >> i) & 1 and sector[i] == s) for j in range(3))

    blocks = {}
    for h in range(size.bit_length()):
        width = 2**h
        for offset in range(0, size, width):
            b = ((1 << width)-1) << offset
            for s in range(4):
                blocks[b, s] = vector(b, s)
    cnt = changes = 0
    for bits in range(1, 1 << len(labels)):
        vals = [vector(bits, s) for s in range(4)]
        best = max(range(4), key=lambda s: vals[s][2])
        check(4*vals[best][2] >= sum(v[2] for v in vals), "sector", bits)
        intervals = (bits & ~(bits << 1)).bit_count()
        covered, parts = 0, []
        for h in reversed(range(size.bit_length())):
            width = 2**h
            added = 0
            for i in range(0, size, width):
                b = ((1 << width)-1) << i
                if b & bits == b and not b & covered:
                    covered |= b
                    parts.append(blocks[b, best])
                    added += 1
            check(added <= 2*intervals, "intervalos", bits, h)
        out = tuple(sum(v[j] for v in parts) for j in range(3))
        check(covered == bits and out == vals[best], "unión", bits)
        check(sum(x*x for x in out) <= len(parts)*sum(
            x*x for v in parts for x in v), "máximo por bloques", bits)
        cnt += 1
        changes += best != 0
    return cnt, changes


def powers():
    u, v, a, b = 368, 369, 633, 634
    k = 1000-b
    h, cut, lift = 650, 750, 110
    margins = (
        2*b-1000+364-a, b-u-363, -363-2*k+1090, 2*(b+v)-2010,
        b-363-k, b-2*363, 2*v-cut, 1000-128*(800-cut),
        b+2*(h-a-u), b+h-a-2*u, v-2*k, v+b-3*u,
        b//2+lift+2*v-2*a, b//2+lift+2*v+b-h-2*a,
        b-lift+2*v-2*a, 20+v-a, 2*15*(v-k-20)+364,
        2*(v-k)+v-2*k, 2*(v-k)-u,
        b-363-140-360+60, b+140+lift+v-2*a,
        360+lift+2*v+b-h-2*a, b+2*(h-a-u)+60,
        b-363-140-360+2*60-85, -k-85+2*60+320,
        b-363-140-360+2*60+90, -k-85+2*60+90+230,
        -k+2*60+90, b-363-140-360-85+2*60+90,
    )
    for i, exponent in enumerate(margins):
        check(exponent < 0, "potencia", i, exponent)
    check(F(1, 66)*(1-17*(F(3, 1000)+F(2, 64))) > F(6, 1000),
          "ocupación plantada")
    # Coeficiente de (19a), con s_A acotada por 3/1000.
    cost = F(5*6*5*128*3, 1000)
    check(cost == F(288, 5) and cost < 60 and 8**2 > 60,
          "coste de la escala fija", cost)
    for i in range(1, 100):
        eps = F(i, 100)
        root_kappa = eps**3 / 240
        check(60*root_kappa/eps**2 <= eps/4 and root_kappa**2 <= F(1, 16),
              "margen de (26)", eps)
    return margins


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    result = fourier(args.self_test)
    print("CONTROL_OK", result, divisors(), mixing(), spectral(), planting(), adaptive(), powers())


if __name__ == "__main__":
    main()
