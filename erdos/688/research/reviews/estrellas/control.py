"""B-184. Cuentas exactas y test adverso con los mismos 28 residuos exteriores."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, isqrt, prod


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def powers(stats):
    # Exponentes positivos de los denominadores en alpha, t y beta.
    u, v, a, t = F(38, 100), F(3801, 10000), F(1, 300), F(249, 1000)
    beta, k = a+t, 1-2*u
    target, m, d = 1-3*beta, v-beta, 1-2*beta-v
    check((beta, k, target, m, d) == (F(757, 3000), F(6, 25), F("0.243"),
                                      F(3833, 30000), F(3457, 30000)), "exponentes")
    check(3*u > 1 and 2*v < F(".995") < F(".999") < 1 and v < F(".4"), "traslado")
    check(1-3*a > max(F(".5")+v-3*a/2, 1-u-2*a, F(".5")+v-2*a), "dos cribas")
    check(0 < (v-u)/u < F(".3") and 2*a < u and beta < u, "masa")
    check(2*v+F(".001") < 1 and max(F(".248"), F(".2"), k, v-u+F(".001"),
                                    (v+F(".001"))/2, k+v-u) < t, "borrados")
    for w in (u, v):
        loss = 2*v-w+a
        # (12), (13), (18)
        check(loss+2*k-1 < F("-.136") and loss+k+w-1 < F(".004"), "dos factores")
        check(loss+3*w/2-1 < F("-.045"), "suma corta de caracteres")
        check(loss+w-1 < F("-.236"), "máximo por producto")
        check(k-2*F(".236")/3+(3*(v-k)-u)/3 < F(".1") and 2*k-w <= F(".1"),
              "sexto momento")
        stats["extremos"] += 1
    check(30000*F(".0005")-3*v > 5 and 10000*F(".001")-2*v > 8, "uniones")
    check(d/2-F(".0005") > F(".045") and d-F(".001") > F(".113"), "dos escalas")
    check(F(".101")+2*F(".0005") == F(".102") < 2*F(".054") < F(".113"), "poda")
    check(3*F(".12") < u and F(".12")-F(".004") > F(".113"), "alturas")
    check(F(".006") < F(".015") < F(".045")/2 and 3*(2*F(".015")) < u, "niveles")
    check(F(".102")-F(".054") < F(".05") and 2*(F(".999")-2*v)-v > F(".09"),
          "dos y tres")
    gamma = F(0)
    for i in range(1, 5):
        old = gamma
        gamma = F(1, 2)+old/8
        check(gamma == F(4, 7)*(1-F(1, 8**i)), "recurrencia")
        for mask in range(256):
            c = sum(bool((mask >> j) & 3) for j in (0, 2, 4, 6))
            marked = int(any((mask >> j) & 3 == 3 for j in (0, 2, 4, 6)))
            check(c >= gamma*mask.bit_count()-old*marked, "desigualdad telescópica", i, mask)
            stats["marcas"] += 1
    check(d*gamma-F(".0658") == F(323, 10240000) and m-F(".0658") < F(".062"),
          "margen del árbol")
    for eta, b, top in ((F(".04"), F(".088"), F(".347")),
                        (F(".01"), F(".118"), F(".287"))):
        check(m-eta < b < target/2 and d > 2*eta, "tamaño y aciertos")
        check(2*v-k-a-2*(t+eta) < 0 and v-k-t-eta < 0, "grafo de frecuencias")
        check(k+F(".001")+2*b-2*(d-2*eta) < top < u-a, "listas")
    check(4*(target-m) > F(".46") > 3*m, "traza")
    g = F(".126")
    check(max(g+F(".248"), 2*g+F(".001")+v-u, F(".34"), g+beta) < u, "exclusiones")
    check(max(g+a, v-F(".20")) < 1-2*v and max(v-t, 2*a) < F(".14"), "intervalos")


def shifts(stats):
    # Un solo traslado. Probabilidades racionales en [0,H), sin ley producto.
    labels = (11, 13, 17, 19, 23, 29)
    H, alpha = 1153, F(2, 5)
    widths = {p: int(alpha*p) for p in labels}
    coords = [{p: (h+7*i*i-13*i+1) % p for i, p in enumerate(labels)} for h in range(H)]
    offers = [{p for p in labels if z[p] < widths[p]} for z in coords]
    # La supresión exterior incluye al final a los competidores internos.
    for p in labels:
        g = [min(4, sum(q < p and abs(z[p]-z[q]) < 4 for q in offered))
             if p in offered else 0 for z, offered in zip(coords, offers)]
        for q in labels:
            if q == p:
                continue
            count = sum(p in o and q in o for o in offers)
            check(abs(count*p*q-H*widths[p]*widths[q]) <= widths[p]*widths[q]*p*q,
                  "resto chino")
            for f in (g, [x*int(q in o) for x, o in zip(g, offers)]):
                errors = [sum(x*(int(r in o)*r-widths[r]) for x, o in zip(f, offers))
                          for r in labels]
                val = sum(F(x*x, r*r) for x, r in zip(errors, labels))
                check(val <= (H+3*max(labels)**2)*alpha*sum(x*x for x in f), "criba")
                stats["cribas"] += 1


def moments(stats):
    # Ejemplo de tabla previa a la poda. Cada marca tiene probabilidad w/3.
    r, n = 89, 62500
    labels = (41, 43, 47, 53, 59)
    edge = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (0, 4)]
    marks = [1, 2, 3, 2, 3, 1]
    limbs = [2**i+2**j for i, j in edge]
    rows = []
    for i, j in edge:
        m = labels[i]*labels[j]
        rows.append({k*m % r for k in range(-(n//m), n//m+1) if k})
    pairs = list(permutations(range(len(edge)), 2))
    overlap = {(i, j): len(rows[i] & rows[j]) for i, j in pairs}
    disjoint = [(i, j) for i, j in pairs if not limbs[i] & limbs[j]]
    py, pz, pall = 0, 0, 0
    for keep in range(2**len(labels)):
        for mask in range(2**len(edge)):
            prob = 2**(len(labels)-keep.bit_count())
            prob *= prod(w if mask >> i & 1 else 3-w for i, w in enumerate(marks))
            active = [i for i, e in enumerate(limbs) if keep & e == e and mask >> i & 1]
            py += prob*len(active)**2
            for i, j in permutations(active, 2):
                pall += prob*overlap[i, j]
                if not limbs[i] & limbs[j]:
                    pz += prob*overlap[i, j]
            stats["muestras"] += 1
    total = 3**(len(labels)+len(edge))
    w = [F(x, 3) for x in marks]

    def term(i, j):
        return w[i]*w[j]/3**((limbs[i] | limbs[j]).bit_count())

    check(F(py, total) == sum(w)/9+sum(term(i, j) for i, j in pairs), "segundo momento")
    check(F(pz, total) == sum(w[i]*w[j]*overlap[i, j]/81 for i, j in disjoint), "disjuntas")
    check(F(pall, total) == sum(term(i, j)*overlap[i, j] for i, j in pairs) >
          sum(w[i]*w[j]*overlap[i, j]/81 for i, j in pairs), "fallo si se incluyen vecinas")
    deg = Counter(z for row in rows for z in row)
    for k in (2, 3, 4):
        check(sum(comb(x, k) for x in deg.values()) ==
              sum(len(set.intersection(*c)) for c in combinations(rows, k)), "factoriales")
    for cut in range(1, len(rows)+1):
        chosen = {z for z in deg if deg[z] >= cut}
        check((cut*len(chosen))**2 <= len(rows)*sum(len(row & chosen)**2 for row in rows),
              "Cauchy de niveles")


def heights(stats):
    for r in (7, 11, 17, 23, 31):
        half = r//2
        f = {x: (x*x+x+1) % 7 for x in range(1, r)}
        mass, cap = sum(f.values()), max(f.values())
        for s in range(1, r):
            lattice = [(i, (s*i+half) % r-half) for i in range(-half, half+1) if i]
            a, b = min(lattice, key=lambda x: max(abs(x[0]), abs(x[1])))
            nu = max(abs(a), abs(b))
            for h in range(1, half+1):
                dets = Counter((a*j-b*i) for i, j in lattice if max(abs(i), abs(j)) <= h)
                check(all(z % r == 0 for z in dets) and len(dets) <= 1+2*(2*h*nu//r),
                      "determinantes")
                check(max(dets.values(), default=0) <= 1+2*h//nu, "fibra de determinante")
                if 2*h*nu < r:
                    check(sum(dets.values()) == 2*(h//nu), "recta")
                stats["alturas"] += 1
        for h in range(1, half+1):
            box = [a for a in range(-h, h+1) if a]
            factors = Counter(prod(v) % r for v in product(box, repeat=3))
            weights = Counter()
            for a in box:
                for x in f:
                    weights[a*x % r] += f[x]
            check(sum(z*z for z in weights.values())**3 <=
                  mass**4*cap**2*sum(z*z for z in factors.values()), "energía")
            stats["energías"] += 1


def crt(labels, b):
    x, m = 0, 1
    for p in labels:
        x += ((b[p]-x)*pow(m, -1, p) % p)*m
        m *= p
    return x or m


def menus(stats):
    # Todas las clases de cuatro primos. El mayorante se calcula una sola vez.
    S, n, r = (5, 7, 11, 13), 351, 17
    pairs = list(combinations(S, 2))
    K = 1+n//min(map(prod, pairs))
    spectrum = []
    for a in range(1, r):
        h = [min(a*p*q % r, -a*p*q % r) for p, q in pairs]
        counts = [sum(x*K <= r*(2**j) for x in h) for j in range(K.bit_length()+1)]
        majorant = K*sum(F(v, 2**j) for j, v in enumerate(counts))
        check(sum(min(K, F(r, 2*x)) for x in h) <= majorant, "suma diádica")
        spectrum.append(majorant)
    limit = max(spectrum)*len(pairs)*r*sum(F(1, x) for x in range(1, r//2+1))
    for values in product(*(range(p) for p in S)):
        b = dict(zip(S, values))
        w = Counter(y % r for pair in pairs for y in range(crt(pair, b), n+1, prod(pair)))
        energy = r*sum(x*x for x in w.values())-sum(w.values())**2
        check(0 <= energy <= limit, "varianza de la lista")
        stats["perfiles"] += 1


def cycles(stats):
    # Sistema lineal abstracto, ternas de xor cero sobre 15 etiquetas.
    labels = range(1, 16)
    walks = Counter()
    for a, b, c, d in product(labels, repeat=4):
        arcs = (a ^ b, b ^ c, c ^ d, d ^ a)
        if 0 in arcs:
            continue
        if len({a, b, c, d}) < 4:
            walks["vertice"] += 1
        elif len(set(arcs)) < 4:
            walks["color"] += 1
        elif set(arcs) & {a, b, c, d}:
            walks["cruce"] += 1
        else:
            walks["valido"] += 1
    m = len(labels)
    check(sum(walks.values()) == (m-1)**4+(m-1), "traza")
    check(0 < walks["vertice"] <= 2*m**3 and 0 < walks["color"] <= 2*m**3 and
          0 < walks["cruce"] <= 8*m**3 and walks["valido"] % 8 == 0, "colisiones")
    stats["ciclos"] += walks["valido"]//8


def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def intersection(n, r, x1, m1, x2, m2):
    # x1 + k*m1 = x2 + l*m2 mod r. Se reduce una base de la retícula homogénea.
    inv = pow(m2, -1, r)
    s, shift = m1*inv % r, (x1-x2)*inv % r
    u, v = (1, s), (0, r)
    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        d = dot(u, u)
        q = (2*dot(u, v)+d)//(2*d)
        if q == 0:
            break
        v = (v[0]-q*u[0], v[1]-q*u[1])
    if det(u, v) < 0:
        u = (-u[0], -u[1])
    check(det(u, v) == r and all((a*s-b) % r == 0 for a, b in (u, v)), "base")
    bounds = [(1+(-x1)//m1, (n-x1)//m1),
              (1+(-x2)//m2-shift, (n-x2)//m2-shift)]
    corners = [det(u, w) for w in product(*bounds)]
    points = set()
    for b in range(-(-min(corners)//r), max(corners)//r+1):
        intervals = []
        for i in range(2):
            lo, hi = bounds[i]
            lo -= b*v[i]
            hi -= b*v[i]
            d = u[i]
            check(d != 0, "coordenada de la base")
            if d < 0:
                lo, hi, d = -hi, -lo, -d
            intervals.append((-(-lo//d), hi//d))
        left = max(z[0] for z in intervals)
        right = min(z[1] for z in intervals)
        for a in range(left, right+1):
            k, l = (a*u[i]+b*v[i] for i in range(2))
            y = x1 + k*m1
            z = x2 + (l+shift)*m2
            check(1 <= y <= n and 1 <= z <= n and y % r == z % r, "testigos")
            points.add(y % r)
    return points


def small(stats):
    for r in (7, 11, 17, 23):
        for m1, m2 in combinations((3, 5, 8, 13, 19), 2):
            for x1, x2 in product(range(1, m1+1), range(1, m2+1)):
                n = r*min(m1, m2)-1
                left = {x % r for x in range(x1, n+1, m1)}
                right = {x % r for x in range(x2, n+1, m2)}
                check(intersection(n, r, x1, m1, x2, m2) == left & right, "retícula afín")
                stats["retículas"] += 1


# Los únicos datos del ciclo son las etiquetas y las 28 clases exteriores.
N = 10**32
ROOTS = (1445500000027, 1445820000007, 1446140000003, 1446460000003)
COLORS = ((1446780000019, 914884322323), (1447100000033, 655992380661),
          (1447420000049, 687861928105), (1447740000029, 240816874018))
# Tres filas consecutivas por centro. Cada fila contiene p, z_p, q, z_q.
SIDE = (
    (1448060000039, 176774433891, 1448383638797, 869476977571),
    (1448700000017, 807783321955, 1449020067587, 996538013415),
    (1449340000039, 961191213603, 1449661765351, 430746437069),
    (1449980000069, 256364280514, 1450303029631, 277345017544),
    (1450620000013, 981496583513, 1450945496461, 688149675110),
    (1451260000019, 337102278362, 1451580628063, 523701754993),
    (1451900000009, 778117314956, 1452220667269, 1075412044974),
    (1452540000029, 790323188845, 1452865473523, 1077876651767),
    (1453180000001, 334991259418, 1453503203959, 304024238618),
    (1453820000023, 510525346398, 1454140713199, 144407157482),
    (1454460000017, 57029704257, 1454782843303, 236256706994),
    (1455100000019, 958534482606, 1455426141629, 526255772531),
)


def prime(p):
    return p > 2 and p % 2 == 1 and all(p % j for j in range(3, isqrt(p)+1, 2))


def admitted(b):
    return all(0 <= z and (z+1)**300*N <= p**300 for p, z in b.items()) and min(
        abs(x-y) for x, y in combinations(b.values(), 2))**1000 >= N**249


def data(stats):
    colors = [p for p, _ in COLORS]
    exterior = dict(COLORS)
    arcs = [(r, ROOTS[(i+1) % 4], colors[i]) for i, r in enumerate(ROOTS)]
    branches = {r: [] for r in ROOTS}
    for i, (p, z, q, w) in enumerate(SIDE):
        exterior.update({p: z, q: w})
        branches[ROOTS[i//3]].append((p, q))
    labels = sorted(set(exterior) | set(ROOTS))
    triples = arcs+[(r, p, q) for r in ROOTS for p, q in branches[r]]
    check(len(labels) == 32 and len(exterior) == 28 and all(map(prime, labels)), "primos")
    u = labels[0]
    check(u**100 > N**38 and labels[-1]**10000 <= N**3801, "banda")
    check(320**3000*N**757 <= (3*u)**3000 and u**3 > N, "masa y unicidad triple")
    check(min(q-p for p, q in combinations(labels, 2))**1000 >= N**248, "primos próximos")
    check(32**1000 <= N**126 and 496**30000 <= N**3457, "tamaño y (3)")
    check(N < 2**2000 and all((p+q) % r and (p-q) % r and (p*q) % r not in (1, r-1)
                              for p, q, r in permutations(labels, 3)), "exclusiones (1)")
    check(len({frozenset(pair) for tri in triples for pair in combinations(tri, 2)}) == 48,
          "repetición de pareja")
    check(30500**100 > N**14 and 2600000**5 > N, "redondeo en (24)")
    for r, p, q in triples:
        check(min(min(a*r*p % q, -a*r*p % q) for a in range(1, 30500)) >= 2600000,
              "separación (24)", r, p, q)
        stats["privados"] += 1
    return exterior, arcs, branches, triples


def pairsets(r, left, right, b):
    return intersection(N, r, crt(left, b), prod(left), crt(right, b), prod(right))


def witness(fake, stats):
    exterior, arcs, branches, triples = data(stats)
    lists = {}
    for r in ROOTS:
        left, right, last = branches[r]
        first = pairsets(r, left, right, exterior)
        lists[r] = {z for z in first if crt((r, *last), exterior | {r: z}) <= N}
    check([len(lists[r]) for r in ROOTS] == [11, 5, 8, 7] and 11**20 <= N, "listas privadas")
    # Para cada residuo del siguiente centro, se exige intersección unitaria.
    transitions = {}
    for r, p, q in arcs:
        for w in lists[p]:
            matches = {z for z in lists[r] if crt((r, p, q), exterior | {r: z, p: w}) <= N}
            if len(matches) == 1:
                transitions[r, w] = next(iter(matches))
    brute = set()
    for vector in product(*(lists[r] for r in ROOTS)):
        if all(transitions.get((r, vector[(i+1) % 4])) == vector[i]
               for i, r in enumerate(ROOTS)):
            brute.add(vector)
        stats["vectores"] += 1
    for start in range(4):
        found = set()
        for z in lists[ROOTS[start]]:
            v = {ROOTS[start]: z}
            for offset in range(1, 5):
                r, p, _ = arcs[(start-offset) % 4]
                if (r, v[p]) not in transitions:
                    break
                v[r] = transitions[r, v[p]]
            else:
                if v[ROOTS[start]] == z:
                    found.add(tuple(v[r] for r in ROOTS))
        check(found == brute and len(found) <= len(lists[ROOTS[start]]), "recorrido")
    check(len(brute) == 4, "soluciones del test")
    stats["soluciones"] = len(brute)
    middle = set()
    for vector in sorted(brute):
        b = exterior | dict(zip(ROOTS, vector))
        sites = {tri: crt(tri, b) for tri in triples}
        check(len(set(sites.values())) == 16, "testigos distintos")
        for tri, x in sites.items():
            check(1 <= x <= N and {p for p in b if x % p == b[p]} == set(tri),
                  "tres aciertos", x)
        differences = [sites[tri]-sites[arcs[i-1]] for i, tri in enumerate(arcs)]
        check(sum(differences) == 0 and all(h and h % p == 0 for p, h in zip(ROOTS, differences)),
              "cierre")
        if not admitted(b):
            check(any((z+1)**300*N > p**300 for p, z in b.items()), "clase fuera de lista")
            continue
        stats["ofrecidas"] += 1
        if not all(N <= 4*x <= 2*N for x in sites.values()):
            continue
        middle.add(vector)
        for r in ROOTS:
            edges = [tuple(p for p in tri if p != r) for tri in triples if r in tri]
            check(len(edges) == 5 and len(set().union(*edges)) == 10, "estrella")
            common = {(a, c): pairsets(r, a, c, b) for a, c in combinations(edges, 2)}
            check(min(map(len, common.values()))**100 >= N**9, "dos parejas")
            for a, c, d, e in combinations(edges, 4):
                check(common[a, c] & common[d, e] == {b[r]}, "cuaterna")
                stats["cuaternas"] += 1
    check(stats["ofrecidas"] == 3 and len(middle) == 2, "filtro de listas e intervalo")
    stats["interiores"] = len(middle)
    if fake:
        check(len(middle) == 1, "unicidad global con 28 clases exteriores", sorted(middle))


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    stats = Counter()
    for test in (powers, shifts, moments, heights, menus, cycles, small):
        test(stats)
    witness(args.self_test, stats)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in stats.items()))


if __name__ == "__main__":
    main()
