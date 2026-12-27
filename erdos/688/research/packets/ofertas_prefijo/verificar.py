"""B-172. Aritmética entera y racional para el juego de ofertas por lotes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def rows(n, p):
    return [sum(1 << x for x in range(z or p, n + 1, p)) for z in range(p)]


def validate_band(n, primes):
    check(all(n**37 < p**100 and p**200 <= n**99 for p in primes),
          "exponentes", n)


def mass(primes):
    return sum((Q(1, p) for p in primes), Q())


def menus(fake):
    n, primes = 185, (7, 11, 13)
    validate_band(n, primes)
    masks = {p: rows(n, p) for p in primes}
    # Cota exacta de los seis mejores choques en módulo 13 tras (7,11).
    p, r, q = primes
    common = set(range(q))
    for a, b in product(masks[p], masks[r]):
        values = [((a | b) & t).bit_count() for t in masks[q]]
        threshold = sorted(values)[-6]
        common.intersection_update(z for z in range(q) if values[z] >= threshold)
    if fake:
        check(len(common) >= 6, "menú común para los 77 prefijos", len(common), 6)
    check(not common, "el menú debe depender del prefijo")
    # Menú centrado. Se recorren también los órdenes y lotes no monótonos.
    count = 0

    def play(batches, covered, excess):
        nonlocal count
        if not batches:
            count += 1
            return
        batch = batches[0]
        offers = []
        cost = Q()
        for p in batch:
            gaps = [(abs(p*(mask & covered).bit_count()-covered.bit_count()), mask)
                    for mask in masks[p]]
            chosen = sorted(gaps)[:p//2]
            radius = chosen[-1][0]
            check((p-len(chosen)+1)*radius**2 <= sum(g*g for g, _ in gaps),
                  "cuantil centrado")
            cost += Q(radius, p)
            offers.append([mask for _, mask in chosen])
        for answer in product(*offers):
            new, loss = covered, excess
            for mask in answer:
                loss += (new & mask).bit_count()
                new |= mask
            hits = sum((covered & mask).bit_count() for mask in answer)
            intra = sum((a & b).bit_count() for i, a in enumerate(answer)
                        for b in answer[:i])
            check(0 <= loss-excess-hits <= intra, "pérdida dentro del lote")
            check(abs(hits-mass(batch)*covered.bit_count()) <= cost,
                  "choque con el prefijo")
            check(intra <= n*mass(batch)**2/2 + comb(len(batch), 2), "redondeo")
            play(batches[1:], new, loss)

    for order in permutations(primes):
        for i, j in product((False, True), repeat=2):
            cuts = [0] + [k for k, cut in enumerate((i, j), 1) if cut] + [3]
            play([order[a:b] for a, b in zip(cuts, cuts[1:])], 0, 0)
    return count


def pair_words():
    # Muestras de dos etiquetas por lista, con reposición. Separamos D=3.
    n, primes, q = 401, (11, 13, 17), 19
    r = mass(primes)
    count = 0

    def project(values):
        return [Q(q, n)*sum(values[z::q]) for z in range(q)]

    for shifts in ((1, 1, 1), (0, 0, 0), (0, 4, 1)):
        active = {x: [p for p, z in zip(primes, shifts) if x % p == z]
                  for x in range(1, n+1)}
        pairs = {x: labels for x, labels in active.items() if len(labels) >= 2}
        g = [0]*(n+1)
        low = [0]*(n+1)
        for x, labels in pairs.items():
            g[x] = len(labels)-1
            low[x] = int(len(labels) == 2)
        w, mu = Q(sum(g), n), Q(sum(low), n)
        tg, tl = project(g), project(low)
        # Al separar D<=2, la cota exacta de cola usa E[D 1_{D>2}].
        check(mu >= w-Q(sum(len(v) for v in pairs.values() if len(v)>2), n),
              "masa ordinaria")
        m, skip = 12, 3
        variation = sorted(abs(t-mu) for t in tl)[-skip-1]
        eg, el = [Q()]*q, [Q()]*q
        total = Q()
        for sample in product(primes, repeat=4):
            weight = 1/(r**4*prod(sample))
            total += weight
            f = [Q()]*(n+1)
            fg, fl = f.copy(), f.copy()
            for x, labels in pairs.items():
                f[x] = r*r/4 * sum(a*b for a in sample[:2] for b in sample[2:]
                                   if a != b and a in labels and b in labels)
                fg[x] = f[x]/len(labels)
                fl[x] = f[x]/2 if len(labels) == 2 else Q()
                check(fg[x] <= f[x]/2, "cociente no observable")
            # Las ofertas solo consultan f, sin el grado ni el recorte.
            score = [v/2 for v in project(f)]
            chosen = sorted(range(q), key=score.__getitem__)[:m]
            pred, trunc = project(fg), project(fl)
            err = max(abs(a-b) for a, b in zip(pred+trunc, tg+tl))
            high = (sum(f)/2-sum(fl))/n
            bound = mu+variation+err+high*Q(q, q-m-skip)
            check(max(score[z] for z in chosen) <= bound, "cuantil de la palabra")
            check(max(tg[z] for z in chosen) <= bound+err, "exceso dominado")
            for z in range(q):
                eg[z] += weight*pred[z]
                el[z] += weight*trunc[z]
            count += 1
        check(total == 1 and eg == tg and el == tl, "estimadores insesgados")
    return count


SCALE = 10**18


def scaled_log(a, b):
    # Dos enteros que encierran SCALE * log(a/b).
    check(a >= b > 0, "dominio del logaritmo")
    y = Q(a-b, a+b)
    y2 = y*y
    z, val = y, Q()
    for j in range(12):
        val += 2*z/(2*j+1)
        z *= y2
    tail = 2*z/(25*(1-y2))
    return (SCALE*val)//1, -((-SCALE*(val+tail))//1)


def query_thresholds():
    # Para d expresado en millonésimas, exp(log(v/d)) es exacta.
    for alpha, left, right in ((Q(9, 10), 407907, 407908),
                               (Q(1), 415573, 415574)):
        coeff = [alpha*(1-alpha)**j for j in range(14)]
        for endpoint in (left, right):
            ratio = Q(495000, endpoint)
            lo, hi = (Q(value, SCALE) for value in scaled_log(495000, endpoint))
            tail = hi*(1-alpha)**len(coeff)
            p_min = prod(1-hi*a for a in coeff)*(1-tail)
            p_max = prod(1-lo*a for a in coeff)
            lower = Q(74, 99)*(1-ratio*p_max)
            upper = Q(74, 99)*(1-ratio*p_min)
            check(0 < lower <= upper, "orden del ahorro")
            check(lower > Q(9, 700) if endpoint == left else upper < Q(9, 700),
                  "extremo del exponente", alpha, endpoint)


def sparse_thresholds():
    def logs(a, b):
        return tuple(Q(v, SCALE) for v in scaled_log(a, b))

    lo, hi = logs(4950, 3700)
    check(hi < Q(3, 10), "margen de masa")
    for lam, d0, margin in ((300, 24, 210), (200, 49, 21730), (50, 49, 21935)):
        d = 4950-lam//2
        tail = logs(4950, d)[1]
        check(2*d+lam == 9900 and d > 3700, "escala de la criba")
        check((lo**2-tail**2)/2-Q(1, d0) > Q(margin, 10**6),
              "pocas tuplas", lam, d0)
    for a, d0, margin in ((3708, 24, 60), (3703, 49, 21710)):
        check(logs(4950, a)[0]**2/2-Q(1, d0) > Q(margin, 10**6),
              "consultas deterministas", a, d0)
    for excess, cut in ((21710, 3600), (21935, 3599)):
        x = 1+Q(excess, 10**6)
        check(sum(x**j/factorial(j) for j in range(13)) > Q(10000, cut),
              "corte condicional", excess, cut)
    base = (3*Q(99, 200)-1)/2
    check(base+Q(2, 300) == Q(299, 1200) and base+Q(3, 300) == Q(101, 400),
          "coste de las listas")
    check(222*Q(3, 10)**3/6 == Q(999, 1000) < 1, "margen de 222")


def certificate():
    # x_j=(2960+j)/8000. El exponente del tamaño de la muestra es 149/1000.
    c = [0]
    rs = [scaled_log(x, 2960) for x in range(2960, 3961)]
    for j in range(1, len(rs)):
        k = min(j-1, (1504-j)//2)
        check(0 <= k < j and 2*(2960+k)+2960+j <= 1298*8, "potencia de muestra")
        if k != j-1:
            check(2*(2961+k)+2960+j > 1298*8, "prefijo máximo")
        lo, hi = rs[k]
        increment = rs[j][0]-rs[j-1][1]
        factor = lo*SCALE-5*hi*hi+9*c[k]*SCALE
        check(increment > 0 and factor >= 0, "signo en la recurrencia", j)
        c.append(c[-1]+increment*factor//SCALE**2)
    s = Q(rs[-1][1], SCALE)
    goal = s-1+Q(74, 99)-Q(9, 700)
    check(Q(c[-1], SCALE) > Q(2585, 100000) > goal+Q(1, 10000),
          "margen de la obstrucción", c[-1])
    check(Q(74, 99) * (Q(2, 7)**2/4)/(1+Q(2, 7)**2/4) > Q(1, 70),
          "margen de prioridades")
    check(Q(74, 99) * (Q(9, 10)*Q(2, 7))**2/2 > Q(9, 700),
          "una prioridad suficiente en 9/10")
    a = Q(9, 10)
    x = Q(2, 7)**2*a*a/(2*(1+a*a))
    check(Q(8, 11)*x/(1+x) > a/70, "dos prioridades y tres consultas")
    return c[-1]


def sieve():
    n, primes = 185, (7, 11, 13)
    count = 0
    # h uniforme, también condicionado en una clase conocida de una prioridad.
    for step in (1, *primes):
        for offset in range(step):
            shifts = range(offset, n, step)
            for selections in product((0, 1), repeat=3):
                menus = {p: {z for z in range(p) if (z*z+z*i) % p < p//2}
                         for i, p in zip(selections, primes) if p != step}
                center = sum(Q(len(m), p*p) for p, m in menus.items())
                moment = sum((sum(Q(1, p) for p, m in menus.items() if h % p in m)
                              - center)**2 for h in shifts)
                energy = sum(Q(len(m)*(p-len(m)), p**4) for p, m in menus.items())
                check(moment <= (len(shifts)+3*max(menus)**2)*energy, "criba dual")
                if step == 1:
                    # Consulta con f=indicador de una unión fija. Las desviaciones
                    # se escalan por n para comprobar los dos usos de Parseval.
                    mask = rows(n, 7)[1] | rows(n, 13)[2]
                    delta = {p: [p*(row & mask).bit_count()-mask.bit_count()
                                 for row in rows(n, p)] for p in menus}
                    v = {p: Q(sum(z*z for z in col), p) for p, col in delta.items()}
                    check(sum(v.values())*n <= (n+3*max(menus)**2)*n*mask.bit_count(),
                          "criba de la prueba")
                    c = sum(Q(delta[p][z], p*p) for p, m in menus.items() for z in m)
                    spread = sum((sum(Q(delta[p][h % p], p) for p, m in menus.items()
                                      if h % p in m) - c)**2 for h in shifts)
                    check(c*c <= sum(v.values())*sum(Q(1, p*p) for p in menus),
                          "centro por módulo")
                    check(spread <= (n+3*max(menus)**2)*sum(v[p]/(p*p) for p in menus),
                          "segundo centrado")
                count += 1
    return count


def probes():
    n, primes = 2401, (19, 23, 29, 31)
    validate_band(n, primes)
    hmax = max(h for h in range(n) if h**50 <= n**37)
    check(hmax < min(a*b for a, b in permutations(primes, 2)), "unicidad CRT")
    masks = {p: rows(n, p) for p in primes}
    # Si todas las clases ajenas juntas no llenan una fila, U identifica las respuestas.
    for p in primes:
        check(sum((n+p*q-1)//(p*q) for q in primes if p != q) < n//p,
              "lectura de la cobertura")
    for p, q in (primes[:2], primes[2:]):
        decoder = {}
        for h in range(hmax):
            union = masks[p][h % p] | masks[q][h % q]
            pair = tuple(next(z for z, row in enumerate(masks[w]) if not row & ~union)
                         for w in (p, q))
            check(pair == (h % p, h % q) and pair not in decoder, "sonda CRT")
            decoder[pair] = h
    width = 2
    failures = 0
    for a, b in product(range(hmax), repeat=2):
        bucket = range(a-a % width, a-a % width+width)
        if any((b-z) % p == 0 for p in primes[2:] for z in bucket):
            failures += 1
            continue
        second = range(b-b % width, b-b % width+width)
        for p in (37, 41):
            forbidden = {h % p for h in (*bucket, *second)}
            check({a % p, b % p} <= forbidden and p-len(forbidden) >= p//2,
                  "menú de bloqueo")
    bound = sum(width*(Q(1, p)+Q(1, hmax)) for p in primes[2:])
    check(0 < Q(failures, hmax**2) <= bound < 1, "probabilidad de fallo")
    return hmax**2, failures


def priority_ledger():
    count = 0
    for alpha in (Q(1, 4), Q(1, 2), Q(9, 10)):
        for policy in product((alpha, (1+alpha)/2, Q(1)), repeat=4):
            r, t = Q(1), []
            for fraction in policy:
                t.append(r*fraction)
                r -= t[-1]
            check(sum(x*x for x in t) >= alpha*(1-r*r)/(2-alpha), "ahorro por prioridad")
            check(sum(t)**2 <= len(t)*sum(x*x for x in t), "coste de unir prioridades")
            for bad in range(4):
                for other in (0, alpha/2, alpha/(2-alpha), 1):
                    r1, values = Q(1), []
                    for k, f in enumerate(policy):
                        values.append(r1*(other if k == bad else f))
                        r1 -= values[-1]
                    check(sum(z*z for z in values) >= alpha/2-alpha*r1*r1/(2-alpha),
                          "un fallo permitido")
            count += 1
    return count


def simulations():
    # Una consulta en cada uno de tres lotes de dos primos. El primo elegido
    # depende de las respuestas previas. En las simulaciones solo se revela
    # el residuo de la prioridad oculta en la consulta adivinada, si existe.
    batches = ((5, 7), (11, 13), (17, 19))
    count = 0

    def run(h, coin, hidden=-1, guess=None):
        used, choices, transcript = [], [], []
        key = 0
        leak = None
        for j, pair in enumerate(batches):
            p = pair[key % 2]
            menu = [z for z in range(p) if (z+2*key+1) % p < p//2]
            if j == guess:
                z = h[hidden] % p
                leak = (p, z)
                answer = z if z in menu else menu[0]
                src = hidden
            else:
                src = next((i for i in range(2) if i != hidden and h[i] % p in menu), 2)
                answer = menu[coin % len(menu)] if src == 2 else h[src] % p
            transcript.append((p, tuple(menu), answer))
            choices.append(answer)
            used.append(src)
            key = sum(choices)
        return tuple(transcript), used, leak

    seen = {}
    for coin, first, second in product((0, 5), range(41), range(41)):
        h = (first, second)
        actual, used, _ = run(h, coin)
        hidden = min(range(2), key=used.count)
        check(used.count(hidden) <= 1, "fuente poco usada")
        guess = used.index(hidden) if hidden in used else None
        for trial in (None, 0, 1, 2):
            path, _, leak = run(h, coin, hidden, trial)
            label = (coin, hidden, h[1-hidden], trial, leak)
            check(seen.setdefault(label, path) == path, "revelación de un residuo")
            if trial == guess:
                check(actual == path, "reconstrucción de la rama adaptativa")
        count += 1
    return count


def decoys():
    # Se interroga en un orden adaptativo que no coincide con los turnos.
    # Las dos primeras respuestas fijan qué consultas tardías se harán.
    def run(bits):
        read = [2, 1+2*bits[2]]
        if bits[read[1]]:
            read.append(0)
        return tuple((j, bits[j]) for j in read)

    branches = Counter()
    count = 0
    for simulated in product(range(2), repeat=5):
        path = run(simulated)
        branches[path] += 1
        queried = {i for i, _ in path}
        kept = 0
        for flags in product(range(2), repeat=5):
            if not all(flags[i] for i in queried):
                continue
            actual = tuple(b if flag else 1-b for b, flag in zip(simulated, flags))
            check(run(actual) == path, "acoplamiento del camino")
            kept += 1
            count += 1
        check(kept == 2**(5-len(queried)), "probabilidad de las marcas")
    for path, size in branches.items():
        check(size == 2**(5-len(path)), "monedas no consultadas")
    return count


def filtered_triples():
    n, hmax = 1409, 173
    primes = (13, 17, 19, 23, 29, 31, 37)
    check(max(primes)**2 < n < min(primes)**3, "rango de ternas")
    a = Q(1, 2)
    gram = 1+Q(3*max(primes)**2, hmax)
    theta = {p: Q(p//2, p) for p in primes}
    checks = cuts = clipped = charged = 0
    for profile in ({p: 1 for p in primes}, {p: p//2 for p in primes},
                    {p: p*p//7 % p for p in primes}):
        columns = {p: sum(1 << h for h in range(hmax)
                          if (profile[p]+h) % p < p//2) for p in primes}
        labels = [[p for p in primes if x % p == profile[p]] for x in range(n+1)]
        raw = [(hits[0], q, l, x) for x, hits in enumerate(labels[1:], 1)
               for q, l in combinations(hits[1:], 2)]
        check(len({t[:3] for t in raw}) == len(raw), "ternas únicas")
        # El coste final se calcula directamente por posición, sin usar el ancla.
        budgets = []
        for h in range(hmax):
            degree = Counter(x for p in primes if columns[p] >> h & 1
                             for x in range((profile[p]+h) % p or p, n+1, p))
            budgets.append(sum(comb(d-1, 2) for d in degree.values()))
        for size in (3, 4, 6):
            low = primes[:size]
            edges = []
            for p, q, l, x in raw:
                if x > n-hmax:
                    continue
                if q not in low:
                    cuts += 1
                elif len(labels[x]) > 2*sum(k in low for k in labels[x]):
                    clipped += 1
                else:
                    edges.append((p, q, l))
            cpq = Counter(t[:2] for t in edges)
            cp = Counter(t[0] for t in edges)
            for (p, q), k in cpq.items():
                check(k <= 2*(2*((n+p*q-1)//(p*q))+size), "coste por pareja")
            for h in range(hmax):
                kept = sum((columns[p] & columns[q] & columns[l]) >> h & 1
                           for p, q, l in edges)
                check(kept <= budgets[h], "cobro de ternas filtradas")
                charged += kept
            for test in ((1 << hmax)-1, columns[primes[0]],
                         sum(1 << j for j in range(0, hmax, 5)), 1):
                def avg(*indices):
                    mask = test
                    for p in indices:
                        mask &= columns[p]
                    return Q(mask.bit_count(), hmax)

                s1 = sum(avg(p) for p in low)
                s2 = sum(avg(p, q) for p in low for q in low)
                true = expected = f1 = f2 = f3 = Q()
                for p, q, l in edges:
                    true += avg(p, q, l)
                    expected += theta[p]*theta[q]*theta[l]*avg()
                    f1 += avg(p, q, l)-theta[l]*avg(p, q)
                    f2 += theta[l]*(avg(p, q)-theta[q]*avg(p))
                    f3 += theta[l]*theta[q]*(avg(p)-theta[p]*avg())
                check(true == expected+f1+f2+f3, "tres sustituciones")
                check(f1*f1 <= gram*a*len(edges)*s2, "primer error condicionado")
                check(f2*f2 <= gram*a**3*sum(v*v for v in cpq.values())*s1,
                      "segundo error condicionado")
                check(f3*f3 <= gram*a**5*sum(v*v for v in cp.values())*avg(),
                      "tercer error condicionado")
                checks += 1
    check(min(cuts, clipped, charged) > 0, "recortes no triviales")
    return checks


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    histories = menus(args.self_test)
    words = pair_words()
    certified = certificate()
    tests, failures = probes()
    query_thresholds()
    sparse_thresholds()
    print(f"CONTROL_OK historias={histories} palabras={words} criba={sieve()} "
          f"sondas={tests} fallos_previstos={failures} prioridades={priority_ledger()} "
          f"simulaciones={simulations()} marcas={decoys()} ternas={filtered_triples()} "
          f"cota_1e18={certified}")


if __name__ == "__main__":
    main()
