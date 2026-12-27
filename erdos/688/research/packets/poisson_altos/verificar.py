"""Contrastes finitos exactos del argumento de B-163. Solo biblioteca estándar."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, gcd, isqrt, prod
import sys


def need(test, *msg):
    if not test:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


@lru_cache(None)
def divisors(n):
    return tuple(i for i in range(1, n + 1) if n % i == 0)


@lru_cache(None)
def mobius(q):
    ps = [d for d in divisors(q) if prime(d)]
    return (-1) ** len(ps) if prod(ps) == q else 0


@lru_cache(None)
def phi(d):
    return sum(gcd(j, d) == 1 for j in range(1, d + 1))


@lru_cache(None)
def ramanujan(q, x):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, x)))


def progressions():
    cases = 0
    for length in (11, 23, 49, 80, 121):
        cap = isqrt(length)
        harmonic = sum(Q(1, i) for i in range(1, cap + 1))
        for d in range(1, 14):
            qs = [q for q in range(1, cap + 1) if mobius(q) and gcd(q, d) == 1]
            middle = sum(Q(1, i) for i in range(1, cap + 1) if gcd(i, d) == 1)
            need(sum(Q(1, phi(q)) for q in qs) >= middle >= Q(phi(d), d) * harmonic,
                 "parte coprima", d, cap)
            for r in range(1, d + 1):
                if gcd(r, d) != 1:
                    continue
                chosen = [u for u in range(1, length + 1)
                          if r + d * u > cap and prime(r + d * u)]
                count = len(chosen)
                energy = 0
                for q in qs:
                    zero = next(i for i in range(q) if (r + d*i) % q == 0)
                    a = sum(ramanujan(q, u-zero) for u in chosen)
                    b = sum(ramanujan(q, u-w) for u in chosen for w in chosen)
                    need(a == count * mobius(q) and b * phi(q) >= count**2,
                         "sumas primitivas", d, q, r, a, b)
                    energy += b
                    cases += 1
                need(energy <= 14 * length * count, "criba en la progresión", d, r)
    return cases


def arcs():
    checked = 0
    branches = [0, 0]
    for n in (27, 49, 75, 121):
        primes = tuple(p for p in range(isqrt(n)+1, n) if prime(p))
        # Para el peso máximo basta el extremo de algún arco cerrado.
        centers = {(Q(j, p) + Q(sign, n)) % 1 for p in primes
                   for j in range(1, p) for sign in (-1, 1)}
        centers.add(Q(0))
        for t in centers:
            a, b = t.numerator, t.denominator
            e0, h, d = min((abs(k*a - z*b), z, k) for k in range(1, isqrt(n)+1)
                           for z in ((k*a)//b, (k*a)//b + 1) if gcd(k, z) == 1)
            need(n*e0**2 <= 4*b**2, "aproximación corta", n, t, h, d)
            # lam y e llevan un factor b para evitar divisiones.
            e = d*a - h*b
            lam = max(d*b, n*abs(e))
            branches[lam > d*b] += 1
            buckets = defaultdict(list)
            for p in primes:
                j0 = p*a//b
                for j in (j0, j0+1):
                    if j % p == 0 or n*abs(j*b-p*a) > p*b:
                        continue
                    v = d*j-h*p
                    scale = isqrt(n)
                    while p > 2*scale:
                        scale *= 2
                    need(v != 0 and gcd(v, d) == 1 and n*b*abs(v) <= 4*lam*scale,
                         "determinante", p, v, d, t)
                    need(n*abs(v*b-p*e) <= 2*d*scale*b, "intervalo", t, v, p)
                    buckets[scale, v].append(p)
                    checked += 1
            for (scale, v), ps in buckets.items():
                need(len(set(ps)) == len(ps) and len({p % d for p in ps}) == 1,
                     "clase de la progresión", t, v, d)
                need(lam*(max(ps)-min(ps)) <= 4*d*scale*b, "longitud", t, v)
            for v in {v for _, v in buckets}:
                weight = sum(Q(n*b, lam*scale) for scale, w in buckets if v == w)
                need(abs(v)*weight <= 8, "serie geométrica", t, v)
        for d in range(1, isqrt(n)+1):
            pairs = [j*l for l in divisors(d) for j in range(1, n+1) if gcd(j, d) == 1]
            need(len(set(pairs)) == len(pairs) and max(pairs) <= n*d, "inyectividad", n, d)
            need(sum(Q(1, j) for j in divisors(d)) >= Q(d, 2*phi(d)), "divisores", d)
    need(min(branches) > 0, "falta un caso de la longitud", branches)
    return checked, sum(branches)


def representatives(plant):
    # La palabra común omite el símbolo de p y repite el vacío de 19.
    n, p, qs = 33, 17, (7, 11, 13)
    points = tuple(range(1, n+1))
    checks = strict = extra = 0
    for removed, labels in product((0, 1), product(range(4), repeat=3)):
        before = tuple(sum(x % q == z for q, z in zip(qs, labels)) if x != removed else 0
                       for x in points)
        y = [p*sum(before[x-1] for x in points if x % p == z) for z in range(p)]
        word = tuple(zip(qs, labels)) + (None, None)
        for z in range(p):
            observations = []
            for item in word:
                hits = 0 if item is None else sum(
                    x != removed and x % item[0] == item[1] and x % p == z for x in points)
                need(hits <= 1, "intersección de filas altas", item, z)
                observations.append(len(word)*p*hits)
            need(sum(observations) == len(word)*y[z], "media de la palabra", z)
        groups = defaultdict(list)
        for selected in range(p):
            degree = tuple(k + (x % p == selected and x != removed)
                           for k, x in zip(before, points))
            mass = sum(degree)
            groups[48*mass//n].append((sum(k*k for k in degree), selected, mass, degree))
        for profiles in groups.values():
            energy, selected, mass, degree = min(profiles)
            for other, _, total, _ in profiles:
                need(energy <= other and 48*abs(total-mass) <= n, "representante mínimo")
                strict += energy < other
                for z in range(p):
                    actual = p*sum(degree[x-1] for x in points if x % p == z)
                    marked = 6*abs(actual-mass) > n
                    if 3*abs(y[z]-total) > n:
                        if not marked:
                            extra += 1
                        need(marked or (not plant and z == selected),
                             "falta la clase del representante", "p", p, "z", z,
                             "consulta", y[z], "media", total, "completa", actual)
                    checks += 1
    need(extra > 0 and strict > 0, "falta un caso estricto", extra, strict)
    return checks, strict, extra


def omitted_points():
    n, primes = 33, (7, 11, 13, 17)
    points = tuple(range(1, n+1))
    trials = budgets = energies = 0
    for labels in product(range(3), repeat=len(primes)):
        rows = [{x for x in points if x % q == z} for q, z in zip(primes, labels)]
        drops = [set(sorted(row)[:i % 3]) for i, row in enumerate(rows)]
        shared = {1, 21}
        mask = {x for x in points if x % 5 != 2}
        active = [((row - lost) - shared) & mask for row, lost in zip(rows, drops)]
        degree = [sum(x in row for row in active) for x in points]
        # El coste cuenta de nuevo las listas repetidas en la palabra.
        costs = [sum(len(drops[i]) for i in word)
                 for word in product(range(len(primes)), repeat=3)]
        mean = Q(3*sum(map(len, drops)), len(primes))
        need(sum(costs) == mean*len(costs)
             and 2*sum(cost > 2*mean for cost in costs) <= len(costs), "coste de omisiones")
        budgets += len(costs)
        for p in (13, 19, 23):
            square = 0
            for z in range(p):
                target = {x for x in points if x % p == z}
                raw = sum(degree[x-1] for x in target)
                actual = p*raw - sum(degree)
                square += actual*actual
                hits = [len(row & target) if p != q else 0 for row, q in zip(active, primes)]
                suppressed = sum(degree[x-1] for x in target)
                if p in primes:
                    suppressed -= len(active[primes.index(p)] & target)
                need(max(hits) <= 1 and sum(hits) == suppressed, "consulta con omisiones")
                trials += 1
            alternate = sum(u*v*ramanujan(p, x-y) for x, u in enumerate(degree)
                            for y, v in enumerate(degree))
            need(square == p*alternate, "normalización de la criba", p, square, alternate)
            energies += 1
    # El centro común fuerza justo una intersección por pareja.
    high = tuple(q for q in range(isqrt(n)+1, n) if prime(q))
    mass = sum(Q(1, q) for q in high)
    for center in points:
        d = [sum((x-center) % q == 0 for q in high) for x in points]
        need(sum(j >= 2 for j in d) == 1 and max(d) == len(high), "centro común")
        factorial_moment = Q(sum(j*(j-1) for j in d), n)
        need(factorial_moment == Q(len(high)*(len(high)-1), n)
             and factorial_moment > mass*mass, "coste de redondeos sobre la raíz")
    return trials, budgets, energies


def truncated_energy():
    n = 33
    ps = (7, 11, 13, 17, 19, 23, 29, 31)
    points = tuple(range(1, n+1))
    checked = 0
    for centers in product((1, 2), repeat=len(ps)):
        rows = [{x for x in points if (x-t) % p == 0} for p, t in zip(ps, centers)]
        degrees = [sum(x in row for row in rows) for x in points]
        top = sorted(degrees, reverse=True)[isqrt(n):]
        for removed in (set(range(1, 6)), {1, 8, 15, 22, 29}, {2}, set()):
            masses = [len(row & removed) for row in rows]
            need(sum(masses)**2 <= len(ps)*(sum(masses)+len(removed)**2),
                 "pares de posiciones en las filas altas")
            kept = [d for x, d in zip(points, degrees) if x not in removed]
            for t in (1, 2, 4):
                value = sum(d*min(d, t) for d in top)
                drops = sum(d for d in top if d > t)
                need(t*drops + sum(d*d for d in top if d <= t) == value, "borrado directo")
                partial = [d//2 if i % 2 else d for i, d in enumerate(kept)]
                need(value <= sum(d*d for d in partial) + 2*t*(sum(kept)-sum(partial)),
                     "borrado inverso y recorte")
                checked += 1
    return checked


def transmission():
    tests = 0
    for eta in (Q(1, 100), Q(1, 3), Q(9, 10)):
        eps = eta/100
        for t in (eta, 2*eta, 8*eta, Q(6)):
            for center, error, side in product((Q(0), Q(1, 10), Q(2)), (-1, 1), (-1, 1)):
                shifted = center + error*eta/16
                for threshold, limit in ((t/2, t), (t/4, t/2)):
                    y = center + side*threshold
                    if y < 0:
                        continue
                    for a, b in product((-1, 1), repeat=2):
                        observed = y + a*eps*(t+y)
                        other = (observed-b*eps*t)/(1+b*eps)
                        need(abs(other-shifted) <= limit,
                             "transmisión de dos registros", t, center, other)
                        tests += 1
    return tests


def conditional_menus():
    n, ps = 33, (13, 7, 11)  # Deliberadamente fuera de orden.
    points = tuple(range(1, n + 1))
    tests = [tuple(x % 3 == r for x in points) for r in range(3)]
    lists = []
    for f in tests:
        lists.append({p: {z for z in range(p)
                          if 4*abs(p*sum(f[x-1] for x in points if x % p == z)-sum(f)) > n}
                      for p in ps})
    moments = [Q(0) for _ in lists]
    histories = 0
    choices = set()
    for path in product(range(6), repeat=len(ps)):
        prior = 0
        menus = []
        for p, branch in zip(ps, path):
            options = [tuple((i+prior) % p for i in range(j, min(p, 12), 6)) for j in range(6)]
            for z in range(p):
                need(sum(z in menu for menu in options)*p*p <= 13**2,
                     "probabilidad condicional", p, z)
            menus.append(options[branch])
            prior += sum(options[branch])
        for i, marks in enumerate(lists):
            moments[i] += prod(1 + Q(7, p)*bool(set(menu) & marks[p])
                               for p, menu in zip(ps, menus))
        for selection in product(*((None,)+m for m in menus)):
            choices.add(selection)
        histories += 1
    for values, marks in zip(moments, lists):
        bound = prod(1 + Q(7*13**2*len(marks[p]), 6*p**3) for p in ps)
        need(values <= bound*histories, "producto condicionado", values, bound)
    return n, ps, histories, choices


def transitions(n, ps, choices):
    points = tuple(range(1, n+1))
    cases = multiples = 0
    for selection in choices:
        rows = {p: {x for x in points if x % p == z}
                for p, z in zip(ps, selection) if z is not None}
        old = rows.get(7, set())
        block = tuple(p for p in rows if p != 7)
        degree = [sum(x in rows[p] for p in block) for x in points]
        pairs = sum(len(rows[p] & rows[q]) for p in block for q in block if q != p)
        need(sum(j*(j-1) for j in degree) == pairs, "parejas ordenadas")
        mass = sum((Q(1, p) for p in block), Q(0))
        need(mass <= 1, "parámetro de Bernoulli")
        for weight in (0, 1):
            f = [1 if not weight else int(x % 17 == 1)+int(x % 19 == 3) for x in points]
            start = [0]*4
            sigma = [0]*4
            end = [0]*4
            error = 0
            for x, w, j in zip(points, f, degree):
                k = int(x in old)
                start[k] += w
                sigma[k] += w*j
                end[k+j] += w
                if j >= 2:
                    error += 2*w*j
            multiples += error > 0
            discrepancy = sum(abs(r - mass*u) for r, u in zip(sigma, start))
            linear = [u + sigma[i-1] - sigma[i] for i, u in enumerate(start)]
            bernoulli = [(1-mass)*u + mass*start[i-1] for i, u in enumerate(start)]
            need(sum(abs(u-v) for u, v in zip(linear, end)) <= error, "linealización")
            need(sum(abs(u-v) for u, v in zip(bernoulli, end)) <= error + 2*discrepancy,
                 "paso por Bernoulli")
            for levels in (set(), {0}, {1}, {0, 1}):
                mask = {x for x in points if int(x in old) in levels}
                lhs = sum(sigma[k]-mass*start[k] for k in levels)
                rhs = sum(sum(f[x-1] for x in rows[p] & mask)
                          - Q(sum(f[x-1] for x in mask), p) for p in block)
                need(lhs == rhs, "consulta de niveles")
            cases += 1
    need(multiples > 0, "ninguna colisión en la transición")
    return cases, multiples


def threshold():
    def log_interval(x):
        k = 18
        low = 2*sum(x**(2*i+1)/(2*i+1) for i in range(k))
        return low, low + 2*x**(2*k+1)/((2*k+1)*(1-x*x))

    def exponential(x, degree):
        return sum((-x)**i/factorial(i) for i in range(degree+1))

    lo, hi = Q(62107465, 10**9), Q(62107466, 10**9)
    a, b = log_interval(Q(7, 43))  # log(25/18)
    c, d = log_interval(Q(1, 3))   # log(2)
    need(0 < a < b < 1 and 0 < lo < hi < 1, "signos de los factores")
    need((1-a)*exponential(lo, 10) + lo - c < Q(1, 50000)
         < (1-b)*exponential(hi, 9) + hi - d, "intervalo de la raíz")
    lower, upper = Q(21671685, 10**9), Q(21671686, 10**9)
    need(0 < 1-a-c+lower and 0 < 1-b-d+upper and 0 < lower < upper < 1,
         "signos tras omisiones")
    need(exponential(lower, 10)*(1-a-c+lower) < Q(1, 50000)
         < exponential(upper, 9)*(1-b-d+upper), "segunda raíz")
    return lo, hi, lower, upper


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    tests, strict, extra = representatives(bool(sys.argv[1:]))
    arc_tests, centers = arcs()
    progs = progressions()
    dropped, budgets, energies = omitted_points()
    records = transmission()
    truncated = truncated_energy()
    n, ps, histories, choices = conditional_menus()
    steps, repeats = transitions(n, ps, choices)
    left, right, lower, upper = threshold()
    print("CONTROL_OK", f"arcos={centers} determinantes={arc_tests} progresiones={progs}",
          f"consultas={tests} mínimos_estrictos={strict} marcas_extra={extra}",
          f"omisiones={dropped} costes={budgets} energías={energies} transmisiones={records}",
          f"recortes={truncated}",
          f"historias={histories} elecciones={len(choices)} pasos={steps} múltiples={repeats}",
          f"raíces=({left},{right}) ({lower},{upper})")


if __name__ == "__main__":
    main()
