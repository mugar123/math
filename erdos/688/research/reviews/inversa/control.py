"""B-168. Pruebas finitas de la inversa y de los errores de criba."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, isqrt, prod


def require(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def mass(group):
    return sum((Q(1, p) for p in group), Q())


def row(n, p, z):
    # El bit i representa la posición i+1, incluido el extremo derecho.
    return sum(1 << i for i in range((z-1) % p, n, p))


def cost(rows):
    used = w = 0
    for hit in rows:
        w += (used & hit).bit_count()
        used |= hit
    return w


def band(n):
    return tuple(p for p in range(2, isqrt(n)+1)
                 if p**100 > n**37 and p**200 <= n**99
                 and all(p % k for k in range(2, isqrt(p)+1)))


N = 605
P = band(N)
M = {p: p//4 for p in P}
ROWS = {p: [row(N, p, z) for z in range(p)] for p in P}
LAW = {frozenset(S): prod(M[p] if p in S else p-M[p] for p in P)
       for k in range(len(P)+1) for S in combinations(P, k)}


def minima():
    # Una sola enumeración con el símbolo de omisión en cada coordenada.
    best = dict.fromkeys(LAW, 2*N)
    seen = dict.fromkeys(LAW, 0)

    def visit(i, selected, used, w):
        if i == len(P):
            seen[selected] += 1
            if w < best[selected]:
                best[selected] = w
            return
        p = P[i]
        visit(i+1, selected, used, w)
        enlarged = selected | {p}
        for hit in ROWS[p]:
            visit(i+1, enlarged, used | hit, w + (used & hit).bit_count())

    visit(0, frozenset(), 0, 0)
    full = best[frozenset(P)]
    require(sum(LAW.values()) == prod(P) and full > 0, "ley de T")
    for S, w in best.items():
        require(seen[S] == prod(S), "enumeración incompleta", S)
        require((w == 0) == (len(S) < 2), "pérdida nula", S)
        for p in S:
            require(0 <= w-best[S-{p}] <= (N+p-1)//p, "sensibilidad", S, p)
    # c_{1/4}=1/28. La conclusión asintótica no es un mínimo punto a punto.
    bad = Q(sum(LAW[S] for S in LAW if 28*best[S] < full), prod(P))
    require(0 < bad < 1, "umbral sin término de error")
    require((full, bad) == (17, Q(750060, 1062347)), "contraste del relevo")
    return full, bad


def conditional():
    # Celdas definidas por el número de aciertos en un conjunto fijo y por
    # la paridad. Se controla exp(2 suma de desviaciones cuadráticas) por arriba.
    cells = set()
    for A in LAW:
        for j in range(len(A)+1):
            cells.add(frozenset(S for S in LAW if len(S & A) == j))
        cells.add(frozenset(S for S in LAW if len(S & A) % 2 == 0))
    for C in cells:
        den = sum(LAW[S] for S in C)
        sq = Q()
        for p in P:
            marginal = Q(sum(LAW[S] for S in C if p in S), den)
            sq += (marginal-Q(M[p], p))**2
        t = 2*sq
        require(t < 26, "dominio de la serie")
        upper = sum(t**k/factorial(k) for k in range(25)) + t**25/factorial(25)/(1-t/26)
        require(den*upper <= prod(P), "desviación condicional", t, den)
    return len(cells)


def fill():
    menus = {p: (1, 0, *range(2, M[p])) for p in P}
    count = 0
    for T in LAW:
        # Se eligen las filas marcadas antes de usar ninguna moneda de relleno.
        fixed = [ROWS[p][menus[p][(sum(T)+p) % M[p]]] for p in T]
        rest = [p for p in P if p not in T]
        options = [[ROWS[p][z] for z in menus[p]] for p in rest]
        den = prod(map(len, options))
        scores = [cost((*fixed, *more)) for more in product(*options)]
        count += len(scores)
        mu = Q(sum(scores), den)
        variance = Q(sum(w*w for w in scores), den)-mu**2
        require(variance <= sum(Q((N+p-1)//p)**2 for p in rest), "varianza condicional")
        s, k = mass(rest), len(rest)
        holes = spread = Q()
        for x in range(1, N+1):
            v = [Q(int(x % p in menus[p]), M[p]) for p in rest]
            spread += (sum(v)-s)**2
            if all(not (a >> (x-1)) & 1 for a in fixed):
                holes += prod(1-z for z in v)
        inc = sum(a.bit_count() for a in fixed)
        inc += sum(Q(sum(a.bit_count() for a in opts), len(opts)) for opts in options)
        require(mu == inc-N+holes, "relleno por posición", T)
        diagonal = sum((Q(1, p)+Q(1, N))/M[p] for p in rest)
        require(spread/N <= diagonal + (k*(k-1)+2*s*k)/N, "redondeo de V", T)
    # Cada menú conserva marginal uniforme, pero la moneda compartida cambia el átomo cero.
    a, b = menus[17], menus[19]
    together = Q(sum(i != 1 and j != 1 for i, j in zip(a, b)), len(a))
    separate = Q(sum(i != 1 and j != 1 for i, j in product(a, b)), len(a)*len(b))
    require((together, separate) == (Q(3, 4), Q(9, 16)), "moneda común")
    return count


def uniform_witness(data, f0):
    # Se ponderan las tres posibilidades de residuo de cada primo opcional
    # por igual. Su probabilidad de aparición es M[p]/p. En un perfil de grado
    # d, cada uno de los d aciertos tiene peso 1/d de ser testigo.
    den = sum(y[0] for y in data)
    t, w, u, eps = (sum(y[0]*y[i] for y in data)/den for i in range(1, 5))
    rho = {p: Q(sum(y[0] for y in data if p in y[5]), den) for p in P}
    beta = min(rho.values())
    bound = err_crt = loss = pairs = Q()
    for x in range(1, N+1):
        m, r = {}, {}
        for p in P:
            hits = [(weight, d[x]) for weight, _, _, _, _, v, d in data if v.get(p) == x % p]
            m[p] = Q(sum(i for i, _ in hits), den)
            r[p] = sum((Q(i, den*j) for i, j in hits), Q())
        a, b = sum(r.values()), sum(m.values())
        first = a*a-sum(v*v for v in r.values())
        pairs += first
        bound += first+a*(b-a)+sum((m[p]-r[p])**2 for p in P)
        err_crt += b*b-sum(v*v for v in m.values())-t*t
        selected = [m[p]/rho[p] for p in P]
        value = sum(selected)-1+prod(1-v for v in selected)
        require(beta**2*value <= beta*(b-a)+first/2, "testigo uniforme")
        loss += value
    err = err_crt/N+t*t*(1-f0)+2*(u-w)+t*eps
    require(pairs <= bound <= N*(2*w+err), "término recuperado")
    require(beta**2*loss <= N*((beta+1)*w+err/2), "constante reforzada")


def words(altered):
    # Dos listas con repeticiones, términos diagonales y tres etiquetas comunes.
    a, b = (11, 11, 13), (11, 13, 17)
    cases = changed = 0
    for center in (1, 0, N):
        base = {p: center % p for p in set(a+b)}
        F = {}
        removed = {p: {} for p in P}
        for x in range(1, N+1):
            pairs = [(p, q) for p, q in product(a, b)
                     if p != q and x % p == base[p] and x % q == base[q]]
            if pairs:
                F[x] = Q(sum(p*q for p, q in pairs), len(a)*len(b))
                for l in P:
                    removed[l][x] = Q(sum(p*q for p, q in pairs if l not in (p, q)),
                                      len(a)*len(b))
        f0 = sum(F.values())/N
        profiles, weighted = [], []
        for shifts in product((None, 0, 1, -1), repeat=2):
            v = base | {p: (center+h) % p for p, h in zip(P[-2:], shifts) if h is not None}
            t = mass(v)
            d = [0]+[sum(x % p == z for p, z in v.items()) for x in range(1, N+1)]
            g = [max(0, j-1) for j in d]
            w, u = Q(sum(g), N), t*t*sum(F[x]/d[x] for x in F)/N
            errors, stronger = {}, {}
            for l in P:
                by_z = [Q() for _ in range(l)]
                for x in F:
                    by_z[x % l] += t*t*removed[l][x]/d[x]
                for x, val in enumerate(g):
                    by_z[x % l] -= val
                errors[l] = [l*y/N for y in by_z]
                # En la esperanza exacta de H quedan (d-I_l)(d-I_l-1) pares.
                if l in v:
                    for x in range(1, N+1):
                        if x % l == v[l]:
                            by_z[v[l]] += Q(2*g[x], d[x])
                            require(Q((d[x]-1)*(d[x]-2), d[x]) ==
                                    g[x]-Q(2*g[x], d[x]), "corrección de la fila")
                stronger[l] = [l*y/N for y in by_z]
            eps = max(Q(), *(max(item) for item in errors.values()))
            extra = max(Q(), *(max(item) for item in stronger.values()))
            weight = prod(M[p] if p in v else 3*(p-M[p]) for p in P[-2:])
            weighted.append((weight, t, w, u, extra, v, d))
            profiles.append((v, t, d, g, w, u, errors, eps))

        uniform_witness(weighted, f0)
        for left, right in product(profiles, repeat=2):
            v, t, d, g, w, u, errors, eps = left
            vp, tp, dp, gp, wp, up, _, epsp = right
            # Esta identidad usa exactamente las dos etiquetas de cada ocurrencia.
            gd = Q(sum(z*y for z, y in zip(g, dp)), N)
            query = t*t*sum(F[x]*(dp[x]-2)/d[x] for x in F)/N
            require(query-gd == sum(errors[l][z]/l for l, z in vp.items()), "dos etiquetas")
            for x in F:
                lhs = t*t*dp[x]/d[x]+tp*tp*d[x]/dp[x]
                rhs = t*t+tp*tp if altered else 2*t*tp
                require(lhs >= rhs, "comparación de masas", x, t, tp, d[x], dp[x], lhs, rhs)
                changed += int(lhs < t*t+tp*tp)
            gg = Q(sum(z*y for z, y in zip(g, gp)), N)
            cross = gd+Q(sum(z*y for z, y in zip(d, gp)), N)
            lower = 2*t*tp*f0-2*u-2*up-tp*eps-t*epsp
            require(lower <= cross <= 2*gg+w+wp, "intercambio de grados")
            common = sum(ROWS[p][z].bit_count() for p, z in v.items() if vp.get(p) == z)
            dd = Q(sum(z*y for z, y in zip(d, dp))-common, N)
            shared = v.keys() & vp.keys()
            rounding = Q(len(v)*len(vp)-len(shared), N)
            require(abs(dd-t*tp+sum(Q(1, p*p) for p in shared)) <= rounding, "pares distintos")
            remainder = t*tp*(1-f0)+(u-w)+(up-wp)+(tp*eps+t*epsp)/2
            require(0 <= dd-gg <= Q(3, 2)*(w+wp)+remainder+rounding, "error de (20)")
            cases += 1
    require(changed > 0, "ninguna masa distingue las dos cotas")
    return cases, changed


def rounding():
    # Una ley correlacionada por celda. Cada fila sale de una copia independiente
    # de la celda condicionada a la presencia de su primo. Se enumeran las copias.
    count = 0
    mixed = False
    for k in (1, 2, 3):
        data = []
        for S, weight in LAW.items():
            if not {11, 13} <= S or len(S) == 2+k:
                continue
            hits, seen = {}, 0
            for p in sorted(S):
                z = 1 if p in (11, 13) else (1 + sum(S) % 3) % p
                h = ROWS[p][z]
                hits[p] = (h, h & ~seen)
                seen |= h
            data.append((hits, weight))
        total = sum(w for _, w in data)
        prob = {p: Q(sum(w for H, w in data if p in H), total) for p in P}
        avg = sum(w*cost(h for h, _ in H.values()) for H, w in data)
        phi = pairs = 0
        for i in range(N):
            m = [sum(w for H, w in data if p in H and (H[p][0] >> i) & 1) for p in P]
            r = [sum(w for H, w in data if p in H and (H[p][1] >> i) & 1) for p in P]
            a, b = sum(r), sum(m)
            value = 2*a*b-a*a-sum(x*x for x in m)
            diff = a*a-sum(x*x for x in r)
            require(value >= diff >= 0, "primer testigo", i+1)
            phi += value
            pairs += diff
        direct = 0
        for (H, w), (J, z) in product(data, repeat=2):
            for p, (h, r) in H.items():
                for q, (j, t) in J.items():
                    direct += w*z*((h & j).bit_count()-((h ^ r) & (j ^ t)).bit_count()
                                   - (p == q)*(h & j).bit_count())
        require(phi == direct, "promedio de (20)")
        for beta in (Q(1, 10), Q(1, 6), Q(21, 100), Q(1, 4)):
            good = [p for p in P if prob[p] >= beta]
            other = [p for p in P if p not in good]
            mixed |= len(good) > 2 and bool(other)
            options = [[(H[p], w) for H, w in data if p in H] for p in good]
            den = prod(sum(w for _, w in opts) for opts in options)
            incurred = extras = filled = completed = 0
            for choices in product(*options):
                weight = prod(w for _, w in choices)
                rows = [h for (h, _), _ in choices]
                first = [r for (_, r), _ in choices]
                incurred += weight*cost(first)
                extras += weight*sum((h ^ r).bit_count() for h, r in zip(rows, first))
                filled += weight*cost(rows)
                completed += weight*cost(rows + [ROWS[p][0] for p in other])
                count += 1
            require(filled <= incurred+extras, "reponer no primeros")
            require(2*beta**2*incurred*total**2 <= pairs*den, "parejas independientes")
            require(beta*extras*total <= avg*den, "coste de reposición")
            require(completed-filled <= den*(N*mass(other)+len(other)), "primos excepcionales")
    require(mixed, "faltan celdas con exclusión parcial")
    return count


def gram():
    # Certificado de (23) para todo f en este intervalo. Por dualidad basta la
    # positividad de diag(p(n+3Q²)) - Gram(p X_{p,z} - 1). Eliminación de Bareiss.
    vectors = [(p, h, h.bit_count()) for p in P for h in ROWS[p]]
    size = len(vectors)
    a = [[N+p*q*(h & j).bit_count()-p*s-q*t for q, j, t in vectors]
         for p, h, s in vectors]
    for i, (p, _, _) in enumerate(vectors):
        for j in range(size):
            a[i][j] = (p*(N+3*max(P)**2) if i == j else 0)-a[i][j]
    prev = 1
    for i in range(size):
        pivot = a[i][i]
        require(pivot > 0, "menor principal de la criba", i)
        for j in range(i+1, size):
            for k in range(j, size):
                v, rem = divmod(pivot*a[j][k]-a[i][j]*a[i][k], prev)
                require(not rem, "pérdida de exactitud en la eliminación")
                a[j][k] = v
        prev = pivot
    # Con constante 1 exacta falla ya en un solo primo.
    x, y = ROWS[13][1:3]
    require(x.bit_count() == y.bit_count() and 13*x.bit_count() > N, "extremos de las filas")
    return size


def maximum():
    # Se compara E max_{prefijo} con max_{prefijo} E para un solo primo posterior.
    p = 17
    menus = list(combinations(range(p), M[p]))
    best = [0]*len(menus)
    fixed = 0
    for a, b in product(ROWS[11], ROWS[13]):
        hit = a & b
        values = [abs(p*(hit & h).bit_count()-hit.bit_count()) for h in ROWS[p]]
        scores = [max(values[z] for z in S) for S in menus]
        best = list(map(max, best, scores))
        fixed = max(fixed, sum(scores))
    require(sum(best) > fixed, "intercambio de máximo y esperanza")
    require(sum(best) == 13*len(menus) and 68*fixed == 717*len(menus), "máximos del relevo")
    return Q(sum(best), len(menus)), Q(fixed, len(menus))


def sieve(n, f, B):
    # Desviaciones multiplicadas por n. La ley del máximo se halla por su
    # función de distribución, contando los menús contenidos en un subnivel.
    energy = sum(a*a for a in f)
    total = sum(f)
    sq = first = second = truncated = Q()
    score = [0]*n
    offset = Q()
    threshold = Q(1, 200)
    for p in B:
        values = [p*sum(f[(z-1) % p::p])-total for z in range(p)]
        sq += Q(sum(a*a for a in values), p)
        require(not sum(values), "centrado de Delta")
        for z, a in enumerate(values):
            if abs(a) < threshold*n:
                continue
            truncated += Q(a*a, p)
            offset += Q(a, p)
            for i in range((z-1) % p, n, p):
                score[i] += a
        sizes = sorted(map(abs, values))
        k = p//4
        old = count = 0
        for top in sorted(set(sizes)):
            c = comb(sum(y <= top for y in sizes), k)
            weight = Q(c-old, p*comb(p, k))
            first += top*weight
            second += top**2*weight
            old = c
            count += weight
        require(count == Q(1, p), "distribución del máximo")
    require(first**2 <= mass(B)*second and 4*second <= sq, "(24) para un prefijo")
    require(sq <= (n+3*max(B, default=0)**2)*energy, "(23) en incrementos")
    corr = sum(a*b for a, b in zip(score, f))-offset*total
    norm = Q(sum(a*a for a in score), n)-2*offset*sum(score)/n+offset**2
    require(corr == truncated and corr**2 <= n*energy*norm, "criba truncada")
    require(norm <= truncated + 3*max(B, default=0)**2*truncated**2/(n**3*threshold**2),
            "resto chino con pesos")


def dyadic():
    checks = skipped = cuts = 0

    def g(d):
        return max(0, d-1)

    for n in (N, 4609):
        primes = band(n)
        s = mass(primes)
        require(s < 1, "banda finita")
        # Serie alternada. Se comparan ambos extremos con el presupuesto finito.
        lower = s-1+sum((-s)**k/factorial(k) for k in range(12))
        upper = lower+s**12/factorial(12)
        for levels in range(4):
            m = 2**levels
            groups = [primes[j*len(primes)//m:(j+1)*len(primes)//m] for j in range(m)]
            weights = list(map(mass, groups))
            for shift in (0, 1, 7):
                deg = [[0]*n]
                direct = []
                for j, J in enumerate(groups):
                    start = deg[-1]
                    added = [0]*n
                    for p in J:
                        z = 1 if shift == 1 else shift*primes.index(p)**2 % p
                        for i in range((z-1) % p, n, p):
                            added[i] += 1
                    end = [a+b for a, b in zip(start, added)]
                    deg.append(end)
                    t, r = weights[j], sum(weights[:j], Q())
                    correction = sum(g(a)*b for a, b in zip(start, added))-t*sum(map(g, start))
                    direct.append(correction)
                    err = sum(a*b for a, b in zip(start, added))-n*r*t
                    residual = sum(g(b) for a, b in zip(start, added) if not a)
                    require(abs(err) <= len(J)*sum(map(len, groups[:j])), "redondeo cruzado")
                    require(0 <= 2*residual <= n*t*t+len(J)*(len(J)-1), "coste de la hoja")
                    change = t*(n*r-sum(map(g, start)))-correction+err+residual
                    require(sum(map(g, end))-sum(map(g, start)) == change, "incremento exacto")

                computed = [Q() for _ in groups]
                false = computed.copy()
                for level in range(levels):
                    width = 2**level
                    level_mass = Q()
                    for i in range(0, m, 2*width):
                        j, end = i+width, i+2*width
                        A, B = sum(groups[i:j], ()), sum(groups[j:end], ())
                        level_mass += mass(A)+mass(B)
                        f = [g(b)-g(a) for a, b in zip(deg[i], deg[j])]
                        no_prefix = [g(b-a) for a, b in zip(deg[i], deg[j])]
                        require(all(0 <= z <= b-a and z*z <= (b-a)*(b-1)
                                    for a, b, z in zip(deg[i], deg[j], f)), "segunda potencia")
                        sieve(n, f, B)
                        for k in range(j, end):
                            for p in groups[k]:
                                z = 1 if shift == 1 else shift*primes.index(p)**2 % p
                                start = (z-1) % p
                                computed[k] += sum(f[start::p])-Q(sum(f), p)
                                false[k] += sum(no_prefix[start::p])-Q(sum(no_prefix), p)
                        cuts += 1
                    require(level_mass == s, "peso del nivel")
                require(computed == direct, "cobertura diádica del prefijo")
                skipped += int(false != direct)
                w = Q(sum(map(g, deg[-1])), n)
                budget = sum(t*t for t in weights)/2
                budget += (sum(map(abs, direct), Q())+comb(len(primes), 2))/n
                require(upper-budget <= w <= lower+budget, "error total de (22)")
                checks += 1
    require(skipped, "ningún fallo al suprimir el prefijo")
    return checks, cuts, skipped


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    require(P == (11, 13, 17, 19, 23), "primos de la prueba")
    comparisons, failures = words(args.self_test)
    opt, bad = minima()
    runs, cuts, missed = dyadic()
    joint, fixed = maximum()
    print(f"CONTROL_OK perfiles={comparisons} masas={failures} mínimo={opt} "
          f"riesgo={bad} celdas={conditional()} rellenos={fill()} "
          f"redondeos={rounding()} menores={gram()} máximos={joint},{fixed} "
          f"recurrencias={runs} mitades={cuts} sin_prefijo={missed}")


if __name__ == "__main__":
    main()
