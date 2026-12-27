"""B-260. Contrastes enteros de proyecciones, selección de filas y niveles."""

import sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, gcd, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def corners(matrix, start):
    """Energía de los contrastes 2 por 2 en el rectángulo desde start."""
    energy = 0
    for a, b in combinations(matrix[start:], 2):
        diffs = [s - t for s, t in zip(a[start:], b[start:])]
        energy += sum((s - t) ** 2 for s, t in combinations(diffs, 2))
    return energy


def energies(weights, p, r):
    board = [[0] * r for _ in range(p)]
    for j, a in weights.items():
        check(gcd(j, p*r) == 1, "no unidad", j, p, r)
        board[j % p][j % r] += a
    primitive = corners(board, 1)
    additive = corners(board, 0)
    full = (p-1) * (r-1) * sum(v*v for row in board for v in row)
    return primitive, additive, full


def sieve(mutant):
    count = false_all = false_nonprincipal = 0
    for p, r in ((5, 7), (7, 11), (11, 13), (13, 17)):
        m, phi = p*r, (p-1)*(r-1)
        for k in range(3, min(7, p)):
            if k**5 > m**2:
                continue
            terms = range(1, k+1)
            fifth = Counter(prod(t) for t in product(terms, repeat=5))
            prim, add, full = energies(fifth, p, r)
            # Mutación de (6) al formar el décimo momento de (10).
            used = full if mutant else prim
            check(used <= add, "momento", p, r, k, used, ">", add, "primitivo", prim)
            check(m * prim <= phi * add, "proyección", p, r, k)
            false_all += full > add
            for extent in (m//2, 2*m, 5*m):
                a = Counter(j % m for j in range(1, extent, 4) if gcd(j, m) == 1)
                conv = Counter()
                for j, v in a.items():
                    for t in terms:
                        conv[j*t] += v
                left, _, total = energies(conv, p, r)
                l1, l2sq = sum(a.values()), sum(v*v for v in a.values())
                check(left**5 <= (phi*l2sq)**4 * l1**2 * prim,
                      "Hölder", p, r, k, extent)
                check(0 <= total-left <= (p+r-2)*k*l1**2,
                      "conductores", p, r, k, extent)
                count += 1
        row = {j: 1 for j in range(1, m, p) if j % r}
        prim, add, full = energies(row, p, r)
        check(prim == 0 and full-len(row)**2 > add, "fila", p, r)
        false_nonprincipal += 1
    check(false_all > 0, "ensayo sin contraste")
    return count, false_all, false_nonprincipal


def scales():
    # Cada coste es afín a cada lado de xi=eta. Incluimos el vértice degenerado.
    low = Q(9, 25)
    top = Q(7, 19)
    cases = 0
    for v in (low, Q(921, 2500), top):
        delta = (7-19*v)/5
        a = 1+delta/4
        for xi, eta in product({2*low, 2*v}, repeat=2):
            c = max(0, xi-eta)
            k, l = 1-xi, 1-eta
            check(5*k <= 2*eta and k < low and l < low, "unidades", xi, eta)
            second = eta+max(2*eta, a, 3*(eta-low), eta-low+a)
            check(second == 3*eta, "denominadores", xi, eta)
            first = eta + (6*l+4*c)/5 + k
            exponent = (first+second-1)/2-1-k
            check(exponent == (14*eta+5*xi+4*c-14)/10,
                  "normalización", xi, eta)
            check(exponent <= -delta-(2*v-eta) and l > delta,
                  "potencias", xi, eta)
            check(1-delta/2 > xi+delta/8, "radio", xi, eta)
            cases += 1
    # El ensayo del lector usa dos extremos superiores distintos.
    u, a, v = Q(36788, 100000), Q(36789, 100000), Q(369, 1000)
    check(u*sum(Q(1, factorial(j)) for j in range(10)) > 1, "borde inferior", u)
    costs = []
    for xi, eta in product((2*u, 2*v), (2*u, 2*a)):
        costs.append((14*eta+5*xi+4*max(0, xi-eta)-14)/10)
    check(max(costs) == -Q(1, 50000) and (19*v-7)/5 > 0, "dos topes", costs)
    return cases, str(max(costs))


def prefix_range(seq):
    # Máximo absoluto de las sumas sobre intervalos, con el vacío admitido.
    a = b = total = 0
    for t in seq:
        total += t
        a = min(a, total)
        b = max(b, total)
    return b-a


def selection():
    n, step = 10000, 23*29
    centers = {23: 150, 29: 150}
    for t, labels in ((0, (31, 37, 41, 43)), (5, (47, 53, 59)), (12, (61, 67, 71))):
        centers.update(dict.fromkeys(labels, 150+t*step))
    hits = defaultdict(set)
    for p, c in centers.items():
        for i in range((c-1) % p+1, n+1, p):
            hits[i].add(p)
    rows = defaultdict(list)
    for i in sorted(hits):
        for e in combinations(sorted(hits[i]), 2):
            rows[e].append(i)
    for e, xs in rows.items():
        check(xs == list(range(xs[0], n+1, prod(e))) and xs[0] <= prod(e),
              "fila recortada", e)
    chosen = {}
    alternatives = defaultdict(list)
    for x, labels in sorted(hits.items()):
        if len(labels) < 4:
            continue
        dirs = list(combinations(sorted(labels), 2))
        chosen[x] = min(dirs, key=lambda e: (gcd(prod(e), step) != 1, prod(e)))
        for b in dirs:
            alternatives[x, b] = [e for e in dirs if gcd(prod(e), prod(b)) == 1]
    check(len(chosen) >= 3, "raíces insuficientes")
    k, ell = -2, 1
    # El segundo término de cada bloque completo de dos en la primera fila.
    triples = [(x, chosen[x], b) for x, b in alternatives if chosen[x] in alternatives[x, b]]
    mark = sorted({k*y+z+ell*x for x, e, b in triples for y in rows[e][1::2]
                   for z in rows[b] if x != y and x != z})
    repeated = max(Counter(b for x, e, b in triples).values())
    check(repeated >= 3 and len(mark) > 0, "reutilización", repeated)
    envelope = {}
    selected = defaultdict(list)
    changes = tests = 0
    for (x, b), dirs in alternatives.items():
        m, nb = prod(b), len(rows[b])
        scores = []
        for e in dirs:
            total = 0
            for y in rows[e]:
                if y == x:
                    continue
                h = k*y+ell*x
                c = (h+x) % m
                if (b, c) not in envelope:
                    envelope[b, c] = prefix_range(m*(j % m == c)-1 for j in mark)
                err = prefix_range(n*((j-h) in rows[b])-nb for j in mark if 1 <= j-h <= n)
                check(m*err <= n*(envelope[b, c]+abs(m*nb-n)),
                      "cambio de divisor", x, b, y)
                total += err
                tests += 1
            scores.append((Q(total, n*nb*(len(rows[e])-1)), e))
        best, e = max(scores)
        changes += best > scores[0][0]
        selected[b].append((x, e))
    # La elección adversa se hace después de construir la marca.
    for b, links in selected.items():
        m = prod(b)
        check(len(links) <= len(rows[b]) and len({e for x, e in links}) == len(links),
              "capacidad o raíz repetida", b)
        before, after = Counter(), Counter()
        for x, e in links:
            for y in rows[e]:
                if x != y:
                    before[(y-x) % m] += 1
                    after[(k*y+ell*x+rows[b][-1]) % m] += 1
        check(sorted(before.values()) == sorted(after.values()), "fases", b)
    check(changes > 0, "máximo constante")
    return len(mark), len(triples), repeated, len(alternatives), tests, changes


def levels():
    # Prueba aislada de (14) a (16). Calculamos el menor error de (14).
    n = 48
    cases = active = imperfect = 0
    for a, b, k in product((2, 3), (2, 3, 5), (-3, -1, 1, 2)):
        width = abs(k)
        left = list(range(1, n+1, a))
        right = list(range(1, n+1, b))
        nb = len(right)
        for choose in (0, 1):
            yset = left[choose:len(left)//2*2:2]
            uset = {z for z in right if z != 1 and z % 7 != 0}
            sums = {k*y+z-1 for y in yset for z in uset}
            err = max(n*sum(i <= z <= j for z in uset)
                      - nb*sum(k*y+z-1 in sums for z in range(i, j+1))
                      for y in yset for i in range(1, n+1) for j in range(i, n+1))
            err = max(0, err)
            imperfect += err > 0
            radius, length = 2*a, 39
            rho = err+nb*width*(radius+1)
            thick = {i for y in yset for i in range(y-radius, y+radius+1)}
            blocks = {k*y+i for y in thick for i in range(width)}
            check(len(blocks) == width*len(thick) >= width*radius*len(yset),
                  "dilatación", a, k, choose)
            f = {i: n*sum(i <= z < i+length for z in uset)-rho
                 for i in range(2-length, n+1)}
            levels = sorted({v for v in f.values() if v > 0})
            g = Counter(w-i for w in sums for i in range(length))
            prev = bound = 0
            for value in levels:
                band = {i for i in f if f[i] >= value}
                translated = {i+t-1 for i in band for t in blocks}
                target = {i for i, count in g.items() if nb*count >= value}
                check(translated <= target and len(translated) >= len(blocks)+len(band)-1,
                      "nivel", a, b, k, value)
                bound += (value-prev)*(len(blocks)+len(band)-1)
                prev = value
            check(bound <= nb*length*len(sums), "integral", a, b, k)
            cases += 1
            active += bound > 0
    check(active > 0 and imperfect > 0, "cobertura de niveles")
    return cases, active, imperfect


def main(args):
    if args not in ([], ["--self-test"]):
        raise SystemExit("Uso: control.py [--self-test]")
    print("CONTROL_OK criba", sieve(bool(args)), "escalas", scales(),
          "elección", selection(), "niveles", levels())


if __name__ == "__main__":
    main(sys.argv[1:])
