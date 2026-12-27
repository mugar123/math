"""B-185. Controles de lectura independientes en aritmética exacta."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def log_bounds(r):
    # log(r) = -log(1-x). La cola se mayora por una serie geométrica.
    x = 1 - 1/r
    check(0 <= x < 1 and isinstance(x, Q), "logaritmo", r)
    low = sum(x**j / j for j in range(1, 151))
    return low, low + x**151 / (151*(1-x))


def exp_minus(t):
    # Invertir dos cotas de exp(t), todas las sumas tienen términos positivos.
    check(0 <= t <= 1 and isinstance(t, Q), "exponencial", t)
    e = term = Q(1)
    for k in range(1, 21):
        term *= t/k
        e += term
    return 1/(e + term*t/(21*(1-t/22))), 1/e


def constants():
    a, b = log_bounds(Q(25, 18))
    c, d = log_bounds(Q(2))
    m, M = log_bounds(Q(3, 2))
    z = Q(1, 50000)
    check(0 < a < b < 1 and Q(".69") < c < d < 1, "logaritmos")
    check(m-Q(".022") > Q(".383"), "masa mínima")

    def interval(t):
        lo, hi = exp_minus(t)
        return (1-b)*lo-(d-t)/(1+t)-z, (1-a)*hi-(c-t)/(1+t)-z

    t = Q(".02182")
    floor, ceil = interval(t)
    check(ceil < 0, "la racional sola ya excluiría .02182")
    prev, _ = interval(Q(".021829366"))
    check(prev > Q(230, 10**12), "B-180")

    def gap(x):
        return 1/(1+t) - exp_minus(x)[1]/(1+t-x)

    check(gap(Q(".0012")) > 0, "monotonía de (4)")
    coarse = floor + Q(".383")*gap(Q(".0012"))
    check(coarse > Q(311805, 10**12), "(4)")
    y = Q(".021671686")
    check(1-b-d+y > 0, "signo al evaluar (9)")
    exponential = exp_minus(y)[0]*(1-b-d+y)-z
    check(exponential > Q(297, 10**12), "(9) con exceso despreciable")

    x, smaller = Q(".0011533"), Q(".0011532998")
    check(gap(x) > 0 and gap(smaller) > 0, "signos de la mejora")
    new = floor+(m-t+x)*gap(x)
    reverse = ceil+(M-t+smaller)*(1/(1+t)-exp_minus(smaller)[0]/(1+t-smaller))
    check(new > Q(82, 10**14) and reverse < -Q(70, 10**14), "nueva frontera")
    return tuple(int(q*10**14) for q in (prev, coarse, exponential, new, -reverse))


N = 121
POINTS = frozenset(range(1, N+1))
B = (17, 23, 31, 59)
C = (13, 19, 29, 43, 53)
Y0 = frozenset(x for x in POINTS if x % 5 != 3)
BLOCK = {p: next(i for i, top in enumerate((24, 48, 60)) if p <= top)
         for p in B+C}
T = sum(Q(1, p) for p in C)


def hits(y, rows, chosen):
    first = {}
    keep = [y]
    for i in range(3):
        for p in sorted(q for q in chosen if BLOCK[q] == i):
            first[p] = y & rows[p]
            y = y - rows[p]
        keep.append(y)
    return first, keep


def segments(rows):
    # Se toman tres términos por segmento, salvo el resto final de la fila.
    return tuple((q, frozenset(sorted(rows[q])[i:i+3]))
                 for q in B for i in range(0, len(rows[q]), 3))


def trim(rows, first, count, mutant):
    # Solo se retienen 19, 29, 43 de C. El 13 debe pasar a H.
    base = Y0 if mutant else Y0 - rows[13]
    retained, keep = hits(base, rows, C[1:-1])
    dropped, _ = hits(Y0, rows, C[1:-1])
    for p in C[1:-1]:
        check(retained[p] == first[p], "cambio de primer acierto al recortar",
              "p", p, "puntos", sorted(retained[p] ^ first[p]))
        count["cambios_sin_H"] += len(dropped[p] ^ first[p])
        count["primeros"] += 1
    check(keep[-1] == Y0 - frozenset().union(*(rows[p] for p in C[:-1])),
          "supervivientes al retirar las últimas filas")


def smoothing(rate, d):
    return sum(((1-rate)**k for k in range(d)), Q(0))


def blocks(rows, first, keep, count):
    # Dos filas ofrecidas en el mismo bloque pueden alcanzar el mismo punto.
    degree = [sum(x in rows[q] for q in B) for x in range(N+1)]
    theta = Q(1, 8)
    omega = [theta * Q(12 << i, 60) for i in range(3)]
    eta = Q(1, 13)
    for caps in ((Q(4),)*3, (Q(2), Q(3, 2), Q(1))):
        beta = (Q(1, 19), Q(1, 31), Q(1, 17))
        lam = max(k*r for k, r in zip(caps, beta))
        table = [[smoothing(w, d) for d in range(len(B)+1)] for w in omega]
        g = [{x: min(caps[i], table[i][degree[x]]) if x in keep[i+1] else Q(0)
              for x in POINTS} for i in range(3)]
        means = [sum(z.values())/N for z in g]
        bins = [z//eta for z in means]
        for i in range(3):
            members = [j for j in range(3) if bins[i] == bins[j]]
            j = max(members)
            check(max(beta[l] for l in members)*caps[j] <= lam, "peso del grupo")
            check(0 <= means[i]-means[j] < eta, "media redondeada")
            check(all(g[j][x] <= g[i][x] for x in POINTS), "funciones anidadas")
            count["agrupados"] += int(i != j)
        for p in B+C:
            i = BLOCK[p]
            members = [j for j in range(3) if bins[i] == bins[j]]
            for z in range(p):
                xx = range(z or p, N+1, p)
                # k_0 exacto y cero como minorante de k_d si d>0.
                y = (1+eta*theta)*sum((table[i][degree[x]-int(p in B and x in rows[p])]
                                      for x in xx if x in Y0 and
                                      not any(x in rows[q] for q in C if q < p)), Q(0))
                target = sum(g[max(members)][x] for x in xx)
                if p in B and z == min(rows[p]) % p:
                    count["propias"] += int(target > y)
                    continue
                check(target <= y, "representante del grupo", p, z)
                if y < sum(g[min(members)][x] for x in xx):
                    count["primero_falla"] += 1
                count["consultas"] += 1

        # Control de la diferencia ED-S-R y del primer cargo por etiqueta.
        f = [frozenset().union(*(first[p] for p in C if BLOCK[p] == i))
             for i in range(3)]
        low = [sum((min(caps[i], table[i][degree[x]]) for x in f[i]), Q(0))
               for i in range(3)]
        full = [sum((table[i][degree[x]] for x in f[i]), Q(0)) for i in range(3)]
        v = sum(degree[x] > 0 for x in keep[-1])
        w = sum(g[-1].values())
        delta = sum(degree[x] for x in keep[-1])-v
        gamma = sum(degree[x] for x in POINTS-Y0)
        dif = sum(degree[x] for row in f for x in row)-sum(full)
        check(sum(degree) == gamma+delta+v+sum(full)+dif and dif >= 0,
              "contabilidad por incidencias")
        check(w >= v, "soporte")
        s = w+sum(low)
        for i in range(3):
            check(N*means[i] >= w+sum(low[i+1:]), "cargos futuros")
        err = sum(max(Q(0), RATE[i]*N*means[i]-full[i]) for i in range(3))
        moments = w * sum(t*t for t in RATE)/2
        gain = (s-w)**2/(2*s) if s else Q(0)
        check(sum(degree)-(1+T)*v+err+moments >= gamma+delta+T*(w-v)+dif+gain,
              "ganancia de (8a)")
        check((1+T)*w+sum(sum(RATE[:i])*low[i] for i in range(3))
              <= w+sum(full)+err, "segunda de (8)")
        for z, exp_lo in TANGENTS:
            check((1+T-z)*w <= exp_lo*s+sum(full)-sum(low)+err+moments,
                  "tangente con defecto local", z)
            count["tangentes"] += 1


# La escala común hace enteros los productos de tasas de tramos distintos.
DEN = prod(C)
HEIGHT = 24
RATE = tuple(sum(Q(1, p) for p in C if BLOCK[p] == i) for i in range(3))
TANGENTS = [(T*Q(k, 4), exp_minus(T*Q(k, 4))[0]) for k in range(5)]
LABELS = tuple(tuple(p for j, p in enumerate(C) if code >> j & 1)
               for code in range(1 << len(C)))


def integer(r):
    check(r.denominator == 1, "escala", r)
    return int(r)


def products(j):
    factor = [prod((1+t for t in RATE[max(j, k)+1:]), start=Q(1))
              for k in range(3)]
    weights = {p: integer(factor[BLOCK[p]] * DEN/p) for p in C}
    total = sum(weights.values())
    check(1+Q(total, DEN) == (1+sum(RATE[:j+1]))*factor[j], "producto exacto")
    discounts = Q(DEN, DEN+total)
    costs = {}
    for p in C:
        k = BLOCK[p]
        ratio = (1+sum(RATE[:j+1]))*prod(1+t for t in RATE[j+1:k]) if k > j else Q(1)
        costs[p] = integer(ratio*DEN/p)
    return (weights, discounts, costs)


COEFF = tuple(products(j) for j in range(3))


def family_degrees(selected, degree=None):
    if degree is None:
        degree = [0]*(N+1)
    if not selected:
        yield degree
        return
    yield from family_degrees(selected[1:], degree)
    copied = degree[:]
    for x in selected[0][1]:
        copied[x] += 1
    yield from family_degrees(selected[1:], copied)


def pressure(part, first, survivors, count):
    # Para cada A, sumar las partes positivas equivale a maximizar sobre P.
    raw = 0
    for degree in family_degrees(part):
        v_a = sum(degree[x] > 0 for x in survivors)
        err = sum((DEN//p)*max(0, v_a-p*sum(degree[x] for x in first[p]))
                  for p in C)
        raw = max(raw, err)
        count["familias"] += 1
    return raw


def later_pressure(j, part, first, keep, cap, count):
    # Defecto de la propuesta separada, después de propagarlo por los tramos.
    local = [s for s in part if BLOCK[s[0]] == j]
    weight = [HEIGHT]*(N+1)
    for x in POINTS:
        d = sum(x in r for _, r in local)
        if d:
            check(cap % d == 0, "peso local", d)
            weight[x] = min(HEIGHT, cap//d)
    used = set().union(*(r for _, r in local))
    peak = 0
    costs = COEFF[j][2]
    for degree in family_degrees(local):
        clipped = [sum(min(cap, HEIGHT*degree[x]) for x in y & used)
                   for y in keep[1:]]
        mass = [sum(degree[x]*weight[x] for x in y & used) for y in keep[1:]]
        check(all(c >= h for c, h in zip(clipped, mass)), "recorte del prefijo")
        cost = 0
        for p in C:
            k = BLOCK[p]
            if k <= j:
                left = clipped[k]
                payment = HEIGHT*sum(degree[x] for x in first[p])
            else:
                left = mass[k]
                payment = sum(degree[x]*weight[x] for x in first[p])
            cost += costs[p]*max(0, left-p*payment)
        peak = max(peak, cost)
        count["familias_locales"] += 1
    return peak


def variation(rows, first, keep, count):
    part = segments(rows)
    survivors = keep[-1]
    degree = [sum(x in rows[q] for q in B) for x in range(N+1)]
    v = sum(degree[x] > 0 for x in survivors)
    full = [len(r & survivors) for _, r in part]
    matrix = [{p: len(r & first[p]) for p in C} for _, r in part]
    outside = sum(len(r-Y0) for _, r in part)
    repeats = sum(full)-v
    total = sum(len(r) for _, r in part)
    err = pressure(part, first, survivors, count)
    gap = total*DEN - v*(DEN+integer(T*DEN))
    for labels in LABELS:
        u = sum(DEN//p for p in labels)
        absolute = sum(abs(u*a-DEN*sum(line[p] for p in labels))
                       for a, line in zip(full, matrix))
        lhs = outside*DEN + (DEN-u)*repeats + absolute
        check(lhs <= gap+3*err, "(19)", labels)
        count["variaciones"] += 1
        count["defectos"] += int(lhs > gap)

    for cap in (HEIGHT, 3*HEIGHT//2, 2*HEIGHT):
        retained = [sum(min(HEIGHT, cap//degree[x]) for x in r & survivors)
                    for _, r in part]
        check(sum(retained) == sum(min(cap, HEIGHT*degree[x]) for x in survivors),
              "peso global")
        # Cada acierto r anterior al final del tramo aporta las masas de los
        # tramos estrictamente anteriores al suyo en las etiquetas comunes.
        paid = [{r: sum(min(HEIGHT, cap//degree[x]) for x in s & first[r])
                 for r in C} for _, s in part]
        local_error = 0
        for j in range(3):
            idx = [i for i, (q, _) in enumerate(part) if BLOCK[q] == j]
            weights, disc, _ = COEFF[j]
            err_j = later_pressure(j, part, first, keep, cap, count)
            local_error += err_j
            base = HEIGHT*sum(len(Y0 & part[i][1]) for i in idx)
            a = HEIGHT*sum(full[i] for i in idx)
            abar = sum(retained[i] for i in idx)
            bonus = {i: {p: (DEN//p)*sum(paid[i][r] for r in C
                                         if BLOCK[p] < BLOCK[r] <= j)
                         for p in C} for i in idx}
            all_bonus = sum(sum(t.values()) for t in bonus.values())
            count["extras"] += int(all_bonus > 0)
            for labels in LABELS:
                mass = sum(weights[p] for p in labels)
                parts = [mass*retained[i]+sum(bonus[i][p]-DEN*HEIGHT*matrix[i][p]
                                            for p in labels) for i in idx]
                deficit = sum(max(0, value) for value in parts)
                check(deficit <= err_j, "orden por segmento", labels, j, cap)
                absolute = sum(abs(value) for value in parts)
                # Se multiplica por DEN y por el denominador del descuento.
                lhs = (disc.denominator*DEN*abar
                       + disc.numerator*(DEN*(a-abar)+all_bonus+absolute))
                rhs = disc.numerator*DEN*base
                check(lhs <= rhs + 3*disc.numerator*err_j, "orden y variación", labels, j)
                count["combinaciones"] += 1
                count["defectos_orden"] += int(lhs > rhs)
        missing = HEIGHT*sum(full)-sum(retained)
        for labels in LABELS:
            u = sum(DEN//p for p in labels)
            absolute = sum(abs(u*a-DEN*sum(line[p] for p in labels))
                           for a, line in zip(full, matrix))
            lhs = (HEIGHT*(DEN*outside+(DEN+integer(T*DEN))*repeats+absolute)
                   -(integer(T*DEN)+u)*missing)
            check(lhs <= HEIGHT*gap + 3*local_error, "recorte de supervivientes", labels)
            count["recortes"] += 1
            count["mejoras"] += int(missing < HEIGHT*repeats)


def segment_coin(rows, count):
    # Cada moneda escoge su segmento con probabilidad 1/5. Medimos la unión
    # con peso min(1,1/D_B), calculada directamente y a partir de sus momentos.
    part = segments(rows)
    d = {x: sum(x in r for _, r in part) for x in POINTS}
    h = {x: HEIGHT//max(1, d[x]) for x in POINTS}
    ways = 5**len(part)
    none = [Q(4, 5)**k for k in range(len(B)+1)]
    for p in (13, 19, 53, 17):
        xx = rows[p] & Y0
        pr = {x: 1-none[d[x]] for x in xx}
        mu = sum(h[x]*pr[x] for x in xx)
        var = sum(h[x]**2*pr[x]*(1-pr[x]) for x in xx)
        # Para la consulta lineal posterior el peso de una fila se conoce.
        incidences = [sum(h[x] for x in xx & r) for _, r in part]
        mlin = Q(sum(incidences), 5)
        vlin = Q(4*sum(d[x]*h[x]**2 for x in xx), 25)
        s, ss, line, line2 = 0, 0, 0, 0
        for code in range(1 << len(part)):
            used = set()
            lin = 0
            for j, (_, r) in enumerate(part):
                if code >> j & 1:
                    used.update(xx & r)
                    lin += incidences[j]
            observed = sum(h[x] for x in used)
            weight = 4**(len(part)-code.bit_count())
            line += weight*lin
            line2 += weight*lin**2
            s += weight*observed
            ss += weight*observed**2
            count["muestras"] += 1
        check(s == ways*mu and line == ways*mlin, "media de las dos muestras", p)
        if p in B:
            # La fila propia no se ha suprimido a propósito en este contraste.
            count["covarianzas"] += int(ss > ways*(mu**2+var) and line2 > ways*(mlin**2+vlin))
        else:
            check(ss == ways*(mu**2+var), "independencia en la consulta", p)
            check(line2 == ways*(mlin**2+vlin), "independencia lineal", p)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count = Counter()
    for i, labels in enumerate(product((1, 0), repeat=len(B+C))):
        rows = {q: frozenset(x for x in POINTS if x % q == z)
                for q, z in zip(B+C, labels)}
        first, keep = hits(Y0, rows, C)
        trim(rows, first, count, args.self_test)
        if i % 17 == 0:
            segment_coin(rows, count)
            blocks(rows, first, keep, count)
        variation(rows, first, keep, count)
        count["perfiles"] += 1
    for key in ("cambios_sin_H", "propias", "agrupados", "covarianzas",
                "defectos", "defectos_orden", "extras", "primero_falla", "mejoras"):
        check(count[key] > 0, "ensayo sin contraste", key)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in count.items()),
          "márgenes_1e-14", constants())


if __name__ == "__main__":
    main()
