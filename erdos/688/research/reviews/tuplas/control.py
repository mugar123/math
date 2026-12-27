"""Revisión de B-172 §§9.1, 9.2 y 9.4. Control entero y racional independiente."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, prod


def require(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def log_bounds(x):
    # log(x) = sum (1-1/x)^j / j. Comparación geométrica del resto.
    require(x >= 1, "dominio de log", x)
    t = 1 - 1 / x
    lo = sum(t**j / j for j in range(1, 97))
    return lo, lo + t**97 / (97 * (1 - t))


def margins():
    u, v, b = Q(37, 100), Q(99, 200), Q(1, 300)
    end = 2 * (v-u)
    require(3*u > 1 and 2*v == 1-3*b and u-b-end > 0, "extremos")
    s, upper = log_bounds(v / u)
    require(upper < Q(3, 10), "masa")
    for x, trunc in ((v/u, 291054756930), (Q(25, 9), 1021651247531),
                     (Q(10000, 3599), 1021929063897)):
        l, h = log_bounds(x)
        require(trunc < 10**12*l <= 10**12*h < trunc+1, "logaritmo", x)
    values = []
    for mode, t, d0, target, cut in (
        ("T", 300, 24, 210, 0), ("T", 200, 49, 21730, 3600),
        ("T", 50, 49, 21935, 3599), ("Q", 3708, 24, 60, 0),
        ("Q", 3703, 49, 21710, 3600)
    ):
        t = Q(t, 10000)
        if mode == "T":
            d = v-t/2
            require(0 <= t < end and 2*d+t == 1-3*b, "escala", t)
            l, h = log_bounds(v/d)
            lo, hi = (s*s-h*h)/2, (upper*upper-l*l)/2
        else:
            require(u <= t < v, "consultas", t)
            l, h = log_bounds(v/t)
            lo, hi = l*l/2, h*h/2
        lo -= Q(1, d0)
        hi -= Q(1, d0)
        w = Q(target, 10**6)
        need = log_bounds(Q(10000, cut))[1]-1 if cut else 0
        require(lo > w > need, "implicación", mode, t)
        k = (10**12 * lo) // 1
        require(k < 10**12 * lo <= 10**12 * hi < k+1, "redondeo")
        values.append(str(k))
    return ",".join(values)


def band(n, H):
    require(H**200 <= n**199 < (H+1)**200, "longitud", H)
    return tuple(p for p in range(2, isqrt(n)+1)
                 if n**37 < p**100 and p**200 <= n**99
                 and all(p % q for q in range(2, isqrt(p)+1)))


def weight(d):
    return comb(d, 2)-max(d-1, 0)


def legal(n, primes):
    t = sum((Q(1, p) for p in primes), Q())
    return n*(10*t)**300 <= 3**300


def grade(n, chosen):
    return sum(weight(sum(x % p == z for p, z in chosen.items()))
               for x in range(1, n+1))


def order_test(fake):
    n, H = 625, 605
    P = band(n, H)
    require(P == (11, 13, 17, 19, 23), "banda")
    require(all((p-1)**300*n <= p**300 for p in P), "ofertas")
    # Se calcula la pérdida libre exacta en los 1 062 347 perfiles.
    b = dict(zip(P, (0, 2, 0, 0, 4)))
    rows = [[sum(1 << x for x in range(z or p, n+1, p)) for z in range(p)]
            for p in P]
    best = n
    for a, c, d, e in product(*rows[:4]):
        union = a | c | d | e
        w = (a & c).bit_count() + ((a | c) & d).bit_count() + ((a | c | d) & e).bit_count()
        best = min(best, w+min((union & f).bit_count() for f in rows[4]))
    found = sum(max(0, sum(x % p == b[p] for p in P)-1) for x in range(1, n+1))
    require(found == best == 17 and prod(P) == 1062347, "óptimo libre")
    # Las mismas ofertas de residuos no nulos, el mismo h=1, distinto orden.
    require(all((b[p]+1) % p for p in P), "aciertos brutos")
    require(not legal(n, P), "hace falta el límite de masa")

    def kept(order):
        A = {}
        for p in order:
            if legal(n, (*A, p)):
                A[p] = (b[p]+1) % p
        return grade(n, A)

    x, y = kept(P), kept(reversed(P))
    require((x, y) == (3, 2) and (222*y)**100 < n**99 < (222*x)**100,
            "orden privado y (21)", x, y)
    # Si h pertenece a Y, la propuesta en 11 falta, así que nunca hay pareja.
    Y = [h for h in range(H) if (b[11]+h) % 11 == 0]
    count = sum((b[11]+h) % 11 != 0 and (b[13]+h) % 13 != 0 for h in Y)
    gap = abs(Q(count, len(Y))-Q(10*12, 11*13))
    bound = Q(10*12, H)
    if fake:
        require(gap <= bound, "CRT sin coste tras condicionar", gap, ">", bound)
    require(gap > bound and len(Y) == 55, "muestra dependiente", gap, len(Y))
    return x, y


def repeated_origins():
    # 71 y 73 coinciden en dos centros interiores. En el primero abundan altas.
    n, H = 100000, 94406
    P = band(n, H)
    b = {71: 1, 73: 1}
    for center, others in ((1, (79, 83, 101, 103, 107, 109, 113, 127)),
                           (5184, (89, 97, 131, 137, 139)),
                           (n, (149, 151, 157))):
        b.update((p, center % p) for p in others)
    require(set(b) < set(P), "perfil parcial")
    low = {p for p in b if p**5 <= n**2}
    positions = {}
    for p in sorted(b):
        for x in range(b[p] or p, n+1, p):
            positions.setdefault(x, []).append(p)
    raw = [(hits[0], q, l, x) for x, hits in positions.items()
           for q, l in combinations(hits[1:], 2)]
    require(len(raw) == len({t[:3] for t in raw}) == grade(n, b), "origen")
    log_two, remainder = log_bounds(Q(2)), log_bounds(Q(2*n, 2**17))
    require(all(122 < 10*(17*x+y) < 123 for x, y in zip(log_two, remainder)),
            "valor de L")
    counts = []
    for L in (123, 2):
        pairs, cost = Counter(), Counter()
        for p, q, l, x in raw:
            if x > n-H:
                cost["borde"] += 1
            elif q not in low:
                cost["cola"] += 1
            elif len(positions[x]) > L*len(low.intersection(positions[x])):
                cost["grado"] += 1
            else:
                pairs[p, q] += 1
        require(cost["borde"] > 0 and cost["cola"] > 0, "descartes")
        require((L == 2) == (cost["grado"] > 0), "prueba de recorte")
        require(cost["cola"] <= sum(comb(len(set(hits)-low), 2)
                                    for hits in positions.values()), "parejas altas")
        require(L*cost["grado"] <= sum(len(hits)**2 for hits in positions.values()),
                "grado desproporcionado")
        for (p, q), k in pairs.items():
            origins = [hits for hits in positions.values() if p in hits and q in hits]
            extra = sum(len(low.intersection(hits))-2 for hits in origins)
            require(extra <= len(low)-2 and len(origins) <= (n+p*q-1)//(p*q),
                    "otros primos bajos")
            require(k <= L*(2*len(origins)+extra), "codegrado", p, q, k)
        counts.append(pairs[71, 73])
    require(counts == [13, 5], "multiplicidad", counts)
    return counts


def dual_all_events():
    # Para cada residuo de sustitución r y peso W, verificar sum_h r²/W.
    # Por Cauchy esto cubre a la vez todos los indicadores Y e incluso V reales.
    n, H = 625, 605
    P = band(n, H)
    D = prod(P)
    gram = (H+3*max(P)**2)*max(Q(p-1, p*p) for p in P)
    samples = 0
    for size in range(3, len(P)+1):
        for R in combinations(P, size):
            # Se vuelve a tomar el mínimo en R. Todos los b_p valen 1.
            for d in (Q(2, 5), Q(9, 20), Q(99, 200)):
                low = {p for p in R if p**d.denominator <= n**d.numerator}
                triples = [(R[0], q, l) for q, l in combinations(R[1:], 2)
                           if q in low]
                if not triples:
                    continue
                pq, one, mean = Counter(), Counter(), 0
                for p, q, l in triples:
                    pq[p, q] += D//l * (l-1)
                    one[p] += D//(q*l) * (q-1)*(l-1)
                    mean += D//(p*q*l) * (p-1)*(q-1)*(l-1)
                costs = [Counter() for _ in range(3)]
                for h in range(H):
                    hits = {p for p in R if (1+h) % p != p//2}
                    S = len(low & hits)
                    a = D*sum({p, q, l} <= hits for p, q, l in triples)
                    b = sum(k for (p, q), k in pq.items() if {p, q} <= hits)
                    c = sum(k for p, k in one.items() if p in hits)
                    require(a <= D*weight(len(hits)), "presupuesto en 1+h")
                    for i, (delta, w) in enumerate(((a-b, comb(S, 2)),
                                                     (b-c, S), (c-mean, 1))):
                        require(w or delta == 0, "peso cero")
                        if w:
                            costs[i][w] += delta**2
                scales = (D*D*len(triples), sum(t*t for t in pq.values()),
                          sum(t*t for t in one.values()))
                for i, buckets in enumerate(costs):
                    require(sum(Q(r2, w) for w, r2 in buckets.items()) <= gram*scales[i],
                            "criba para toda prueba", R, d, i)
                    samples += 1
    return samples


def private_queries():
    n, H = 1700, 1637
    P = band(n, H)
    require(P == (17, 19, 23, 29, 31, 37) and legal(n, P), "árbol")
    require(all((p-1)**300*n <= p**300 for p in P), "tamaño")
    universe = (1 << len(P))-1
    # Un bit 1 significa omisión privada adicional de probabilidad 1/16.
    masks = [(m, 15**(6-m.bit_count())) for m in range(64)]
    paths = useful = changed = 0
    for seed in range(2):
        i = 2*seed

        def play(residues, mark):
            # Lotes (19,23), (17), (31), (29,37). Se omite un residuo del menú.
            answer = [-1]*6
            banned = [-1]*6

            def send(j, z):
                banned[j] = z % P[j]
                if not mark >> j & 1 and residues[j] != banned[j]:
                    answer[j] = residues[j]

            for j in (1, 2, 0):
                send(j, j+seed)
            first = answer[i]
            send(4, 3*first+1)
            j = 1 if first == -1 else 2-i
            again = answer[i]
            late = answer[j]
            send(3, late+again)
            send(5, 2*late-again)
            kept = sum(1 << k for k, z in enumerate(answer) if z != -1)
            return (first, again, j, late), banned, kept

        obs, offers, _ = play((0,)*6, universe)
        queried = (1 << i) | (1 << obs[2])
        R = universe ^ queried
        anchor = R & -R
        all_hits = 0
        for h in range(H):
            residues = tuple((1+h) % p for p in P)
            raw = sum(1 << k for k in range(6) if residues[k] != offers[k])
            must = queried & raw
            all_hits += must.bit_count()
            # Todas las coincidencias triples proceden del centro 1.
            T = weight((raw & R).bit_count()) if raw & anchor else 0
            useful += int(T > 0)
            mass = total = winners = 0
            for mark, w in masks:
                trace, menus, final = play(residues, mark)
                paths += 1
                if must & ~mark:
                    changed += int(menus != offers)
                    continue
                require(trace == obs and menus == offers and final == raw & ~mark,
                        "camino con omisiones", seed, h, mark)
                left = weight(final.bit_count()) if final & anchor else 0
                mass += w
                total += w*left
                if 2*left > T:
                    winners += w
            require(mass == 16**(6-must.bit_count()), "probabilidad del camino")
            require(total*16**3 == mass*T*15**3, "supervivencia", seed, h)
            require(T == 0 or 2*winners >= mass, "umbral estricto")
        center = H*sum(Q(p-1, p) for j, p in enumerate(P) if queried >> j & 1)
        require(abs(all_hits-center) <= queried.bit_count(), "esperanza de aciertos")
    require(changed > 0 and useful > H, "ramas sin y con cambios")
    return paths, useful


def averaged_first():
    # Aparte del dictamen. Numeradores de los pesos de primer primo promediado.
    cases = 0
    for degree in range(1, 10):
        for r in range(1, degree+1):
            edges = {}
            rows = Counter()
            for triple in combinations(range(degree), 3):
                mult = sum(p < r for p in triple)
                if mult >= 2:
                    edges[sum(1 << p for p in triple)] = mult
                    for p in triple:
                        rows[p] += mult
            require(sum(edges.values()) == r*(weight(degree)-comb(degree-r, 2)),
                    "cargo por posición")
            require(max(rows.values(), default=0) <= 2*r*(degree-1), "incidencia")
            for kept in range(1 << degree):
                used = sum(w for t, w in edges.items() if t & kept == t)
                require(used <= r*weight(kept.bit_count()), "subfamilia trasladada")
                cases += 1
    # Certificado de la variante para el corte 0,36.
    s, upper = log_bounds(Q(99, 74))
    tail = log_bounds(Q(495, 485))[1]
    result = (s*s-tail*tail)/2-Q(1, 49)-2*upper/10000
    require(upper+Q(1, 10000) < Q(3, 10) and
            result > Q(21681, 10**6) > log_bounds(Q(25, 9))[1]-1+Q(1, 50000),
            "margen de la variante")
    return cases


def signed_rows():
    # Misma variante. Las sumas en módulo permiten signos dependientes de i y h.
    n, H = 625, 605
    P = band(n, H)
    theta = {p: Q(p-1, p) for p in P}
    constant = (H+3*max(P)**2)*max(t*(1-t) for t in theta.values())
    tests = 0
    for r in (2, 3, 4, 5):
        low = set(P[:r])
        for group in (P[:r], P[r:]):
            if not group:
                continue
            terms = []
            pq = Counter()
            for i in group:
                for j, k in combinations([p for p in P if p != i], 2):
                    mult = len(low & {i, j, k})
                    if mult >= 2:
                        require(j in low and (i in low or k in low), "orden de filas")
                        w = Q(mult, r)
                        terms.append((i, j, k, w))
                        pq[i, j] += w*theta[k]
            first, second = Q(), Q()
            for h in range(H):
                A = {p for p in P if (h+1) % p != p//2}
                si = len(A.intersection(group))
                s0 = len(A.intersection(low))
                if not si:
                    continue
                x, y = Counter(), Counter()
                for i, j, k, w in terms:
                    if i in A and j in A:
                        x[i] += w*((k in A)-theta[k])
                for (i, j), u in pq.items():
                    if i in A:
                        y[i] += u*((j in A)-theta[j])
                if s0:
                    first += sum(map(abs, x.values()), Q())**2/(si*s0)
                else:
                    require(not x, "ninguna segunda etiqueta")
                second += sum(map(abs, y.values()), Q())**2/si
            require(first <= constant*sum(t[3] for t in terms), "primera sustitución")
            require(second <= constant*sum(w*w for w in pq.values()), "segunda sustitución")
            tests += 2
    return tests


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    x, y = order_test(args.self_test)
    c, t = repeated_origins()
    count = dual_all_events()
    paths, useful = private_queries()
    print(f"CONTROL_OK orden={x},{y} codegrados={c},{t} cribas={count} "
          f"partidas={paths} traslaciones_útiles={useful} cotas_1e12={margins()} "
          f"variante={averaged_first()},{signed_rows()}")


if __name__ == "__main__":
    main()
