"""B-205. Cálculo exacto por subconjuntos de nodos, sin módulos del proyecto."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import isqrt, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def squared_norm(mass, p):
    return sum((w*p(d)**2 for d, w in mass.items()), F())


def optimum(mass, k, count):
    """Polinomio normalizado en cero por promedio de interpolantes."""
    nodes = sorted(d for d in mass if mass[d])
    check(k >= 1 and all(d >= 2 and mass[d] > 0 for d in nodes), "soporte")
    if len(nodes) <= k:
        def vanish(x):
            return prod((1-F(x, d) for d in nodes), start=F(1))

        check(squared_norm(mass, vanish) == 0, "raíces en todo el soporte")
        count["interpolados"] += 1
        return vanish

    def volume(t):
        return prod(mass[d] for d in t)*prod((a-b)**2 for a, b in combinations(t, 2))

    weights = {t: volume(t)*prod(t)**2 for t in combinations(nodes, k)}
    denom = sum(weights.values())
    numer = sum(volume(t) for t in combinations(nodes, k+1))

    def native(x, t):
        return F(prod(d-x for d in t), prod(t))

    @cache
    def p(x):
        return sum(w*native(x, t) for t, w in weights.items())/denom

    check(p(0) == 1, "normalización")
    for j in range(1, k+1):
        check(sum(mass[d]*p(d)*d**j for d in nodes) == 0, "ortogonalidad", j)
    nz = [p(d) for d in nodes if p(d)]
    check(sum(v*u < 0 for v, u in zip(nz, nz[1:])) == k, "raíces admisibles", k)
    value = squared_norm(mass, p)
    check(value == numer/denom > 0, "cociente de volúmenes")
    costs = {t: sum(mass[d]*native(d, t)**2 for d in nodes) for t in weights}
    check(sum(w*costs[t] for t, w in weights.items()) == (k+1)*numer,
          "media de interpolantes")
    check(value <= min(costs.values()) <= (k+1)*value, "mejor soporte")
    count["volúmenes"] += 1
    return p


def split_mutant(mutant, count):
    # La media en 16 topes debe respetar la cota usando UNA raíz en la celda.
    base = {2: F(1), 32: F(1)}
    k, r = 1, 16
    cells = [{d: w} for d, w in base.items()] if mutant else [base]
    psi = sum(squared_norm(c, optimum(c, k, count)) for c in cells)
    bound = psi+F(4, r)*sum(base.values())
    damped = F()
    for j in range(r):
        s = 1-F(1, 1024 << j)
        m = {d: w*s**d for d, w in base.items()}
        t = sum(w*d for d, w in m.items())/sum(w*d*d for d, w in m.items())
        damped += sum(w*(1-t*d)**2 for d, w in m.items())/r
    check(damped <= bound, "una raíz por grado en la celda (2,32)",
          "mínimo_medio_milésimas", int(1000*damped), "tope", bound)
    check(psi == F(225, 257) and F(1, 2) < damped < psi, "mutante sin separación")
    count["mínimo_milésimas"] = int(1000*damped)


def geometric(count):
    # Recurrencia de la suma de potencias, independiente de la fórmula de G.
    for rate in (F(1), F(1, 2), F(1, 3), F(7, 11), F(1, 7), F(1, 32), F(1, 256)):
        sums = Counter()
        for j in range(16):
            sigma = rate/2**j
            s, top = 1-sigma, 1-sigma/2
            g, gt, pj, pt, derivative = F(), F(), F(1), F(1), F()
            for d in range(130):
                a = g-int(d > 0)-max(d-1, 0)*pj
                check(a == sigma*derivative, "suma triangular", d, sigma)
                check(0 <= a <= 2*(gt-g), "mayorante telescópico", d, sigma)
                if d > 1:
                    x = d*sigma
                    upper = min(x/2, 2/x)
                    check(a <= (d-1)*upper, "envolvente", d, sigma)
                    count["igual_dos"] += int(x == 2)
                    sums[d, 0] += upper
                    sums[d, 1] += a/(d-1)
                else:
                    check(a == 0, "grado cero o uno")
                derivative += d*pj
                g, gt, pj, pt = g+pj, gt+pt, pj*s, pt*top
                count["geométricos"] += 1
        for d in range(2, 130):
            check(sums[d, 0] <= 4 and sums[d, 1] <= 2, "suma sobre los topes", d, rate)


def cell(rows, threshold, k, r, count):
    # Cada entrada contiene grado, tasa original y masa (con el factor d-1).
    low = Counter()
    q = F()
    for d, rate, mass in rows:
        check(0 < rate < 1 and mass >= 0 and (d >= 2 or not mass), "entrada")
        q += mass
        if d*rate < threshold:
            low[d] += mass
        elif mass:
            count["altos"] += 1
            count["igual_umbral"] += int(d*rate == threshold)
    base = optimum(low, k, count)
    psi = squared_norm(low, base)
    check((psi == 0) == (sum(w > 0 for w in low.values()) <= k), "grados distintos")
    count["celdas"] += 1
    count["anulados"] += int(psi == 0 and q > 0)
    count["positivos"] += int(psi > 0)
    total = tails = budget = F()
    for j in range(r):
        damped = Counter()
        a = tail = F()
        table = []
        for d, rate, mass in rows:
            if not mass:
                continue
            sigma = rate/2**j
            sd = (1-sigma)**d
            g = (1-sd)/sigma
            a += mass*((g-1)/(d-1)-sd)
            damped[d] += mass*sd
            table.append((d, mass, g, sd))
            if rate*d >= threshold:
                tail += mass*sd*d**(2*k)
                count["cambio_umbral"] += int(sigma*d < threshold)
        opt = optimum(damped, k, count)
        best = squared_norm(damped, opt)
        fixed = squared_norm(damped, base)
        check(best <= fixed <= psi+tail, "parámetros comunes", j, k)
        count["óptimos_distintos"] += int(best < fixed)
        gain = sum((m*((d-g)/(d-1)+sd*(1-opt(d)**2))
                    for d, m, g, sd in table), F())
        check(0 <= q-gain == a+best <= q, "defecto de (R2)")
        total += q-gain
        tails += tail
        budget += a
        count["topes"] += 1
    check(0 <= budget <= 2*q, "coste medio de A")
    check(total <= r*psi+2*q+tails <= r*psi+4*q+tails, "promedio de (R2)")
    return psi


def profiles(count):
    # Una misma celda puede contener el mismo grado en bloques de tasas distintas.
    scenarios = [
        [],
        [(0, 0, 0), (1, 2, 0), (99, 1, 0)],
        [(2, 0, 1), (2, 2, 1), (64, 1, 1), (128, 2, 3)],
        [(2, 0, 1), (3, 0, 2), (7, 1, 1), (13, 1, 1), (32, 2, 4), (64, 2, 3)],
        [(4, 0, 3), (16, 1, 5), (16, 2, 1), (32, 2, 1), (127, 2, 1)]
    ]
    for raw, cut, k in product(scenarios, (F(1), F(2), F(4), F(32)), (1, 2, 3)):
        rows = [(d, F(2**i, 32), F(m, 16)) for d, i, m in raw]
        cell(rows, cut, k, 6, count)


def arithmetic(count):
    # Tres bloques, uno de ellos truncado. Cantidades espaciales multiplicadas por n.
    n, lower, limit = 2**24, 2**13, 9*2**12
    c = {8209: 2, 16411: 1, 16417: 3, 32771: 1, 32779: 4, 32783: 5}

    def prime(p):
        return all(p % j for j in range(2, isqrt(p)+1))

    free = [p for p in range(max(c)+1, limit+1) if prime(p)]
    centers = [1]*64+[2]*10+[3]*2+[4]*4+[5]*8
    check(n < lower**2 and limit**5 <= n*lower**4, "banda a dos raíces")
    check(all(prime(p) and lower < p <= limit for p in c) and len(free) >= len(centers),
          "etiquetas")
    b = dict(zip(free, centers))
    degree = Counter(x for p, z in b.items() for x in range(z, n+1, p))
    check(sum(degree.values()) == sum(1+(n-z)//p for p, z in b.items()), "pisos")
    hits = {p: set(range(z, n+1, p)) for p, z in c.items()}
    blocks = [tuple(p for p in c if lower << i < p <= lower << (i+1)) for i in range(3)]
    masses = [sum(F(1, p) for p in block) for block in blocks]
    w = [prod((1+s for s in masses[:i]), start=F(1)) for i in range(4)]
    owner = {}
    u = [len(degree)]
    for i, block in enumerate(blocks):
        for p in block:
            for x in hits[p] & degree.keys():
                owner.setdefault(x, (i, p))
        u.append(len(degree)-len(owner))
    repeated = {x: degree[x] for x in owner if degree[x] >= 2}
    check(repeated == dict(Counter(centers)), "centros", repeated)
    direct = sum(F(1, p) for _, q in owner.values() for p in c if p < q)
    m0 = sum(s*(u[i+1]-u[-1]) for i, s in enumerate(masses))
    debt = [(1+s)*u[i+1]-u[i] for i, s in enumerate(masses)]
    check(0 < direct-m0 <= n*max(masses), "pares en un bloque")
    check(m0 == (w[-1]-1-sum(masses))*u[-1]-sum((w[i]-1)*d for i, d in enumerate(debt)),
          "doble suma de las deudas")
    q = [sum(degree[x]-1 for x, (j, _) in owner.items() if j == i) for i in range(3)]
    check(q == [9, 64, 10], "carga por bloque")
    weighted = sum((w[i]-1)*q[i] for i in range(3))
    suffix = F()
    # Omitimos dos bloques solo en la concentración simulada. F, Q y el
    # prefijo antes del tercer bloque deben conservar la carga del segundo.
    for j in (1, 2):
        before = set().union(*(hits[p] for block in blocks[:j] for p in block))
        tail = set().union(*(hits[p] for block in blocks[j:] for p in block))
        excess = sum(degree[x]-1 for x in (tail-before) & degree.keys())
        check(excess == sum(q[j:]), "máscara al cortar", j)
        if j == 2:
            raw = sum(degree[x]-1 for x in tail & degree.keys())
            check(raw-excess == 63, "el prefijo retira el centro de grado 64")
            count["recobros_erróneos"] = raw-excess
        suffix += (w[j]-w[j-1])*excess
    check(suffix == weighted > (w[2]-1)*q[2] > 0, "pesos con omisión")
    count["primeros"] = len(owner)
    count["intrabloque"] = sum(p < r for i, r in owner.values() for p in blocks[i])
    # Sustitución racional de L² por 300. Con L real y esta sustitución
    # todos los grados quedan bajo el umbral. La otra barrera es sintética.
    for cut12, cut23, k in product((False, True), (False, True), (1, 2)):
        head = [0, int(cut12), 2 if cut23 else int(cut12)]
        for mod in (1, 3):
            groups = defaultdict(list)
            for x, d in repeated.items():
                i = owner[x][0]
                key = (head[i], x % mod if head[i] else 0)
                rate = F(lower << i, limit*300)
                groups[key].append((d, rate, (w[i]-1)*(d-1)))
            for threshold in (F(300), F(1, 64)):
                psis = [cell(rows, threshold, k, 5, count) for rows in groups.values()]
                if threshold == 300 and not cut12 and not cut23:
                    check(sum(psis) > 0, "los cuatro grados de peso positivo")
                count["agrupaciones"] += 1


def separated(count):
    # Medida sobre incidencias de B-195, ya con el factor (d-1)/d.
    for k in range(1, 6):
        prior = F()
        for h in (8, 16, 64, 256, 2**16):
            nodes = tuple(h**j for j in range(1, k+2))
            mass = {d: F(d-1, d)*F(h-k if j == 0 else 1, h) for j, d in enumerate(nodes)}
            best = squared_norm(mass, optimum(mass, k, count))
            lagrange = [prod(F(e, e-d) for e in nodes if d != e) for d in nodes]
            dual = sum(c*c/mass[d] for d, c in zip(nodes, lagrange))
            check(1 == best*dual and prior < best < sum(mass.values()) < 1,
                  "k+1 escalas", k, h)
            short = {d: mass[d] for d in nodes[:-1]}
            check(squared_norm(short, optimum(short, k, count)) == 0, "sin la última escala")
            prior = best
            count["escalas"] += 1
        check(prior > F(999, 1000), "defecto persistente", k)
        count[f"milésimas_k{k}"] = int(1000*prior)


def limits(count):
    # log 2 entre 2/3 y 7/10. Las cotas son racionales, sin construir n.
    for k, r, t in product(range(1, 6), (1, 2, 3, 8, 16, 32), (16, 32, 64)):
        power = max(3, 2*k+1, 4*k-3)
        m = 5*power*2**r*t**10
        # n=2^m, a=3/5 y b=delta*, N=2^(mb+m/t), V=2^((m+1)/t²).
        b_exp = F(3*m, 5)+F(2*m, 5*power)
        v_exp = F(m+1, t*t)
        ell = t**8
        lo, hi = F(2*(m+1), 3), F(7*(m+1), 10)
        check(lo > 2*ell and b_exp*power == m+F(3*m, 5)*(power-1), "parámetros")
        highest = b_exp+F(m, t)+r-1
        check(highest+2*v_exp <= m, "admisión de todos los topes")
        check(2*k*hi-lo**2/2**(r-1) <= -lo, "cola para r fijo")
        count["fronteras"] += 1
        if r <= 8:
            factor = (4*k+2)*2**(r-1)
            check(factor*t**4 < ell < lo and (4*k+2)*t**4*lo > 1, "tasas de filas")
            count["tasas_filas"] += 1
    # Con r creciente no se obtiene la cola de la misma manera, ni siquiera
    # manteniendo todos los topes en la banda de (R3).
    for z in (16, 32, 64, 128):
        m, j0 = 2**z, 7+2*z
        rate, d, r = F(1, 64*m*m), 4096*m**4, 2*j0
        # n=2^(8m), a=9/16, b=11/16, último bloque P=n^b/2.
        # N=n^b * 32m²/L². R=3 da un margen en el exponente de 1/48.
        check(2*rate < (4*m)**2 < (F(7, 10)*(8*m+1))**2 < 32*m*m < rate*d
              and d.bit_length() <= 8*m and 48*r < 8*m, "posición del corte")
        check(d*rate/2**j0 == F(1, 2), "Bernoulli en la mitad final")
        undamped = F((d-2)**2, d*d+4)
        lower = undamped/4
        check(lower > F(1, 8) > F(8, r), "demasiados topes", m)
        count["excesos_r"] += 1


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    count = Counter()
    split_mutant(parser.parse_args().self_test, count)
    geometric(count)
    profiles(count)
    arithmetic(count)
    separated(count)
    limits(count)
    for key in ("igual_dos", "cambio_umbral", "igual_umbral", "altos", "óptimos_distintos",
                "positivos", "anulados", "volúmenes", "recobros_erróneos", "intrabloque"):
        check(count[key] > 0, "sin prueba de", key)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in sorted(count.items())))


if __name__ == "__main__":
    main()
