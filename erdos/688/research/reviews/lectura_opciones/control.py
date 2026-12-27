"""B-284. Ensayos independientes con enteros y fracciones. Sin paquetes externos."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import sys


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def lists(n, low, threshold):
    """Una banda baja. Calcular primero todas las opciones y luego su soporte."""
    degree = [sum(x % p == a for p, a in low.items()) for x in range(n + 1)]
    rows = {}
    for q in (23, 29, 31):
        require(q*q > n > q*max(low), "posición de las bandas", q)
        rows[q] = {}
        for z in range(1, q + 1):
            row = set(range(z, n + 1, q))
            occupied = {x for x in row if degree[x]}
            if q*len(occupied) <= threshold:
                rows[q][z] = {x for x in occupied if degree[x] > 1}
    sites = set().union(*(row for group in rows.values() for row in group.values()))
    return rows, {x: degree[x] - 1 for x in sorted(sites)}


def loads(rows, laws, sites):
    by_prime = {q: {x: sum((laws[q][z] for z, row in group.items() if x in row), F())
                    for x in sites} for q, group in rows.items()}
    return by_prime, {x: sum(vec[x] for vec in by_prime.values()) for x in sites}


def prices(wrong):
    rows, excess = lists(436, {5: 1, 7: 6, 11: 6, 13: 0}, 145)
    require(rows == {23: {10: {171, 286}, 14: {83, 221, 336}},
                     29: {8: {182, 356}, 24: {111, 314}, 25: {83, 286}},
                     31: {7: {286}}}, "listas íntegras", rows)
    # Dos borrados. La opción de 29 en 25 sigue compitiendo en el máximo.
    rows[23][10].remove(171)
    rows[29][25].remove(83)
    sites = set().union(*(row for group in rows.values() for row in group.values()))
    weights = {x: excess[x]**2 for x in sites}
    require(weights == {x: 4 if x == 286 else 1 for x in sites}, "pesos de grados", weights)
    h = sum(weights.values())
    require(h == 11, "masa de sitios", weights)

    def law(p, a, b):
        return {23: {10: p, 14: 1-p}, 29: {8: a, 24: b, 25: 1-a-b}, 31: {7: F(1)}}

    def extrema(laws):
        vectors, total = loads(rows, laws, sites)
        energy = sum(u*u for u in total.values())
        if min(total.values()) == 0:
            return energy, None
        val = sum(max(sum(weights[x]/total[x] for x in row)
                      for row in group.values()) for group in rows.values())
        average = sum(sum(weights[x]*v[x]/total[x] for x in sites)
                      for v in vectors.values())
        require(average == h <= val, "precio", val, average, h)
        return energy, val

    opt = law(F(1, 7), F(1, 2), F(1, 2))
    uniform = law(F(1, 2), F(1, 3), F(1, 3))
    quad = law(F(1, 2), F(1, 2), F(1, 2))
    energy, value = extrema(quad if wrong else opt)
    require(value == h, "usar el mínimo cuadrático en (7)", value, h)
    qenergy, qvalue = extrema(quad)
    require(qenergy < energy and qvalue > value, "separación", qenergy, energy)
    trials = boundary = energy_hits = price_hits = 0
    for i in range(15):
        for j in range(15):
            for k in range(15-j):
                laws = law(F(i, 14), F(j, 14), F(k, 14))
                e, cost = extrema(laws)
                require(e >= qenergy, "mínimo cuadrático", e, qenergy)
                energy_hits += e == qenergy
                price_hits += cost == h
                boundary += cost is None
                trials += 1
    require(energy_hits == price_hits == 1, "igualdades", energy_hits, price_hits)
    vectors, total = loads(rows, uniform, sites)
    harmonic = sum(weights[x]*sum(v[x] > 0 for v in vectors.values())/total[x]
                   for x in sites)
    require(h <= extrema(uniform)[1] <= harmonic, "media armónica")
    for den in range(2, 20):
        laws = {q: {z: (u*(den-1)+opt[q][z])/den for z, u in vec.items()}
                for q, vec in uniform.items()}
        require(extrema(laws)[1] <= den*h, "mezcla", den)
    return trials, boundary, str(qenergy), str(energy), str(qvalue), h, str(harmonic)


def sampling():
    rows, excess = lists(522, {5: 4, 7: 1, 11: 5, 13: 2}, 174)
    require(rows == {23: {12: {104, 288, 449}},
                     29: {2: {379}, 8: {269, 414}, 17: {104, 249}, 23: {197}},
                     31: {7: {379}, 11: {104, 197, 414}}}, "filas de muestra", rows)
    law = {23: {12: F(1)}, 29: {2: F(1, 8), 8: F(1, 8), 17: F(1, 4), 23: F(1, 2)},
           31: {7: F(3, 10), 11: F(7, 10)}}
    vectors, total = loads(rows, law, excess)
    # Reserva truncada y desigualdad por opción del anexo A.3.
    tests_h = str_h = mixed_h = 0
    for tau in (F(1, 7), F(1, 2), F(1), F(4, 3)):
        f = {x: min(F(1), total[x]/(tau*g)) for x, g in excess.items()}
        a = {x: min(F(1), (tau*g/total[x])**2) for x, g in excess.items()}
        pair = {x: u*u-sum(v[x]**2 for v in vectors.values()) for x, u in total.items()}
        require(sum(a[x]*pair[x] for x in total) <= tau*tau*sum(g*g for g in excess.values()),
                "reserva truncada", tau)
        for group in rows.values():
            for row in group.values():
                first = sum(excess[x] for x in row)
                energy = sum((excess[x]*f[x])**2 for x in row)
                cost = sum(excess[x]/f[x] for x in row)
                upper = first+tau*sum(excess[x]**2/total[x] for x in row)
                require(sum(a[x]*total[x]**2 for x in row) == tau*tau*energy,
                        "energía truncada", tau, row)
                require(first**4 <= energy*cost**2*len(row) and cost <= upper,
                        "Hölder por fila", tau, row)
                tests_h += 1
                str_h += first**4 < energy*cost**2*len(row)
                mixed_h += min(f[x] for x in row) < 1 == max(f[x] for x in row)
    require(min(str_h, mixed_h) > 0, "ningún corte mixto", str_h, mixed_h)
    # Escalas finitas elegidas para activar los dos recortes de (5).
    sigma, cut, theta = F(1, 7), F(1, 2), F(1, 8)
    W = {x for x, u in total.items() if u >= cut}
    require(0 < len(W) < len(total), "corte", W)
    diag = sum(v[x]**2 for x in W for v in vectors.values())
    pairs = sum(v[x]*w[x] for q, v in vectors.items() for r, w in vectors.items()
                if q != r for x in W)
    square = sum((total[x]-sigma*excess[x])**2 for x in total)
    residual = (2*sigma*(sum(excess[x]*total[x] for x in total) - 522*sigma)
                - sigma**2*(sum(g*g for g in excess.values()) - 522)
                - sum(u*u for x, u in total.items() if x not in W) - diag)
    require(pairs == 522*sigma**2 + square + residual, "resto exacto de (5)")
    # Acoplar dos selecciones con las mismas monedas de sitio.
    keep = {x: (1+(sigma*excess[x]/total[x])**2)/2 for x in W}
    require(all(0 < value <= 1 for value in keep.values()), "reserva")
    words = []
    for choices in product(*[(0, *vec) for vec in law.values()]):
        mass = prod(theta*law[q][z] if z else 1-theta for q, z in zip(law, choices))
        marks = {x: {q for q, z in zip(law, choices) if z and x in rows[q][z]} for x in W}
        words.append((mass, marks))
    require(sum(w for w, _ in words) == 1, "masa de palabras")
    expected = sum(w*sum(keep[x]*len(arm)*(len(arm)-1) for x, arm in marks.items())
                   for w, marks in words)
    predicted = theta**2*sum(keep[x]*(total[x]**2-sum(v[x]**2 for v in vectors.values()))
                             for x in W)
    require(expected == predicted, "coste de la selección", expected, predicted)
    tests = strict = local = 0
    for q, group in rows.items():
        for row in group.values():
            sites = sorted(row & W)
            if not sites:
                continue
            for x in sites:
                u, v = [theta*vec[x] for r, vec in vectors.items() if r != q]
                probabilities = ((1-u)*(1-v), u+v-2*u*v, u*v)
                for j, pr in enumerate(probabilities):
                    got = sum(w for w, marks in words if len(marks[x] - {q}) == j)
                    require(got == pr, "quitar el propio primo", q, x, j, got, pr)
                    local += 1
            if len(sites) <= 1:
                continue
            for j, base, factor in product((1, 2), (F(1, 3), F(5, 4)), (F(1), F(4, 5))):
                # Integrar las monedas tras fijar los aciertos.
                pol = [(w, [1+(base-1)*keep[x]*factor*(len(marks[x] - {q}) >= j)
                            for x in sites]) for w, marks in words]
                lhs = sum(w*prod(vals) for w, vals in pol)
                rhs = prod(sum(w*vals[i] for w, vals in pol) for i in range(len(sites)))
                require(lhs <= rhs, "umbrales con moneda", q, j, base, lhs, rhs)
                tests += 1
                strict += lhs < rhs
    require(strict > 0, "ninguna dependencia detectada")
    # Una sola clase por primo. Dos compañeros eligen entre dos puntos de la fila.
    # No se puede invocar la propiedad para el suceso no monótono de grado exacto.
    points = (104, 197)
    require(all(x % 31 == 11 for x in points), "consulta de contraste")
    draws = list(product(*[tuple(x % q for x in points) for q in (23, 29)]))
    events = [tuple(sum(x % q == z for q, z in zip((23, 29), word)) == 1
                    for x in points) for word in draws]
    both = F(sum(all(event) for event in events), len(events))
    separate = prod(F(sum(column), len(events)) for column in zip(*events))
    require(both == F(1, 2) > separate == F(1, 4), "grado exacto", events)
    # Un compañero extra en 104 deshace el umbral exacto al reponer el borrado.
    raw = (rows[23][12], rows[29][17])
    erased = (raw[0], raw[1] - {104})
    target = rows[31][11]

    def once(family):
        return {x for x in target if sum(x in row for row in family) == 1}

    require(once(erased) == {104} and not once(raw), "reponer un borrado")
    # Ensayo del anexo. Se elimina a lo sumo un sitio de cada opción.
    # g = D-1, peso 1+D/4 y R = 4, sin normalización por la masa baja.
    reserve = {x: sigma*g*(1+F(g+1, 4))/4 for x, g in excess.items()}
    active = {x for x in total if total[x] >= 2*reserve[x]}
    options = [(law[q][z], (0, *sorted(row))) for q, group in rows.items()
               for z, row in group.items()]
    checks = failures = 0
    for drops in product(*(allowed for _, allowed in options)):
        delta = {x: F() for x in total}
        for (prob, _), x in zip(options, drops):
            if x:
                delta[x] += prob
        fallen = [x for x in active if total[x]-delta[x] < reserve[x]]
        require(sum((excess[x]+1)**2 for x in fallen) <= 32*sum(delta.values())/sigma,
                "coste de borrado", drops)
        checks += 1
        failures += bool(fallen)
    require(failures > 0, "ningún umbral perdido")
    return (len(words), local, tests, strict, str(expected), str(both), str(separate),
            checks, failures, tests_h, str_h, mixed_h)


def catalogues():
    n, low, Q = 157, {11: 5, 13: 6}, (31, 37, 41)
    union = {x for x in range(1, n+1) if any(x % p == a for p, a in low.items())}
    sets = [{q for q in Q if not any((x+A) % q == 0 for x in union)}
            for A in (-157, -152, -150)]
    require(sets == [{37, 41}, {31, 41}, {31, 37}], "cobertura por centros", sets)
    costs = []
    for fractions in product(range(9), repeat=3):
        maxima = [F(), F(), F()]
        for q, i in zip(Q, fractions):
            available = [j for j, G in enumerate(sets) if q in G]
            for j, weight in zip(available, (F(i, 8), 1-F(i, 8))):
                maxima[j] = max(maxima[j], weight)
        require(all(sum(c for c, G in zip(maxima, sets) if q in G) >= 1 for q in Q),
                "cobertura fraccionaria", maxima)
        costs.append((sum(maxima), all(i in (0, 8) for i in fractions)))
    best, integral = min(c for c, _ in costs), min(c for c, full in costs if full)
    require(best == F(3, 2) and integral == 2, "costes", best, integral)
    # Si el producto de dos primos altos cabe en el rango, un sitio paga dos veces.
    shared = {x for x in union if all(x % p == a for p, a in low.items())}
    A = 31*37 - 71
    charges = sum((x+A) % q == 0 for q in Q for x in shared)
    require(shared == {71} and charges == 2 and
            all((A+a) % p for p, a in low.items()), "altura", shared, charges)
    return len(costs), str(best), str(integral), charges


def centres():
    """Reconstruir (17) y (18) con la colección común de bloques."""
    n, lo, P = 247, 29, {11: 5, 13: 6, 17: 7}
    Q = (31, 37, 41, 43, 47, 53)
    M = prod(P)
    rows = masks = periods = omitted = gaps = aligned = exceptional = 0
    for A, B in product((-596, -500, -237, -151, -71, -1, 0, 7, 126, 263), range(1, 5)):
        if gcd(A, B) > 1 or max(abs(A+B), abs(A+B*n)) >= Q[0]*Q[1]:
            continue
        residues = {p: (B*a+A) % p for p, a in P.items() if (B*a+A) % p}
        aligned += len(P)-len(residues)
        allj = range(-((abs(A)+B*n)//lo), (abs(A)+B*n)//lo+1)
        classes = [tuple(j for j in allj if j % B == b) for b in range(B)]
        blocks = set()
        for seq in classes:
            for length in (1, 2, 4, 8):
                blocks.update(seq[i:i+length] for i in range(0, len(seq)-length+1, length))
        require(sum(map(len, blocks)) <= 4*len(allj), "coste de clases", A, B)
        charged = set()
        for signed in (False, True):
            def coeff(p, j):
                return (2*p+j*j+3*j) % 5-2 if signed else 2

            table = {}
            bound = 0
            for block in blocks:
                combined = [0]*lo
                for p, b in residues.items():
                    arr = [0]*p
                    for j in block:
                        if j % p:
                            arr[b*pow(j, -1, p) % p] += coeff(p, j)
                    # Se trabaja en unidades de 1/(2M).
                    values = [(p*t-sum(arr))*(M//p) for t in arr]
                    require(sum(values) == 0 and sum(t*t for t in values) <= 4*M*M*len(block),
                            "varianza de período", p, block)
                    periods += 1
                    for i in range(lo):
                        combined[i] += values[(lo+1+i) % p]
                estimate = (max(P)**2+13*lo)*4*M*len(block)*sum(M//p for p in residues)
                require(sum(t*t for t in combined) <= estimate, "bloque de (18)", block)
                bound += estimate
                table[block] = combined
            aggregate = 0
            for q in Q:
                js = tuple(j for j in allj if A+B <= q*j <= A+B*n and (q*j-A) % B == 0)
                actual = [x for x in range(1, n+1) if (A+B*x) % q == 0]
                require([(q*j-A)//B for j in js] == actual and
                        abs(q*len(js)-n) <= q and len(js) < min(P), "índices", A, B, q)
                if not signed:
                    rows += 1
                    for x in actual:
                        if A+B*x:
                            require(x not in charged, "sitio repetido", x, A, B)
                            charged.add(x)
                        else:
                            exceptional += 1
                            require(all(x % p != P[p] for p in residues), "centro propio")
                pieces = {}
                for block in blocks:
                    if block[0] in js and block[-1] in js:
                        pieces[block] = sum(1 << js.index(j) for j in block)
                best = [0, 0, 0]
                for mask in range(1 << len(js)):
                    runs = (mask & ~(mask << 1)).bit_count()
                    if runs > 2:
                        continue
                    chosen = [block for block, bits in pieces.items() if bits & mask == bits]
                    maximal = [block for block in chosen if not any(
                        len(other) > len(block) and block[0] in other for other in chosen)]
                    require(sum(pieces[block] for block in maximal) == mask and
                            len(maximal) <= 8*runs, "partición", js, mask)
                    direct = corr = 0
                    for i, (x, j) in enumerate(zip(actual, js)):
                        if mask >> i & 1:
                            for p in residues:
                                direct += coeff(p, j)*((x % p == P[p])*M-M//p)
                                if j % p == 0:
                                    corr -= coeff(p, j)*(M//p)
                                    omitted += 1
                    values = [table[block][q-lo-1] for block in maximal]
                    require(direct == sum(values)+corr, "error del máximo", q, js, mask)
                    require((direct-corr)**2 <= len(values)*sum(t*t for t in values),
                            "Cauchy de bloques")
                    for count in (1, 2):
                        if runs <= count:
                            best[count] = max(best[count], abs(direct))
                    masks += 1
                gaps += best[2] > best[1]
                aggregate += best[2]**2
            # Dos intervalos y cuatro escalas. Un término omitido por cada p.
            correction = 2*sum(M//p for p in residues)
            require(aggregate <= 32*bound+2*len(Q)*correction**2, "máximo agregado")
    require(min(gaps, aligned, exceptional, omitted) > 0, "casos frontera de centros")
    return rows, periods, masks, gaps, aligned, exceptional, omitted


def margins():
    u, v, a, b = 4992, 4998, 5010, 5020
    unit, low, cut, cap, alpha, erase = 10000, 3690, 576, 640, 2490, 610
    tail = cut - (3*low-unit)//2
    high = 2*b-unit
    slopes = (tail-high, 1200-(3*low-unit)-3*high, erase-cut,
              unit-low-a-2*cap, unit-a-2*alpha, 2*b-3*(a-alpha),
              u+a-unit, unit-2*v, 2*a-unit-16, 3*u-unit-16)
    extra = (erase-540-high, 540-(3*low-unit)//2, unit-low-b-2*cap, 2*b-3*(b-alpha))
    require(min(slopes+extra) > 0 and unit-2*v-40 < 0, "márgenes", slopes, extra)
    require(F(19, 2)-2*F(1, 5) > 9, "corte de compañeros")
    return slopes, extra


def main():
    args = sys.argv[1:]
    require(args in ([], ["--self-test"]), "argumentos", args)
    value = prices(bool(args))
    print("CONTROL_OK precios", value, "sorteo", sampling(), "centros", centres(),
          "catálogo", catalogues(), "holguras", margins())


if __name__ == "__main__":
    main()
