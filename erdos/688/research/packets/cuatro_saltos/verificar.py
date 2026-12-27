"""B-304. Comprobaciones finitas por enumeración y por fracciones."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


N = 2 ** 40
PRIMES = tuple(p for p in range(2 ** 14, 2 ** 15)
               if 2 ** 368 < p ** 25 <= 2 ** 369
               and all(p % i for i in range(2, isqrt(p) + 1)))
EDGES = (
    ((27541, 27527), (26993, 27329), (27277, 27529),
     (27509, 27143), (27299, 27067), (27691, 27487)),
    ((27487, 27539), (27109, 27277), (27479, 27409), (27281, 27197),
     (27061, 27743), (27617, 27691), (27733, 27011))
)


def residues(k, factor, mutate):
    """Una clase para cada primo del intervalo preciso. Cada anillo es independiente."""
    edges = EDGES[k - 6]
    labels = [p for e in edges for p in e]
    check(len(labels) == len(set(labels)) == 2*k and set(labels) <= set(PRIMES),
          "etiquetas", edges)
    coef = [k - 5, 1, 1] + [-1]*(k - 3)
    if mutate and k == 7:
        coef[0] -= 1
    z = [N // 2]
    for e, h in zip(edges, coef):
        z.append(z[-1] + factor * h * prod(e))
    check(z.pop() == z[0], "no cierra la suma de productos", k, coef)
    extra = [[x + h * prod(e) for h in (13, 17)] for x, e in zip(z, edges)]
    sites = z + sum(extra, [])
    check(len(set(sites)) == 3*k and 1 <= min(sites) <= max(sites) <= N, "sitios")
    free = iter(p for p in PRIMES if p not in labels)
    want = {x: set(edges[i-1] + edges[i]) for i, x in enumerate(z)}
    for i, (e, xs) in enumerate(zip(edges, extra)):
        for y in xs:
            want[y] = set(e) | {next(free), next(free)}
        if i % 2:
            want[z[i]].add(next(free))
    classes = {p: x % p for x in sites for p in want[x]}
    for p in free:
        occupied = {x % p for x in sites}
        classes[p] = next(a for a in range(p) if a not in occupied)
    check(set(classes) == set(PRIMES), "faltan clases")
    hit = {x: {p for p in PRIMES if x % p == classes[p]} for x in sites}
    check(hit == want, "aciertos accidentales")
    mask = [[z[i], z[(i + 1) % k]] + extra[i] for i in range(k)]
    lines = []
    for i, e in enumerate(edges):
        step = prod(e)
        start = (z[i]-1) % step + 1
        line = range(start, N+1, step)
        check(all(x in line for x in mask[i]), "progresión", i)
        lines.append(line)
    total = 0
    for p, q in combinations(PRIMES, 2):
        a = classes[p] + p * ((classes[q]-classes[p]) * pow(p, -1, q) % q)
        total += len(range(a or p*q, N+1, p*q))
    return z, extra, edges, hit, mask, lines, total


def arrivals(e0, s, L, edges, hit, mask, lines):
    """Todas las historias de la ley original que siguen en la máscara, sin renormalizar."""
    def extend(e, pos, a, b, weight):
        for x in mask[e]:
            if x == pos:
                continue
            w = weight / (len(lines[e])-1)
            if len(a) == L:
                yield a, b + (x,), w
                continue
            allowed = list(combinations(sorted(hit[x] - set(edges[e])), 2))
            check(len(allowed) == comb(len(hit[x])-2, 2), "cambio")
            for f, ef in enumerate(edges):
                if x in mask[f] and tuple(sorted(ef)) in allowed:
                    yield from extend(f, x, a + (f,), b + (x,), w/len(allowed))
    yield from extend(e0, s, (e0,), (), Q(1))


def primitive_split(x, xp, y, labels):
    """Fase centrada, reducción de cada primo y partición de los pesos de (22c)."""
    def residue(tuples):
        modulus = prod(p for p, _ in tuples)
        value = sum(((modulus//p)*pow(modulus//p, -1, p)*a) for p, a in tuples)
        return value % modulus

    def triangular(length):
        floor = int(length)
        return 1+2*floor-Q(floor*(floor+1), 1)/length

    pairs = list(zip(labels, (x, x, xp, xp)))
    D = prod(labels)
    L = Q(D, 8*N)
    phase = Q(residue(pairs)-N//2, D)
    check(residue(pairs) == y, "resto chino del cierre", y)
    reduced = Q()
    for prime in labels:
        remaining = [(p, a) for p, a in pairs if p != prime]
        t = Q(residue(remaining)-N//2, D//prime)
        check((prime*phase-t) % 1 == 0, "reducción de fase", prime)
        reduced += triangular(L/prime)
    cardinal = moment = 0
    for j in range(1, int(L)+1):
        if gcd(j, D) == 1:
            cardinal += 1
            moment += j
    main = 2*(cardinal-moment/L)
    check(triangular(L) == main+reduced-3 and triangular(L) >= L,
          "pesos de las frecuencias", L)


def three_and_three(data, h, base):
    """La terna inicial, los dos cierres independientes y el ángulo racional."""
    z, extra, edges, hit, mask, lines, total = data
    k = len(edges)
    prob, expected, count = Q(), Q(), 0
    for i, s in enumerate(z):
        for f, g in ((i-1, i), (i, i-1)):
            path = [list(arrivals(j % k, s, 3, edges, hit, mask, lines)) for j in (f, g)]
            for (a, b, u), (c, d, v) in product(*path):
                if b[-1] != d[-1] or len(set(a+c)) != 6:
                    continue
                if len({s, *b, *d}) != 6 or not set(b+d) <= set(z):
                    continue
                check(k == 6 and b[-1] == z[(i+3) % k], "opuestos", b, d)
                prob += u*v/(total*h[i])
                count += 1
                e, t = a[-1], c[-1]
                x, xp, y = b[-2], d[-2], b[-1]
                m, mp = prod(edges[e]), prod(edges[t])
                D = m*mp
                K = D//(8*N)
                theta = Q((xp-x)*pow(m, -1, mp), mp)
                check((theta-Q(y-x, D)) % 1 == 0, "ángulo", e, t)
                check(K*abs(y-x)*8 <= D and 0 < K < mp, "argumentos")
                # Inclusión-exclusión en el intervalo [K,2K).
                missing = 0
                labels = edges[e] + edges[t]
                primitive_split(x, xp, y, labels)
                for r in range(1, 5):
                    for subset in combinations(labels, r):
                        q = prod(subset)
                        missing += (-1)**(r+1)*((2*K-1)//q - (K-1)//q)
                check(0 <= 2*missing <= K, "frecuencias coprimas", K, missing)
                check(N <= 64*K*(len(lines[e])-1)*(len(lines[t])-1), "premio")
            if k == 6:
                expected += base*h[(i+3) % k]
    check(count == (12 if k == 6 else 0) and prob == expected,
          "tres y tres", k, count, prob, expected)
    return count


def count_collisions(data):
    z, extra, edges, hit, mask, lines, total = data
    k = len(edges)
    counts, probs = Counter(), Counter()
    for e0 in range(k):
        for s in extra[e0]:
            paths = {l: list(arrivals(e0, s, l, edges, hit, mask, lines))
                     for l in (3, 4)}
            for l in (3, 4):
                for (a, b, u), (c, d, v) in product(paths[4], paths[l]):
                    if b[-1] != d[-1]:
                        continue
                    shared = a[-1] == c[-1]
                    if shared and (l != 4 or b[-1] not in extra[a[-1]]):
                        continue
                    vertices = a + c[1:-1][::-1] if shared else a + c[1:][::-1]
                    y = b[:-1] + d[:-1][::-1] if shared else b + d[:-1][::-1]
                    if len(set(vertices)) != len(vertices) or len(set(y)) != len(y):
                        continue
                    if not set(y) <= set(z):
                        continue
                    check(len(y) == k and len(vertices) == k, "otro circuito")
                    for i, j in combinations(range(k), 2):
                        expected = set(edges[vertices[j]]) if j-i == 1 else set()
                        if j-i == k-1:
                            expected = set(edges[vertices[0]])
                        check(hit[y[i]] & hit[y[j]] == expected, "intersección de listas")
                    name = (l, shared)
                    counts[name] += 1
                    probs[name] += u*v/total
    h = [comb(len(hit[x])-2, 2) for x in z]
    l = [len(t)-1 for t in lines]
    base = Q(1, total * prod(h) * prod(l))
    x43 = x44 = same = Q()
    for i in range(k):
        for sign in (-1, 1):
            # El cuarto contacto desde la pareja i con esta orientación.
            j = (i + 4) % k if sign == 1 else (i-3) % k
            term = 2 * base / l[i]
            if k == 6:
                x43 += term * h[j]
                same += 2 * term / l[(i+3*sign) % k]
            else:
                x44 += term * h[j]
    check(probs[3, False] == x43 and probs[4, False] == x44 and probs[4, True] == same,
          "pesos independientes frente a anillos", k, probs, x43, x44, same)
    check(sum(counts.values()) == (72 if k == 6 else 28), "recuento", counts)
    return sum(counts.values()) + three_and_three(data, h, base)


def matprod(A, B):
    C = defaultdict(Q)
    for (i, j), a in A.items():
        for (u, v), b in B.items():
            if j == u:
                C[i, v] += a*b
    return dict(C)


def traces(data, moduli):
    z, extra, edges, hit, mask, lines, total = data
    k = len(z)
    P = {}
    lengths = {}
    graph = defaultdict(list)
    for i, d in enumerate(moduli):
        seq = lines[i]
        for x in mask[i]:
            r = seq.index(x) % d
            lengths[i, r] = len(seq[r::d])
            graph[x].append((i, r))
    for x, ids in graph.items():
        for v, u in product(ids, repeat=2):
            if set(edges[v[0]]).isdisjoint(edges[u[0]]):
                P[v, u] = Q(1, lengths[v] * comb(len(hit[x])-2, 2))
    for (i, j), a in P.items():
        check(a*lengths[i] == P[j, i]*lengths[j], "reversibilidad")
    for i in lengths:
        check(sum(a for (v, u), a in P.items() if v == i) <= 1, "fila")
    trace = {}
    A = P
    for j in range(2, 8):
        A = matprod(A, P)
        if j == 3:
            bridge = A
        trace[j] = sum(a for (v, u), a in A.items() if v == u)
    for (i, j), a in bridge.items():
        check(a*lengths[i] == bridge[j, i]*lengths[j], "inversión de tres cambios")
    check(trace[6] == sum(a*bridge[j, i] for (i, j), a in bridge.items()), "dos mitades")
    check(trace[4]**2 <= trace[2]*trace[6], "interpolación")
    check(trace[2] <= sum(Q(comb(len(hit[x]),2), comb(len(hit[x])-2,2)*min(lengths.values())**2) for x in z), "traza segunda")
    count = 0
    clean = Q()
    for path in product((-1, 1), repeat=k):
        i = 0
        steps = []
        weight = Q(1)
        for j in path:
            idx = (i+1) % k if j == 1 else i
            new = (i+j) % k
            x = z[idx]
            v = (i, lines[i].index(x) % moduli[i])
            u = (new, lines[new].index(x) % moduli[new])
            if steps and steps[-1][1] != v:
                break
            steps.append((v, u))
            weight *= P[v, u]
            i = new
        if len(steps) == k and steps[-1][1] == steps[0][0] and abs(sum(path)) == k:
            clean += weight * k
            count += k
    agree = all((z[(i+1) % k]-z[i]) % (prod(e)*d) == 0
                for i, (e, d) in enumerate(zip(edges, moduli)))
    check(count == 2*k*int(agree), "divisibilidad", moduli)
    check(clean <= trace[k], "anillos y traza")
    if k == 7:
        check(trace[7] == clean, "ciclo impar")
    else:
        check(trace[7] == 0 and trace[6] > 0, "alternativa par")
        if agree:
            # Dados dos extremos opuestos hay solo dos recorridos posibles.
            # El par es limpio si y solo si se eligen orientaciones distintas.
            mass = Q()
            for i in range(k):
                walk = [(i+j) % k for j in range(4)]
                keys = [(j, lines[j].index(z[j]) % moduli[j]) for j in walk]
                X, Y = keys[0], keys[-1]
                forward = prod(P[a, b] for a, b in zip(keys, keys[1:]))
                prob = forward / bridge[X, Y]
                check(0 < prob < 1, "opciones opuestas")
                mass += 2*prob*(1-prob)*bridge[X, Y]*bridge[Y, X]
            check(mass == clean, "independencia condicionada")
    return clean


def split_cells(data):
    z, extra, edges, hit, mask, lines, total = data
    k = len(z)
    raw = traces(data, (1,)*k)
    check(raw > 0, "sin cierre inicial")
    mean = Q()
    for moduli in product((2, 3), repeat=k):
        mean += prod(Q(6, 5*d) for d in moduli) * traces(data, moduli)
    ratio = Q(1)
    for e, x, y, line in zip(edges, z, z[1:]+z[:1], lines):
        h = (y-x)//prod(e)
        ratio *= sum(Q(6*len(line), 5*d*len(line[line.index(x) % d::d]))
                     for d in (2, 3) if h % d == 0)
    check(mean == raw*ratio, "promedio por factores")
    return int(mean != 0)


def field_test():
    q = 11
    curves = [
        (1, {(t, c, t*c % q) for t in range(q)}) for c in range(q)
    ] + [(2, {(t, t, t*t % q) for t in range(q)})]
    count = 0
    for degree, A in curves:
        check(all((x*y-z) % q == 0 for x, y, z in A), "cuádrica")
        for a, b, c in product(range(q), repeat=3):
            trans = lambda v, k: ((v[0]+k*a) % q, (v[1]+k*b) % q, (v[2]+k*c) % q)
            overlap = sum(trans(v, 1) in A for v in A)
            if overlap*q > 2*degree*len(A):
                check(a*b % q == 0, "parte homogénea", a, b, c)
                for k in range(q):
                    for v in A:
                        x, y, z = trans(v, k)
                        check((x*y-z) % q == 0, "propagación")
                count += 1
    check(count == q*q+1, "traslaciones ricas", count)
    return count


def field_difference(q):
    """Versión bidimensional de cada vector en el modelo afín."""
    groups = defaultdict(list)
    for point in product(range(q), repeat=7):
        a, b, c, d, f, y, z = point
        matches = []
        for t in range(1, q):
            r = (a+t*b+t*t*d) % q
            s = (t*c+t*t*f) % q
            if (y+t*z-r*f+s*d) % q == 0:
                matches.append((t, r, s))
        for pair in combinations(matches, 2):
            groups[pair].append(point)
    check(len(groups) == comb(q-1, 2)*q**4, "parejas afines", q)
    by_delta = defaultdict(Counter)
    for pair, points in groups.items():
        check(len(points) == q, "longitud afín", q, pair)
        for x, y in product(points, repeat=2):
            if x != y:
                diff = tuple((b-a) % q for a, b in zip(x, y))
                by_delta[diff][pair] += 1
    for diff, weights in by_delta.items():
        check(len(weights) == q*q and set(weights.values()) == {q},
              "explicaciones afines", q, diff)
    correct = sum(max(weights.values()) for weights in by_delta.values())
    check(Q(correct, len(groups)*q*(q-1)) == Q(1, q*q), "reconocimiento", q)
    return len(by_delta)


def margins():
    u, v, tau, width, cap = (Q(t, 1000) for t in (368, 369, 4, 5, 108))
    a = 1-2*v-tau
    t2 = 1-2*a
    check(3*u > 1 and 4*(1-2*v) > 1 and 3*v-1 < cap, "banda")
    check(7*Q(1, 2000) < tau, "siete factores")
    check(-a+t2/2+width == -Q(11, 1000), "margen sexto")
    check(-a+t2/4+5*cap/4 == -Q(2, 1000), "margen séptimo")
    for i in range(2, 200):
        for m in (3, 6, 9):
            c = [len(range(r, i, m)) for r in range(m)]
            check(sum(c) == i and max(c)-min(c) <= 1, "redondeo", i, m)
    return a, t2


def main():
    check(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    mutate = bool(sys.argv[1:])
    a, t2 = margins()
    check(len(PRIMES) == 66, "extremos de la banda")
    pairs = positive = 0
    for k in (6, 7):
        for f in (1, 2, 6):
            data = residues(k, f, mutate)
            pairs += count_collisions(data)
            positive += split_cells(data)
    check(positive == 4, "supervivencia", positive)
    print("banda", len(PRIMES), "historias dobles", pairs,
          "promedios positivos", positive, "traslaciones", field_test())
    print("desplazamientos afines", field_difference(3), field_difference(5))
    print("CONTROL_OK", a, t2)


if __name__ == "__main__":
    main()
