"""Revisión independiente B-176, §§1–3. Solo enteros y racionales."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def band(n):
    ps = tuple(p for p in range(2, isqrt(n)+1)
               if p**100 > n**37 and p**200 <= n**99
               and all(p % q for q in range(2, isqrt(p)+1)))
    s = sum(Q(1, p) for p in ps)
    require(n * (10*s/3)**300 <= 1, "masa de la banda de ensayo", n)
    require(prod(ps[:3]) > 3*n and ps[-1]**2 < n, "extremos", n)
    return ps


def margins(stats):
    u, v, a, t = Q(37, 100), Q(99, 200), Q(1, 300), Q(123, 500)
    half = Q(1, 2)
    require(3*u > 1 and 2*v < 1 and 1-3*a == 2*v, "potencias base")
    z = Q(25, 173)
    sl = 2*sum(z**i/i for i in (1, 3, 5))
    su = sl + 2*z**7/(7*(1-z*z))
    require(Q(291, 1000) < sl < su < Q(3, 10), "Mertens")
    w49 = Q(219323, 10**7)
    for d, w in ((24, Q(6738, 10**7)), (49, w49)):
        require(sl**2/2-Q(1, d) > w, "umbral B-171", d)
        require(Q(3, 10)**3/8 == Q(27, 8000) < Q(1, d), "dos centros", d)
    require(sum((1+w49)**i/factorial(i) for i in range(11)) > Q(10000, 3599),
            "exponencial")
    corners = []
    for p, q, r in product((u, v), repeat=3):
        k, x = 1-p-q, max(p, q, r)
        require(0 < k < r, "unidades", p, q, r)
        corners.append(x+k/2-r/3)
        stats["vértices"] += 1
    require(max(corners) == Q(46, 100) < v, "factor de K")
    require(1-3*a-(half+v-5*a/3) == Q(1, 1800), "margen de (2)")
    for b, gap in ((Q(0), Q(1, 500)), (a, Q(1, 1125))):
        powers = []
        for y in (u, Q(3, 8), v):
            powers.extend((2*y-2*b, 1-3*b-t,
                           half-8*b/3+max(2*y, half+2*y/3)-2*t))
        require(1-3*b-max(powers) == gap, "margen de (7)", b)
    # Extensiones pendientes. El peso de un bloque es proporcional a (Y/Q)^(1/8).
    for b, exponent in ((Q(0), Q(97, 400)), (a, Q(293, 1200))):
        target = 1-3*b
        require(2*v-2*b < target and 1-3*b+v-3*exponent < target,
                "primeros términos auxiliares", b)
        require(half+3*v/2-5*b/2-exponent == target, "cola auxiliar", b)
        require(exponent-(v-u)/8 > 0, "grados de bloque", b)
    require(min(2-2*Q(1, 8), 1-5*Q(1, 8), Q(3, 2)-3*Q(1, 8)) > 0,
            "suma geométrica")
    require(1-2*u+Q(1, 900) < u and max(corners)+Q(1, 1800) < v,
            "centro racional")


def hit_sets(n, classes):
    # Se genera cada progresión completa, sin resolver el CRT de las parejas.
    labels = defaultdict(list)
    for p, a in classes.items():
        for x in range(a % p or p, n+1, p):
            labels[x].append(p)
    return {x: tuple(sorted(hit)) for x, hit in labels.items() if len(hit) >= 2}


def single_center(stats, corrupt):
    n = 4096
    primes = band(n)
    require(all(n*2**300 <= p**300 for p in primes), "clase 1 ofrecida")
    data = hit_sets(n, dict.fromkeys(primes, 1))
    anchored = sum(comb(max(0, len(h)-1), 2) for h in data.values())
    triples = sum(comb(len(h), 3) for h in data.values())
    require(anchored == comb(len(primes)-1, 2), "ancla en 1")
    require((49*triples)**100 > n**99, "test cúbico insuficiente")
    tested = triples if corrupt else anchored
    require((49*tested)**100 <= n**99, "tope con d₀=49 en el centro 1", tested)
    stats["ancladas"] = anchored
    stats["cúbicas"] = triples


def center_profiles(stats):
    n = 4096
    p0 = band(n)
    ps = p0[:4] + p0[-2:]
    require(hit_sets(n, {23: 0, 29: 1, 37: 2}).get(3887) == (23, 29, 37),
            "tres coordenadas distintas")
    common = prod(ps)
    weights = {p: common//p for p in ps}
    for centers in ((0, 1, 2), (-2*n, 0, 2*n), (1, 30, 1+29*31), (n, n, 1)):
        # Se incluye un grupo vacío, las omisiones y dos grupos con centro igual.
        for word in product(range(-1, 3), repeat=len(ps)):
            group = {p: g for p, g in zip(ps, word) if g >= 0}
            b = {p: centers[j] for p, j in group.items()}
            rows = hit_sets(n, b)
            mass = sum(weights[p] for p in b)
            pair_count = sum(comb(len(h), 2) for h in rows.values())
            expected = sum(weights[p]*weights[q] for p, q in combinations(b, 2))
            require(abs(common**2*pair_count-n*expected) <= common**2*comb(len(b), 2),
                    "redondeo por pareja", b)
            upper, outer, max_anchored = 0, set(), 0
            for j, a in enumerate(centers):
                G = [p for p in group if group[p] == j]
                V = [r for r in b if (b[r]-a) % r]
                upper += sum(weights[p] for p in G)**2 * sum(weights[r] for r in V)
                for p, q in combinations(G, 2):
                    for r in V:
                        # Se resuelve directamente la congruencia del tercer primo.
                        step = p*q
                        residue = (b[r]-a)*pow(step, -1, r) % r
                        k = residue + r*((-a-step*residue)//(step*r)+1)
                        if a+k*step <= n:
                            require(0 < abs(k) < r, "salto", b, p, q, r)
                            outer.add((a+k*step, tuple(sorted((p, q, r)))))
                            stats["saltos"] += 1
            require(4*upper <= mass**3, "masa repetida", b)
            observed = set()
            for x, h in rows.items():
                if len(h) < 3:
                    continue
                chosen, at_center = Counter(), Counter()
                for triple in combinations(h, 3):
                    g, times = Counter(group[p] for p in triple).most_common(1)[0]
                    if times < 2:
                        continue
                    chosen.update(triple)
                    if centers[g] != x:
                        observed.add((x, triple))
                    else:
                        at_center.update((g, p) for p in triple)
                for (g, anchor), total in at_center.items():
                    require(total <= len(b)*sum(i == g for i in group.values()),
                            "coste local", x, g, anchor)
                # Se maximiza por posición entre todos los posibles primeros.
                max_anchored += max(chosen.values(), default=0)
                for p in h:
                    if len(set(group.values())) <= 2:
                        require(chosen[p] == comb(len(h)-1, 2), "partición en dos", b)
                    stats["primeros"] += 1
            require(observed == outer, "tercer acierto", b, observed, outer)
            require(max_anchored <= len(outer)+len(b)**2, "pago del centro", b)
            stats["perfiles"] += 1


# Los caracteres se calculan como polinomios en una raíz primitiva de orden
# r-1. Cada par da un generador y los coeficientes ascendentes de Phi_{r-1}.
CYCLES = {13: (2, (1, 0, -1, 0, 1)), 17: (3, (1, 0, 0, 0, 0, 0, 0, 0, 1)),
          19: (2, (1, 0, 0, -1, 0, 0, 1))}


def integer_value(poly, r):
    # División mónica exacta, antes de leer la constante.
    phi = CYCLES[r][1]
    result = list(poly)
    for i in range(len(result)-len(phi), -1, -1):
        lead = result[i+len(phi)-1]
        for j, a in enumerate(phi):
            result[i+j] -= lead*a
    require(not any(result[1:]), "resto ciclotómico", r, result)
    return result[0]


def multiply(left, right):
    m = len(left)
    out = [0]*m
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                out[(i+j) % m] += x*y
    return tuple(out)


@cache
def transforms(r, seq):
    m, gen = r-1, CYCLES[r][0]
    cycle = [pow(gen, i, r) for i in range(m)]
    require(set(cycle) == set(range(1, r)), "unidades", r)
    c = Counter(x % r for x in seq)
    answer = []
    for h in range(m):
        poly = [0]*m
        for i, residue in enumerate(cycle):
            poly[h*i % m] += c[residue]
        answer.append(tuple(poly))
    return answer


def moment(r, seq, power):
    # Suma sin normalizar de |F|^(2*power) sobre caracteres no principales.
    total = [0]*(r-1)
    for f in transforms(r, seq)[1:]:
        factor = multiply(f, f[:1]+f[:0:-1])
        term = factor
        for _ in range(power-1):
            term = multiply(term, factor)
        total = [x+y for x, y in zip(total, term)]
    return integer_value(total, r)


@cache
def norm_power(seq, power):
    numbers = Counter(prod(t) for t in product(seq, repeat=power))
    length = max(numbers)-min(numbers)+1
    total = Q()
    for r in CYCLES:
        c = Counter()
        for x, count in numbers.items():
            c[x % r] += count
        full = r*sum(x*x for x in c.values())-sum(c.values())**2
        c.pop(0, None)
        raw = moment(r, seq, power)
        require(raw == (r-1)*sum(x*x for x in c.values())-sum(c.values())**2,
                "Parseval multiplicativo", seq, power)
        require(0 <= raw*r <= full*(r-1), "media de las unidades", seq, power)
        total += Q(raw, r-1)
    # La prueba por arcos usa 4*pi*L < 13*L y separación 1/(4*13^2).
    R = min(CYCLES)
    require(R*total <= (4*R*R+13*length)*sum(c*c for c in numbers.values()),
            "criba en intervalo", seq, power)
    return total


def characters(stats):
    # Hay conjuntos iguales, solapados y vacíos. Los múltiplos de r y el
    # cero solo entran en la prueba de (4), donde sí están permitidos.
    for seq in ((-19, -17, -13, -1, 0, 13, 19), (0,), (1, 1, 17, 18, 19)):
        for power in (1, 2, 3):
            norm_power(seq, power)
    sets = ((5,), (7, 11), (5, 7), (5, 7, 11))
    for left, right in product(sets, repeat=2):
        for J in ((-2, -1, 1, 2), (1, 4, 6), (-5, -2, 1), (-3,), ()):
            diff = Q()
            for r, (g, _) in CYCLES.items():
                m = r-1
                counts = Counter(p*q*k % r for p, q, k in product(left, right, J))
                spectra = [multiply(multiply(x, y), z)
                           for x, y, z in zip(*(transforms(r, s) for s in (left, right, J)))]
                principal = integer_value(spectra[0], r)
                require(principal == len(left)*len(right)*len(J), "principal")
                discrepancies = []
                for i in range(m):
                    poly = [0]*m
                    for h in range(1, m):
                        for j, v in enumerate(spectra[h]):
                            poly[(j-i*h) % m] += v
                    exact = integer_value(poly, r)
                    require(principal+exact == m*counts[pow(g, i, r)], "inversión", r, i)
                    discrepancies.append(abs(exact))
                    stats["inversiones"] += 1
                diff += Q(max(discrepancies), m)
            upper = norm_power(J, 3)**2 if J else 0
            for S in (left, right):
                upper *= norm_power(S, 1)**4 * norm_power(S, 2)
            require(diff**12 <= upper, "interpolación", left, right, J)
    # Con factor nulo el principal no puede contar todas las ternas.
    require(integer_value(transforms(13, (0, 1, 2))[0], 13) == 2, "principal con cero")


def envelopes(stats):
    # Dos bloques finos con amplitud relativa a lo sumo 1/8.
    n = 16384
    blocks = ((67, 71, 73), (97, 101, 103, 107, 109))
    for left, right in product(blocks, repeat=2):
        K = Q(n, min(left)*min(right))
        for a in (-2*n, -1, 0, 1, n, n+1, 2*n):
            J = set()
            for p, q in product(left, right):
                step = p*q
                J.update(range((-a)//step+1, (n-a)//step+1))
            J.discard(0)
            require(len(J) <= K+12*K/8+1 and all(0 < abs(k) <= 3*K for k in J),
                    "envolvente", left, right, a)
            stats["envolventes"] += 1


def return_check(n, Y, classes, stats):
    ps = tuple(sorted(classes))
    M, K = len(ps), Q(n, Y*Y)
    require(all(Y <= p <= 2*Y and p**100 > n**37 and p**200 <= n**99
                and all(p % q for q in range(2, isqrt(p)+1)) for p in ps), "bloque")
    require(2*K < Y and Y**3 > n, "unicidad de k")
    rows = {x: h for x, h in hit_sets(n, classes).items() if len(h) >= 4}
    for size in range(len(rows)+1):
        for chosen in combinations(rows, size):
            if not chosen:
                stats["vacíos"] += 1
                continue
            h = min(len(rows[x]) for x in chosen)
            ell = Counter(pair for x in chosen for pair in combinations(rows[x], 2))
            S, count = sum(ell.values()), 0
            for x in chosen:
                here = rows[x]
                bins = defaultdict(set)
                full = set()
                for p, q in combinations(here, 2):
                    for y in chosen:
                        if y == x or p not in rows[y] or q not in rows[y]:
                            continue
                        require(set(here).intersection(rows[y]) == {p, q}, "solape")
                        k = (y-x)//(p*q)
                        require(0 < abs(k) <= K and x+k*p*q == y, "salto de pareja")
                        for r in rows[y]:
                            if r != p and r != q:
                                bins[r, k].add((p, q))
                                full.add((r, k, p, q))
                # Control de la inclusión en el recuento ordenado del §3,
                # que admite la diagonal y desplazamientos fuera del tramo.
                ordered = {(r, k, p, q)
                           for p, q in product(here, repeat=2)
                           for r in ps if r not in here
                           for k in range(-int(K), int(K)+1)
                           if k and (x+k*p*q-classes[r]) % r == 0}
                require(full <= ordered and 2*len(full) <= len(ordered), "retornos ordenados")
                count += len(full)
                stats["retornos"] += len(full)
                # Control de las colisiones del refuerzo. Se certifica el
                # límite dos por cada par de productos distintos por separado.
                collisions = defaultdict(list)
                for (r, k), pairs in bins.items():
                    for a, b in combinations(sorted(pairs), 2):
                        delta = abs(prod(a)-prod(b))
                        require(delta and delta % r == 0 and k % r, "divisor de diferencia")
                        collisions[a, b].append((r, k))
                for witnesses in collisions.values():
                    require(len(witnesses) == len(set(r for r, k in witnesses)) <= 2,
                            "unicidad por módulo")
                    if len(witnesses) == 2:
                        stats["dobles"] += 1
                e = comb(len(here), 2)
                require(len(full)**2 <= 2*M*K*(len(full)+2*e*(e-1)), "Cauchy por saltos")
            lower = (h-2)*sum(c*(c-1) for c in ell.values())
            require(count >= lower >= (h-2)*(Q(S*S, comb(M, 2))-S), "Cauchy por parejas")
            if max(len(rows[x]) for x in chosen) <= 2*h:
                require(lower >= Q(9, 64)*size**2*h**5/(M*M)-2*size*h**3, "inferior de (7)")
            # Última cota sin redondear la raíz. El signo se controla antes del cuadrado.
            excess = (h-2)*(Q(S, comb(M, 2))-1)-4*M*K/(h*(h-1))
            require(excess <= 0 or excess*excess <= 4*M*K, "cota finita auxiliar")
            stats["subconjuntos"] += 1


def returns(stats):
    n, Y = 16384, 61
    ps = tuple(p for p in band(n) if p >= Y)
    return_check(n, Y, {}, stats)
    return_check(n, Y, dict.fromkeys(ps, 1), stats)
    for p, q in combinations(ps[:5], 2):
        others = [r for r in ps if r not in (p, q)]
        for origin, sign in ((1, 1), (n, -1)):
            for length in range(2, (n-1)//(p*q)+2):
                profile = {p: origin, q: origin}
                for i, r in enumerate(others):
                    profile[r] = origin+sign*(i % length)*p*q
                return_check(n, Y, profile, stats)
    # Hay dos divisores primos distintos de un mismo salto entre productos.
    # No se podría sustituir el tope dos por uno en el refuerzo.
    n, Y = 65536, 127
    for x, k in ((1, 1), (n, -1)):
        profile = dict.fromkeys((233, 241, 137, 167), x)
        profile.update(dict.fromkeys((127, 131), x+k*233*241))
        return_check(n, Y, profile, stats)
    require(stats["dobles"] and stats["retornos"] and stats["vacíos"], "fronteras de cola")


def rational_centers(stats):
    # Para los e de esta muestra todos los caracteres toman valores en las
    # raíces cuartas. Se generan por la ley de grupo, sin suponer ciclicidad.
    n = 4096
    primes = (41, 43, 47)
    for e in (2, 3, 4, 5, 6, 8, 10, 12):
        units = [u for u in range(e) if gcd(u, e) == 1]
        chars = []
        for exponents in product(range(4), repeat=len(units)):
            f = dict(zip(units, exponents))
            if all((f[u]+f[v]-f[u*v % e]) % 4 == 0 for u, v in product(units, repeat=2)):
                chars.append(f)
        require(len(chars) == len(units), "dual", e)
        for a in (1, -1, 1-n*e, n*e-1):
            b = {p: a*pow(e, -1, p) % p for p in primes}
            for p, q in combinations(primes, 2):
                step = p*q
                direct = [x for x in range(1, n+1)
                          if x % p == b[p] and x % q == b[q]]
                recovered = []
                for k in range((-a)//step+1, (e*n-a)//step+1):
                    if k % e not in units:
                        continue
                    values = Counter((f[k % e]+f[p % e]+f[q % e]-f[-a % e]) % 4
                                     for f in chars)
                    require(values[1] == values[3], "parte imaginaria")
                    indicator = Q(values[0]-values[2], len(chars))
                    require(indicator == int((a+k*step) % e == 0), "filtro de unidades", e)
                    if indicator:
                        recovered.append((a+k*step)//e)
                        require(0 < abs(k) < 59, "unidad del tercer primo", e, k)
                        for z in range(1, 59):
                            hit = (recovered[-1]*e-a-z) % 59 == 0
                            require(hit == ((k*step-z) % 59 == 0), "tercer primo", e)
                            stats["filtros"] += 1
                require(direct == recovered, "pares del centro racional", e, a, p, q)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    stats = Counter()
    single_center(stats, args.self_test)
    margins(stats)
    center_profiles(stats)
    characters(stats)
    envelopes(stats)
    returns(stats)
    rational_centers(stats)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in stats.items()))


if __name__ == "__main__":
    main()
