"""B-183. Controles finitos con enteros y racionales, sin aproximar exponenciales."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod


def check(condition, *message):
    if not condition:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def phase(fake):
    # cos(pi*k/2) es exacto. En ambos promedios se anula la parte imaginaria.
    cosine = (1, 0, -1, 0)
    sine = (0, 1, 0, -1)
    means = []
    for sign in (1, -1):
        args = [(i + sign * j) % 4 for i, j in product(range(3), repeat=2)]
        check(sum(sine[k] for k in args) == 0, "parte imaginaria")
        means.append(F(sum(cosine[k] for k in args), 9))
    a, b = means
    check(a == -b == F(-1, 9), "signos de la fase")
    check((a if fake else abs(a)) == b, "H=3 t=1/4", f"media={a}", f"núcleo={b}")


def exponents(count):
    u, v, h, sigma = F(37, 100), F(79, 200), F(199, 200), F(1, 300)
    target = 1 - 3 * sigma
    powers = (1 - 4 * sigma, 1 + 4 * v - 2 * h, 2 * v, 5 * v / 2)
    check(powers == (F(74, 75), F(59, 100), F(79, 100), F(79, 80)), "potencias")
    check(target - max(powers) == F(1, 400) and 3 * u > 1, "holgura")
    check(2 * v < h < 1 and 2 * sigma < u and F(65, 24) * u > 1, "cortes")
    for a, b, limit in ((370, 395, 66), (370, 396, 68), (371, 396, 66),
                        (370, 495, 300)):
        t = F(b - a, a)
        check(0 < t < 1 and t - t**2 / 2 + t**3 / 3 < F(limit, 1000), a, b)
        count["masas"] += 1
    lower_s = F(5, 74) - F(5, 74)**2 / 2
    for c in (F(0), F(1, 49), F(1), F(10**6)):
        limit = max(3, (6 * c) // lower_s**2 + 1)
        check((lower_s**2 / 2 - 3 * c / limit) / (1 + F(limit, 2)) > 0,
              "positividad para C fijo", c, limit)
    ve, vf = F(99, 250), F(99, 200)
    check(5 * ve / 2 == target < h and 2 * vf == target, "extremos")
    check(4 * vf - 1 + F(4, 400) == target, "pendientes")
    check(4 * F(6, 25) + F(4, 400) < target, "repeticiones del momento")
    check(5 * F(49, 100) - 1 - 4 * sigma > target, "colisiones formales")


def cyclic_product(left, right, modulus):
    out = Counter()
    for x, u in left.items():
        for y, v in right.items():
            out[(x + y) % modulus] += u * v
    return out


def fejer(count):
    # Identidad en Z[X]/(X^M-1). Los dos métodos coinciden coeficiente a coeficiente.
    cases = (((3, 4, 5, 6), (1, 1, -1, -1), 8),
             ((5, 6, 7, 8, 9, 10), (2, 2, -2, -2), 13),
             ((3, 5, 7, 11, 13), (1, -2, 3, -1), 19),
             ((3, 5, 7, 11, 13), (-1, 2, 1, 3), 9),
             ((3, 5, 7, 11, 13), (0, -2, 1, 0), 11))
    for xs, modes, h in cases:
        m = lcm(*xs)
        rows = [[a * (m // i) for i in xs if 2 * abs(a) <= i] for a in modes]
        sums = Counter(sum(v) % m for v in product(*rows))
        left, right = Counter(), Counter()
        for k in range(1 - h, h):
            value = Counter({0: 1})
            for row in rows:
                value = cyclic_product(value, Counter(k * a % m for a in row), m)
            for x, multiplicity in value.items():
                left[x] += (h - abs(k)) * multiplicity
        for i, j in product(range(h), repeat=2):
            for x, multiplicity in sums.items():
                right[((i - j) * x) % m] += multiplicity
        check(left == right and sum(left.values()) == h**2 * prod(map(len, rows)),
              "convolución de Fejér", xs, modes)
        count["productos"] += 1


def reciprocal_cells(count):
    for y in (3, 5, 8, 11, 15, 19):
        xs = tuple(range(y, 2 * y + 1))
        ps = tuple(i for i in xs if prime(i))
        m = lcm(*xs)
        h = isqrt(y**5) + 1

        def energy(a, b):
            sums = Counter(m // i + m // j for i, j in product(a, b))
            return sum(c * d for x, c in sums.items() for z, d in sums.items()
                       if (x - z)**2 * y**5 <= m**2)

        full, mixed, restricted = energy(xs, xs), energy(ps, xs), energy(ps, ps)
        check(2 * len(xs)**2 - len(xs) < full, "fuera de la diagonal", y)
        check(restricted <= mixed <= full, "energía mixta", y)
        for a in (-y, -(y // 2), -1, 1, y // 2, y):
            valid = [i for i in xs if 2 * abs(a) <= i]
            vals = Counter(m // i + m // j for i, j in product(valid, repeat=2))
            cells, circle = Counter(), Counter()
            for x, mult in vals.items():
                j = h * a * x // m
                cells[j] += mult
                circle[j % h] += mult
            real = sum(c**2 for c in cells.values())
            check(real <= full and sum(c**2 for c in circle.values()) <= 3 * real,
                  "plegado", y, a)
            for x, z in product(vals, repeat=2):
                j, k = h * a * x // m, h * a * z // m
                r, delta = (j - k) % h, (a * (x - z)) % m
                check(h * min(delta, m - delta) >= m * (min(r, h - r) - 1),
                      "desplazamiento circular", y, a)
                if j == k:
                    check((x - z)**2 * y**5 <= m**2, "pérdida al quitar el modo", a)
            count["plegados"] += 1


def curvature(count):
    # Pruebo cada paso interior de los intervalos buenos con eta^2=k/y^3.
    for y in (17, 23, 31, 64, 121, 251):
        end = isqrt(y**5) // 4
        for k in sorted({y**2 + 1, (end + y**2) // 2, end}):
            check(y**2 < k <= end, "extremo de frecuencia", y, k)

            def branch(d):
                whole, rem = divmod(-k, d)
                safe = min(rem, d - rem)**2 * y**3 >= k * d**2
                return whole if safe else None

            skipped = 0
            for i in range(y, 2 * y):
                check(i**3 <= 8 * y**3 and y**3 <= i**3, "segunda derivada")
                left, right = branch(i**2), branch((i + 1)**2)
                if left is None or left != right:
                    skipped += 1
                    continue
                check(branch(i * (i + 1)) == left, "incremento entre polos", y, k, i)
                count["pasos"] += 1
            check(skipped**2 * k * y <= 24**2 * (y**2 + k)**2, "zonas excluidas")
            count["excluidos"] += skipped
    check(count["pasos"] > 0 and count["excluidos"] > 0, "dos tipos de pasos")


def cost(d):
    return comb(max(d - 1, 0), 2)


def quartic(count):
    for d in range(3, 55):
        for limit in (F(3), F(7, 2), F(9), F(100)):
            w = min(F(1), limit / d)
            check(3 * w * comb(d, 3) == min(limit, d) * cost(d), "ternas", d)
            check(12 * w**2 * comb(d, 4) <= limit**2 * cost(d), "cuaternas", d)
            check((d - 3) * w**2 <= limit, "extensiones", d)
            for k in range(d + 1):
                check(w * comb(k, 3) - w**2 * comb(k, 4) <= cost(k), "grado", k, w)
                count["pesos"] += 1
    check(comb(4, 3) > cost(4), "resta imprescindible")


def translations(count):
    n, h = 2**17, 10657
    ps = tuple(p for p in range(2, 128)
               if p**100 > n**37 and p**200 <= n**79 and prime(p))
    check(ps == (79, 83, 89, 97, 101, 103), "banda del ensayo", ps)
    check(max(ps)**2 < h < n // 2 and min(ps)**3 > n, "ventana del ensayo")
    # 3 < sqrt(log n) < 4 pues (8/3)^16 > n > 3^9 y 8/3 < e < 3.
    check(F(8, 3)**16 > n > 3**9, "separación por coordenadas")
    ms = [max(a for a in range(p) if a**300 * n <= p**300) for p in ps]
    theta = [F(a, p) for a, p in zip(ms, ps)]
    ids = tuple(range(len(ps)))
    all_labels = (1 << len(ps)) - 1
    subsets = {mask: [i for i in ids if mask & (1 << i)] for mask in range(all_labels + 1)}
    mass = {mask: sum((F(1, ps[i]) for i in labels), F())
            for mask, labels in subsets.items()}
    fits = {mask: (value * 500 / 33)**300 * n <= 1 for mask, value in mass.items()}

    def sites(b, mask):
        result = {}
        for j in subsets[mask]:
            p = ps[j]
            for y in range(b[j] % p or p, n + 1, p):
                result[y] = result.get(y, 0) | (1 << j)
        return {y: s for y, s in result.items() if s.bit_count() >= 3}

    edge = n - 2 * h
    profiles = [([1] * 6, [1] * 6, 9),
                ([53] * 4 + [53 + ps[0] * ps[1]] * 2, [1, 2, 3, 5, 7, 11], 11),
                ([edge] * 6, [1] * 6, 0),
                ([edge + 1] * 6, [3, 7, 9, 13, 17, 19], 6)]
    for b, slopes, gap in profiles:
        rotations = [b[i] - gap * i * slopes[i] for i in ids]
        inverses = [pow(slopes[i], -1, ps[i]) for i in ids]
        initial = sites(b, all_labels)
        inside = {y: s for y, s in initial.items() if y <= edge}
        count["interiores"] += len(inside)
        count["salidas"] += len(initial) - len(inside)
        selected, samples = Counter(), {}
        for j in range(2 * h - 1):
            z = [(b[i] + j - rotations[i]) * inverses[i] % ps[i] for i in ids]
            offered = sum(1 << i for i in ids if z[i] < ms[i])
            kept = 0
            if fits[offered]:
                for i in subsets[offered]:
                    if not any(k < i and abs(z[k] - z[i]) < 4 for k in subsets[offered]):
                        kept |= 1 << i
                count["conflictos"] += kept != offered
            else:
                count["descartes"] += 1
            check(fits[kept] and not kept & ~offered, "masa o inclusión")
            check(all(abs(z[i] - z[k]) >= 4 for i, k in combinations(subsets[kept], 2)),
                  "separación final")
            check(all((rotations[i] + slopes[i] * z[i] - b[i] - j) % ps[i] == 0
                      for i in subsets[kept]), "rotación afín")
            selected[offered, kept] += h - abs(j - h + 1)
            samples.setdefault((offered, kept), j)
            count["traslaciones"] += 1
        check(sum(selected.values()) == h**2, "masa de la ley triangular")
        for (offered, kept), j in samples.items():
            final = sites([x + j for x in b], kept)
            lower = F()
            for y, orig in inside.items():
                d = orig.bit_count()
                k = (orig & kept).bit_count()
                before = (orig & offered).bit_count()
                w = min(F(1), F(7, 2 * d))
                lower += w * comb(k, 3) - w**2 * comb(before, 4)
                check((final.get(y + j, 0) == orig & kept) if k >= 3 else y + j not in final,
                      "grado en el traslado", y, j)
                count["cuaternas"] += comb(k, 4)
            check(lower <= sum(cost(v.bit_count()) for v in final.values()), "pago tras borrar")
        # (C) para G_p y G_p F_q, donde G_p incluye los dos tipos de borrado.
        bound = (1 + F(3 * max(ps)**2, h)) * max(t * (1 - t) for t in theta)
        for i in ids:
            for k in (None, *ids):
                if i == k:
                    continue
                on = [(o, num) for (o, keep), num in selected.items()
                      if (o & ~keep) >> i & 1 and (k is None or o >> k & 1)]
                mean = F(sum(num for _, num in on), h**2)
                second = sum((F(sum(num for o, num in on if o >> r & 1), h**2)
                              - mean * theta[r])**2 for r in ids)
                check(second <= bound * mean, "criba tras borrados", i, k)
                count["cribas"] += 1
    for name in ("conflictos", "descartes", "interiores", "salidas", "cuaternas"):
        check(count[name] > 0, "ensayo sin caso de frontera", name)


def shift(t, d, p):
    return (t + d) % p or (d % p)


def affine(count):
    ps = (3, 5, 7, 11)
    for p in (*ps, 31, 97):
        for d in range(p):
            check(sorted(shift(t, d, p) for t in range(1, p)) == list(range(1, p)),
                  "permutación de unidades", p, d)
            count["permutaciones"] += 1
        for m in range(1, (p + 1) // 2):
            # m por la mayorante de (D) mediante convolución cíclica.
            values = Counter((x + j) % p for x in range(1 - m, m) for j in range(m))
            check(sum(values.values()) == m * (2 * m - 1), "modo constante")
            check(all(m * (z < m) <= values[z] <= m for z in range(p)), "mayorante")
            count["mayorantes"] += 1
    for p, q in combinations(ps, 2):
        for a, b in product(range(1, p), range(1, q)):
            check(gcd(a*q - b*p, p*q) == 1, "denominadores distintos", p, q)
    # Repetir denominador da una resonancia, excluida al estimar las parejas reales.
    for p in ps:
        resonant = [(a, b) for a, b in product(range(1, p), repeat=2)
                    if (a + b) % p == 0]
        check(len(resonant) == p - 1, "cancelación con el mismo primo", p)

    # En (F), J nuevo puede tener de cero a cuatro índices.
    for size in range(5):
        for new in combinations(ps, size):
            modulus = prod(new)
            units = {m for m in range(modulus) if gcd(m, modulus) == 1}
            for offset in (0, 1, -3):
                options = [[(-1)**i * pow(shift(t, offset, p), -1, p) * (modulus // p)
                            for t in range(1, p)] for i, p in enumerate(new)]
                image = Counter(sum(xs) % modulus for xs in product(*options))
                check(set(image) == units and all(v == 1 for v in image.values()),
                      "resto chino sobre unidades", new, offset)
                restricted = [row[:-1] for row in options]
                small = Counter(sum(xs) % modulus for xs in product(*restricted))
                check(small <= image, "revelación parcial", new, offset)
            for h in (1, 3, 14, 53):
                # La suma en las unidades factoriza. En p vale -1 o p-1.
                for phase_quarters in range(4):
                    numerator = 0
                    for k in range(1 - h, h):
                        ramanujan = prod((p - 1 if k % p == 0 else -1) for p in new)
                        numerator += ((h - abs(k)) * ramanujan
                                      * (1, 0, -1, 0)[k * phase_quarters % 4])
                    diagonal = sum((h - abs(k)) for k in range(1 - h, h)
                                   if k % modulus == 0)
                    check(0 <= numerator <= modulus * diagonal <= modulus * h + h**2,
                          "promedio de pendientes", new, h, phase_quarters)
                    count["promedios"] += 1
    global_shifts = [g for g in range(prod(ps))
                     if all((t + g) % p == 1 for p, t in zip(ps, (2, 2, 5, 3)))]
    check(len(global_shifts) == 1 and global_shifts[0] > 0, "una perturbación global")
    p, q, r, s, h = 29, 31, 23, 43, 1850
    check(h > max(p, q, r, s)**2 and 4*h*(p+q)//(p*q) == 4*h*(r+s)//(r*s),
          "colisión sin índices repetidos")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    phase(args.self_test)
    count = Counter()
    for test in (exponents, fejer, reciprocal_cells, curvature, quartic, translations, affine):
        test(count)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in count.items()))


if __name__ == "__main__":
    main()
