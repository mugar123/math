"""Comprobaciones independientes de B-216. Solo aritmética exacta."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, isqrt, lcm, prod


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def primes(a, b):
    return [p for p in range(a, b) if all(p % k for k in range(2, isqrt(p) + 1))]


def mass(ps):
    return sum(F(1, p) for p in ps)


def degree(size, labels):
    out = [0] * size
    for p, r in labels.items():
        for u in range(r, size, p):
            out[u] += 1
    return out


def sieve():
    # Criba en progresiones, también con módulos compuestos de la nota.
    cap = 13
    small = primes(2, cap + 1)
    mu = {
        d: prod(-1 for p in small if d % p == 0) *
        int(all(d % (p*p) != 0 for p in small))
        for d in range(1, cap + 1)
    }
    phi = {d: sum(gcd(i, d) == 1 for i in range(d)) for d in mu}
    free = sum(F(mu[d]**2, phi[d]) for d in mu)
    queries = exceeds = nonzero = 0
    for r in (1, 2, 6, 12, 30, 37, 41, 97):
        ds = [d for d in mu if gcd(d, r) == 1]
        g = sum(F(mu[d]**2, phi[d]) for d in ds)
        y = {d: F(mu[d], phi[d])/g for d in ds}
        w = {d: d*sum(mu[m//d]*y[m] for m in ds if m % d == 0) for d in ds}
        check(g*r >= free*sum(gcd(i, r) == 1 for i in range(r)),
              "pérdida por módulo", r)
        check(w[1] == 1 and max(map(abs, w.values())) <= cap, "pesos", r)
        form = sum(w[d]*w[e]/lcm(d, e) for d, e in product(ds, repeat=2))
        check(g*form == 1, "cuadrado de Selberg", r)
        for start, length in ((523, 521), (1960, 991), (9511, 1013)):
            counts = Counter()
            weighted = Counter()
            for u in range(start, start + length):
                p = all(u % k for k in range(2, isqrt(u) + 1))
                counts[u % r] += int(p)
                weighted[u % r] += sum(w[d] for d in ds if u % d == 0)**2
            for z in range(r):
                value = weighted[z]
                main = F(length, r)/g
                check(value >= counts[z] and abs(value-main) <= sum(map(abs, w.values()))**2,
                      "clase cribada", r, z, value, counts[z])
                queries += 1
                exceeds += value > main
                nonzero += counts[z] > 0
    check(0 < exceeds < queries and nonzero > 0, "criba sin bordes")
    return queries, exceeds, nonzero


def blocks(mutate):
    # Dos filas prescritas, de dos puntos y un punto por bloque respectivamente.
    y, block_count, r = 5623, 7, 4300
    n = y*block_count
    js = (0, 2, 4, 6)
    qs, ds = primes(211, 451), primes(r, y)[::12]
    check(min(qs)*r > n and max(qs)*n <= r*r and max(ds) < y,
          "márgenes de pasos")
    planted = [(ds[0], 0), (ds[1], ds[1]-1)]
    label = {}
    spare = iter(qs)
    # Construcción desde posiciones absolutas, antes de trasladar.
    for h, z in planted:
        for i in js:
            base = i*y - (i*y % h)
            for u in range(base + z, base + y, h):
                for _ in range(3):
                    q = next(spare)
                    label[q] = u % q
    reserved = len(label)
    label.update({q: 7 for q in spare})
    own = {h: (31*h + 17) % (h-1) for h in ds}
    own.update(planted)
    x, zed = degree(n, label), degree(n, own)
    v = [a+b for a, b in zip(x, zed)]
    den = lcm(*range(1, 2 + max(x)))
    reciprocal = [den//(1+a) for a in x]
    windows = {i: range(max(0, i*y - max(ds)), (i+1)*y) for i in js}
    joint = set().union(*(set(w) for w in windows.values()))
    check(len(joint) == sum(map(len, windows.values())), "envolventes solapadas")
    support = {u for u in joint if x[u]}
    test = {u for u in joint if 2*reciprocal[u] <= den}
    check(len(test)*4 < len(js)*y and test <= support, "soporte del contraste")

    start = {(i, h): i*y if mutate else (i*y//h)*h for h in ds for i in js}
    added = lost = ordinary = anchored = 0
    for h, i in product(ds, js):
        a = own[h]
        s = start[i, h]
        # El test negativo usa el mismo detector que la comprobación ordinaria.
        local = [s+t for t in range(a, y, h)]
        actual = [u for u in range(s, s+y) if u % h == a]
        check(local == actual, "clase desplazada", h, "bloque", i,
              "predicción", local, "sitios reales", actual)
        before = {u for u in range(i*y, (i+1)*y) if u % h == a}
        extra, missing = set(actual)-before, before-set(actual)
        check(len(extra) <= 1 and len(missing) <= 1 and set(actual) <= set(windows[i]),
              "recorte", h, i)
        added += len(extra)
        lost += len(missing)
        anchored += sum(reciprocal[u] for u in actual)
        ordinary += sum(reciprocal[u] for u in before)
    check(added and lost and anchored <= ordinary + den*added,
          "cambio de coste en la fila propia")
    # El término de (2) se contrasta con un recuento en el tramo absoluto.
    for i in js:
        left = F(0)
        for h in ds:
            row = range(own[h], y, h)
            left += F(sum(reciprocal[t + start[i, h]] for t in row), den*h*len(row))
        cost = sum(zed[u]*reciprocal[u] for u in range(i*y, (i+1)*y))
        check(left <= F(2*(den*len(ds) + cost), y*den), "presupuesto de (2)", i)

    pairs = list(permutations(js, 2))
    hits = {h: {} for h in ds}
    seen = 0
    for i, j in pairs:
        parts = defaultdict(set)
        for h in ds:
            k = (start[j, h]-start[i, h])//h
            check(0 < abs(k) < min(qs), "alineamiento de dos bloques", h, i, j)
            parts[(h-r)*n//(r*r)].add(k)
            u, w = start[i, h], start[j, h]
            hits[h][i, j] = sum(v[t+w] for t in range(y) if v[t+u])
            if (h, own[h]) in planted:
                fee = sum(x[t+w] for t in range(own[h], y, h) if v[t+u])
                check(fee >= 3*len(range(own[h], y, h)) and 2*hits[h][i, j] < y,
                      "fila llena en bloque de baja coincidencia", h, i, j)
        check(max(map(len, parts.values())) <= 4, "pisos", i, j)
        # Recuento de (A) por pares de sitios y por diferencias de orígenes.
        for h in ds:
            s = start[i, h]
            d = start[j, h] - s
            sub = sum(x[start[j, h]+t] for t in range(y) if x[s+t])
            ext = 0
            for u in windows[i]:
                if x[u]:
                    target = u+d
                    ext += x[target] if 0 <= target < n else sum(
                        target % q == a for q, a in label.items())
            check(sub <= ext, "extensión por congruencias", i, j, h)
            seen += ext-sub
    adaptive = sum(F(max(hits[h].values()), h) for h in ds)
    fixed = max(sum(F(hits[h][ij], h) for h in ds) for ij in pairs)
    check(adaptive > fixed and seen, "el máximo adaptativo no se distinguió")

    # Todas las clases de cada h, incluidas las no marcadas y las dos longitudes.
    queries = marked = tiny = 0
    budget = mixture = F(0)
    for h in ds:
        per_step = 0
        for a in range(h):
            row = range(a, y, h)
            width = len(js)*len(row)
            vals = [[x[start[i, h]+t] for i in js] for t in row]
            raw = sum(den//(1+b) for rr in vals for b in rr)
            mixed = sum(sum(rr)*sum(b != 0 for b in rr)-sum(rr) for rr in vals)
            denom = len(pairs)*len(row)
            check(2*raw*(denom+mixed) >= den*width*denom, "Jensen", h, a)
            per_step += F(mixed, denom)
            if 2*raw < den*width:
                budget += F(den*width-2*raw, 2*raw*h*h)
            if 4*raw <= den*width:
                marked += 1
                counts = sum(u in test for u in range(a, n, h))
                check(8*(h*counts-len(test)) >= len(js)*y,
                      "desviación en (N2)", h, a, counts)
            else:
                check((h, a) not in planted, "se perdió una fila reservada", h, a)
            tiny += int(len(row) == 1)
            queries += 1
        mixture += per_step/(h*h)
    check(0 < budget <= mixture and marked >= len(planted) and 0 < tiny < queries,
          "presupuesto por residuos", budget, mixture, marked)
    return (reserved, added, lost, queries, marked, seen), sample(test, r, ds, n)


def sample(test, r, ds, n):
    # Ortogonalidad por conteo de parejas y celdas de frecuencia de anchura 1/n.
    bins = Counter()
    energy = 0
    for h in ds:
        c = Counter(u % h for u in test)
        energy += h*sum(a*a for a in c.values()) - len(test)**2
        for i in range(1, h):
            bins[(n*i)//h] += 1
    peak = max(bins.values())
    check(0 < energy <= 14*n*peak*len(test), "muestreo de Fourier", energy, peak)
    # Verificación exacta de las clases y del ancho al aproximar los centros.
    cases = unit = 0
    for index in sorted(bins)[::317]:
        a, b = 2*index+1, 2*n
        height = isqrt(n)
        t = min(range(1, height+1), key=lambda d: abs((d*a+b//2) % b - b//2))
        u = (t*a + b//2)//b
        div = gcd(t, u)
        t, u = t//div, u//div
        beta = abs(t*a-u*b)
        check(beta*height <= b, "aproximación racional", index)
        width = max(t*b, beta*n)
        groups = defaultdict(list)
        for h in ds:
            i = (h*a + b//2)//b
            if 0 < i < h and (n*i)//h == index:
                k = t*i - u*h
                check(k != 0 and abs(k)*n*b <= 4*r*width and gcd(k, t) == 1,
                      "numerador reducido", k, t, h)
                groups[k].append(h)
        check(sum(map(len, groups.values())) == bins[index], "fracción omitida", index)
        for hs in groups.values():
            check(len({h % t for h in hs}) == 1 and
                  (max(hs)-min(hs))*width <= 4*r*t*b,
                  "clase de denominadores", index)
            unit += t == 1
            cases += 1
    return energy, peak, cases, unit


def intervals(ps):
    return [ps[i:j] for i in range(len(ps)) for j in range(i+1, len(ps)+1)]


def partition(total, degrees, rs, size):
    groups = [(p,) for p in rs]
    s = mass(rs)
    checked = 0
    while groups:
        cost = F(0)
        for group in groups:
            ratio = mass(group)/s
            hist = Counter((d, sum(degrees[p][i] for p in group))
                           for i, d in enumerate(total) if d >= 2)
            cost += sum(f*(v-ratio*l)**2 for (l, v), f in hist.items())
        check(cost <= 8*sum(max(0, d-1) for d in total) + 4*len(rs)**2,
              "cuadrados simultáneos", size, groups, cost)
        checked += len(groups)
        if len(groups) == 1:
            break
        groups = [sum(groups[k:k+2], ()) for k in range(0, len(groups), 2)]
    return checked


def absorption(hist, ps, rs, family):
    # Identidad entera de B-204, ahora con más de una clase por h.
    n = sum(hist.values())
    s, p = mass(rs), mass(ps)
    beta = sum(F(len(z), h) for h, z in family.items())
    d0 = sum(F(len(z), h)**2 for h, z in family.items())
    dr = sum(F(1, r*r) for r in rs)
    count = sum(map(len, family.values()))
    scores = []
    for a in (F(1, 2), beta/s, F(4)):
        price = charge = centered = penalty = ledger = 0
        e0 = e2 = eg = em = difference = 0
        for (l, b, x, m), multiplicity in hist.items():
            g = max(0, l-1)
            w = max(0, l+m-1)-g
            residual = (w-a*g)**2-w+(a+F(1, 4))*g
            lower = (w-a*g-F(1, 2))**2 + F(g-1, 4) if g else w*(w-1)
            check(residual == lower and residual >= 0, "residuo entero", a, l, m)
            e = F(b*x, 1+x)/p-g/s
            check(not e or g > 0 and m == w, "soporte del error", l, b, x, m)
            price += multiplicity*m*bool(l)
            charge += multiplicity*m*F(b, 1+x)/p
            difference += multiplicity*m*(l/s-b/p)
            centered += multiplicity*((w-a*g)**2+w+a*a*g)
            penalty += multiplicity*residual
            ledger += multiplicity*(m*(m-1)+a*a*l*(l-1)-2*a*l*m)
            e0 += multiplicity*e
            e2 += multiplicity*e*e
            eg += multiplicity*e*g
            em += multiplicity*e*m
        check(centered == 2*(1+a)*price+ledger, "identidad puntual", a)
        error = ledger - n*((beta-a*s)**2-d0-a*a*dr)
        check(abs(error) <= (count+a*len(rs))**2, "redondeo en (N6)", a, error)
        check(price/s == charge+em+difference and
              abs(difference) <= count*(len(rs)/s+len(ps)/p), "paso de (N5)", a)
        check(2*s*(1+a)*abs(em-a*eg-e0/2) <= penalty + (s*(1+a))**2*e2,
              "absorción en (N4)", a)
        scores.append((price, charge))
    check(len(set(scores)) == 1, "dependencia espuria del parámetro")
    return scores[0]


def global_rows():
    n = 4873
    qs, ps, ds = (11, 13, 17, 19), (23, 29, 31, 37), (43, 47, 53)
    low = (5, 7)
    rs = low + qs + ps + (41,)
    s, den = mass(rs), lcm(*range(1, len(qs)+2))
    lower = {i for p in low for i in range(p, n+1, p)}
    profiles = [{p: 0 for p in rs}, {p: (p//2)**2 % p for p in rs}]
    optimum = {p: 0 for p in low}
    for r in rs[len(low):] + ds:
        rows = Counter(u % r for u in lower)
        optimum[r] = min(range(r), key=lambda z: (rows[z], -z))
    profiles.append(optimum)
    count = splits = differing = tests = unused = 0
    for label in profiles:
        degrees = {r: [int(u % r == label[r]) for u in range(1, n+1)] for r in rs}
        def aggregate(part):
            return list(map(sum, zip(*(degrees[r] for r in part))))
        total = aggregate(rs)
        splits += partition(total, degrees, rs, n)
        av = {(h, z): [] for h in ds for z in range(h)}
        ref = {(h, z): F(h, n)/s*sum(total[u-1] > 0 for u in range(z or h, n+1, h))
               for h, z in av}
        subs = {part: aggregate(part) for part in intervals(ps)+intervals(qs)}
        full = {}
        # La envolvente de |e| se calcula en los tipos de sitio, sin usar la lista B.
        signatures = Counter((l, tuple(degrees[p][i] for p in ps),
                              tuple(degrees[q][i] for q in qs)) for i, l in enumerate(total))
        sup = {sig: F(0) for sig in signatures}
        for ppart, qpart in product(intervals(ps), intervals(qs)):
            b, x = subs[ppart], subs[qpart]
            sp = mass(ppart)
            for sig in signatures:
                l, pb, qx = sig
                b0 = sum(pb[ps.index(p)] for p in ppart)
                x0 = sum(qx[qs.index(q)] for q in qpart)
                e = F(b0*x0, 1+x0)/sp-max(l-1, 0)/s
                sup[sig] = max(sup[sig], abs(e))
            seq = [d*(den//(1+v)) for d, v in zip(b, x)]
            for h, z in av:
                value = F(h*sum(seq[(z or h)-1::h]), den*n)/sp
                av[h, z].append(value)
                if ppart == ps and qpart == qs:
                    full[h, z] = value
                count += 1
        b, x = subs[ps], subs[qs]
        selected = {}
        for h in ds:
            # Segundo recuento en las filas p, con colas y clases globales fijas.
            projected = Counter()
            separate = 0
            for p in ps:
                first = label[p] or p
                last = 1+(n-first)//p
                stride = h*(isqrt(n)//h)
                keep = last//stride*stride
                table = {}
                for z in range(h):
                    a = ((z-first)*pow(p, -1, h)) % h
                    sites = [first+p*j for j in range(a, last, h)]
                    check(all(1 <= u <= n and u % h == z for u in sites),
                          "transformación global", p, h, z)
                    value = sum(den//(1+x[u-1]) for u in sites)
                    rows = range(a, keep, h)
                    cut = sum(den//(1+x[first+p*j-1]) for j in rows)
                    check(0 <= value-cut <= den*(isqrt(n)//h+1),
                          "cola alineada", p, h, z)
                    unused += value > cut
                    table[z] = value
                    projected[z] += value
                separate += min(table.values())
            for z in range(h):
                check(F(h*projected[z], den*n)/mass(ps) == full[h, z],
                      "precio global y por anclas", h, z)
            check(separate <= min(projected.values()), "orden de los mínimos")
            differing += separate < min(projected.values())
            selected[h] = sorted(range(h), key=lambda z: min(av[h, z]))[:3]
        m = [sum(u % h in selected[h] for h in ds) for u in range(1, n+1)]
        hist = Counter(zip(total, b, x, m))
        price, charge = absorption(hist, ps, rs, selected)
        check(charge == sum(full[h, z]*n/h for h in ds for z in selected[h])
              and F(price, n)/s == sum(ref[h, z]/h for h in ds for z in selected[h]),
              "reagrupación de la lista")
        score = sum(max(abs(t-ref[h, z]) for t in av[h, z])/h
                    for h in ds for z in selected[h])
        qweights = [sup[l, tuple(degrees[p][i] for p in ps),
                        tuple(degrees[q][i] for q in qs)] for i, l in enumerate(total)]
        weighted = sum(d*e for d, e in zip(m, qweights))
        rounding = sum(map(len, selected.values())) * (
            len(rs)/s + max(len(pp)/mass(pp) for pp in intervals(ps)))
        check(n*score <= rounding+weighted, "máximo por residuo en (N8)")
        check(weighted**2 <= sum(d*d for d in m)*sum(e*e for e in qweights),
              "Cauchy de la envolvente")
        # La peor consulta por h respecto de la unión inferior en vez de R.
        lo = aggregate(low)
        low_mass = mass(low)
        witness = {}
        value = 0
        for h in ds:
            costs = []
            for z in range(h):
                u = F(h, n)*sum(d > 0 for d in lo[(z or h)-1::h])/low_mass
                costs.append(max(abs(t-u) for t in av[h, z]))
            witness[h] = costs.index(max(costs))
            value += max(costs)/h
        majorant = len(ds)*(len(low)/low_mass+max(len(pp)/mass(pp) for pp in intervals(ps)))
        for i, (l, a, e) in enumerate(zip(total, lo, qweights)):
            mult = sum((i+1) % h == z for h, z in witness.items())
            majorant += mult*(e+abs(max(0, l-1)/s-max(0, a-1)/low_mass))
        check(n*value <= majorant, "máximo por primo frente a la unión inferior")
        tests += sum(min(vs) < max(vs) for vs in av.values())
    check(differing and tests and unused, "coherencia sin contraste")
    return count, splits, differing, tests, unused


def log_bounds(a, b):
    v = F(a-b, a+b)
    cnt = 14
    low = 2*sum(v**(2*i+1)/(2*i+1) for i in range(cnt))
    return low, low + 2*v**(2*cnt+1)/((2*cnt+1)*(1-v*v))


def constants():
    sl, sh = log_bounds(499, 368)
    dl, dh = log_bounds(499, 490)
    check(0 < sl <= sh < F(2, 5) and 0 < dl <= dh < F(1, 50), "masas")
    for tau, lower, upper in [(F(0), 39211, 39212), (F(1, 100), 39598, 39599)]:
        def poly(s, y):
            return tau*(2-tau)*y*y - 2*(1-tau*s)*y + 2*(1-s)
        left = (F(lower, 1000)-1)*dh
        right = (F(upper, 1000)-1)*dl
        check(0 < left < right < 2 and poly(sh, left) > 0 > poly(sl, right),
              "rama pequeña de (N7)", tau, lower, upper)
    check(F(38599, 39000) < F(99, 100) and sh < F(1, 2),
          "masa de listas con pocas clases")
    return "39.212", "39.599"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    sc = sieve()
    block, frequency = blocks(args.self_test)
    print("CONTROL_OK", "criba", sc, "bloques", block, "frecuencias", frequency,
          "anclajes", global_rows(), "cotas", constants())


if __name__ == "__main__":
    main()
