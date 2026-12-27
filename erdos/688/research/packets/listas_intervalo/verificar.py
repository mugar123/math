"""B-176. Controles finitos independientes de los límites asintóticos."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod

N = 2221
P = (19, 23, 29, 31, 37, 41, 43)


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def B(d):
    return comb(max(0, d-1), 2)


def boundaries(count):
    u, v, a = F(37, 100), F(99, 200), F(1, 300)
    w, h = F(395, 1000), F(995, 1000)
    tail, thin = F(246, 1000), F(249, 1000)
    beta = a + thin
    check(3*u > 1 and 2*v < h < 1, "banda")
    check(2*v/3+F(1, 2)-u < v and F(1, 2)+(v-u)/2-u/3 < v, "factor K")
    check(1-3*a-(F(1, 2)+v-5*a/3) == F(1, 1800), "margen caracteres")
    check(F(3, 10)**3 / 8 < F(1, 49) < F(1, 24), "dos centros")
    for rho, target in ((a, 1-3*a), (F(0), F(1))):
        for y in (u, w, v):
            powers = (2*y-2*rho, 1-3*rho-tail,
                      F(1, 2)-8*rho/3+max(2*y, F(1, 2)+2*y/3)-2*tail)
            check(max(powers) < target, "retornos", rho, y, powers)
            count["márgenes"] += 1
    check(beta == F(757, 3000) and 1-3*beta == F(243, 1000), "masa reducida")
    check(1-2*beta-v == F(1, 3000), "frecuencia mínima")
    check(v+F(1, 1000) < F(497, 1000) < 2*thin, "orientación")
    check(v-u+F(1, 1000) < tail < thin, "otros dos extremos")
    check(v-a+F(497, 1000) < 1-3*a, "pérdida por prohibidas")
    check(F(248, 1000) < min(thin, u-2*a), "distancia entre primos")
    check(1-F(754, 1000) < thin and beta < u, "parejas y coordenadas")
    check(2*v == 1-3*a and 2*v < 1-2*a, "dos usos de criba")
    check(max(w*F(5, 2), 1+4*w-2*h, 2*w, 1-4*a) < 1-3*a, "cuatro modos")
    check((2-4*v)/3 == F(1, 150), "intervalo más corto")
    for z, cutoff in ((F(5, 74), F(66, 1000)), (F(25, 74), F(295, 1000))):
        check(sum((-1)**(j+1)*z**j/j for j in range(1, 10)) < cutoff,
              "logaritmo", z, cutoff)
    for p in P:
        check(p**100 > N**37 and p**200 <= N**99, "primo de la banda", p)
    mass = sum(F(1, p) for p in P)
    check((10*mass/3)**300 * N <= 1, "masa de la prueba", mass)
    check(P[0]**3 > 3*N and P[-1]**2 < N, "extremos de centros")


def rows(classes):
    data = {}
    for p, b in classes.items():
        for x in range(b % p or p, N+1, p):
            data.setdefault(x, []).append(p)
    return {x: tuple(sorted(hit)) for x, hit in data.items() if len(hit) >= 2}


def cross_check(fake):
    labels = {19: 0, 37: 0, 31: 1}
    sites = rows(labels)
    actual = [x for x in sites if len(sites[x]) >= 3]
    predicted = [k*19*37 for k in range(1, N//(19*37)+1) if k*19*37 % 31 == 1]
    check(actual == ([] if fake else predicted), "tercer acierto fuera del centro", actual)


def centre_trial(classes, count):
    data = rows(classes)
    direct, repeated, outside, middle = 0, 0, 0, 0
    triples = {}
    for x, hits in data.items():
        direct += B(len(hits))
        for tri in combinations(hits, 3):
            check(tri not in triples, "terna repetida", tri)
            triples[tri] = x
            groups = Counter(classes[p] for p in tri)
            centre, multiplicity = groups.most_common(1)[0]
            if multiplicity < 2:
                continue
            if hits[0] in tri:
                repeated += 1
                middle += int(x == centre)
            if x != centre:
                check(multiplicity == 2, "tres primos exteriores", x, tri)
                outside += 1
    predicted = 0
    for p, q in combinations(classes, 2):
        a = classes[p]
        if a != classes[q]:
            continue
        lo, hi = (-a)//(p*q)+1, (N-a)//(p*q)
        for r, b in classes.items():
            if (b-a) % r:
                predicted += sum(1 for k in range(lo, hi+1)
                                 if k != 0 and k*p*q % r == (b-a) % r)
    check(predicted == outside, "cuenta mixta", predicted, outside, classes)
    check(middle <= len(classes)**2 and repeated <= middle+outside, "anclaje")
    if len(set(classes.values())) <= 2:
        check(repeated == direct, "dos centros", classes)
    count["perfiles"] += 1
    count["mixtas"] += outside
    count["ancladas"] += direct


def centres(count):
    tests = ((1, N), (0, 1), (-N, 2*N), (N+1, -3), (0, N))
    for a, b in tests:
        for mask in range(1 << len(P)):
            centre_trial({p: (a, b)[(mask >> i) & 1] for i, p in enumerate(P)}, count)
    for k in (3, 5, 7):
        centre_trial({p: (i*i+3*i) % k for i, p in enumerate(P)}, count)
    for chosen in (P[:5], P[-3:]):
        centre_trial({p: (p*p+1) % 7 for p in chosen}, count)
    common = rows(dict.fromkeys(P, 1))
    check(sum(B(len(h)) for h in common.values()) == comb(len(P)-1, 2), "centro")
    check(sum(comb(len(h), 3) for h in common.values()) > comb(len(P)-1, 2),
          "fallo cúbico")


def residues(seq, r):
    return Counter(a % r for a in seq if a % r)


def variance(seq, moduli):
    # Parseval multiplicativo sin calcular caracteres de punto flotante.
    value = F()
    for r in moduli:
        c = residues(seq, r)
        value += sum(z*z for z in c.values()) - F(sum(c.values())**2, r-1)
    return value


def moment(seq, power, moduli):
    terms = [prod(vals) for vals in product(seq, repeat=power)]
    value = variance(terms, moduli)
    mass2 = sum(v*v for v in Counter(terms).values())
    upper = F(max(terms)-min(terms)+1 + 3*max(moduli)**2, min(moduli)-1)*mass2
    check(0 <= value <= upper, "criba multiplicativa", seq, power, value)
    return value


def characters(count):
    groups = ((19,), (19, 23), (23, 29, 31), P[:4])
    for moduli in (P[-3:], P[-2:]):
        for left, right in product(groups, repeat=2):
            for J in ((1, 2, 3, 4), (-3, -2, 1, 2), (-5, -2, -1), (-2, 1, 3, 5)):
                full = [p*q*k for p, q, k in product(left, right, J)]
                abs_err = F()
                for r in moduli:
                    m = residues(full, r)
                    abs_err += max(abs(m[i]-F(len(full), r-1)) for i in range(1, r))
                rhs = moment(J, 3, moduli)**2
                for seq in (left, right):
                    rhs *= moment(seq, 1, moduli)**4 * moment(seq, 2, moduli)
                check(abs_err**12 <= rhs, "Hölder 12/5,12/5,6", left, right, J)
                count["caracteres"] += 1


def returns(count):
    for pair in ((19, 23), (23, 29), (19, 37)):
        order = pair+tuple(p for p in P if p not in pair)
        for x in (1, 11, 55):
            y = x+prod(pair)
            classes = {p: x if j < 4 else y for j, p in enumerate(order)}
            data = rows(classes)
            rich = {z: set(h) for z, h in data.items() if len(h) >= 4}
            check(x in rich and y in rich, "retornos positivos")
            mult = Counter(pq for hit in rich.values() for pq in combinations(sorted(hit), 2))
            lower = 2*sum(v*(v-1) for v in mult.values())
            got = 0
            for z, hit in rich.items():
                for p, q in combinations(hit, 2):
                    for k in range(-N//(p*q), N//(p*q)+1):
                        dest = z+k*p*q
                        if k and dest in rich:
                            check(hit & rich[dest] == {p, q}, "solape excesivo")
                            got += len(rich[dest] - hit)
            check(got >= lower > 0, "retorno a otra posición", classes)
            count["retornos"] += 1


def thinning(count):
    profiles = (dict.fromkeys(P, 1),
                {p: p % 3 for p in P},
                {p: 0 if p in (19, 37, 43) else 1 for p in P},
                {p: 1 if i < 4 else 438 for i, p in enumerate(P)})
    for profile in profiles:
        data = rows(profile)
        targets = {x: h for x, h in data.items() if len(h) >= 3}
        weights, pair_weight = {}, Counter()
        for x, hits in targets.items():
            w = F(3, len(hits))
            check(w * comb(len(hits), 3) == B(len(hits)), "peso", hits)
            for e in combinations(hits, 3):
                weights[e] = w
                for pq in combinations(e, 2):
                    pair_weight[pq] += w
        for (p, q), weight in pair_weight.items():
            check(weight <= 3*(F(N, p*q)+1), "pareja", p, q)
        # Condicionar en cada terna y recorrer las otras retenciones.
        for e, own in weights.items():
            outside = set(P) - set(e)
            choices = [set(sub) | set(e) for j in range(len(outside)+1)
                       for sub in combinations(outside, j)]
            for pair in combinations(e, 2):
                neighbours = [(tri, w) for tri, w in weights.items()
                              if tri != e and set(pair) <= set(tri)]
                expected = sum((w for tri, w in neighbours for chosen in choices
                                if set(tri) <= chosen), F())/len(choices)
                check(expected == (pair_weight[pair]-own)/2, "repetición", e, pair)
                count["vecindades"] += 1
        observed, predicted = F(), F()
        for mask in range(1 << len(P)):
            subset = {p for j, p in enumerate(P) if mask & (1 << j)}
            for hits in targets.values():
                e = tuple(p for p in hits if p in subset)
                if len(e) == 3:
                    observed += weights[e]
            count["retenciones"] += 1
        for hits in targets.values():
            predicted += (1 << (len(P)-len(hits))) * B(len(hits))
        check(observed == predicted, "sitios de grado tres", observed, predicted)
    # Prueba de la orientación y del borrado simultáneo con parámetros pequeños.
    oriented = {}
    for p, q, r in permutations(P, 3):
        for a, b, sign in product(range(1, 3), range(1, 3), (-1, 1)):
            if (a*p-sign*b*q) % r == 0 or (a*p*q-sign*b) % r == 0:
                oriented.setdefault(frozenset((p, q, r)), p)
    check(0 < len(oriented) < comb(len(P), 3), "mezcla de prohibidas", len(oriented))
    for mask in range(1 << len(P)):
        retained = {p for j, p in enumerate(P) if mask & (1 << j)}
        deleted = {p for e, p in oriented.items() if e <= retained}
        remaining = retained-deleted
        check(not any(e <= remaining for e in oriented), "orientación", remaining)
        count["orientaciones"] += 1


def translations(count):
    H, t = 761, F(1, 3)
    probs = Counter(i+j for i in range(H) for j in range(H))
    check(sum(probs.values()) == H**2, "masa traslaciones")
    for start in (0, 1, 2):
        classes = {p: (p % 3, 1, N-2*H)[start] for p in P}
        data = rows(classes)
        shift = {p: (0 if start == 0 else (3*j*j+2) % p) for j, p in enumerate(P)}
        m = {p: 2*p//5 for p in P}
        theta = {p: F(m[p], p) for p in P}
        en = {}
        for y, hits in data.items():
            if y <= N-2*H and len(hits) >= 3:
                for e in combinations(hits, 3):
                    en[e] = (y, F(3, len(hits)))
        tests = Counter()
        mass = Counter()
        initial, fourth, final, marked = F(), F(), F(), F()
        for h, freq in probs.items():
            z = {p: (classes[p]+h-shift[p]) % p for p in P}
            offered = {p for p in P if z[p] < m[p]}
            smaller = {p: sum(q < p and abs(z[p]-z[q]) < 3 for q in offered)
                       for p in offered}
            survivors = {p for p in offered if not smaller[p]}
            for p in offered:
                Gp = min(3, smaller[p])
                for q in offered - {p}:
                    mass[p, q] += freq*Gp
                    for r in offered - {p, q}:
                        tests[p, q, r] += freq*Gp
            for y, hit in data.items():
                if len(hit) < 3 or y > N-2*H:
                    continue
                zhit = [p for p in survivors if (y+h-z[p]-shift[p]) % p == 0]
                check(set(zhit) == set(hit) & survivors, "traslado", y, h)
                d = len(zhit)
                w = F(3, len(hit))
                initial += freq*w*comb(d, 3)
                fourth += freq*w*w*comb(d, 4)
                final += freq*B(d)
            marked += freq*sum(w for tri, (_, w) in en.items() if set(tri) <= survivors)
            count["traslaciones"] += 1
        check(initial == marked and initial-fourth <= final, "resta del cuarto")
        if start:
            check(fourth > 0, "sin cuaternas", start)
        for p, q in permutations(P, 2):
            mean = t*mass[p, q]/H**2
            val = sum((t*tests[p, q, r]/H**2 - theta[r]*mean)**2
                      for r in P if r not in (p, q))
            check(val <= (1+F(3*max(P)**2, H))*F(2, 5)*mean,
                  "criba con supresión", p, q)
            count["cribas"] += 1


def fourth_moment(count):
    for d in range(3, 55):
        for L in (3, 4, 7, 9, 20, 33):
            w = min(F(1), F(L, d))
            check(w*w*comb(d, 4) <= F(L*L, 12)*B(d), "peso de cuaternas", d, L)
            check(w*w*(d-3) <= L and w*(d-2) <= L, "extensiones", d, L)
            for k in range(d+1):
                check(B(k) >= w*comb(k, 3)-w*w*comb(k, 4), "cuarto momento", k, w)
                count["cuartas"] += 1
    # (17) se cuenta por dos métodos, con toda la diagonal.
    for Y in (3, 5, 9, 13, 19, 29):
        values = sorted(F(1, p)+F(1, q) for p, q in product(range(Y, 2*Y+1), repeat=2))
        length = len(values)
        j = upper = 0
        for i, val in enumerate(values):
            while (val-values[j])**2 * Y**5 > 1:
                j += 1
            upper += 2*(i-j)+1
        brute = 0
        for p, q, r, s in product(range(Y, 2*Y+1), repeat=4):
            numerator = (p+q)*r*s-(r+s)*p*q
            brute += numerator**2 * Y**5 <= (p*q*r*s)**2
        check(upper == brute and upper >= length, "recíprocos", Y)
        # Una cota numérica solo para esta malla.
        check(upper**2 <= 10000*Y**5, "energía en la malla", Y, upper)
        count["recíprocos"] += 1
    # Casillas de sumas de dos fracciones, en la recta y en el círculo.
    for Y in (7, 11, 13):
        H = Y**3
        for a in range(-Y, Y+1):
            if a == 0:
                continue
            indices = [i for i in range(Y, 2*Y+1) if i >= 2*abs(a)]
            cells = Counter((H*a*(i+j))//(i*j) for i, j in product(indices, repeat=2))
            folded = Counter()
            for b, m in cells.items():
                folded[b % H] += m
            check(sum(k*k for k in folded.values()) <= 3*sum(k*k for k in cells.values()),
                  "reducción al círculo", Y, a)
            for i, j, k, l in product(indices, repeat=4):
                if (H*a*(i+j))//(i*j) == (H*a*(k+l))//(k*l):
                    diff = (i+j)*k*l-(k+l)*i*j
                    check(diff**2 * Y**5 <= (i*j*k*l)**2, "casilla real", Y, a)
            count["modos"] += 1
    # Identidades del peso triangular, también en el ciclo.
    for mod, H in product((5, 7, 11, 19), (4, 9, 35)):
        actual = Counter((i-j) % mod for i, j in product(range(H), repeat=2))
        expected = Counter()
        for j in range(1-H, H):
            expected[j % mod] += H-abs(j)
        check(actual == expected, "núcleo de Fejér", mod, H)
        count["núcleos"] += 1


def resonances(count):
    nonzero_wrap, small = 0, 0
    for p, q, r in permutations((5, 7, 11, 13, 17, 19, 23), 3):
        modes = [(-m//2+1, -1, 1, m//2) for m in (p, q, r)]
        for a, b, c in product(*modes):
            d = p*q*r
            raw = a*q*r+b*p*r+c*p*q
            ell = (2*raw+d)//(2*d)
            nonzero_wrap += int(ell != 0)
            A = a-ell*p
            j = raw-ell*d
            small += int(abs(j) <= 3)
            check(ell in (-1, 0, 1) and 2*abs(j) <= d, "modo envuelto", j)
            check(j % p and j % q and j % r, "modo no nulo", j)
            check((A*q+b*p)*(A*r+c*p) == A*j+b*c*p*p != 0,
                  "factorización", p, q, r, j)
            count["factorizaciones"] += 1
    check(nonzero_wrap > 0 and small > 0, "casos extremos", nonzero_wrap, small)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    cross_check(args.self_test)
    count = Counter()
    for test in (boundaries, centres, characters, returns, thinning,
                 translations, fourth_moment, resonances):
        test(count)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in count.items()))


if __name__ == "__main__":
    main()
