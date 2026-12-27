"""B-184. Verifica márgenes y modelos finitos con aritmética exacta."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def choices(n, pair, classes, r):
    p, q = pair
    x = classes[p] + p * ((classes[q]-classes[p]) * pow(p, -1, q) % q)
    return {y % r for y in range(x or p*q, n+1, p*q)}


def witnesses(fake, stats):
    n, r = 2500000, 211
    pairs = ((223, 227), (229, 233), (239, 241), (251, 257))
    positions = (318993, 2286990, 2000663, 1124591)
    classes = {p: x % p for pair, x in zip(pairs, positions) for p in (r, *pair)}
    check(len(classes) == 9 and all(map(prime, classes)), "etiquetas de la estrella")
    sets, shifts = [], []
    for pair, x in zip(pairs, positions):
        hits = {p for p, b in classes.items() if x % p == b}
        check(hits == set(pair) | {r}, "grado exacto", x)
        m = prod(pair)
        full = choices(n, pair, classes, r)
        direct = {(x+k*m) % r for k in range(-n//m, n//m+1) if 1 <= x+k*m <= n}
        allowed = {k*m % r for k in range(-(n//m), n//m+1) if k != 0}
        check(full == direct and 0 not in allowed, "clases compatibles")
        check({(b-classes[r]) % r for b in full if b != classes[r]} <= allowed,
              "desplazamientos", x)
        sets.append(full)
        shifts.append(allowed)
    check(set.intersection(*sets) == {172}, "cuatro parejas")
    triples = [sorted(set.intersection(*g)) for g in combinations(sets, 3)]
    check(triples == [[1, 140, 172], [79, 172], [45, 172], [13, 172]],
          "testigos de ambigüedad")
    if fake:
        check(triples[0] == [172], "tres parejas fijan la clase", triples[0])
    check(min(len(a & b) for a, b in combinations(sets, 2)) == 7, "dos parejas")
    for x, y in combinations(range(4), 2):
        m = max(prod(pairs[x]), prod(pairs[y]))
        radius = min(min(positions[j]-1, n-positions[j]) for j in (x, y))
        check(r * len(sets[x] & sets[y]) >= (1+radius//m)**2, "pichón", x, y)
    degrees = Counter(z for row in shifts for z in row)
    for k in (2, 3, 4):
        check(sum(comb(d, k) for d in degrees.values()) ==
              sum(len(set.intersection(*g)) for g in combinations(shifts, k)),
              "factoriales", k)
        stats["momentos"] += 1
    stats["ternas_ambiguas"] = len(triples)


def margins(stats):
    u, v, a, t = F("0.38"), F("0.3801"), F(1, 300), F("0.249")
    beta, k = a+t, 1-2*u
    d, m, target = 1-2*beta-v, v-beta, 1-3*beta
    check(beta == F(757, 3000) and target == F("0.243") and 3*u > 1, "banda")
    check(2*v < F("0.995") < F("0.999") < 1 and 2*v < 1-3*a, "traslado")
    check(v < F("0.4") and F("0.2") < t and k < t, "cola y parejas")
    check(2*v+F("0.001") < 1 and v+F("0.001") < 2*t, "prohibidas")
    check(v-u+F("0.001") < t and F("0.248") < t and beta < u, "borrados")
    check(k+v-u < t and d > F("0.11523"), "concentración")
    check(d/2-F("0.0005") > F("0.045") and d-F("0.001") > F("0.113"),
          "desviaciones")
    for w in (u, v):
        loss = v+(v-w)+a
        check(loss+2*k-1 < -F("0.136") and loss+k+w-1 < F("0.004"),
              "altura por suma", w)
        check(loss+3*w/2-1 < -F("0.045"), "caracteres", w)
        check(loss+w-1 < -F("0.236"), "máximo por producto", w)
        check(k-2*F("0.236")/3+(3*(v-k)-u)/3 < F("0.1") and 2*k-w <= F("0.1"),
              "sexto momento", w)
        stats["extremos"] += 1
    check(F("0.101")+2*F("0.0005") == F("0.102") < 2*F("0.054") < F("0.113"),
          "poda y cuartas")
    check(3*F("0.12") < u and F("0.12")-F("0.004") > F("0.113"),
          "alturas intermedias")
    check(F("0.006") < F("0.015") and 2*F("0.015") < F("0.045"),
          "alturas grandes")
    check(F("0.102")-F("0.054") < F("0.05"), "tres en ciclo")
    check(2*(F("0.999")-2*v)-v > F("0.09"), "dos opciones")
    gamma = F(0)
    for j in range(1, 5):
        gamma += F(1, 2*8**(j-1))
        check(gamma == F(4, 7)*(1-F(1, 8**j)), "recurrencia", j)
    check(d*gamma > F("0.0658") and m-F("0.0658") < F("0.062"), "semilla")
    for sig, seed, options in ((F("0.04"), F("0.088"), F("0.347")),
                               (F("0.01"), F("0.118"), F("0.287"))):
        check(m-sig < seed and 2*v-k-a-2*(t+sig) < 0, "frecuencias")
        check(d > 2*sig and k+F("0.001")+2*seed-2*(d-2*sig) < options, "listas")
        check(seed < target/2 and options < u-a, "perfiles")
        stats["semillas"] += 1
    check(4*(target-m) > F("0.46") > 3*m, "ciclos")
    private = F("0.126")
    check(max(private+F("0.248"), 2*private+F("0.001")+v-u, F("0.34")) < u,
          "etiquetas privadas")
    check(private+beta < u and private+a < 1-2*v, "privadas, coordenadas")
    check(2*a < F("0.14") and v-F("0.2") < 1-2*v and v-t < F("0.14"),
          "núcleos de intervalo")


def heights(stats):
    for r in (7, 11, 13, 17, 19, 23, 29, 31):
        for ratio in range(1, r):
            cap = (r-1)//2
            rays = [(i, (ratio*i+cap) % r - cap) for i in range(-cap, cap+1) if i]
            height = min(max(abs(i), abs(j)) for i, j in rays)
            for radius in range(1, cap+1):
                pairs = [(i, j) for i, j in rays if max(abs(i), abs(j)) <= radius]
                check(len(pairs) <= 12*(F(radius**2, r)+F(radius, height)),
                      "cuenta de determinantes", r, ratio, radius)
                if 2*height*radius < r:
                    check(len(pairs) == 2*(radius//height), "recta", r, ratio, radius)
                    stats["rectas"] += 1
                stats["alturas"] += 1
        for H in range(1, min(7, (r+1)//2)):
            g = [a for a in range(-H, H+1) if a]
            sixth = sum(c*c for c in Counter(prod(t) % r for t in product(g, repeat=3)).values())
            for f in (list(range(1, r)), [1, 1, 2], [1, r-1]*5, [3, 3, 3, 1, 1, 2]):
                energy = sum(c*c for c in Counter(a*x % r for a in g for x in f).values())
                limit = len(f)**4 * max(Counter(f).values())**2 * sixth
                check(energy**3 <= limit, "Hölder 3 y 6", r, H, f)
                stats["energías"] += 1


def sampling(stats):
    # Cinco vértices, probabilidad 1/4. Los pesos enteros suman 4^5.
    edges = [2**p+2**q for p, q in combinations(range(5), 2)]
    samples = [(mask, 3**(5-mask.bit_count())) for mask in range(32)]
    base = 4**5
    for marks in range(1 << len(edges)):
        graph = [e for j, e in enumerate(edges) if marks >> j & 1]
        disjoint = sum(not (e & f) for e, f in combinations(graph, 2))
        adjacent = comb(len(graph), 2)-disjoint
        hist = Counter()
        for mask, w in samples:
            hist[sum(mask & e == e for e in graph)] += w
        mu = len(graph)
        check(sum(x*c for x, c in hist.items())*16 == base*mu, "masa")
        check(sum(comb(x, 2)*c for x, c in hist.items())*256 ==
              base*(disjoint+4*adjacent), "parejas independientes")
        centered = sum((16*x-mu)**4*c for x, c in hist.items())
        check(centered <= 64*16**2*base*(16+mu)**2, "cuarto momento en el modelo")
        stats["grafos"] += 1


def trees(stats):
    # (número de hojas fijadas, marca de la raíz) -> mínimo de c.
    costs = {(0, False): 0, (1, True): 0}
    for depth in (1, 2, 3):
        pairs = {}
        for (i, a), s in costs.items():
            for (j, b), t in costs.items():
                key = (i+j, a and b)
                pairs[key] = min(pairs.get(key, 100000), s+t+int(a or b))
        costs = {(0, False): 0}
        for _ in range(4):
            new = {}
            for (i, a), s in costs.items():
                for (j, b), t in pairs.items():
                    key = (i+j, a or b)
                    new[key] = min(new.get(key, 100000), s+t)
            costs = new
        for (leaves, mark), c in costs.items():
            check(7*c*8**depth >= 4*(8**depth-1)*leaves, "árbol", depth, leaves, c)
            check(7*c >= 4*(leaves-int(mark)), "marcas", leaves, c)
            stats["árboles"] += 1
        check(7*costs[(8**depth, True)] == 4*(8**depth-1), "árbol completo")


def seed_filter(stats):
    # Mayorante del espectro de §7. Se contrasta su consecuencia para la
    # varianza contando las opciones exactamente, sin redondear las fases.
    n = 2500000
    labels = (223, 227, 229, 233, 239, 241, 251, 257)
    pairs = tuple(combinations(labels, 2))
    K = 1+n//min(map(prod, pairs))
    for r in (211, 241, 263):
        actual = [pair for pair in pairs if r not in pair]
        check(K < r, "pasos no repetidos")
        mass_bound = len(actual)*sum(F(1, h) for h in range(1, (r+1)//2))
        envelope = []
        for a in range(1, r):
            residues = [a*p*q % r for p, q in actual]
            distances = [min(v, r-v) for v in residues]
            direct = sum(min(F(K), F(r, 2*h)) for h in distances)
            dyadic = sum(F(2*K, 2**j)*sum(K*h <= r*2**j for h in distances)
                         for j in range(K.bit_length()+1))
            check(direct <= dyadic, "frecuencia", a, r)
            envelope.append(dyadic)
        for classes in (dict.fromkeys(labels, 0), dict.fromkeys(labels, 1),
                        {p: p % 7 for p in labels}, {p: (p**2+1) % 17 for p in labels}):
            occ = Counter(z for pair in actual for z in choices(n, pair, classes, r))
            mean = F(sum(occ.values()), r)
            var = sum((occ[z]-mean)**2 for z in range(r))
            check(var <= max(envelope)*mass_bound, "Parseval", r, classes)
            stats["filtros"] += 1


def cycle(stats):
    n = 3800000
    roots = (283, 311, 347, 277)
    colors = (383, 241, 281, 229)
    leaves = (199, 193, 271, 211, 223, 397, 379, 353, 389, 337, 317, 257,
              419, 251, 239, 263, 367, 307, 293, 197, 233, 409, 349, 359)
    arcs = (2935283, 1372508, 1277430, 2098735)
    branches = ((2297118, 3407610, 1777530), (305778, 2597537, 2387612),
                (3589838, 1524841, 1559194), (3407283, 190205, 1558031))
    records = {}
    pairs = {}
    for i, r in enumerate(roots):
        records[arcs[i]] = (r, roots[(i+1) % 4], colors[i])
        group = leaves[6*i:6*i+6]
        pairs[r] = tuple(zip(group[::2], group[1::2]))
        for x, pair in zip(branches[i], pairs[r]):
            records[x] = (r, *pair)
    b = {p: x % p for x, triple in records.items() for p in triple}
    check(len(b) == len(set(b.values())) == 32 and all(map(prime, b)), "32 primos")
    check(len(records) == 16 and len({frozenset(pair) for edge in records.values()
                                     for pair in combinations(edge, 2)}) == 48, "linealidad")
    for x, edge in records.items():
        check(0 < x <= n and {p for p in b if x % p == b[p]} == set(edge), "registro", x)
        stats["sitios"] += 1
    check(sum(arcs[i]-arcs[i-1] for i in range(4)) == 0 and
          all((arcs[i]-arcs[i-1]) % r == 0 for i, r in enumerate(roots)), "cierre")
    exterior = {p: d for p, d in b.items() if p not in roots}
    private = {r: set.intersection(*(choices(n, pair, exterior, r) for pair in pairs[r]))
               for r in roots}
    check([len(private[r]) for r in roots] == [4, 5, 2, 2], "listas privadas")

    def options(i, known):
        r = roots[i]
        return private[r] & choices(n, (roots[(i+1) % 4], colors[i]), known, r)

    brute = set()
    for vec in product(*(private[r] for r in roots)):
        trial = exterior | dict(zip(roots, vec))
        if all(options(i, trial) == {vec[i]} for i in range(4)):
            brute.add(vec)
        stats["vectores"] += 1
    found = set()
    for start in private[roots[0]]:
        known = exterior | {roots[0]: start}
        for i in (3, 2, 1, 0):
            row = options(i, known)
            if len(row) != 1 or (i == 0 and row != {start}):
                break
            known[roots[i]] = next(iter(row))
        else:
            found.add(tuple(known[r] for r in roots))
    check(brute == found and tuple(b[r] for r in roots) in found, "recorrido del ciclo")
    check(len(found) <= min(map(len, private.values())), "número de vectores")
    stats["soluciones"] = len(found)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    stats = Counter()
    witnesses(args.self_test, stats)
    for test in (margins, heights, sampling, trees, seed_filter, cycle):
        test(stats)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in stats.items()))


if __name__ == "__main__":
    main()
