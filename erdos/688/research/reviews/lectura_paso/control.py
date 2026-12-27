#!/usr/bin/env python3
"""B-294. Contraste exacto por aristas, divisores y orígenes de grado uno."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import isqrt


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def prime(k):
    return k > 1 and all(k % i for i in range(2, isqrt(k) + 1))


def integer_test(mutate):
    n, lo, hi, b = 10**7, 377, 420, 3
    require(lo**125 > n**46 and hi**8 < n**3, "exponentes")
    ps = tuple(p for p in range(lo + 1, hi + 1) if prime(p))
    a = {379: 250, 383: 215, 389: 114, 397: 267, 401: 9, 409: 395, 419: 55}
    require(ps == tuple(a), "franja incompleta")
    common = tuple(r for r in range(n // (16*b*hi) + 1, n // (8*b*hi) + 1)
                   if prime(r))
    require(common[0] == 499 > hi, "consulta común")
    # Cada par genera toda una progresión. El representante cero es el último.
    sites = defaultdict(set)
    total = 0
    for p, q in combinations(ps, 2):
        c = a[p] + p * ((a[q] - a[p]) * pow(p, -1, q) % q)
        for x in range(c or p*q, n+1, p*q):
            sites[x].update((p, q))
            total += 2
    for x, labels in sites.items():
        require(labels == {p for p in ps if x % p == a[p]}, "sitio", x)
    degree = {x: len(labels)-1 for x, labels in sites.items()}
    w = sum(degree.values())
    require(total == sum(h*(h+1) for h in degree.values()), "normalización")
    require(w <= sum(map(len, sites.values())) <= 2*w, "exceso")
    x0, p0, q0, r0 = 4321987, 401, 383, 499
    y0, z0 = x0+2*p0*r0, x0+q0*r0
    require((degree[x0], degree[y0], degree[z0]) == (2, 3, 1)
            and sites[y0] & sites[z0] == {419} and 2*p0-q0 == 419,
            "testigo del compañero común")
    # Primero se forman las aristas de cada fila, sin elegir la consulta.
    # El mismo salto puede entrar en ensayos diferentes.
    queries = hits = 0
    mass = Fraction()
    branches = defaultdict(list)
    for p in ps:
        row = sorted(x for x in sites if p in sites[x])
        edges = defaultdict(list)
        for x, y in combinations(row, 2):
            edges[(y-x)//p].append((x, y))
        length = 5
        rs = [r for r in range(n//(p*length)+1, 2*n//(p*length)+1) if prime(r)]
        count = 0
        for r in rs:
            ends = {z for j in range(1, length+1)
                    for edge in edges.get(j*r, ()) for z in edge}
            sizes = Counter(x % r for x in row)
            require(ends == {x for x in row if sizes[x % r] >= 2},
                    "soporte de la ambigüedad", p, r)
            ambiguity = sum(degree[x] for x in ends)
            multiplicity = sum((sizes[x % r]-1)*degree[x] for x in row)
            h = ((n-(a[p] or p))//p+1)//r
            require(h >= length//2 and ambiguity <= multiplicity <= h*ambiguity,
                    "número de vecinos", p, r, h)
            count += ambiguity
        queries += len(rs)
        hits += count
        mass += Fraction(count, len(rs)*total)
        for r in common:
            for k in range(1, b+1):
                for x, y in edges.get(k*r, ()):
                    require(sites[x] & sites[y] == {p}, "etiquetas antiguas")
                    branches[p, r, k].append((x, y))
                    branches[p, r, -k].append((y, x))

    # Conservar solamente la dirección positiva puede perder más de la mitad.
    # Comparamos el recorte dirigido con cada arista sin orientación.
    raw = kept = ties = 0
    tall = Counter()
    for p, r, j, threshold in product(ps, common, range(1, b+1), (2, 1, 3)):
        def data(sign):
            return [(degree[x], degree[y]) for x, y in branches[p, r, sign*j]
                    if min(degree[x], degree[y]) >= threshold]

        pos, neg = data(1), data(-1)
        require(Counter(pos) == Counter((v, u) for u, v in neg), "involución")
        weight = sum(u*v for u, v in pos)
        equal = sum(u*v for u, v in pos if u == v)
        forward = sum(u*v for u, v in pos if u >= v)
        backward = sum(u*v for u, v in neg if u >= v)
        observed = forward if mutate and threshold == 2 else forward + backward
        require(observed == weight + equal, "recorte (19)", p, r, j, threshold,
                "masa obtenida", observed, "necesaria", weight + equal)
        if threshold == 2:
            tall[weight, forward, backward] += 1
        if threshold == 1:
            raw += 2*weight
            kept += observed
            ties += 2*equal
    require(tall[6, 0, 6] > 0 and 2*kept == raw+ties and kept < raw,
            "testigos de signo y empates")

    # Dos ramas distintas. Se cuentan todas las consultas, letras y orígenes
    # del ensayo común. Los compañeros compartidos deben dividir la diferencia.
    paired = repeated = doubles = 0
    by_site = defaultdict(list)
    for (p, r, k), pairs in branches.items():
        for x, y in pairs:
            by_site[x, r].append((p, k, y))
    for (x, r), jumps in by_site.items():
        require(len(jumps) == len({y for p, k, y in jumps}), "destinos repetidos")
        for (p, k, y), (q, ell, z) in combinations(jumps, 2):
            if p == q:
                doubles += 1
                continue
            common_labels = sites[y] & sites[z]
            require(len(common_labels) <= 1 and
                    all((k*p-ell*q) % t == 0 for t in common_labels),
                    "diagonal de compañeros", x, r, p, q)
            repeated += len(common_labels)
            paired += degree[y]*degree[z]
    require(0 < repeated < paired and doubles > 0, "ensayo sin contraste")
    row_result = (len(sites), total, w, queries, hits, mass, len(common), raw,
                  kept, ties, paired, repeated, doubles)
    return row_result, ordinary_test(sites, n, hi, b)


def ordinary_test(sites, n, hi, b):
    # Para r entero hay tres fuentes adicionales de parejas de compañeros.
    block = range(n//(16*b*hi)+1, n//(8*b*hi)+1)
    direct = separate = old = exceptional = shared_step = 0
    witnesses = set()
    for x, labels in sites.items():
        for p, q in permutations(labels, 2):
            for m, h in ((1, 1), (2, 1), (-1, 2)):
                c, d = m*p, h*q
                for r in block:
                    sy = sites.get(x+c*r)
                    if sy is None:
                        continue
                    sz = sites.get(x+d*r)
                    if sz is None:
                        continue
                    direct += (len(sy)-1)*(len(sz)-1)
                    for t, u in product(sy-{p}, sz-{q}):
                        if t == q or u == p:
                            require((t != q or r % q == 0) and (u != p or r % p == 0),
                                    "etiqueta de origen", r, p, q)
                            old += 1
                        elif t != u:
                            separate += 1
                        elif (c-d) % t == 0:
                            exceptional += 1
                        else:
                            require(r % t == 0 and t in labels, "paso compuesto", t, x, r)
                            key = (p, q, t, x)
                            witnesses.add(key)
                            shared_step += 1
    require(len(witnesses) == len({key[:3] for key in witnesses}),
            "dos raíces para la misma terna")
    require(direct == separate+old+exceptional+shared_step
            and min(separate, old, exceptional, shared_step) > 0,
            "descomposición entera", direct, separate, old, exceptional, shared_step)
    return direct, separate, old, exceptional, shared_step


def frequency_test():
    # Comparamos el conjunto de pares por frecuencia con el generado por los
    # dos divisores del anexo. En cada rectángulo se incluyen ambos ejes.
    p, q = 5, 7
    companions = (11, 13, 17, 19, 23)
    cases = Counter()
    residues = 0
    for a, (m, h) in product((1, 2, 6), ((1, 1), (-1, 2), (2, -3), (3, 1))):
        observed = defaultdict(set)
        for t, u in permutations(companions, 2):
            modulus = t*u

            def centered(n):
                return (n + modulus//2) % modulus - modulus//2

            for f, g in product(range(t), range(u)):
                h1 = centered(a*(m*f*u + h*g*t))
                h2 = centered(q*f*u + p*g*t)
                require(bool(h1) == bool(h2) == bool(f or g), "ejes", h1, h2)
                if h1 and max(abs(h1), abs(h2)) <= 45:
                    observed[h1, h2].add((t, u))
        for h1, h2 in product(range(-45, 46), repeat=2):
            if not h1 or not h2:
                continue
            x, y = a*m*h2-q*h1, a*h*h2-p*h1
            predicted = {(t, u) for t, u in permutations(companions, 2)
                         if x % t == y % u == 0}
            require(predicted == observed.get((h1, h2), set()), "divisores",
                    a, m, h, h1, h2, predicted, observed.get((h1, h2)))
            cases[not x, not y] += len(predicted)
        for t, h1 in product(companions, range(1, 11)):
            coefficient = (h*q-m*p)*h1
            hits = 0
            for u in range(1, t):
                value = coefficient * pow(u, -1, t) % t
                hits += 11*min(value, t-value) <= 2*t
            expect = t-1 if coefficient % t == 0 else 2*(2*t//11)
            require(hits == expect, "residuos (16)", t, coefficient)
            residues += hits
    require(cases[False, False] and cases[True, False] and cases[False, True]
            and not cases[True, True], "ramas nulas", cases)
    return cases[False, False], cases[True, False], cases[False, True], residues


def character_test():
    # Integrar la fase entera de (18) da la ecuación h*j=(h-m)*i+m*z.
    # El promedio de caracteres retiene además h | z-i.
    direct = Counter()
    transformed = Counter()
    lost_filter = 0
    values = range(-6, 12)
    for m, h in ((4, 6), (-2, 4), (5, -3), (2, 3), (-4, -2)):
        for i, r in product(values, range(-18, 19)):
            j, z = i+m*r, i+h*r
            if j in values and z in values:
                direct[m, h, r % 7] += (i+7)*(j+8)*(z+9)
        for i, j, z in product(values, repeat=3):
            if h*j != (h-m)*i+m*z:
                continue
            if (z-i) % h:
                lost_filter += 1
            else:
                transformed[m, h, ((z-i)//h) % 7] += (i+7)*(j+8)*(z+9)
    require(direct == transformed and lost_filter > 0, "caracteres de (18)")
    return sum(direct.values()), lost_filter


def affine_test():
    # Un origen cualquiera de una fila, incluso uno simple. La variable rho
    # mide la distancia al segundo requisito de H en esa fila.
    q, group, steps = 5, (1, 2, 4), (-2, -1, 1, 2)

    def form(v, w):
        return sum(v[i]*w[i+1] - v[i+1]*w[i] for i in (0, 2, 4)) % q

    def labels(u, v, w, y, z):
        result = {}
        for t in group:
            code = tuple((i+t*j+t*t*l) % q for i, j, l in zip(u, v, w))
            if (y+t*z-form(code, w)) % q == 0:
                result[t] = code
        return result

    checked = pairs = winners = simple = 0
    roots = Counter()
    for v1, w2, t, rho in product(range(q), range(q), group, range(q)):
        u = (4, 2, 1, 0, 1, 0)
        v = (v1, 3, 2, 4, 1, 2)
        w = (1, w2, 0, 3, 4, 1)
        y, z = (form(u, w)-t*rho) % q, (form(v, w)+rho) % q
        old = labels(u, v, w, y, z)
        require(set(old) == ({t} if rho else set(group)), "origen afín")
        code = old[t]
        joint = Counter()
        for digit, high in product(range(1, q), range(q)):
            good = []
            for k in steps:
                uu = ((u[0]-k*t) % q, (u[1]-k*t*t*digit) % q, *u[2:])
                vv = ((v1+k) % q, *v[1:])
                ww = (w[0], (w2+k*digit) % q, *w[2:])
                yy = (y+k*(code[0]*digit-t*(t+high))) % q
                zz = (z+k*(t+high)) % q
                current = labels(uu, vv, ww, yy, zz)
                effective = high == (digit*(v1+k)+w2-t-rho*pow(k, -1, q)) % q
                require(current.get(t) == code and (len(current) > 1) == effective,
                        "ecuación de llegada", v1, w2, t, rho, digit, high, k)
                checked += 1
                if effective:
                    good.append(k)
                    if rho:
                        simple += 1
                    else:
                        winners += 1
                        roots[v1, w2, digit, high, k] += 1
            for k, ell in combinations(good, 2):
                joint[k, ell] += 1
                pairs += 1
                require((digit*k*ell+rho) % q == 0, "cifra de la doble llegada")
        for pair in combinations(steps, 2):
            require(joint[pair] == int(rho != 0), "letras de la misma fila", rho, pair)
    require(max(roots.values()) == 1 and winners == q*q*len(group)*(q-1)*len(steps),
            "una etiqueta por letra")
    require(simple and pairs, "sin orígenes simples")
    return checked, winners, simple, pairs


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true",
                        help="Omitir la orientación negativa al recortar en T=2.")
    args = parser.parse_args()
    integer, ordinary = integer_test(args.self_test)
    print("CONTROL_OK franja", integer, "pasos enteros", ordinary, "divisores", frequency_test(),
          "caracteres", character_test(), "afín", affine_test())


if __name__ == "__main__":
    main()
