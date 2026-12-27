"""B-178. Comprobaciones independientes con enteros y fracciones."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def mass(primes):
    return sum((F(1, p) for p in primes), F())


def band(n):
    def prime(p):
        return all(p % k for k in range(2, p))

    return tuple(p for p in range(2, n + 1)
                 if n**37 < p**100 and p**200 <= n**99 and prime(p))


def table(n, primes):
    # Cada máscara registra las posiciones de [1,n] que aciertan.
    return {p: [sum(1 << x for x in range(1, n + 1) if x % p == z)
                for z in range(p)] for p in primes}


def levels(rows):
    # Filas que pueden ser vacías. top[j-1] indica un grado de al menos j.
    top = [0] * len(rows)
    for i, mask in enumerate(rows):
        for j in range(i, 0, -1):
            top[j] |= top[j - 1] & mask
        top[0] |= mask
    return top


def fixed_vs_adaptive(fake):
    n, d = 500, 222
    primes = band(n)
    check(primes == (11, 13, 17, 19), "banda", primes)
    # alpha=n^(-1/300), m_p=p-1, s_P < 0,3 alpha.
    check(all((p - 1)**300 * n < p**300 for p in primes), "menús")
    check(n * (F(10, 3) * mass(primes))**300 < 1, "masa admisible")
    check((2 * d)**100 < n**99 < (3 * d)**100, "umbral B")
    removed = sum((n + p - 1) // p for p in primes)
    check(removed == 142 < n, "clases ausentes")
    # Tres ternas distintas con centros separados deberían dar una relación.
    tests = 0
    for p, q, r, s in permutations(primes):
        for a in range(q, (n - 1) // p + 1, q):
            for b in range(r, (n - 1) // p - a + 1, r):
                tests += 1
                check((a + b) % s, "tres puntos triples", p, q, r, s, a, b)
    rows = table(n, primes)
    count = common = legal = 0
    q = primes[-1]
    for prefix in product(*([0] + rows[p] for p in primes[:-1])):
        u1, u2, u3 = levels(prefix)
        check(u3.bit_count() <= 1, "punto triple único")
        for p, actual in zip(primes[:-1], prefix):
            detected = [a for a in rows[p] if 2*p*(a & u1).bit_count() > n]
            check(detected == ([actual] if actual else []), "acceso por la unión")
        forbidden = (u3.bit_length() - 1) % q if u3 else 0
        for z, row in enumerate(rows[q] + [0]):
            count += 1
            total = (u3 | (row & u2)).bit_count() + 2 * (u3 & row).bit_count()
            common += bool(u3 & row)
            check((total >= 3) == bool(u3 & row), "B y punto cuádruple")
            if z != forbidden:
                legal += 1
                check(total <= 2, "menú adaptativo", z, total)
    check((count, common, legal) == (60480, 500, 57456), "recorrido")
    if fake:
        check(removed >= n, "congelar los menús evitaría todo punto cuádruple",
              removed, n)
    return count, legal, tests


def finite_union():
    n = 599
    primes = band(n)
    check(primes == (11, 13, 17, 19, 23), "banda de las muestras")
    rows = table(n, primes)
    count = 0
    for parent in product(*([0] + rows[p] for p in primes[:3])):
        count += 1
        union, at_least_two, at_least_three = levels(parent)
        covered = union.bit_count()
        active = [p for p, row in zip(primes, parent) if row]
        r = mass(active)
        w = sum(a.bit_count() for a in parent) - covered
        pairs = sum((a & b).bit_count() for a, b in combinations(parent, 2))
        check(pairs - w == at_least_three.bit_count(), "pares y B")
        check(w == at_least_two.bit_count() + at_least_three.bit_count(),
              "exceso")
        check(abs(w + covered - n * r) <= len(active), "redondeo de filas")
        check(abs(2 * pairs - n * (r*r - sum(F(1, p*p) for p in active)))
              <= len(active) * (len(active) - 1), "redondeo de parejas")
        tests = F()
        batch = []
        for i, p in enumerate(primes):
            hits = [(union & row).bit_count() for row in rows[p]]
            reconstructed = [row for row, h in zip(rows[p], hits) if 2*p*h > n]
            expected = [parent[i]] if i < 3 and parent[i] else []
            check(reconstructed == expected, "reconstrucción", p)
            gaps = [abs(p * h - covered) for h in hits]
            tests += F(sum(a*a for a in gaps), p)
            if i < 3:
                continue
            order = sorted(range(p), key=gaps.__getitem__)
            m = (9 * p) // 10
            radius = gaps[order[m - 1]]
            check((p - m + 1) * radius**2 <= sum(a*a for a in gaps),
                  "política centrada")
            check(sorted(hits)[-m] >= min(hits[z] for z in order[:m]),
                  "política de choque máximo")
            batch.append(rows[p][order[m - 1]])
        check(tests <= (n + 3*max(primes)**2)*covered, "criba")
        a, b = batch
        new_union = union | a | b
        increase = covered + a.bit_count() + b.bit_count() - new_union.bit_count()
        overlap = (union & a).bit_count() + (union & b).bit_count()
        check(increase == overlap + (a & b & ~union).bit_count(),
              "incremento exacto por lote")
    return count


def sample_words():
    n = 599
    *prefix, q = band(n)
    R = mass(prefix)
    count = failures = 0
    for answers in ((1, 1, 1, 1), (0, 0, 0, 0), (3, 4, None, 2),
                    (1, 1, None, None), (None, None, 3, None), (None,)*4):
        labels = {p: z for p, z in zip(prefix, answers) if z is not None}
        points = {x: [p for p, z in labels.items() if x % p == z]
                  for x in range(1, n + 1)}
        points = {x: ps for x, ps in points.items() if len(ps) >= 2}
        excess = [sum(len(ps)-1 for x, ps in points.items() if x % q == z)
                  for z in range(q)]
        low = [sum(len(ps) == 2 for x, ps in points.items() if x % q == z)
               for z in range(q)]
        true_pairs = sum(comb(len(ps), 2) for ps in points.values())
        denominator = mass_weight = F()
        expected = [F()] * q
        truncated = [F()] * q
        for word in product(prefix, repeat=4):
            count += 1
            weight = 1 / (R**4 * prod(word))
            denominator += weight
            # Acumulación de puntuaciones sin el factor q/n.
            h = [F()] * q
            divided = h.copy()
            trimmed = h.copy()
            for x, ps in points.items():
                entry = (R**2 / 4) * sum(a*b for a, b in product(word[:2], word[2:])
                                          if a != b and a in ps and b in ps)
                h[x % q] += entry/2
                divided[x % q] += entry/len(ps)
                if len(ps) == 2:
                    trimmed[x % q] += entry/2
            mass_weight += weight * sum(h)
            for z in range(q):
                check(divided[z] <= h[z], "cota por H")
                expected[z] += weight * divided[z]
                truncated[z] += weight * trimmed[z]
            if max(abs(x-y) for x, y in zip(divided, excess)) * q * 71 > 2*n:
                failures += 1
            # En la palabra constante el error medio pasa, el de una clase falla.
            if answers == (1, 1, None, None) and word == (11,)*4:
                check(sum(h) == 0 and true_pairs * 71 < 2*n, "media compatible")
                check(excess[1] * q * 71 > 2*n, "fallo en la clase 1")
        check(denominator == 1 and mass_weight == true_pairs, "media de H")
        check(expected == excess and truncated == low, "dos núcleos")
    check(0 < failures < count, "pruebas adversas de las palabras")
    return count, failures


def incremental():
    n = 599
    old, block, q = (11, 13), (17, 19), 23
    cases = 0
    for a, b in product(range(41), repeat=2):
        inc = max(a + b - 1, 0) - max(a - 1, 0)
        pairs = a*b + comb(b, 2)
        c = F(inc, pairs or 1)
        check(0 <= c <= 1 and c*a <= 1 and c*b <= 2 and c*pairs == inc,
              "peso de actualización", a, b)
    for answers in product((None, 0, 1), repeat=4):
        responses = dict(zip(old+block, answers))
        actual = []
        for x in range(1, n + 1):
            y = {p for p, z in responses.items() if x % p == z}
            if len(y) >= 2 and y.intersection(block):
                a, b = len(y.intersection(old)), len(y.intersection(block))
                inc = a+b-1 - max(a-1, 0)
                c = F(inc, a*b + comb(b, 2))
                actual.append((x % q, y, inc, c))
        # R incluye omisiones. Listas de longitud uno, independientes entre núcleos.
        A, B = mass(old), mass(block)
        observed, target = [F()] * q, [0] * q
        for z, _, inc, _ in actual:
            target[z] += inc
        for p, b, d, e in product(old, block, block, block):
            cases += 1
            probability = 1 / (A * B**3 * p*b*d*e)
            for z, y, _, c in actual:
                raw = A*B*p*b*(p in y and b in y)
                raw += B*B*d*e*(d in y and e in y and d != e)/2
                observed[z] += probability * c * raw
        check(observed == target, "esperanza del incremento")
    return cases


def revisions():
    # Unidad de masa tau/4. Cada lote suma entre 0 y 4 unidades y
    # la estimación de masa pendiente puede errar en una unidad.
    states = {(0, 0, 0)}
    tests = 0
    for _ in range(12):
        following = set()
        for total, pending, count in states:
            for step, error in product(range(5), (-1, 0, 1)):
                tests += 1
                check(pending <= 5, "retardo de actualización")
                closed = pending + step + error >= 4
                new = total + step
                left = 0 if closed else pending + step
                updates = count + int(closed)
                if closed:
                    check(pending + step >= 3, "renovación prematura")
                check(3 * updates <= new - left and left <= 5,
                      "coste de renovaciones")
                following.add((new, left, updates))
        states = following
    return tests


def laplace():
    # Dos listas de longitud 2 y un núcleo de tamaño 2 por 2. El tope de las
    # medias de fila y de las columnas muestreadas en G será 4, L=8.
    # Probamos E[1_G exp(-theta V)] <= exp(-theta (1-1/L) d) mediante
    # 1-x+x²/2 arriba y 1-x abajo, promediando sobre los 16 sorteos.
    rows, cols = (F(1, 7), F(6, 7)), (F(1, 3), F(2, 3))
    tests = discarded = 0
    theta = F(1, 16)
    for kernel in product((0, 1, 2, 8), repeat=4):
        matrix = (kernel[:2], kernel[2:])
        means = [sum(w*x for w, x in zip(cols, row)) for row in matrix]
        other = [sum(w*x for w, x in zip(rows, col)) for col in zip(*matrix)]
        if max(means + other) > 4:
            continue
        tests += 1
        d = sum(w*x for w, x in zip(rows, means))
        bound = 0
        for a, b in product((0, 1), repeat=2):
            values = [F(x+y, 2) for x, y in zip(matrix[a], matrix[b])]
            if max(values) > 4:
                discarded += 1
                continue
            for i, j in product((0, 1), repeat=2):
                x = theta * (values[i]+values[j])/2
                bound += rows[a]*rows[b]*cols[i]*cols[j]*(1-x+x*x/2)
        check(bound <= 1-theta*F(7, 8)*d, "Laplace en dos etapas", kernel)
    check(discarded, "deben aparecer columnas excepcionales")
    return tests


def scales():
    u, v, h = F(37, 100), F(99, 200), F(1, 300)
    # h es el exponente positivo de 1/alpha.
    base = (3*v - 1) / 2
    check(2*v - 1 == -3*h and 2*v < 1 and 3*u > 1, "banda")
    check(min(F(1, 50), (u-F(1, 50))/2, u) > 3*h, "error al agrupar")
    check(base > 6*h and base + 2*h == F(299, 1200)
          and base + 3*h == F(101, 400), "muestra y Chebyshev")
    check(222 * F(3, 10)**3 / 6 == F(999, 1000), "margen de d0")
    check(base+h/2 == F(293, 1200) and base+3*h/2 == F(297, 1200)
          and 6*h < base, "coste de las actualizaciones")
    beta, a = F(149, 1000), u+F(398, 8000)
    check(2*beta < u and 3*a-1-beta == F(441, 4000), "etiquetas reveladas")
    # Si L=71, estas cotas racionales certifican 70 < 10 ln(1198) < 71.
    for x, lower in ((F(7), False), (F(71, 10), True)):
        term = total = F(1)
        for i in range(1, 41):
            term *= x / i
            total += term
        upper = total + term*x/(41-x)
        check(total > 1198 if lower else upper < 1198, "valor de L")


# En lugar de desarrollar los 1001 logaritmos desde el origen,
# encerramos cada incremento con la serie alternada de log(1+1/h).
SCALE = 10**30


def recurrence(batches, beta):
    start = F(37*8*batches, 100)
    check(start.denominator == 1, "malla entera")
    start = int(start)
    limit = (1 + 2*beta)*8*batches
    lower_r = [0]
    upper_r = [0]
    lower_c = [0]
    upper_c = [0]
    usable = 0
    for j in range(1, batches+1):
        den = start + j - 1
        even = sum(F((-1)**(i-1), i*den**i) for i in range(1, 9))
        odd = even + F(1, 9*den**9)
        low = int(SCALE*even)
        high = -((-SCALE*odd)//1)
        lower_r.append(lower_r[-1]+low)
        upper_r.append(upper_r[-1]+high)
        # Recorremos el borde de la región admisible. Sin usar k_j como oráculo.
        usable = min(j-1, usable+1)
        while 3*start + j + 2*usable > limit:
            usable -= 1
        k = usable
        check(0 <= k < j and (k == j-1 or 3*start+j+2*k+2 > limit),
              "borde del prefijo", j)
        if batches == 1000 and beta == F(149, 1000):
            check(k == min(j-1, (1504-j)//2), "índice del autor", j)
        a, b = lower_r[k], upper_r[k]
        factor_lo = SCALE * (a + 9*lower_c[k]) - 5*b*b
        factor_hi = SCALE * (b + 9*upper_c[k]) - 5*a*a
        check(0 <= factor_lo <= factor_hi and 0 < low <= high, "signos", j)
        lower_c.append(lower_c[-1] + (low * factor_lo)//SCALE**2)
        upper_c.append(upper_c[-1] - ((-high * factor_hi)//SCALE**2))
    check(upper_c[-1]-lower_c[-1] < SCALE//10**24, "intervalo c")
    lo, hi = F(lower_c[-1], SCALE), F(upper_c[-1], SCALE)
    s = F(upper_r[-1], SCALE)
    goal = s - 1 + F(74, 99) - F(9, 700)
    check(s < F(3, 10) and goal < F(2575, 100000), "criterio")
    check(lo > goal, "ventaja 9/700", batches)
    if batches == 1000:
        check(lo >= F(25852823089327943, 10**18) > F(2585, 100000)
              > goal+F(1, 10000), "certificación original")
    else:
        check(lo > goal+F(1, 100000), "variante con más lotes")
    check(int(lo*10**18) == int(hi*10**18), "dígitos c")
    return int(lo*10**18)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count, legal, relations = fixed_vs_adaptive(args.self_test)
    union = finite_union()
    words, failures = sample_words()
    pairs = incremental()
    updates = revisions()
    mgf = laplace()
    scales()
    result = recurrence(1000, F(149, 1000))
    extra = recurrence(5000, F(148, 1000))
    print("CONTROL_OK", f"elecciones={count}", f"legales={legal}",
          f"relaciones={relations}", f"uniones={union}", f"palabras={words}",
          f"fallos_previstos={failures}", f"incrementos={pairs}",
          f"renovaciones={updates}", f"laplace={mgf}",
          f"c1000_1e18={result}", f"c5000_1e18={extra}")


if __name__ == "__main__":
    main()
