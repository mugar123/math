"""Contrastes finitos de B-208. Solo biblioteca estándar de Python."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm
from random import Random


class Violation(Exception):
    pass


def require(condition, *details):
    if not condition:
        raise Violation(*details)


def margins():
    u, a, v = F(368, 1000), F(39, 100), F(499, 1000)
    r, h, b = F(77, 100), F(78, 100), F(389, 1000)
    exponents = (h - r * v - a, 1 - h - (1 - r) * v,
                 (4 * r - 3) * a - 4 * (h - 2 * b),
                 3 * u - 1, 1 - 2 * v, u - (1 - 2 * u))
    require(exponents == tuple(F(i, 100000) for i in
                               (577, 10523, 2320, 10400, 200, 10400)), "márgenes", exponents)
    p0, t = 10**22, F(1, 10**5)
    require(p0 * t**4 >= 1 and 4 * 20**6 * 4 < 10**11, "cola", p0)
    require(18*t <= F(1, 64) and 16 / (1 - t) < 20, "absorción", t)
    require((1 + F(2, 19))**6 < 2, "celdas pequeñas")
    require((1 - 2*t/(1-t))**4 >= 1 - 9*t, "máximo de las valuaciones")
    return len(exponents)


def rectangle(q, num, den, force_lift):
    """Prueba el paso a Q y cuenta rectángulos con vértice base normalizado."""
    ratios = {}
    for a, b in product(range(-num, num + 1), range(1, den + 1)):
        if not a:
            continue
        r = (a * pow(b, -1, q)) % q
        value = F(a, b)
        require(ratios.setdefault(r, value) == value, "cociente no único", q, r)
    count = failures = 0
    for x0, x, r0 in product(ratios, repeat=3):
        # y0 = 1, r0 = x0/y, r = x/y.
        y = x0 * pow(r0, -1, q) % q
        r = x * pow(y, -1, q) % q
        if r not in ratios:
            continue
        count += 1
        left = ratios[x] * ratios[r0]
        right = ratios[r] * ratios[x0]
        diff = left - right
        require(diff.numerator % q == 0, "congruencia del rectángulo", diff)
        if left != right:
            failures += 1
        if 2*(num*den)**2 < q or force_lift:
            require(left == right, "rectángulo sin margen", q, x0, x, y, left, right)
    return count, failures


def val(x, p):
    def order(a):
        i = 0
        while a % p == 0:
            a //= p
            i += 1
        return i
    return order(x.numerator) - order(x.denominator)


def rational_edges():
    """Comprueba cortes ponderados, incluso para valuaciones negativas."""
    points = sorted({F(a, b) for a in range(-5, 6) if a for b in range(1, 6)})
    xw = {x: F(1 + i % 7, 7) for i, x in enumerate(points)}
    yw = {x: F(1 + i % 5, 5) for i, x in enumerate(reversed(points))}
    cuts = sectors = 0
    for d, e in ((2, 5), (4, 4), (7, 3), (10, 9)):
        edges = [(x, y) for x, y in product(points, repeat=2)
                 if abs((x/y).numerator) <= d and (x/y).denominator <= e]
        mass = sum(xw[x]*yw[y] for x, y in edges)
        for p in (2, 3, 5):
            a, b, joint = Counter(), Counter(), Counter()
            vx = {x: val(x, p) for x in points}
            for x in points:
                a[vx[x]] += xw[x]
                b[vx[x]] += yw[x]
            for x, y in edges:
                i, j = vx[x], vx[y]
                joint[i, j] += xw[x] * yw[y]
                ratio = x/F(p)**i / (y/F(p)**j)
                require(val(ratio, p) == 0 and
                        abs(ratio.numerator)*p**max(0, i-j) <= d and
                        ratio.denominator*p**max(0, j-i) <= e,
                        "reducción de cotas", x, y, p, ratio)
            mn = sum(a.values()) * sum(b.values())
            delta = mass / mn
            for (i, j), w in joint.items():
                change = p**abs(i-j)
                profitable = (w/mass)**4*change >= (a[i]*b[j]/mn)**3
                new = (w/(a[i]*b[j]))**4*a[i]*b[j]*change
                require(profitable == (new >= delta**4*mn), "inducción", p, i, j)
                sectors += 1
                cuts += int(profitable)
    require(0 < cuts < sectors, "cortes triviales", cuts, sectors)
    return cuts, sectors


def neighborhoods():
    """Comprueba la normalización por los grados de los cuatro vértices."""
    a, b = [F(i, 100) for i in (1, 16, 83)], [F(i, 100) for i in (75, 23, 2)]
    cases = pruned = 0
    pairs = list(product(range(3), repeat=2))
    for mask in range(1, 2**len(pairs)):
        edges = {p for k, p in enumerate(pairs) if (mask >> k) & 1}
        delta = sum(a[x]*b[y] for x, y in edges)
        X, Y = set(range(3)), set(range(3))
        while True:
            d = {x: sum(b[y] for y in Y if (x, y) in edges) for x in X}
            e = {y: sum(a[x] for x in X if (x, y) in edges) for y in Y}
            xx = {x for x in X if d[x] >= delta/4}
            yy = {y for y in Y if e[y] >= delta/4}
            if X == xx and Y == yy:
                break
            X, Y = xx, yy
        keep = edges.intersection(product(X, Y))
        rem = sum(a[x]*b[y] for x, y in keep)
        require(rem >= delta/2, "poda", mask)
        norm = best = 0
        for x, y in keep:
            around = 0
            for i, j in keep:
                if (x, j) in keep and (i, y) in keep:
                    around += a[i]*b[j]
                    norm += a[x]*b[y]*a[i]*b[j]/(d[x]*e[y]*d[i]*e[j])
            best = max(best, around/(d[x]*e[y]))
        require(norm >= 1 and best >= delta/16, "vecindades", mask, norm, best)
        cases += 1
        pruned += int(keep != edges)
    return cases, pruned


def sieve():
    ncases = 0
    for D in (3, 5, 11, 16, 25):
        phi = {m: sum(gcd(i, m) == 1 for i in range(1, m+1)) for m in range(1, D+1)}
        mu = {1: 1}
        for m in range(2, D+1):
            mu[m] = -sum(mu[i] for i in range(1, m) if m % i == 0)
        G = sum(F(mu[m]**2, phi[m]) for m in mu)
        y = {m: F(mu[m], phi[m])/G for m in mu}
        coeff = {d: d*sum(mu[m//d]*y[m] for m in mu if m % d == 0) for d in mu}
        require(coeff[1] == 1 and max(map(abs, coeff.values())) <= D, "criba", D)
        main = sum(coeff[i]*coeff[j]/lcm(i, j) for i, j in product(mu, repeat=2))
        require(main == 1/G, "forma cuadrática", D, main)
        for q in (29, 43):
            Y = 6653
            for z in range(q):
                true = 0
                major = F(0)
                for x in range(z or q, Y+1, q):
                    div = [d for d in coeff if x % d == 0]
                    true += len(div) == 1
                    major += sum(coeff[d] for d in div)**2
                require(true <= major and abs(major - Y*main/q) <= D**4, "resto de criba", D, q, z)
                ncases += 1
    return ncases


def row(e, b):
    p, h = e
    m = p*h
    base = b[p] + p * ((b[h] - b[p])*pow(p, -1, h) % h)
    return 1 + (base-1) % m, m


def shifts(m, length, q):
    return {k*m % q for k in range(-(length//m), length//m + 1) if k}


def direct():
    n, R = 3811, 20
    A = ((13, 17, 19), (23, 29, 31))
    primes = A[0]+A[1]
    pairs = [list(combinations(a, 2)) for a in A]
    rng = Random(208)
    profiles = edges = excluded = double = checks = chosen = 0
    for q in (37, 41, 43):
        H = q*R
        B = n//(2*H)
        for trial in range(12):
            b = {p: rng.randrange(p) for p in primes}
            if trial == 0:
                b = {p: 1 for p in primes}
            if trial == 1:
                b = {p: (1 if p in A[0] else H+1) % p for p in primes}
            profiles += 1
            X = {p: set(range(b[p] or p, n+1, p)) for p in primes}
            U = set.union(*X.values())
            charge = Counter(x % q for x in U)
            local = [Counter() for _ in range(B)]
            V, step, selected = {}, {}, {}
            for d, union in enumerate(A):
                for e in pairs[d]:
                    p, h = e
                    c, m = row(e, b)
                    actual = sorted(X[p] & X[h])
                    require(actual == list(range(c, n+1, m)), "fila", q, e)
                    step[e] = shifts(m, H, q)
                    for z in range(q):
                        t = ((z-c)*pow(m, -1, q)) % q
                        match = [x for x in actual if x % q == z]
                        require(match == ([c+m*t] if c+m*t <= n else []),
                                "origen de (B)", q, e, z)
                        checks += 1
                for i in range(B):
                    lo = (2*i+d)*H + 1
                    hi = lo + H
                    for e in pairs[d]:
                        c, m = row(e, b)
                        t0 = (lo-c + m-1)//m
                        V[i, e] = {x % q for x in range(c+m*t0, hi, m)}
                    for z in range(q):
                        sites = range(lo + (z-lo) % q, hi, q)
                        require(len(sites) == R, "borde", lo, z)
                        hit = sum(x in U for x in sites)
                        local[i][z] += hit
                        for L in (2, 3):
                            density = 0
                            keep = set()
                            for x in sites:
                                active = [p for p in union if x in X[p]]
                                density += len(active)
                                for k in range(0, len(active)-L+1, L):
                                    keep.update(combinations(active[k:k+L], 2))
                            require(2*len(keep) >= (L-1)*(density-L*hit),
                                    "grupos de (12)", q, z, i, L)
                            require(all(z in V[i, e] for e in keep), "testigo", q, i, z)
                            selected[i, d, z, L] = keep
            for z in range(q):
                require(sum(c[z] for c in local) <= charge[z], "cota por bloques", q, z)
            for i, j in product(range(B), repeat=2):
                counts = Counter()
                for e, f in product(*pairs):
                    colors = V[i, e] & V[j, f]
                    if step[e] & step[f]:
                        excluded += 1
                        double += int(len(colors) > 1)
                        continue
                    require(len(colors) <= 1, "arista con dos colores", q, e, f)
                    edges += len(colors)
                    counts.update(colors)
                for z, L in product(range(q), (2, 3)):
                    left, right = selected[i, 0, z, L], selected[j, 1, z, L]
                    bad = sum(bool(step[e] & step[f]) for e, f in product(left, right))
                    good = len(left)*len(right)-bad
                    require(counts[z] >= good, "aristas de los grupos", q, i, j, z, good)
                    chosen += good
    require(edges > 0 and excluded > 0 and chosen > 0, "sin contraste de aristas", edges, excluded, chosen)
    return profiles, checks, edges, excluded, double, chosen


def common_anchor():
    p, q, n = 11, 97, 4559
    leaves = (101, 103, 107, 109, 113, 127, 131, 137)
    N = n//p
    halves = (range(N//2), range(N//2, N))
    valid = clashes = 0
    for bp in (1, 5, p):
        for z in (0, 1, 44, 96):
            marks = [t for t in range(N) if t % q == z]
            sub = {h: marks[(i//2) % len(marks)] for i, h in enumerate(leaves)}
            b = {h: (bp+p*sub[h]) % h for h in leaves}
            a = {h: (b[h]-bp)*pow(p, -1, h) % h for h in leaves}
            V = {(d, h): {t % q for t in half if t % h == a[h]}
                 for d, half in enumerate(halves) for h in leaves}
            for h, k in product(leaves, repeat=2):
                if not (sub[h] in halves[0] and sub[k] in halves[1]):
                    continue
                colors = V[0, h] & V[1, k]
                require(z in colors, "clase transformada", h, k, bp)
                if shifts(h, N, q) & shifts(k, N, q):
                    clashes += 1
                else:
                    require(colors == {z}, "dos hojas", bp, z, h, k)
                    valid += 1
    require(valid > 0 and clashes > 0, "sin contraste de hojas", valid, clashes)
    return valid, clashes


def cap_test():
    """Un centro y una hoja especial por primo, como en (19)."""
    Y = 1009
    Q = (101, 103, 107, 109, 113)
    leaves = [i for i in range(263, 1000)
              if all(i % j for j in range(2, isqrt(i)+1))]
    a = {h: 0 for h in leaves}
    for q, h in zip(Q, leaves[-len(Q):]):
        witness = q*((Y//2+q-1)//q)
        require(Y//2 <= witness < Y, "segunda mitad", q, witness)
        a[h] = witness % h
    active = [[h for h in leaves if t % h == a[h]] for t in range(Y)]
    peak = max(map(len, active[1:]))
    raw = []
    for q in Q:
        delta = {h: shifts(h, Y, q) for h in leaves}
        s = [h for t in range(0, Y//2, q) for h in active[t]]
        t = [h for i in range(q*((Y//2+q-1)//q), Y, q) for h in active[i]]
        require(len(set(s+t)) == len(s+t), "hoja repetida", q)
        count = sum(not delta[h] & delta[k] for h in s for k in t)
        require(count*q*q > Y*Y, "aristas brutas", q, count)
        raw.append(count)
    require(peak == 1 and len(active[0]) > 100, "cupo por posición", peak)
    return raw, peak


def balance():
    """Contrasta las dos identidades de momentos sin quitar los restos finitos."""
    n = 3811
    A, T = (13, 17, 19, 23), (29, 31, 37, 41, 43)
    rng = Random(196)
    runs = 0
    for _ in range(6):
        b = {p: rng.randrange(p) for p in A}
        I = range(1, n+1)
        da = [sum(x % p == b[p] for p in A) for x in I]
        lower = [x for x in I if da[x-1]]
        opt = 0
        for q in T:
            charge = Counter(x % q for x in lower)
            b[q] = min(range(q), key=lambda z: charge[z])
            opt += charge[b[q]]
        dt = [sum(x % p == b[p] for p in T) for x in I]
        sa, st = (sum(F(1, p) for p in C) for C in (A, T))
        r = st/sa
        f2 = lam2 = lside = Rcor = 0
        a1 = a2 = hit = mixed = high = 0
        lam = F(1, T[-1])/(sa+st)
        for x, u, v in zip(I, da, dt):
            d = u+v
            g, h = max(0, u-1), max(0, v-1)
            y = int(u > 0 and v > 0)
            a1 += g
            a2 += h
            hit += y
            mixed += v if u else 0
            f2 += (h+y-r*g)**2
            Rcor += v*(v-1)+r*r*u*(u-1)-2*r*u*v
            leaf = int(x % T[-1] == b[T[-1]])
            if d >= 2:
                high += d
                lam2 += (leaf - lam*d)**2
            if x % T[0] == b[T[0]] and x % T[2] == b[T[2]]:
                lside += F(1, 1+leaf)
        require(mixed == opt and f2 + a2 + r*r*a1 + hit == 2*(1+r)*opt+Rcor,
                "cuadrado de B-196", runs)
        require(lam2 <= high + (len(A)+len(T))**2 and high <= 2*(a1+a2+hit),
                "diagonal recortada", runs, lam2)
        require(lam*lam*lside <= 2*(lam2+high), "comparación (15)", runs)
        runs += 1
    return runs


def partition():
    """Parejas redondeadas del centro 1 con un ciclo de ternas en sitios separados."""
    n, q = 3811, 37
    A = (13, 17, 19, 23, 29, 31)
    primes = A+(q,)
    triples = [(a, b, q) for a, b in zip(A, A[1:]+A[:1])]
    active = [set(t) for t in triples]
    for e in combinations(primes, 2):
        target = 1 + (n-1)//(e[0]*e[1])
        used = sum(set(e) <= site for site in active)
        require(target >= used, "déficit de pareja", e)
        active.extend(set(e) for _ in range(target-used))
    multi = len(active)
    for p in primes:
        gap = 1+(n-1)//p - sum(p in site for site in active)
        require(gap >= 0, "cuota individual", p)
        active.extend({p} for _ in range(gap))
    require(len(active) <= n, "demasiados sitios", len(active))
    active.extend(set() for _ in range(n-len(active)))
    colors = {}
    for p in primes:
        remaining = Counter(x % p for x in range(1, n+1))
        c = [None]*n
        for i, site in enumerate(active):
            if p in site:
                c[i] = 1
                remaining[1] -= 1
        require(remaining[1] == 0, "cuota de activa", p)
        for i in range(multi):
            if c[i] is not None:
                continue
            banned = {c[j] for j in range(i) if len(active[i] & active[j]) >= 2}
            choices = [z for z in range(p) if z != 1 and z not in banned and remaining[z] > 0]
            require(choices, "coloración bloqueada", p, i)
            z = max(choices, key=lambda a: remaining[a])
            c[i] = z
            remaining[z] -= 1
        free = [i for i in range(n) if c[i] is None]
        fill = list(remaining.elements())
        require(len(free) == len(fill), "relleno", p)
        for i, z in zip(free, fill):
            c[i] = z
        require(Counter(c) == Counter(x % p for x in range(1, n+1)), "cuotas", p)
        colors[p] = c
    nonarith = free_origins = 0
    for e in combinations(primes, 2):
        m = e[0]*e[1]
        sites = [i for i in range(multi) if set(e) <= active[i]]
        require(len(sites) == 1+(n-1)//m, "redondeo", e)
        for r in primes:
            if r not in e:
                require(len({colors[r][i] for i in sites}) == len(sites),
                        "terna repetida", e, r)
        if q in e:
            continue
        hits = [j for j, i in enumerate(sites) if q in active[i]]
        if hits:
            origin = (1-hits[0]*m) % q
        else:
            origin = next(z for z in range(q) if all((z+k*m) % q != 1 for k in range(len(sites))))
        targets = [k for k in range(len(sites)) if (origin+k*m) % q == 1]
        require(targets == hits, "origen elegido por fila", e)
        free_origins += 1
        nonarith += int(hits != [0])
    require(nonarith > 0 and len(triples) > 1, "sin obstrucción", nonarith)
    model = sum(q in site and len(site) >= 2 for site in active)
    true = sum(any(x % p == 1 for p in A) for x in range(1, n+1, q))
    require(model < true, "mismo coste", model, true)
    return multi, free_origins, nonarith, model, true


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    normal = rectangle(257, 3, 3, False)
    stress = rectangle(17, 2, 2, args.self_test)
    require(normal[0] > 0 and normal[1] == 0 and stress[1] > 0,
            "frontera del levantamiento", normal, stress)
    print("CONTROL_OK", "márgenes", margins(), "rectángulos", normal, stress,
          "cortes", rational_edges(), "vecindades", neighborhoods(), "criba", sieve(), "bloques", direct(),
          "hojas", common_anchor(), "cupo", cap_test(), "momentos", balance(), "partición", partition())


if __name__ == "__main__":
    try:
        main()
    except Violation as exc:
        print("VIOLATION:", *exc.args)
        raise SystemExit(10) from exc
