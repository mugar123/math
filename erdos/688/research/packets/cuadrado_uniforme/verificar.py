"""B-277. Controles exactos para las ventanas, prioridades y concentraciones."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, gcd, isqrt, prod
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % d != 0 for d in range(2, isqrt(p) + 1))


def windows():
    # Comparamos los dos lados de la identidad triangular sin dividir por N².
    checked = strict = 0
    for n, length, primes in ((137, 27, (3, 5, 7)), (193, 42, (5, 11, 13))):
        for kind in range(3):
            values = [0] + [
                (1 if (x * x + 3 * x + 1) % 17 < 6 else -1) if kind == 0
                else (x * x + 3 * x) % 3 - 1 if kind == 1
                else int(x % 7 in (1, 2)) for x in range(1, n + 1)]
            for x in range(length, n + 2 - length):
                profiles = []
                triangle = []
                for p in primes:
                    direct = sum((length - abs(x - y)) * values[y] *
                                 (p * int((x-y) % p == 0) - 1)
                                 for y in range(x-length+1, x+length))
                    strips = [sum(values[y] * (p * int(y % p == x % p) - 1)
                                  for y in range(b, b + length))
                              for b in range(x-length+1, x+1)]
                    require(direct == sum(strips), "ventana", n, kind, p, x)
                    profiles.append(strips)
                    triangle.append(direct)
                    checked += 1
                lhs = sum(t*t for t in triangle)**2
                rhs = length**3 * sum(sum(v*v for v in column)**2
                                      for column in zip(*profiles))
                require(lhs <= rhs, "convexidad en las ventanas", n, kind, x)
                strict += lhs < rhs
    require(strict > 0, "ninguna desigualdad estricta de ventanas")
    return checked, strict


def cut():
    # Para N igual al período el triángulo plegado es la media uniforme.
    # Medimos la pérdida al retirar H y conservamos la diagonal sobre H.
    primes = (23, 29, 31)
    length = prod(primes)
    s = sum(length//p for p in primes)
    require(8*s < length, "banda del ensayo", length, s)
    hits = [tuple(p for p in primes if (x + 1) % p == 0) for x in range(length)]
    high = [h for h in hits if len(h) >= 2]
    lost = {p: p*sum(p in h for h in high) for p in primes}
    mass = sum(map(len, high))
    factorial = sum(len(h)*(len(h)-1) for h in high)
    require(length*factorial == s*s - sum((length//p)**2 for p in primes),
            "parejas ordenadas", length, factorial)
    transport = sum(len(h)*sum(lost[p] for p in h) for h in high)
    require(transport <= 2*s*mass, "pérdida contra los otros primos", transport, mass)
    fourth = sum(sum((length-lost[p])**2 for p in h)**2 for h in high)
    require(fourth >= length**3*(length*factorial+(length-8*s)*mass),
            "diagonal sobre H", fourth)
    return length, len(high), mass, factorial, transport


def masks():
    # Bernoulli por clase y área del segundo momento, con dos clases posibles por primo.
    primes = (3, 5, 7)
    period = prod(primes)
    rows = [(p, a) for p in primes for a in range(2)]
    scores = (1, 2, 1, 3, 2, 1)
    weighted = [sum(v for v, (p, a) in zip(scores, rows) if x % p == a)
                for x in range(period)]
    means = [0] * period
    seconds = [0] * period
    weights = 0
    for keep in product((0, 1), repeat=len(rows)):
        w = prod(v if bit else 4-v for bit, v in zip(keep, scores))
        weights += w
        sub = [(p, a) for bit, (p, a) in zip(keep, rows) if bit]
        for x in range(period):
            d = sum(x % p == a for p, a in sub)
            means[x] += w*d
            seconds[x] += w*d*d
    require(weights == 4**len(rows), "masa al redondear", weights)
    for x, v in enumerate(weighted):
        require(4*means[x] == weights*v, "primera media", x)
        require(16*seconds[x] >= weights*v*v, "segunda media", x)
    # Las seis prioridades correlacionan las decisiones de una misma clase.
    count = tight = positions = 0
    for flags in product((0, 1), repeat=len(rows)):
        sub = [(p, a) for bit, (p, a) in zip(flags, rows) if bit]
        mass = sum((F(1, p) for p, a in sub), F(0))
        if mass > 1 or not sub:
            continue
        count += 1
        hits = [[(p, a) for p, a in sub if x % p == a] for x in range(period)]
        per_row = {row: F(0) for row in sub}
        data = [F(0)]*period
        for order in permutations(primes):
            allocated = {row: 0 for row in sub}
            for h in hits:
                if h:
                    allocated[min(h, key=lambda row: order.index(row[0]))] += 1
            retention = {r: F(v*r[0], period) for r, v in allocated.items()}
            for r, a in retention.items():
                per_row[r] += a*a
            for x, h in enumerate(hits):
                data[x] += sum((retention[r]**2 for r in h), F(0))**2
        for r, value in per_row.items():
            require(value >= 6*(1-mass+mass**2/3), "prioridad", flags, r)
        for x, h in enumerate(hits):
            if h:
                require(9*data[x] >= 6*len(h)**2, "mínimo al asignar", flags, x)
                tight += 9*data[x] == 6*len(h)**2
                positions += 1
    return weights, count, positions, tight


def copies(mutant):
    # Dos traslaciones sobre un período. El mutante permite el mismo resto.
    primes = (3, 5, 7)
    period = prod(primes)
    checked = tested = 0
    for t in range(0, 34):
        if not mutant and gcd(t, period) != 1:
            continue
        shifts = (0, t)
        hit = [[tuple(p for p in primes if (x+s) % p == 0) for s in shifts]
               for x in range(period)]
        tag = [next((h[0] for h in hs if len(h) == 1), 0) for hs in hit]
        counts = {p: [sum(r == p and y % p == a for y, r in enumerate(tag))
                      for a in range(p)] for p in primes}
        for x, hs in enumerate(hit):
            ampl = {p: p*counts[p][x % p] for p in primes}
            lhs = sum(v*v for v in ampl.values())**2
            rhs = sum(sum(ampl[p]**2 for p in h)**2 for h in hs if len(h) >= 2)
            require(lhs >= rhs, "doble cobro de la misma clase", "t", t, "x", x,
                    "total", lhs, "copias", rhs)
            checked += 1
        # Comparación de la unión de cada subfamilia con la minoración del solapamiento.
        mass = sum(F(1, p) for p in primes)
        for flags in product((0, 1), repeat=6):
            selected = [set(p for i, p in enumerate(primes) if flags[i+3*j])
                        for j in (0, 1)]
            a, b = [sum((F(1, p) for p in part), F(0)) for part in selected]
            overlap = sum(len(selected[0].intersection(h[0])) *
                          len(selected[1].intersection(h[1])) for h in hit)
            diagonal = sum((F(1, p*p) for p in set.intersection(*selected)), F(0))
            require(F(overlap, period) == a*b-diagonal, "diagonal", t, flags)
            require(a*b >= mass*max(0, a+b-mass), "dos masas", t, flags)
            tested += 1
    return checked, tested


def ap():
    # Dos pendientes primitivas y un sistema de seis primos. Toda la malla, sin redondeo.
    q, d, k = 359, 30, 6
    primes = [q+i*d for i in range(k)]
    require(all(prime(p) for p in primes), "primos de la progresión", primes)
    a, b = pow(d*d, -1, q), pow(q*q, -1, d)
    period = q*d
    c, rem = divmod(a*d*d + b*q*q-1, period)
    require(not rem, "resto de Bézout", rem)
    numerators = [a+c*i+b*i*i for i in range(k)]
    for i, (p, m) in enumerate(zip(primes, numerators)):
        require(p*(a*d+i*b*q)-period*m == i and m % p, "onda prima", i, p)
    seen = set()
    interior = actual = 0
    for x in range(1, period+1):
        u, v = a*x % q, b*x % d
        seen.add((u, v))
        u = u if 2*u <= q else u-q
        v = v if 2*v <= d else v-d
        yes = all(2*k*min(m*x % p, (-m*x) % p) <= p
                  for p, m in zip(primes, numerators))
        actual += yes
        # Los dos extremos del rectángulo oblicuo, margen uniforme (k-1)/q.
        if (2*k*(max(abs(u*d), abs(u*d+(k-1)*v*q)) + (k-1)*d) <= period):
            interior += 1
            require(yes, "pérdida al aproximar un centro", u, v, x)
    require(len(seen) == period and 0 < interior <= actual, "malla", len(seen), interior)
    return a, b, c, len(seen), interior, actual


def margins():
    lo = F(2, 369)
    hi = lo/(1-F(1, 369**2))
    bounds = (lo**2/(1-(1-hi)**4), 16*46*lo**2*(1-hi)**184,
              184*lo**2+(1-184*hi)**2)
    require(hi**2 < F(2938, 10**8), "umbral sin amplificar", hi)
    require(184*hi < 1 < 185*lo, "número de copias", lo, hi)
    for val, target in zip(bounds, (1366, 7954, 5412)):
        require(val > F(target, 10**6), "umbral", target, val)
    for k, scale in ((3700, 50_000_000_000), (64, 250_000)):
        area = F(1, k*k*(k-1))
        m = F((k-1)*(2*k-1), 6*k)
        require(area < F(1, scale), "apoyo del paralelogramo", k, area)
        target = hi**2 if k == 3700 else hi**2/(1-(1-lo)**4)
        require(area*m*m > target, "copia libre", k, area*m*m, target)
    # Una sola clase. La cota de s procede de la serie de log 2.
    s = 1 - 2*sum(F(1, (2*i+1)*3**(2*i+1)) for i in range(4))
    require(s < F(307, 1000), "masa máxima", s)
    g = 1-s+s*s/3
    require(F(48, 25)*g*g > 1, "centro común", g)
    return tuple(int(10**8*z) for z in bounds)


def trace():
    # Comparamos la frecuencia original de los cuatro factores de la traza
    # con las condiciones de divisibilidad usadas en cada rama de la prueba.
    left, middle, right = (3, 5), (7, 11), (13, 17)
    cases = [0]*5
    other = [0]*5
    totals = [0]*5
    complete = 0
    data = {}
    length = 137
    for p, q, r in product(left, middle, right):
        data[p, q, r] = tuple(
            p*q*r*sum((x+t) % p == 0 and x % q == 1 and x % r == 1
                      for x in range(length)) - length for t in range(p))
    # El producto escalar de dos filas puede cambiar de signo. La cota
    # de la ley incompleta se aplica a los cuadrados agrupados por p, pp.
    dominated = 0
    for p, pp in product(left, repeat=2):
        period = p if p == pp else p*pp
        grouped = [sum(
            sum(F(data[p, q, r][t % p]*data[pp, qq, r][t % pp], r)
                for r in right)**2/(p*pp*q*qq) for q, qq in product(middle, repeat=2))
            for t in range(period)]
        running = 0
        for size in range(1, 32):
            running += grouped[(size-1) % period]
            require(0 <= period*running <= (size+period)*sum(grouped),
                    "dominación por parejas", p, pp, size)
            dominated += 1
    for p, pp, q, qq, r, rr in product(left, left, middle, middle, right, right):
        first = [data[p, q, r][t]*data[p, q, rr][t] for t in range(p)]
        last = [data[pp, qq, rr][t]*data[pp, qq, r][t] for t in range(pp)]
        direct = sum(first[t % p]*last[t % pp] for t in range(prod(left)))
        factored = (F(sum(first)*sum(last), p*pp) if p != pp
                    else F(sum(a*b for a, b in zip(first, last)), p))
        require(F(direct, prod(left)) == factored, "media de la traza", p, pp, q, qq, r, rr)
        complete += 1
        a = pow(q*r, -1, p)
        b = pow(q*rr, -1, p)
        c = pow(qq*rr, -1, pp)
        d = pow(qq*r, -1, pp)
        col1, col2 = q*r, qq*rr
        shared = gcd(col1, col2)
        b2 = pow(col2, -1, p)
        d2 = pow(col1, -1, pp)
        cells = [(-z, -2, -1, 1, 2, z) for z in (r, rr, rr, r)]
        for i, j, k, l in product(*cells):
            freq = pp*(i*a+j*b)+p*(k*c+l*d)
            integral = freq % (p*pp) == 0
            x, y = i*rr+j*r, k*r+l*rr
            if p != pp:
                ok = x % p == 0 and y % pp == 0
                branch = int(r == rr)
                if r == rr:
                    require(ok == ((i+j) % p == 0 and (k+l) % pp == 0),
                            "columna repetida", i, j, k, l)
            else:
                z = qq*x+q*y
                ok = z % p == 0
                branch = 2 if q == qq or r == rr else 3+int(not z)
                if branch == 4:
                    require(x % q == 0 and y % qq == 0, "partición de la fila", x, y)
            require(integral == ok, "frecuencia en la traza", p, pp, q, qq, r, rr,
                    i, j, k, l)
            totals[branch] += 1
            cases[branch] += integral
            # En la segunda disposición las columnas son qr y q'r'.
            freq2 = pp*(i*a+j*b2)+p*(k*c+l*d2)
            x2, y2 = i*col2+j*col1, k*col1+l*col2
            if p != pp:
                ok2 = x2 % p == 0 and y2 % pp == 0
                branch2 = int(col1 == col2)
            else:
                ok2 = (x2+y2) % p == 0
                branch2 = 2 if col1 == col2 else 3+int(x2+y2 == 0)
                if branch2 == 4:
                    require((i+l) % (col1//shared) == (j+k) % (col2//shared) == 0,
                            "factor común de columnas", col1, col2, i, j, k, l)
            require((freq2 % (p*pp) == 0) == ok2, "traza con parejas fijas", p, pp,
                    col1, col2, i, j, k, l)
            other[branch2] += ok2
    require(all(other) and sum(other) < sum(totals), "columnas de parejas", other)
    require(all(cases) and sum(cases) < sum(totals), "casos de traza", cases, totals)
    tests = 0
    mass = F(3, 10)
    for k in (2, 3):
        for bs in product([F(j, 20) for j in range(7)], repeat=k):
            total = sum(bs)
            union = 1-prod(1-b for b in bs)
            for lam in (F(0), F(49, 100), F(7, 10), F(1), F(11, 10)):
                bound = mass*sum(max(0, (1-mass)**j-lam) for j in range(k))
                require(union-lam*total <= bound, "prioridad de copias", k, bs, lam)
                tests += 1
    return complete, dominated, sum(totals), cases, other, tests


def selectors():
    # Malla de cuartos para la comparación entre la pérdida de masa y las
    # diferencias centradas. Se conserva el caso de una sola masa fraccionaria.
    tested = 0
    for k in range(3, 11):
        for a in combinations_with_replacement(range(5), k):
            b = sum(a) % 4
            h = [x*(4-x) for x in a]
            gap = sum(h)-b*(4-b)
            pairs = sum(x*y for x, y in combinations(h, 2))
            triples = sum(x*y*z for x, y, z in combinations(h, 3))
            require(0 <= pairs <= (2 if k >= 7 else 4)*k*gap,
                    "parejas de masas interiores", k, a, pairs, gap)
            require(3*triples <= 4*(k-2)*pairs, "ternas de masas interiores", k, a)
            tested += 1
    lo = F(2, 369)
    hi = lo/(1-F(1, 369**2))
    for k in range(3, 101):
        c = F(k, 4 if k >= 7 else 2)
        if k <= 31:
            require(2*c*(k-2)*hi/3 < (1-hi)**(k-2), "dos selectores", k)
        require(c*(k-2)*(k-3)*hi**2/12 < (1-hi)**(k-2), "tres selectores", k)
    odd = [b for b in product((0, 1), repeat=4) if sum(b) % 2]
    for indices in combinations(range(4), 3):
        require(len({tuple(b[i] for i in indices) for b in odd}) == len(odd) == 8,
                "proyección de tres bits", indices)
    k = 150
    zeros = sum(comb(k, j)*(hi/2)**j*(1-lo)**(k-j) for j in range(4))
    gap = (1-hi)**(k//2)-zeros
    require(gap > F(1, 10000), "obstrucción con cuatro bits", gap)
    return tested, len(odd), int(10**8*gap)


def weighted():
    # Gram sobre las etiquetas trasladadas con peso previo de signo variable.
    # Se asigna a cada sitio a lo sumo una pareja de la segunda y tercera listas.
    left, middle, right = (3, 5), (7, 11), (13, 17)
    length = 257
    columns = list(product(middle, right))
    support = {col: [] for col in columns}
    for x in range(length):
        for q, r in columns:
            if x % q == 1 and x % r == 1:
                support[q, r].append(x)
                break
    tested = 0
    for coef in product((-1, 0, 1), repeat=len(columns)):
        g = [0]*length
        for c, col in zip(coef, columns):
            for x in support[col]:
                g[x] = c*(1 if x % 4 < 2 else -1)
        for p in left:
            rows = []
            for t in range(p):
                value = 0
                for c, col in zip(coef, columns):
                    xs = support[col]
                    require(sum((x+t) % p == 0 for x in xs) <= 1,
                            "unicidad de la terna", p, col, t)
                    value += c*sum((p*int((x+t) % p == 0)-1)*(1 if x % 4 < 2 else -1)
                                   for x in xs)
                rows.append(value)
            profile = [p*sum(g[a::p])-sum(g) for a in range(p)]
            require(sum(v*v for v in rows) == sum(v*v for v in profile),
                    "Gram de la lista trasladada", p, coef)
            tested += 1
    require(all(support.values()), "columna vacía", support)
    return tested, [len(xs) for xs in support.values()]


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "argumentos", sys.argv[1:])
    c = copies(len(sys.argv) > 1)
    print("CONTROL_OK copias", c, "ventanas", windows(), "recorte", cut(),
          "máscaras", masks(),
          "progresión", ap(), "márgenes", margins(), "traza", trace(),
          "selectores", selectors(), "peso", weighted())


if __name__ == "__main__":
    main()
