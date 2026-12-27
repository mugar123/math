"""B-179. Contrastes exactos de las prioridades y del camino de consultas."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import factorial, isqrt, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(n):
    return tuple(p for p in range(2, isqrt(n) + 1)
                 if p**100 > n**37 and p**200 <= n**99
                 and all(p % j for j in range(2, isqrt(p) + 1)))


def channel(fault):
    # h en [0,10), b=0. La respuesta en 11 da un bit para el menú de 13.
    check(primes(221) == (11, 13), "banda del canal")
    hs = range(10)
    menus = [tuple(z for z in range(13) if z // 5 != (h % 11) // 5) for h in hs]
    check(Counter(menus).most_common()[0][1] == 5 and len(set(menus)) == 2,
          "dos hojas equiprobables")
    real = Q(sum(h not in menus[h] for h in hs), 10)
    free = Q(sum(k not in menus[h] for k, h in product(hs, repeat=2)), 100)
    check(real == 1 and free == Q(1, 2), "ley conjunta y producto")
    if fault:
        check(real <= free, "congelar la hoja real", real, ">", free)
    check(real == len(set(menus)) * free, "coste de unir hojas")
    return len(menus)


def discrepancies(f, p):
    # El vector es n veces la desviación. La lista empieza en x=1.
    total = sum(f)
    return tuple(p * sum(f[(z-1) % p::p]) - total for z in range(p))


def sieve():
    n, hmax = 512, 511
    ps = primes(n)
    check(ps == (11, 13, 17, 19), "banda de las progresiones")
    tests = 0
    for j in range(4):
        f = [int(x % 11 != j and x % 17 != j + 1) for x in range(1, n+1)]
        delta = {p: discrepancies(f, p) for p in ps}
        menus = {p: {z for z in range(p) if (z*(j+1)+j) % p < p//2} for p in ps}
        for step in (1, *ps):
            group = [p for p in ps if p != step]
            norm = prod(group)
            t0 = c0 = et = ec = mass = sumv = Q()
            for p in group:
                mp = menus[p]
                theta = Q(len(mp), p)
                mu = Q(sum(delta[p][z] for z in mp), p)
                var = Q(sum(delta[p][z]**2 for z in mp), p) - mu**2
                t0 += theta/p
                c0 += mu/p
                et += theta*(1-theta)/p**2
                ec += var/p**2
                mass += Q(1, p)
                sumv += Q(sum(d*d for d in delta[p]), p)
            check(c0**2 <= sum(Q(1, p*p) for p in group)*sumv, "centro modular")
            for offset in range(step):
                hs = range(offset, hmax, step)
                size = len(hs)
                raw = err_t = err_c = Q()
                for h in hs:
                    pairs = [(p, (h+p//3) % p) for p in group
                             if (h+p//3) % p in menus[p]]
                    t = Q(sum(norm//p for p, _ in pairs), norm)
                    c = Q(sum((norm//p)*delta[p][z] for p, z in pairs), norm)
                    raw += c*c
                    err_t += (t-t0)**2
                    err_c += (c-c0)**2
                check(raw <= mass*sumv*(Q(size, min(group))+1), "primer centrado")
                price = size + 3*max(group)**2
                check(err_t <= price*et and err_c <= price*ec,
                      "dos cribas en progresión", step, offset, j)
                tests += 1
    return tests


def missing_center():
    # Q=128, H=n-1. El primer momento ya descarta quitar c de (10a)
    # conservando el factor explícito de (3).
    n = 16384
    limit, hmax = isqrt(n), n-1
    ps = primes(n)
    check(hmax**100 >= n**99 and limit**200 >= n**99, "intervalo completo")
    f = [sum(1 if x % p < p//2 else -1 for p in ps) for x in range(1, n+1)]
    avg = energy = Q()
    for p in ps:
        d = discrepancies(f, p)
        avg += Q(sum(d[z]*((hmax+p-1-z)//p) for z in range(p//2)), p*hmax)
        energy += Q(sum(u*u for u in d), p**3)
    check(avg**2 > Q(419, 100)*energy > (1+Q(3*limit**2, hmax))*energy,
          "el término constante no es despreciable a esta escala")
    return len(ps)


def ledger():
    # Todas las particiones en cuatro aciertos y un resto sobre una malla.
    count = 0
    for alpha in (Q(1, 4), Q(1, 2), Q(9, 10)):
        c = alpha/(2-alpha)
        for cuts in combinations_with_replacement(range(13), 4):
            ts = [Q(b-a, 12) for a, b in zip((0, *cuts), cuts)]
            r, failures = Q(1), 0
            for t in ts:
                failures += (t < alpha*r)
                r -= t
            if failures > 1:
                continue
            squares = sum(t*t for t in ts)
            check(squares + c*r*r >= alpha/2 and r <= (1-alpha)**3,
                  "una excepción", alpha, ts)
            check(sum(t**3 for t in ts) >= squares**2, "cúbico por convexidad")
            count += 1
    return count


def minus_log(x):
    # Extremos racionales de -log(1-x).
    check(0 <= x < 1, "dominio logarítmico")
    low = sum(x**k/k for k in range(1, 23))
    return low, low + x**23/(23*(1-x))


def exponential(x):
    # Taylor alternado para exp(-x).
    check(0 <= x < 1, "dominio exponencial")
    low = sum((-x)**k/factorial(k) for k in range(14))
    return low, low + x**14/factorial(14)


U, V, ALPHA = Q(37, 100), Q(99, 200), Q(9, 10)
L0, L1 = minus_log((V/U)*ALPHA/70)


def constants():
    # Comparar logaritmos. En (17) se suman potencias, no factores del producto.
    s0, s1 = minus_log(1-U/V)
    check(Q(2, 7) < s0 <= s1 < Q(3, 10), "masa de la banda")
    check(Q(4, 275) > Q(1, 70), "margen de (13)")
    check((U/V)*(ALPHA*s0)**2/2 > ALPHA/70, "una prioridad")
    check(Q(2, 7)**2 * ALPHA**2/(2*(1+ALPHA**2)) > L1,
          "dos prioridades y tres consultas")
    count = 0
    for method, first in (("cuadrado", 374977), ("convexo", 379293),
                          ("producto", 407907), ("unico", 415573)):
        for d in (first, first+1):
            lo, hi = minus_log(1-Q(d, 10**6)/V)
            if method == "cuadrado":
                low, high = (ALPHA*r**2/4 for r in (lo, hi))
            elif method == "convexo":
                low = 2*minus_log(ALPHA*lo/2)[0]/ALPHA-lo
                high = 2*minus_log(ALPHA*hi/2)[1]/ALPHA-hi
            else:
                a = ALPHA if method == "producto" else Q(1)
                powers = [a**k/(k*(1-(1-a)**k)) for k in range(2, 16)]
                low = sum(w*lo**k for k, w in enumerate(powers, 2))
                high = sum(w*hi**k for k, w in enumerate(powers, 2))
                high += hi**16/(16*(1-hi))
            check(0 < low <= high, "orden de los extremos", method)
            check(low > L1 if d == first else high < L0, "extremo", method, d)
            count += 1
    return count


def two_priorities():
    # Certificado por convexidad fuerte, separado del resultado auditado.
    x, y, mu = Q(31, 200), Q(17, 200), Q(23, 5)
    delta = Q(1, 10**7)
    check(2*(L1+delta)*(1+1/ALPHA**2) < Q(2, 7)**2, "dos cortes interiores")
    a0, a1 = (V*b for b in exponential(x/ALPHA))
    b0, b1 = (V*b for b in exponential(x+y/ALPHA))
    val = a0+b0+mu*(minus_log(x)[0]-x+minus_log(y)[0]-y-L1)
    floor = Q(801945, 10**6)
    err_x, err_y = Q(5, 1000), Q(13, 10**4)
    check(val > floor, "valor en el punto de apoyo")
    for a, b in ((a0, b0), (a1, b1)):
        check(abs(mu*x/(1-x)-a/ALPHA-b) < err_x, "primera derivada")
        check(abs(mu*y/(1-y)-b/ALPHA) < err_y, "segunda derivada")
    target = Q(80194, 10**5)
    check(floor-(err_x**2+err_y**2)/(2*mu)-mu*delta > target, "cota uniforme")
    return target


N = 1000
P = primes(N)
BASE = (1, 7, 4, 9, 3)
ROWS = tuple(tuple(sum(1 << (x-1) for x in range(z or p, N+1, p))
                   for z in range(p)) for p in P)


def probe():
    # γ=4/5, d*=9/20, α=1/2. Dos respuestas pueden dejar ambigüedad.
    check(P == (13, 17, 19, 23, 29), "banda de las sondas")
    hmax, width = 251, 5
    check(hmax**5 <= N**4 < (hmax+1)**5 and 22**20 <= N**9 < 23**20,
          "redondeo de la sonda")
    decoder, pairs = {}, set()
    for h in range(hmax):
        residues = tuple((h+b) % p for p, b in zip(P, BASE))
        union = ROWS[0][residues[0]] | ROWS[1][residues[1]] | ROWS[2][residues[2]]
        answer = tuple((i, z) for i in range(3) for z, row in enumerate(ROWS[i])
                       if not row & ~union)
        check(answer == tuple(enumerate(residues[:3])), "reconstrucción de U")
        check(answer not in decoder, "sonda triple ambigua")
        decoder[answer] = h
        pairs.add(answer[:2])
        start = width*(decoder[answer]//width)
        interval = range(start, min(start+width, hmax))
        for i in (3, 4):
            banned = {(x+BASE[i]) % P[i] for x in interval}
            check(residues[i] in banned and P[i]-len(banned) >= P[i]//2,
                  "último intervalo", h, i)
    check(len(pairs) == 221 < len(decoder), "dos y tres respuestas")
    return len(decoder)


def approximation():
    # Frente a todos los menús completos. La moneda de relleno vale aquí cero.
    hs = range(251)
    rows = [tuple((h+b) % p for p, b in zip(P, BASE)) for h in hs]
    look1 = defaultdict(list)
    look2 = {}
    for h, row in enumerate(rows):
        look1[row[:2]].append(h)
        look2[row[2:4]] = h

    def loss(row):
        hits = 0
        covered = 0
        for i, z in enumerate(row):
            a = ROWS[i][z]
            hits += a.bit_count()
            covered |= a
        return hits-covered.bit_count()

    bound = sum(Q(N, p)+1 for p in P[2:])
    successes = count = 0
    for first in rows:
        possible = look1[first[:2]]
        banned = [{rows[h][j] for h in possible} for j in range(len(P))]
        baseline = loss(first)
        for second in rows:
            mid = []
            for j in (2, 3):
                check(P[j]-len(banned[j]) >= 9*P[j]//10, "segundo par legal")
                mid.append(second[j] if second[j] not in banned[j] else
                           next(z for z in range(P[j]) if z not in banned[j]))
            fixed = look2.get(tuple(mid))
            last = banned[4] | ({rows[fixed][4]} if fixed is not None else set())
            check(P[4]-len(last) >= 9*P[4]//10, "menú final legal")
            if tuple(mid) == second[2:4]:
                successes += 1
                check({first[4], second[4]} <= last, "exclusión de ambas propuestas")
            final = second[4] if second[4] not in last else next(
                z for z in range(P[4]) if z not in last)
            played = (*first[:2], *mid, final)
            check(abs(loss(played)-baseline) <= bound, "coste de etiquetas cambiadas")
            count += 1
    check(0 < successes < count, "pruebas compatibles e incompatibles")
    return count, successes


SIZES = tuple(p//6 for p in P)
ALL = (1 << len(P))-1


def play(seed, coins, shifts, marks=0, skip=-1, guess=3):
    # Dos lotes de dos primos, consultas con retraso o repetición y lote final.
    menus, path, used = [], [], []
    answers = {}
    leak = None

    def offer(count):
        key = seed + sum((j+1)*z for j, (_, z) in enumerate(path))
        for _ in range(count):
            i = len(menus)
            p = P[i]
            menus.append(tuple(sorted((key + i + 5*k) % p for k in range(SIZES[i]))))

    def ask(i):
        nonlocal leak
        menu = menus[i]
        if i not in answers:
            if skip >= 0 and guess == len(path):
                leak = (i, shifts[skip] % P[i])
                proposal = (leak[1]+BASE[i]) % P[i]
                answers[i] = (proposal if proposal in menu else menu[0], skip)
            else:
                answers[i] = (menu[coins[i]], 2)
                if not (marks >> i) & 1:
                    for j, shift in enumerate(shifts):
                        z = (shift+BASE[i]) % P[i]
                        if j != skip and z in menu:
                            answers[i] = (z, j)
                            break
        z, source = answers[i]
        path.append((i, z))
        used.append(source)
        return z

    offer(2)
    first = ask(seed)
    offer(2)
    second = ask((seed, 2, 3)[first % 3])
    if (first+second+seed) % 3:
        ask(1-seed)
    offer(1)
    return (tuple(menus), tuple(path)), used, leak


def centered(trace, seed, sums):
    # Orden de primera consulta, con la misma moneda en las repeticiones.
    menus, path = trace
    free = (1 << N)-1
    seen = set()
    denom, drift, noise = Q(1), Q(), []
    for k, (i, z) in enumerate(path):
        if i in seen:
            continue
        seen.add(i)
        p, menu = P[i], menus[i]
        hits = [(row & free).bit_count() for row in ROWS[i]]
        avg = Q(sum(hits[t] for t in menu), len(menu))
        old = free.bit_count()
        check(len(menu)*(old-p*avg)**2 <= sum((old-p*h)**2 for h in hits),
              "deriva en la consulta")
        denom *= Q(p-1, p)
        drift += (Q(old, p)-avg)/(N*denom)
        error = (avg-hits[z])/(N*denom)
        sums[seed, path[:k], i] += error
        noise.append(error)
        free &= ~ROWS[i][z]
    check(Q(free.bit_count(), N)/denom == 1+drift+sum(noise),
          "recurrencia de huecos")
    return noise+[Q()]*(3-len(noise))


def queries():
    leaves, patterns = Counter(), set()
    sums, cross = defaultdict(Q), defaultdict(Q)
    actors = matches = 0
    sources = set()
    for seed, coins in product(range(2), product(*(range(k) for k in SIZES))):
        aux, _, _ = play(seed, coins, (0, 0), ALL)
        leaves[seed, aux] += 1
        queried = sum(1 << i for i in {i for i, _ in aux[1]})
        patterns.add((len(aux[1]), queried.bit_count()))
        noise = centered(aux, seed, sums)
        for i in range(3):
            for j in range(i):
                cross[j, i] += noise[j]*noise[i]
        valid = [mask for mask in range(ALL+1) if mask & queried == queried]
        check(sum(2**(len(P)-mask.bit_count()) for mask in valid)
              == 3**(len(P)-queried.bit_count()), "probabilidad de marcas a 1/3")
        comparisons = {}
        for shifts in product(range(7), repeat=2):
            trace, used, _ = play(seed, coins, shifts)
            actors += 1
            sources.update(used)
            for hidden, guess in product(range(2), range(4)):
                pretend, _, leak = play(seed, coins, shifts, skip=hidden, guess=guess)
                key = (hidden, shifts[1-hidden], guess, leak)
                check(comparisons.setdefault(key, pretend) == pretend,
                      "la simulación usó más de un residuo")
                positions = [j for j, src in enumerate(used) if src == hidden]
                if positions == ([guess] if guess < 3 else []):
                    check(pretend == trace, "fuente adivinada, camino incorrecto")
            for mask in valid:
                actual, _, _ = play(seed, coins, shifts, mask)
                check(actual == aux, "el marcado cambió el camino")
                matches += 1
    check(set(sums.values()) == {0} and set(cross.values()) == {0},
          "incrementos centrados u ortogonalidad")
    for (_, (_, path)), size in leaves.items():
        seen = {i for i, _ in path}
        check(size == prod(m for i, m in enumerate(SIZES) if i not in seen),
              "distribución condicional de monedas no leídas")
    check(sources == {0, 1, 2} and len(patterns) > 2
          and any(m > k for m, k in patterns), "casos de frontera", patterns)
    return len(leaves), actors, matches


def vector_policy():
    # Propuesta separada. Norma euclídea de todas las desviaciones a la vez.
    count = 0

    def visit(order, values, active):
        nonlocal count
        union = sum(1 << x for x, d in enumerate(values) if d)
        found = {(i, z) for i in range(len(P)) for z, row in enumerate(ROWS[i])
                 if not row & ~union}
        check(found == active, "clases deducidas de la unión")
        if not order:
            count += 1
            return
        i = order[0]
        p, m = P[i], P[i]//10
        old = Counter(values)
        width = len(P)+1
        scores = []
        for z in range(p):
            cell = Counter(values[(z-1) % p::p])
            delta = [p*cell[k]-old[k] for k in range(width)]
            scores.append((sum(x*x for x in delta), z, delta))
        total = sum(v for v, _, _ in scores)
        for v, z, delta in sorted(scores)[:m]:
            check((p-m+1)*v <= total, "cuantil vectorial")
            nxt = [d+(x % p == z) for x, d in enumerate(values, 1)]
            new = Counter(nxt)
            check(all(p*new[k] == (p-1)*old[k]+old[k-1]
                      +(delta[k-1] if k else 0)-delta[k] for k in range(width)),
                  "recurrencia de la distribución")
            visit(order[1:], nxt, active | {(i, z)})

    for order in permutations(range(len(P))):
        visit(order, [0]*N, set())
    return count


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    count = channel(parser.parse_args().self_test)
    leaves, actors, matches = queries()
    tested, hit = approximation()
    print(f"CONTROL_OK canal={count} progresiones={sieve()} sin_centro={missing_center()} "
          f"particiones={ledger()} extremos={constants()} sondas={probe()} "
          f"hojas={leaves} jugadores={actors} marcas={matches} "
          f"ley={vector_policy()} referencia={tested} aciertos={hit} "
          f"propuesta>{two_priorities()}")


if __name__ == "__main__":
    main()
