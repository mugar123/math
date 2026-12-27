"""B-55. Controles exactos de muestreo, ciclos y separación abstracta."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def check(ok, label, data):
    if not ok:
        print(f"VIOLATION: {label} {data}")
        raise SystemExit(10)


def paths(edges, edge):
    # Caminos simples de longitud 3 o 5, codificados por vértices interiores.
    p, r = edge
    for a, b in edges:
        if a == p or b == r or (p, b) not in edges:
            continue
        if (a, r) in edges:
            yield {(0, a), (1, b)}
        for c, d in edges:
            if c in (p, a) or d in (r, b):
                continue
            if (a, d) in edges and (c, r) in edges:
                yield {(0, a), (1, b), (0, c), (1, d)}


def rich(edges, edge, threshold):
    options = list(paths(edges, edge))
    return any(sum(map(len, group)) == len(set().union(*group))
               for group in combinations(options, threshold))


def check_square(threshold):
    n, q = 350, 17
    residues = {5: 17, 7: 204, 11: 17, 13: 102}
    hits = {(p, r): [x for x in range(q, n+1, q)
                     if (x-residues[p]) % p == (x-residues[r]) % r == 0]
            for p, r in product((5, 7), (11, 13))}
    check(all(len(xs) == 1 for xs in hits.values()) and
          len({xs[0] for xs in hits.values()}) == 4, 'contactos', hits)
    for edge in hits:
        check(rich(hits, edge, threshold), 'caminos_disjuntos',
              (threshold, edge, hits))


def graph_tests():
    universe = list(product(range(3), repeat=2))
    count = 0
    for mask in range(512):
        original = {e for i, e in enumerate(universe) if mask >> i & 1}
        for threshold in (1, 2):
            graph = original.copy()
            deleted = {}
            while True:
                bad = next((e for e in sorted(graph) if not rich(graph, e, threshold)), None)
                if bad is None:
                    break
                cut = set()
                for path in paths(graph, bad):
                    if not cut & path:
                        cut.update(path)
                check(len(cut) <= 4*(threshold-1), 'corte', (mask, bad, cut))
                deleted[bad] = cut
                graph.remove(bad)
            # Todos los subconjuntos, sin redondear la probabilidad de selección.
            for bits in range(64):
                kept = {e for e, cut in deleted.items()
                        if bits >> e[0] & 1 and bits >> (3+e[1]) & 1
                        and not any(bits >> (3*i+j) & 1 for i, j in cut)}
                # En un grafo bipartito de seis vértices basta detectar bosque.
                groups = [{i} for i in range(6)]
                for p, r in kept:
                    a = next(g for g in groups if p in g)
                    b = next(g for g in groups if r+3 in g)
                    check(a is not b, 'ciclo_corto', (mask, bits, kept))
                    groups.remove(b)
                    a.update(b)
                count += 1
    return count


def sample_tests():
    A, B, T = (5, 7, 11), (13, 17, 19), (23, 29)
    primes = A+B+T
    count = 0
    for n, mode in product((211, 349, 380), range(6)):
        residues = {p: (1 if mode == 0 else (i*i*mode + 3*i + mode) % p)
                    for i, p in enumerate(primes)}
        hits = [{p for p in primes if (x-residues[p]) % p == 0}
                for x in range(1, n+1)]
        W = sum(max(0, len(h)-1) for h in hits)
        deg = lambda h, U: len(h.intersection(U))
        for U, V in ((A, B), (B, A)):
            v, t = [sum(F(1, p) for p in S) for S in (V, T)]
            lam = v/t
            gerr = sum((max(0, deg(h, V)-1)-lam*max(0, deg(h, T)-1))**2
                       for h in hits)
            check(gerr <= (1+lam)**2*len(primes)**2 + 2*lam*W,
                  'alineacion', (n, mode, U))
            err = sum(deg(h, U)*abs(deg(h, V)-lam*deg(h, T)) for h in hits)
            second = sum(deg(h, U)**2 for h in hits)
            check(max(0, err-(1+lam)*W)**2 <= second*gerr,
                  'primer_momento', (mode, U))
            deficit = sum(deg(h, U)*deg(h, V) for h in hits if not h.intersection(T))
            marginal = F(0)
            for p, q in product(U, T):
                probs = []
                for r in V:
                    xs = [h for h in hits if {p, q, r} <= h]
                    check(len(xs) <= 1, 'unicidad', (p, q, r))
                    probs.append(F(1, deg(xs[0], T)) if xs else F(0))
                mu = sum(probs)
                marginal += abs(mu-lam*n/F(p*q))
                for m in range(1, 4):
                    pi = F(m, len(V))
                    first = sq = F(0)
                    for ix in combinations(range(len(V)), m):
                        for flags in product((0, 1), repeat=m):
                            mass = F(1, comb(len(V), m))
                            for i, bit in zip(ix, flags):
                                mass *= probs[i] if bit else 1-probs[i]
                            val = sum(flags)/pi
                            first += mass*val
                            sq += mass*(val-mu)**2
                    check(first == mu and sq <= mu/pi, 'varianza', (p, q, m))
                    count += 1
            check(deficit <= err and marginal <= err+lam*len(U)*len(T),
                  'marginal', (mode, n, U))
        for m in range(1, 4):
            pi = F(m, 3)
            loss = 0
            for I, J in product(combinations(A, m), combinations(B, m)):
                for h in hits:
                    d = deg(h, I)*deg(h, J)
                    if d > 1:
                        loss += d
            loss = F(loss, comb(3, m)**2)/pi**2
            triple = sum(deg(h, A)*deg(h, B)*(deg(h, A)+deg(h, B)-2) for h in hits)
            check(loss <= pi*triple and triple <= len(primes)**3,
                  'solapamiento', (n, mode, m))
    return count


def abstract_test():
    # Nueve filas de longitudes distintas. Cada consulta enriquecida usa clase 0.
    m, ell = 3, 11
    X = [(p, r, k) for p, r in product(range(m), repeat=2)
         for k in range(7+(p+r) % 4)]
    for h in range(1, 8):
        rows = [{x for x in X if (a*x[0]+b) % ell == x[2]}
                for a, b in product(range(h), range(ell))]
        check(all(sum(x in row for row in rows) == h for x in X),
              'cobertura_abstracta', h)
        check(all(len(row) == len({x[:2] for x in row}) for row in rows),
              'simple', h)
        check(max(len(u & v) for u, v in combinations(rows, 2)) <= m,
              'pares', h)
    for q in (13, 17, 23, 79):
        for b in range(q):
            row = X[b::q]
            check(len(row) <= (len(X)+q-1)//q and len({x[:2] for x in row}) == len(row),
                  'consulta_uniforme', (q, b))


def cap_tests():
    # Todas las restricciones del cuadrado a Z, con pérdida o uso de cada contacto.
    xs = (17, 102, 204, 323)
    weights = (2, 4, 3, 6)
    count = 0
    for union in range(16):
        for chosen in range(16):
            for cap in (F(1, 2), F(7), F(18)):
                used = sum(c for i, c in enumerate(weights) if chosen >> i & 1)
                mass = sum(c for i, c in enumerate(weights) if union >> i & 1)
                mx = max(sum(c for i, (x, c) in enumerate(zip(xs, weights))
                             if union >> i & 1 and x % 17 == b) for b in range(17))
                # Desviaciones por las dos etiquetas de la izquierda.
                deviation = sum(abs(sum(weights[i] for i in pair if chosen >> i & 1)-cap/2)
                                for pair in ((0, 1), (2, 3)))
                check(mass-min(mx, cap) <= sum(weights)-used+deviation,
                      'truncacion', (union, chosen, cap))
                count += 1
    # 3 pendientes, 11 ordenadas. Los primos son solo índices de particiones.
    X = [(p, r, k) for p, r in product(range(3), repeat=2)
         for k in range(7+(p+r) % 4)]
    exceptional = [i for i in range(10000, 11000)
                   if all(i % j for j in range(2, 106))][:33]
    regular = [101, 103, 107, 109, 113, 127, 131, 137]
    t = sum(F(1, q) for q in regular+exceptional)
    total = F(0)
    for (a, d), q in zip(product(range(3), range(11)), exceptional):
        labels = [0 if (a*p+d) % 11 == k else k+1 for p, r, k in X]
        total += min(max(labels.count(k) for k in set(labels)), len(X)/(q*t))
    for q in regular:
        total += min((len(X)+q-1)//q, len(X)/(q*t))
    check(len(exceptional) == 33 and 2*total < len(X), 'deficit', (total, len(X)))
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    check_square(2 if args.self_test else 1)
    g = graph_tests()
    s = sample_tests()
    abstract_test()
    cap_count = cap_tests()
    u, v, m, c, l = map(lambda i: F(i, 1000), (369, 370, 180, 3, 9))
    margins = [1-3*v-m+u, (1-3*v+m)/2, 1-2*(v-m)-v-4*m/3-c-2*l/3]
    check(min(margins) > 0, 'exponentes', margins)
    print('CONTROL_OK grafos_con_mascara=', g, 'varianzas=', s, 'truncaciones=', cap_count,
          'margenes=', [str(x) for x in margins], [float(x) for x in margins])


if __name__ == '__main__':
    main()
