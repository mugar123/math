"""Control racional independiente de B-221. Python estándar, sin archivos externos."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import factorial, gcd, isqrt, lcm, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def primes(a, b):
    return tuple(p for p in range(max(a, 2), b + 1)
                 if all(p % d for d in range(2, isqrt(p) + 1)))


@cache
def mass(ps):
    return sum((F(1, p) for p in ps), F(0))


def log_interval(a, b):
    # log(a/b) = -log(1-t), con resto positivo acotado por una geométrica.
    t = F(a - b, a)
    m = 36
    lower = sum(t**k/k for k in range(1, m + 1))
    return lower, lower + t**(m+1)/((m+1)*(1-t))


def constants():
    sl, su = log_interval(499, 368)
    check(0 < sl <= su < F(2, 5), "masa total", sl, su)

    def root(s, t):
        def p(y):
            return 2*(1-s) - 2*(1-t*s)*y + t*(2-t)*y*y
        check(p(0) > 0 and p(2) <= -F(1, 4)-s and
              4*t*(2-t)-2*(1-t*s) < -F(1, 20), "monotonía", s, t)
        lo, hi = F(0), F(2)
        for _ in range(50):
            mid = (lo + hi)/2
            if p(mid) > 0:
                lo = mid
            else:
                hi = mid
        check(p(lo) >= 0 >= p(hi) and (t or lo <= 1-s <= hi), "raíz", t)
        return lo, hi

    def floor10(lo, hi):
        scale = 10**10
        a, b = int(lo*scale), int(hi*scale)
        check(a == b and a < lo*scale and hi*scale < a+1, "intervalo decimal", lo, hi)
        return f"{a//scale}.{a%scale:010d}"

    def exponential(x, terms):
        # Exponencial de -x. Grado impar por debajo, grado par por encima.
        check(0 < x < 1, "serie alternada", x)
        return sum((-x)**j/factorial(j) for j in range(terms+1))

    out = []
    for t in (F(0), F(1, 100), F(1, 4)):
        bol, bou = root(su, t)[0], root(sl, t)[1]
        check(0 < bol < bou < 1 and
              sl + (1-t)*bol > F(99, 100), "segunda rama", t)
        if t == F(1, 4):
            continue
        for start, k in ((490, 39), (390, 3), (368, 3)):
            low, high = log_interval(499, start)
            mean = (1 + bol/high, 1 + bou/low)
            few = (1 - bou/(low*k), 1 - bol/(high*k))
            targets = {490: (F(39599, 1000) if t else F(39212, 1000), F(1, 100)),
                       390: (F(3851, 1000), F(4984, 100000)),
                       368: (F(3307, 1000), F(231, 1000))}
            upper, lower = targets[start]
            check(mean[1] < upper and few[0] > lower, "margen", t, start)
            power = (F(499, 1000)*exponential(bou/k, 17),
                     F(499, 1000)*exponential(bol/k, 18))
            check(F(start, 1000) < power[0] < power[1] < F(499, 1000),
                  "corte por número de primos", start)
            out.append((str(t), start, floor10(*mean), floor10(*few), floor10(*power)))
    return out


def sieve():
    # Criba con módulos no necesariamente primos y extremos reales.
    cap = 11
    ps = primes(2, cap)
    mu = {m: prod((-1 if m % (p*p) else 0) for p in ps if m % p == 0)
          for m in range(1, cap+1)}
    phi = {m: sum(gcd(k, m) == 1 for k in range(m)) for m in mu}
    free = sum(F(mu[m]**2, phi[m]) for m in mu)
    positive = negative = total = 0
    for r in (1, 2, 6, 8, 15, 30, 49, 77):
        ds = [m for m in mu if gcd(m, r) == 1]
        g = sum(F(mu[m]**2, phi[m]) for m in ds)
        y = {m: F(mu[m], phi[m])/g for m in ds}
        w = {d: d*sum(mu[m//d]*y[m] for m in ds if m % d == 0) for d in ds}
        check(g*r >= free*sum(gcd(i, r) == 1 for i in range(r)) and w[1] == 1,
              "pérdida por módulo", r)
        for m in ds:
            check(sum(w[d]/d for d in ds if d % m == 0) == y[m], "inversión", r, m)
        check(sum(w[d]*w[e]/lcm(d, e) for d, e in product(ds, repeat=2)) == 1/g,
              "forma", r)
        for left, length in ((F(238, 3), F(815, 2)), (F(337), F(1652, 3))):
            a, end = int(left)+1, int(left+length)
            hs = Counter(u % r for u in primes(a, end))
            cover = Counter()
            for u in range(a, end+1):
                cover[u % r] += sum(w[d] for d in ds if u % d == 0)**2
            for z in range(r):
                gap = cover[z]-length/(r*g)
                check(cover[z] >= hs[z] and abs(gap) <= sum(map(abs, w.values()))**2,
                      "clase en intervalo", r, z)
                positive += gap > 0
                negative += gap < 0
                total += 1
    check(positive and negative, "falta un signo")
    return total, positive, negative


def centers(n, band, selected):
    # Las celdas [j/n,(j+1)/n) y su energía en enteros.
    bins = defaultdict(list)
    r0 = min(band)
    check(isqrt(n) < r0 and max(band) < 2*r0, "banda diádica", r0, n)
    energy = 0
    for h in band:
        hist = Counter(u % h for u in selected)
        step = h*sum(v*v for v in hist.values())-len(selected)**2
        check(step*h == sum((h*hist[z]-len(selected))**2 for z in range(h)),
              "N3", h)
        energy += step
        for a in range(1, h):
            bins[(n*a)//h].append((a, h))
    peak = max(map(len, bins.values()))
    check(0 < energy <= 14*n*peak*len(selected), "varianza global", energy)

    cases = unit = zero = long = 0
    root = isqrt(n)

    def inspect(num, den, points):
        nonlocal cases, unit, zero, long
        # Primer múltiplo cercano, sin optimizar el denominador reducido.
        for t in range(1, root+1):
            b = (2*t*num+den)//(2*den)
            if abs(t*num-b*den)*root <= den:
                r = t//gcd(t, b)
                b //= gcd(t, b)
                break
        else:
            check(False, "palomar", num, den)
        beta = r*num-b*den
        v = max(r*den, abs(beta)*n)  # V_0 por n*den
        groups = defaultdict(list)
        for a, h in points:
            k = r*a-b*h
            check(0 < abs(k)*n*den <= 4*r0*v and gcd(k, r) == 1 and
                  abs(k*den-h*beta)*n <= 2*r0*r*den, "aproximante", a, h)
            groups[k].append(h)
        check(len(groups)*n*den <= 8*r0*v, "número de clases", num)
        for hs in groups.values():
            check(len(set(hs)) == len(hs) and len({h % r for h in hs}) == 1 and
                  (max(hs)-min(hs))*v <= 4*r0*r*den, "recorte de h", r, hs)
            long += len(hs) > 1
        cases += 1
        unit += r == 1
        zero += beta == 0
    for j, points in bins.items():
        inspect(2*j+1, 2*n, points)
    # Incluye el origen, cambios de representante y centros racionales exactos.
    for num, den in ((0, 1), (1, 1), (1, 3), (5, 6), (-1, 2),
                     (-1, band[0]), (band[-1]+1, band[-1])):
        points = [(a, h) for h in band for a in range(num*h//den-1, num*h//den+3)
                  if a % h and abs(a*den-num*h)*n <= den*h]
        inspect(num, den, points)
    check(unit and zero and long, "centros sin contraste")
    return energy, peak, cases, unit, zero, long


def blocks():
    y, b = 9001, 5
    n = y*b
    qs, ds = primes(1301, 2789), primes(2900, 3000)
    hmax = max(ds)
    check((1 + F(hmax, y))*mass(qs)+F(len(qs), y) < F(1, 4) and
          min(qs)*min(ds) > n, "parámetros del tramo")
    planted = ((ds[0], 0), (ds[-1], ds[-1]-1))
    labels, free = {}, iter(qs)
    # Un testigo distinto por demanda incluso en el mismo sitio.
    for h, z in planted:
        for index in range(z, n, h):
            for _ in range(3):
                q = next(free)
                labels[q] = index % q
    partial = [(ds[2], (0, 2)), (ds[3], (1, 3))]
    for h, chosen in partial:
        for i in chosen:
            start = i*y//h*h
            for index in range(start+h//3, start+y, h):
                for _ in range(3):
                    q = next(free)
                    labels[q] = index % q
    reserved = len(labels)
    labels.update({q: q//7 for q in free})
    degree = [0]*n
    for q, z in labels.items():
        for u in range(z, n, q):
            degree[u] += 1
    check(all(degree[u] >= 3 for h, z in planted for u in range(z, n, h)),
          "reserva incompleta")
    denom = lcm(*range(1, max(degree)+2))
    tariff = [denom//(1+x) for x in degree]
    windows = [set(range(max(0, i*y-hmax), (i+1)*y)) for i in range(b)]
    good = [{u for u in w if degree[u] >= 1} for w in windows]
    sets = [js for k in range(1, b+1) for js in combinations(range(b), k)
            if 4*k >= b and all(i+1 < j for i, j in zip(js, js[1:]))]
    # Para la unión, una sola prueba ponderada de escala 4 en todo el tramo.
    densities = {js: F(sum(len(good[i]) for i in js), len(js)*y) for js in sets}
    limit = max(densities[js] for _, js in partial)
    accepted = {i for i in range(b) if len(good[i]) <= 8*y*limit}
    cover = set.union(*(windows[i] for i in accepted))
    f = [min(4, x) if u in cover else 0 for u, x in enumerate(degree)]
    check(sum(v*v for v in f) <= 4*sum(f) <= 16*n*min(8*limit, (mass(qs)+F(len(qs), n))/4),
          "energía ponderada")
    adaptive = set()
    fixed = {js: set() for js in sets}
    checks = marked = changes = 0
    for h in ds:
        rows = [range(i*y//h*h, i*y//h*h+y) for i in range(b)]
        block_cost = [Counter() for _ in rows]
        hist = [Counter(u % h for u in g) for g in good]
        for i, row in enumerate(rows):
            check(set(row) <= windows[i], "envolvente", h, i)
            for u in row:
                block_cost[i][u % h] += tariff[u]
        for z in range(h):
            length = len(range(z, y, h))
            check(4*h*length >= 3*y, "longitud de fila", h, z)
            for js in sets:
                if 4*sum(block_cost[i][z] for i in js) <= denom*length*len(js):
                    count = sum(hist[i][z] for i in js)
                    size = sum(len(good[i]) for i in js)
                    check(8*(h*count-size) >= len(js)*y and
                          2*count >= length*len(js) and 4*size <= len(js)*y,
                          "N2", h, z, js, count, size)
                    if densities[js] <= limit:
                        fixed[js].add((h, z))
                        adaptive.add((h, z))
                        signal = sum(f[z::h])
                        check(128*h*signal >= 36*n and h*signal > sum(f),
                              "desviación ponderada", h, z, js)
                    marked += 1
                else:
                    check((h, z) not in planted, "candidato perdido", h, z, js)
                checks += 1
            changes += len({sum(block_cost[i][z] for i in js)*6//len(js)
                            for js in sets}) > 1
    check(marked >= len(sets)*len(planted) and changes, "tramo sin contraste")
    best = max(map(len, fixed.values()))
    check(best < len(adaptive) and all((h, h//3) in fixed[js] for h, js in partial),
          "cambio de J sin efecto", fixed)
    return ((reserved, len(sets), checks, marked, changes, best, len(adaptive)),
            centers(n, ds, set.union(*good[::2])))


@cache
def cell_count(n, p, a, q, b):
    # Primer representante en [1,pq] para cada pareja distinta.
    first = (a + p*((b-a)*pow(p, -1, q) % q)) or p*q
    return 1+(n-first)//(p*q)


def moments(n, base, extra, labels, masks, pp, qq, mutate=False):
    """En N6 se permite además probar la misma banda con etiquetas distintas."""
    base_pairs = [(p, labels[p]) for p in base]
    aux_pairs = [(h, z) for h, row in extra.items() for z in row]
    s, sp = mass(base), mass(pp)
    beta = sum(F(len(row), h) for h, row in extra.items())
    check(beta <= 3 and not set(base_pairs).intersection(aux_pairs) and
          len(aux_pairs) == len(set(aux_pairs)), "lista inválida", beta)

    def rounding(first, second):
        expected = Counter()
        actual = 0
        for (p, z), (q, v) in product(first, second):
            if p != q:
                actual += cell_count(n, p, z, q, v)
                expected[p*q] += 1
        return actual-sum((F(n*v, d) for d, v in expected.items()), F(0))

    ra = rounding(base_pairs, base_pairs)
    rm = rounding(aux_pairs, aux_pairs)
    ram = rounding(base_pairs, aux_pairs)
    diagonal = sum(F(1, p*p) for p in base)
    cross = sum(F(len(v), h*h) for h, v in extra.items() if h in base)
    # Mutación. Descontar solo los términos idénticos de cada módulo.
    d0 = sum(F(len(v) if mutate else len(v)**2, h*h) for h, v in extra.items())
    histogram = Counter((len(mask.intersection(base)), len(mask.intersection(pp)),
                         len(mask.intersection(qq)), sum(i % h in v for h, v in extra.items()))
                        for i, mask in enumerate(masks, 1))
    first = sum(count*(l+m) for (l, _, _, m), count in histogram.items())
    hole = sum(count for (l, _, _, m), count in histogram.items() if l+m == 0)
    xi = first - n*(s+beta)
    check(abs(xi) <= len(base)+len(aux_pairs), "redondeo individual", xi)
    for a in (F(0), beta/s, F(1, 2), F(7, 3)):
        t = s*(1+a)
        eq = square = w = shift = penalty = mixed = equiv = price = F(0)
        charge = error = error_g = error_m = error2 = F(0)
        for (l, b, x, m), count in histogram.items():
            g = max(0, l-1)
            f = max(0, l+m-1)-g
            e = F(b*x, x+1)/sp-g/s
            r = m*(m-1)+a*a*l*(l-1)-2*a*l*m
            L = (f-a*g)**2-f+(a+F(1, 4))*g
            check(L == ((f-a*g-F(1, 2))**2+F(g-1, 4) if g else f*(f-1))
                  and L >= 0 and (not e or (l >= 2 and f == m)), "L o soporte", a)
            eq += count*r
            square += count*(f-a*g)**2
            w += count*g
            shift += count*f
            penalty += count*L
            mixed += count*l*m
            equiv += count*m*(b/sp-l/s)
            price += count*m*(l > 0)
            charge += count*m*F(b, 1+x)/sp
            error += count*e
            error_m += count*e*m
            error_g += count*e*g
            error2 += count*e*e
        omega = rm + a*a*ra - 2*a*ram
        ledger = n*((beta-a*s)**2-d0-a*a*diagonal+2*a*cross) + omega
        check(eq == ledger, "diagonal de N6", "tamaños",
              [len(row) for row in extra.values()], "desfase", eq-ledger)
        check(mixed == n*(s*beta-cross)+ram, "diagonal cruzada", cross)
        check(abs(omega) <= (len(aux_pairs)+a*len(base))**2, "error firmado")
        check(square+shift+a*a*w == 2*(1+a)*price+ledger and
              shift == n*(s+beta-1)+xi+hole-w, "recuento de F")
        check(price/s == charge+error_m-equiv, "signo de N5")
        check(2*t*abs(error_m-a*error_g) <= square/2+2*t*t*error2,
              "primer cuadrado")
        check(2*t*abs(error_m-a*error_g-error/2) <= penalty+t*t*error2,
              "segundo cuadrado")
        lower = (2*n*(s+beta-1)+2*xi+2*hole-ledger
                 +(a*a-a-F(9, 4))*w+2*t*(equiv-a*error_g-error/2)-t*t*error2)
        check(2*t*charge >= lower, "N4 con todos los restos")
    return len(aux_pairs), int(cross != 0), int(ra > 0), int(rm < 0)


def intervals(ps):
    return [ps[i:j] for i in range(len(ps)) for j in range(i+1, len(ps)+1)]


def split_test(masks, rs):
    # Particiones de distinto tamaño. Incluye cortes dentro de una misma hoja.
    s = mass(rs)
    hist = Counter(tuple(sorted(mask.intersection(rs))) for mask in masks)
    hist = {k: v for k, v in hist.items() if len(k) >= 2}
    loss = sum((len(k)-1)*v for k, v in hist.items())
    @cache
    def diff(group, mask):
        return sum(p in mask for p in group)-mass(group)*len(mask)/s

    counts = 0
    for initial in (1, 2, 4, len(rs)):
        chunks = [rs[i:i+initial] for i in range(0, len(rs), initial)]
        end = 1 << (len(chunks)-1).bit_length()
        chunks.extend([()]*(end-len(chunks)))
        tree = {}
        for depth in range(end.bit_length()):
            width = 1 << depth
            cost = F(0)
            for i in range(0, end, width):
                node = sum(chunks[i:i+width], ())
                tree[(i, width)] = node
                frac = mass(node)/s
                cost += sum(cnt*(sum(p in node for p in mask)-frac*len(mask))**2
                            for mask, cnt in hist.items())
            check(cost <= 8*loss+4*len(rs)**2, "partición", initial, depth)
        for segment in intervals(rs):
            location = rs.index(segment[0]), rs.index(segment[-1])
            i0, i1 = location[0]//initial, location[1]//initial
            partial = {i0, i1}
            nodes = [(i, w) for i, w in tree if i0 < i and i+w <= i1 and
                     not (i0 < (i//(2*w))*2*w and (i//(2*w)+1)*2*w <= i1)]
            selected = sum((tree[key] for key in nodes), ())
            selected += tuple(p for i in sorted(partial) for p in chunks[i] if p in segment)
            check(tuple(sorted(selected)) == segment and
                  max(Counter(w for _, w in nodes).values(), default=0) <= 2,
                  "descomposición", segment, nodes)
            for mask in hist:
                for i in partial:
                    leaf = chunks[i]
                    term = tuple(p for p in leaf if p in segment)
                    check(abs(diff(term, mask)) <= abs(diff(leaf, mask))+mass(leaf)*len(mask)/s,
                          "extremo", i, segment)
            counts += 1
    return counts


def make_profile(n, ps, low, mode):
    classes = {p: (p//2)**2 % p if mode else 0 for p in ps}
    if mode == 2:
        union = {i for p in low for i in range(classes[p] or p, n+1, p)}
        for p in ps[len(low):]:
            rows = Counter(i % p for i in union)
            classes[p] = min(range(p), key=lambda z: (rows[z], -z))
    masks = [frozenset(p for p in ps if i % p == classes[p]) for i in range(1, n+1)]
    return classes, masks


def cut_prices(n, masks, h, reference, cuts):
    """Precios por residuo, supremum interior, cota del término recortado."""
    rows = [Counter() for _ in range(h)]
    for i, mask in enumerate(masks, 1):
        rows[i % h][mask] += 1
    signatures = set(masks)
    den = lcm(*range(1, max(map(len, signatures))+2))
    sr = mass(reference)
    ref = [sum(count for mask, count in row.items() if mask.intersection(reference))/sr
           for row in rows]
    excess = {mask: max(len(mask.intersection(reference))-1, 0) for mask in signatures}

    @cache
    def absolute_error(left, b, x, g):
        e = F(b*x, 1+x)/mass(left) - g/sr
        return abs(e)

    envelope = dict.fromkeys(signatures, F(0))
    min_prices, max_prices = [None]*h, [None]*h
    common = None
    fees = {}
    rounding = F(0)
    for left, right in cuts:
        check(h not in left and h not in reference and not set(left).intersection(right),
              "bandas impropias", h)
        sl = mass(left)
        rounding = max(rounding, len(left)/sl + len(reference)/sr)
        costs = {}
        for mask in signatures:
            b = len(mask.intersection(left))
            x = len(mask.intersection(right))
            costs[mask] = b*(den//(1+x))
            abs_e = absolute_error(left, b, x, excess[mask])
            check(not abs_e or len(mask) >= 2, "error fuera del soporte", mask)
            envelope[mask] = max(envelope[mask], abs_e)
        values = [sum(costs[mask]*cnt for mask, cnt in row.items())/(den*sl)
                  for row in rows]
        fees[left, right] = values
        for z, value in enumerate(values):
            if min_prices[z] is None or value < min_prices[z]:
                min_prices[z] = value
            if max_prices[z] is None or value > max_prices[z]:
                max_prices[z] = value
        diff = sum(abs(value-r) for value, r in zip(values, ref))
        common = diff if common is None else max(common, diff)
    adaptive = [max(abs(lo-r), abs(hi-r))
                for lo, hi, r in zip(min_prices, max_prices, ref)]
    for z, row in enumerate(rows):
        check(adaptive[z] <= rounding + sum(envelope[mask]*cnt for mask, cnt in row.items()),
              "máximo por residuo", h, z)
    check(common <= sum(adaptive), "supremo común")
    return (fees, [a*h/n for a in min_prices], [a*h/n for a in max_prices],
            adaptive, rounding, envelope, int(common < sum(adaptive)))


def projected_rows(n, masks, h, labels, pp, qq, costs):
    projected = [0]*h
    den = lcm(*range(1, len(qq)+2))
    stride = (isqrt(n)//h)*h
    wasted = 0
    separate = 0
    for p in pp:
        first = labels[p] or p
        length = 1+(n-first)//p
        stop = (length//stride)*stride
        table = []
        for z in range(h):
            local = ((z-first)*pow(p, -1, h)) % h
            total = trimmed = 0
            offset = 1+(z % 3)
            for j in range(local, length, h):
                site = first+p*j
                check(site % h == z and p in masks[site-1] and
                      (j-offset) % h == (local-offset) % h, "índices", p, z)
                x = len(masks[site-1].intersection(qq))
                value = den//(1+x)
                total += value
                if j < stop:
                    trimmed += value
            check(0 <= total-trimmed <= den*(isqrt(n)//h+1), "cola", h, p)
            wasted += total != trimmed
            table.append(total)
            projected[z] += total
        separate += min(table)
    check(all(value/(den*mass(pp)) == costs[z] for z, value in enumerate(projected)),
          "coordenadas incompatibles", h)
    return wasted, int(separate < min(projected))


def global_checks(mutate):
    n = 6311
    low, qq, pp, ds = (17, 19), (23, 29, 31), (41, 43, 47), (53, 59, 61)
    rs = low + qq + (37,) + pp
    all_primes = rs + ds
    check(mass(all_primes) < F(2, 5), "masa de la miniatura")
    fixed_cuts = list(product(intervals(pp), intervals(qq)))
    total = distinct = dropped = separated = count_splits = evaluated = 0
    extended = 0
    signs = set()
    for mode in range(3):
        labels, masks = make_profile(n, all_primes, low, mode)
        own = {h: {labels[h]} for h in ds}
        # Incluye masa 0, 1, 2+1/h, 3 y la lista propia.
        lists = [{}, own, {ds[0]: set(range(ds[0]))},
                 {h: set(range(h)) if h != ds[0] else own[h] for h in ds},
                 {h: set(range(h)) for h in ds}]
        if mode == 2:
            count_splits += split_test(masks, all_primes)
        adaptive = {}
        for h in ds:
            for reference in (rs, low):
                fees, lo, hi, sup, cost, env, change = cut_prices(
                    n, masks, h, reference, fixed_cuts)
                evaluated += len(fees)*h
                distinct += change
                if reference == rs:
                    lost, strict = projected_rows(n, masks, h, labels, pp, qq, fees[pp, qq])
                    dropped += lost
                    separated += strict
                    adaptive[h] = {labels[h]} | set(sorted(range(h), key=lo.__getitem__)[:5])
        lists.append(adaptive)
        for extra in lists:
            _, overlap, left, right = moments(n, rs, extra, labels, masks, pp, qq, mutate)
            check(not overlap, "diagonal inesperada")
            signs.add((left, right))
            total += 4
        if mode != 2:
            continue
        extras = {}
        major = dict.fromkeys(set(masks), F(0))
        bound = residue = F(0)
        for h in all_primes:
            omitted = tuple(p for p in all_primes if p != h)
            choices = [p for p in intervals(omitted) if mass(p) >= F(3, 50)]
            pairs = [(p, q) for p, q in product(choices, repeat=2)
                     if h not in p+q and (p[-1] < q[0] or q[-1] < p[0])]
            fees, lo, hi, sup, cost, env, change = cut_prices(n, masks, h, omitted, pairs)
            extended += len(fees)*h
            distinct += change
            for mask, e in env.items():
                major[mask] = max(major[mask], e)
            extra = {z for z in range(h) if z != labels[h] and lo[z] <= F(7, 10)}
            extras[h] = set(sorted(extra, key=lambda z: (-sup[z], z))[:5])
            observed = extras[h] | {labels[h]}
            residue += sum(sup[z] for z in observed)
            bound += len(observed)*cost
        check(sum(F(1+len(v), h) for h, v in extras.items()) <= 3,
              "presupuesto de lista adaptativa")
        aux = [sum(i % h in extras[h] or i % h == labels[h] for h in all_primes)
               for i in range(1, n+1)]
        fee = sum(m*major[mask] for mask, m in zip(masks, aux))
        check(residue <= bound+fee and
              fee**2 <= sum(m*m for m in aux)*sum(major[mask]**2 for mask in masks),
              "envolvente simultánea")
        _, crossed, _, _ = moments(n, all_primes, extras, labels, masks, pp, qq)
        check(crossed and sum(map(len, extras.values())) > 2, "falta la diagonal del mismo primo")
        total += 4
    check(dropped and distinct and separated and len(signs) > 1, "contraste insuficiente")
    return total, count_splits, evaluated, extended, dropped, separated, distinct


def mixed_model():
    """Reparto entero con todas las cuotas mixtas tomadas del intervalo."""
    n = 2430
    ps = (11, 13, 17, 19, 23)
    sizes = dict(zip(ps, (2, 2, 4, 5, 4)))
    labels = [(p, z) for p in ps for z in range(sizes[p])]
    active_mass = sum(F(sizes[p], p) for p in ps)
    check(1 < active_mass < F(51, 50), "no hay presión de cuotas", active_mass)
    rows = {(p, z): set(range(z or p, n+1, p)) for p in ps for z in range(p)}
    quota = {(e, f): len(rows[e] & rows[f]) for e in labels for f in rows
             if e[0] != f[0]}
    # Evaluar todos los polinomios de grado a lo sumo dos en cinco puntos.
    # Cada pareja aparece cinco veces y ninguna terna se repite.
    core = []
    for a, b, c in product(range(5), repeat=3):
        site = tuple((p, z) for i, p in enumerate(ps)
                     if (z := (a*i*i+b*i+c) % 5) < sizes[p])
        core.append(site)
    seen = Counter(edge for site in core for edge in combinations(site, 2))
    check(all(5 == seen[e, f] <= quota[e, f]
          for e, f in combinations(labels, 2) if e[0] != f[0]), "núcleo y parejas")
    mass_checks = weighted_model(core, labels, ps, n)
    sites = list(core)
    for (e, f), count in seen.items():
        sites.extend([(e, f)]*(quota[e, f]-count))
    incidents = Counter(e for site in sites for e in site)
    for e in labels:
        check(incidents[e] <= len(rows[e]), "cuota individual", e)
        sites.extend([(e,)]*(len(rows[e])-incidents[e]))
    check(len(sites) < n, "sin sitios libres")
    sites.extend([()]*(n-len(sites)))
    sites.sort(key=lambda t: -len(t))
    filled = [dict(site) for site in sites]
    forbidden = placed = mixed = zeros = 0
    smallest = n
    for h in ps:
        colors = range(sizes[h], h)
        residual = {(e, z): quota[e, (h, z)] for e in labels if e[0] != h for z in colors}
        vacant = {z: len(rows[h, z]) for z in colors}
        singles = defaultdict(list)
        blank = []
        neighbors = defaultdict(set)
        gain = Counter()
        for i, site in enumerate(sites):
            if h in filled[i]:
                continue
            if len(site) == 1:
                singles[site[0]].append(i)
            elif not site:
                blank.append(i)
            else:
                edges = tuple(combinations(site, 2))
                excluded = set().union(*(neighbors[edge] for edge in edges))
                possible = set(colors)-excluded
                forbidden += len(excluded)
                check(possible, "sin colores", h, i)
                # En esta miniatura se elige codiciosamente entre colores permitidos.
                def score(z):
                    remaining = [residual[e, z] for e in site]
                    return min(remaining), sum(remaining), -gain[z], -z
                z = max(possible, key=score)
                for e in site:
                    residual[e, z] -= 1
                for edge in edges:
                    neighbors[edge].add(z)
                gain[z] += len(site)-1
                filled[i][h] = z
                vacant[z] -= 1
                placed += 1
        check(min(residual.values()) >= 0, "cuota mixta agotada", h, min(residual.values()))
        smallest = min(smallest, min(residual.values()))
        for e, indices in singles.items():
            for z in colors:
                for _ in range(residual[e, z]):
                    filled[indices.pop()][h] = z
                    vacant[z] -= 1
            check(not indices, "sitio individual sin asignar", e, h)
        for z in colors:
            before = len(rows[h, z])-sum(quota[e, (h, z)] for e in labels if e[0] != h)
            check(vacant[z] == before + gain[z] >= 0, "exceso por color", h, z)
            for _ in range(vacant[z]):
                filled[blank.pop()][h] = z
        check(not blank, "relleno incompleto", h)
    observed = defaultdict(set)
    triples = set()
    for i, site in enumerate(filled):
        check(len(site) == len(ps), "fila incompleta", i)
        for e in site.items():
            observed[e].add(i)
        for e, f in combinations(sites[i], 2):
            for h in ps:
                if h not in (e[0], f[0]):
                    key = (e, f, h, site[h])
                    check(key not in triples, "terna mixta repetida", i, key)
                    triples.add(key)
    for e in rows:
        check(len(observed[e]) == len(rows[e]), "tamaño", e)
    for (e, f), target in quota.items():
        check(len(observed[e] & observed[f]) == target, "cuota de pareja", e, f)
        mixed += f[1] >= sizes[f[0]]
    for a, b, c in combinations(ps, 3):
        zero = [(p, 0) for p in (a, b, c)]
        check(not set.intersection(*(rows[e] for e in zero)), "terna de ceros real", zero)
        zeros += bool(set.intersection(*(observed[e] for e in zero)))
    inactive = [e for e in rows if e not in labels]
    changed = sum(len(observed[e] & observed[f]) != len(rows[e] & rows[f])
                  for e, f in combinations(inactive, 2) if e[0] != f[0])
    check(forbidden and zeros and mixed and changed, "partición sin contraste")
    return ((len(core), placed, forbidden, smallest, len(quota), mixed, zeros, changed),
            mass_checks)


def weighted_model(core, labels, ps, n):
    # Misma base de sitios, ahora con correcciones racionales de todas las parejas.
    outcomes = defaultdict(F)
    margin = {e: F(1, e[0]) for e in labels}
    observed = Counter(pair for site in core for pair in combinations(site, 2))
    for site in core:
        outcomes[site] += F(1, n)
        for e in site:
            margin[e] -= F(1, n)
    for e, f in combinations(labels, 2):
        if e[0] == f[0]:
            continue
        left = F(1, e[0]*f[0])-F(observed[e, f], n)
        check(left >= 0, "peso de pareja negativo", e, f)
        outcomes[e, f] += left
        margin[e] -= left
        margin[f] -= left
    for e, value in margin.items():
        check(value > 0, "sitio individual ponderado", e)
        outcomes[(e,)] += value
    outcomes[()] += 1-sum(outcomes.values())
    check(outcomes[()] > 0, "sin espacio de probabilidad")
    sizes = Counter(p for p, _ in labels)
    totals = []
    for order in (1, 2, 3):
        mass_count = 0
        for group in combinations(ps, order):
            compact = defaultdict(F)
            for site, weight in outcomes.items():
                values = dict(site)
                compact[tuple(values.get(p) for p in group)] += weight
            # None agrupa colores inactivos equiprobables con reparto independiente.
            for signature, weight in compact.items():
                count = prod(p-sizes[p] for p, z in zip(group, signature) if z is None)
                if order < 3:
                    check(weight*prod(group) == count, "producto exacto", group, signature)
                else:
                    check(weight*n <= count, "cota de terna ponderada", group, signature)
                    if None not in signature:
                        check(weight*n in (0, 1), "indivisibilidad", group, signature)
                mass_count += count
        check(mass_count == sum(prod(group) for group in combinations(ps, order)),
              "etiquetas ausentes", order)
        totals.append(mass_count)
    return tuple(totals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    joint = global_checks(args.self_test)
    block, frequency = blocks()
    interval, weighted = mixed_model()
    print("CONTROL_OK", "listas", joint, "tramo", block, "frecuencias", frequency,
          "criba", sieve(), "sitios", interval, "pesos", weighted, "cifras", constants())


if __name__ == "__main__":
    main()
