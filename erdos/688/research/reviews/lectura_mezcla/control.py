"""Contrastes independientes de B-299 con aritmética exacta."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd
import sys


class Violation(Exception):
    pass


def require(test, *args):
    if not test:
        raise Violation(" ".join(map(str, args)))


# Elementos a+bz+cz² de F_125 codificados por a+5b+25c. Se usa la traza.
def pack(a, b, c):
    return a % 5 + 5*(b % 5) + 25*(c % 5)


def multiply(x, y):
    a, b, c = x % 5, x//5 % 5, x//25
    d, e, f = y % 5, y//5 % 5, y//25
    # z³ = -1-z, z⁴ = -z-z²
    return pack(a*d-b*f-c*e, a*e+b*d-b*f-c*e-c*f, a*f+b*e+c*d-c*f)


E = range(125)
P = range(5)
mul = [[multiply(x, y) for y in E] for x in E]
plus = [[pack(x+y, x//5+y//5, x//25+y//25) for y in E] for x in E]
neg = mul[4]
frob = [mul[x][mul[mul[x][x]][mul[x][x]]] for x in E]
trace = [plus[x][plus[frob[x]][frob[frob[x]]]] for x in E]
dual = [[trace[mul[x][y]] for y in E] for x in E]


def field_check():
    require(all((x**3+x+1) % 5 for x in P), "raíz del cúbico")
    require(all(len(set(mul[x])) == 125 and frob[frob[frob[x]]] == x
                for x in E if x), "producto o Frobenius")
    require(set(trace) == set(P) and len({tuple(row) for row in dual}) == 125,
            "traza degenerada")


# En la miniatura curva U se genera por u=1+z. Z se guarda por su valor en u.
unit = 6


def curved(a, B, l, r):
    # alpha=l*u, tau=r*u. Devuelve v1,v2 y los dos funcionales m_j B_a.
    beta = mul[frob[B]][mul[B].index(1)]
    delta = plus[frob[a]][neg[mul[beta][a]]]
    alpha, tau = mul[unit][l], mul[unit][r]
    v1 = neg[mul[alpha][beta]]
    v2 = plus[mul[mul[alpha][delta]][mul[B].index(1)]][neg[mul[tau][beta]]]
    d1 = plus[mul[v1][a]][mul[alpha][frob[a]]]
    d2 = plus[mul[v2][a]][mul[tau][frob[a]]]
    return v1, v2, d1, d2


def intersections(mutant):
    # K={0,1,3}, C_(d,b)=(d,b). J=(1,0) y (2,0) contienen t=0,1.
    # Extremos i(0)=0, i(1)=1+z². El centro es la única intersección.
    c = 26
    counts, partial = [], 0
    for r in (1, 0, 2, 3, 4):
        views = []
        for B in (5, 10):
            a = plus[c][neg[B]]
            v1, v2, _, d2 = curved(a, B, 1, r)
            # Histograma de los 625 pares (Y,Z) a X=0. Se conserva el orden.
            projected = [((dual[v1][y]+z) % 5, (dual[v2][y]+r*z) % 5)
                         for y, z in product(E, P)]
            require(set(Counter(projected).values()) == {25}, "proyección")
            views.append((projected, dual[0 if mutant else d2]))
        (A, f), (B, h) = views
        require([i for i, a in enumerate(A) if a == (0, 0)]
                == [i for i, b in enumerate(B) if b == (0, 0)], "núcleo en Q")
        # Acumular directamente los dos destinos sobre TODAS las filas.
        joint = Counter()
        for x in E:
            for (s, t), (u, v) in zip(A, B, strict=True):
                joint[((s+f[x]) % 5, t, (u+h[x]) % 5, v)] += 1
        first = sum(n for key, n in joint.items() if key[:2] == (0, 0))
        shared = joint[0, 0, 0, 0]
        goal = 625 if r in (0, 1) else 125
        require(first == 3125 and shared == goal, "filas comunes", shared, "!=", goal,
                "con tau =", r, "alpha")
        require(set(joint.values()) == {goal}, "fibras desiguales")
        counts.append(shared)
        # 12 capas completas y un prefijo de la última. Se ensayan los 626 cortes.
        for n in range(626):
            bins = Counter(((s+f[12]) % 5, t) for s, t in A[:n])
            for point in product(P, repeat=2):
                size = 12*25+bins[point]
                require(12*abs(25*size-(12*625+n)) <= 12*625+n,
                        "error relativo de la capa", point, n)
            partial += 1
    # La ley completa permite alpha=0, tau distinto de cero. Ambos sistemas
    # son entonces idénticos aunque las curvaturas sean distintas.
    left, right = (curved(plus[c][neg[B]], B, 0, 1) for B in (5, 10))
    require(left == right, "ley degenerada")
    coincident = sum(dual[left[3]][x] == 0 and (dual[left[1]][y]+z) % 5 == 0
                     for x, y, z in product(E, E, P))
    require(coincident == 3125, "solapamiento degenerado")
    return tuple(counts), partial, coincident


def covariance():
    # Una etiqueta t=1 en los 300 planos curvos que la activan.
    # Se integran las semillas por la imagen de los dos generadores de la ley.
    K = (0, 1, 3)
    v0, p0, b0 = 125, 310, 372
    g = [p0*(sum((x-t*x) % 5 == 0 for t in K)-1)-v0 for x in P]
    require(sum(g) == -5, "centrado de la recta")
    variance = F(sum(x*x for x in g), 5)-1
    tables = {}
    for u, v in product(P, repeat=2):
        laws = []
        for alphas in (P, range(1, 5)):
            total = sum(g[x]*g[(x+l*u+r*v) % 5] for x, l, r in product(P, alphas, P))
            laws.append(F(total, 25*len(alphas)))
        tables[u, v] = laws

    # Recorrer también los bloques sin la etiqueta para el mayorante común (14).
    modes, weights = [0]*3, [0]*125
    grams = [[72]*2 for _ in E]  # 72 planos afines con media de productos 1
    for d, b, i, j in product(range(1, 5), P, P, P):
        active = 1 in {(d*k+b) % 5 for k in K}
        B, a = pack(0, d, b), pack(1, i, j)
        y = plus[a][B]  # i(1)-i(0)
        z = mul[unit][frob[y]]
        v = [curved(a, B, l, r) for l, r in ((1, 0), (0, 1))]
        ratio = mul[a][mul[B].index(1)]
        diff = plus[frob[a]][neg[mul[a][mul[frob[B]][mul[B].index(1)]]]]
        gram_modes = [0, 0, 0]
        for x in range(1, 125):
            w = mul[x][diff]
            one = dual[unit][w] == 0
            both = one and dual[unit][mul[ratio][w]] == 0
            weights[x] += 4*both+one
            kind = int(one)+int(both)
            gram_modes[kind] += 1
            if not active:
                continue
            modes[kind] += 1
            py, pz = mul[x][y], dual[z][x]
            shifts = []
            for (l, r), (v1, v2, _, d2) in zip(((1, 0), (0, 1)), v, strict=True):
                h = (dual[v1][py]+l*pz+dual[d2][x]) % 5
                require(h == (dual[v2][py]+r*pz) % 5, "resto en t=1")
                shifts.append(h)
            full, main = tables[tuple(shifts)]
            require(full == 1+both*variance, "ley completa", kind)
            require(main == 1+(both-F(one and not both, 4))*variance, "ley principal")
            grams[x][0] += full
            grams[x][1] += main
        require(gram_modes == [100, 20, 4], "núcleos", gram_modes)
    require(sum(weights) == 500*(4*4+24), "suma del mayorante")
    for x in range(1, 125):
        bound = 1+F(5*p0*p0*weights[x], 4*b0)
        require(all(abs(t/b0) <= bound for t in grams[x]), "suma por etiqueta", x)
    return tuple(modes), len({tuple(row) for row in grams[1:]})


def affine():
    # U=E para esta comprobación separada. Cada J define un plano de U.
    spaces = set()
    a, t = 5, 2
    count = 0
    for d, b in product(range(1, 5), P):
        u, v = pack(1, 0, d), pack(0, 1, b)
        plane = frozenset(plus[mul[u][l]][mul[v][r]] for l, r in product(P, repeat=2))
        require(len(plane) == 25 and plane not in spaces, "planos afines de U")
        spaces.add(plane)
        h = mul[frob[a]][mul[a].index(1)]
        v1 = neg[mul[u][h]]
        for x in range(1, 125):
            y, z = mul[a][x], mul[frob[a]][x]
            l1 = dual[v1][mul[t][y]]+dual[u][mul[t][z]]
            histogram = Counter()
            for gamma in E:
                v2 = plus[mul[gamma][mul[a].index(1)]][neg[mul[v][h]]]
                first = (l1+dual[v2][y]+dual[v][z]) % 5
                second = (dual[v2][mul[t][y]]+dual[v][mul[t][z]]) % 5
                require(second == t*first % 5 and first == dual[gamma][x], "afín")
                histogram[first] += 1
                count += 1
            require(set(histogram.values()) == {25}, "ley de gamma")
    return len(spaces), count


def tower():
    # Las dimensiones originales 9 y 5. w³+w+z es irreducible sobre F_125.
    require(all(plus[mul[x][mul[x][x]]][x] != neg[5] for x in E), "raíz en la torre")
    basis = tuple(tuple(5**(i % 3) if j == i//3 else 0 for j in range(3))
                  for i in range(9))

    def add(x, y):
        return tuple(plus[a][b] for a, b in zip(x, y, strict=True))

    def times(x, y):
        a, b, c = x
        d, e, f = y
        high = plus[mul[b][f]][mul[c][e]]
        top = mul[c][f]
        return (plus[mul[a][d]][neg[mul[5][high]]],
                plus[plus[mul[a][e]][mul[b][d]]][neg[plus[high][mul[5][top]]]],
                plus[plus[mul[a][f]][mul[b][e]]][plus[mul[c][d]][neg[top]]])

    def power(x, k):
        a = basis[0]
        while k:
            if k % 2:
                a = times(a, x)
            x = times(x, x)
            k //= 2
        return a

    def scale(u, x):
        return tuple(mul[u % 5][a] for a in x)

    def form(x):
        return tuple(trace[times(x, z)[0]] for z in basis)

    U = [add(basis[i], basis[4+i]) for i in range(4)]+[basis[8]]
    h, c = basis[0], add(basis[1], basis[6])
    t1, t2 = 2, 4
    curves = [basis[2], scale(2, basis[2]), basis[3], basis[4],
              add(basis[5], basis[6]), scale(3, add(basis[5], basis[6]))]

    def rows(B, l, r):
        # Se calculan las ecuaciones directamente en las dos fibras
        # (m2-t*m1)(Q-B_{i(t)}X)=0, sin construir el par de desplazamientos.
        def vector(v):
            out = (0, 0, 0)
            for x, u in zip(v, U, strict=True):
                out = add(out, scale(x, u))
            return out
        alpha = vector(l)
        beta = power(B, 4)
        delta = add(power(c, 5), scale(-1, times(c, beta)))
        d1 = times(delta, power(B, 5**9-2))
        require(times(B, d1) == delta and any(delta), "cociente en la torre")
        data = []
        for t in (t1, t2):
            label = add(h, scale(t, c))
            z = tuple((y-t*x) % 5 for x, y in zip(l, r, strict=True))
            u = vector(z)
            v = add(times(alpha, d1), scale(-1, times(beta, u)))
            b = add(times(v, label), times(u, power(label, 5)))
            data.append(form(scale(-1, b))+form(v)+z)
        return data

    def image(cols):
        # Contar puntos de imagen en F_5^4 por sumas de rectas.
        points = {(0, 0, 0, 0)}
        for col in cols:
            if col not in points:
                points = {tuple((x+j*y) % 5 for x, y in zip(p, col, strict=True))
                          for p in points for j in P}
        return len(points)

    l = (1, 0, 0, 0, 0)
    cases = Counter()
    for r in [(x, 0, 0, 0, 0) for x in P]+[(0, 1, 0, 0, 0), (1, 0, 2, 4, 3)]:
        tables = [rows(B, l, r) for B in curves]
        for i, j in combinations(range(len(curves)), 2):
            cols = list(zip(*(tables[i]+tables[j]), strict=True))
            small, large = image(cols[9:]), image(cols)
            parallel = any(curves[j] == scale(b, curves[i]) for b in range(1, 5))
            require(large in (125, 625) and small <= large, "sistema completo", i, j)
            require((small == 25) == (parallel and not any(r[1:])), "sistema proyectado")
            if small == 25:
                require(large == (125 if r[0] in (t1, t2) else 625), "rango al reponer X")
            cases[small, large] += 1
    return tuple(sorted(cases.items()))


def omissions():
    # Dimensiones originales. Comparación del recuento en un lote con la tabla.
    data = []
    for q, k in ((5, 3), (5, 4), (7, 5), (11, 6), (19, 8)):
        v = q**7
        p = F(q*(v-1), k-1)
        lam = k*(k-1)*q**3
        target = lam*p*p
        n = -(-target.numerator//target.denominator)
        rho = target/n
        G, holes = divmod(n, q**5)
        first, later = k*(v-q**5), k*(q**5-1)
        theta, s = F(later, first+later), v/p
        points = first+later
        repeated = first+(k-1)*later
        cost = first*((k-1-s)**2+(q-1)*s*s)+later*((k-1)*(1-s)**2+(q-k+1)*s*s)
        H = rho*(1+theta*(k-2))/q
        C = rho*((1-theta)*(k-1)**2/q+theta*(k-1)/q-2*s*(k-1)/q+s*s)
        require(G >= v*(v-1) and q**3*q*points == rho*n/p, "lote")
        require(p*q**3*repeated == n*H and p*q**3*cost == n*C, "pesos")
        require(s*(s*H)/(s*H+s*H) == s/2 != s/(1+s), "escala del rango")
        for omitted in range(1+bool(holes)):
            K = F(k*(k-1)-omitted, q*q*G)
            require(K/(rho/p**2) == F(n, G*q**5)*(1-F(omitted, k*(k-1))), "pareja")
            if not holes:
                # Punto de consulta en z=0. En la semilla doblemente nula
                # todas las filas de cada grupo curvo activo dan el cruce.
                require(F(k*(k-1), G)/K == q*q, "semilla excepcional")
        data.append(holes)
    return tuple(data)


def overlaps():
    # Grafo de CUATRO aristas para el refuerzo de (23).
    tests = shifts = 0
    worst = [-100, -100]
    for m in range(4, 17):
        for d in range(1, m):
            small = int(m//gcd(m, d) <= 3)
            for starts in combinations(range(m), 4):
                edges = [(x, (x+d) % m) for x in starts]
                components = []
                for x, y in edges:
                    joins = {x, y}
                    for block in components.copy():
                        if x in block or y in block:
                            joins.update(block)
                            components.remove(block)
                    components.append(joins)
                score = 14*len(components)-12*sum(map(len, components))
                worst[small] = max(score, worst[small])
                tests += 1
        for a in range(m):
            for b in range(m+1):
                pairs = [((a+g) % m, (b+g) % (m+1)) for g in range(m)]
                for x, y in pairs:
                    require(y == (x+b-a-int(x < a)) % (m+1), "dos tamaños", m)
                    shifts += 1
    require(worst == [-34, -20], "exponente de solapamiento", worst)
    return tests, shifts, tuple(worst)


def balanced(edges, limit):
    # Recorte por emparejamientos bipartitos, sin depender de multiplicadores.
    graph = {e: [f for f in edges if not set(e) & set(f)] or [e] for e in edges}
    degree = len(graph[edges[0]])
    if degree <= limit:
        return graph
    out = {e: [] for e in edges}

    def augment(e, seen):
        for f in graph[e]:
            if f in seen:
                continue
            seen.add(f)
            if f not in current or augment(current[f], seen):
                current[f] = e
                return True
        return False

    for _ in range(limit):
        current = {}
        for e in edges:
            require(augment(e, set()), "no hay emparejamiento", e)
        for f, e in current.items():
            graph[e].remove(f)
            out[e].append(f)
    columns = Counter(f for e in edges for f in out[e])
    require(all(len(out[e]) == len(set(out[e])) == columns[e] == limit
                for e in edges), "borrado desequilibrado")
    return out


def arithmetic():
    # Se usan clases enteras, manteniendo n < (min p)^3. H,Y y la banda
    # son de ensayo. Todos los sitios se reconstruyen por CRT por parejas.
    n, H, Y = 8_000_000, 1000, 625
    j, start = n//2, (211, 223)
    pivot = j+start[0]*start[1]
    residues = {p: j for p in (*start, 269, 271, 281)}
    for a, b, c, d, f in ((227, 229, 241, 307, 233), (239, 277, 251, 257, 263)):
        residues[a] = residues[b] = pivot
        residues[c] = residues[d] = residues[f] = pivot+2*a*b
    require(all(p >= 2 and all(p % h for h in range(2, p)) for p in residues)
            and min(residues)**3 > n, "primos")
    cap = max(residues)**2
    require(6*cap <= H*Y and 1+5*H*Y <= j <= n-5*H*Y, "interior")
    visits = defaultdict(set)
    origins = {}
    for p, q in combinations(sorted(residues), 2):
        a = residues[p] % p
        r = (a+p*((residues[q]-a)*pow(p, -1, q) % q)) or p*q
        origins[p, q] = r
        for t in range(r, n+1, p*q):
            visits[t].update((p, q))
    pairs = {t: tuple(combinations(sorted(edges), 2)) for t, edges in visits.items()}
    norm = sum(len(S)-1 for S in visits.values())
    require(sum(F(len(pairs[t]), len(edges)) for t, edges in visits.items())*2 == norm,
            "marca recíproca")
    for t, edges in visits.items():
        require(edges == {p for p, r in residues.items() if (t-r) % p == 0}, "CRT", t)
    # Consulta y=(h,-h,h,-h). Número exacto de filas por suma acotada.
    radius = 2*(H-1)
    weights = []
    for r in range(radius+1):
        weights.append(sum((-1)**i * comb(4, i)*comb(r+radius-i*H+3, 3)
                           for i in range((r+radius)//H+1)))
    require(2*sum(weights)-weights[0] == H**4 and weights == sorted(weights, reverse=True),
            "pesos por composición")

    sparse = {t: balanced(edges, 2) for t, edges in pairs.items()}
    require(any(len(visits[t]) > 4 for t in sparse), "sin recorte de ramas")
    routes = high = count_prefix = collisions = clean = 0
    for h in (0, 1, 2, 61, 97):
        step = h or 1
        W = ({j: H**4} if not h else
             {j+h*r: weights[abs(r)] for r in range(-radius, radius+1)})
        initial = {(t, e): W[t] for t in W if t in pairs for e in pairs[t]}
        mass = sum(initial.values())
        require(mass and (j, start) in initial, "consulta sin masa")
        # Para todos los módulos, contar en el espacio de sumas reducidas.
        for (p, q), a in origins.items():
            m = p*q
            got = sum(w for (_, e), w in initial.items() if e == (p, q))
            expected = sum(w for t, w in W.items() if (t-a) % m == 0)
            require(got == expected, "marginal de la pareja", p, q)
        # Envolvente máxima por estado. Se dejan elegir los prefijos al final.
        def envelope(t, R):
            if h == 0:
                return H**4 if abs(t-j) <= R else 0
            lo, hi = max(-radius, -((j+R-t)//step)), min(radius, (t+R-j)//step)
            if lo > hi:
                return 0
            return weights[max(0, lo, -hi)]
        maxima = {b: {t: envelope(t, b*cap) for t in pairs} for b in range(1, 7)}
        for b in range(1, 7):
            for t in (j, pivot, j-b*cap-5, j+b*cap+11, 1):
                require(envelope(t, b*cap) ==
                        max((w for u, w in W.items() if abs(t-u) <= b*cap), default=0),
                        "máximo por estado", h, t, b)
        for clipped, bs in product((False, True), permutations((1, 2, 3))):
            # Registro de caminos sin fusionar al llegar a un mismo sitio.
            paths = [(t, e, (t, e), (), 1, ()) for t, e in initial]
            total = 0
            for turn, b in enumerate(bs):
                total += b
                following, terminal = [], Counter()
                for t, e, root, shifts, den, degrees in paths:
                    delta = b*e[0]*e[1]
                    u = t+delta
                    require(1 <= u <= n and visits[t] & visits[u] == set(e),
                            "transporte exacto", t, u, e)
                    disjoint = tuple(z for z in pairs[u] if not set(e) & set(z))
                    options = (disjoint or (e,)) if turn < 2 else (e,)
                    deg = len(visits[u])
                    if turn < 2:
                        require(16*len(options) >= deg**2, "ramas", deg)
                        if clipped:
                            options = sparse[u][e]
                            require(len(options) == min(2, len(disjoint) or 1), "recorte")
                    for f in options:
                        d = den*len(options)
                        following.append((u, f, root, shifts+(delta,), d, degrees+(deg,)))
                        terminal[u, f] += F(initial[root], d)
                paths = following
                require(sum(terminal.values()) == mass, "masa no conservada")
                paid = F(0)
                for (u, _), v in terminal.items():
                    require(v <= maxima[total][u], "concentración terminal", h, bs, u)
                    paid += v/len(visits[u])
                budget = sum(maxima[total][t]*(len(S)-1) for t, S in visits.items())
                require(2*paid <= budget, "presupuesto recíproco", h, bs, total)
                count_prefix += 1
            by_root, families = Counter(), defaultdict(dict)
            for u, _, root, shifts, den, degrees in paths:
                prob = F(1, den)
                by_root[root] += prob
                a, b = degrees[:2]
                mean = (F(1, a)+F(1, b))/2
                if clipped:
                    require(den <= 4, "límite de prefijos")
                else:
                    require(prob <= (4*mean)**4, "media de inversos", degrees)
                routes += 1
                if min(a, b) > 4:
                    high += 1
                    seen = families[root, u]
                    key = tuple(sorted(shifts))
                    require(key not in seen, "permutación espuria", root, u)
                    if seen:
                        collisions += 1
                        # Primer reencuentro tras dos pasos distintos.
                        for earlier in seen.values():
                            other = earlier[1]
                            require(other != shifts[1] and (other-shifts[1]) % bs[2] == 0,
                                    "divisibilidad antes del retorno")
                    t = root[0]
                    old = set(visits[t])
                    for j0, jump in zip(bs, shifts, strict=True):
                        previous = t
                        t += jump
                        common = visits[t] & visits[previous]
                        require(len(common) == 2 and jump == j0*min(common)*max(common),
                                "letras transportadas")
                        if visits[t] & old != common:
                            break
                        old.update(visits[t])
                    else:
                        clean += 1
                    seen[key] = shifts
            require(all(by_root[x] == 1 for x in initial), "normalización por origen")
    require(collisions >= 5 and clean > 0, "encuentros ausentes", collisions)
    return len(pairs), norm, count_prefix, routes, high, clean, collisions


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise Violation("argumentos")
    field_check()
    result = intersections(bool(sys.argv[1:]))
    print("CONTROL_OK", result, covariance(), affine(), tower(), omissions(), overlaps(), arithmetic())


if __name__ == "__main__":
    try:
        main()
    except Violation as issue:
        print("VIOLATION:", issue)
        sys.exit(10)
