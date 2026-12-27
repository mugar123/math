"""Contrastes independientes de B-163 §§1–3. Solo aritmética exacta."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, factorial, gcd, isqrt, lcm, prod
import sys


def require(test, *context):
    if not test:
        print("VIOLATION:", *context)
        raise SystemExit(10)


@cache
def prime(k):
    return k >= 2 and all(k % i for i in range(2, isqrt(k) + 1))


@cache
def phi(k):
    return sum(gcd(k, i) == 1 for i in range(k))


def sieve():
    # Certificados de (5) para intervalos desplazados, también con r negativo.
    counts = Counter()
    for N in (1, 2, 8, 9, 15, 16, 24, 25, 99, 100, 143, 144, 225):
        X = isqrt(N)
        harmonic = sum(Q(1, j) for j in range(1, X + 1))
        for d in (1, 2, 3, 5, 6, 12, 30, 35, 42):
            qs = [q for q in range(1, X + 1) if gcd(q, d) == 1
                  and all(q % (j*j) for j in range(2, isqrt(q) + 1))]
            fractions = sorted(Q(j, q) for q in qs for j in range(q) if gcd(j, q) == 1)
            require(fractions[0] == 0 and
                    all(N*(b-a) >= 1 for a, b in zip(fractions, fractions[1:]+[1])),
                    "separación circular", N, d)
            cost = sum(Q(1, phi(q)) for q in qs)
            mass = sum(Q(1, j) for j in range(1, X + 1) if gcd(j, d) == 1)
            require(cost >= mass >= harmonic * Q(phi(d), d), "coste inferior", N, d)
            divisors = [j for j in range(1, d + 1) if d % j == 0]
            products = [j*v for j in divisors for v in range(1, N+1) if gcd(v, d) == 1]
            require(len(products) == len(set(products)) and
                    sum(Q(1, j) for j in divisors) >= Q(d, 2*phi(d)), "coste superior", N, d)
            for residue in range(d):
                if gcd(residue, d) != 1:
                    continue
                for shift in (-N, -N//2, 1, N+17):
                    r = residue + d*shift
                    U = [u for u in range(N) if r+d*u > X and prime(r+d*u)]
                    for q in qs:
                        root = (-r*pow(d, -1, q)) % q
                        require(all(gcd(u-root, q) == 1 for u in U), "coprimalidad", N, q)
                    require(len(U)*cost <= 14*N, "coste cuadrático", N, d, r)
                    counts["progresiones"] += 1
                    counts["vacías"] += not U
    return counts


def gram(n, ps, D, M):
    # G es la matriz de n veces el lado izquierdo de (4), multiplicada por D.
    col = [sum((p*(j % p == 0)-1)*(D//(p*p)) for p in ps) for j in range(n)]
    for f in ([1]*n, [(-1)**x*(x+1) for x in range(n)], [0]*(n-1)+[1]):
        direct = sum(Q(D, n*p**3) * sum((p*sum(f[z::p])-sum(f))**2 for z in range(p))
                     for p in ps)
        matrix = sum(a*b*col[abs(i-j)] for i, a in enumerate(f) for j, b in enumerate(f))
        require(matrix == n*direct, "escala de (4)", n)
    # Eliminación de Bareiss. Pivotes positivos = menores principales positivos.
    A = [[14*M*(i == j)-col[abs(i-j)] for i in range(n)] for j in range(n)]
    previous = 1
    for k in range(n):
        pivot = A[k][k]
        require(pivot > 0, "menor de la forma mayorante", n, k)
        for i in range(k+1, n):
            for j in range(i, n):
                v, rem = divmod(pivot*A[i][j]-A[i][k]*A[k][j], previous)
                require(not rem, "división inexacta", n, k)
                A[i][j] = A[j][i] = v
        previous = pivot


def arcs(n):
    k = isqrt(n)
    ps = [p for p in range(k+1, n+1) if prime(p)]
    D = lcm(*(p*p for p in ps))
    weights = {p: n*D//(p*p) for p in ps}
    # Los centros trasladados incluyen el contacto en 0 y 1 si p=n.
    opens, closes = defaultdict(set), defaultdict(set)
    for p in ps:
        for j in range(-1, p+2):
            left = max(0, Q(j, p)-Q(1, n))
            right = min(1, Q(j, p)+Q(1, n))
            if j % p and left <= right:
                opens[left].add((p, j))
                closes[right].add((p, j))
    nodes = sorted(set(opens) | set(closes) | {0, 1})
    base = Q(k+1)-Q(1, 2*k+2)
    require(n < base**2 and base < k+1, "primer extremo", n)
    scales = {}
    for p in ps:
        P = base
        while p > 2*P:
            P *= 2
        scales[p] = P
    active, counts = set(), Counter()

    def inspect(t):
        c, s = t.numerator, t.denominator
        expected = {(p, j) for p in ps
                    for j in range(-((s-c*n)*p//(s*n)), (c*n+s)*p//(s*n)+1) if j % p}
        require(active == expected, "arco cerrado", n, t)
        counts["dobles"] += len(active) > len({p for p, _ in active})
        counts["traslados"] += sum(j < 0 or j > p for p, j in active)
        counts["puntos"] += 1
        found = False
        for d in range(1, k+1):
            for h in (d*c//s, d*c//s+1):
                e = d*c-h*s
                if gcd(d, h) != 1 or n*e*e > 4*s*s:
                    continue
                found = True
                lam = max(d*s, n*abs(e))
                groups = defaultdict(list)
                for p, j in active:
                    P, v = scales[p], d*j-h*p
                    require(v and gcd(v, d) == 1 and n*s*abs(v) <= 4*lam*P,
                            "determinante", n, t, d, p, j)
                    require(n*abs(v*s-p*e) <= 2*d*P*s, "recorte", n, d, v)
                    groups[P, v].append(p)
                    counts["determinantes"] += 1
                    counts["igualdades"] += d*s == n*abs(e)
                costs = Counter()
                for (P, v), primes in groups.items():
                    N = ceil(4*P*s/lam)+2
                    require(len(set(primes)) == len(primes) and
                            len({p % d for p in primes}) == 1 and
                            (max(primes)-min(primes))*lam <= 4*d*P*s and
                            (max(primes)-min(primes))//d < N < min(primes)**2,
                            "parámetro de progresión", n, t, P, v)
                    costs[v] += n*s/(lam*P)
                    counts["larga" if lam == d*s else "corta"] += 1
                require(all(abs(v)*cost <= 8 for v, cost in costs.items()), "suma diádica", t)
        require(found, "aproximación", n, t)
        return sum(weights[p] for p, _ in active)

    area, peak = Q(0), 0
    for i, t in enumerate(nodes):
        active.update(opens[t])
        peak = max(peak, inspect(Q(t)))
        active.difference_update(closes[t])
        if i+1 < len(nodes):
            u = nodes[i+1]
            weight = inspect(Q(t+u)/2)
            require(weight <= peak, "máximo interior", t)
            area += weight*(u-t)
    require(not active and area == 2*sum((p-1)*(D//(p*p)) for p in ps), "área", n)
    gram(n, ps, D, peak)
    counts["menores"] = n
    return counts


def conditional():
    n, P, order = 100, 12, (17, 11, 13, 19)
    G = tuple(p for p in order if p > P)
    beta = Q(max(G)**2, 8*n)
    D = lcm(*G)
    t = Q(1, 5)
    counts, menus = Counter(), {}
    for p in order:
        for state in (0, 1):
            # Siete grupos disjuntos y un menú vacío, todos equiprobables.
            menus[p, state] = [tuple(z for z in range(p) if z//(1+state) % 7 == j)
                               for j in range(8)]
            for z in range(p):
                probability = Q(sum(z in m for m in menus[p, state]), 8)
                require(probability <= beta*n/(p*p), "probabilidad condicional", p, z)
    paths = []
    for path in product(range(8), repeat=len(order)):
        chosen, state = {}, 0
        for p, j in zip(order, path):
            offer = menus[p, state][j]
            if p in G:
                chosen[p] = offer
            state = (state + len(offer) + sum(offer)) % 2
        paths.append(chosen)
    counts["historias"] = len(paths)

    for q, residue in ((13, 0), (17, 2), (19, 3)):
        Y = [x for x in range(1, n+1) if x % q in (residue, residue+1)]
        errors, lists = {}, {}
        A, B, cap_h, cap_sq = Q(0), Q(0), Q(1), Q(1)
        for p in G:
            errors[p] = [abs(p*sum(x % p == z for x in Y)-len(Y)) for z in range(p)]
            lists[p] = {z for z, d in enumerate(errors[p]) if d > n*t}
            rate = beta*n/p**2
            budget = rate * len(lists[p])
            variance = rate * sum(d*d for d in errors[p])/(n*n)
            A += budget/p
            B += variance/p
            cap_h *= 1 + P*budget/p
            cap_sq *= 1 + P*variance/(4*p)
            actual = [sum(not lists[p].isdisjoint(m) for m in menus[p, s]) for s in (0, 1)]
            counts["cambios"] += actual[0] != actual[1]
            require(max(actual) <= 8*budget, "unión condicional", p, q)
        require(t*t*A <= B, "coste de lista (8)", q)
        moment_h = moment_sq = 0
        for choice in paths:
            values = {p: [0]+[errors[p][z] for z in choice[p]] for p in G}
            maxima = {p: max(values[p]) for p in G}
            hits = {p for p in G if not lists[p].isdisjoint(choice[p])}
            moment_h += prod(p+P*(p in hits) for p in G)
            moment_sq += prod(4*n*n*p+P*maxima[p]**2 for p in G)
            worst = sum((D//p)*maxima[p] for p in G)
            bound = t*n*sum(D//p for p in G) + 2*n*sum(D//p for p in hits)
            require(worst <= bound and
                    worst**2 <= sum(D//p for p in G)*sum((D//p)*maxima[p]**2 for p in G),
                    "cotas de (9)", q)
            for x, y, z in product(*(values[p] for p in G)):
                require(x*(D//17)+y*(D//13)+z*(D//19) <= worst, "reselección", q)
                counts["reselecciones"] += 1
        require(moment_h <= len(paths)*D*cap_h and
                moment_sq <= len(paths)*D*(4*n*n)**len(G)*cap_sq,
                "productos condicionados", q)
    return counts


def center():
    # Una familia de n máscaras fijada antes de escoger el centro común.
    n, ps = 100, (11, 13, 17, 19)
    s = sum(Q(1, p) for p in ps)
    bound = s*(1-s-Q(max(ps)+len(ps), n))
    require(bound > 0, "contraste del centro común")
    for x in range(1, n+1):
        rows = {p: {y for y in range(1, n+1) if (x-y) % p == 0} for p in ps}
        mask = set().union(*rows.values())
        require(len(mask) == sum(map(len, rows.values()))-len(ps)+1 and
                sum(Q(abs(p*len(rows[p])-len(mask)), p*n) for p in ps) >= bound,
                "centro y máscara", x)
    return Counter(centros=n)


def marginal(mutate):
    # Con probabilidad 1/P todos ofrecen cero. Si no, cada oferta es
    # uniforme entre los no nulos. Los menús son siempre unitarios.
    n, P, R = 2**16, 2**9, 2**10
    ps = [p for p in range(P+1, R+1) if prime(p)]
    probability = Q(1, P)
    beta = Q(R*R, n*P)
    for p in ps:
        require(max(probability, (1-probability)/(p-1)) <= beta*n/p**2 < 1,
                "marginales", p)
    mass = sum(Q(1, p) for p in ps)
    A = sum(beta*n/p**3 for p in ps)
    r = mass/2
    require(0 < 2*A+r < mass, "umbral de (7)")
    # El evento de (7) equivale al bit común. Se usa una cota por
    # arriba de exp(-P*r/2) para refutar incluso la versión debilitada.
    x = P*r/2
    lower = sum(x**j/factorial(j) for j in range(5))
    upper = Q(1, int(lower))
    if mutate:
        require(probability <= upper, "(7) solo con marginales", probability, ">", upper)
    require(probability > upper, "el ejemplo marginal perdió el contraste")
    return Counter(primos_del_contraste=len(ps))


def no_margin():
    # Realizar una familia admisible por esperanza condicional. No presupone
    # una instancia simultánea en primos para la familia obtenida.
    U = 20
    pairs = [(u, v) for u in range(1, U+1) for v in range(1, u+1) if gcd(u, v) == 1]
    rules = []
    for q in range(2, U*U+1):
        if not prime(q):
            continue
        bad = {(u, v): -v*pow(u, -1, q) % q if u % q else None for u, v in pairs}
        banned = {bad[u, v] for u, v in pairs if 16*u**4 <= q}
        require(16*len(banned)**2 <= q and None not in banned, "residuos protegidos", q)
        allowed = set(range(q))-banned
        rules.append((q, bad, allowed))
    scale = lcm(*range(1, U+1))**2
    scores = {w: (scale//w[0]**2)*prod(len(A)-(bad[w] in A) for _, bad, A in rules)
              for w in pairs}
    denominators = prod(len(A) for _, _, A in rules)
    initial = Q(sum(scores.values()), denominators)
    witnesses = []
    for q, bad, A in rules:
        rest = {w: val//(len(A)-(bad[w] in A)) for w, val in scores.items()}
        losses = Counter()
        for w, value in rest.items():
            losses[bad[w]] += value
        r = min(A, key=lambda a: (losses[a], a))
        witnesses.append((q, r))
        updated = {w: val for w, val in rest.items() if bad[w] != r}
        require(len(A)*sum(updated.values()) >= sum(scores.values()), "esperanza", q)
        scores = updated
    require(sum(scale//(u*u) for u, _ in scores) >= initial > 0 and
            all((u*r+v) % q for u, v in scores for q, r in witnesses), "admisibilidad")

    # Otra familia, ahora de valores primos concretos.
    d, k = 257, 6
    n, h = d*d, (-pow(k, -1, d)) % d
    columns = [(u, v, u*d+v*k) for u, v in pairs if prime(u*d+v*k)]
    sectors = Counter((8*((h*x) % d))//d for x in range(1, n//16+1))
    a = max(sectors, key=sectors.get)
    Y = [x for x in range(1, n//16+1) if 8*(h*x % d)//d == a]
    require(len({p for _, _, p in columns}) == len(columns) >= 2 and
            8*len(Y) >= n//16, "formas y sector")
    for u, v, p in columns:
        j, rem = divmod(h*p+v, d)
        require(rem == 0 and 1 <= j < p and d < p <= 2*u*d and v*n <= d*p,
                "frecuencias", p)
        for x in Y:
            phase = j*x - p*((h*x)//d)
            require(2*a*p <= 16*phase <= (2*a+3)*p, "sector común", p, x)
    return Counter(formas_admisibles=len(scores), formas_primas=len(columns))


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    counts = marginal(bool(sys.argv[1:]))
    counts.update(sieve())
    for n in (16, 23, 36, 47):
        counts.update(arcs(n))
    counts.update(conditional())
    counts.update(center())
    counts.update(no_margin())
    for key in ("traslados", "igualdades", "larga", "corta", "dobles", "vacías", "cambios"):
        require(counts[key] > 0, "caso no cubierto", key)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
