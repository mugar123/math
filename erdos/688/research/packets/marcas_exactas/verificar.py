"""B-161. Contrastes enteros de residuos, mediana, muestras y menús."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def primes(n):
    return [p for p in range(2, n + 1) if all(p % j for j in range(2, p))]


A, B, C = (5, 7), (11, 13), (17, 19)
ALL = A + B + C
N = 307


def row(b, p):
    return set(range((b - 1) % p + 1, N + 1, p))


def rows(cls):
    return {p: row(b, p) for p, b in cls.items()}


def degree(labels, table):
    return Counter(x for p in labels for x in table[p])


def trimmed(table, alter=False, third=C):
    da, db, dc = (degree(labels, table) for labels in (A, B, third))
    ab = {x: da[x] * db[x] for x in da.keys() & db.keys()}
    half = remaining = F(sum(ab.values()), 2)
    keep = {}
    for x in sorted(ab, key=lambda x: (dc[x], x)):
        take = min(remaining, ab[x])
        keep[x] = take / F(ab[x])
        remaining -= take
    check(sum(ab[x] * keep[x] for x in ab) == half, "mediana")
    check(all(dc[x] <= dc[y] for x in ab if keep[x] for y in ab if keep[y] < 1),
          "orden de la mediana")
    value = sum(ab[x] * dc[x] * keep[x] for x in ab)
    direct = sum(1 if alter else keep[x] for p, q, r in product(A, B, third)
                 for x in table[p] & table[q] & table[r])
    check(value == direct, "diagonal sin recorte", direct, "recortada", value)
    return value, sum(ab.values()), sum(0 < y < 1 for y in keep.values())


def slopes():
    total = 0
    for r in (7, 11, 17, 23, 31):
        for P, Q in ((13, 17), (41, 47), (67, 61)):
            products = Counter()
            groups = {}
            for p, q in product(primes(P), primes(Q)):
                if p == q or r in (p, q):
                    continue
                z = p * pow(q, -1, r) % r
                groups.setdefault(z, []).append((p, q))
                products[p * q % r] += 1
            # Los factores no están restringidos a familias disjuntas en esta prueba.
            check(max(products.values()) <= 2 * (1 + P * Q // r), "productos")
            same = Counter()
            for z, pairs in groups.items():
                same[(z - pow(z, -1, r)) % r] += 1
                pairs.sort(key=lambda t: F(*t))
                area = 0
                for (p, q), (a, b) in zip(pairs, pairs[1:]):
                    det = a * q - b * p
                    check(det > 0 and not det % r, "determinante", p, q, a, b, r)
                    area += det
                check((len(pairs) - 1) * r <= area <= 2 * P * Q, "triángulos")
                total += len(pairs)
            check(max(same.values()) <= 2, "más de dos cocientes")
    return total


def fejer_checks():
    # Coeficientes del polinomio en e(1/r), antes de dividir por h².
    count = 0
    for r in (7, 11, 17, 19, 37, 53):
        h = (r + 9) // 10
        vec = []
        for t in range(r):
            pol = [0] * r
            for i, j in product(range(h), repeat=2):
                pol[(i - j) * t % r] += 1
            vec.append(pol)
        check(vec[0] == [h * h] + [0] * (r - 1), "valor central")
        coeff = [sum(col) for col in zip(*vec)]
        check(len(set(coeff[1:])) == 1 and coeff[0] - coeff[1] == r * h, "masa Fejér")
        for a in range(1, r):
            inv = pow(a, -1, r)
            for t in range(r):
                check(vec[a * t % r] == [vec[t][j * inv % r] for j in range(r)], "multiplicador")
                count += 1
        for size in range(1, r // 2 + 1):
            tri = Counter((i - j) % r for i, j in product(range(2 * size), repeat=2))
            check(min(tri[k] for k in range(size)) >= size and tri[0] == 2 * size,
                  "triángulo cíclico")
    return count


def projection_cases():
    maps = zeros = fractional = 0
    for shift, pattern in product((0, 1, 107, 306), range(7)):
        cls = {p: shift + pattern * (j + 1) ** 2 for j, p in enumerate(ALL)}
        table = rows(cls)
        _, m, splits = trimmed(table)
        fractional += splits
        for r in C:
            hists = [[0] * r for _ in range(r)]
            projected = [[0] * r for _ in range(r)]
            for p, q in product(A, B):
                xs = sorted(table[p] & table[q])
                check(xs == list(range(xs[0], N + 1, p * q)) and len(xs) < r, "progresión")
                d = q * q - p * p
                a = p * p * q * q
                delta = (pow(p * p, -1, r) - pow(q * q, -1, r)) % r
                check(delta * a % r == d % r and delta, "factor de la fase")
                z = p * pow(q, -1, r) % r
                for b in range(r):
                    ts = [((b - x) * delta) % r for x in xs]
                    step = (z - pow(z, -1, r)) % r
                    check(len(set(ts)) == len(ts) and
                          ts == [(ts[0] + k * step) % r for k in range(len(ts))], "paso")
                    for x, t in zip(xs, ts):
                        hists[b][t] += 1
                        num = x * d + t * a
                        check((num - b * d) % r == 0, "signo de la proyección")
                        for lead, lin, const in ((1, 0, -1), (7, -11, 4), (r, 1, -3)):
                            raw = lead * num * num + lin * num * d + const * d * d
                            check(raw % r == ((lead * b + lin) * b + const) * d * d % r,
                                  "evaluación de polinomio")
                            if raw == 0:
                                check(lead * t % d == 0, "denominador de raíz")
                        if t:
                            # F(X)=d X-num da una evaluación entera nula.
                            check((d * b - num) % r == 0 and d % F(num, d).denominator == 0,
                                  "raíz racional exacta")
                            zeros += 1
                        maps += 1
                for t in range(r):
                    for x in xs:
                        projected[t][(x + t * a * pow(d, -1, r)) % r] += 1
            check(projected == [list(v) for v in zip(*hists)], "transposición")
            for hist in hists + projected:
                check(sum(hist) == m, "masa de proyección")
                corr = [sum(hist[i] * hist[(i - j) % r] for i in range(r)) for j in range(r)]
                check(sum((r * y - m) ** 2 for y in hist) == r * (r * corr[0] - sum(corr)),
                      "Parseval entero")
    return maps, zeros, fractional


def moment_and_menus():
    cases = chosen = 0
    table = rows({p: 3 * j * j - 1 for j, p in enumerate(ALL)})
    pairs = list(product(A, B))
    weights = [F(1, p * q) for p, q in pairs]
    weights.append(1 - sum(weights))
    check(min(weights) > 0, "masa ficticia")
    m = sum(len(table[p] & table[q]) for p, q in pairs)
    for r in C:
        for t in (0, 1, -1, 3):
            vals = []
            for b in range(r):
                raw = []
                for p, q in pairs:
                    delta = (pow(p * p, -1, r) - pow(q * q, -1, r)) % r
                    raw.append(sum((b - x) * delta % r == t % r for x in table[p] & table[q]))
                check(max(raw) <= 1, "entrada no binaria")
                obs = [F(p * q * r, N) * y for (p, q), y in zip(pairs, raw)] + [F(0)]
                mean = sum(v * w for v, w in zip(obs, weights))
                check(mean == F(r * sum(raw), N), "normalización de la muestra")
                var = sum(w * (v - mean) ** 2 for v, w in zip(obs, weights))
                check(var <= max(obs) * mean, "varianza de la muestra")
                two = sum(weights[i] * weights[j] * ((obs[i] + obs[j]) / 2 - mean) ** 2
                          for i, j in product(range(len(obs)), repeat=2))
                check(2 * two == var, "muestra independiente")
                vals.append(mean)
                cases += 1
            center = F(m, N)
            check(sum(vals) == r * center, "media sobre clases")
            for k in (1, 2, 3):
                menus = list(combinations(range(r), k))
                deviations = [abs(v - center) for v in vals]
                peak = sum(max(deviations[j] for j in menu) for menu in menus) / len(menus)
                check(peak ** 2 <= F(k, r) * sum(v * v for v in deviations), "menú adversario")
                chosen += len(menus)
    return cases, chosen


def dense_menus():
    cases = avoided = 0
    theta = F(1, 4)
    upper = (71, 73)
    for i, j in product(range(5), range(11)):
        table = rows({5: i, 11: j})
        da = degree((5, 11), table)
        s = sum(F(1, p) for p in (5, 11))
        g = [max(0, da[x] - 1) for x in range(1, N + 1)]
        w = F(sum(g), N)
        total = [0] * N
        mass = F(0)
        for r in upper:
            bad = [b for b in range(r) if r * len(row(b, r) & da.keys()) < theta * s * N]
            mass += F(len(bad), r)
            for x in range(1, N + 1):
                total[x - 1] += x % r in bad
            for k in (1, 2):
                missed = sum(set(bad).isdisjoint(menu) for menu in combinations(range(r), k))
                check(missed == comb(r - len(bad), k), "menús que evitan la lista")
                avoided += missed
            cases += int(bool(bad))
        e = F(sum(total), N)
        var = F(sum(v * v for v in total), N) - e * e
        vg = F(sum(v * v for v in g), N) - w * w
        cov = F(sum(v * z for v, z in zip(total, g)), N) - w * e
        check(cov ** 2 <= vg * var, "Cauchy centrado")
        check(abs(e - mass) <= F(max(upper), N) * mass, "redondeo")
        check(cov + w * e >= mass * ((1 - theta) * s - F(len(table) * max(upper), N)), "lista")
        check(vg <= s * s - w - w * w + F(len(table) ** 2, N), "exceso")
        check((1 - theta) ** 2 * (s * s - w - w * w) <= ((1 - theta) * s - w) ** 2,
              "constante de la lista")
    check(cases > 0, "falta lista no vacía")
    return cases, avoided


def transitions():
    count = multiples = 0
    for i, j in ((1, 1), (2, 4), (0, 0), (3, 10)):
        before = degree(A, rows({5: i, 7: j}))
        law = Counter(before[x] for x in range(1, N + 1))
        for b, c in product(range(17), range(19)):
            added = degree(C, rows({17: b, 19: c}))
            combined = Counter(before[x] + added[x] for x in range(1, N + 1))
            measure = Counter()
            for x, val in added.items():
                measure[before[x]] += val
            estimate = {k: law[k] + measure[k - 1] - measure[k] for k in range(5)}
            cost = sum(abs(combined[k] - estimate[k]) for k in range(5))
            factorial = sum(j * (j - 1) for j in added.values())
            check(cost <= 2 * factorial, "error al añadir una franja")
            check(sum(estimate.values()) == N, "masa de la aproximación")
            check(factorial <= 2 * (F(N, 17 * 19) + 1), "redondeo de pareja")
            multiples += int(factorial > 0)
            count += 1
    check(0 < multiples < count, "faltan fronteras de transición")
    return count, multiples


def margins():
    a, b, c, u = [F(i, 10000) for i in (3693, 3696, 3700, 3696)]
    d = a + b + c - 1
    k, eps = F(15, 100), F(4, 10000)
    check(d == F(1089, 10000) and c - 2 * d == F(1522, 10000), "exponentes")
    check(2 * eps < c - 2 * d - k and 3 * eps < u - 2 * d, "unión de muestras")
    check(1 - a - b == F(2611, 10000) and d / 2 < u, "umbral del pico")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    diag, mass, _ = trimmed(rows(dict.fromkeys(ALL, 1)), args.self_test)
    check(diag == 0 and mass == 19, "pico común")
    dense = rows(dict.fromkeys(A + B, 1))
    support = sorted(degree(A, dense).keys() & degree(B, dense).keys())
    more = [p for p in primes(500) if p > N][:len(support)]
    dense.update(rows(dict(zip(more, support))))
    check(trimmed(dense, third=more) == (F(19, 2), 19, 1), "mediana positiva")
    margins()
    ratios, kernels = slopes(), fejer_checks()
    maps, zeros, ties = projection_cases()
    moments, menus = moment_and_menus()
    bad, avoid = dense_menus()
    steps, multi = transitions()
    print(f"CONTROL_OK cocientes={ratios} núcleos={kernels} proyecciones={maps} "
          f"raíces={zeros} medianas_fraccionarias={ties} momentos={moments} "
          f"menús={menus} listas_no_vacías={bad} evitaciones={avoid} "
          f"transiciones={steps} múltiples={multi}")


if __name__ == "__main__":
    main()
