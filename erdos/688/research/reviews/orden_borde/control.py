"""B-173. Contrastes exactos de las ventanas y de las dos normas."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import ceil, gcd, isqrt, lcm, prod
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


@cache
def prime(m):
    return m >= 2 and all(m % d for d in range(2, isqrt(m) + 1))


def progression_windows(stats, mutate):
    # Cada ejemplo incluye tamaños a ambos lados de un cuadrado.
    cases = [(F(9, 4), F(37, 16), 11800, 30, 26831),
             (F(13, 8), F(27, 16), 1154, 6, 1895),
             (F(1), F(11, 10), 84, 2, 87)]
    for L, H, root, d, k in cases:
        A = ceil(L**2)
        delta = min(H-L, L)/4
        h = next(i for i in range(1, d) if (k*i+1) % d == 0)
        ps = [k+i*d for i in range(1, A+1)]
        for q in filter(prime, range(2, 20)):
            good = [(r, s) for r in range(q) for s in range(q)
                    if all((i*r+s) % q for i in range(1, A+1))]
            require((0, 1) in good and len(good) == (q-1)*(q+1-min(q, A)),
                    "factor de la progresión", A, q)
            stats["locales"] += 1
        for n in (root**2-1, root**2, root**2+1):
            require((L+delta)**2*n <= k*k <= (L+2*delta)**2*n and
                    (delta/(2*A))**2*n <= d*d <= (delta/A)**2*n, "caja", n)
            points = []
            for p in ps:
                j, rem = divmod(h*p+1, d)
                require(not rem and 1 <= j < p <= n and prime(p)
                        and L*L*n < p*p < H*H*n, "primo de la caja", n, p)
                # Para h/d, todo numerador tiene distancia al menos 1/(dp).
                require(d*p < n and gcd(d, p) == 1, "centro antiguo", n, p)
                points.append(F(j, p))
            require(points[0]-points[-1] == F(A-1, ps[0]*ps[-1]) < F(1, n),
                    "anchura total", n)
            center = F(h, d) if mutate else points[0]
            kept = [p for p, x in zip(ps, points) if n*abs(x-center) <= 1]
            require(len(kept) == A, "centro", center, "n", n,
                    "frecuencias", len(kept), "esperadas", A)
            require(sum(F(n, p*p) for p in kept) >= F(1, 4), "masa", n)
            stats["estrechas"] += 1


def square(matrix):
    # Las matrices que se elevan al cuadrado son simétricas.
    return [[sum(a*b for a, b in zip(row, col)) for col in matrix] for row in matrix]


def all_families(stats):
    for n in range(2, 14):
        primes = tuple(filter(prime, range(isqrt(n)+1, n+1)))
        D = lcm(n, *primes)
        # Centrar en la malla de extremos basta, porque los arcos son cerrados.
        radius = D//n
        labels = {p: [j*D//p for j in range(1, p)] for p in primes}
        nodes = sorted({0} | {(r+s*radius) % D for xs in labels.values()
                              for r in xs for s in (-1, 1)})
        arcs = {}
        scores = {}
        for p in primes:
            arcs[p] = [n*(D//p)**2*sum(min((r-t) % D, (t-r) % D) <= radius
                                       for r in labels[p]) for t in nodes]
            require(arcs[p][0] ==
                    (0 if p < n else min(2, n-1)*(D*D//n)), "cero y bordes", n, p)
            # n*D²*Q(1_Y) por clases, para cada Y no vacío.
            masks = [sum(1 << x for x in range(z, n, p)) for z in range(p)]
            scores[p] = []
            for y in range(1, 1 << n):
                m = y.bit_count()
                value, rem = divmod(sum((p*(y & mask).bit_count()-m)**2 for mask in masks), p)
                require(not rem, "energía de las clases", n, p, y)
                scores[p].append(value*(D//p)**2)
        for size in range(len(primes)+1):
            for ps in combinations(primes, size):
                peak, t = max((sum(arcs[p][i] for p in ps), t) for i, t in enumerate(nodes))
                column = [sum((p*int(j % p == 0)-1)*(D//p)**2 for p in ps) for j in range(n)]
                gram = [[column[abs(x-y)] for x in range(n)] for y in range(n)]
                # El cociente espectral de D² n Q está acotado por ||G⁴||_∞^(1/4).
                bound4 = max(sum(map(abs, row)) for row in square(square(gram)))
                require(16*bound4 <= (3*peak)**4, "norma superior", n, ps)
                best = F(0)
                for y in range(1, 1 << n):
                    score = sum(scores[p][y-1] for p in ps)
                    m = y.bit_count()
                    if m == 1:
                        require(score == column[0] and 128*score >= peak,
                                "indicador prescrito", n, ps)
                    require(0 <= score and 2*score <= 3*peak*m, "indicador", n, ps, y)
                    best = max(best, F(score, m))
                    stats["indicadores"] += 1
                require(10*best >= peak, "óptimo indicador", n, ps)
                if n >= 10:
                    # Integrar el indicador del sector aleatorio por intersecciones de arcos.
                    m = (n+2)//3
                    mean = F(0)
                    for j in range(m):
                        dist = F(min((t*j) % D, (-t*j) % D), D)
                        multiplier = m if j == 0 else 2*(m-j)
                        mean += multiplier*column[j]*max(F(0), F(1, 3)-dist)
                    require(30*mean >= peak*m, "promedio de sectores", n, ps, t)
                    stats["promedios"] += 1
                stats["familias"] += 1
                stats["vacías"] += not ps


@cache
def B(d, y):
    return sum((F(1, i) for i in range(1, y+1) if gcd(d, i) == 1), F(0))


def harmonic(stats):
    # Declarar todos los primos pequeños divisores de d también es lícito.
    for d in (1, 2, 72, 77, 210, 223*227, prod(filter(prime, range(2, 228)))):
        for L in (F(1), F(5, 2), F(15, 4), F(127, 2)):
            x = int(L)
            bins = Counter()
            ratio = F(1)
            for w in range(x+1, 258):
                if prime(w) and d % w:
                    ratio *= F(w, w-1)
                new = B(d, w)
                # La comparación de productos solo usa primos de (x,w] y Π(x).
                require(new*B(1, x) <= B(d, x)*ratio*prod(F(p, p-1)
                        for p in range(2, x+1) if prime(p)), "productos", d, x, w)
                j = 0
                while new >= 2**(j+1)*B(d, x):
                    j += 1
                bins[j] += (new-B(d, w-1))/new
                require(bins[j] <= 2, "grupo de sumas coprimas", d, x, w)
                stats["incrementos"] += 1
    require(B(2, 3)*B(1, 2) > B(2, 2)*B(1, 3), "contraste de cociente sin constante")


def determinants(stats):
    # Enumerar primero los v, invertir la congruencia y contrastar con pisos.
    for n, L, H in [(16, F(1), F(5)), (29, F(4, 3), F(9, 2)),
                    (53, F(5, 2), F(9)), (64, F(1), F(7)),
                    (97, F(1), F(11)), (169, F(7, 4), F(29, 3))]:
        ps = [p for p in range(2, n+1) if L*L*n < p*p <= H*H*n and prime(p)]
        for s in range(2*n):
            t = F(s, 2*n)
            d, h = next((d, round(d*t)) for d in range(1, isqrt(n)+1)
                        if gcd(d, round(d*t)) == 1 and n*(d*t-round(d*t))**2 <= 1)
            e = d*t-h
            lam = max(d, n*abs(e))
            inv = pow(h, -1, d)
            ref = {(p, j) for p in ps for j in
                   range(ceil(p*t-F(p, n)), int(p*t+F(p, n))+1) if j % p}
            found = set()
            costs = Counter()
            scale = L
            while scale < H and scale**2 < n:
                P2 = scale**2*n
                block = [p for p in ps if P2 < p*p <= 4*P2]
                for a in range(1, 1+isqrt(int(16*lam**2*P2/n**2))):
                    if gcd(a, d) != 1:
                        continue
                    for v in (-a, a):
                        hits = [p for p in block if p % d == (-v*inv) % d
                                and abs(v-p*e)*n <= d*p]
                        if not hits:
                            continue
                        for p in hits:
                            j, rem = divmod(h*p+v, d)
                            require(not rem and j % p, "frecuencia nula", p, v)
                            found.add((p, j))
                        N = isqrt(ceil(16*P2/lam**2)-1)+3
                        require(max(a, 4*L) <= N < hits[0]**2 and N*N*lam**2 <= 49*P2
                                and hits[-1]-hits[0] < N*d
                                and len(hits)*B(d, isqrt(N)) <= 14*N,
                                "longitud y coste", n, v, hits)
                        costs[v] += 1/scale
                        stats["negativos" if v < 0 else "positivos"] += len(hits)
                        stats["recorte" if lam > d else "bloque"] += 1
                        stats["empates"] += d == n*abs(e)
                scale *= 2
            require(found == ref and all(n*(v*z)**2 <= 64*lam**2 for v, z in costs.items()),
                    "arco o serie por signo", n, t)
            stats["arcos"] += 1


def wide(stats):
    # (d,k) determina a la vez un sorteo concreto y un testigo de primalidad.
    for L, H, d, k in [(F(1), F(40), 135, 67), (F(3, 2), F(85), 587, 293),
                       (F(9, 4), F(51), 203, 101)]:
        U = int(H/5)
        forms = [(u, v) for u in range(ceil(L), U+1) for v in range(1, u+1) if gcd(u, v) == 1]
        qs = list(filter(prime, range(2, U*U+1)))
        survivors = set(forms)
        chances = {uv: F(1) for uv in forms}
        for q in qs:
            bad = {-v*pow(u, -1, q) % q for u, v in forms if (2*u)**4 <= q}
            r = d*pow(k, -1, q) % q
            require(16*len(bad)**2 <= q and r not in bad, "protección", q)
            for u, v in forms:
                if not (u*r+v) % q:
                    survivors.discard((u, v))
                if u % q and -v*pow(u, -1, q) % q not in bad:
                    chances[u, v] *= 1-F(1, q-len(bad))
            stats["protegidos"] += len(bad)
        weight = sum(F(1, u*u) for u, v in survivors)
        require(weight >= sum(chances[u, v]/(u*u) for u, v in forms) > 0,
                "peso por debajo de la esperanza", d, k)
        require(all(0 < abs(u*b-a*v) < U*U for (u, v), (a, b) in combinations(survivors, 2)),
                "direcciones", d, k)
        h = (-pow(k, -1, d)) % d
        points = {}
        for u, v in survivors:
            p = u*d+v*k
            j, rem = divmod(h*p+v, d)
            require(prime(p) and p not in points and not rem and 0 < j < p, "formas primas", p)
            points[p] = F(j, p)
        stats["formas"] += len(points)
        for X in (d-1, d):
            for n in (X*X-1, X*X):
                require(X <= d <= 2*X and 2*k <= X <= 100*k, "caja ancha", d, k)
                require(all(L*L*n < p*p <= H*H*n and p <= n and
                            0 < n*(a-F(h, d)) <= 1 for p, a in points.items()),
                        "extremos de la ventana", n)
                require(sum(F(n, p*p) for p in points) >= weight/25, "peso final", n)
                sets = defaultdict(list)
                for x in range(1, ceil(F(n, 8))+1):
                    sets[8*(h*x % d)//d].append(x)
                Y = max(sets.values(), key=len)[:ceil(F(n, 64))]
                require(len(Y) == ceil(F(n, 64)), "tamaño no trivial", n)
                energy = F(0)
                for p in points:
                    rows = Counter(y % p for y in Y)
                    energy += F(p*sum(z*z for z in rows.values())-len(Y)**2, p*p*len(Y))
                require(128*energy >= sum(F(n, p*p) for p in points), "indicador grande", n)
                stats["anchas"] += 1


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    stats = Counter()
    progression_windows(stats, bool(sys.argv[1:]))
    all_families(stats)
    harmonic(stats)
    determinants(stats)
    wide(stats)
    for name in ("positivos", "negativos", "bloque", "recorte", "empates", "protegidos"):
        require(stats[name] > 0, "rama sin cubrir", name)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in sorted(stats.items())))


if __name__ == "__main__":
    main()
