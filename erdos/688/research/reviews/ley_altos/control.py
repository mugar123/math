"""Contrastes racionales de B-167. No requiere el programa del productor."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def log_bounds(r):
    # log r = -log(1-x). El resto se acota por una geométrica.
    x = 1 - 1/r
    check(0 < x < 1, "argumento del logaritmo", r)
    k = 55
    lo = sum(x**j / j for j in range(1, k+1))
    return lo, lo + x**(k+1) / ((k+1)*(1-x))


@lru_cache(None)
def exp_bounds(x):
    # Se invierten cotas de la serie positiva de exp(x).
    check(0 <= x <= 1, "rango exponencial", x)
    total = term = Q(1)
    for j in range(1, 15):
        term *= x/j
        total += term
    tail = (term*x/15) / (1-x/16)
    return 1/(total+tail), 1/total


def constants():
    a, A = log_bounds(Q(25, 18))
    b, B = log_bounds(Q(2))
    c, C = log_bounds(Q(25, 9))
    check(a < A < 1 and b < B < c and a+b <= C and c <= A+B, "logaritmos")
    margins = []
    for i, t in enumerate((62107465, 62107466, 21671685, 21671686)):
        s = Q(t, 10**9)
        e, E = exp_bounds(s)
        if i < 2:
            lo, hi = (1-A)*e + s - B, (1-a)*E + s - b
        else:
            check(0 < 1-C+s and s < b, "signo en (15)", s)
            lo, hi = (1-C+s)*e, (1-c+s)*E
        z = Q(1, 50000)
        margin = (z-hi if i % 2 == 0 else lo-z)
        check(margin*10**12 > (33, 335, 680, 297)[i], "umbral de huecos", i, margin)
        margins.append(margin * 10**12 // 1)
    return tuple(margins)


def words(plant):
    # La misma palabra sirve para muchos perfiles que difieren en la fila de p.
    # En la variante con máscara el único punto activo de p es el indicado.
    n, p = 91, 29
    qs = (11, 13, 17, 19, 23, 31, 37)
    xs = range(1, n+1)
    k = len(qs)+2  # un símbolo por primo salvo p y dos vacíos por el omitido 41
    cases = strict = forward = reverse = 0
    for masked in (True, False):
        cutoff = {1, 2} if masked else set()
        mask = {x for x in xs if not masked or x % 5}
        for residues in product(range(2), repeat=len(qs)):
            rows = [{x for x in xs if x not in cutoff and x % q == z}
                    for q, z in zip(qs, residues)]
            g = {x: sum(x in row for row in rows) for x in xs}
            y = [p*sum(g[x] for x in mask if x % p == z) for z in range(p)]
            # Todos los valores de consulta y las medias se multiplican por n.
            for z in range(p):
                hits = [sum(x % p == z for x in row & mask) for row in rows]
                values = [k*p*h for h in hits]+[0, 0]
                check(max(hits) <= 1 and sum(values) == k*y[z], "palabra", z)
            buckets = defaultdict(list)
            candidates = sorted(mask-cutoff) if masked else range(p)
            base = sum(g[x] for x in mask)
            square = sum(v*v for v in g.values())
            for x in candidates:
                b = x % p
                added = {x} if masked else {w for w in xs if w % p == b}
                m = base+len(added)
                energy = square+len(added)+2*sum(g[w] for w in added)
                buckets[40*m//n].append((energy, b, x, m, len(added)))
            # eta=2/5, epsilon=eta/100. Los umbrales de ida y vuelta son 1/5 y 1/10.
            for profiles in buckets.values():
                e0, b0, _, m0, l0 = min(profiles)
                for energy, b, x, m, length in profiles:
                    check(e0 <= energy and 40*abs(m0-m) < n, "mínimo", b0, b)
                    strict += energy > e0
                    # La mutación elimina del conjunto de excepciones solo la clase real.
                    exceptions = {b0} if plant else {b0, b}
                    for z, suppressed in enumerate(y):
                        actual = suppressed + p*length*(z == b)
                        representative = suppressed + p*l0*(z == b0)
                        marked = 5*abs(representative-m0) > n or z == b0
                        if 5*abs(suppressed-m) > 2*n:
                            check(marked, "transmisión directa", p, z)
                            forward += 1
                        if marked and z != b0 and 10*abs(actual-m) <= n:
                            reverse += 1
                        allowed = z in exceptions or 10*abs(actual-m) > n
                        check(not marked or allowed, "marca fuera de la lista inversa",
                              "n", n, "p", p, "z", z, "representante", b0,
                              "real", b, "punto", x, "consulta", actual,
                              "media", m, "consulta_representante", representative)
                        cases += 1
    check(min(reverse, strict, forward) > 0, "caso no alcanzado")
    return cases, strict, forward, reverse


def encoding():
    # Comparación de índices de subconjuntos, incluida la repetición de filas.
    sizes = [len(range(q, 92, q)) for q in (11, 13, 17, 19, 23)]
    n, k = sum(sizes), len(sizes)
    cases = 0
    for drops in product(*[(0, 1, m//2, m) for m in sizes]):
        d = sum(drops)
        choices = [comb(m, r) for m, r in zip(sizes, drops)]
        bits = [(c-1).bit_length() for c in choices]
        check(prod(choices) <= comb(n, d), "inyección de omisiones")
        if d:
            check(comb(n, d)*d**d <= (3*n)**d, "cota binomial")
        check(2**sum(bits) <= 2**k*prod(choices), "redondeo de índices")
        costs = [sum(bits[i] for i in word) for word in product(range(k), repeat=3)]
        check(sum(costs)*k == len(costs)*3*sum(bits), "coste esperado de índices")
        check(2*sum(c*k > 6*sum(bits) for c in costs) <= len(costs),
              "selección de una palabra barata")
        cases += 1
    return cases


def histories():
    # Cada rama es equiprobable. La oferta siguiente cambia con todo el pasado.
    n = 119
    order = (19, 13, 17, 11)
    masks = (set(range(1, n+1, 3)), set(range(1, 59)), {1, 33, 72})
    lists = [{p: {z for z in range(p)
                  if 10*abs(p*sum(x % p == z for x in mask)-len(mask)) > n}
              for p in order} for mask in masks]
    paths = 0
    selections = set()
    tested = [Q(0)]*len(lists)
    beta = Q(19**2, 4*n)
    for path in product(range(4), repeat=len(order)):
        menus = {}
        h = 0
        for p, branch in zip(order, path):
            options = ((), (h, h+3), (h+1,), (h+2,))
            for z in range(p):
                check(Q(sum(z in v for v in options), 4) <= beta*n/p**2,
                      "inclusión condicional", p, h, z)
            menus[p] = options[branch]
            h = (h + len(menus[p])+sum(menus[p])) % 2
        for i, ls in enumerate(lists):
            tested[i] += prod(1 + Q(11, p)*bool(ls[p].intersection(menus[p]))
                              for p in order)
        # Se enumeran todas las reselecciones tras haber revelado el último menú.
        selections.update(product(*[(None,)+menus[p] for p in sorted(order)]))
        paths += 1
    for ls, observed in zip(lists, tested):
        bound = prod(1 + 11*beta*n*len(ls[p])/p**3 for p in order)
        check(observed <= paths*bound, "momento de las listas", observed, bound)
    return n, sorted(order), paths, selections


def l1_to_poisson(histogram, parameter):
    """Mayorante racional de la norma uno. Ambas medidas tienen la misma masa."""
    low, _ = exp_bounds(parameter)
    atom = low*sum(histogram)
    positive = Q(0)
    for k, value in enumerate(histogram):
        if k:
            atom *= parameter/k
        positive += max(0, value-atom)
    return 2*positive


def convolution(old, new, weight, s):
    # Se trabaja antes de dividir por n, también para masas no unitarias.
    total = sum(weight)
    prev, hits, final = [0, 0], [0, 0], [0]*5
    multiples = 0
    for i, j, w in zip(old, new, weight):
        prev[i] += w
        hits[i] += w*j
        final[i+j] += w
        multiples += w*j*(j >= 2)
    discrepancies = [h-s*v for h, v in zip(hits, prev)]
    sup = max(abs(sum(a*z for a, z in zip(chosen, discrepancies)))
              for chosen in product((0, 1), repeat=2))
    norm = sum(map(abs, discrepancies))
    check(norm <= 2*sup, "selección por signos")
    bernoulli = [(1-s)*prev[0], s*prev[0]+(1-s)*prev[1], s*prev[1], 0, 0]
    cost = sum(abs(a-b) for a, b in zip(bernoulli, final))
    check(cost <= 2*(norm+multiples), "paso a Bernoulli", prev, hits, final)
    # Primera etapa con un primo anterior, segunda con hasta tres simultáneos.
    return prev, final, cost+2*total*s*s, multiples


def selections_test(n, primes, selections):
    xs = range(1, n+1)
    count = multi = strict = 0
    for labels in selections:
        rows = {p: {x for x in xs if x % p == z}
                for p, z in zip(primes, labels) if z is not None}
        s = sum((Q(1, p) for p in rows), Q(0))
        d = [sum(x in row for row in rows.values()) for x in xs]
        off_diagonal = sum(len(A & B) for p, A in rows.items()
                           for q, B in rows.items() if p != q)
        mean = Q(sum(d), n)
        energy = Q(sum(u*u for u in d), n)
        check(energy-mean == Q(off_diagonal, n), "parejas ordenadas")
        error = Q(0)
        tails = s/10
        for p, row in rows.items():
            raw = sum(d[x-1]-1 for x in row)
            deviation = abs(Q(p*raw, n)-mean)
            error += deviation/p
            t = Q(1, 10)
            while t < deviation:
                tails += 2*t/p
                t *= 2
        check(abs(energy-(1+s)*mean) <= error <= tails, "colas diádicas")
        delta = error/(1+energy)
        if delta < Q(1, 2):
            check(energy <= ((1+s)*mean+delta)/(1-delta), "absorción")
            strict += 1
        check(sum(max(0, j-1) for j in d) == sum(d)-n+d.count(0), "pérdida")
        old = [int(x in rows.get(11, ())) for x in xs]
        new = [j-i for i, j in zip(old, d)]
        t = Q(int(11 in rows), 11)
        h = sum((p*z for p, z in zip(primes, labels) if z is not None))
        low = [int(x % 3 == h % 3)+int(x % 5 == h % 5) for x in xs]
        # Se eligen H y el peso después de fijar la selección entera.
        f = [sum((x-h) % q == 0 and x != 1+(h+q) % n for q in (23, 29, 31))
             if x != 1+h % n else 0 for x in xs]
        for w in ([1]*n, [v*int(u != h % 3) for v, u in zip(f, low)]):
            prev, final, cost, collisions = convolution(old, new, w, s-t)
            first = l1_to_poisson(prev, t)
            check(l1_to_poisson(final, s) <= first+cost,
                  "comparación a Poisson", labels, s)
            # La ley conjunta se recupera eligiendo los niveles por signo para cada k.
            table = [[0]*5 for _ in range(3)]
            for u, j, v in zip(low, d, w):
                table[u][j] += v
            # Una probabilidad racional de referencia permite cotejar la identidad.
            vector = [1-s, s, 0, 0, 0]
            for j in range(5):
                diff = [r[j]-sum(r)*vector[j] for r in table]
                sup = max(abs(sum(a*z for a, z in zip(pick, diff)))
                          for pick in product((0, 1), repeat=3))
                check(sum(map(abs, diff)) <= 2*sup, "signos de la ley conjunta")
            # U es el soporte de las colisiones. Se corta el segundo momento en T=2.
            lhs = sum(v*j*(u >= 2) for v, j, u in zip(w, d, new))
            rhs = 4*sum(u >= 2 for u in new)+sum(j*j for j in d if j > 2)
            check(lhs*lhs <= sum(v*v for v in w)*rhs, "Cauchy en las colisiones")
            multi += collisions > 0
            count += 1
    check(multi and strict, "sin colisiones o absorciones")
    return count, multi, strict


def truncation():
    cases = 0
    for d in combinations_with_replacement(range(6), 6):
        for t in (Q(1), Q(5, 2), Q(4)):
            cap = [u*min(u, t) for u in d]
            best = sum(cap[:-2])
            # Oráculo exhaustivo sobre las posiciones retiradas y los grados restantes.
            # El mínimo sobre las omisiones individuales se separa por coordenadas.
            costs = [min(v*v+2*t*(u-v) for v in range(u+1)) for u in d]
            minimum = min(sum(w for w, flag in zip(costs, r) if not flag)
                          for r in product((0, 1), repeat=6) if sum(r) <= 2)
            check(best <= minimum, "recorte inverso", d, t)
            kept = [v for v in d[:-2] if v <= t]
            deleted = sum(v for v in d[:-2] if v > t)
            check(best == sum(v*v for v in kept)+t*deleted, "recorte directo")
            cases += 1
    return cases


def centers():
    n = 67
    ps = (11, 13, 17, 19, 23)
    xs = range(1, n+1)
    s = sum(Q(1, p) for p in ps)
    union, degrees = [], []
    for c in xs:
        d = [sum((x-c) % p == 0 for p in ps) for x in xs]
        check(d[c-1] == len(ps) and sum(k*(k-1) for k in d) == len(ps)*(len(ps)-1),
              "solapamiento fuera del centro", c)
        union.append({x for x, k in zip(xs, d) if k})
        degrees.append(d)
    states = 0
    for b, a in product(range(7), range(5)):
        alive = {x for x in xs if x % 7 != b and x % 5 != a}
        incidences = sum(sum(d[x-1] for x in alive) for d in degrees)
        covered = sum(len(U & alive) for U in union)
        check(incidences-covered == len(alive)*(len(ps)-1), "exceso en el centro")
        check(abs(Q(incidences, n)-s*len(alive)) <= Q(len(ps)*len(alive), n),
              "promedio por centro")
        check(max(len(U & alive) for U in union) >= s*len(alive)-2*len(ps),
              "existencia de centro")
        states += 1
    return states


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    cases, strict, forward, reverse = words(bool(sys.argv[1:]))
    n, primes, paths, selections = histories()
    tested, multi, absorbed = selections_test(n, primes, selections)
    caps, common, limits = truncation(), centers(), constants()
    print("CONTROL_OK", f"consultas={cases} mínimos_estrictos={strict}",
          f"directas={forward} excepciones_reales={reverse} índices={encoding()}",
          f"historias={paths}",
          f"selecciones={len(selections)} pasos={tested} múltiples={multi}",
          f"absorciones={absorbed} recortes={caps} supervivientes={common}",
          f"márgenes_1e-12={limits}")


if __name__ == "__main__":
    main()
