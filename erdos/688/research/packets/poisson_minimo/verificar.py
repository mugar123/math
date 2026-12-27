"""B-166. Controles finitos independientes de cualquier fichero del proyecto."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def mean(xs):
    return Q(sum(xs), len(xs))


def exp_poly(x, n):
    return sum(x**j / factorial(j) for j in range(n + 1))


def loss(d):
    return max(0, d - 1)


def degree(x, b):
    return sum(x % p == z for p, z in b.items())


def mass(b):
    return sum((Q(1, p) for p in b), Q())


def rem(a, d):
    return (1 - a)**d - 1 + a*d


def moments(fake):
    count = 0
    for a in (Q(1, 2), Q(1, 10), Q(4, 5), Q(1, 3), Q(1)):
        for d in range(41):
            r = rem(a, d)
            save = a*a*comb(d, 2) - r
            excess = comb(d, 2) - loss(d)
            law = [comb(d, j)*a**j*(1-a)**(d-j) for j in range(d+1)]
            check(sum(law) == 1 and sum(loss(j)*p for j, p in enumerate(law)) == r,
                  "ley binomial", a, d)
            check(a*a*loss(d) <= r <= a*loss(d), "exceso retenido")
            check(save == a*a*sum((d-i)*(1-(1-a)**(i-1)) for i in range(1, d)),
                  "parejas tras el primero")
            check(a**3*excess <= save <= a*a*excess, "cota cúbica")
            if d <= 3 or fake:
                check(save == a**3*excess, "igualdad cúbica en grado", d, save, a**3*excess)
            count += 1
    s, a = Q(1, 4), Q(1, 2)
    # Una ley de soporte corto mejora el perfil libre, pero empeora al conservar la mitad.
    z_up = s*s/2 - (1-a*s+(a*s)**2/2-exp_poly(-a*s, 12))/a**3
    g_low = s - 1 + exp_poly(-s, 11)
    w = (z_up + g_low)/2
    t = s*s/2 - w
    law = [1-s+w, s-s*s+3*t, s*s/2-3*t, t]
    check(0 < z_up < w < g_low and min(law) > 0 and sum(law) == 1, "umbral")
    check(sum(d*p for d, p in enumerate(law)) == s, "media")
    check(sum(d*(d-1)*p for d, p in enumerate(law)) == s*s, "segundo")
    check(sum((1-a)**d*p for d, p in enumerate(law)) > exp_poly(-a*s, 12),
          "cambio de signo")
    for k in (3, 10, 100, 1000):
        spike = {0: 1-s+s*s/k, 1: s-s*s/(k-1), k: s*s/(k*(k-1))}
        check(sum(spike.values()) == 1 and min(spike.values()) > 0, "pico")
        check(sum(d*p for d, p in spike.items()) == s, "media del pico")
        check(sum(d*(d-1)*p for d, p in spike.items()) == s*s, "pares del pico")
        check(sum(d*(d-1)*(d-2)*p for d, p in spike.items()) == (k-2)*s*s, "ternas")
        check(sum(loss(d)*p for d, p in spike.items()) == s*s/k, "pérdida del pico")
        for a in (Q(1, 2), Q(1, 4), Q(1, 10)):
            weights = [a*(1-a)**j for j in range(8)]
            gain = sum(comb(k, 2)*l*l - rem(l, k) for l in weights)
            check(comb(k, 2)*sum(l*l for l in weights) - k <= gain <=
                  comb(k, 2)*(k-2)*sum(l**3 for l in weights), "cola factorial")
    # Márgenes racionales para la banda (0,37, 0,495].
    check(exp_poly(Q(1), 4) > Q(100, 37), "extremo inferior")
    check(Q(50, 173) > Q(2, 7) and Q(99, 74) < Q(11, 8), "extremos")
    check(Q(38, 1029) - Q(11, 800) > Q(11, 500), "umbral 0,36")
    check(exp_poly(Q(511, 500), 6) > Q(25, 9), "logaritmo 0,36")
    check(Q(8, 11)*Q(1, 50) > Q(1, 70), "ganancia amplificada")
    return count


def menus():
    n, primes = 123, (5, 7, 11)
    check(max(primes)**2 < n < min(primes)**3, "rango")
    lists = [list(combinations(range(p), p//3)) for p in primes]
    rows = {p: [sum(1 << x for x in range(1, n+1) if x % p == z)
                for z in range(p)] for p in primes}
    costs = {}
    for z in product(*(range(p) for p in primes)):
        i, j, k = (rows[p][y] for p, y in zip(primes, z))
        costs[z] = (i & j).bit_count() + ((i | j) & k).bit_count()
    free = min(costs.values())
    probabilities = []
    for p, offers in zip(primes, lists):
        m = p//3
        hist = Counter(min(b) for b in offers)
        check(all(hist[j] == comb(p-1-j, m-1) for j in range(p)), "prioridades")
        # Conservación del cero y relleno uniforme cuando falta.
        freq = Counter()
        for b in offers:
            freq.update([0]*m if 0 in b else b)
        law = [Q(freq[z], m*len(offers)) for z in range(p)]
        check(law[0] == Q(m, p) and len(set(law[1:])) == 1, "oferta de cero")
        probabilities.append(law)
    expected = sum(w*prod(law[y] for law, y in zip(probabilities, z))
                   for z, w in costs.items())
    # Se puede optimizar incluso después de ver las ofertas de los primos omitidos.
    num, opt, marked, planted = 0, 0, 0, 0
    den = prod(p//3 for p in primes)
    seen = set()
    for offers in product(*lists):
        best = min(costs[z] for z in product(*offers))
        flags = tuple(0 in b for b in offers)
        seen.add(flags)
        rest = [b if not f else (0,) for f, b in zip(flags, offers)]
        retained = [b if f else (0,) for f, b in zip(flags, offers)]
        total = []
        for y in product(*retained):
            value = sum(costs[tuple(i+j for i, j in zip(z, y))] for z in product(*rest))
            value *= prod(len(b) for b in retained)
            total.append(value)
            if not any(y):
                planted += value
        check(free <= best and best*den <= min(total), "orden de mínimos")
        opt += best
        marked += min(total)
        num += 1
    check(len(seen) == 8 and Q(planted, num*den) == expected, "todos los marcados")
    check(opt*den < marked < planted, "la reselección afecta la media")
    # Las clases cero tienen grado a lo sumo dos.
    check(max(degree(x, dict.fromkeys(primes, 0)) for x in range(1, n+1)) == 2,
          "clases de cero")
    return num


def grouped():
    count = 0
    for p in (7, 11, 13):
        for k in (1, 2, 3):
            for m in (1, p//3, p-1):
                freq = [Q() for _ in range(2*k)]
                for menu in combinations(range(p), m):
                    for j in (0, 1):
                        hit = [z for z in range(j*k, (j+1)*k) if z in menu]
                        if hit:
                            for z in hit:
                                freq[z] += Q(1, len(hit))
                            break
                for j in (0, 1):
                    wanted = Q(comb(p-j*k, m)-comb(p-(j+1)*k, m), k)
                    check(all(freq[j*k+i] == wanted for i in range(k)), "empate uniforme")
                    count += 1
    s = Q(1, 4)
    for t in (Q(), s/3, s/2, s):
        weights = {1: s-t, 2: t}
        slope = sum(x*y*r*l/(r+l) for r, x in weights.items() for l, y in weights.items())/2
        check(slope == s*s/4+s*t/6+t*t/12, "pendiente con dos perfiles")
        for a in (Q(1, 3), Q(1, 2)):
            q = 1-a
            terms = [sum(x*(1-q**r)*q**(r*j) for r, x in weights.items()) for j in range(5)]
            total = sum(x*y*(1-q**r)*(1-q**l)*(1-q**(5*(r+l)))/(1-q**(r+l))
                        for r, x in weights.items() for l, y in weights.items())
            check(sum(z*z for z in terms) == total, "mezcla de prioridades")
    return count


def fallback():
    n, primes = 253, (7, 11, 13)
    offers = {p: (0, 1, p-1) for p in primes}
    rows = range(1, n+1)
    count = 0
    for flags in product((False, True), repeat=len(primes)):
        keep = [p for p, f in zip(primes, flags) if f]
        rest = [p for p in primes if p not in keep]
        for zs in product(*(offers[p] for p in keep)):
            b = dict(zip(keep, zs))
            v = [sum((Q(1, len(offers[p])) for p in rest if x % p in offers[p]), Q())
                 for x in rows]
            bound = (1+Q(max(primes), n))*mass(rest)/3
            bound += Q(len(rest)**2, n)+2*mass(rest)*len(rest)/n
            check(mean([(z-mass(rest))**2 for z in v]) <= bound, "varianza del relleno")
            expected = sum(prod((Q(2, 3) if x % p in offers[p] else 1) for p in rest)
                           for x in rows if not degree(x, b))
            direct = 0
            for added in product(*(offers[p] for p in rest)):
                full = b | dict(zip(rest, added))
                direct += sum(not degree(x, full) for x in rows)
            check(expected*3**len(rest) == direct, "producto del relleno")
            count += 1
    return count


def shifts():
    n, pset, h = 123, (5, 7, 11), 6
    base = {5: 1, 7: 1, 11: 1}
    weights = (2, 1, 1)
    scale = sum(weights)
    values = {x: degree(x, base) for x in range(2-h, n+1)}
    # La media en traslaciones se calcula por dos vías. Coincidir módulo p
    # puede hacer falsa la factorización para la selección de una sola clase.
    count = bad = acc = 0
    for hs in product(range(h), repeat=3):
        collided = any(len({z % p for z in hs}) != 3 for p in pset)
        independent = categorical = 0
        for x in range(1, n+1):
            ds = [values[x-z] for z in hs]
            independent += prod((scale-a)**d*scale**(len(pset)-d)
                                for a, d in zip(weights, ds))
            categorical += prod(scale-sum(a for a, z in zip(weights, hs)
                                           if (x-z) % p == base[p]) for p in pset)
        categorical *= scale**(2*len(pset))
        check(categorical <= independent, "dos prioridades para un primo")
        if not collided:
            check(categorical == independent, "prioridades distintas")
        bad += int(categorical != independent)
        count += 1
        acc += independent
    other = sum(prod(sum((scale-a)**values[x-z]*scale**(len(pset)-values[x-z])
                         for z in range(h)) for a in weights) for x in range(1, n+1))
    check(other == acc and 0 < bad < count, "factorización media")
    # En intervalos de desplazamiento más largos, cotas precisas del producto.
    for seed in ({5: 0, 7: 0, 11: 0}, base, {5: 2, 7: 4, 11: 0}):
        for x in range(1, n+1, 7):
            ds = [degree(x-z, seed) for z in range(101)]
            t = mean(ds)
            w = mean([loss(d) for d in ds])
            a = Q(1, 3)
            ls = [a*(1-a)**i for i in range(6)]
            b = [1-t*l for l in ls]
            rr = [mean([rem(l, d) for d in ds]) for l in ls]
            actual = prod(c+r for c, r in zip(b, rr))
            first = sum(r*prod(b)/c for r, c in zip(rr, b))
            check(w*sum(l*l*prod(b)/c for l, c in zip(ls, b)) <= first,
                  "cota inferior por traslaciones")
            check(first <= actual - prod(b) <= sum(rr) <= w, "producto y pérdida")
            check(actual-prod(b)-first <= sum(rr)**2/2, "resto cruzado")
    return count, bad


def words():
    n, primes = 235, (5, 7, 11, 13)
    diag = sum(Q(1, p*p) for p in primes)
    err = Q(len(primes)**2, n) + diag
    count = 0
    for center in (0, 1, 75):
        interval = range(1, n+1)
        p, q = primes[:2]
        word = {p: center % p, q: center % q}
        f = [p*q*int(degree(x, word) == 2) for x in interval]
        data = []
        for i, j in product((None, 0, 1), repeat=2):
            b = dict(word)
            if i is not None:
                b[11] = (i+center) % 11
            if j is not None:
                b[13] = (j+center) % 13
            d = [degree(x, b) for x in interval]
            g = [loss(k) for k in d]
            t = mass(b)
            fd = [Q(a, k) if k else Q() for a, k in zip(f, d)]
            eps = Q()
            for r in primes[2:]:
                v = [Q() for _ in range(r)]
                for x, u, z in zip(interval, fd, g):
                    v[x % r] += r*(u-z/(t*t))/n
                eps = max(eps, max(v))
            data.append((b, d, g, t, mean(fd), eps))
        for (a, d, g, t, x, e), (b, h, k, u, y, l) in product(data, repeat=2):
            common = {r: z for r, z in a.items() if b.get(r) == z}
            c = mean([degree(i, common) for i in interval])
            gg = mean([i*j for i, j in zip(g, k)])
            dd = mean([i*j for i, j in zip(d, h)])
            lower = 2*t*u*mean(f) - 2*t*t*x - 2*u*u*y - t*t*e*u - u*u*l*t
            check(2*gg+mean(g)+mean(k) >= lower, "comparación por palabra")
            check(abs(dd-c-t*u) <= err and dd-gg-c >= 0, "clases comunes")
            union = mean([loss(i+j-degree(pt, common))
                          for pt, i, j in zip(interval, d, h)])
            check(union <= mean(g)+mean(k)+dd-gg-c, "pérdida de la unión")
            count += 1
    return count


def rounding():
    n, primes = 177, (5, 7, 11, 13)
    count = 0
    for offset in range(7):
        sample = [{p: (i*i+offset*j) % p for j, p in enumerate(primes)
                   if (i+j+offset) % 5 >= j % 3} for i in range(5)]
        choices = [[a[p] for a in sample if p in a] for p in primes]
        beta = Q(min(map(len, choices)), len(sample))
        check(beta > 0, "marginal nula")
        total = Q()
        for x in range(1, n+1):
            sets = [[p for p, z in b.items() if x % p == z] for b in sample]
            m = [Q(sum(p in c for c in sets), len(sets)) for p in primes]
            r = [Q(sum(bool(c) and p == c[0] for c in sets), len(sets)) for p in primes]
            a, d = sum(r), sum(m)
            phi = 2*a*d-a*a-sum(v*v for v in m)
            check(phi >= a*a-sum(v*v for v in r) >= 0, "primer testigo")
            probs = [Q(b.count(x % p), len(b)) for p, b in zip(primes, choices)]
            expected = sum(probs)-1+prod(1-v for v in probs)
            check(expected <= (d-a)/beta+phi/(2*beta*beta), "redondeo independiente")
            total += expected
            count += 1
        direct = sum(sum(loss(degree(x, dict(zip(primes, z)))) for x in range(1, n+1))
                     for z in product(*choices))
        check(total*prod(map(len, choices)) == direct, "todas las realizaciones")
    return count


def dyadic():
    n, primes = 273, (5, 7, 11, 13)
    count = 0
    for zs in product((0, 1, 3), repeat=4):
        increments = []
        d = [0]*n
        direct = []
        for p, z in zip(primes, zs):
            old = [loss(k) for k in d]
            hit = [int(x % p == z) for x in range(1, n+1)]
            direct.append(mean([a*b for a, b in zip(old, hit)]) - mean(old)/p)
            d1 = [v+(x % p == z) for x, v in enumerate(d, 1)]
            increments.append([loss(v)-loss(u) for u, v in zip(d, d1)])
            d = d1
        split = set()
        pieces = [Q()]*4
        for left, right in (((0,), (1,)), ((2,), (3,)), ((0, 1), (2, 3))):
            split.update(product(left, right))
            f = [sum(increments[j][i] for j in left) for i in range(n)]
            moment = mean([v*v for v in f])
            sq, best, chosen = Q(), Q(), Q()
            for j in right:
                p = primes[j]
                costs = [abs(Q(p*sum(f[z-1::p] if z else f[p-1::p])-sum(f), n))
                         for z in range(p)]
                sq += sum(x*x for x in costs)/p
                chosen += costs[zs[j]]/p
                part = mean([a*int(x % p == zs[j]) for x, a in enumerate(f, 1)])-mean(f)/p
                check(abs(part) == costs[zs[j]]/p, "coste elegido")
                pieces[j] += part
                b = p//3
                # Coinciden la media exacta y el cálculo por máximo ordenado.
                ordered = sum(y*comb(i, b-1) for i, y in enumerate(sorted(costs)))
                enumerated = sum(max(c) for c in combinations(costs, b))
                check(ordered == enumerated, "máximo de las ofertas")
                best += ordered/(p*comb(p, b))
            check(sq <= (1+Q(3*max(primes)**2, n))*moment, "criba cuadrática")
            check(best**2 <= mass(primes[j] for j in right)*sq/3, "Jensen en los menús")
            check(chosen**2 <= mass(primes[j] for j in right)*sq, "Cauchy sin menú")
            count += 1
        check(split == set(combinations(range(4), 2)) and pieces == direct,
              "partición diádica")
    return count


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    d = moments(args.self_test)
    b = menus()
    h, collided = shifts()
    print(f"CONTROL_OK grados={d} menús={b} grupos={grouped()} rellenos={fallback()} traslaciones={h} colisiones={collided} "
          f"palabras={words()} redondeos={rounding()} mitades={dyadic()}")


if __name__ == "__main__":
    main()
