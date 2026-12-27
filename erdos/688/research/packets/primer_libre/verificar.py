"""B-185. Controles racionales del recorte, el potencial y el orden de los primos."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def exponential(t, degree):
    # Para 0 <= t <= 1 el truncamiento impar minora exp(-t), el par lo mayora.
    require(0 <= t <= 1, "fuera del intervalo de la exponencial", t)
    return sum((-t)**k / factorial(k) for k in range(degree + 1))


def log_interval(r):
    # log r = 2 atanh((r-1)/(r+1)), r >= 1.
    z = (r - 1) / (r + 1)
    require(0 <= z < 1, "fuera del intervalo del logaritmo", r)
    lo = 2 * sum(z**k / k for k in range(1, 49, 2))
    return lo, lo + 2*z**49 / (49*(1-z*z))


def smoothed(w, d):
    return (1-(1-w)**d) / w


def envelope(t, lows, tails, end, count):
    # La desigualdad puede tener defectos locales. Se cargan solo los positivos.
    total = sum(t)
    s = u = end + sum(lows)
    r = sum(tails)
    err = F(0)
    for mass, low, tail in zip(t, lows, tails):
        u -= low
        err += max(F(0), mass*u - low - tail)
    require(u == end, "recurrencia")
    require((1+total)*end <= s+r+err, "racional")
    err += end * sum(x*x for x in t)/2
    gain = (s-end)**2/(2*s) if s else F(0)
    require(s+r-(1+total)*end+err >= gain, "ganancia cuadrática")
    for z in (F(0), total/2, total):
        # Cota inferior racional, sin confiar en el redondeo del exponencial.
        require((1+total-z)*end <= exponential(z, 15)*s+r+err,
                "potencial", t, lows, tails, end, z)
        count["tangentes"] += 1


def groups(count, mutant):
    # En la primera elección todos los índices tienen la misma media redondeada.
    n, points = 100, range(1, 101)
    c, b = (11, 23, 47), (13, 17)
    grid = c + b
    omega = (F(1, 50), F(1, 25), F(2, 25))
    eta = F(1, 11)
    blocks = {p: next(i for i, v in enumerate((20, 40, 50)) if p <= v)
              for p in grid}
    for zs in product((1, 2), (1, 2), (1, 2), (2, 1), (2, 1)):
        rows = {p: {x for x in points if x % p == z} for p, z in zip(grid, zs)}
        d = {x: sum(x in rows[q] for q in b) for x in points}
        y0 = set(points)
        for cap in ((3, 3, 3), (2, F(3, 2), 1)):
            y = y0.copy()
            low, tail, g, bins = [], [], [], []
            for p, w, k in zip(c, omega, cap):
                first = y & rows[p]
                y -= first
                raw = [smoothed(w, d[x]) for x in first]
                low.append(sum((min(z, k) for z in raw), F(0))/n)
                tail.append(sum((max(0, z-k) for z in raw), F(0))/n)
                g.append({x: min(smoothed(w, d[x]), k) if x in y else F(0)
                          for x in points})
                bins.append(sum(g[-1].values())//(eta*n))
            end = sum(g[-1].values())/n
            require(end >= F(sum(d[x] > 0 for x in y), n), "soporte")
            require(end+sum(low)+sum(tail) <= F(sum(d.values()), n), "masa")
            for i in range(len(c)):
                require(end+sum(low[i+1:]) <= sum(g[i].values())/n,
                        "pérdidas de los grupos futuros")
            envelope(tuple(F(1, q) for q in c), low, tail, end, count)
            for p in grid:
                i = blocks[p]
                same = [j for j in range(len(c)) if bins[j] == bins[i]]
                # El mutante toma el primer índice en vez del último.
                anchor = min(same) if mutant else max(same)
                require(abs(sum(g[i].values())-sum(g[anchor].values())) < n*eta,
                        "redondeo")
                for z in range(p):
                    if p in b and rows[p] and next(iter(rows[p])) % p == z:
                        count["propias"] += 1
                        continue
                    xx = range(z or p, n+1, p)
                    # El núcleo mínimo 1_{d_p=0} es suficiente para probar la dominación.
                    target = sum((smoothed(omega[i], sum(x in rows[q] for q in b
                                                       if q != p))
                                  for x in xx if all(x not in rows[q] for q in c
                                                     if q < p)), F(0))
                    test = sum(g[anchor][x] for x in xx)
                    require(test <= target, "el representante debe ser el último",
                            "p", p, "z", z, "grupo", anchor+1, "suma", test,
                            "consulta", target)
                    if sum(g[min(same)][x] for x in xx) > target:
                        count["primeros_inválidos"] += 1
                    count["consultas"] += 1
            count["perfiles"] += 1
    require(count["primeros_inválidos"] > 0, "ensayo sin contraste")
    # También falla el representante equivocado usando el k_0 exacto de (10).
    require(smoothed(omega[0], 2) > (1+eta*F(1, 10))*smoothed(omega[1], 2),
            "contraensayo con el núcleo completo")


def dynamics(count):
    # Tomamos pérdidas que saturan o superan las presiones, o dejan un error.
    t = (F(1, 9), F(1, 12), F(1, 15))
    for end, mode in product((F(0), F(1, 5), F(1, 2)), product(range(5), repeat=3)):
        u = end
        low, tail = [], []
        for j, k in reversed(list(zip(t, mode))):
            a = j*u
            y, r = ((a, 0), (0, a), (a/3, 2*a/3), (a/4, 0),
                    (F(1, 16), F(1, 8)))[k]
            low.insert(0, y)
            tail.insert(0, r)
            u += y
        envelope(t, low, tail, end, count)
        count["dinámicas"] += 1


def obstruction(count):
    # Sustituto finito de los átomos Poisson, con Bernoulli independientes.
    v, total = F(1, 4), F(1, 5)
    for m in (3, 5, 8, 10, 12):
        t = total/m
        d, cap = m*m, m
        one = v*t/d
        require(v <= (1-t)**m and one <= t*(1-t)**(m-1), "átomos")
        require(v+one*d*m == (1+total)*v, "identidad racional")
        require(exponential(total, 12)*(v+one*d*m) < v, "contraste exponencial")
        # Para todo subgrupo y cualquier orden, el peso truncado de los
        # supervivientes es como máximo v+cap*m*one.
        error = F(0)
        low, tail = [], []
        for i in range(m):
            w = F(1, m**4 * 2**(m-1-i))
            g = smoothed(w, d)
            require(cap <= g <= d and d-g <= w*d*(d-1)/2, "recorte", m, i)
            error += max(F(0), t*(v+cap*m*one)-one*g)
            low.append(cap*one)
            tail.append(one*(g-cap))
            count["bloques_abstractos"] += 1
        require(error <= total*v*(total/m+F(1, 2*m*m)), "coste del modelo")
        envelope((t,)*m, low, tail, v, count)


def order(count):
    # Cálculo de la ganancia con pesos no iguales.
    primes = (11, 13, 17, 19, 23, 29, 31)
    for labels in product(range(3), repeat=len(primes)):
        b = [p for p, j in zip(primes, labels) if j == 1]
        c = [p for p, j in zip(primes, labels) if j == 2]
        t = sum((F(1, p) for p in c), F(0))
        inversions = sum(F(1, p*q) for p in c for q in b if p > q)
        gain = F(0)
        for q in b:
            r = sum((F(1, p) for p in c if p < q), F(0))
            gain += (1/(1+t)-exponential(t-r, 12)/(1+r))/q
        require(gain >= t*inversions/(2*(1+t)**2), "orden", labels)
        if inversions:
            count["estrictos"] += 1
        count["órdenes"] += 1


def segment_pressure(count):
    # En unidades de 1/(n*den) calculamos el defecto real de todas las
    # subfamilias, sin presuponer la desigualdad asintótica en n pequeño.
    n, b, c = 100, (13, 17), (11, 23, 47)
    den = 11*23*47
    full = (1 << n) - 1
    y0 = full ^ sum(1 << (x-1) for x in range(1, n+1) if x % 7 == 4)
    for zs in product((1, 2), repeat=len(b+c)):
        rows = {p: [x for x in range(1, n+1) if x % p == z]
                for p, z in zip(b+c, zs)}
        seg = [sum(1 << (x-1) for x in rows[q][i:i+2])
               for q in b for i in range(0, len(rows[q]), 2)]
        owners = []
        final = y0
        for p in c:
            mask = sum(1 << (x-1) for x in rows[p])
            owners.append(final & mask)
            final &= ~mask
        subsets = [[r for j, r in enumerate(seg) if code >> j & 1]
                   for code in range(1 << len(seg))]
        unions = []
        for chosen in subsets:
            used = 0
            for r in chosen:
                used |= r
            unions.append((used & final).bit_count())
        total = sum(den//p for p in c)
        a = [(r & final).bit_count() for r in seg]
        v = unions[-1]
        repeated = sum(a)-v
        below = sum((r & ~y0).bit_count() for r in seg)
        gap = den*sum(r.bit_count() for r in seg) - (den+total)*v
        err = 0
        records = []
        for flags in product((0, 1), repeat=len(c)):
            mass = sum(den//p for f, p in zip(flags, c) if f)
            paid = sum(r for f, r in zip(flags, owners) if f)
            for family, support in zip(subsets, unions):
                loss = sum((r & paid).bit_count() for r in family)
                err = max(err, mass*support-den*loss)
                count["cortes"] += 1
            variation = sum(abs(mass*y - den*(r & paid).bit_count())
                            for y, r in zip(a, seg))
            records.append((mass, variation))
        for mass, variation in records:
            lhs = den*below+(den-mass)*repeated+variation
            require(lhs <= gap+3*err, "variación en segmentos", zs, mass)
            count["variaciones"] += 1
            if lhs > gap:
                count["requieren_error"] += 1
    require(count["requieren_error"] > 0, "ensayo sin defecto local")


def thresholds():
    # Mismos logaritmos, orientación inferior de cada diferencia.
    _, log2_hi = log_interval(F(2))
    _, low_hi = log_interval(F(25, 18))
    log15_lo, _ = log_interval(F(3, 2))
    t, x = F(2182, 100000), F(12, 10000)
    f = (1-low_hi)*exponential(t, 13) - (log2_hi-t)/(1+t)
    delta = 1/(1+t)-exponential(x, 12)/(1+t-x)
    require(log15_lo-F(22, 1000) > F(383, 1000) and delta > 0, "entrada")
    gap = f + F(383, 1000)*delta - F(1, 50000)
    require(gap > F(3, 10**7), "umbral mixto")
    _, full_hi = log_interval(F(25, 9))
    y = F(21671686, 10**9)
    gap2 = exponential(y, 15)*(1-full_hi+y)-F(1, 50000)
    require(gap2 > F(296, 10**12), "umbral exponencial")
    return int(10**12*gap), int(10**12*gap2)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count = Counter()
    groups(count, args.self_test)
    dynamics(count)
    obstruction(count)
    order(count)
    segment_pressure(count)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in count.items()),
          "márgenes_1e-12", thresholds())


if __name__ == "__main__":
    main()
