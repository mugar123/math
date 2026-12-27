"""Contrastes independientes de B-190. Aritmética exacta, sin importaciones del paquete."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, factorial
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def mass(primes):
    return sum((F(1, p) for p in primes), F(0))


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def band(n):
    # 3/8 y 49/100, con los extremos en el orden de la pregunta.
    return tuple(p for p in range(2, isqrt(n) + 1)
                 if p**8 > n**3 and p**100 <= n**49
                 and all(p % j for j in range(2, isqrt(p) + 1)))


def rows(n, primes):
    return {(p, z): range(z or p, n + 1, p) for p in primes for z in range(p)}


def degree(lines, classes):
    return Counter(x for key in classes for x in lines[key])


def excess(d):
    return {x: j - 1 for x, j in d.items() if j > 1}


def prod(a, b, n):
    return F(sum(v * b.get(x, 0) for x, v in a.items()), n)


def avg(a, n):
    return F(sum(a.values()), n)


def square(a, n):
    return prod(a, a, n)


def diff(a, b, n, k=1):
    return F(sum((a.get(x, 0) - k*b.get(x, 0))**2 for x in a.keys() | b.keys()), n)


def moment(d, n):
    return F(sum(v*(v-1) for v in d.values()), n)


def sample_size(n, q, delta):
    L = ((2*n)**10 - 1).bit_length()
    B = F(q**3, n)
    exact = B*(256*L/delta**2)**2
    m = 1 + isqrt((exact.numerator - 1)//exact.denominator)
    require((m-1)**2 < exact <= m*m and B > 1, "techo", m)
    require(2**(L-1) < (2*n)**10 <= 2**L, "L")
    require(m*delta**2 >= 16*L*(4 + 8*B*L/m), "segunda lista")
    require(16/(m*delta**2) + F(n*n*(n+2), 2**L) < 1, "unión de fallos")
    return m


def word(n, A, lines, b, delta, mode="rounded", uniform=False):
    """Guardar (x, dos etiquetas, F_i(x)/n) sumando repeticiones y ambos órdenes."""
    t = mass(A)
    m = sample_size(n, A[-1], delta)
    mu = {p: F(1, len(A)) if uniform else 1/(p*t) for p in A}
    left = {p: int(m*mu[p]) for p in A}
    right = left.copy()
    for counts, order in ((left, A), (right, A[::-1])):
        for p in order[:m - sum(counts.values())]:
            counts[p] += 1
    if mode == "anchors":
        left = {p: m*int(p == A[0]) for p in A}
        right = {p: m*int(p == A[1]) for p in A}
    if mode == "diagonal":
        left = right = {p: m*int(p == A[0]) for p in A}
    require(sum(left.values()) == sum(right.values()) == m, "longitud")
    D = degree(lines, ((p, b[p]) for p in A))
    E = Counter()
    T = []
    H = Counter()
    for p, h in combinations(A, 2):
        pts = set(lines[p, b[p]]).intersection(lines[h, b[h]])
        c = t*t*p*h
        require(c*len(pts) <= 2*n, "peso bruto", p, h)
        f = c*(left[p]*right[h] + left[h]*right[p])/(m*m*n)
        for x in sorted(pts):
            E[x] += 2*c*mu[p]*mu[h]
            if f:
                T.append((x, p, h, f))
            for q in A:
                if q != p and q != h:
                    H[q, x % q, p, h] += c*q/(n*D[x])
                    H[q, x % q, h, p] += c*q/(n*D[x])
    for x, d in D.items():
        require(E[x] == d*(d-1), "esperanza de F", x, E[x], d*(d-1))
    # Filas y columnas simétricas, incluidas las consultas de residuos no elegidos.
    for q in A:
        for z in range(q):
            total = F(0)
            for p in A:
                values = [H[q, z, p, h] for h in A]
                row = sum(v*mu[h] for v, h in zip(values, A))
                require(max(values) <= F(A[-1]**3, n) and row <= 2, "fila", q, z, p)
                total += mu[p]*row
            require(total <= F(q*sum(D[x]-1 for x in D if x % q == z), n),
                    "media ponderada", q, z)
    require(sum(f for x, p, h, f in T) <= 2, "masa empírica")
    return T, m


def ascend(n, A, lines, T, delta, fast):
    # El estado es la distribución completa de vértices. Se deriva la función
    # de una variable a lo largo del segmento, sin evaluar el logaritmo.
    z = {tuple(0 for p in A): F(1)}
    base = delta/(2*len(A)**2)
    for it in range(1000):
        points = []
        gradient = Counter()
        for x, p, h, f in T:
            active = tuple(j for j, q in enumerate(A) if q not in (p, h))
            u = sum((a*sum(x % A[j] == v[j] for j in active) for v, a in z.items()), F(0))
            points.append((x, active, f, u))
            for j in active:
                gradient[j, x % A[j]] += f/(2+u)
        y = tuple(max(range(q), key=lambda r: gradient[j, r]) for j, q in enumerate(A))
        tangents = [(f, 2+u, sum(x % A[j] == y[j] for j in active)-u)
                    for x, active, f, u in points]

        def derivative(a):
            return sum((f*d/(b+a*d) for f, b, d in tangents), F(0))

        gap = derivative(0)
        require(gap >= 0 and sum(z.values()) == 1, "ascenso", it)
        if gap <= delta:
            G = Counter()
            vertices = []
            for v, weight in z.items():
                g = excess(degree(lines, zip(A, v)))
                vertices.append((weight, g))
                for x, value in g.items():
                    G[x] += value*weight
            return G, vertices, points, it
        step = F(1) if fast else base
        while step > base and derivative(step) < 0:
            step /= 2
        step = max(step, base)
        # Integrar la cuerda inferior de la derivada en [0,base].
        require(derivative(base) >= gap - 2*len(A)**2*base and derivative(step) >= 0,
                "aceleración", step)
        z = {v: a*(1-step) for v, a in z.items() if step != 1}
        z[y] = z.get(y, 0) + step
    require(False, "agotamiento del sondeo")


def certify(n, A, T, points, delta, D, G, vertices, strict):
    """Pruebas que sí necesitan el perfil original. Se admite una lectura de (4) más débil."""
    g = excess(D)
    w = avg(g, n)
    EF = sum((f for x, p, h, f in T), F(0))
    c = moment(D, n)
    require(all(D[x] for x, p, h, f in T), "soporte")
    div = sum((f/D[x] for x, p, h, f in T), F(0))
    require(EF >= c-delta and div <= w+delta, "(4), masa")
    for q in A:
        for j in range(q):
            a = sum((f/D[x] for x, p, h, f in T if q not in (p, h) and x % q == j), F(0))
            b = F(sum(v for x, v in g.items() if x % q == j), n)
            require(q*(a-b) <= 2*delta, "(4), consulta", q, j)
    if not strict:
        require(any(D[x] == 1 for x, p, h, f in T), "anclas ajenas")
    ratio = sum((f*D[x]/(2+u) for x, J, f, u in points), F(0))
    udiv = sum((f*u/D[x] for x, J, f, u in points), F(0))
    require(ratio <= EF+delta and udiv >= EF-delta-2*div, "(6)")
    require(prod(g, G, n) >= c-3*w-6*delta, "(7)")
    # Rehacer el lado izquierdo de (8) sin separar inicialmente la media.
    full = sum(a*(diff(g, h, n)+avg(h, n)) for a, h in vertices)
    require(full == diff(g, G, n)+avg(G, n)+sum(a*diff(h, G, n) for a, h in vertices),
            "descomposición")
    R = F(len(A)**2, n)+sum(F(1, p*p) for p in A)
    least = min(avg(h, n) for a, h in vertices)
    require(least <= avg(G, n) <= full <= 5*w+2*R+12*delta, "(8)", least, full)


def menus(lines, P, n, s, scores, Delta, avgpsi):
    tests = []
    biggest = F(0)
    for theta in (F(1, 100), F(1, 2), F(9, 10), F(999, 1000)):
        options = [a for a in lines if a[0]*scores[a] >= s*(1-theta)]
        c = mass(p for p, z in options)
        biggest = max(c, biggest)
        empty = set(P) - {p for p, z in options}
        W = avg(excess(degree(lines, options)), n)
        filled = options+[(p, 0) for p in sorted(empty)]
        plus = avg(excess(degree(lines, filled)), n)
        require(W >= (1-Delta)*c-1 and W <= plus <= W+(1+Delta)*mass(empty),
                "redondeo y relleno", theta)
        choices = [options, options[::2], options[1::2]]
        choices.extend([[a for a in options if a[0] == p] for p in P])
        if c >= 2:
            cc = F(0)
            for i, (p, z) in enumerate(options):
                cc += F(1, p)
                if cc >= 2:
                    choices.append(options[:i+1])
                    break
            require(2 <= cc <= 3, "recorte")
        for subset in choices:
            total = mass(p for p, z in subset)
            d = degree(lines, subset)
            require(moment(d, n) <= (1+Delta)*total**2, "(1) multiclase")
            require(avg(excess(d), n) <= 2*(theta+Delta)*total**2+2*avgpsi*total/s,
                    "(15)", theta, total)
        tests.append((theta, set(options)))
    return tests, biggest


def exhaustive(lines, scores, constant, V, P, n):
    # Recuento independiente por unión de bits, con todas las elecciones enteras.
    masks = {a: sum(1 << (x-1) for x in line) for a, line in lines.items()}
    integer = n
    by_profile = None
    seen = 0
    for v in product(*(range(p) for p in P)):
        union = hits = 0
        value = constant
        for key in zip(P, v):
            union |= masks[key]
            hits += len(lines[key])
            value -= 2*scores[key]
        cost = hits - union.bit_count()
        require(cost <= n*value, "mayorante integral", v)
        integer = min(integer, cost)
        by_profile = value if by_profile is None else min(value, by_profile)
        seen += 1
    require(V == by_profile and F(integer, n) <= V, "mínimo de (10)")
    return seen, integer


def run(n, length, center, delta, *, fast=True, mode="rounded", all_choices=False,
        extensions=False, uniform=False):
    P = band(n)
    A = P[:length]
    lines = rows(n, P)
    orig = {p: center % p if center is not None else i+1 for i, p in enumerate(P)}
    T, m = word(n, A, lines, orig, delta, mode, uniform)
    G, vertices, points, it = ascend(n, A, lines, T, delta, fast)
    t, s = mass(A), mass(P)
    r = s/t
    Delta = F(P[-1]**2, n)
    R = F(len(P)**2, n)+sum(F(1, p*p) for p in P)
    require(s <= 1 and Delta < 1 and P[0]**3 > n, "régimen")
    psi = {x: r*y for x, y in G.items()}
    avgpsi = avg(psi, n)
    norm = square(psi, n)
    require(norm <= (1+Delta)*s*s and avgpsi == r*avg(G, n), "norma y media")
    scores = {a: F(sum(psi.get(x, 0) for x in line), n) for a, line in lines.items()}
    # El tope por clase del revisor se exige incluso en la palabra incorrecta.
    for (q, z), score in scores.items():
        others = [p for p in A if p != q]
        require(score <= r*(mass(others)/q+F(len(others), n)), "complemento", q, z)
    best = [(p, max(range(p), key=lambda z: scores[p, z])) for p in P]
    constant = s*s+R+norm+2*avgpsi
    V = constant - 2*sum(scores[a] for a in best)
    tests, largest = menus(lines, P, n, s, scores, Delta, avgpsi)
    seen, least = exhaustive(lines, scores, constant, V, P, n) if all_choices else (0, 0)

    def identity(d):
        g = excess(d)
        value = constant-2*prod(psi, d, n)
        gap = s*s+R-moment(d, n)+diff(psi, g, n)
        gap += F(2*sum(y for x, y in psi.items() if not d[x]), n)
        require(value-avg(g, n) == gap >= 0, "identidad tras (10)")
        return value

    require(identity(degree(lines, best)) == V, "(10)")
    if mode == "anchors":
        # La primera etiqueta conserva todos los puntos de F, la segunda cambia.
        orig[A[1]] = (orig[A[1]]+1) % A[1]
    DA = degree(lines, ((p, orig[p]) for p in A))
    if mode == "diagonal":
        require(not T and moment(DA, n) > delta, "palabra incorrecta no detectada")
        return it, len(vertices), largest, 0, seen, least, m
    certify(n, A, T, points, delta, DA, G, vertices, mode != "anchors")
    trials = 0
    rest = P[length:]
    suffixes = product(*(range(p) for p in rest)) if extensions else [tuple(orig[p] for p in rest)]
    for suffix in suffixes:
        b = {**orig, **dict(zip(rest, suffix))}
        D = degree(lines, b.items())
        g = excess(D)
        w = avg(g, n)
        X = (2*r-1)*w+(1+r)**2*R + r*r*(3*R+12*delta)/5
        require(diff(g, excess(DA), n, r) <= (2*r-1)*w-r*r*avg(excess(DA), n)+(1+r)**2*R,
                "(3)")
        require(diff(psi, g, n)+r*avgpsi <= 6*X and norm >= s*s-5*X, "(9)")
        require(V <= identity(D) <= w+2*R+6*max(1, 2/r)*X, "(11)")
        dot = prod(psi, g, n)
        require(dot >= s*s-7*X and dot-square(g, n) >= -8*X, "(12)")
        for S in (subsets(P) if len(P) <= 4 else (A, rest, P)):
            d = degree(lines, ((p, b[p]) for p in S))
            h = excess(d)
            massS = mass(S)
            c = moment(d, n)
            require(c == square(h, n)+avg(h, n) and abs(c-massS**2) <= R, "(1)")
            require(prod(d, g, n) >= massS*s-R and prod(h, g, n) >= massS*s-R-w, "(2a)")
            require(diff(h, g, n, massS/s) <= 4*R+2*w, "(2b)")
            score = prod(psi, d, n)
            require(score >= massS*s-16*X, "(13)")
            # Variante del revisor, separada del enunciado original.
            require(diff(h, g, n, massS/s) <= X, "residuo de (2)")
            require(massS*s-score <= 6*X, "variante de (13)")
        for theta, options in tests:
            bad = mass(p for p in P if (p, b[p]) not in options)
            require(bad*s*theta <= 16*X, "(14)", bad, theta)
            require(bad*s*theta <= 6*X, "variante de (14)")
        trials += 1
    return it, len(vertices), largest, trials, seen, least, m


def speed():
    # Cada pareja deja una sola coordenada libre q. Sus lugares de impacto tienen
    # residuos distintos, no nulos, y el mismo peso h_q. Z es la masa ya enviada
    # a esos residuos en la coordenada q, idéntica para las tres coordenadas.
    n = 512
    A = band(n)[:3]
    lines = rows(n, A)
    delta = F(15621, 4000000)
    T, _ = word(n, A, lines, dict.fromkeys(A, 1), delta)
    total = F(0)
    for q in A:
        impact = [(x % q, f) for x, p, h, f in T if q not in (p, h)]
        residues = {j for j, f in impact}
        require(0 not in residues and len(residues) == len(impact) >= 3, "residuos", q)
        require(len({f for j, f in impact}) == 1, "pesos de dirección")
        total += impact[0][1]
    step = delta/(2*len(A)**2)
    high = 1000*step
    low = 5000*step/(1+5000*step)
    require(total*(1/(2+high/3)-high/2) > delta, "más de mil actualizaciones")
    require(total*(F(1, 2)-low/3) <= delta, "a lo sumo cinco mil actualizaciones")
    G, vertices, points, count = ascend(n, A, lines, T, delta, True)
    require(count == 1 and len(vertices) == 1, "aceleración del mismo caso")


def constants():
    # Series racionales, con resto mayorado por la serie geométrica.
    def logarithm(r):
        x = (r-1)/(r+1)
        lo = 2*sum(x**i/i for i in range(1, 22, 2))
        return lo, lo + 2*x**23/(23*(1-x*x))

    lo, hi = logarithm(F(25, 18))
    require(hi**2/2 < F(541, 10000), "tope de vértices")
    lo, hi = logarithm(F(25, 9))
    require(5*(lo-1) > F(108, 1000), "umbral para 0,36")
    e0 = sum(F(1, factorial(j)) for j in range(12))
    e1 = e0+F(13, 12*factorial(12))
    require(1/e0 < F(3, 8) and F(51819, 10**6) < (3/e1-1)/2
            < (3/e0-1)/2 < F(51820, 10**6), "extremo inferior")


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    delta = F(1, 5000)
    first = run(512, 3, 1, delta, all_choices=True, extensions=True,
                uniform=bool(sys.argv[1:]))
    second = run(512, 2, 0, delta, extensions=True)
    require(first[3:6] == (19, 46189, 10) and second[3] == 323, "enumeración", first, second)
    require(first[2] >= 2 and first[1] > 1, "clases y vértices")
    run(512, 3, 1, F(46867, 8000000), fast=False)
    run(512, 2, 1, F(1, 32), mode="anchors")
    run(512, 2, 1, delta, mode="diagonal")
    run(512, 1, 0, F(1, 100**4))
    run(512, 4, 1, F(1, 100**4))
    run(512, 4, None, delta)
    P = band(16384)
    require(mass(P) > 2*mass(P[:3]), "prefijo de masa pequeña")
    run(16384, 3, 1, F(1, 20000))
    speed()
    constants()
    print("CONTROL_OK", "perfiles", first[4], "mínimo", F(first[5], 512),
          "extensiones", first[3], second[3], "m", first[-1])


if __name__ == "__main__":
    main()
