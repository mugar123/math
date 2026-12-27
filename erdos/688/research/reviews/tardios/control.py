"""B-195. Ensayos independientes con enteros y fracciones, sin importar otros controles."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt, prod

ETA = Q(1, 40)
THETA = Q(1, 8)


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def row(n, q, x):
    return set(range(x % q or q, n+1, q))


def g(d, rate):
    return (1-(1-rate)**d)/rate


def y(d, rate, t):
    return g(d, rate)-(1-ETA)*(1-rate)**d*(d-1)*(1-(1-t*d)**2)


def first_outside(mutant, count):
    # Dos primeros aciertos. La segunda etiqueta vuelve a tocar el primero.
    n = 1369
    primes = [q for q in range(700, n)
              if all(q % j for j in range(2, isqrt(q)+1))][:66]
    d = Counter(x for i, q in enumerate(primes) for x in row(n, q, 1 if i < 64 else 44))
    first, later = row(n, 41, 1), row(n, 43, 1)
    inside = later - first
    check(first & later == {1} and {x: d[x] for x in first | later if d[x]} == {1: 64, 44: 2},
          "configuración adversaria")
    rate = Q(1, 1024)
    b = {x: (1-rate)**d[x]*max(0, d[x]-1) for x in first | later}
    a = sum(b[x]*d[x] for x in inside)
    full = sum(b[x]*d[x]**2 for x in first | later)
    partial = sum(b[x]*d[x]**2 for x in inside)
    t = min(Q(1, 2), a/(partial if mutant else full))
    # Solo el tercer muestreo de B-180 ya obliga a este coste en el punto 1.
    floor = ETA*THETA*(1-THETA)*y(d[1], rate, t)
    budget = 4*ETA*sum(d.values())
    check(floor <= budget, "segundo acierto con primera etiqueta fuera de P",
          "p", 43, "grado", d[1], "t", t, "coste_mínimo_entero", int(floor),
          "presupuesto", budget)
    check(t*t*full <= t*a <= sum(b.values()), "denominador completo")
    check(a/partial == Q(1, 2) and partial < full and full/4 > sum(b.values()),
          "el recorte no discrimina")
    count["coste_recortado"] = int(ETA*THETA*(1-THETA)*y(d[1], rate, a/partial))
    count["coste_completo_milésimas"] = int(1000*floor)


def linear(fall, slope, const):
    # (a d + b) en la base de factoriales decrecientes.
    out = [Q(0)]*(len(fall)+1)
    for j, c in enumerate(fall):
        out[j] += (const+slope*j)*c
        out[j+1] += slope*c
    return out


def estimator(count):
    choices = [(Q(1, 2),), (Q(1, 103),), (Q(0), Q(1, 9)),
               (Q(1), Q(1, 8)), (Q(1, 128), Q(1), Q(1, 2)),
               (Q(1, 3), Q(1, 5), Q(1, 7), Q(1))]
    for roots, rate in product(choices, (Q(1, 9), Q(1, 63), Q(1, 256))):
        k, r = len(roots), 1-rate
        c = [Q(-1)]
        for t in roots*2:
            c = linear(c, -t, 1)
        c[0] += 1
        c = linear(c, 1, -1)
        check(c[:2] == [0, 0], "constante y lineal", c)
        if k == 1:
            t = roots[0]
            check(c[2:] == [2*t*(1-t), -t*t], "cúbica")
        for d in (0, 1, 2, 3, 5, 6, 8, 11, 23, 57, 103, 128, 256, 511):
            # Se agrupan todas las cuentas grandes en un solo átomo.
            rest = 1-r**d
            mean = absolute = square = Q(0)
            for j in range(1, min(d+1, len(c))):
                mass = comb(d, j)*rate**j*r**(d-j)
                observed = 1/rate-(1-ETA)*factorial(j)*(r/rate)**j*c[j]
                rest -= mass
                mean += mass*observed
                absolute += mass*abs(observed)
                square += mass*observed**2
                count["signos_negativos"] += int(observed < 0)
            check(rest >= 0, "probabilidad restante")
            mean += rest/rate
            absolute += rest/rate
            square += rest/rate**2
            val = prod(1-t*d for t in roots)
            expected = g(d, rate)-(1-ETA)*r**d*(d-1)*(1-val**2)
            check(mean == expected and mean >= max(int(d > 0), ETA*g(d, rate)),
                  "media", d, roots)
            check(mean**2 <= square, "segundo momento inferior")
            if k == 1:
                h = 1/rate+t*t/rate**3
                check(absolute*ETA <= 30*mean and square*ETA <= 180*h*mean, "(8)", d)
                count["cúbicas"] += 1
            else:
                near = any(Q(1, 2) < d*root < 2 for root in roots)
                if d >= 2:
                    count["cerca" if near else "lejos"] += 1
                power = max(2*k+1, 4*k-3)
                # Cociente exacto para los casos finitos, con un tope de ensayo.
                check(square*ETA*rate**power <= factorial(2*k+1)**2*mean,
                      "escala del segundo momento", d, roots, rate)
                if near:
                    check(d*d*abs(c[-1]) <= 4 and d*abs(c[-2]) <= 10*k*k,
                          "dos términos superiores", d, c)
                count["polinomios"] += 1
            if d >= 1:
                check(2*(d-g(d, rate)) >= (d-1)*(1-r**d), "convexidad")


def conditional(count):
    # e^ell=4/3 con beta=9/16. La oferta 29 se intercala fuera del bloque.
    n, lower, beta, fan = 121, 12, Q(9, 16), 16
    order = (19, 29, 13, 17)
    grid = (13, 17, 19)
    marks = {p: {0, p-1} for p in grid}
    all_options = {}
    for p in order:
        for state in range(p):
            menus = [tuple((state+i) % p for i in range(j, p, fan)) for j in range(fan)]
            for z in range(p):
                check(sum(z in menu for menu in menus)*p*p <= beta*n*fan,
                      "inclusión condicionada", p, z)
            all_options[p, state] = menus
    total = chosen = 0
    variants = set()
    for path in product(range(fan), repeat=len(order)):
        value = selected = 1
        state = 0
        for p, branch in zip(order, path):
            options = all_options[p, state % p]
            menu = options[branch]
            state += sum(menu)+len(menu)
            if p not in grid:
                continue
            if p == 17:
                variants.add(sum(bool(marks[p].intersection(m))
                                 for m in options))
            value *= 3*p+lower*bool(marks[p].intersection(menu))
            selected *= 3*p+lower*bool(menu)
        total += value
        chosen += selected
        count["historias"] += 1
    check(variants == {1, 2}, "dependencia ausente")
    bound = prod(3*p+lower*beta*n*len(marks[p])/(p*p) for p in grid)
    check(total <= fan**len(order)*bound < chosen, "lista retrospectiva")
    # Una sola clase por un centro aleatorio puede respetar las marginales,
    # pero dos clases observadas determinan la tercera.
    for p in grid:
        check(max(len(row(n, p, z)) for z in range(p))*p**2 <= beta*n*n,
              "marginal de prueba")
    for x in range(1, n+1):
        possible = row(n, 19, x) & row(n, 13, x)
        check(possible == {x} and 17**2 > beta*n, "condicional por centro")
        count["centros_condicionales"] += 1


def subsets(items):
    for bits in product((False, True), repeat=len(items)):
        yield tuple(x for x, use in zip(items, bits) if use)


def arithmetic(count):
    # Todas las cantidades espaciales van en puntos, sin dividir por n.
    n = 289
    C = (19, 23, 37, 73)
    B = (79, 83, 89, 97, 101)
    block = {p: next(i for i in range(3) if p <= (36 << i)) for p in C}
    s = tuple(sum(Q(1, p) for p in C if block[p] == i) for i in range(3))
    weights = tuple(prod(1+v for v in s[:i]) for i in range(4))
    rates = (Q(1, 100), Q(1, 50), Q(1, 25))
    all_weights = ((Q(1),)*3, weights[:3])
    cases = [((1,)*4, (1,)*5, None, (0, 0, 1)),
             ((1, 1, 1, 1), (1, 1, 1, 24, 24), 6, (0, 0, 0)),
             ((2, 1, 2, 1), (2, 2, 1, 1, 1), 0, (0, 1, 1)),
             ((0, 4, 5, 6), (19, 4, 5, 6, 6), 2, (0, 0, 1))]
    for rs, zs, low, groups in cases:
        X = {p: row(n, p, a) for p, a in zip(C+B, rs+zs)}
        Y = set(range(1, n+1))
        if low is not None:
            Y -= row(n, 7, low)
        hits = {x: tuple(p for p in C if x in X[p]) for x in Y}
        owner = {x: ps[0] for x, ps in hits.items() if ps}
        final = Y-owner.keys()
        pieces = [X[q] for q in B[1:]]
        pieces += [set(sorted(X[B[0]])[:2]), set(sorted(X[B[0]])[2:])]
        all_ids = tuple(range(len(pieces)))
        D = Counter(x for part in pieces for x in part)
        full = sum(D.values())
        gamma = sum(D[x] for x in D if x not in Y)
        v = len(final & D.keys())
        delta = sum(D[x] for x in final)-v
        Qs = [sum(max(D[x]-1, 0) for x, p in owner.items() if block[p] == i)
              for i in range(3)]
        late = sum(Q(1, p) for x, r in owner.items() if D[x] for p in C if p < r)
        gap = full-(1+sum(s))*v
        data = {}
        for P in subsets(C):
            m = {r: sum((Q(1, p) for p in P if p < r), Q()) for r in C}
            selected_mass = sum((Q(1, p) for p in P), Q())
            diff = []
            for part in pieces:
                next_pay = sum(m[owner[x]]/D[x] for x in part & owner.keys())
                keep = sum(Q(1, D[x]) for x in part & final)
                loss = sum(owner[x] in P for x in part & owner.keys())
                diff.append(selected_mass*keep+next_pay-loss)
            data[P] = diff
        check(sum(data[C]) == gamma+delta+late-gap, "identidad algebraica para C")
        tests = {}
        for ids in subsets(all_ids):
            d = Counter(x for j in ids for x in pieces[j])
            active = owner.keys() & d.keys()
            u = [sum(x in Y and (x not in owner or block[owner[x]] >= i)
                     for x in d) for i in range(4)]
            for P, w in product(data, all_weights):
                bins = {}
                savings = direct = Q(0)
                for x in active:
                    p, a = owner[x], d[x]
                    i = block[p]
                    key = (groups[i], x % 2)
                    z = w[i]*(1-rates[i])**a*(a-1)
                    A, B2 = bins.get(key, (Q(), Q()))
                    if p in P:
                        A += z*a
                        savings += w[i]*(a-g(a, rates[i]))
                        direct += w[i]*a
                    bins[key] = (A, B2+z*a*a)
                t = {key: min(Q(1, 2+3*key[0]), a/b) if b else Q()
                     for key, (a, b) in bins.items()}
                quad = sum((2*t[key]*a-t[key]**2*b for key, (a, b) in bins.items()), Q())
                gain = savings+quad
                check(0 <= gain <= sum(w[block[owner[x]]]*(d[x]-1)
                                       for x in active if owner[x] in P), "ganancia")
                count["mejoras"] += int(quad > 0)
                payments = Counter()
                extra = Q()
                for x in active:
                    i = block[owner[x]]
                    param = t[groups[i], x % 2]
                    for j, p in enumerate(hits[x]):
                        l = block[p]
                        if p not in P:
                            continue
                        if groups[i] != groups[l]:
                            count["reinicios"] += 1
                            continue
                        # Núcleo de ensayo de presupuesto admisible.
                        k = 1+ETA*THETA if not j else ETA*THETA*(1-THETA)**j
                        pay = y(d[x], rates[l], param)
                        payments[p] += k*pay
                        extra += w[l]*(k-int(j == 0))*pay
                        if j and owner[x] not in P:
                            count["primeros_fuera"] += 1
                check(0 <= extra <= 4*ETA*max(w)*sum(d.values()), "sobrantes")
                due = {p: Q(u[block[p]+1], p) for p in P}
                deficit = sum(w[block[p]]*max(Q(), due[p]-payments[p]) for p in P)
                err = deficit+extra+ETA*quad
                left = sum(w[block[p]]*due[p] for p in P)
                check(left+gain <= direct+err, "de (14) a (15)", ids, P)
                count["pruebas"] += 1
                count["con_defecto"] += int(deficit > 0)
                if w == all_weights[0]:
                    same = sum(Q(d[x], D[x]*p) for x in active for p in P
                               if p < owner[x] and block[p] == block[owner[x]])
                    check(same <= max(s)*sum(d.values()), "mismo bloque")
                    check(sum(data[P][j] for j in ids)+gain <= err+same, "(5)", ids, P)
                    tests[ids, P] = (gain, err+same)
                    count["intrabloque"] += int(same > 0)
                elif ids == all_ids and P == C:
                    rhs = full-gamma-delta+sum((w[i]-1)*Qs[i] for i in range(3))
                    check(weights[3]*v+gain <= rhs+err, "(4)")
                    check(left-direct == weights[3]*v-rhs, "telescopado exacto")
        support = [sum(1 for x, p in owner.items() if D[x] and block[p] == i)
                   for i in range(3)]
        debt = [s[i]*(v+sum(support[i+1:]))-support[i] for i in range(3)]
        diagonal = sum(Q(1, p) for x, r in owner.items() if D[x]
                       for p in C if p < r and block[p] == block[r])
        price = (weights[3]-1-sum(s))*v
        check(late == price+diagonal-sum((weights[i]-1)*debt[i] for i in range(3)),
              "identidad de M")
        rhs = price-sum((weights[i]-1)*Qs[i] for i in range(3))
        for j in (1, 2):
            tail = tuple(p for p in C if block[p] >= j)
            gain, err = tests[all_ids, tail]
            check(sum(debt[j:])+gain <= sum(Qs[j:])+err, "deuda final")
            rhs += (weights[j]-weights[j-1])*(gain-err)
            count["colas"] += 1
        check(late >= rhs, "cota por abajo para M")

        # Reiniciar justo en el corte, conservar las celdas y las cotas
        # originales de los parámetros. Todos los aciertos retenidos
        # tienen así su primera etiqueta en la parte seleccionada.
        def suffix_gain(start, z):
            moments = {}
            geometric = Q()
            for x, p in owner.items():
                i, a = block[p], D[x]
                if i < start or not a:
                    continue
                key = (groups[i], x % 2)
                b = z[i]*(a-1)*(1-rates[i])**a
                a1, a2 = moments.get(key, (Q(), Q()))
                moments[key] = (a1+b*a, a2+b*a*a)
                geometric += z[i]*(a-g(a, rates[i]))
            t = {key: min(Q(1, 2+3*key[0]), a/b) if b else Q()
                 for key, (a, b) in moments.items()}
            quad = sum((2*t[key]*a-t[key]**2*b for key, (a, b) in moments.items()), Q())
            return geometric+quad, t, quad

        residual = tuple(w-1 for w in weights[:3])
        weighted = suffix_gain(0, residual)[0]
        aggregate = losses = Q()
        for j in (1, 2):
            tail = tuple(p for p in C if block[p] >= j)
            gain, t, quad = suffix_gain(j, all_weights[0])
            check(gain >= tests[all_ids, tail][0], "separar la celda en el corte")
            payments, extra = Counter(), Q()
            for x, p in owner.items():
                i = block[p]
                if i < j or not D[x]:
                    continue
                param = t[groups[i], x % 2]
                for rank, r in enumerate(hits[x]):
                    l = block[r]
                    if groups[l] != groups[i]:
                        continue
                    value = y(D[x], rates[l], param)
                    spare = ETA*THETA*(1-THETA)**rank*value
                    extra += spare
                    payments[r] += spare+int(rank == 0)*value
            defect = sum(max(Q(), Q(v+sum(support[block[p]+1:]), p)-payments[p])
                         for p in tail)
            err = defect+extra+ETA*quad
            check(sum(debt[j:])+gain <= sum(Qs[j:])+err, "corte con reinicio")
            aggregate += (weights[j]-weights[j-1])*gain
            losses += (weights[j]-weights[j-1])*err
            count["cortes"] += 1
        excess = sum(w*q for w, q in zip(residual, Qs))
        check(0 <= weighted <= aggregate <= excess, "pesos con un cero")
        check(late >= price-excess+aggregate-losses, "minoración tras el corte")
        for P, diff in data.items():
            pos = tuple(j for j in all_ids if diff[j] > 0)
            gain, err = tests[pos, P]
            gain2, err2 = tests[all_ids, tuple(p for p in C if p not in P)]
            check(gamma+delta+late+sum(map(abs, diff))+2*gain+gain2 <= gap+2*err+err2,
                  "(3) con variación")
            count["signos"] += 1


def local_singles(count):
    # Se enumeran todas las clases, también las de longitud no uniforme.
    n, primes = 103, (11, 13, 17)
    cells = (set(range(1, 53)), set(range(53, n+1)))
    for p in primes:
        others = [q for q in primes if q != p]
        total = prod(others)
        marginal = prod(Q(q-1, q) for q in others)
        both = prod(Q(q-2, q) for q in others)
        for z in range(p):
            sets = [cell & row(n, p, z) for cell in cells]
            sums = [0, 0]
            factorial_sums = [0, 0]
            for a, b in product(*(range(q) for q in others)):
                excluded = row(n, others[0], a) | row(n, others[1], b)
                for i, S in enumerate(sets):
                    value = len(S - excluded)
                    sums[i] += value
                    factorial_sums[i] += value*(value-1)
                count["ofertas_locales"] += 1
            for i, S in enumerate(sets):
                mean = Q(sums[i], total)
                second = Q(factorial_sums[i], total)
                check(mean == marginal*len(S) and second == both*len(S)*(len(S)-1),
                      "dos posiciones dentro de una clase")
                check(second < mean*mean and second+mean-mean*mean <= len(S),
                      "varianza de (20)")
                count["varianzas"] += 1


def best_square(k, h):
    # Ley condicionada a etiquetas distintas en dos conjuntos de igual
    # cardinal M, con probabilidades individuales en razón 2:1, f=2/3.
    # Se minimiza sobre todos los polinomios con término constante uno.
    max_degree = h**(k+1)
    M = max_degree**4
    scale = max_degree**2
    moments = [Q()]*(2*k+1)
    for j in range(k+1):
        d = h**(j+1)
        nu = Q(1 if j else h-k, h)
        # Pesos de Y=l proporcionales a 2^l binom(M,l) binom(M,d-l).
        atoms = [comb(M, d)]
        for l in range(1, d+1):
            num = atoms[-1]*2*(M-l+1)*(d-l+1)
            den = l*(M-d+l)
            check(num % den == 0, "pesos condicionales")
            atoms.append(num//den)
        mass = sum(atoms)
        base = (3*M)**d
        check(base*(1-comb(d, 2)*Q(5, 9*M)) <= factorial(d)*mass <= base,
              "pérdida al condicionar")
        weighted = [a*(scale-1)**l*scale**(d-l)*(l-1)
                    for l, a in enumerate(atoms) if l >= 2]
        for t in range(2*k+1):
            moments[t] += nu*Q(sum(weighted), d*mass*scale**d)
            weighted = [a*l for l, a in enumerate(weighted, 2)]
    # Complemento de Schur de la matriz de momentos, sin librerías numéricas.
    mat = [[moments[i+j] for j in range(k+1)] for i in range(k+1)]
    for j in range(k, 0, -1):
        check(mat[j][j] > 0, "pivote de momentos")
        mat = [[mat[l][m] - mat[l][j]*mat[j][m]/mat[j][j] for m in range(j)]
               for l in range(j)]
    best = mat[0][0]
    check(0 < best < moments[0] < Q(2, 3), "mínimo cuadrático")
    return best


def obstruction(count):
    for k, sizes in ((1, (4, 8, 16)), (2, (3, 4, 6, 8))):
        previous = Q()
        for h in sizes:
            value = best_square(k, h)
            check(value > previous, "mínimo del ensayo", k, h)
            previous = value
            count["mínimos"] += 1
        count[f"mínimo_{k}_milésimas"] = int(1000*previous)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count = Counter()
    first_outside(args.self_test, count)
    estimator(count)
    conditional(count)
    arithmetic(count)
    local_singles(count)
    obstruction(count)
    for key in ("primeros_fuera", "reinicios", "intrabloque", "signos_negativos",
                "con_defecto", "mejoras", "cerca", "lejos"):
        check(count[key] > 0, "sin contraste", key)
    print("CONTROL_OK", *(f"{key}={value}" for key, value in sorted(count.items())))


if __name__ == "__main__":
    main()
