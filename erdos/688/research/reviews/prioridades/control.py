"""B-166. Auditoría independiente de los ensayos con prioridades. Solo enteros y fracciones."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, isqrt, lcm, prod


def require(ok, *detail):
    if not ok:
        print("VIOLATION:", *detail)
        raise SystemExit(10)


N = 185
P = (13, 7, 11)  # Orden de revelación deliberadamente distinto del creciente.


def raw_losses():
    in_band = [p for p in range(2, isqrt(N) + 1)
               if N**37 < p**100 and p**200 <= N**99
               and all(p % j for j in range(2, isqrt(p) + 1))]
    require(in_band == sorted(P), "banda del ensayo")
    rows = [[sum(1 << x for x in range(1, N + 1) if x % p == z)
             for z in range(p)] for p in P]
    table = {}
    for z in product(*(range(p) for p in P)):
        a, b, c = (r[i] for r, i in zip(rows, z))
        table[z] = sum(v.bit_count() for v in (a, b, c)) - (a | b | c).bit_count()
    return table


def selection(false_equality):
    # Optimización posterior, seguida del cálculo exacto de la martingala de Doob.
    costs = raw_losses()
    offers = [list(combinations(range(p), p // 5)) for p in P]
    values = [min(costs[z] for z in product(*menus)) for menus in product(*offers)]
    count, total = len(values), sum(values)
    adaptive = Q(total, N * count)
    variance = Q(sum(v*v for v in values), count) - Q(total, count)**2
    energy, scale = Q(), 1
    for p, menus in reversed(list(zip(P, offers))):
        width = len(menus)
        grouped = [values[i:i+width] for i in range(0, len(values), width)]
        sums = list(map(sum, grouped))
        # Cada valor es la suma sobre "scale" sufijos posibles.
        bound = 2*((N + p - 1) // p)*scale
        require(all(max(g) - min(g) <= bound for g in grouped), "sensibilidad", p)
        square = sum((width*v - t)**2 for g, t in zip(grouped, sums) for v in g)
        scale *= width
        energy += Q(square, len(values)*scale**2)
        values = sums
    require(values == [total] and scale == count and variance == energy > 0,
            "incrementos ortogonales")
    # Aplicación de los tres núcleos de §2 por separado a toda la tabla de costes.
    den = 1
    for j, p in enumerate(P):
        m = p // 5
        kernel = [m*(p-1)] + [p-m]*(p-1)
        require(sum(kernel) == p*(p-1), "núcleo estocástico")
        costs = {z: sum(costs[z[:j]+(i,)+z[j+1:]]*kernel[(i-z[j]) % p]
                        for i in range(p)) for z in costs}
        den *= p*(p-1)
    prior = Q(min(costs.values()), N*den)
    require((adaptive, prior) == (Q(48809, 1851850), Q(110543, 3703700)),
            "medias exactas", adaptive, prior)
    if false_equality:
        require(adaptive == prior, "intercambio de mínimo y conservación", adaptive, prior)
    require(adaptive < prior, "ventaja de elegir tras el sorteo")
    return count


def by_groups():
    # Empates uniformes dentro de un grupo y ausencia de reposición entre grupos.
    cases = 0
    for p in P:
        m = p // 3
        for r in range(1, 5):
            weight = lcm(*range(1, r+1))
            end = (p // r)*r
            tally = [0]*end
            for menu in combinations(range(p), m):
                i = (menu[0] // r)*r
                if i < end:
                    chosen = [z for z in menu if z < i+r]
                    for z in chosen:
                        tally[z] += weight // len(chosen)
            for i in range(0, end, r):
                target = weight*(comb(p-i, m)-comb(p-i-r, m))
                require(all(r*x == target for x in tally[i:i+r]), "prioridad de grupo", p, r, i)
                cases += 1
    return cases


def translation_bound():
    # H es exactamente suelo(n^(199/200)). El mismo perfil se traslada en todas las filas.
    h = max(i for i in range(1, N) if i**200 <= N**199)
    s = sum(Q(1, p) for p in P)
    denom, numer = s.denominator, s.numerator
    centered = {x: denom*sum((x-2) % p == 0 for p in P) - numer
                for x in range(2-h, N+1)}
    rows = [[centered[x-shift] for x in range(1, N+1)] for shift in range(h)]
    scale = N*denom**2
    # Términos de primos distintos, redondeo de la media y diagonal aritmética.
    radius = Q(len(P)*(len(P)-1), N) + 2*s*len(P)/N
    bounds = []
    for gap in range(h):
        diag = sum((Q(1, p) + Q(1, N) for p in P if gap % p == 0), Q())
        diag += sum(Q(1, p*p) for p in P)
        bounds.append(scale*(radius + diag))
    count, gram = 0, 0
    for i, a in enumerate(rows):
        for j in range(i+1):
            inner = sum(x*y for x, y in zip(a, rows[j]))
            require(abs(inner) <= bounds[i-j], "Gram de las traslaciones", i, j)
            gram += abs(inner) * (1 if i == j else 2)
            count += 1
    # Una función de prueba depende de otras traslaciones. La segunda depende de todas.
    tests = ([int(x > 0 and y < 0) for x, y in zip(rows[1], rows[-1])],
             [1 if sum(col) >= 0 else -1 for col in zip(*rows)])
    for f in tests:
        signed = sum(abs(sum(u*v for u, v in zip(f, row))) for row in rows)
        require(signed**2 <= sum(v*v for v in f)*gram, "desigualdad de signos")
    return count


def shifts_and_menus():
    # Tres perfiles, desplazamientos comunes a los tres primos.
    # Se calcula la probabilidad real del átomo cero y su remplazo por factores.
    shifts = range(8)
    profiles = ((0, 0, 0), (1, 3, 2), (4, 7, 8))
    # a_j = (1/3)(2/3)^j. Los pesos enteros tienen denominador 27.
    weights, unit = (9, 6, 4), 27
    offers = [list(combinations(range(p), p//3)) for p in P]
    levels = [len(m)*(p//3) for p, m in zip(P, offers)]
    total_scale = prod(levels)
    geom_scale = unit**(len(P)*len(profiles))
    geom = {}
    for j, profile in enumerate(profiles):
        for h in shifts:
            def factor(x):
                return prod(unit-weights[j] if (x-h) % p == z else unit
                            for p, z in zip(P, profile))
            geom[j, h] = [factor(x) for x in range(1, N+1)]
    count, collisions, aggregate = 0, 0, 0
    for hs in product(shifts, repeat=3):
        nohit, bad, charge = [], False, Q()
        for i, p in enumerate(P):
            m = p//3
            proposed = [(z[i]+h) % p for z, h in zip(profiles, hs)]
            freq = [0]*p
            for menu in offers[i]:
                for z in proposed:
                    if z in menu:
                        freq[z] += m
                        break
                else:
                    for z in menu:
                        freq[z] += 1
            require(sum(freq) == levels[i], "relleno normalizado")
            nohit.append([levels[i]-v for v in freq])
            if len(set(proposed)) < len(proposed):
                bad = True
                # Se paga una fila real y la suma de las filas geométricas ponderadas.
                cost = 1 + Q(sum(weights), unit)
            else:
                mismatch = sum(abs(Q(m, p-j)-Q(1, 3)) for j in range(3))
                cost = 2*(mismatch + Q(8, 27))
            charge += cost * ((N+p-1)//p)
        actual = sum(prod(row[x % p] for row, p in zip(nohit, P)) for x in range(1, N+1))
        model = sum(prod(t) for t in zip(*(geom[j, h] for j, h in enumerate(hs))))
        require(abs(Q(actual, total_scale) - Q(model, geom_scale)) <= charge,
                "coste conjunto de sustitución", hs)
        aggregate += model
        count += 1
        collisions += int(bad)
    factored = sum(prod(sum(geom[j, h][x] for h in shifts) for j in range(3))
                   for x in range(N))
    require(aggregate == factored and 0 < collisions < count, "producto medio")
    return count, collisions


def thinning():
    # Cuenta los subconjuntos retenidos directamente, incluidos el vacío y los singletes.
    count = 0
    for d in range(10):
        for t in (Q(1, 7), Q(3, 5), Q(1)):
            rem, saved = Q(), Q()
            for mask in range(1 << d):
                keep = [i for i in range(d) if mask & (1 << i)]
                prob = t**len(keep)*(1-t)**(d-len(keep))
                rem += prob*len(keep[1:])
                saved += prob*comb(len(keep[1:]), 2)
                count += 1
            g = max(0, d-1)
            require(rem == (1-t)**d-1+t*d and rem+saved == t*t*comb(d, 2),
                    "partición de parejas", d, t)
            require(t*t*g <= rem <= t*g and saved >= t**3*(comb(d, 2)-g), "signo")
    return count


def factorial_tail():
    # Masa θ s² del momento factorial en d=k, el resto en d=2.
    s = Q(2, 7)
    count = 0
    for alpha in (Q(1, 8), Q(1, 2), Q(2, 3)):
        q = 1-alpha
        power = [Q()] + [alpha**j/(1-q**j) for j in range(1, 201)]
        require(power[1] == 1 and power[2] == alpha/(2-alpha), "serie geométrica")
        for k in (3, 4, 10, 30, 200):
            # Suma infinita de Delta por desarrollo binomial exacto, sin cortar las prioridades.
            delta = sum((-1)**(j+1)*comb(k, j)*power[j] for j in range(3, k+1))
            for theta in (Q(), Q(1, 3), Q(1)):
                tail = theta*s*s
                law = {2: (1-theta)*s*s/2, k: tail/(k*(k-1))}
                law[1] = s - sum(i*x for i, x in law.items())
                law[0] = 1-sum(law.values())
                require(min(law.values()) >= 0 and
                        sum(i*(i-1)*x for i, x in law.items()) == s*s, "dos momentos")
                value = delta*law[k]
                require(tail*(power[2]/2-Q(1, k)) <= value <= tail*power[2]/2,
                        "cola del segundo momento")
                require(0 <= value <= law[k]*comb(k, 3)*power[3], "cota con grado fijo")
                if theta == 1 and alpha == Q(1, 8):
                    if k == 4:
                        require(value < alpha*s*s/10, "pico fijo")
                    if k == 200:
                        require(value > alpha*s*s/5, "pico grande")
                count += 1
    return count


def slopes():
    # En (21b) los coeficientes del cociente se obtienen cancelando el cero simple.
    # Se calculan con productos de polinomios en alpha, no con derivadas numéricas.
    def one_minus_q(r):
        return [0]+[(-1)**(j+1)*comb(r, j) for j in range(1, r+1)]

    def multiply(x, y):
        out = [0]*(len(x)+len(y)-1)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                out[i+j] += a*b
        return out

    pairs = {}
    count = 0
    for k in (2, 3):
        for rs in product(range(1, 6), repeat=k):
            numerator = [1]
            for r in rs:
                numerator = multiply(numerator, one_minus_q(r))
            denominator = one_minus_q(sum(rs))
            coeff = Q(numerator[k], denominator[1])
            require(not any(numerator[:k]) and coeff == Q(prod(rs), sum(rs)), "orden", rs)
            if k == 2:
                pairs[rs] = coeff
            count += 1
    s = Q(2, 7)
    for eta in (Q(), s/4, s/2, s):
        masses = {1: s-eta, 2: eta}
        coefficient = sum(x*y*pairs[r, l] for r, x in masses.items()
                          for l, y in masses.items())/2
        require(coefficient == s*s/4 + s*eta/6 + eta*eta/12, "dos perfiles")
    return count


def exp_part(x, k):
    return sum(x**j/factorial(j) for j in range(k+1))


def signs_and_margins():
    s, a = Q(2, 7), Q(1, 3)
    z0 = s*s/2-s**3/6
    w = z0 + s**4/36
    r = s*s/2-w
    law = [1-s+w, s-s*s+3*r, s*s/2-3*r, r]
    require(min(law) > 0 and sum(law) == 1 and sum(j*x for j, x in enumerate(law)) == s
            and sum(j*(j-1)*x for j, x in enumerate(law)) == s*s, "ley de signo inverso")
    require(w < s-1+exp_part(-s, 5) and
            sum(x*(1-a)**j for j, x in enumerate(law)) > exp_part(-a*s, 4),
            "la mejora libre puede invertirse")
    # El ahorro exacto supera al de una prioridad. El minorante exponencial puede quedar debajo.
    a = Q(9, 10)
    require(a*a/2+s*a**3/3 > a/(2*(2-a)), "lectura de (14)")
    ratio = Q(99, 74)
    require(exp_part(Q(1), 4) > Q(100, 37) and 2*(ratio-1)/(ratio+1) == Q(50, 173) > s,
            "banda")
    require(s*s/4 == Q(1, 49) and ratio < Q(11, 8)
            and Q(8, 11*50)-Q(1, 70) == Q(1, 3850), "margen de la primera implicación")
    require(z0 == Q(38, 1029) and z0-Q(11, 800) == Q(19081, 823200) > Q(11, 500)
            and exp_part(Q(511, 500), 6) > Q(25, 9), "margen de la segunda implicación")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    menus = selection(args.self_test)
    shifts, bad = shifts_and_menus()
    signs_and_margins()
    print(f"CONTROL_OK menús={menus} grupos={by_groups()} gram={translation_bound()} "
          f"traslaciones={shifts} colisiones={bad} retenciones={thinning()} "
          f"colas={factorial_tail()} pendientes={slopes()}")


if __name__ == "__main__":
    main()
