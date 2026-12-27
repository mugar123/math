"""Contrastes finitos independientes de B-152. Solo enteros y fracciones."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm


def verify(ok, reason):
    if not ok:
        print("VIOLATION:", reason)
        raise SystemExit(10)


def norm_mod(h, m):
    """Distancia de h a un múltiplo de m."""
    r = h % m
    return min(r, m-r)


def clash(self_test):
    # Para N = 11*13*17 dos aristas fuerzan dos ramas distintas de 11.
    n = 2431
    beta = {11: Q(0), 13: Q(0), 17: Q(8, 11)}
    lifts = {p: [(b+j)/p for j in range(p)] for p, b in beta.items()}
    active = {}
    for p, q in combinations(beta, 2):
        pairs = [(r, s) for r, s in product(lifts[p], lifts[q])
                 if norm_mod(r-s, 1)*n <= 1]
        if pairs:
            verify(len(pairs) == 1, "arista ambigua")
            active[p, q] = pairs[0]
    verify(active == {(11, 13): (0, 0), (11, 17): (Q(5, 11), Q(5, 11))},
           "faltan aristas incompatibles entre sí")
    # La alteración exige simultaneidad sin permitir aristas excepcionales.
    optimum = min(sum((Q(1, p*q) for (p, q), pair in active.items()
                       if (taken[p], taken[q]) != pair), Q(0))
                  for roots in product(*lifts.values())
                  for taken in (dict(zip(lifts, roots)),))
    verify(optimum == (0 if self_test else Q(1, 11*17)),
           f"excepción mínima {optimum} para las aristas 11–13 y 11–17")


def all_lifts():
    cases = ties = 0
    for p, q in combinations((2, 3, 5, 7, 11), 2):
        for d in (2, 3, 4, 5, 7, 10, 11):
            size = d*p*q
            for i, j in product(range(d), repeat=2):
                # β_p=i/d, β_q=j/d. Distancias en unidades de 1/(dpq).
                diffs = [(q*(i+d*a)-p*(j+d*b)) % size
                         for a in range(p) for b in range(q)]
                expected = sorted(((q*i-p*j)+d*t) % size for t in range(p*q))
                verify(sorted(diffs) == expected, "malla de diferencias")
                dist = [norm_mod(h, size) for h in diffs]
                verify(min(dist) == norm_mod(q*i-p*j, d), "distancia de compatibilidad")
                verify(sum(2*h < d for h in dist) <= 1, "unicidad estricta")
                edge = sum(2*h <= d for h in dist)
                verify(edge == 1 + (2*min(dist) == d), "frontera de unicidad")
                ties += edge == 2
                cases += 1
    verify(ties > 0, "ninguna arista en la frontera")
    return cases, ties


def sweep():
    # Solapamiento exacto de las bolas centradas en h/p², p no divide h.
    # El barrido incluye todos los extremos cerrados y todos los huecos.
    primes = (5, 7, 11, 13, 17, 19)
    inspected, den_checks, peaks = 0, 0, []
    for radius in (Q(1, 1009), Q(2, 8191), Q(1, 65537), Q(1, 10**6)):
        events = {}
        for p in primes:
            verify(2*p*p*radius < 1, "radio demasiado grande")
            for h in range(1, p*p):
                if h % p:
                    center = Q(h, p*p)
                    for x, sign in ((center-radius, 1), (center+radius, -1)):
                        events.setdefault(x, []).append((p, sign))
        active = set()
        peak = 0
        points = sorted(set(events) | {Q(0), Q(1)})
        for left, right in zip(points, points[1:]):
            for p, sign in events.get(left, ()):
                if sign == 1:
                    verify(p not in active, "solapamiento dentro de una fila")
                    active.add(p)
            for theta in (left, (left+right)/2):
                if theta != left:
                    for p, sign in events.get(left, ()):
                        if sign == -1:
                            active.remove(p)
                z, t = theta.numerator, theta.denominator
                check_set = set()
                for p in primes:
                    diff = norm_mod(p*p*z, t)
                    if diff*radius.denominator > p*p*t*radius.numerator:
                        continue
                    if p*norm_mod(p*z, t)*radius.denominator < (
                            t*(radius.denominator-p*p*radius.numerator)):
                        continue
                    check_set.add(p)
                    # Si p>D y el entero más cercano a p²θ es no nulo
                    # módulo p, el entero p²C-Dk no se puede anular.
                    for den in range(1, p):
                        verify(p*p*norm_mod(den*z, t) + den*diff >= t,
                               "eliminación de denominador pequeño")
                        den_checks += 1
                verify(active == check_set, "test modular en el barrido")
                peak = max(peak, len(active))
                inspected += 1
        verify(not active, "arco sin cerrar")
        peaks.append(peak)
    verify(peaks == sorted(peaks, reverse=True) and peaks[0] > peaks[-1] == 1,
           "el barrido no distingue las escalas")
    return inspected, den_checks, peaks


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def energy():
    # Caracteres de orden divisor de cuatro, con valores gaussianos enteros.
    # En la segunda cuenta se centra en todos los puntos y se excluye
    # la diagonal. En la primera se suma Z solo en D >= 2.
    n = 211
    primes = (3, 5, 7)
    modulus = lcm(*primes)
    weights = tuple(modulus//p for p in primes)
    scale = sum(weights)
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    profiles = 0
    for phases in product(range(4), repeat=3):
        lookup = {}
        for r in range(4):
            h = [roots[(j*r+i) % 4] for i, j in enumerate(phases)]
            mean = [sum(w*a[t] for w, a in zip(weights, h)) for t in (0, 1)]
            centered = [(scale*a-mean[0], scale*b-mean[1]) for a, b in h]
            verify(all(sum(w*g[t] for w, g in zip(weights, centered)) == 0
                       for t in (0, 1)), "centrado puntual")
            removed = sum(w*w*dot(g, g) for w, g in zip(weights, centered))
            for mask in product((0, 1), repeat=3):
                z = [sum(m*g[t] for m, g in zip(mask, centered)) for t in (0, 1)]
                diag = sum(m*dot(g, g) for m, g in zip(mask, centered))
                error = sum(2*(modulus**2*mask[i]*mask[j]-weights[i]*weights[j])
                            * dot(centered[i], centered[j])
                            for i, j in combinations(range(3), 2))
                lookup[r, mask] = dot(z, z), diag, removed, error, z
        for reps in ((1, 1, 1, 1, 1), (3, 5, 7, 11, 13),
                     (3, 1, 4, 9, 8), (2, 4, 6, 8, 10)):
            energy_sum = diagonal = removed_sum = error_sum = loss = 0
            pairing = norm = 0
            for x in range(1, n+1):
                mask = tuple(int((x-b) % p == 0) for b, p in zip(reps, primes))
                db = int((x-reps[3]) % 11 == 0) + int((x-reps[4]) % 13 == 0)
                degree = sum(mask)+db
                val, diag, removed, err, z = lookup[x % 4, mask]
                if degree >= 2:
                    energy_sum += val
                    diagonal += diag
                    loss += degree-1
                    # Marca elegida después de conocer las clases y las fases.
                    if any(mask):
                        pairing += db*abs(z[0])
                        norm += db*db
                removed_sum += removed
                error_sum += err
            verify((energy_sum-diagonal)*modulus**2 == error_sum-removed_sum,
                   "identidad con diagonal sustraída")
            verify(diagonal <= 8*loss*scale**2 and pairing**2 <= energy_sum*norm,
                   "presupuesto de la diagonal y Cauchy")
            profiles += 1
    return profiles


def row_arcs(p):
    # Todas las intersecciones posibles de un arco con la malla, admitiendo
    # los p-1 multiplicadores no nulos, incluidos vacío y círculo completo.
    return sorted({tuple(int((ell*t-a) % p < width) for t in range(p))
                   for ell in range(1, p) for a in range(p) for width in range(p+1)})


def all_parts(summands):
    totals = [0]
    for v in summands:
        totals += [s+v for s in totals]
    return totals


def adaptive():
    n = 211
    representatives = {5: 2, 7: 6, 11: 9, 13: 12}
    rows = {p: range(b, n+1, p) for p, b in representatives.items()}
    a = (5, 7)
    length = sum(len(rows[p]) for p in a)
    db = {x: sum(x in rows[q] for q in (11, 13)) for x in range(1, n+1)}
    points = [x for x in db if db[x] and any(x in rows[p] for p in a)]
    weights = [db[x]*sum(x in rows[p] for p in a) for x in points]
    verify(len(points) == 11 and sum(weights) == 13, "soporte sin repeticiones")
    # Para cada E y p se guardan los extremos de
    # L * masa detectada en la fila - coste en la fila * masa(E).
    masses = all_parts(weights)
    count = len(masses)
    hi, lo, deviations = [0]*count, [0]*count, [0]*count
    catalog = []
    for p in a:
        size = len(rows[p])
        row_mass = all_parts([db[x]*int(x in rows[p]) for x in points])
        maxima, minima, discrepancy = [0]*count, [0]*count, [0]*count
        choices = []
        for mask in row_arcs(p):
            picked = {x for i, x in enumerate(rows[p]) if mask[i % p]}
            cost = len(picked)
            hits = [db[x]*int(x in picked) for x in points]
            diff = [length*h-cost*m for h, m in zip(hits, weights)]
            choices.append(diff)
            for i, h in enumerate(all_parts(hits)):
                value = length*h-cost*masses[i]
                maxima[i] = max(maxima[i], value)
                minima[i] = min(minima[i], value)
                discrepancy[i] = max(discrepancy[i], abs(size*h-cost*row_mass[i]))
        for i in range(count):
            hi[i] += maxima[i]
            lo[i] += minima[i]
            deviations[i] += Q(discrepancy[i], size)
        catalog.append(choices)
    by_set = [max(u, -v) for u, v in zip(hi, lo)]
    for i, err in enumerate(by_set):
        verify(length*deviations[i] <= 2*err, "ley condicionada en una parte común")

    # Cambiar el orden de los máximos. Con arcos fijos, basta tomar los
    # puntos donde la discrepancia local tiene el mismo signo.
    best, norm, families = 0, 0, 0
    for masks in product(*catalog):
        values = [sum(row) for row in zip(*masks)]
        plus = sum(v for v in values if v > 0)
        minus = sum(-v for v in values if v < 0)
        best = max(best, plus, minus)
        norm = max(norm, plus+minus)
        families += 1
    verify(best == max(by_set) and best <= norm <= 2*best,
           "orden de los máximos o suma de módulos")
    per_point = sum(by_set[1 << j] for j in range(len(points)))
    verify(per_point > norm, "cambiar el arco en cada punto no dio ventaja")
    return families, count, best, norm, per_point, n*length


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    clash(parser.parse_args().self_test)
    cases, ties = all_lifts()
    inspected, den_checks, peaks = sweep()
    profiles = energy()
    families, subsets, best, norm, per_point, scale = adaptive()
    print(f"CONTROL_OK mallas={cases} empates={ties} barrido={inspected} "
          f"denominadores={den_checks} picos={peaks} energías={profiles} "
          f"arcos={families} partes={subsets} máximos=({best},{norm},{per_point})/{scale}")


if __name__ == "__main__":
    main()
