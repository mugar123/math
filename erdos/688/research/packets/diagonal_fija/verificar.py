"""B-301. Comprobaciones finitas de determinantes, fases y compresiones."""

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

FIELD = 4084081
ORDER = FIELD - 1
ROOT = 19


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % j != 0 for j in range(2, isqrt(p) + 1))


def inv(x):
    return pow(x, -1, FIELD)


def wave(m, t):
    return pow(ROOT, (ORDER // m) * (t % m), FIELD)


def determinant(a):
    rows = [list(v) for v in a]
    sign = last = 1
    for i in range(len(rows) - 1):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            sign = -sign
        diag = rows[i][i]
        for j in range(i + 1, len(rows)):
            for k in range(i + 1, len(rows)):
                m = rows[j][k]*diag - rows[j][i]*rows[i][k]
                check(m % last == 0, "división del determinante", i, j, k)
                rows[j][k] = m // last
        last = diag
    return sign * rows[-1][-1]


def rank(a, p):
    b = [[i % p for i in row] for row in a]
    j = 0
    for col in range(len(b[0])):
        at = next((t for t in range(j, len(b)) if b[t][col]), None)
        if at is None:
            continue
        b[at], b[j] = b[j], b[at]
        for t in range(j + 1, len(b)):
            c = b[t][col] * pow(b[j][col], -1, p) % p
            b[t] = [(x-c*y) % p for x, y in zip(b[t], b[j])]
        j += 1
    return j


def copies():
    # El signo de la pendiente se comprueba por los enteros, antes del rango.
    ps = [i for i in range(11, 127) if prime(i)]
    tests = marked = changes = singular = positive = 0
    for a in range(5):
        for degree in (2, 3, 4):
            mon = [(j, d-j) for d in range(degree + 1) for j in range(d + 1)]
            for copies_count in (1, 2, 3):
                pts = []
                for i, r in enumerate(ps):
                    b = (r*r//7 + a*i + i*i*i) % r
                    for j in range(2*copies_count-1):
                        pts.append((r, b+j*r))
                m = len(mon)
                for off in (0, 3):
                    part = pts[off:off+m]
                    mat = [[x**s*y**t for s, t in mon] for x, y in part]
                    value = determinant(mat)
                    singular += int(value == 0)
                    for p in ps[:6]:
                        b = (a+p//3) % p
                        tags = [i for i, (x, y) in enumerate(part) if (y-b) % p == 0]
                        deficiency = m-rank(mat, p)
                        check(deficiency >= len(tags)-degree-1, "rango de líneas", p)
                        check(value % p**deficiency == 0, "valuación", p, value)
                        positive += int(value != 0 and deficiency > 0)
                        tests += 1
                for r in ps:
                    b = next(y for x, y in pts if x == r)
                    for p in ps:
                        if p == r:
                            continue
                        c = (p//5+a) % p
                        h = (c-b)*pow(r, -1, p) % p
                        if h > p//2:
                            h -= p
                        direct = [j for j in range(-copies_count, copies_count+1)
                                  if (b+j*r-c) % p == 0]
                        check(direct == ([h] if abs(h) <= copies_count else []),
                              "marca base", r, p, a, h)
                        if not direct:
                            continue
                        for j in range(2*copies_count-1):
                            tag = h-j
                            check((b+j*r+tag*r-c) % p == 0 and
                                  -3*copies_count <= tag <= copies_count,
                                  "copia", p, r, h, tag)
                            marked += 1
    # Familias de factores Y-a-jX. Elegir una clase por órbita cubre cada
    # ventana íntegra, incluso cuando hay huecos fuera de ella.
    windows = 0
    for mask in range(1, 1 << 10):
        group = [i-5 for i in range(10) if mask >> i & 1]
        for J in range(2, 6):
            selected = min(([j for j in group if j % J == v] for v in range(J)),
                           key=len)
            check(len(selected)*J <= len(group), "grado", J, group, selected)
            for x in group:
                if all(x-i in group for i in range(J)):
                    check(sum(x-i in selected for i in range(J)) == 1,
                          "ventana", J, x, selected)
                    changes += int(x not in selected)
                    windows += 1
    check(positive and windows and changes and marked, "casos del determinante")
    return tests, positive, singular, marked, windows, changes


def angular():
    # Dos formas de la transformada. La segunda busca literalmente las
    # soluciones CRT centradas y cuenta diferencias de dos índices.
    nr = alias = pairs = centers = 0
    q = 17
    choices = [(1, 2, 3, 4), (0, 0, 0, 0), (3, 5, 6, 9)]
    for data in choices:
        rr = (5, 7, 11, 13)
        for t in (-3, -1, 0, 1, 2):
            spec = {1: [0]*q, -1: [0]*q}
            synth = {1: [0]*q, -1: [0]*q}
            allrows = {}
            for r, a in zip(rr, data):
                L = (r-1)//2
                loc = range(-(q*r//2), q*r//2+1)
                points = [x for x in loc if (x-t*a) % r == 0]
                by_residue = {x % q: x for x in points}
                check(len(points) == len(by_residue) == q, "puntos CRT", r, a)
                allrows[r] = by_residue
                for y, x in by_residue.items():
                    angle = y*r*pow(r, -1, q) + t*a*q*pow(q, -1, r)
                    check((angle-x) % (q*r) == 0, "ángulo CRT", r, t, y, x)
                    for sign in (-1, 1):
                        dif = sum(wave(q*r, sign*x*(i-j))
                                  for i, j in product(range(L), repeat=2) if i != j)
                        synth[sign][y] += dif * inv(r*L*L)
                    nr += 1
                for m in range(q):
                    h = (m*r + q//2) % q - q//2
                    if 0 < abs(h) < L:
                        for sign in (-1, 1):
                            spec[sign][m] += ((L-abs(h))*inv(r*L*L)
                                              * wave(r, sign*t*h*a*pow(q, -1, r)))
            for sign in (-1, 1):
                for y in range(q):
                    val = sum(v*wave(q, sign*m*y) for m, v in enumerate(spec[sign]))
                    check((val-synth[sign][y]) % FIELD == 0, "síntesis", sign, t, y)
            left = q*sum(a*b for a, b in zip(spec[1], spec[-1]))
            right = sum(a*b for a, b in zip(synth[1], synth[-1]))
            check((left-right) % FIELD == 0, "Parseval", t, data)
            for p, r, y in product(rr, rr, range(q)):
                if p >= r:
                    continue
                x, v = allrows[p][y], allrows[r][y]
                check((x-v) % q == 0, "mismo residuo", x, v)
                if x == v:
                    centers += 1
                else:
                    alias += 1
                    check(abs(x-v) < q*q, "divisor alto único", x, v)
                pairs += 1
    check(centers and alias, "dos tipos de contribución")
    return nr, pairs, centers, alias


def compare_forms(mutate):
    # Contraste de todas las entradas. El adjunto en el anillo de raíces de
    # la unidad invierte cada fase. No se ordena el cuerpo auxiliar.
    n = 48
    roots = [wave(n, j) for j in range(n)]
    count = diag = 0
    for k in (3, 6, 9, 12):
        for profile in range(4):
            a = {w: (2*abs(w)+profile+1)*roots[w*(abs(w)+profile) % n]
                 for w in range(1-k, k)}

            def half(t, sign):
                return (a[0]*inv(2)+sum(a[sign*w]*roots[-sign*w*t % n]
                                        for w in range(1, k))) % FIELD

            for t, u in product(range(0, n, 3), range(n)):
                direct = sum(a[i-j]*roots[(j*u-i*t) % n]
                             for i, j in product(range(k), repeat=2))*inv(k)
                if t == u:
                    oracle = sum((k-abs(w))*a[w]*roots[-w*t % n]
                                 for w in range(1-k, k))*inv(k)
                    diag += 1
                else:
                    step = wave(n, u-t)
                    tail = pow(step, k*(1 if not mutate else -1), FIELD)
                    oracle = (half(t, 1)+half(u, -1)
                              -tail*(half(u, 1)+half(t, -1)))*inv(k*(1-step))
                    count += 1
                check((oracle-direct) % FIELD == 0, "entrada fuera de la diagonal",
                      k, profile, t, u, direct % FIELD, oracle % FIELD)
    return diag, count


def four_labels():
    # La congruencia de cada término y las cuatro exclusiones de etiquetas.
    q = 17
    a = {5: 1, 7: 6, 11: 4, 13: 3}
    A, B = (5, 7), (11, 13)
    accepted = excluded = counts = 0
    for z in (0, 4, 13):
        for d, f in ((1, 2), (2, 3), (3, 2), (4, 1)):
            check(gcd(d, f) == 1 and d < min(A) and f < min(B), "pasos", d, f)
            for j in range(q):
                full = {}
                for p, r in product(A, B):
                    local = []
                    for h in range(-p+1, p):
                        if not h:
                            continue
                        l = h*pow(p, -1, q) % q
                        for hp in range(1-r//2, r//2):
                            if not hp:
                                continue
                            m = hp*pow(r, -1, q) % q
                            N = d*h*r + f*hp*p-j*p*r
                            on = (d*l+f*m-j) % q == 0
                            check(on == (N % q == 0) and gcd(N, p*r) == 1,
                                  "dos signos", p, r, h, hp, N)
                            if not on:
                                excluded += 1
                                continue
                            accepted += 1
                            x = h*a[p]*pow(q, -1, p)
                            y = hp*a[r]*pow(q, -1, r)
                            local.append((x, y, (l+m)*z))
                    for s in (-1, 1):
                        full[p, r, s] = sum(wave(p, s*x)*wave(r, s*y)*wave(q, s*c)
                                             for x, y, c in local) % FIELD

                def square(indices):
                    return (sum(full[p, r, 1] for p, r in indices)
                            * sum(full[p, r, -1] for p, r in indices)) % FIELD

                residual = (square(list(product(A, B)))
                            -sum(square([(p, r) for p in A]) for r in B)
                            -sum(square([(p, r) for r in B]) for p in A)
                            +sum(square([(p, r)]) for p, r in product(A, B)))
                literal = sum(full[p, r, 1]*full[i, s, -1]
                              for p, r, i, s in product(A, B, A, B)
                              if p != i and r != s)
                check((literal-residual) % FIELD == 0, "cuatro etiquetas", z, d, f, j)
                counts += 1
    return accepted, excluded, counts


def clean_pairs():
    # Mismos modos por dos inversos y por los dos numeradores cortos.
    common = nonzero = 0
    for q in (17, 19, 23, 29, 31, 37, 41, 43):
        for r, s in product((5, 7, 11, 13), repeat=2):
            if r >= s:
                continue
            L, M = r//2, s//2
            by_mode = set()
            by_det = set()
            seen = set()
            for m in range(1, q):
                h = (r*m + q//2) % q - q//2
                hp = (s*m + q//2) % q - q//2
                if abs(h) < L and abs(hp) < M:
                    by_mode.add((h, hp))
            for h, hp in product(range(1-L, L), range(1-M, M)):
                if not h or not hp:
                    continue
                j, tail = divmod(h*s-hp*r, q)
                if tail:
                    nonzero += 1
                    continue
                check(j != 0 and j not in seen and abs(j)*q < r*s,
                      "unicidad del solapamiento", q, r, s, h, hp, j)
                seen.add(j)
                by_det.add((h, hp))
            check(by_det == by_mode, "modos comunes", q, r, s)
            common += len(by_det)

    # La sumatoria con seis familias de signos debe coincidir con la
    # eliminación literal de pares. Se incluyen grupos de ambas mitades.
    groups = ((0, 1, 4), (2, 5), (3, 6))
    signs = []
    for eps in product((-1, 1), repeat=len(groups)):
        v = [0]*8
        for g, a in zip(groups, eps):
            for i in g:
                v[i] = a
        signs.append(v)
    tests = kept = 0
    for label in product(range(4), range(4, 8), range(4), range(4, 8)):
        mask = 1
        for i in range(4):
            for j in range(i):
                mask *= sum(1-v[label[i]]*v[label[j]] for v in signs)
        literal = all(sum(i in g for i in label) <= 1 for g in groups)
        check(mask == int(literal)*len(signs)**6, "seis pares", label, mask)
        kept += literal
        tests += 1
    check(0 < kept < tests and common and nonzero, "máscaras degeneradas")
    return common, nonzero, tests, kept


def signed_steps():
    complete = positive_fails = images = 0
    for q in (7, 11, 13, 17):
        m = isqrt(q)
        short = {(f*pow(d, -1, q)) % q: (d, f)
                 for d, f in product(range(1, m+1), repeat=2) if gcd(d, f) == 1}
        both = {(f*pow(d, -1, q)) % q: (d, f)
                for d in range(1, m+1) for f in range(-m, m+1) if gcd(d, f) == 1 and f}
        both.update(short)
        check(set(both) == set(range(1, q)), "pendientes completas", q)
        pairs = [(d*t % q, f*t % q) for d, f in both.values() for t in range(1, q)]
        check(len(set(pairs)) == len(pairs) == (q-1)**2, "biyección", q)
        images += len(pairs)
        for z in (0, 2, q-1):
            # Dos productos complejos. En el segundo se invierten las fases.
            x = [[(t+1+i)*wave(q, sign*t*t) for t in range(q)]
                 for i, sign in enumerate((1, -1))]
            g = [[(2*t+3-i)*wave(q, sign*(i+1)*t) for t in range(q)]
                 for i, sign in enumerate((1, -1))]
            center = x[0][z]*x[1][z]*g[0][0]*g[1][0]
            outside = (sum(x[0][t]*x[1][t] for t in range(q) if t != z)
                       * sum(g[0][t]*g[1][t] for t in range(1, q)))
            expected = (center + outside*inv(q-1)) % FIELD
            full = part = 0
            for slope, (d, f) in both.items():
                for j in range(q):
                    v = [sum(x[i][(z+d*t) % q]*g[i][(f*t) % q]*wave(q, -sign*j*t)
                             for t in range(q)) for i, sign in enumerate((1, -1))]
                    full += v[0]*v[1]
                    if slope in short:
                        part += v[0]*v[1]
            check(full*inv(q*len(both)) % FIELD == expected, "covarianza", q, z)
            positive_fails += part*inv(q*len(short)) % FIELD != expected
            complete += 1
    check(positive_fails, "control de pendientes incompletas")
    return complete, positive_fails, images


def projection():
    # S es un conjunto de columnas ortogonales de la matriz de Fourier.
    # El polinomio del proyector complementario se calcula por diagonales.
    tests = values = 0
    for k in (3, 4, 6, 8, 12):
        for mask in range(1 << min(k, 6)):
            sites = [i for i in range(k) if mask >> i & 1]
            rows = {w: sum((3*i+2)*wave(k, i*w) for i in sites)
                    for w in range(1-k, k)}
            coeff = {w: ((k*k if not w else 0)
                         - (k-abs(w))*sum(wave(k, -w*i) for i in sites))
                     for w in range(1-k, k)}
            check(coeff[0] == k*(k-len(sites)), "media", k, sites)
            check(sum(rows[w]*coeff[w] for w in rows) % FIELD == 0,
                  "evaluación de la fila", k, sites)
            for i in range(k):
                val = sum(v*wave(k, i*w) for w, v in coeff.items())
                check(val % FIELD == (0 if i in sites else k*k),
                      "ceros del proyector", k, sites, i)
                values += 1
            tests += 1
    return tests, values


def owners():
    # Clases del intervalo e incidencias comunes, con ambos órdenes de dueño.
    n, q = 84, 17
    check(7*11 < n < 7*q and ORDER % n == 0, "tamaño con dueños")
    samples = shared = large = 0
    for a, b in ((1, 1), (3, 7), (0, 0)):
        for ps in ((7, 11), (11, 7)):
            tags = {7: a, 11: b}
            sites = {p: [] for p in ps}
            for x in range(1, n+1):
                hit = [p for p in ps if x % p == tags[p]]
                shared += len(hit) > 1
                if hit and 1 < x < n:
                    sites[hit[0]].append(x)
            for w in range(-2, 3):
                for p in ps:
                    coeff = []
                    for l in range(1, q):
                        c = min(range(1, p), key=lambda v: abs(l*p-v*q))
                        h = l*p-c*q
                        check(abs(h) < q and h % p != 0, "numerador de dueño", p, l, h)
                        large += 2*abs(h) > q
                        phase = wave(p, h*tags[p]*pow(q, -1, p))
                        coeff.append(phase*inv(n)*sum(
                            wave(p*q, -h*x)*wave(n, x*w) for x in sites[p]) % FIELD)
                    center = sum(wave(n, x*w) for x in sites[p])*inv(n)
                    for y in range(q):
                        val = sum(v*wave(q, l*y) for l, v in enumerate(coeff, 1))
                        direct = sum(wave(n, x*w) for x in sites[p] if x % q == y)
                        check((val+center-q*inv(n)*direct) % FIELD == 0,
                              "suma por filas de dueño", ps, a, b, p, w, y)
                        samples += 1
    # Reescritura simultánea de ambos pasos y de la salida.
    triples = matches = 0
    for d, f, j in product(range(1, 5), range(1, 5), range(q)):
        if gcd(d, f) != 1:
            continue
        boxes = {}
        for i in range(10):
            x = i*f*pow(d, -1, q) % q
            y = i*j*pow(d, -1, q) % q
            key = (x//6, y//6)
            if key in boxes:
                at, s, t = boxes[key]
                D, F0, J = i-at, x-s, y-t
                break
            boxes[key] = (i, x, y)
        else:
            check(False, "palomar de dos lados")
        check(0 < D < 11 and 0 < abs(F0) < 6 and abs(J) < 6, "representantes")
        for p, r in ((11, 7), (13, 5)):
            for l in range(1, q):
                h = l*p - min(range(1, p), key=lambda v: abs(l*p-v*q))*q
                for hp in range(1-r//2, r//2):
                    if not hp:
                        continue
                    m = hp*pow(r, -1, q) % q
                    number = D*h*r+F0*hp*p-J*p*r
                    direct = (d*l+f*m-j) % q == 0
                    check((number % q == 0) == direct and number % p != 0,
                          "salida reescrita", d, f, j, l, m, D, F0, J)
                    matches += direct
        triples += 1
    check(shared and large and matches, "dueños sin cruces o sin frecuencias largas")
    return samples, shared, large, triples, matches


def approximate():
    # Contraste exacto del recuento en los dos casos de denominador.
    small = big = omitted = 0
    for base in (241, 487):
        primes = [q for q in range(base, 2*base) if prime(q)]
        M = isqrt(base)
        den = 3001
        for num in range(0, den, 5):
            best = min(((abs(num*d-den*c), c, d)
                        for d in range(1, M+1)
                        for c in ((num*d)//den, (num*d)//den+1)))
            err, a, d = best
            check(gcd(a, d) == 1 and err*M <= den, "aproximante", best)
            rnum = abs(num*d-den*a)
            for q in primes:
                m = (q*num+den//2)//den
                if 8*abs(q*num-m*den) > den:
                    continue
                if m % q == 0:
                    omitted += 1
                    continue
                if d < 4:
                    check(4*base*rnum >= den, "deriva necesaria", num, d, q)
                    r = q % d
                    mp = m-a*((q-r)//d)
                    check(abs(mp*d-a*r)*den <= 4*base*rnum,
                          "entero de deriva", mp, r, d)
                    small += 1
                else:
                    check(gcd(q*a, d) == 1, "clases de progresión", d, q)
                    big += 1
    check(small and big and omitted, "casos del recuento", small, big, omitted)
    return small, big, omitted


def actual_rows():
    # Aquí se usan enteros del intervalo. El régimen de exponentes solo se
    # contrasta por separado. Las dos plantaciones tienen la misma traza.
    q, K, k = 2503, 48, 12
    n = q*K
    ps = [p for p in range(K+1, q) if prime(p)][:48]
    check(prime(q) and max(ps)**2 < n < q*min(ps), "productos reales")
    total = []
    for sites in ([0, 2], list(range(0, K, 8))):
        for z in (0, 1, q-1):
            row = [x for x in range(1, n+1) if x % q == z]
            target = {p: row[sites[i % len(sites)]] for i, p in enumerate(ps)}
            hit = Counter()
            for p in ps:
                first = 1 + (target[p]-1) % p
                h = [x for x in range(first, n+1, p) if x % q == z]
                direct = [x for x in row if (x-target[p]) % p == 0]
                check(h == direct == [target[p]], "clase efectiva", q, z, p, h)
                hit[row.index(h[0])] += 1
            check(set(hit) == set(sites) and sum(hit.values()) == K, "sitios", z, hit)
            if len(sites) == 2:
                for t in range(K):
                    # Numeradores |1-e(k(t-s)/K)|², en cuartos de vuelta.
                    lower = F(sum(hit[s]*(0, 2, 4, 2)[(t-s) % 4] for s in hit),
                              4*K*k)
                    check(lower == F(1, 24), "cota por sonda", t, lower)
            else:
                for i, j in product(sites, repeat=2):
                    if i != j:
                        check((i-j) % K != 0 and k*(i-j) % K == 0,
                              "ortogonalidad exacta", i, j)
            # La independencia se sigue de Vandermonde sobre C. También se
            # contrasta literalmente el rango tras reducir las raíces.
            mat = [[sum(hit[s]*wave(K, (i-j)*s) for s in hit)
                    for j in range(k)] for i in range(k)]
            rnk = rank(mat, FIELD)
            check(rnk == len(sites), "rango", z, sites, rnk)
            total.append((z, sum(hit.values()), rnk))
    return total


def powers():
    u, v, a, b = 368, 369, 633, 634
    exps = (660-u, 2*u-660, 4*(650-660), 650-2*u,
            2*(650-u)-a, b+2*(650-a-u), 2*v-a+b-1000,
            110+b//2+2*v, b-110+2*v)
    check(exps == (292, 76, -40, -86, -69, -68, -261, 1165, 1262),
          "exponentes", exps)
    check(max(exps[-2:]) < 2*a, "divisor alto", exps[-2:])
    check(4*(1000-a)+3 < 4*u and 2*v < 750,
          "coste de plantar y separación", u, v, a)
    residual = (292-u+2*24, 292+24-u, 2*24-u, 650-a-24)
    check(residual == (-28, -52, -320, -7), "limpieza", residual)
    representatives = (240+b+v, 528+v+b-650+v, 520+2*v)
    check(2*b-528-520 < 240 and max(representatives) < 2*a, "potencias simultáneas")
    return exps, residual, representatives


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    check(prime(FIELD) and pow(ROOT, ORDER, FIELD) == 1 and
          all(pow(ROOT, ORDER//p, FIELD) != 1 for p in (2, 3, 5, 7, 11, 13, 17)),
          "raíz primitiva")
    form = compare_forms(args.self_test)
    print("CONTROL_OK", "copias", copies(), "angular", angular(),
          "formas", form, "cuaternas", four_labels(),
          "pares", clean_pairs(), "pasos", signed_steps(),
          "proyección", projection(), "filas", actual_rows(), "dueños", owners(),
          "aproximantes", approximate(), "potencias", powers())


if __name__ == "__main__":
    main()
