"""B-277. Controles de lectura por recuentos directos. Sin datos externos."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, isqrt, lcm, prod
import sys


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def gram(mutant):
    # Para un peso previo g, elegir t a la vez que la fila, o de modo
    # independiente, da la misma suma de cuadrados. El mutante ve la fila.
    length = 35
    tested = 0
    for p in (5, 7, 3):
        for d in range(3):
            values = []
            for t in range(p):
                g = [int((x+t) % p == 0) if mutant else
                     (1 if (x*d+x*x+2) % 7 < 4 else -1) *
                     int(d == 0 or x % 11 in (1, 3, 5))
                     for x in range(length)]
                values.append([sum(v * (p*int((x+s) % p == 0)-1)
                                   for x, v in enumerate(g)) for s in range(p)])
            linked = p * sum(row[t]**2 for t, row in enumerate(values))
            separate = sum(x*x for row in values for x in row)
            check(linked == separate, "peso elegido tras el traslado", p, linked, separate)
            tested += 1
    return tested


def symmetric():
    # Sin plegar el intervalo ni sustituir el triángulo por el peso uniforme.
    primes = (13, 17, 19, 23)
    n, width = 3691, 467
    common = prod(primes)
    unit = lcm(*range(1, len(primes)+1))
    s = sum(common // p for p in primes)
    check(common < 8*s and 4*s < common and prod(primes[:3]) > n, "parámetros")
    tested = strict = raw_count = 0
    for base in (1, 250, 1337, 1851, 3690):
        for skew in (0, 1, 5):
            residues = {p: (base+skew*(i*i+2*i)) % p for i, p in enumerate(primes)}
            active = {x: tuple(p for p in primes if x % p == residues[p])
                      for x in range(1, n+1)}
            high = [x for x in active if len(active[x]) > 1]
            raw_count += len(high)
            degrees = [len(active[x]) for x in high]
            excess = sum(d-1 for d in degrees)
            pairs = sum(d*(d-1) for d in degrees)
            check(sum(d*d for d in degrees) == pairs + excess + len(high),
                  "masa en los múltiples", base, skew)
            debt = fair = bridge = budget = 0
            raw4 = fair4 = norm2 = 0
            for x in high:
                dx = len(active[x])
                row2 = alt2 = 0
                for p in active[x]:
                    debt0 = fair0 = contribution = 0
                    for y in high:
                        if p not in active[y]:
                            continue
                        weight = p*max(0, width-abs(x-y))
                        dy = len(active[y])
                        debt0 += weight
                        fair0 += weight*(dy-1)*(unit//dy)
                        contribution += weight*(dy-1)
                    debt += dx*debt0
                    fair += dx*fair0
                    bridge += contribution
                    budget += (s-common//p)*width**2 + common*p*(len(primes)-1)*width
                    full = p*sum(width-abs(z) for z in range(-width+1, width) if z % p == 0)
                    check(abs(full-width**2) <= p*width, "error del triángulo", x, p)
                    row2 += (full-debt0)**2
                    alt2 += (full*unit-fair0)**2
                if width <= x <= n+1-width:
                    raw4 += row2**2
                    fair4 += alt2**2
                    norm2 += dx*dx
            check(debt <= 2*bridge and fair <= unit*bridge and common*bridge <= budget,
                  "transporte por los otros primos", base, skew, fair, bridge)
            strict += fair < unit*bridge
            scale = width**2
            floor = (scale-4*width*max(primes))*norm2
            check(raw4 >= scale**3*(floor-4*debt), "cuarta potencia (9a)", base, skew)
            check(fair4 >= (scale*unit)**3*(unit*floor-4*fair),
                  "cuarta potencia con reparto", base, skew)
            for cap in range(1, len(primes)+1):
                keep = [d for d in degrees if d <= cap]
                removed = [d for d in degrees if d > cap]
                h, mass = len(removed), sum(removed)
                check(mass**2 <= len(primes)*(mass+2*h*(h-1)), "cola por sitios", cap)
                a = sum(d*(d-1) for d in keep)
                b = sum(d*(d-1)*(d-2) for d in keep)
                check(a*a <= excess*(b+2*a), "recorte del tercer momento", cap)
                tested += 1
    check(strict > 0, "ningún par de grados desiguales")
    return raw_count, strict, tested


def translated():
    # Período completo. Un desplazamiento global es irrelevante, los dos
    # relativos recorren el período. Los conjuntos se codifican con bits.
    primes = (3, 5, 7)
    size = prod(primes)
    whole = (1 << size)-1
    row = {p: sum(1 << x for x in range(0, size, p)) for p in primes}
    alone = dict(row)
    for p in primes:
        for q in primes:
            if q != p:
                alone[p] &= ~row[q]
    used = sum(alone.values())
    high = (row[3] | row[5] | row[7]) & ~used
    patterns = [tuple(p for p in primes if row[p] >> x & 1)
                for x in range(size) if high >> x & 1]

    def move(bits, t):
        return ((bits >> t) | (bits << (size-t))) & whole

    def value(amp):
        return sum(sum(amp[p]**2 for p in active)**2 for active in patterns)

    rotated = [(move(used, t), {p: move(alone[p], t) for p in primes},
                {p: move(high & row[p], t) for p in primes},
                move(row[3] | row[5] | row[7], t)) for t in range(size)]
    base = value({p: p*alone[p].bit_count() for p in primes})
    retained = [{p: 0 for p in primes} for _ in range(3)]
    before = after = repeated = common = cases = 0
    for a, b in product(range(size), repeat=2):
        offsets = (0, a, b)
        copies = [rotated[t] for t in offsets]
        valid = [p for p in primes if len({t % p for t in offsets}) == 3]
        repeated += sum(size//p for p in primes if p not in valid)
        assigned = {p: 0 for p in primes}
        taken = union = 0
        for j, (sites, labels, _, cover) in enumerate(copies):
            for p in primes:
                winners = labels[p] & ~taken
                retained[j][p] += winners.bit_count()
                assigned[p] |= winners
            taken |= sites
            union |= cover
        check(taken.bit_count() == sum(bits.bit_count() for bits in assigned.values()),
              "doble asignación", offsets)
        common += (size-union.bit_count())**4
        for j, t in enumerate(offsets):
            amp = {p: p*(assigned[p] & move(row[p], t)).bit_count() for p in primes}
            before += value(amp)
            after += value({p: amp[p] if p in valid else 0 for p in primes})
        for p in valid:
            for q in valid:
                masks = [c[2][p] & c[2][q] for c in copies]
                check(sum(z.bit_count() for z in masks) ==
                      (masks[0] | masks[1] | masks[2]).bit_count(),
                      "cobro de la pareja en dos copias", p, q, offsets)
                cases += 1
    total = size**2
    for j in range(3):
        for p in primes:
            check(retained[j][p] * size**j ==
                  total*alone[p].bit_count()*(size-used.bit_count())**j,
                  "retención condicional", p, j)
    s = sum(Q(1, p) for p in primes)
    check(before >= total*base*sum((1-s)**(4*j) for j in range(3)) and before > after > 0,
          "prioridad y peaje de repeticiones")
    check(common >= total*size**4*(1-s)**12, "una sola entrada real")
    check(Q(repeated, total*size) <= 3*sum(Q(1, p*p) for p in primes),
          "masa de repetidos")
    return total, cases, repeated


def masks():
    # Todas las señales binarias con signo y los repartos disjuntos en Z/6.
    # Se calcula la esperanza de las máscaras sumando todas sus probabilidades.
    primes = (2, 3)
    length = prod(primes)
    labels = [(p, r) for p in primes for r in range(p)]
    hits = [[i for i, (p, r) in enumerate(labels) if x % p == r] for x in range(length)]
    tests = 0
    peaks = [[0]*(length+1) for _ in range(2)]
    for kind in (0, 1):
        for signal in product((-1, 1) if kind == 0 else (0, 2, 3), repeat=length):
            profiles = []
            for p, r in labels:
                row = signal if kind == 0 else tuple(int(c == p) for c in signal)
                profiles.append((p*sum(row[r::p])-sum(row))**2)
            norm = (length+(abs(sum(signal)) if kind == 0 else 0))**2
            energy = sum(x*(length//p) for x, (p, r) in zip(profiles, labels))
            cap = length**2-(sum(signal)**2 if kind == 0 else 0)
            check(energy <= length*cap and max(profiles) <= norm, "energía (13)", signal)
            second = [0]*length
            for mask in product((0, 1), repeat=len(labels)):
                prob = prod(x if keep else norm-x for keep, x in zip(mask, profiles))
                if not prob:
                    continue
                for i, (a, b) in enumerate(hits):
                    second[i] += prob*(mask[a]+mask[b])**2
            values = []
            for i, (a, b) in enumerate(hits):
                x, y = profiles[a], profiles[b]
                target = (x+y)**2
                variance = x*(norm-x)+y*(norm-y)
                check(second[i] == norm**(len(labels)-2)*(target+variance),
                      "segundo momento de máscara", signal, i)
                values.append(target)
                tests += 1
            acc = 0
            for r, v in enumerate(sorted(values, reverse=True), 1):
                acc += v
                peaks[kind][r] = max(peaks[kind][r], acc)
    check(all(a >= b for a, b in zip(*peaks)), "comparación finita de B y C")
    return tests, peaks[0][-1], peaks[1][-1]


def traces():
    # Las dos matrices se contrastan por traza de filas y de columnas.
    # Se multiplican las trazas por el mismo entero para evitar radicales.
    left, middle, right = (3, 5, 7), (11, 13), (17, 19)
    lp, lq, lr = map(prod, (left, middle, right))
    length = 379
    positions = range(-53, length-53)
    table = {}
    for p, q, r in product(left, middle, right):
        sites = [x for x in positions if (x-q//2) % q == 0 and (x+3) % r == 0]
        table[p, q, r] = tuple(p*q*r*sum((x+t-1) % p == 0 for x in sites)-length
                               for t in range(p))
    complete = partial = comparisons = 0
    negative = [0, 0]
    for kind in (0, 1):
        # Columnas r o bien parejas q,r. El índice ficticio uno
        # representa la única fila de cada grupo en el segundo caso.
        blocks = middle if kind == 0 else (1,)
        columns = [(1, r) for r in right] if kind == 0 else list(product(middle, right))
        row_weight = {q: lq//q if kind == 0 else 1 for q in blocks}
        col_weight = {(q, r): (lr//r)*(lq//q if kind else 1) for q, r in columns}

        def entry(p, u, col, t):
            q, r = col
            return table[p, max(u, q), r][t % p]

        def grouped(p, pp, t, tt):
            ans = 0
            for u, v in product(blocks, repeat=2):
                dot = sum(col_weight[c]*entry(p, u, c, t)*entry(pp, v, c, tt)
                          for c in columns)
                negative[kind] += dot < 0
                ans += row_weight[u]*row_weight[v]*dot**2
            return (lp//p)*(lp//pp)*ans

        paired = {}
        for p, pp in product(left, repeat=2):
            period = lcm(p, pp)
            vals = [grouped(p, pp, t, t) for t in range(period)]
            paired[p, pp] = vals
            uniform = sum(grouped(p, pp, i, j) for i in range(p)
                          for j in (range(pp) if p != pp else [i]))
            check(uniform == sum(vals), "promedio por dos residuos", kind, p, pp)
            complete += 1
            for start in range(period):
                subtotal = 0
                for m in range(1, 2*period+2):
                    subtotal += vals[(start+m-1) % period]
                    check(0 <= period*subtotal <= (m+period)*uniform,
                          "traslado incompleto", kind, p, pp, start, m)
                    partial += 1
        for t in range(lp):
            row_trace = sum(v[t % len(v)] for v in paired.values())
            column_trace = 0
            for c, d in product(columns, repeat=2):
                dot = sum((lp//p)*row_weight[u]*entry(p, u, c, t)*entry(p, u, d, t)
                          for p, u in product(left, blocks))
                column_trace += col_weight[c]*col_weight[d]*dot**2
            check(row_trace == column_trace, "cambio de traza", kind, t)
            comparisons += 1
    check(min(negative) > 0, "faltan productos interiores negativos")
    return complete, partial, comparisons, tuple(negative)


def selectors():
    # Activación con probabilidad 1/10. Selectores de orden r por polinomios
    # de grado <r en F_5. En cada patrón se recorre la distribución entera.
    k, q, s = 5, 5, Q(1, 10)
    ids = tuple(range(k))
    patterns = list(product((0, 1), repeat=k))
    tested = strict = 0
    for r in (2, 3):
        data = [tuple(sum(a*x**i for i, a in enumerate(coef)) % q for x in ids)
                for coef in product(range(q), repeat=r)]
        for cuts in ((1, 1, 1, 1, 1), (3, 5, 0, 2, 1), (3, 1, 1, 2, 4), (2, 3, 4, 2, 0)):
            rates = [Q(c, q) for c in cuts]
            h = [x*(1-x) for x in rates]
            count = [tuple(int(y < c) for y, c in zip(row, cuts)) for row in data]
            all_zero = 0
            for pat in patterns:
                active = tuple(i for i in ids if pat[i])
                all_zero += 9**(k-len(active))*sum(not any(row[i] for i in active)
                                                    for row in count)
                for order in range(1, min(len(active), r)+1):
                    for idx in combinations(active, order):
                        target = prod(cuts[i] for i in idx)*q**(r-order)
                        actual = sum(all(row[i] for i in idx) for row in count)
                        check(actual == target, "momento de selectores", r, cuts, pat, idx)
                        pos = neg = 0
                        for row in count:
                            value = prod(cuts[i]-q*row[i] for i in idx)
                            pos += max(0, value)
                            neg += max(0, -value)
                        check(pos == neg == q**(order+r)*2**(order-1)*prod(h[i] for i in idx),
                              "partes de la diferencia", r, cuts, idx)
                        tested += 1
            zero = Q(all_zero, 10**k*q**r)
            independent = prod(1-s*x for x in rates)
            error = (2**(r-1)*s**(r+1)*Q(k-r, r+1) *
                     sum(prod(h[i] for i in idx) for idx in combinations(ids, r)))
            m, b = divmod(sum(cuts), q)
            gap = (sum(h)-Q(b*(q-b), q*q))/2
            cost = s**2*(1-s)**(k-2)*gap
            bound = (1-s)**m*(1-s*Q(b, q))
            check(abs(zero-independent) <= error <= cost and independent >= bound+cost,
                  "pérdida de independencia", r, cuts)
            check(zero >= bound, "prioridad sin independencia completa", r, cuts)
            strict += zero != independent
    check(strict >= 2, "falta un caso de dependencia")
    return tested, strict


def progression():
    # Se comprueban las dos elecciones de numeradores, con el mismo ejemplo.
    q, d, k = 137, 30, 5
    primes = [q+i*d for i in range(k)]
    check(all(all(p % j for j in range(2, isqrt(p)+1)) for p in primes),
          "progresión compuesta")
    p1 = primes[1]
    a, b = pow(d*d, -1, q), pow(q*q, -1, d)
    c, rem = divmod(a*d*d+b*q*q-1, q*d)
    check(rem == 0, "coeficiente de (15)")
    u, v = pow(d*p1, -1, q), pow(-d*q, -1, p1)
    grid = q*p1
    numerators = []
    for i, p in enumerate(primes):
        check((a*d+i*b*q)*p-(a+c*i+b*i*i)*q*d == i and (a+c*i+b*i*i) % p,
              "identidad (15)", i)
        first = (1-i)*u*p1+i*v*q
        num, rem = divmod(first*p-i*(1-i), grid)
        check(rem == 0 and num % p and first*p-num*grid == i*(1-i),
              "numerador de dos primos", i)
        numerators.append(num)
    seen = set()
    interior = 0

    def center(x):
        return (x+grid//2) % grid-grid//2

    for x in range(1, grid+1):
        xx, yy = center(u*p1*x), center((v*q-u*p1)*x)
        seen.add((xx, yy))
        edge = max(abs(xx), abs(xx+(k-1)*yy))
        # La distancia al borde paga |i(1-i)| x / (q p1 p_i).
        if 2*k*(edge*q+(k-1)*(k-2)*x) < grid*q:
            interior += 1
            for num, p in zip(numerators, primes):
                check(2*k*min(num*x % p, -num*x % p) <= p, "capa interior", p, x)
    check(len(seen) == grid and interior > 0, "malla del toro", interior)
    return grid, interior


def constants():
    # Sumas pares e impares de la serie alternada de log(1+1/184).
    lo = sum(Q((-1)**(j+1), j*184**j) for j in range(1, 7))
    hi = lo + Q(1, 7*184**7)
    check(sum(Q(1, factorial(j)) for j in range(9))*368 > 1000, "corte")
    check(184*hi < 1 < 185*lo and hi**2 < Q(2938, 10**8), "residuo de la masa")
    bounds = (lo**2/(1-(1-hi)**4), 16*46*(1-hi)**184*lo**2,
              184*lo**2+(1-184*hi)**2)
    for value, threshold in zip(bounds, (1366, 7954, 5412)):
        check(value > Q(threshold, 10**6), "umbral estricto", threshold)
    for k, h, target in ((64, Q(4, 10**6), hi**2/(1-(1-lo)**4)),
                         (3700, Q(2, 10**11), hi**2)):
        mass = sum((k-j)**2 for j in range(1, k+1))
        check(Q(mass**2, k**4)*min(h, Q(1, k*k*(k-1))) > target, "nivel de (16)", k)
    for k in range(3, 102):
        c = Q(k, 2 if k < 7 else 4)
        l1, l2 = 2*c*(k-2)/3, c*(k-2)*(k-3)/12
        if k <= 31:
            check(l1*hi < (1-hi)**(k-2), "primer alcance", k)
        elif k == 32:
            check(l1*lo > (1-lo)**(k-2), "primera frontera", k)
        if k <= 100:
            check(l2*hi**2 < (1-hi)**(k-2), "segundo alcance", k)
        else:
            check(l2*lo**2 > (1-lo)**(k-2), "segunda frontera", k)
    zero = sum(comb(150, j)*(hi/2)**j*(1-lo)**(150-j) for j in range(4))
    check((1-hi)**75-zero > Q(1, 10**4), "paridad impar con 150 copias")
    return tuple(int(10**10*b) for b in bounds)


def main():
    check(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    weight = gram(bool(sys.argv[1:]))
    print("CONTROL_OK peso", weight, "simetría", symmetric(), "copias", translated(),
          "máscaras", masks(), "trazas", traces(), "patrones", selectors(),
          "malla", progression(), "cotas", constants())


if __name__ == "__main__":
    main()
