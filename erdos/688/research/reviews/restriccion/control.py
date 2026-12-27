"""B-188. Control independiente con enteros, probabilidades exactas y raíces acotadas."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, isqrt, prod


def check(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def powers():
    # Cada entero es un exponente en unidades de 1/4000. Los logaritmos
    # quedan fuera y solo se absorben donde la desigualdad es estricta.
    one, u, v, r, high = 4000, 1472, 1474, 4, 424
    check(u * sum(Fraction(1, factorial(k)) for k in range(7)) > one,
          "extremo inferior de la banda")
    check(u < v and 3*u > one and 2*v < one and 3*v-one < high,
          "parejas, ternas y recorte")
    check(2*v > one//2 and 2*v-one//2 < v, "escalas de cuadrados")
    margins = []
    for j, g, tau, phi, eta, h in ((1, 2940, 428, 80, 460, 464),
                                   (2, 2000, 256, 8, 4, 8)):
        b = r+tau
        check(v < g < 2*u and j*g <= one, "longitud", j)
        penalty = max(0, 2*v-g)
        check(penalty-r-u < -2*r, "segunda media de los menús", j)
        for a, tolerance in ((r, h), (b, eta)):
            check(penalty-u+r+a+2*tolerance < 0 and r+tolerance < u,
                  "sustitución en (3)", j, a)
        # Exponentes duplicados de errores relativos a n*rho^3 en (14).
        corr = 2*v+penalty-one
        check(max(corr+3*r, corr+2*r, 2*(3*r-u), 2*(v-g)) < 0,
              "ofertas antes del transporte", j)
        # Doble del exponente de E R_alpha / Y por las dos fuentes de error.
        mean = phi+max(0, 3*v-one)+v-g-3*r
        noise = phi+v-g
        prob_row = max(mean, noise)+2*(2*r+h)
        prob_mass = 2*(max(-r-u, 2*v-one, -2*u)+2*(r+h))
        check(max(prob_row, prob_mass) < -6*r, "descarte de desplazamientos", j)
        check(b+2*eta < u and h > eta, "masa condicionada", j)
        target = g-2*b-eta
        before = g-2*b-h
        fixed = max(max(v, g-u)-tau, v-b, 0)
        free = max(phi+v+g-3*b, phi+v-tau)
        check(max(2*before, 2*fixed, free) < 2*target, "adelgazamiento", j)
        if j == 1:
            check(tau > high and target+24 < g-3*b, "registros y cuarto", j)
            check(g-2*b-v == 602 and v-b-301 == 741, "muestra de clases")
        else:
            check(5*tau-3*high > 0 and v-b+4 < g-3*b, "pago y poda")
        margins.append(((max(prob_row, prob_mass)+6*r)//2, target-before,
                        (2*target-free)//2))
    check(margins == [(-4, 4, 17), (-26, 4, 125)], "márgenes en 1/4000", margins)


def menu(p):
    # La mitad entera. Incluye ±1, pero habitualmente solo uno de ±2.
    return {p-1, *range(1, p//2)}


def transport(shared, counts):
    primes = (5, 7, 11, 13, 17)
    n, size = 361, 11
    check(primes[0]*primes[1] > size and prod(primes[:3]) > n > 2*size**2,
          "ventana del control")
    menus = tuple(menu(p) for p in primes)
    labels = range(len(primes))
    residues = [tuple(y % p for p in primes) for y in range(size+1)]
    for j in (1, 2):
        limit = n-size**j
        tests = [(z,)*len(primes) for z in (size**j, size**j+1, limit, limit+1, 181)]
        tests.append((181, 181, 216, 146, 181))
        # La mutación conserva todas las marginales de (7) pero comparte signo.
        signs = ([(a,)*len(primes) for a in range(j)] if shared else
                 list(product(range(j), repeat=len(primes))))
        for centres in tests:
            source = {}
            predicted = Counter()
            observed = Counter()
            for z in range(size**j+1, limit+1):
                hit = [i for i in labels if (z-centres[i]) % primes[i] == 0]
                for triple in combinations(hit, 3):
                    check(triple not in source, "terna repetida", j, triple)
                    # Las unidades de peso son 1/40 para L = 7/2.
                    source[triple] = z, min(40, 140//len(hit))
                    for y in range(1, size+1):
                        if all(residues[y][i] in menus[i] for i in triple):
                            predicted[z-y**j, y, triple] = len(signs)
            for x in range(1, limit+1):
                roots = []
                for i, p in enumerate(primes):
                    choices = [a for a in range(1, p) if (a**j+x-centres[i]) % p == 0]
                    check(len(choices) in (0, j), "número de raíces", i, x)
                    roots.append([a if a in menus[i] else -1 for a in choices] or [-1]*j)
                for i, p in enumerate(primes):
                    for y in range(1, size+1):
                        a = residues[y][i]
                        votes = sum(roots[i][coin[i]] == a for coin in signs)
                        wanted = a in menus[i] and (x+y**j-centres[i]) % p == 0
                        check(votes*j == wanted*len(signs), "marginal (7)", j, x, p, y)
                for coin in signs:
                    selected = [roots[i][coin[i]] for i in labels]
                    pair_total = 0
                    paid = 0
                    for y in range(1, size+1):
                        hit = [i for i in labels if residues[y][i] == selected[i]]
                        pair_total += len(hit)*(len(hit)-1)
                        if len(hit) < 3 or not size**j < x+y**j <= limit:
                            continue
                        for triple in combinations(hit, 3):
                            z, weight = source[triple]
                            check(z == x+y**j, "destino de terna", j, triple)
                            observed[x, y, triple] += j**3
                            paid += weight
                    check(12*paid <= 7*40*pair_total, "techo de U_0", j, x)
                    counts["perfiles"] += 1
            for key in sorted(predicted.keys() | observed.keys()):
                check(observed[key] == predicted[key],
                      "probabilidad conjunta", j, key, Fraction(observed[key], len(signs)*j**3),
                      "esperada", Fraction(predicted[key], len(signs)*j**3))
            if centres == (181,)*len(primes):
                check(len(predicted) >= comb(len(primes), 3), "control sin centro")
            counts["transportes"] += len(predicted)


def square(z):
    # Pares de enteros en lugar de coma flotante para las fases 1, i, -1, -i.
    return z[0]**2+z[1]**2


def dot(coeffs, weights):
    return tuple(sum(a*b for a, b in zip(axis, weights, strict=True))
                 for axis in zip(*coeffs, strict=True))


def branches(counts):
    # En la fila 1 (mod 5), 1 y 6 tienen el mismo cuadrado módulo 7.
    # A diferencia de etiquetas distintas son alternativas excluyentes.
    indices = (1, 6)
    diffs = [int(a == indices[0])-int(a == indices[1]) for a in (1, 6)]
    check(sum(diffs) == 0 and sum(d*d for d in diffs) == 2,
          "varianza de la diferencia entre signos")
    # Varianza 1 frente a 1/2 para dos Bernoulli(1/2) independientes.
    units = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for p, q in ((5, 7), (7, 11), (11, 5)):
        for j in (1, 2):
            for a in menu(p):
                for b in range(q):
                    ys = [a+p*k for k in range(q-1)]
                    coeffs = [units[(k+a*b) % 4] if y % q in menu(q) else (0, 0)
                              for k, y in enumerate(ys)]
                    for first, last in combinations(range(q), 2):
                        sub = coeffs[first:last]
                        values = []
                        for ell in range(q):
                            x = p*ell-a**j
                            direct = [q*int((x+y**j-b) % q == 0)-1 for y in ys[first:last]]
                            phase = b*pow(p, -1, q)
                            by_branch = [q*int((ell+(y**j-a**j)//p-phase) % q == 0)-1
                                         for y in ys[first:last]]
                            check(direct == by_branch, "signo de la congruencia", p, q, j)
                            values.append(square(dot(sub, direct)))
                        # La media en ell es la energía de las frecuencias no nulas.
                        check(sum(values) <= j*q*q*sum(map(square, sub)), "energía (12)", p, q)
                        counts["ramas"] += 1


def conditional_rows(counts):
    # p = 5 está retenido. 29 está en la referencia pero ausente de C_0.
    # t = 1/3, alpha / rho = 1/2. Se escala por 6 veces el producto.
    qs = (7, 11, 13, 17, 19, 23, 29)
    points = (1, 1, 1, 6, 6, 31, None)
    others = range(len(qs)-1)
    scale = prod(qs)
    row = list(range(1, 32, 5))
    units = ((1, 0), (0, 1), (-1, 0), (0, -1))
    tables = [lambda y, q: (1, 0), lambda y, q: units[(y+q) % 4],
              lambda y, q: (int(y % q not in menu(q)), 0)]
    windows = [[]]+[row[i:k] for i, k in combinations(range(len(row)+1), 2)]
    data = []
    for window, f in product(windows, tables):
        coeffs = [f(y, q) if y in window else (0, 0) for q, y in zip(qs, points, strict=True)]
        ref = tuple(sum((scale//q)*f(y, q)[axis] for q in qs for y in window
                        if y % q in menu(q)) for axis in (0, 1))
        if f == tables[-1]:
            check(not square(ref) and sum(map(square, coeffs)) == 0, "máscara complementaria")
        data.append((coeffs[:-1], ref))  # 29 solo interviene en la referencia
    check(any(y % 29 not in menu(29) for y in row), "ensayo del primo ausente")
    for size in range(4):
        for forced in combinations(others, size):
            free = [i for i in others if i not in forced]
            outcomes = []
            for chosen in product((0, 1), repeat=len(free)):
                keep = set(forced) | {i for i, bit in zip(free, chosen) if bit}
                outcomes.append((tuple(int(i in keep) for i in others), 2**chosen.count(0)))
            den = 3**len(free)
            check(sum(w for _, w in outcomes) == den, "peso condicionado")
            peaks = [0]*len(outcomes)
            for coeffs, ref in data:
                full = dot(coeffs, [1]*len(others))
                drift = dot(coeffs, [int(i in forced) for i in others])
                old = [6*scale*full[t]-3*ref[t] for t in (0, 1)]
                mean = [0, 0]
                second = 0
                for m, (mask, w) in enumerate(outcomes):
                    # Cálculo directo de N_p menos la fracción de O_p y el sesgo forzado.
                    selected = dot(coeffs, mask)
                    new = [6*scale*selected[t]-ref[t] for t in (0, 1)]
                    noise = [new[t]-old[t]//3-4*scale*drift[t] for t in (0, 1)]
                    for t in (0, 1):
                        mean[t] += w*noise[t]
                    second += w*square(noise)
                    peaks[m] = max(peaks[m], square(noise))
                var = 8*scale**2*sum(square(coeffs[i]) for i in free)
                check(mean == [0, 0] and second == den*var, "sesgo y varianza", forced)
                counts["intervalos"] += 1
            levels = (len(row)-1).bit_length()+1
            check(sum(z*w for z, (_, w) in zip(peaks, outcomes))
                  <= den*2*levels**2*len(tables)*8*scale**2*len(free),
                  "máximo por fila", forced)


def payments(counts):
    # Se permiten sucesos buenos definidos por cualquier subconjunto de grados.
    unit = 1 << 24
    for degree in range(3, 14):
        common = prod(comb(k, 3) for k in range(3, degree+1))
        lower = [isqrt((k-2)*unit**2)*(common//comb(k, 3)) for k in range(3, degree+1)]
        for numerator in (1, 2):
            den = 3**(degree-3)
            weights = [comb(degree-3, k-3)*numerator**(k-3)*(3-numerator)**(degree-k)
                       for k in range(3, degree+1)]
            check(sum(weights) == den, "ley tras retener una terna")
            for mask in range(1, 2**len(weights)):
                good = [i for i in range(len(weights)) if mask >> i & 1]
                mass = sum(weights[i] for i in good)
                paid = sum(lower[i]*weights[i] for i in good)
                # (pago medio)^2 >= 36 Pr(G|terna)^7 / (3+t*d)^5.
                check(paid**2*den**5*(9+numerator*degree)**5
                      >= 36*mass**7*(common*unit)**2*3**5, "pago con descarte", degree, mask)
                counts["sucesos"] += 1
    for k in range(3, 160):
        check(4*(k//3)**2 >= k-2, "poda cuadrática", k)
        for d in range(k+1, 161):
            check(Fraction(3*d*d, k*comb(d-1, 2)) <= Fraction(6*(k+1)**2, k*k*(k-1)),
                  "cota de cola (6)", k, d)


def records(counts):
    # Una estrella en los enteros. Al borrar registros se conservan las filas.
    ps = (5, 7, 11, 13, 17, 19, 23)
    labels = dict(zip(ps, (1, 1, 1, 6, 6, 16, 16)))
    hits = {y: [p for p in ps if (y-labels[p]) % p == 0] for y in range(1, 32)}
    star = {y: qs[1:] for y, qs in hits.items() if len(qs) == 3 and qs[0] == 5}
    check(set(star) == {1, 6, 16}, "estrella aritmética", star)
    absent = 0
    for sample in product((False, True), repeat=len(ps)-1):
        chosen = {q for q, yes in zip(ps[1:], sample) if yes}
        seen = set()
        for y, pair in star.items():
            if chosen.issuperset(pair):
                witnesses = [x for x in hits if all((x-labels[q]) % q == 0 for q in pair)]
                check(witnesses == [y], "posición determinada", y, witnesses)
                seen.add(witnesses[0] % 5)
        if not seen:
            absent += 1
        else:
            check(seen == {1}, "clase determinada", chosen, seen)
    check(absent == 3**len(star), "probabilidad sin pareja", absent)
    row = list(range(1, 32, 5))
    intervals = [set(row[a:b]) for a, b in combinations(range(len(row)+1), 2)]
    constant = Fraction(1, 6)
    err = max(abs(sum(len(hits[y])-1-constant for y in window)) for window in intervals)
    # Los menús incluyen las clases reales de las seis etiquetas exteriores.
    menus = {p: {labels[p] % p} | set(range(1, p//2)) for p in ps[1:]}
    for p in menus:
        menus[p].add(p-1)
        if len(menus[p]) > p//2:
            menus[p].remove(p-1)
    blocks = (set(ps[1:4]), set(ps[3:]), {11, 17, 23})
    tests = []
    error = 0
    for block, window in product(blocks, intervals):
        marked = {y for y in window if block.intersection(hits[y])}
        actual = sum(len(block.intersection(hits[y])) for y in window)
        ref = sum((Fraction(1, 3*q) for y in window for q in block if y % q in menus[q]),
                  Fraction(0))
        error = max(error, abs(actual-ref))
        tests.append((marked, ref))
    for subset in product((False, True), repeat=len(star)):
        current = {y for y, keep in zip(star, subset) if keep}
        for a, b in combinations(intervals, 2):
            union = a | b
            marked = len(current & union)
            check(2*marked <= constant*len(union)+2*err, "unión de intervalos", a, b)
            counts["uniones"] += 1
        for (f, r), (g, s) in combinations(tests, 2):
            check(len(current & (f | g)) <= r+s+2*error, "dos pruebas", f, g)
            counts["pruebas"] += 1


def phases(counts):
    primes = (5, 7, 11, 13, 17)
    grid = range(1, 20)
    # Ortogonalidad, incluido el signo en la inversión de Gauss.
    for p in primes:
        mod = range(p)
        freq = range(1, p)
        differences = Counter((x*x-y*y) % p for x, y in product(mod, repeat=2))
        check(all(differences[t] == p-1+p*(t == 0) for t in mod),
              "módulo de la suma de Gauss", p)
        for z in mod:
            powers = Counter((a*(z-x*x)) % p for a, x in product(freq, mod))
            # Las raíces p-ésimas no triviales suman −1. Todos sus coeficientes
            # en esta expresión entera deben coincidir.
            check(len({powers[t] for t in freq}) == 1, "coeficientes de inversión", p)
            chi = pow(z, (p-1)//2, p)
            check(powers[0]-powers[1] == p*(-1 if chi == p-1 else chi),
                  "conjugación al invertir", p, z)
    # Se agrupan las clases solo si sus vectores de aciertos son idénticos.
    tables = [{tuple(int(y*y % p == a) for y in grid) for a in range(p)} for p in primes]
    den = prod(primes)
    mass = sum(den//p for p in primes)
    best = max(sum((den*sum(bits)-mass)**2 for bits in zip(*choice))
               for choice in product(*tables))
    unit = 1 << 20
    lower = sum(sum(isqrt(unit**2//p) for p in primes if y % p)**2 for y in grid)
    check(best < 33*den**2 and lower > 43*unit**2,
          "máximo de clases frente a Gauss", Fraction(best, den**2), Fraction(lower, unit**2))
    counts["vectores"] = prod(map(len, tables))


def field():
    q = 2953
    # q/737 < q log(737/736) < q/736.
    check(all(q % m for m in range(2, isqrt(q)+1)) and 4*737 < q < 5*736,
          "parámetros del cuerpo", q)
    # t = 1,2 y etiqueta nula. Dos testigos distintos bastan para refutar
    # la lectura de unicidad de la pareja. Y = Z = 0 en ambos casos.
    for w in (0, 1):
        check(all((2*w-3*t*w+t*t*w) % q == 0 for t in (1, 2)),
              "testigos de pareja", q, w)
        check(((2*w-9*w+9*w) % q == 0) == (w == 0), "tercera etiqueta", w)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="usa el mismo signo cuadrático en todos los primos")
    args = parser.parse_args()
    counts = Counter()
    powers()
    transport(args.self_test, counts)
    branches(counts)
    conditional_rows(counts)
    payments(counts)
    records(counts)
    phases(counts)
    field()
    print("CONTROL_OK", *(f"{name}={n}" for name, n in counts.items()))


if __name__ == "__main__":
    main()
