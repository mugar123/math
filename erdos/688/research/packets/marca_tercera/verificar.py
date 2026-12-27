"""B-157. Contrastes enteros de marcas, cajas, solapamientos y criba."""
from argparse import ArgumentParser
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, lcm


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def overlap_example(alter):
    # Tanto la raíz como los tres destinos son posiciones reales.
    p, q, r, k = 41, 47, 43, 3
    x = p * r
    n = k * x
    ell = pow(r, -1, p)
    ys = range(x, n + 1, x)
    check(x in range(x % q, n + 1, q), "clase de B")
    vals = [ell * ((y - x) // p) % p for y in ys]
    check(vals == [0, 1, 2] and 4 * k * len(vals) <= p, "arco corto", vals)
    counted = sum(z < k for z in vals)
    test = int(counted > 0) if alter else counted
    check(test == k, "sustitución por indicador", p, r, "x", x, "marca", test, "aciertos", k)


def envelope(r, j):
    i = j % r
    return r if not i else r // (2 * min(i, r - i)) + 1


def roots():
    checked = pairs = 0
    for r in (3, 5, 7, 11, 13, 17, 19, 23):
        seen = {}
        sums = 0
        for z in range(1, r):
            inv = pow(z, -1, r)
            for s, t in product(range(r), repeat=2):
                if s == t == 0:
                    continue
                a, b, d = (s + t) % r, s * z % r, t * inv % r
                check((d * z * z - a * z + b) % r == 0, "ecuación de frecuencias")
                key = a, b, d
                seen[key] = seen.get(key, 0) + 1
                sums += envelope(r, a) * envelope(r, b) * envelope(r, d)
                pairs += 1
        check(max(seen.values()) <= 2, "más de dos raíces", r)
        for a, b, d in product(range(r), repeat=3):
            if a == b == d == 0:
                continue
            count = sum((d * z * z - a * z + b) % r == 0 for z in range(1, r))
            check(count == seen.get((a, b, d), 0), "raíces no recuperadas", r, a, b, d)
            checked += 1
        check(sums <= 2 * sum(envelope(r, j) for j in range(r)) ** 3, "suma de cotas", r)
    return checked, pairs


def ceildiv(x, y):
    return -((-x) // y)


def row(n, b, p):
    return set(range(b, n + 1, p))


def shifts(n, x, p, i):
    return range(ceildiv(1 - x - i * p, p * p), (n - x - i * p) // (p * p) + 1)


def box_profiles():
    p, q, r, b = 5, 7, 11, 13
    z = p * pow(q, -1, r) % r
    iz = pow(z, -1, r)
    err = sum(envelope(r, s + t) * envelope(r, s * z) * envelope(r, t * iz)
              for s, t in product(range(r), repeat=2) if s or t)
    cases = boxes = terms = marks = negatives = reciprocals = 0
    for n, bp, bq, br in product((114, 173), range(1, p + 1), range(1, q + 1), range(1, r + 1)):
        rows = {p: row(n, bp, p), q: row(n, bq, q), r: row(n, br, r),
                b: row(n, 1 + (bp + br) % b, b)}
        pq = sorted(rows[p] & rows[q])
        x0 = pq[0]
        u = {}
        for direction, slope in ((p, z), (q, iz)):
            targets = rows[direction] & rows[r]
            raw = [0] * direction
            row_sum = [0] * direction
            for x in rows[direction]:
                hist = [0] * direction
                for y in targets:
                    hist[((y - x) // direction) % direction] += 1
                    lhs = Fr(pow(r, -1, direction) * (y - x), direction ** 2)
                    rhs = -Fr((br - x) * pow(direction ** 2, -1, r), r) + Fr(y - x, direction ** 2 * r)
                    check((lhs - rhs).denominator == 1, "reciprocidad", x, y, direction, r)
                    reciprocals += 1
                check(sum(hist) == len(targets), "masa de diferencias")
                if x in rows[b]:
                    for i, count in enumerate(hist):
                        raw[i] += count
                for i, count in enumerate(hist):
                    row_sum[i] += count
                # Multiplicador 2, arco que cruza el cero.
                picked = [i for i in range(direction) if (2 * i + 1) % direction < 3]
                u[x, direction] = sum(hist[i] for i in picked) * direction - len(picked) * len(targets)
                if x not in rows[p if direction == q else q]:
                    continue
                k = (x - x0) // (p * q)
                check(x0 + k * p * q == x and 0 <= k < len(pq), "índice del par")
                for i in range(direction):
                    h = shifts(n, x, direction, i)
                    c = (br - x0 - i * direction) * pow(p * q, -1, r) % r
                    actual = sum((k + j * slope) % r == c for j in h)
                    check(actual == hist[i], "cambio de variables", n, bp, bq, br, x, i)
                    negatives += int(h.start < 0 and actual > 0)
                    terms += 1
            check(sum(raw) == len(rows[b] & rows[direction]) * len(targets), "cruces con B")
            check(sum(row_sum) == len(rows[direction]) * len(targets), "ley conjunta")
        diag = cross = energy = lhs = mass = 0
        support = rows[p] | rows[q] | rows[b] | rows[r]
        for x in support:
            deg = sum(x in v for v in rows.values())
            a = q * u.get((x, p), 0)
            d = p * u.get((x, q), 0)
            cross += 2 * a * d
            if deg >= 2:
                diag += a * a + d * d
                energy += (a + d) ** 2
            f = int(x in rows[b] and x in rows[r])
            lhs += (a + d) * f
            mass += f * f
        check(energy == diag + cross and lhs * lhs <= mass * energy, "centrado", n, bp, bq, br)
        marks += int(lhs != 0)
        # Comprobar los dos recortes de las cajas en extremos parciales.
        split = len(pq) // 2
        for start, end in ((0, split), (split, len(pq))):
            if start == end:
                continue
            interval = range(start, end)
            for i, j in product(range(p), range(q)):
                ca = (br - x0 - i * p) * pow(p * q, -1, r) % r
                cb = (br - x0 - j * q) * pow(p * q, -1, r) % r
                hs = [shifts(n, pq[k], p, i) for k in interval]
                js = [shifts(n, pq[k], q, j) for k in interval]

                def box_count(hs0, js0):
                    return sum(sum((k + h * z) % r == ca for h in hs0[t]) *
                               sum((k + l * iz) % r == cb for l in js0[t])
                               for t, k in enumerate(interval))

                actual = box_count(hs, js)
                bounds = []
                for outer in (False, True):
                    def endpoint(seq):
                        lo, hi = (min, max) if outer else (max, min)
                        return range(lo(a.start for a in seq), hi(a.stop for a in seq))

                    h0, j0 = endpoint(hs), endpoint(js)
                    count = box_count([h0] * len(interval), [j0] * len(interval))
                    check(abs(r * r * count - len(interval) * len(h0) * len(j0)) <= err,
                          "cota geométrica de caja", count)
                    bounds.append(count)
                    boxes += 1
                check(bounds[0] <= actual <= bounds[1], "recorte", bounds, actual)
        cases += 1
    check(marks and negatives, "controles sin marca o sin desplazamientos negativos")
    return cases, boxes, terms, marks, reciprocals


def arcs():
    total = collided = 0
    for p, r in ((17, 31), (29, 47), (53, 89), (97, 157)):
        for k, ell in product(range(1, p // 4 + 1), range(1, p)):
            length = p // (4 * k)
            vals = [ell * r * i % p for i in range(k)]
            for a in range(p):
                points = [(i, (v - a) % p) for i, v in enumerate(vals) if (v - a) % p < length]
                total += 1
                m = len(points)
                if m < 2:
                    continue
                collided += 1
                i0, v0 = points[0]
                u, t = points[1][0] - i0, points[1][1] - v0
                g = gcd(u, t)
                d, e = u // g, t // g
                check((ell * r * d - e) % p == 0 and e, "puente modular", p, k, ell)
                for i, v in points:
                    check((i - i0) * e == (v - v0) * d, "dirección", p, k, ell)
                check((m - 1) * d < k and (m - 1) * abs(e) < length, "tamaño del puente")
    check(collided > 0, "sin solapamientos")
    return total, collided


def sieve():
    def mu(d):
        sign = 1
        for p in range(2, d + 1):
            if d % p == 0:
                d //= p
                if d % p == 0:
                    return 0
                sign *= -1
        return sign

    tests = 0
    for z in (2, 4, 9, 17, 30):
        ds = [d for d in range(1, z + 1) if mu(d)]
        phi = {d: sum(gcd(i, d) == 1 for i in range(1, d + 1)) for d in ds}
        g = sum(Fr(1, phi[d]) for d in ds)
        y = {d: Fr(mu(d), phi[d]) / g for d in ds}
        lam = {d: d * sum(mu(h // d) * y[h] for h in ds if h % d == 0) for d in ds}
        check(lam[1] == 1 and sum(abs(v) for v in lam.values()) <= z * z, "pesos de criba")
        check(sum(lam[d] * lam[e] / lcm(d, e) for d, e in product(ds, repeat=2)) == 1 / g,
              "forma cuadrática de criba")
        for a, p in product((1, 19, 123), (37, 43)):
            seq = range(a, 1000, p)
            actual = sum(sum(lam[d] for d in ds if x % d == 0) ** 2 for x in seq)
            sifted = sum(not any(x % d == 0 for d in ds if d > 1) for x in seq)
            check(sifted <= actual <= len(seq) / g + z ** 4, "criba en clase")
            tests += 1
    return tests


def model_checks():
    n = 9500
    ps = (17, 19, 23, 29, 31, 37)
    original = [{17, 19, 23}, {17, 19, 23}, {17, 19, 29}, {19, 23, 31}, {17, 23, 29, 31}]
    bad = set()
    for i, j in combinations(range(len(original)), 2):
        if len(original[i] & original[j]) >= 3:
            bad.update((i, j))
    check(bad == {0, 1}, "poda del modelo", bad)
    sites = [s for i, s in enumerate(original) if i not in bad]
    for p, q in combinations(ps, 2):
        missing = n // (p * q) - sum({p, q} <= s for s in sites)
        check(missing >= 0, "exceso de pareja")
        sites.extend({p, q} for _ in range(missing))
    for p in ps:
        missing = n // p - sum(p in s for s in sites)
        check(missing >= 0, "exceso de fila")
        sites.extend({p} for _ in range(missing))
    check(len(sites) <= n, "capacidad del modelo")
    for k in (1, 2, 3):
        for labels in combinations(ps, k):
            found = sum(set(labels) <= s for s in sites)
            if k < 3:
                target = n // labels[0] if k == 1 else n // (labels[0] * labels[1])
                check(found == target, "reparación", labels, found, target)
            else:
                check(found <= 1, "terna repetida", labels)
    # Muestreo sin reemplazo, incluso si dos índices tienen el mismo residuo.
    swaps = 0
    for p, k, size, length, cap in ((13, 3, 17, 1, 2), (17, 2, 20, 2, 2)):
        values = {}
        for chosen in combinations(range(size), k):
            us = [sum(2 * (y - t) % p < length for y in chosen) for t in range(p)]
            check(sum(us) == k * length, "media de arcos")
            values[frozenset(chosen)] = sum(min(cap, u) * (min(cap, u) - 1) for u in us)
        check(Fr(sum(values.values()), p * len(values)) <= 4 * Fr(k * length, p) ** 2,
              "media de factorial")
        for sample, value in values.items():
            for x, y in product(sample, set(range(size)) - sample):
                swapped = (sample - {x}) | {y}
                check(abs(value - values[swapped]) <= 4 * cap * length, "intercambio")
                swaps += 1
    return len(sites), swaps


if __name__ == "__main__":
    cli = ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    overlap_example(cli.parse_args().self_test)
    poly, pairs = roots()
    profiles, boxes, indices, marks, reciprocals = box_profiles()
    tested, many = arcs()
    checks = sieve()
    model, changes = model_checks()
    print(f"CONTROL_OK raíces={poly} frecuencias={pairs} perfiles={profiles} cajas={boxes} "
          f"índices={indices} marcas={marks} recíprocos={reciprocals} arcos={tested} múltiples={many} cribas={checks} "
          f"modelo={model} intercambios={changes}")
