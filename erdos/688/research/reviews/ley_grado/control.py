"""B-162. Pruebas independientes de los pasos finitos en §§6 y 7 de B-161."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def mass(primes):
    return sum((Q(1, p) for p in primes), Q())


def avoidance(alter):
    # La misma probabilidad de inclusión por residuo admite leyes muy distintas.
    cases = 0
    for r in (5, 7, 11, 13, 17):
        m = r // 2
        bad = {0, m, 2 * m}
        cyclic = [{(a + j) % r for j in range(m)} for a in range(r)]
        check(all(sum(z in b for b in cyclic) == m for z in range(r)), "marginal")
        miss = Q(sum(bad.isdisjoint(b) for b in cyclic), r)
        uniform = Q(comb(r - len(bad), m), comb(r, m))
        check(miss == 0 < uniform, "arcos")
        if alter:
            check(miss == uniform, "evitación con idénticas marginales", r, miss, uniform)
        for size in (1, m, r - 1):
            # Según el menor residuo se evitan exactamente los primeros k.
            hist = Counter(min(b) for b in combinations(range(r), size))
            for k in range(r + 1):
                hitless = sum(v for j, v in hist.items() if j >= k)
                check(hitless == comb(r - k, size), "hipergeométrica")
                if 2 * k <= r and k <= r - size:
                    q = 1 - Q(size, r)
                    check(Q(hitless, comb(r, size)) >= q**k - Q(k * (k - 1), r),
                          "error del producto")
                cases += 1
    return cases


def moments(rows, n):
    # Cada etiqueta es (primo, conjunto de residuos). El mismo primo aparece una vez.
    t = sum((Q(len(z), p) for p, z in rows), Q())
    k = sum(len(z) for _, z in rows)
    d = [sum(x % p in z for p, z in rows) for x in range(1, n + 1)]
    e = Q(sum(d), n)
    v = Q(sum(x*x for x in d), n) - e*e
    check(abs(t - e) <= Q(k, n), "media de la lista")
    diag = sum(Q(len(z)**2, p*p) for p, z in rows)
    off = k*k - sum(len(z)**2 for _, z in rows)
    check(abs(v + e*e - e - t*t + diag) <= Q(off, n), "pares de etiquetas distintas")
    check(v <= t + (k*k + 2*k*t)/n, "varianza de la lista")
    return d, e, v, t, k


def covariance():
    A, C, h = (7, 11, 13), (17, 19), 23
    theta, s = Q(1, 4), mass(A)
    a = len(A)
    diag = sum(Q(1, p*p) for p in A)
    count = charged = 0
    seen = set()
    for n in (71, 221, 541):
        for center in (1, 9, n//2 + 1, n - 1):
            for shift in (0, 1, 4):
                base = [(p, {(center + i*shift) % p}) for i, p in enumerate(A)]
                da = [sum(x % p in z for p, z in base) for x in range(1, n + 1)]
                g = [max(j-1, 0) for j in da]
                w = Q(sum(g), n)
                vg = Q(sum(j*j for j in g), n) - w*w
                check(abs(vg + w + w*w - s*s + diag) <= Q(a*(a-1), n), "varianza g")
                check(((1-theta)*s-w)**2 >= (1-theta)**2*(s*s-w-w*w), "constante")
                U = {x for x, j in enumerate(da, 1) if j}
                hits = {r: Counter(x % r for x in U) for r in C}
                rows = [(r, {z for z in range(r) if r*hits[r][z] < theta*s*n}) for r in C]
                d, e, v, t, k = moments(rows, n)
                seen.add(bool(k))
                seen.update("positiva" for r, zs in rows for z in zs if hits[r][z])
                cov = Q(sum(x*y for x, y in zip(g, d)), n) - w*e
                check(((1-theta)*s-w)*t - (a+w)*k/n <= cov and cov*cov <= vg*v,
                      "covarianza simple")
                # Una fila libre adicional y todas las de A en la segunda covarianza.
                for b in (0, center % h, n % h):
                    full = rows + base + [(h, {b})]
                    d1, e1, v1, t1, _ = moments(full, n)
                    loss = Q(sum(max(j + (x % h == b) - 1, 0)
                                 for x, j in enumerate(da, 1)), n)
                    cov1 = Q(sum(x*y for x, y in zip(g, d1)), n) - w*e1
                    lower = s*(t1-theta*t) - diag - Q(a*(k+a), n) - (loss-w) - w*e1
                    check(lower <= cov1 and cov1*cov1 <= vg*v1, "covarianza ampliada")
                    count += 1
                # Cualquier subfamilia de menús evitantes. La clase marcada, si se
                # usa, necesariamente se paga fuera del menú. Puede haber cruces triples.
                mask = sum(1 << x for x in U)
                choices = [[(sum(1 << x for x in range(1, n+1) if x % r == z), z in zs)
                            for z in range(r)] for r, zs in rows]
                for (i, bi), (j, bj) in product(*choices):
                    loss = sum(g) + i.bit_count() + j.bit_count() - ((i | j) & ~mask).bit_count()
                    inside = mass(r for r, marked in zip(C, (bi, bj)) if not marked)
                    check(loss >= theta*s*n*inside, "cobro de filas")
                    charged += 1
    check(seen == {False, True, "positiva"}, "listas omitidas")
    return count, charged


def conditional():
    n, primes, eta = 123, (11, 5, 7), Q(1, 5)
    Y = {x for x in range(1, n+1) if any(x % r < 2 for r in primes)}
    delta = {r: [r*sum(x % r == z for x in Y) - len(Y) for z in range(r)] for r in primes}
    marked = {r: {z for z, j in enumerate(delta[r]) if abs(j) > n*eta} for r in primes}
    for sign in (-1, 1):
        rows = [(r, {z for z, j in enumerate(delta[r]) if sign*j > n*eta}) for r in primes]
        d, e, v, t, k = moments(rows, n)
        cov = Q(sum(d[x-1] for x in Y), n) - Q(len(Y), n)*e
        check(t > 0 and sign*cov >= eta*t - Q(k, n) and cov*cov <= v/4, "signos")
    states = [()]
    mgf_bound = Q(1)
    lam = min(primes)
    variation = False
    for r in primes:
        extended, counts = [], set()
        for history in states:
            # La distancia entre ofertas depende de los menús ya revelados.
            step = 1 + sum(min(b) for b in history) % (r-1)
            menus = [frozenset((i, (i+step) % r)) for i in range(r)]
            check(all(sum(z in b for b in menus) == 2 for z in range(r)), "condicional")
            hits = sum(not b.isdisjoint(marked[r]) for b in menus)
            check(hits <= 2*len(marked[r]), "unión condicional")
            counts.add(hits)
            extended.extend(history + (b,) for b in menus)
        variation |= len(counts) > 1
        mgf_bound *= 1 + Q(2*lam, r)*min(1, Q(2*len(marked[r]), r))
        states = extended
    check(variation, "faltan aciertos dependientes")
    mgf, tested = Q(), 0
    for menus in states:
        hits = [r for r, b in zip(primes, menus) if not b.isdisjoint(marked[r])]
        mgf += prod(1 + Q(2*lam, r) for r in hits)
        # Todas las retenciones y elecciones, incluida la vacía, tras ver la historia.
        for selected in product(*[(*sorted(b), None) for b in menus]):
            used = [(r, z) for r, z in zip(primes, selected) if z is not None]
            drift = sum(Q(delta[r][z], n*r) for r, z in used)
            check(abs(drift) <= eta*mass(r for r, z in used) + 2*mass(hits), "reselección")
            tested += 1
    check(mgf <= len(states)*mgf_bound, "iteración de mayorantes exponenciales")
    return tested


def transitions():
    n = 123
    masks = {r: [0] + [sum(1 << (x-1) for x in range(1, n+1) if x % r == z)
                        for z in range(r)] for r in (2, 3, 5, 7, 11)}
    count = 0
    peak = 0
    for adds in product(masks[5], masks[7], masks[11]):
        J = [p for p, m in zip((5, 7, 11), adds) if m]
        s = mass(J)
        # Aritmética entera para las normas. Se acota e^(-s) por la suma impar.
        e_low = sum((-s)**i / factorial(i) for i in range(8))
        poi = [e_low*s**i / factorial(i) for i in range(6)]
        den = prod(q.denominator for q in poi)
        weights = [int(q*den) for q in poi]
        scale = s.denominator
        i, j, l = adds
        one, two, three = i | j | l, (i & j) | (i & l) | (j & l), i & j & l
        sets = [(1 << n)-1-one, one ^ two, two ^ three, three]
        fact = 2*two.bit_count() + 4*three.bit_count()
        peak = max(peak, three.bit_count())
        check(fact <= n*s*s + len(J)*(len(J)-1), "segundo momento factorial")
        for a, b in product(masks[2], masks[3]):
            prev = [(1 << n)-1-(a | b), a ^ b, a & b]
            f = [m.bit_count() for m in prev]
            sig = [sum(h*(z & y).bit_count() for h, y in enumerate(sets)) for z in prev]
            now = [sum((prev[k] & sets[h-k]).bit_count() for k in range(3)
                       if 0 <= h-k < 4) for h in range(6)]
            err = [scale*sig[k] - s.numerator*f[k] for k in range(3)]
            norm = sum(abs(u) for u in err)
            check(norm == max(sum(x*y for x, y in zip(err, signs))
                              for signs in product((-1, 1), repeat=3)), "conjuntos de signos")
            approx = [f[0]-sig[0], f[1]+sig[0]-sig[1], f[2]+sig[1]-sig[2], sig[2], 0, 0]
            check(sum(abs(x-y) for x, y in zip(now, approx)) <= 2*fact, "desplazamiento")
            # Para probabilidades, la norma uno es dos veces el exceso positivo.
            # Fuera de [0,5] no hay exceso de la ley empírica sobre la convolución.
            lo = [sum(f[k]*weights[h-k] for k in range(min(h+1, 3))) for h in range(6)]
            over = sum(max(den*x-y, 0) for x, y in zip(now, lo))
            check(over*scale**2 <= den*(norm*scale + fact*scale**2 + n*s.numerator**2),
                  "convolución de Poisson")
            check(sum(now) == n and sum((k-1)*now[k] for k in range(1, 6)) ==
                  sum(k*now[k] for k in range(6)) - n + now[0], "pérdida")
            count += 1
    check(peak > 0, "faltan triples")
    return count


def boundaries():
    n, P = 325, (7, 11, 13, 17)
    check(max(P)**2 < n < min(P)**3, "rango")
    prefixes = set()
    for t in range(1, n+1):
        prefixes.add(tuple(t % p for p in P[:-1]))
        check([x for x in range(1, n+1) if sum((x-t) % p == 0 for p in P) >= 3] == [t],
              "centro común")
    check(len(prefixes) == n, "dependencia sin cota condicional")
    # Densidad fija. Elección preferente de cero, en su defecto uniforme.
    probs = {}
    for p in P:
        m = p//2
        hist = [0]*p
        for b in combinations(range(p), m):
            if 0 in b:
                hist[0] += m
            else:
                for z in b:
                    hist[z] += 1
        probs[p] = [Q(k, m*comb(p, m)) for k in hist]
        check(probs[p][0] == Q(m, p) and len(set(probs[p][1:])) == 1, "sesgo en cero")
    direct = sum(prod(1-probs[p][x % p] for p in P) for x in range(1, n+1))
    by_subset = Q()
    for flags in product((False, True), repeat=len(P)):
        take = [p for p, f in zip(P, flags) if f]
        rest = [p for p in P if p not in take]
        prob = prod(probs[p][0] for p in take)*prod(1-probs[p][0] for p in rest)
        holes = [x for x in range(1, n+1) if all(x % p for p in take)]
        check(len(holes) == n - sum(n//p for p in take) +
              sum(n//(p*q) for p, q in combinations(take, 2)), "inclusión-exclusión")
        by_subset += prob*sum(prod(1-Q(1, p-1) for p in rest if x % p) for x in holes)
    check(by_subset == direct, "desintegración por ceros ofrecidos")
    return len(prefixes), 2**len(P)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    avoid = avoidance(args.self_test)
    cov, costs = covariance()
    choices = conditional()
    conv = transitions()
    centers, families = boundaries()
    print(f"CONTROL_OK evitaciones={avoid} covarianzas_ampliadas={cov} cobros={costs} "
          f"reselecciones={choices} convoluciones={conv} centros={centers} subfamilias={families}")


if __name__ == "__main__":
    main()
