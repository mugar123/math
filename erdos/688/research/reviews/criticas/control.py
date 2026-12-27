"""Contrastes independientes de B-192. Solo aritmética exacta."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % j for j in range(2, 1 + isqrt(p)))


def log_bounds(x):
    # Serie de 2 arctanh para x entre 1 y 2.
    t = F(x - 1, x + 1)
    lo = 2 * sum(t**j / j for j in range(1, 24, 2))
    return lo, lo + 2 * t**25 / (25 * (1 - t*t))


def exponents():
    e0 = sum(F(1, factorial(j)) for j in range(10))
    e1 = e0 + F(11, 10 * factorial(10))
    require(e0 * F(368, 1000) > 1 and e1 - 2 < F(72, 100), "cota de e")
    eta = F(1, 6000)
    # Pérdida explícita para los bloques grandes en (10).
    medium = 3 * (F(41, 200) - F(1, 6) + eta/2) - F(12, 100)
    require(medium == F(-19, 4000) and medium < F(-4, 1000), "potencia de Fourier")
    for h, c in [(F(28, 100), F(12, 100)), (F(41, 100), F(20, 100))]:
        require(h > 2*c and F(9, 4)*c < F(1, 2), "niveles grandes", h, c)
    require(F(59, 100) - 3*F(20, 100) == F(-1, 100), "bloque pequeño")
    cases = [(3680, 3681, 51993), (3800, 3801, 69993),
             (3680, 4720, 44572), (3800, 4990, 61501)]
    for left, right, cap in cases:
        u, v = F(left, 10000), F(right, 10000)
        b = u + F(1, 10**8)
        tau = (1-v)/2
        g = F(4, 7)*(1 - F(1, 8**8))
        require(4*u >= 1+v and b < v < F(1, 2) and u*e0 > 1, "banda")
        require(v-b < b-tau and F(1, 10**8) < g*(v-b), "emparejamientos")
        require(b-tau-g*(v-b)+F(1, 10**8) < F(cap, 10**6), "semilla")
        require(u-tau-F(4, 7)*(v-u) == (3*u-1)/2-(v-u)/14, "exponente límite")
        require((4*b+v < 2) == (right != 4990), "ahorro en (23)")
    return len(cases)


def displacements(n, r, e):
    m = prod(e)
    h = n // m
    return {j*m % r for j in range(-h, h+1) if j}


def heights():
    # Las parejas atraviesan la frontera K=r^0,59 y las dos ramas de (8).
    n, r = 500000, 127
    labels = [131, 137, 149, 157, 167, 173, 257, 263, 269, 271]
    require(all(prime(p) for p in [r, *labels]) and r**3 > n, "dominio")
    edges = list(combinations(labels, 2))
    block = {e: prod(128 if p < 256 else 256 for p in e) for e in edges}
    classes = {e: displacements(n, r, e) for e in edges}
    kinds = Counter()
    for v in range(1, r):
        height, a, b = min((max(k, abs(l)), k, l)
                           for k in range(1, r)
                           for l in [k*v % r, k*v % r - r])
        # Para cada bloque verificamos el número de puntos de la retícula,
        # sin usar ni el determinante ni la unicidad para generarlos.
        near = set()
        for yz in set(block.values()):
            K = n // yz
            limits = (1 + 4*height*K//r) * (1 + 2*K//height)
            pts = [(k, l) for k in range(-K, K+1) if k
                   for l in (k*v % r, k*v % r-r) if abs(l) <= K]
            require(len(pts) <= limits, "multiplicidad", K, height)
            straight = 2*n*height < r*yz
            large = n**100 >= yz**100 * r**59
            kinds[straight, large] += 1
            if straight:
                require(all(a*l == b*k for k, l in pts), "recta", v)
                near.add(yz)
        found = Counter()
        for e in edges:
            if block[e] in near:
                for z in classes[e]:
                    if v*z % r in classes[e]:
                        found[z] += 1
        for z, count in found.items():
            first = (z * pow(a, -1, r) + n//height) % r - n//height
            values = range(first, n//height + 1, r)
            # Cada entero de la progresión permite a lo sumo una pareja.
            require(count <= len(values), "bloques juntos", v, z, count)
    require(len(kinds) == 4, "ramas sin cubrir")
    # Identidad centrada de Cauchy con x=(pq)^(-1) en el bloque grande.
    f = Counter()
    for i, e in enumerate(edges):
        if block[e] == 128**2:
            f[pow(prod(e), -1, r)] += i % 5 + 1
    K = n//128**2
    mult = [k for k in range(-K, K+1) if k]
    counts = {z: sum(f[k*pow(z, -1, r) % r] for k in mult) for z in range(1, r)}
    sixth = Counter(x*y*z % r for x, y, z in product(mult, repeat=3))
    cuts = 0
    for level in set(counts.values()):
        Z = [z for z in counts if counts[z] >= level]
        hits = Counter(k*pow(z, -1, r) % r for z in Z for k in mult)
        E = sum(x*x for x in hits.values())
        require(E**3 <= len(Z)**4 * sum(x*x for x in sixth.values()), "energía")
        total = len(mult)*len(Z)
        left = r*sum(counts[z] for z in Z) - total*sum(f.values())
        right = (r*E-total**2) * (r*sum(x*x for x in f.values())-sum(f.values())**2)
        require(left*left <= right, "Cauchy centrado", level)
        cuts += 1
    require(cuts > 3, "pocos niveles")
    return sum(kinds.values()), cuts


def signed_graph():
    # Tres vértices por lado, dos aristas paralelas y capacidades desiguales.
    edges = [(0, 3, 0), (0, 3, 1), (0, 4, 2), (0, 5, 3),
             (1, 3, 2), (1, 4, 3), (1, 5, 0), (2, 4, 0), (2, 5, 2)]
    roots = (3, 4, 5, 5, 3, 4)
    adj = [[] for _ in roots]
    for x, y, c in edges:
        adj[x].append((y, c))
        adj[y].append((x, c))
    for k, row in enumerate(adj):
        require(len(row) == len({c for _, c in row}) <= roots[k]**2,
                "grado o color", k)
    n = len(roots)
    scale = prod(roots)**2
    for j in (1, 2, 3, 4):
        # Matriz simétrica escalada. tr(B^2j) = suma de cuadrados de B^j.
        total = 0
        for sign in product((-1, 1), repeat=4):
            B = [[0]*n for _ in roots]
            for x, y, c in edges:
                w = sign[c]*scale//(roots[x]*roots[y])
                B[x][y] += w
                B[y][x] += w
            P = B
            for _ in range(j-1):
                P = [[sum(p*q for p, q in zip(row, col)) for col in B] for row in P]
            total += sum(x*x for row in P for x in row)
        # Recuento independiente por paridad, ponderando la salida.
        even = 0
        for start in range(n):
            dist = {(start, 0): 1}
            for _ in range(2*j):
                new = Counter()
                for (u, parity), count in dist.items():
                    for v, color in adj[u]:
                        new[v, parity ^ (1 << color)] += count*scale//roots[u]**2
                dist = new
            even += dist[start, 0]
        require(total == 16*even, "traza frente a paridad de colores", j)
        require(0 < F(even, scale**(2*j)) <= n*4**j*F(2*j, min(roots)**2)**j,
                "traza", j)
    # K_{d,d} monocromo tiene dos autovalores no nulos, 1 y -1.
    d, j = 4096, 10
    require(2*d*4**j*F(2*j, d)**j < 2, "falta un test de emparejamiento")
    return len(edges)


def masks(drop_beta=False):
    # Probabilidad no simétrica. Máximos simultáneos de las tres coordenadas.
    beta = F(1, 3)
    dims = (2, 2, 3)
    coords = list(product(*(range(d) for d in dims)))
    signs = [list(product((-1, 1), repeat=d)) for d in dims]
    all_signs = list(product(*signs))
    options = [list(product((0, 1), repeat=d)) for d in dims]
    weights = [{m: beta**sum(m)*(1-beta)**(d-sum(m)) for m in choices}
               for d, choices in zip(dims, options)]
    full = tuple((1,)*d for d in dims)
    patterns = [(1, -3, 2, 0, 1, -1, 3, -2, 1, 1, 0, -4),
                (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0),
                (0, 3, -3, 3, 0, -3, -3, 0, 3, 0, -3, 3)]
    tests = strict = 0
    for table in patterns:
        phi, rad = {}, {}
        for M in product(*options):
            sub = [(p, q, r, h) for (p, q, r), h in zip(coords, table)
                   if h and M[0][p] and M[1][q] and M[2][r]]
            vals = {a: sum(h*a[0][p]*a[1][q]*a[2][r] for p, q, r, h in sub)
                    for a in all_signs}
            phi[M] = max(vals.values())
            for i in range(3):
                # El signo aleatorio del grupo i no se optimiza.
                rad[i, M] = F(sum(max(v for a, v in vals.items() if a[i] == e)
                                   for e in signs[i]), len(signs[i]))

        def average(fn, removed=()):
            return sum(value * prod(weights[i][M[i]] for i in range(3) if i not in removed)
                       for M, value in fn.items() if all(M[i] == full[i] for i in removed))

        bound = beta**3 * phi[full]
        for i in range(3):
            values = {M: rad[i, M] for M in phi}
            unconditional = average(values)
            bound += 2 * unconditional
            others = [j for j in range(3) if j != i]
            for omitted in [[others[0]], [others[1]], others]:
                factor = F(1) if drop_beta else beta**len(omitted)
                restored = factor*average(values, omitted)
                require(restored <= unconditional, "Jensen al reponer máscaras", i,
                        omitted, restored, ">", unconditional)
                strict += restored < unconditional
            for M in phi:
                if M[i] != full[i]:
                    continue
                lhs, rhs = 0, beta * phi[M]
                for w, prob in weights[i].items():
                    J = M[:i] + (w,) + M[i+1:]
                    lhs += prob * phi[J]
                    rhs += 2*prob * rad[i, J]
                require(lhs <= rhs, "simetrización y contracción", i, M)
                tests += 1
        require(average(phi) <= bound, "iteración de las tres máscaras")
    require(strict > 0, "ninguna reposición estricta")
    return tests, strict


def check_sites(n, H, sites):
    classes = {}
    seen = set()
    for edge, y in sites:
        require(H < y <= n-H, "testigo de borde", y)
        for p in edge:
            require(prime(p) and n**39 < p**100 <= n**48, "banda finita", p)
            require(classes.setdefault(p, y % p) == y % p, "dos clases", p)
        for pq in combinations(sorted(edge), 2):
            require(pq not in seen, "pareja repetida", pq)
            seen.add(pq)
    for edge, y in sites:
        require({p for p, c in classes.items() if y % p == c} == set(edge),
                "cuarto acierto", y)
    return classes


def options(n, r, pair, classes, lower=1):
    p, q = pair
    start = lower + (classes[p]-lower) % p
    return {x % r for x in range(start, n+1, p) if x % q == classes[q]}


def translation(n, H):
    r = 97
    sites = [((r, 139, 263), 10302), ((r, 101, 197), 29605),
             ((r, 103, 163), 40178), ((r, 137, 199), 98863)]
    original = check_sites(n, H, sites)
    require(max(y for e, y in sites) <= n-2*H, "borde derecho")
    shared = set.intersection(*(displacements(n, r, e[1:]) for e, _ in sites))
    offsets = []
    for j in (0, H-1):
        classes = check_sites(n, H, [(e, y+j) for e, y in sites])
        allowed = set.intersection(*(options(n, r, e[1:], classes) for e, _ in sites))
        delta = {(z - classes[r]) % r for z in allowed}
        require(0 in delta and delta - {0} <= shared, "desplazamientos", delta)
        extended = set.intersection(*(options(n, r, e[1:], original, 1-H)
                                      for e, _ in sites))
        require(all((z-j) % r in extended for z in allowed), "filtro antes de trasladar")
        offsets.append(sorted(delta))
    require(offsets == [[0], [0, 73]], "no hay cambio por traslado", offsets)

    # Vetos fijados en etiquetas solas, dos, tres y cinco, y posiciones por terna.
    bans = [((r,), 42), ((101, 103), 281), ((101, 163, 197), 3141),
            ((101, 103, 137, 163, 199), H-1)]
    forbidden = [(T, {p: (original[p]+j) % p for p in T}) for T, j in bans]
    low = {101, 103, 137, 139, 163, 197}
    weights = [1 + sum(set(t) <= low for t in combinations(e, 2)) for e, _ in sites]
    U = {p: sum(p in e for e, _ in sites) for p in original}
    blocked = [{y+e[1], y+e[2], y+137} for e, y in sites]
    spent = 0
    hits = Counter()
    for j in range(H):
        deleted = set()
        for T, bad in forbidden:
            if all((original[p]+j) % p == bad[p] for p in T):
                deleted.add(max(T))
                hits[T] += 1
        spent += sum(w for w, (e, y), banned in zip(weights, sites, blocked)
                     if deleted.intersection(e) or y+j in banned)
    costs = 0
    for T, bad in forbidden:
        require(0 < hits[T] <= H//prod(T)+1, "presupuesto de tupla", T, hits[T])
        costs += U[max(T)] * (1 + F(H, prod(T)))
    require(0 < spent <= 4*costs + 3*sum(weights), "pérdida de vetos")
    return offsets, spent


def exterior(n, H):
    a, b, t = 97, 101, 107
    sites = [((a, b, t), 93731), ((a, 127, 151), 18168),
             ((a, 163, 263), 98096), ((a, 103, 257), 51245),
             ((b, 139, 149), 56159), ((b, 191, 229), 31515),
             ((b, 173, 223), 94943)]
    classes = check_sites(n, H, sites)
    outside = {p: c for p, c in classes.items() if p not in (a, b)}
    private = {}
    for r in (a, b):
        pairs = [e[1:] for e, y in sites[1:] if e[0] == r]
        private[r] = set.intersection(*(options(n, r, pair, outside) for pair in pairs))
        all_pairs = [tuple(p for p in e if p != r) for e, _ in sites if r in e]
        require(not set.intersection(*(displacements(n, r, e) for e in all_pairs)),
                "falla la protección de la estrella", r)
    require(private == {a: {29, 39}, b: {3, 9}}, "opciones privadas", private)
    found = []
    # Se recorren TODOS los testigos de la terna común con el exterior fijado.
    for x in range(outside[t] or t, n+1, t):
        if x % a not in private[a] or x % b not in private[b]:
            continue
        sol = {**outside, a: x % a, b: x % b}
        for r, s in ((a, b), (b, a)):
            require(private[r] & options(n, r, (s, t), sol) == {sol[r]},
                    "el otro centro no fuerza", r, x)
        realized = []
        for e, _ in sites:
            p, q, h = e
            hits = [y for y in range(sol[p] or p, n+1, p)
                    if y % q == sol[q] and y % h == sol[h]]
            require(len(hits) == 1 and hits[0] <= n-2*H, "testigo privado", e)
            realized.append((e, hits[0]))
        require(check_sites(n, H, realized) == sol, "realización simultánea")
        found.append((sol[a], sol[b]))
    require(found == [(29, 3), (39, 9)], "unicidad conjunta", found)
    return found


def concrete():
    n, H = 120000, 10260
    ll, lh = log_bounds(F(2))
    ml, mh = log_bounds(F(n, 2**16))
    require(H*(16*lh + mh) <= n < (H+1)*(16*ll + ml), "suelo de H")
    return translation(n, H), exterior(n, H)


def pruning():
    # Rectas del plano de Fano. U=7/2, t=3/4, V=63/32, theta=1/2.
    # Todas las partes de esta componente son pequeñas en una unión de 16 copias.
    points = [1 << i for i in range(7)]
    edges = [sum(1 << (i-1) for i in e) for e in combinations(range(1, 8), 3)
             if e[0] ^ e[1] ^ e[2] == 0]
    L = 15
    require(len(edges) == 7 and all((e & f).bit_count() == 1
                                     for e, f in combinations(edges, 2)), "linealidad")
    whole = 127
    domain = range(128)
    profiles = [[e for i, e in enumerate(edges) if G & (1 << i)] for G in domain]
    inside = [[sum((e & B).bit_count()*((e & B).bit_count()-1) for e in row)
               for B in domain] for row in profiles]
    compatible = [sum(1 << i for i, e in enumerate(edges) if not e & S) for S in domain]
    stats = []
    for row in profiles:
        by_label = {}
        for p in points:
            degree = sum(bool(p & e) for e in row)
            low = sum(bool(p & e) and not (e & ~(L | p)) for e in row)
            require(2*degree <= 7 and 32*low <= 63, "capacidad por etiqueta", row, p)
            by_label[p] = (degree, low)
        stats.append(by_label)
    modes = Counter()
    for G in domain:
        start = sum(350-64*(d+h) for d, h in stats[G].values())
        reachable = {0}
        for S in domain:
            if S not in reachable:
                continue
            current = G & compatible[S]
            require(63*S.bit_count() <= start+64*inside[G][S], "prefijo", G, S)
            B = whole ^ S
            while B:
                if B.bit_count() == 1:
                    d, h = stats[current][B]
                    mode = (4*d < 7, 64*h < 63)
                    allowed = any(mode)
                else:
                    mode = "bloque"
                    allowed = 4*inside[current][B] > 7*B.bit_count()
                if allowed:
                    modes[mode] += 1
                    local = sum(350-64*(d+h) for p, (d, h) in stats[G].items() if p & B)
                    # Solo se cobran parejas de B hacia S, o parejas internas vivas.
                    contacts = sum((e & B).bit_count()*(e & S).bit_count()
                                   for e in profiles[G])
                    charge = contacts if B.bit_count() == 1 else inside[current][B]
                    require(charge <= inside[G][S | B] - inside[G][S], "reutilización")
                    require(63*B.bit_count() <= local+64*charge, "pérdida en paso", G, S, B)
                    reachable.add(S | B)
                B = (B-1) & (whole ^ S)
    require(len(modes) == 4, "tipos de infracciones", modes)
    return sum(modes.values()), modes["bloque"]


def tree_marks():
    # Programación dinámica sobre hojas prescritas y raíz marcada o libre.
    # Una pareja de hijos se forma por dos subárboles. Cuatro parejas dan un padre.
    costs = {(0, False): 0, (1, True): 0}
    tested = 0
    for j in range(1, 4):
        pairs = {}
        for (u, a), s in costs.items():
            for (v, b), t in costs.items():
                key = (u+v, a and b)
                pairs[key] = min(pairs.get(key, 10**9), s+t+int(a or b))
        costs = {(0, False): 0}
        for _ in range(4):
            new = {}
            for (u, a), s in costs.items():
                for (v, b), t in pairs.items():
                    key = (u+v, a or b)
                    new[key] = min(new.get(key, 10**9), s+t)
            costs = new
        for (k, marked), c in costs.items():
            require(7*c*8**j >= 4*k*(8**j-1), "propagación en árbol", j, k, marked)
            tested += 1
        require(7*costs[8**j, True] == 4*(8**j-1), "extremo lleno", j)
    return tested


def matchings():
    # Esperanza de emparejamientos más cortos como testigos de uno largo.
    universe = tuple(range(8))
    graphs = [[(i, (i+1) % 8) for i in universe] + [(0, 4), (1, 3)],
              [(i, j) for i in range(4) for j in range(4, 8)]]
    checked = 0
    for edges in graphs:
        matched = [Counter() for _ in range(5)]
        for j in range(1, 5):
            for subset in combinations(edges, j):
                vertices = set().union(*subset)
                if len(vertices) == 2*j:
                    matched[j][sum(1 << v for v in vertices)] += 1
        for p in (F(1, 5), F(1, 3), F(2, 3)):
            mu = p*p*len(edges)
            tail = [0]*5
            mean = [0]*5
            for C in range(1 << len(universe)):
                pr = p**C.bit_count() * (1-p)**(len(universe)-C.bit_count())
                count = [sum(mult for T, mult in d.items() if not T & ~C) for d in matched]
                for k in range(1, 5):
                    mean[k] += pr*count[k]
                    if count[k]:
                        tail[k] += pr
                        require(all(count[j] >= comb(k, j) for j in range(1, k+1)),
                                "subemparejamientos")
            for j in range(1, 5):
                require(mean[j] == sum(matched[j].values())*p**(2*j), "esperanza")
                for k in range(j, 5):
                    require(tail[k]*comb(k, j) <= mean[j] <= mu**j/factorial(j),
                            "cola de emparejamientos", k, j)
                    checked += 1
    return checked


def prediction():
    # El diccionario tiene repeticiones. La predicción puede no pertenecer a él.
    D = list(product((0,), range(3), range(2), range(2)))
    D += [(1, 0, 0, 1), (1, 0, 1, 0), (1, 1, 0, 0), (1, 1, 1, 1)]
    D += D[:3]
    coords = range(4)

    def decode(seed):
        live = [w for w in D if all(w[q] == z for q, z in seed)]
        out = []
        for q in coords:
            count = Counter(w[q] for w in live)
            out.append(min(b for b, m in count.items() if m == max(count.values())))
        return live, tuple(out)

    cases = ambiguous = 0
    for word in set(D):
        for bits in range(16):
            A = [q for q in coords if bits & 1 << q]
            stack = [frozenset()]
            while stack:
                seed = stack.pop()
                live, pred = decode(seed)
                require(word in live and len(live)*2**len(seed) <= len(D), "reducción a la mitad", seed)
                wrong = [q for q in A if pred[q] != word[q]]
                if wrong:
                    for q in wrong:
                        extension = seed | {(q, word[q])}
                        new, _ = decode(extension)
                        require(2*len(new) <= len(live), "predicción errónea", word, q)
                        stack.append(extension)
                else:
                    require(all(q in A for q, z in seed), "semilla activa")
                    if seed and pred not in D and any(w[q] != pred[q] for w in live for q in A):
                        ambiguous += 1
                    cases += 1
    require(ambiguous, "faltan ejemplos de ambigüedad")
    return cases, ambiguous


def main():
    if sys.argv[1:] == ["--self-test"]:
        masks(drop_beta=True)
        return
    require(len(sys.argv) == 1, "argumentos")
    print("CONTROL_OK", "bandas", exponents(), "alturas", heights(),
          "aristas", signed_graph(), "máscaras", masks(), "casos", concrete(),
          "podas", pruning(), "árbol", tree_marks(), "emparejamientos", matchings(),
          "predicción", prediction())


if __name__ == "__main__":
    main()
