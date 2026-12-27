#!/usr/bin/env python3
"""B-209. Decisión, optimización y controles enteros. Solo biblioteca estándar."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod
import sys


def need(ok, explanation):
    if not ok:
        print("VIOLATION:", explanation, file=sys.stderr)
        raise SystemExit(10)


def primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for j in range(p * p, n + 1, p):
                sieve[j] = 0
    return tuple(i for i, prime in enumerate(sieve) if prime)


def select(n, cut):
    """Corte entero y, o bien exponente r/s escrito como una fracción."""
    if "/" in cut:
        r, s = map(int, cut.split("/"))
        if r < 0 or s < 1:
            raise ValueError("Se requiere r >= 0 y s >= 1")
        if r >= s:
            return ()
        lower = n**r
        return tuple(p for p in primes(n) if p**s > lower)
    return tuple(p for p in primes(n) if p > int(cut))


def rest(points, p, a):
    return tuple(x for x in points if x % p != a)


def menus(points, labels):
    """Clases no vacías sobre los índices de los puntos."""
    result = []
    for p in labels:
        groups = {}
        for i, x in enumerate(points):
            groups.setdefault(x % p, []).append(i)
        result.append(tuple(tuple(g) for g in groups.values()))
    return tuple(result)


def capacities(groups):
    return sorted((max(map(len, g), default=0) for g in groups), reverse=True)


def ie_count(points, labels, t):
    """Número de asignaciones, incluso cuando sobran primos."""
    if t < 0:
        return 0
    h = len(points)
    total = prod(labels)
    for s in range(t + 1, h + 1):
        weight = (-1)**(s - t) * comb(s - 1, t)
        for subset in combinations(points, s):
            avoid = 1
            for p in labels:
                avoid *= p - len({x % p for x in subset})
                if not avoid:
                    break
            total += weight * avoid
    return total


def degrees(r, bounds):
    """d = r + j para j bloques no triviales de ganancia total r."""
    total = 0
    for j, b in enumerate(bounds, 1):
        if b < 2 or j > r:
            break
        total += b - 1
        if total >= r:
            yield r + j


def evaluate(groups, weights, r, d):
    """Coeficiente de ganancia r y de j=d-r bloques con pesos por punto."""
    jmax = d - r
    dp = {(0, 0): 1}
    for rows in groups:
        factors = [0] * (r + 2)
        for row in rows:
            limit = min(len(row), r + 1)
            if limit < 2:
                continue
            elem = [1] + [0] * limit
            for i in row:
                for k in range(limit, 0, -1):
                    elem[k] += weights[i] * elem[k - 1]
            for k in range(2, limit + 1):
                factors[k] += elem[k]
        current = dp.copy()  # opción de no usar un bloque
        for (u, j), value in dp.items():
            if j < jmax:
                for k in range(2, r - u + 2):
                    if factors[k]:
                        pos = (u + k - 1, j + 1)
                        current[pos] = current.get(pos, 0) + value * factors[k]
        dp = current
    return dp.get((r, jmax), 0)


def determinant(a):
    """Bareiss sobre la matriz de momentos positiva definida. Det vacío = 1."""
    for k in range(len(a) - 1):
        pivot = a[k][k]
        need(pivot > 0, "pivote de momentos no positivo")
        denom = a[k - 1][k - 1] if k else 1
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j], rem = divmod(pivot * a[i][j] - a[i][k] * a[k][j], denom)
                need(rem == 0, "división no exacta en Bareiss")
    return a[-1][-1] if a else 1


def vandermonde2(xs):
    return prod((x - y)**2 for x, y in combinations(xs, 2))


def moment_weight(nodes, chosen, d):
    """Suma de Vandermondes al cuadrado de las extensiones a d nodos."""
    k = d - len(chosen)
    base = vandermonde2(chosen)
    if k == 0:
        return base
    moments = [0] * (2 * k - 1)
    for x in nodes:
        value = prod((x - y)**2 for y in chosen)
        for j in range(len(moments)):
            moments[j] += value
            value *= x
    return base * determinant([[moments[i + j] for j in range(k)] for i in range(k)])


def lagrange(points, nodes):
    """Filas de (q-1)! L_j(x), con nodos 1,...,q consecutivos."""
    q = len(nodes)
    return {j: tuple((-1)**(q - j) * comb(q - 1, j - 1) *
                     prod(x - i for i in nodes if i != j) for x in points)
            for j in nodes}


def filtered(points, groups, r, d):
    """Suma exacta de pesos positivos sobre elecciones sin repeticiones."""
    q = 2 * d - 1
    nodes = tuple(range(1, q + 1))
    table = lagrange(points, nodes)
    value = 0
    for k in range(1, d + 1):
        sign = (-1)**(d - k)
        for subset in combinations(nodes, k):
            weights = tuple(map(sum, zip(*(table[j] for j in subset))))
            count = evaluate(groups, weights, r, d)
            if count:
                value += sign * count * moment_weight(nodes, subset, d)
    result, rem = divmod(value, factorial(q - 1)**d)
    need(rem == 0 and result >= 0, "normalización del filtro")
    return result


def feasible(points, labels, t):
    """Oráculo exacto de la cola, con elección del menor coste estimado."""
    h = len(points)
    r = h - t - len(labels)
    if t < 0:
        return False
    if r <= 0:
        return True
    if not labels:
        return False
    groups = menus(points, labels)
    bounds = capacities(groups)
    possible = tuple(degrees(r, bounds))
    if not possible:
        return False
    # Comparar números de evaluaciones. El filtro requiere más trabajo por término.
    cost = sum(4**d for d in possible)
    direct = 1
    for s in range(h, t, -1):
        direct += comb(h, s)
        if direct > cost:
            return any(filtered(points, groups, r, d) for d in possible)
    return ie_count(points, labels, t) > 0


def minimum(points, labels):
    lo, hi = -1, max(0, len(points) - len(labels))
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if feasible(points, labels, mid):
            hi = mid
        else:
            lo = mid
    return hi


def witness(points, labels, t):
    result = {}
    for i, p in enumerate(labels):
        for a in range(p):
            nxt = rest(points, p, a)
            if points and len(nxt) == len(points):
                continue
            if feasible(nxt, labels[i + 1:], t):
                result[p] = a
                points = nxt
                break
        else:
            need(False, "la decisión positiva carece de continuación")
    need(len(points) <= t, "el testigo no alcanza el umbral")
    return result


def solve(n, labels, k, t=None, initial=None):
    """Devuelve (número de huecos, clases) o None. Sin t halla el mínimo."""
    if initial is None:
        initial = tuple(range(1, n + 1))
    prefix = tuple(p for p in labels if p * k <= n)
    tail = tuple(p for p in labels if p * k > n)
    best = None
    center = (n + 1) // 2
    orders = [tuple((center + a) % p for a in range(p)) for p in prefix]
    for word in product(*orders):
        points = initial
        for p, a in zip(prefix, word):
            points = rest(points, p, a)
        target = (t if t is not None else (n if best is None else best[0] - 1))
        if not feasible(points, tail, target):
            continue
        value = minimum(points, tail) if t is None else t
        best = value, points, dict(zip(prefix, word))
        if t is not None or not value:
            break
    if best is None:
        return None
    value, points, classes = best
    classes.update(witness(points, tail, value))
    holes = sum(all((x - a) % p for p, a in classes.items()) for x in initial)
    need(set(classes) == set(labels) and holes <= value, "reconstrucción de clases")
    need(t is not None or holes == value, "reconstrucción del mínimo")
    return holes, classes


def greedy(points, labels):
    """Cotas del número de huecos y asignación del §9."""
    covered = set()
    capacity = 0
    classes = {}
    for p in labels:
        rows = {}
        for x in points:
            rows.setdefault(x % p, set()).add(x)
        capacity += max(map(len, rows.values()), default=0)
        a = max(rows, key=lambda a: len(rows[a] - covered), default=0)
        classes[p] = a
        covered.update(rows.get(a, ()))
    return max(0, len(points) - capacity), len(points) - len(covered), classes

def relaxed(points, labels, center=None):
    """Símplex exacto con testigos primal y dual para ejemplos de tamaño pequeño."""
    groups = menus(points, labels)
    h = len(points)
    columns = []
    m = h + len(labels)
    for i, (p, families) in enumerate(zip(labels, groups)):
        for row in families:
            lower = 2
            if center is not None and (points[row[0]] - center) % p == 0:
                lower = max(lower, len(row))
            for s in range(lower, len(row) + 1):
                for block in combinations(row, s):
                    columns.append((h + i,) + block)
    count = len(columns)
    if count == 0:
        return Fraction(0)
    # Tabla completa con holguras y término independiente.
    mat = [[Fraction(int(i in col)) for col in columns] +
           [Fraction(int(i == j)) for j in range(m)] + [Fraction(1)] for i in range(m)]
    profit = [len(col) - 2 for col in columns]
    mat.append([Fraction(-x) for x in profit] + [Fraction(0)] * (1 + m))
    basis = list(range(count, count + m))
    while True:
        j = next((j for j, value in enumerate(mat[-1][:-1]) if value < 0), None)
        if j is None:
            break
        # Regla de Bland para evitar ciclos en los empates.
        _, _, pos = min((row[-1] / row[j], basis[i], i)
                        for i, row in enumerate(mat[:-1]) if row[j] > 0)
        pivot = mat[pos][j]
        mat[pos] = [x / pivot for x in mat[pos]]
        basis[pos] = j
        for i, row in enumerate(mat):
            if i != pos and row[j]:
                mat[i] = [x - row[j] * y for x, y in zip(row, mat[pos])]
    primal = [0] * count
    for i, j in enumerate(basis):
        if j < count:
            primal[j] = mat[i][-1]
    dual = mat[-1][count:-1]
    optimum = mat[-1][-1]
    need(min(primal + dual) >= 0, "variable negativa en la relajación")
    need(all(sum(x for col, x in zip(columns, primal) if i in col) <= 1
             for i in range(m)), "carga excesiva en la relajación")
    need(all(sum(dual[i] for i in col) >= gain
             for col, gain in zip(columns, profit)), "precio insuficiente")
    need(sum(dual) == optimum == sum(x * c for x, c in zip(primal, profit)),
         "los certificados racionales no coinciden")
    return optimum


def brute(n, points, labels):
    """Oráculo independiente por producto cartesiano de progresiones completas."""
    options = [[set(range(a, n + 1, p)) for a in range(1, p + 1)] for p in labels]
    hist = [0] * (len(points) + 1)
    for word in product(*options):
        hist[len(set(points).difference(*word))] += 1
    return hist


def brute_blocks(points, labels, r, d):
    """Enumera bloques completos o parciales ignorando las rutinas de menús."""
    families = []
    for p in labels:
        family = [()]
        for size in range(2, min(d, r + 1) + 1):
            for block in combinations(points, size):
                if all((x - block[0]) % p == 0 for x in block):
                    family.append(block)
        families.append(family)
    total = 0
    for blocks in product(*families):
        if sum(bool(block) for block in blocks) != d - r:
            continue
        xs = sum(blocks, ())
        if len(xs) == d and len(set(xs)) == d:
            total += prod((xs[i] - xs[j])**2 for i in range(d) for j in range(i))
    return total


def check_small():
    tests = optimizations = decisions = 0
    for n in range(2, 12):
        points = tuple(range(1, n + 1))
        for y in range(1, n + 1):
            labels = select(n, str(y))
            reference = tuple(p for p in range(y + 1, n + 1)
                              if all(p % i for i in range(2, p)))
            need(labels == reference, f"corte estricto n={n}, y={y}")
            hist = brute(n, points, labels)
            low = next(i for i, count in enumerate(hist) if count)
            for t in range(n + 1):
                count = ie_count(points, labels, t)
                need(count == sum(hist[:t + 1]), f"cuenta n={n}, y={y}, t={t}")
                tests += 1
            for k in sorted({1, 2, n.bit_length() - 1, n}):
                answer = solve(n, labels, k)
                need(answer[0] == low, f"mínimo n={n}, y={y}, K={k}")
                optimizations += 1
                for t in sorted({0, max(0, low - 1), low}):
                    feasible_here = solve(n, labels, k, t) is not None
                    need(feasible_here == (t >= low), f"umbral n={n}, y={y}, t={t}, K={k}")
                    decisions += 1
    need(select(9, "1/2") == (5, 7) and select(8, "1/2") == (3, 5, 7),
         "igualdad en la raíz y tamaño adyacente")
    need(select(11, "3/3") == () and select(11, "0/2") == primes(11),
         "exponentes extremos")
    print(f"cuentas={tests} mínimos={optimizations} decisiones={decisions}")


def check_arbitrary():
    cases = 0
    for n in range(2, 9):
        labels = primes(n)
        for mask in range(1 << n):
            pts = tuple(x + 1 for x in range(n) if (mask >> x) & 1)
            for bits in range(1 << len(labels)):
                free = tuple(p for i, p in enumerate(labels) if (bits >> i) & 1)
                hist = brute(n, pts, free)
                low = next(i for i, c in enumerate(hist) if c)
                k = 1 + (bits + mask) % n
                need(minimum(pts, free) == low == solve(n, free, k, initial=pts)[0],
                     f"lista arbitraria n={n}, H={pts}, P={free}")
                if low:
                    need(solve(n, free, k, low - 1, pts) is None,
                         "se superó el óptimo de la lista")
                for goal in range(len(pts) + 1):
                    need(ie_count(pts, free, goal) == sum(hist[:goal + 1]),
                         "histograma de lista arbitraria")
                cases += 1
    print(f"listas_y_etiquetas={cases}")


def check_filter():
    checked = active = 0
    for d in range(1, 6):
        nodes = tuple(range(1, 2 * d))
        for k in range(d + 1):
            for chosen in combinations(nodes, k):
                rest_nodes = tuple(x for x in nodes if x not in chosen)
                ref = sum(vandermonde2(chosen + more)
                          for more in combinations(rest_nodes, d - k))
                need(moment_weight(nodes, chosen, d) == ref, f"extensiones {d}, {chosen}")
                checked += 1
    cases = (
        ((1, 2, 3, 4), (2, 3)),
        ((1, 2, 4, 6), (3, 5)),
        ((1, 2, 3, 6, 8, 10, 11), (2, 3, 5)),
        ((11, 12, 14, 17, 18, 19, 22, 23), (3, 5, 7)),
        ((1, 2, 3, 5, 8, 13, 21, 34, 55), (2, 3, 7)),
        (tuple(range(1, 13)), (3, 5)),
    )
    for points, labels in cases:
        hist = brute(max(points), points, labels)
        groups = menus(points, labels)
        for r in range(1, 4):
            detected = False
            for d in range(r + 1, r + min(r, len(labels)) + 1):
                value = filtered(points, groups, r, d)
                ref = brute_blocks(points, labels, r, d)
                need(value == ref, f"filtro {points}, {labels}, r={r}, d={d}")
                detected |= bool(value)
                active += 1
            target = len(points) - len(labels) - r
            if target >= 0:
                need(detected == any(hist[:target + 1]), "bloques frente a clases")
    # El coste por subconjuntos de H aquí superaría el del filtro.
    points = tuple(range(1, 46))
    labels = (23, 29)
    hist = brute(45, points, labels)
    need(minimum(points, labels) == 41 and hist[41] > 0, "mínimo con muchos huecos")
    print(f"pesos={checked} filtros={active} mínimo45=41")


def check_81():
    # Dos ciclos y seis vértices sin aristas, como en B-109, §4.
    points = (20, 2, 81, 63, 7, 1, 80, 74, 23, 24, 25, 26, 29, 30)
    labels = select(81, "40")
    pairs = [(p, a, b) for a, b in combinations(sorted(points), 2)
             for p in labels if b - a == p]
    need(len(pairs) == 8 and len(labels) == 10, "dos ciclos completos")
    load = {x: Fraction(0) for x in points}
    mass = {p: Fraction(0) for p in labels}
    singles = iter(points[8:] * 2)
    for p, a, b in pairs:
        load[a] += Fraction(1, 2)
        load[b] += Fraction(1, 2)
        mass[p] += Fraction(1, 2)
    for p in labels:
        while mass[p] < 1:
            a = next(singles)
            need(all(a == x or (x - a) % p for x in points), "punto no aislado")
            load[a] += Fraction(1, 2)
            mass[p] += Fraction(1, 2)
    need(min(load.values()) == 1 and max(mass.values()) == 1 and
         relaxed(points, labels) == 4, "certificado fraccionario")
    optimum = 0
    for k in range(len(pairs) + 1):
        for selected in combinations(pairs, k):
            if (len({p for p, a, b in selected}) == k and
                    len({x for p, a, b in selected for x in (a, b)}) == 2 * k):
                optimum = max(k, optimum)
    need(optimum == 3 and ie_count(points, labels, 0) == 0, "falsa cobertura en 81")
    count = ie_count(points, labels, 1)
    need(count > 0, "falta un testigo con un hueco")
    print(f"n81 fracción=14 entero=13 asignaciones_con_un_hueco={count}")


def high_certificate(n, labels, limit=4):
    """Certificado finito de (13) con excepciones cortas. None es inconcluso."""
    if not labels or min(labels)**2 <= n:
        return None
    r = {p: (n - 1) % p + 1 for p in labels}
    small = tuple(p for p in labels if r[p] <= limit and p < n)
    best = {}
    for word in product(*(range(r[p] + 1) for p in small)):
        trial = {p: a for p, a in zip(small, word) if a}
        if len(trial) <= len(best):
            continue
        union = set()
        for p, a in trial.items():
            row = range(a, n + 1, p)
            if not union.isdisjoint(row):
                break
            union.update(row)
        else:
            best = trial
    nu = len(best)
    covered = {x for p, a in best.items() for x in range(a, n + 1, p)}
    for p in sorted(labels, key=lambda q: (r[q], q)):
        if p in best:
            continue
        choices = range(r[p] + 1, p + 1) if p in small else range(1, r[p] + 1)
        for a in choices:
            row = range(a, n + 1, p)
            if covered.isdisjoint(row):
                best[p] = a
                covered.update(row)
                break
        else:
            return None
    capacity = sum((n + p - 1) // p for p in labels)
    need(len(covered) == capacity - len(small) + nu, "certificado de la cola")
    return n - len(covered), {p: a % p for p, a in best.items()}


def check_high():
    completed = comparisons = 0
    blocked = []
    for n in range(2, 18):
        all_high = select(n, "1/2")
        for size in range(1, 1 + len(all_high)):
            for ps in combinations(all_high, size):
                result = high_certificate(n, ps)
                if result is None:
                    result = solve(n, ps, 3)
                    blocked.append((n, ps, result[0]))
                else:
                    completed += 1
                direct = brute(n, range(1, n + 1), ps)
                need(result[0] == next(i for i, count in enumerate(direct) if count),
                     f"certificado n={n}, P={ps}")
                need(set(result[1]) == set(ps) and
                     sum(all(x % p != r for p, r in result[1].items())
                         for x in range(1, n + 1)) == result[0],
                     f"clases del certificado n={n}, P={ps}")
    need(blocked == [(16, (5, 7, 11, 13), 6), (17, (5, 7, 11, 13), 7),
                     (17, (5, 7, 11, 13, 17), 6)], "fallos de la elección ávida")
    # El defecto es positivo aun con ambos pasos por encima de la raíz.
    bad = high_certificate(8, (3, 7))
    need(bad is not None and bad[0] == 4, "dos clases máximas incompatibles en 8")
    for n in range(2, 81):
        ps = [q for q in primes(n) if q < n]
        for p in ps:
            k = (n - 1) // p
            r = n - k * p
            for q in ps:
                j = (n - 1) // q
                if q == p or n - q * j > r:
                    continue
                for a in range(1, q + 1):
                    taken = {(x - 1) % p + 1 for x in range(a, n + 1, q)}
                    hits = sum(x <= r for x in taken)
                    need(hits * p <= 4 * j * r + 2 * gcd(k, j) * p,
                         f"resonancia n={n}, p={p}, q={q}")
                    comparisons += 1
    large = high_certificate(1009, select(1009, "120"))
    need(large is not None and large[0] == 576 and len(large[1]) == 139 and
         sum(all(x % p != a for p, a in large[1].items())
             for x in range(1, 1010)) == 576, "certificado de 1009 puntos")
    print(f"certificados={completed} resueltos_por_búsqueda={len(blocked)} bloqueos={comparisons} "
          f"mínimo1009={large[0]}")


def check_update():
    """Un paso de §4 con dos grupos. Agotar todas las ramas por fracciones."""
    n = 59
    groups = ((11, 13, 17), (19,))
    rows = {}
    weight = {}
    for p in groups[0] + groups[1]:
        for a in range(1, p + 1):
            rows[p, a] = frozenset(range(a, n + 1, p))
            weight[p, a] = Fraction(1 + a % 2, p + (p + 1) // 2)
    m = len(groups[0])
    probability = {e: w / m for e, w in weight.items() if e[0] in groups[0]}
    need(sum(probability.values()) == 1, "probabilidad de selección")
    scaled = {}
    for f, row in rows.items():
        others = [p for p in groups[0] if p != f[0]]
        # Calcular h por suma de incidencias, comprobarlo por intersecciones.
        risk = sum(weight[p, (x - 1) % p + 1] for x in row for p in others) / len(others)
        need(risk < 1, "supervivencia imposible")
        scaled[f] = weight[f] / (1 - risk)
        survival = sum(prob for e, prob in probability.items()
                       if e[0] != f[0] and rows[e].isdisjoint(row))
        ref = weight[f] * len(others) / m
        need(survival * scaled[f] == ref, "renormalización condicional de opciones")
        rounded = Fraction(scaled[f] * n**6 // 1, n**6)
        need(0 <= ref - survival * rounded < Fraction(1, n**6), "error del redondeo")
    checks = 0
    for group in groups:
        scale = Fraction(m, m - 1) if group == groups[0] else Fraction(1)
        for x in range(1, n + 1):
            options = [(p, (x - 1) % p + 1) for p in group]
            current = sum(weight[f] for f in options)
            expected = killed = 0
            for e, prob in probability.items():
                if x in rows[e]:
                    killed += prob
                    expected += prob * current
                else:
                    alive = [f for f in options if e[0] != f[0] and rows[e].isdisjoint(rows[f])]
                    expected += prob * scale * sum(scaled[f] for f in alive)
            need(expected == current * (1 + killed), "deriva del grado congelado")
            checks += 1
    print(f"opciones={len(rows)} ramas={len(probability)} grados={checks}")


def check_center():
    identities = windows = special_count = 0
    for n in range(4, 33):
        labels = primes(n)
        for y in range(1, n + 1):
            for j in range(1, 1 + min(y, n // y)):
                fixed = tuple(p for p in labels if y < p and p * j <= n)
                free = tuple(p for p in labels if p * j > n)
                for b in sorted({0, 1, (n + 1) // 2, n}):
                    smooth = {x for x in range(1, n + 1) if x != b and
                              all((x - b) % p for p in labels if p > y)}
                    holes = {x for x in range(1, n + 1) if all((x - b) % p for p in fixed)}
                    extra = sum(max(0, b - 1) // p + (n - b) // p for p in free)
                    need(len(holes) == len(smooth) + extra + int(b > 0 and not fixed),
                         f"obligaciones n={n}, b={b}, y={y}, J={j}")
                    identities += 1
    for n in (97, 164, 251, 430):
        b = (n + 1) // 2
        for m in (4, 6, 8, 10):
            radius = n // (4 * m)
            for p in primes(n):
                k = (n - 1) // p
                r = n - k * p
                special = 2 <= k < m and k % 2 == 0 and r <= 2 * radius - 2
                if special:
                    need(p * m > n and p > radius, "banda especial")
                    special_count += 1
                for a in range(1, p + 1):
                    outside = sum(abs(x - b) > radius for x in range(a, n + 1, p))
                    need(k + 1 - outside >= 2 * (radius // p) + special,
                         f"ventana n={n}, p={p}, a={a}")
                    windows += 1
    need(special_count > 0, "ensayo sin primos especiales")
    print(f"centros={identities} ventanas={windows} especiales={special_count}")


def check_profiles():
    n = 1009
    ps = select(n, str(3 * n // 4))
    width = 2 * len(ps) + 1
    ps = tuple(p for p in ps if p <= n - width)
    first = tuple(range(1, n // 2 + 1))
    enlarged = first + tuple(range(n - width + 1, n + 1))
    need(ps and n - width > n // 2, "franja de prueba vacía")
    for mult, pts in enumerate((first, enlarged), 1):
        lo, hi, classes = greedy(pts, ps)
        ref = sum(all((x - a) % p for p, a in classes.items()) for x in pts)
        need(ref == hi == lo == len(pts) - mult * len(ps), "huecos externos al soporte")
    comparisons = 0
    for n, j, y, b in ((8, 2, 2, 4), (13, 2, 2, 0), (15, 3, 3, 4),
                       (16, 3, 3, 0), (17, 3, 3, 1), (21, 3, 3, 10)):
        all_p = select(n, str(y))
        free = tuple(p for p in all_p if p * j > n)
        fixed = tuple(p for p in all_p if p * j <= n)
        pts = tuple(x for x in range(1, n + 1) if all((x - b) % p for p in fixed))
        low, high, _ = greedy(pts, free)
        relaxed_gain = relaxed(pts, free, center=b)
        need(relaxed_gain == relaxed(pts, free), "extender los bloques del centro")
        score = solve(n, free, 3, initial=pts)[0]
        direct = brute(n, pts, free)
        need(score == next(i for i, count in enumerate(direct) if count)
             and low <= max(0, len(pts) - len(free) - relaxed_gain) <= score <= high,
             f"frontera entera de n={n}")
        if n == 16:
            need(score == 7 and relaxed_gain == Fraction(11, 3), "brecha con centro en 16")
        comparisons += 1
    print(f"pares_extra={len(ps)} programas_con_centro={comparisons} "
          "n16 fracción=19/3 entero=7")


def check_patterns():
    counts = scaled = no_basis = 0
    for n, j, b in ((41, 5, 0), (59, 5, 30), (82, 6, 1), (86, 7, 47),
                    (103, 7, 37), (126, 8, 110)):
        fixed = tuple(p for p in primes(n) if p > j and p * j <= n)
        free = tuple(p for p in primes(n) if p * j > n)
        pts = tuple(x for x in range(1, n + 1) if all((x - b) % p for p in fixed))
        owners = {x: q for q in free for x in pts if (x - b) % q == 0}
        for p in free:
            for a in range(1, p + 1):
                if (a - b) % p == 0:
                    continue
                row = [x for x in range(a, n + 1, p) if x in pts]
                for size in range(2, len(row) + 1):
                    for block in combinations(row, size):
                        u = block[0] - b
                        indices = [(x - block[0]) // p for x in block]
                        divs = {i: abs(x - b) // owners[x] for i, x in zip(indices, block)
                                if x in owners}
                        active = [p] + [owners[x] for x in block if x in owners]
                        need(len(set(active)) == len(active), "una etiqueta repetida")
                        modulus = 1
                        for d in divs.values():
                            modulus = modulus * d // gcd(modulus, d)
                        c = next(c for c in range(modulus)
                                 if all((c + i) % d == 0 for i, d in divs.items()))
                        v, rem = divmod(u - c * p, modulus)
                        need(not rem, "la fila no está en su retículo")
                        forms = [(1, 0)]
                        for i, x in zip(indices, block):
                            d = divs.get(i, gcd(c + i, modulus))
                            a1, a2 = (c + i) // d, modulus // d
                            arg = abs(a1 * p + a2 * v)
                            need(gcd(a1, a2) == 1 and arg * d == abs(x - b),
                                 "forma no primitiva o distancia incorrecta")
                            if x in owners:
                                need(arg == owners[x], "etiqueta de obligación")
                            else:
                                need(all(arg % q for q in primes(n) if q > j),
                                     "el cociente del liso tiene un primo grande")
                                scaled += d > 1
                            forms.append((a1, a2))
                        dets = [abs(e * h - f * g) for (e, f), (g, h) in combinations(forms, 2)]
                        need(min(dets) >= 1, "formas proporcionales")
                        no_basis += min(dets) > 1
                        counts += 1
    need(scaled and counts and no_basis, "faltan distancias escaladas o pares de determinante grande")
    print(f"patrones={counts} lisos_escalados={scaled} sin_base_unimodular={no_basis}")


def check_activation():
    """Elección de retiros del §11 por enumeración de todas las posibilidades."""
    n, j, b = 27, 4, 0
    labels = tuple(p for p in primes(n) if p * j > n)
    pts = tuple(x for x in range(1, n + 1) if (x - b) % 5)
    owners = {x: p for p in labels for x in pts if (x - b) % p == 0}
    vertices = {("p", p): p for p in labels}
    vertices.update({("x", x): owners.get(x) for x in pts})
    own_size = {p: sum(q == p for q in owners.values()) for p in labels}
    prob = {p: Fraction(i + 1, len(labels) + 1) if own_size[p] >= 2 else Fraction(1)
            for i, p in enumerate(labels)}
    entries = []
    for p in labels:
        for i in range(2, j + 1):
            for block in combinations(pts, i):
                if (block[0] - b) % p and all((x - block[0]) % p == 0 for x in block):
                    nodes = (("p", p),) + tuple(("x", x) for x in block)
                    tags = frozenset(vertices[x] for x in nodes if vertices[x] is not None)
                    entries.append((nodes, tags, i - 1))
    # Solución admisible con masas positivas y aparición de varios titulares.
    factor = min(prob.values()) / (2 * len(entries))
    weights = [factor * (1 + i % 2) for i in range(len(entries))]
    ratios = [w / prod(prob[p] for p in tags) for w, (_, tags, _) in zip(weights, entries)]
    expected = sum(w * c for w, (_, _, c) in zip(weights, entries))
    expected += sum((1 - prob[p]) * max(0, own_size[p] - 1) for p in labels)
    mu = {v: sum(w for w, (row, _, _) in zip(weights, entries) if v in row) /
          (prob[p] if p else 1) for v, p in vertices.items()}
    varying = tuple(p for p in labels if prob[p] < 1)
    need(max(mu.values()) <= 1 and len(varying) >= 2, "pocas selecciones independientes")
    need(any(len(tags & set(varying)) >= 2 for _, tags, _ in entries),
         "faltan dependencias entre selecciones")
    mean = variance = 0
    for data in product((False, True), repeat=len(varying)):
        active = {p for p in labels if prob[p] == 1}
        active.update(p for p, bit in zip(varying, data) if bit)
        chance = prod(prob[p] if p in active else 1 - prob[p] for p in labels)
        degree = {v: 0 for v in vertices}
        value = sum(max(0, own_size[p] - 1) for p in labels if p not in active)
        for w, (row, tags, c) in zip(ratios, entries):
            if tags <= active:
                value += w * c
                for v in row:
                    degree[v] += w
        mean += chance * value
        for v, p in vertices.items():
            ref = mu[v] if p is None or p in active else 0
            variance += chance * (degree[v] - ref)**2
    # Segundo momento por parejas de filas y etiquetas compartidas.
    cross = 0
    for w, (row, tags, _) in zip(ratios, entries):
        for z, (other, second, _) in zip(ratios, entries):
            cross += w * z * len(set(row) & set(other)) * prod(prob[p] for p in tags | second)
    cross -= sum(mu[v]**2 * (prob[p] if p else 1) for v, p in vertices.items())
    need(mean == expected and cross == variance and cross > 0, "peso o varianza de los retiros")
    print(f"retiros={2**len(varying)} filas={len(entries)} varianza={variance}")


def check_residues():
    patterns = samples = diluted = 0
    for k, mod in ((3, 36), (4, 72)):
        for s in range(mod):
            # Ensayar todo el sistema de índices y declarar uno liso a la fuerza.
            idx = range(k)
            spec = {i: gcd(s + i, mod) for i in idx}
            obligations = {i: g for i, g in spec.items() if g < k and i != (s + 1) % k}
            big = 1
            for d in obligations.values():
                big = big * d // gcd(big, d)
            c = s % big
            divs = {i: obligations.get(i, gcd(c + i, big)) for i in idx}
            multiplicities = {i: {} for i in idx}
            units = [a for a in range(mod * big) if gcd(a, mod * big) == 1]
            for p in units:
                for t in range(s, mod * big, mod):
                    v = ((t - c) * p // big) % mod
                    for i in idx:
                        d = divs[i]
                        x = (c + i) * (p % mod) + big * v
                        a = (x // d) % mod if i in obligations else x % (mod * d)
                        hist = multiplicities[i]
                        hist[a] = hist.get(a, 0) + 1
                    samples += 1
            for i, hist in multiplicities.items():
                if i in obligations:
                    ref = {a for a in range(mod) if gcd(a, mod) == 1}
                else:
                    ref = {a for a in range(mod * divs[i]) if gcd(a, mod) == spec[i]}
                need(set(hist) == ref and len(set(hist.values())) == 1,
                     f"marginal de residuo k={k}, s={s}, i={i}")
            patterns += 1
    # Si s=2 se deja fijo al pasar de módulo 36 a 72, solo se ve media fibra.
    missing = {x for x in range(72) if gcd(x, 36) == 4}
    no_lift = {4 * p % 72 for p in range(72) if gcd(p, 72) == 1}
    need(no_lift < missing and len(missing) == 2 * len(no_lift), "levantamiento innecesario")
    for r in (4, 5, 6, 8, 11, 16):
        eps = Fraction(1, r)
        for i in range(2 * r * r, r**3 - 2 * r * r + 1):
            x = Fraction(i, r**3)
            for y in (x - eps**3, x + eps**3):
                upper = (1 + eps) * min(x, y)
                lower = (1 - eps) * max(x, y)
                overlap = max(0, upper - lower)
                distance = 2 - overlap / (eps * max(x, y))
                need(0 <= distance <= 4 * eps, f"distancia entre proyecciones R={r}")
                diluted += 1
    print(f"residuos={patterns} levantamientos={samples} dilataciones={diluted}")


def check_parity():
    cases = 0
    for n in range(7, 51):
        for b in sorted({0, 1, n // 5, n // 2, n - 1, n}):
            for p in primes(n):
                if p == 2:
                    continue
                k = n // p
                max_odd = max(sum((x - b) % 2 for x in range(a, n + 1, p))
                              for a in range(1, p + 1))
                duties = sum((x - b) % 2 for x in range(1, n + 1) if (x - b) % p == 0)
                # El lado largo contiene max(b-1,n-b) distancias positivas.
                length = max(b - 1, n - b)
                lost = k - length // p
                need(max_odd <= (k + 2) // 2 and max_odd - duties <= (k % 2 == 0) + lost,
                     f"paridad n={n}, b={b}, p={p}")
                cases += 1
    t = Fraction(4, 5)
    margin = Fraction(1, 2) + t * Fraction(1, 4) - Fraction(2, 3)
    need(margin == Fraction(1, 30) and t * Fraction(3, 4) < Fraction(2, 3),
         "margen de las parejas del centro")
    print(f"paridad={cases} margen={margin}")


def check_collision(disable_filter):
    points, labels = (1, 2, 3, 4), (2, 3)
    groups = menus(points, labels)
    raw = evaluate(groups, [1] * 4, 2, 4)
    need(raw == 2, "faltan opciones con colisión")
    score = raw if disable_filter else filtered(points, groups, 2, 4)
    direct = brute(4, points, labels)[0]
    need(bool(score) == bool(direct),
         f"n=4, dos bloques comparten un punto. Candidatos={score}, coberturas={direct}")


def controls():
    check_collision(False)
    check_small()
    check_arbitrary()
    check_filter()
    check_81()
    check_high()
    check_update()
    check_center()
    check_profiles()
    check_patterns()
    check_activation()
    check_residues()
    check_parity()
    yes = solve(71, select(71, "2"), 3, 0)
    no = solve(71, select(71, "3"), 14, 0)
    need(yes is not None and no is None, "frontera de 71")
    print("n71 corte2=sí corte3=no")
    print("CONTROL_OK")


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--resolver", nargs=2, metavar=("N", "CORTE"),
                      help="Corte inferior y entero o exponente r/s")
    parser.add_argument("--umbral", type=int, help="Si se omite, obtener el mínimo")
    parser.add_argument("--k", type=int, help="Prefijo definido por p K <= n")
    residual = parser.add_mutually_exclusive_group()
    residual.add_argument("--huecos", help="Solo los puntos indicados, separados por comas")
    residual.add_argument("--centro", nargs=2, metavar=("B", "J"), type=int,
                          help="Fijar las clases por B si p J <= n")
    variant = parser.add_mutually_exclusive_group()
    variant.add_argument("--perfil", action="store_true", help="Dar cotas por elección ávida")
    variant.add_argument("--relajacion", action="store_true",
                         help="Resolver solo la relajación racional sobre bloques pequeños")
    args = parser.parse_args()
    if args.self_test:
        check_collision(True)
        raise SystemExit(1)
    if args.resolver is None:
        controls()
        return
    n, cut = args.resolver
    n = int(n)
    k = args.k if args.k is not None else max(1, (n.bit_length() - 1) //
                                               (2 if args.umbral is None else 1))
    if n < 2 or k < 1 or (args.umbral is not None and not 0 <= args.umbral <= n):
        parser.error("Se requiere n >= 2, K >= 1 y umbral entre 0 y n")
    if (args.perfil or args.relajacion) and args.umbral is not None:
        parser.error("--umbral requiere el modo exacto")
    labels = select(n, cut)
    initial = tuple(range(1, n + 1))
    fixed = {}
    if args.huecos is not None:
        initial = tuple(map(int, args.huecos.split(","))) if args.huecos else ()
        if len(set(initial)) != len(initial) or any(x < 1 or x > n for x in initial):
            parser.error("Se requieren puntos distintos de 1 a n")
    if args.centro is not None:
        center, j = args.centro
        if not (0 <= center <= n and j >= 1):
            parser.error("Se requiere 0 <= B <= n y J >= 1")
        fixed = {p: center % p for p in labels if p * j <= n}
        labels = tuple(p for p in labels if p not in fixed)
        initial = tuple(x for x in initial if all((x - center) % p for p in fixed))
    if args.perfil:
        lower, upper, classes = greedy(initial, labels)
        print(f"huecos_en=[{lower},{upper}] clases={sorted((fixed | classes).items())}")
        return
    if args.relajacion:
        score = relaxed(initial, labels)
        bound = max(0, len(initial) - len(labels) - score)
        print(f"ganancia_fraccionaria={score} huecos_fraccionarios={bound}")
        return
    answer = high_certificate(n, labels) if len(initial) == n else None
    if answer is None:
        answer = solve(n, labels, k, args.umbral, initial)
    elif args.umbral is not None and answer[0] > args.umbral:
        answer = None
    if answer is None:
        print("Sin solución para el umbral dado.")
    else:
        holes, classes = answer
        print(f"huecos={holes} clases={sorted((fixed | classes).items())}")


if __name__ == "__main__":
    main()
