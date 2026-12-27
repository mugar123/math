"""Control independiente de B-218. Aritmética exacta, sin ficheros auxiliares."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % h for h in range(2, isqrt(p) + 1))


def ord_p(z, p):
    require(z != 0, "valoración de cero", p)
    i = 0
    while z % p == 0:
        i += 1
        z //= p
    return i


def exterior(matrix):
    """Coeficientes de la cuña de las filas, incluidos todos los ceros."""
    n = len(matrix[0])
    terms = {0: 1}
    full = (1 << n) - 1
    for row in matrix:
        updated = defaultdict(int)
        for mask, a in terms.items():
            free = full ^ mask
            while free:
                bit = free & -free
                j = bit.bit_length() - 1
                # Añadir e_j al final y ordenarlo junto con los anteriores.
                sign = -1 if (mask >> j).bit_count() % 2 else 1
                updated[mask | bit] += sign * a * row[j]
                free ^= bit
        terms = updated
    require(len(terms) == comb(n, len(matrix)), "número de menores", n)
    return tuple(terms.values())


def evaluation(points, degree, exclude=None):
    cols = [(i, j, degree - i - j) for i in range(degree + 1)
            for j in range(degree - i + 1)]
    if exclude is not None:
        cols = [m for m in cols if any(a < b for a, b in zip(m, exclude))]
    return [[x**i * y**j * z**k for i, j, k in cols] for x, y, z in points]


def conics(mutant):
    # G = Y² - p² XZ. Módulo p la reducción es una recta doble.
    p, degree = 13, 4
    points = [(a*a, p*a, 1) for a in range(1, 2*degree + 2)]
    det, = exterior(evaluation(points, degree, (0, 2, 0)))
    h = len(points)
    val = ord_p(det, p)
    # Mutación real de (3). Tratar la recta Y=0 como coprima con G.
    prediction = Fraction(h*h, 4) - h
    require(val == degree and val < prediction, "testigo de recta excepcional", val)
    if mutant:
        require(val >= prediction, "factor doble admitido", p, degree, val, prediction)

    matrices = minors = gained = 0
    for p, degree in product((7, 11, 13), range(2, 6)):
        params = []
        for i in range(2*degree + 1):
            b = 2**(i+1)
            a = (1, -2, -1, 2)[i % 4]*b + p
            require(gcd(a, b) == 1 and (a*b) % p, "parámetro", a, b)
            params.append((a, b))
        pts = [(a*a, p*a*b, b*b) for a, b in params]
        vandermonde = prod(a*d - b*c for (a, b), (c, d) in combinations(params, 2))
        # La primera base racional sí reduce a base módulo p. La otra no.
        for excluded, power in [((0, 2, 0), degree), ((1, 0, 1), degree**2)]:
            mat = evaluation(pts, degree, excluded)
            delta, = exterior(mat)
            require(abs(delta) == p**power * abs(vandermonde) > 0,
                    "determinante binario", p, degree, excluded)
            # Dos pendientes con ordenada 1. Ninguna es el factor Y.
            groups = defaultdict(list)
            for i, (x, y, z) in enumerate(pts):
                slope = (z-y)*pow(x, -1, p) % p
                require(y*y == p*p*x*z and (y+slope*x-z) % p == 0,
                        "cónica proyectiva", p, i)
                groups[slope].append(mat[i])
            require(len(groups) == 2, "pendientes no separadas", p)
            budget = 0
            for rows in groups.values():
                coeff = exterior(rows)
                gain = len(rows)**2 // 4 - len(rows)//2
                require(gain == sum(i//2 for i in range(len(rows))),
                        "niveles sobre cónica", len(rows))
                require(any(coeff) and all(t % p**gain == 0 for t in coeff),
                        "menor de la cónica", p, degree, excluded)
                budget += gain
                gained += gain > 0
                minors += len(coeff)
            require(ord_p(delta, p) >= budget, "Laplace sobre cónica", p, degree)
            matrices += 1
    return matrices, minors, gained


def plane_gain(degree, size, label_degree):
    """Suma de las dimensiones forzadas en niveles 1, 2, ..."""
    if label_degree == 0:
        return sum(max(0, size - k*(k+1)//2) for k in range(1, degree+1))
    full = comb(degree+2, 2)
    return sum(max(0, size - full + comb(degree-k+2, 2))
               for k in range(label_degree, degree+1, label_degree))


def mixed():
    # Nodos de Newton en rectas verticales. La altura de una recta es libre.
    # En 11 están sobre Y=X salvo la columna i=1. En 13, sobre Y=X².
    # En 17, sobre Y=-X, y la predicción de niveles se alcanza.
    degree = 4
    pts, strips = [], defaultdict(list)
    for i in range(degree+1):
        x = i+1
        w = (78*(x+int(i == 1)) + 66*x*x) % 143
        w += 143*((-x-w)*pow(143, -1, 17) % 17)
        for j in range(degree-i+1):
            strips[i].append(len(pts))
            pts.append((x, w+2431*(j-2), 1))
    mat = evaluation(pts, degree)
    delta, = exterior(mat)
    # En orden lexicográfico, ∏(X-x_l)∏(Y-y_ik) da matriz triangular.
    exact = prod(factorial(i)*factorial(j)*2431**j
                 for i in range(degree+1) for j in range(degree+1-i))
    require(abs(delta) == exact > 0, "base de Newton")
    tested = minors = sharp = 0
    for p, d in ((11, 1), (11, 2), (13, 2), (13, 9), (17, 1)):
        # Para 11 usamos también el cuadrado de la recta. Para 13, X^7(Y-X²).
        eligible = []
        for i, indices in strips.items():
            residues = {(pts[k][0] % p, pts[k][1] % p) for k in indices}
            require(len(residues) == 1, "etiqueta exacta", i)
            (x, y), = residues
            value = (y-x)**d if p == 11 else (y+x if p == 17 else x**(d-2)*(y-x*x))
            eligible.append(value % p == 0)
        require(eligible == [True, p != 11, True, True, True], "curva", p, d)
        # Una distribución por cada vector de tamaños. El reparto de las
        # filas dentro de cada punto no afecta a la predicción de niveles.
        for sizes in product(*(range(len(idx)+1) if ok else (0,)
                               for idx, ok in zip(strips.values(), eligible))):
            h = sum(sizes)
            c = plane_gain(degree, h, d)
            require(2*d*(degree+1)*(c+h) >= h*h, "nivel polinómico", d, h)
            for chosen, idx in zip(sizes, strips.values()):
                remaining = len(idx) - chosen
                gain = plane_gain(degree, remaining, 0)
                require(9*(gain+2*remaining)**2 >= 8*remaining**3,
                        "nivel puntual", remaining)
                c += gain
            require(delta % p**c == 0, "valoración mixta", p, d, sizes)
            sharp += c == ord_p(delta, p)
            tested += 1
        # Todas las columnas posibles en los dos menores de un reparto mixto.
        for point in (True, False):
            block = [mat[k] for i, idx in strips.items() if (i == 1) == point
                     for k in idx]
            gain = plane_gain(degree, len(block), 0 if point else d)
            coeff = exterior(block)
            require(any(coeff) and all(z % p**gain == 0 for z in coeff),
                    "menor mixto", p, d, point)
            minors += len(coeff)
    require(sharp > 0, 'falta saturación del plano')
    return tested, minors, sharp


def resultant(monic, other):
    """Res de un mónico y otro polinomio, de mayor a menor potencia."""
    a, b = len(monic)-1, len(other)-1
    rows = [[0]*i+monic+[0]*(b-1-i) for i in range(b)]
    rows += [[0]*i+other+[0]*(a-1-i) for i in range(a)]
    value, = exterior(rows)
    return value


def bad_fibres():
    # G=(Y-X-A)(Y-2X-B)-m es absolutamente irreducible para m≠0.
    # U=F_1. En a=1,2 sus valores son -(c-A), c-B.
    trials = bad = drop = 0
    for A, B, m in [(2, 8, -9), (0, 0, 55), (-3, 4, 91), (3, 16, 13)]:
        outer = resultant([1, -A-B, A*B-m], [-1, A+B, -A*B])
        require(outer == m*m > 0, "resultante exterior", A, B, m, outer)
        for p in (3, 5, 7, 11, 13, 17, 19, 23):
            found = []
            for c in range(p):
                first, last = 2*c-A-B, -3*c+2*A+B
                inner = resultant([1, -3, 2], [first, last])
                require(inner == -(c-A)*(c-B), "especialización", p, c)
                f0 = (c-A)*(c-B)-m
                drop += first % p == 0 and f0 % p == 0
                for a in range(p):
                    # Tres valores bastan para un polinomio de grado dos, p≥3.
                    line = all(((c+(a-1)*x-A)*(c+(a-2)*x-B)-m) % p == 0
                               for x in (0, 1, 2))
                    if line:
                        require(inner % p == 0 and outer % p == 0,
                                "recta no señalada", p, c, a)
                        found.append((c, a))
                    trials += 1
            require(len(found) == 2*int(m % p == 0), "rectas en la fibra", p, found)
            bad += bool(found)
    require(bad and drop, "sin especialización degenerada")
    return trials, bad, drop


def strips_and_wronskians():
    # Y^a = X^b, abscisa positiva. Pesos enteros en unidades 1/(19a).
    tested = determinants = 0
    for a, b in ((2, 3), (3, 5), (4, 7)):
        for y_weight in (14*a, 14*b-1, 14*b, 14*b+1, 28*b):
            x_weight = 14*a
            lead_x = b*x_weight >= a*y_weight
            w = max(b*x_weight, a*y_weight)
            require(w >= 2*y_weight, "caso de la variante entera")
            for D in (4, 13, 37, 128):
                limit = D*19*a
                points = [(i, j) for i in range(limit//x_weight+1)
                          for j in range((limit-i*x_weight)//y_weight+1)
                          if (i < b if lead_x else j < a)]
                # La suma por tiras se contrasta con enumeración en el triángulo.
                step, other, count = (y_weight, x_weight, b) if lead_x else (
                    x_weight, y_weight, a)
                length = total = 0
                for k in range(count):
                    size = max(0, 1+(limit-other*k)//step)
                    length += size
                    total += size*k*other + step*comb(size, 2)
                vals = [a*i+b*j for i, j in points]
                require(len(set(vals)) == len(vals) == length
                        and total == sum(x_weight*i+y_weight*j for i, j in points),
                        "base de la cúspide", a, b, y_weight, D)
                if D == 128:
                    measured = Fraction(2*total, 19*a*length*(length-1))
                    expected = Fraction(x_weight*y_weight, 19*a*w)
                    require(abs(measured-expected) < Fraction(2, D),
                            "exponente de las tiras", measured, expected)
                if D == 4:
                    # Wronskianos en X=1, despejando a^k en la derivada k.
                    for k in range(1, min(len(vals), 9)+1):
                        wronskian, = exterior(
                            [[prod(z-a*t for t in range(h)) for z in vals[:k]]
                             for h in range(k)])
                        require(wronskian == prod(y-x for x, y in combinations(vals[:k], 2))
                                and wronskian != 0, "wronskiano", a, b, y_weight, k)
                        determinants += 1
                tested += 1
    return tested, determinants


def log_bounds(z):
    h = (z-1)/(z+1)
    require(0 < h < 1, "intervalo del logaritmo")
    k = 15
    lower = sum(2*h**(2*i+1)/(2*i+1) for i in range(k))
    return lower, lower+2*h**(2*k+1)/((2*k+1)*(1-h*h))


def lower_digits(lo, hi):
    digits = [isqrt(10**16*t.numerator//t.denominator) for t in (lo, hi)]
    require(0 < lo < hi and digits[0] == digits[1], "decimales no certificados", digits)
    return digits[0]


def scales():
    # Extremos racionales de un intervalo que cubre todo el compacto.
    e_low = sum(Fraction(1, factorial(i)) for i in range(19))
    e_high = e_low+Fraction(20, 19*factorial(19))
    left, right = Fraction(11, 30), Fraction(37, 100)
    require(left < 1/e_high < 1/e_low < right, "encaje de 1/e")
    for u in (left, right):
        k, q, d = 1-2*u, (1-u)/2, (3*u-1)/2
        require(u/2 < k < q < u and q-k == u-q == d, "orden de potencias", u)
        require(Fraction(39, 100)+u/2 < 1-u and 3*u/2 < 1-u,
                "resto de (7) y reintegro", u)
        # Para A≥1 la suma de normas dividida por √A es mayor en A=1.
        require(22*u-4 > 0 and (22*u-4)**2 > 32*u, "margen de (2)", u)
        eps = Fraction(1, 200)
        r0, r1 = u-eps, q-eps/2
        b0, b1 = 2*u-2*eps/3, u+q-eps/8
        require(q < r0 < u and 0 < r1 < u and
                2*u > b0 > u+r0+eps/4 and 2*u > b1 > u+r1+eps/4 and
                min(b0, b1) > 1-u+Fraction(1, 100),
                "tamaños de (11)", u)
        require(b0+q-r1 < 2*u and b1+q < 2*u+k, "coste de residuos", u)
        require(2*u+2*k-q == 1-d == 3*(1-u)/2 and 2*u+3*d < 1
                and 3*d < u and 3*u-(2*u+q) == d, "escala de (16a)", u)
        require(2*u < 1 and 1-d < Fraction(97, 100) and 2-5*u > 0,
                "costes de (19) y centros", u)
    log2lo, log2hi = log_bounds(Fraction(2))
    bounds = []
    for lo, hi, (a, b) in [(1/e_high, 1/e_low, (1-log2hi, 1-log2lo)),
                           (right, right, log_bounds(1/(2*right)))]:
        wide = lower_digits(3*a*a/(8*hi), 3*b*b/(8*lo))
        band = lower_digits(3*log2lo**2/(16*hi**3), 3*log2hi**2/(16*lo**3))
        bounds.append((wide, band))
    return bounds


def representative(labels, residue):
    m = prod(labels)
    value = sum(residue[p]*(m//p)*pow(m//p, -1, p) for p in labels)
    return 1+(value-1) % m


def discrepancy(n, ps, weights, omega, counts, waste):
    # C = H m y A = H sum_p w_p / p. El peso se ha hecho entero de antemano.
    H = prod(ps)
    C = sum(H//p for p in ps)
    A = sum(weights[p]*(H//p) for p in ps)
    coeff = {p: C*weights[p]-A for p in ps}
    require(sum(coeff[p]*(H//p) for p in ps) == 0, "peso no centrado")
    error = sum(sum(coeff[p] for p in hit)**2 for hit in omega.values())
    diag = sum(sum(coeff[p]**2 for p in hit) for hit in omega.values())
    diagonal_mean = sum((coeff[p]*(H//p))**2 for p in ps)
    roundoff = sum(2*coeff[p]*coeff[q]*(H*counts[p, q]-n*(H//(p*q)))
                   for p, q in combinations(ps, 2))
    require(H*H*(error-diag)+n*diagonal_mean == H*roundoff, "identidad de (19)")
    require(error <= 2*waste*max(map(abs, coeff.values()))**2
            + sum(map(abs, coeff.values()))**2, "cota de (19)")
    return C, A


def integer_profiles():
    P, n, K = 64, 80000, 20
    Q = tuple(p for p in range(P+1, isqrt(n)+1) if prime(p))
    S = tuple(p for p in Q if p <= 2*P)
    A = set(p for p in S if 2*p <= 3*P)
    s = len(S)
    scale = prod(S)
    require((K-1)*P**2 < n <= K*P**2 < P**3, "techo")
    totals = Counter()
    for model in range(12):
        residue = {}
        for j, p in enumerate(Q):
            if model == 0:
                x = n//2
            elif model == 1:
                x = n//2 if p in S[::2] else p*p+j
            elif model == 2:
                x = n//3 if p in S[1::2] else 2*n//3
            elif model == 3:
                x = 4*P**3
            elif model == 4:
                x = 0
            elif 5 <= model <= 7 and j < s+14:
                pair = ((1, n), (2, n-1), (n//2, n//2+1))[model-5]
                x = pair[j % 2]
            else:
                x = ((j+1)**model + n//(j+model)) % p
            residue[p] = x % p
        all_hits = defaultdict(list)
        for p in Q:
            for y in range(residue[p] or p, n+1, p):
                all_hits[y].append(p)
        d = {y: sum(p <= 2*P for p in hit) for y, hit in all_hits.items()}
        extremes = [v for v in d.values() if v*v > 4*s]
        require(sum(extremes) <= 2*s and sum(x*x for x in extremes) <= 2*s*s,
                "cola extrema")
        totals["tail"] += len(extremes)
        # Recuento por ternas, una vez por cada elección posible del tercero.
        by_row = Counter()
        weighted = Counter()
        seen = set()
        for triple in combinations(S, 3):
            y = representative(triple, residue)
            if y > n or d[y]**2 > 4*s:
                continue
            for r in triple:
                e = tuple(p for p in triple if p != r)
                z, m = representative(e, residue), prod(e)
                t, rem = divmod(y-z, m)
                require(0 <= t < K and rem == 0 and (e, r) not in seen, "unicidad")
                seen.add((e, r))
                by_row[e] += 1
                if A.issuperset(e):
                    weighted[y] += 2*P*(scale//r)
                c = next(p for p in S if p not in e)
                b = e[0] - e[1]
                if r == c:
                    totals["exception"] += 1
                else:
                    require((c*residue[r]-(c*z-b*m))*pow(m, -1, r) % r == (c*t+b) % r,
                            "carta racional", e, r)
                for j in (0, -K, K, -m, n**2):
                    Y = z+j*m
                    require(Y % e[0] == residue[e[0]] and Y % e[1] == residue[e[1]]
                            and (t-j) % r == (residue[r]-Y)*pow(m, -1, r) % r,
                            "representantes", e, r, j)
                    totals["lifts"] += 1
        require(2*sum(by_row.values()) ==
                sum(v*(v-1)*(v-2) for v in d.values() if v*v <= 4*s),
                "marcas por sitio")
        rows = list(combinations(S, 2))
        w_s = sum(max(0, v-1) for v in d.values())
        # Reintegro de un sitio real por fila. Todas las rectas elegidas
        # pasan por la ordenada del sitio, y usamos pendiente cero.
        chosen = {}
        for y, h in all_hits.items():
            if d[y] < 3 or d[y]**2 > 4*s:
                continue
            for e in combinations([p for p in h if p <= 2*P], 2):
                if e not in chosen or d[chosen[e]] < d[y]:
                    chosen[e] = y
        counts_y = Counter(chosen.values())
        vs = Counter(r for e, y in chosen.items() for r in all_hits[y]
                     if r <= 2*P and r not in e)
        require(all(f <= comb(d[y], 2) for y, f in counts_y.items()),
                "filas con el mismo origen")
        bound = 2*len(rows)**2+sum(d[y]*f*f for y, f in counts_y.items())
        require(sum(x*x for x in vs.values()) <= bound, "norma del reintegro")
        totals["returned"] += sum(vs.values())
        for sub in (rows, rows[:1], rows[::3], list(combinations(sorted(A), 2))):
            selected = set(sub)
            f = sum(pair in selected for y, hit in all_hits.items()
                    if d[y]**2 <= 4*s for pair in combinations(hit, 2))
            require(2*f*f <= w_s*(2*f+sum(by_row[e] for e in sub)),
                    "transferencia por subfamilia", model, len(sub))
            totals["sub"] += 1
        for ps in (S, Q):
            omega = {}
            for y, values in all_hits.items():
                hit = [p for p in values if p <= ps[-1]]
                if len(hit) >= 2:
                    omega[y] = hit
            waste = sum(len(h)-1 for h in omega.values())
            counts = {e: 1+(n-representative(e, residue))//prod(e)
                      for e in combinations(ps, 2)}
            require(sum(len(h)**2 for h in omega.values()) ==
                    2*sum(counts.values()) + sum(map(len, omega.values())),
                    "masa cuadrática")
            require(all(abs(p*q*k-n) < p*q for (p, q), k in counts.items()),
                    "redondeo por pareja")
            wx = {p: int(p in A) for p in ps}
            wy = {p: P*(scale//p) if p in S else 0 for p in ps}
            C, ax = discrepancy(n, ps, wx, omega, counts, waste)
            c, ay = discrepancy(n, ps, wy, omega, counts, waste)
            require(C == c, "masa común")
            totals["dispersion"] += 2
            # Versión finita de la extracción con tolerancia 1/2 y dos cortes
            # absolutos para absorber el coste de los extremos de la terna.
            f2 = mass = lower = 0
            for y, hit in omega.items():
                D = len(hit)
                x, v = sum(wx[p] for p in hit), sum(wy[p] for p in hit)
                if d[y]**2 > 4*s or x < 2 or v < 4*scale:
                    continue
                require(weighted[y] >= x*(x-1)*(v-2*scale), "tercer primo ponderado")
                if 2*abs(C*x-ax*D) > ax*D or 2*abs(C*v-ay*D) > ay*D:
                    continue
                mass += D
                f2 += D**2
                lower += weighted[y]
                totals["sites"] += 1
            require(32*C**3*mass*lower >= ax*ax*ay*f2*f2 and mass <= 2*waste,
                    "transferencia ponderada", model, len(ps))
    names = ("tail", "exception", "lifts", "returned", "sub", "dispersion", "sites")
    require(all(totals[x] > 0 for x in names), "bloque de perfiles vacío", totals)
    return tuple(totals[x] for x in names)


def rational_centers():
    # c=-a/b, G=bY-X²+a. La primera coordenada es siempre el producto.
    P, n, K = 64, 80000, 20
    S = [p for p in range(P+1, 2*P+1) if prime(p)]
    singular = lifted = charged = 0
    for b in (2, 3, 67, 71):
        inner = [p for p in S if b % p != 0]
        a = b*P**2+(inner[0]*inner[1])**2 % b
        require(gcd(a, b) == 1 and a+b*n < P**4, "altura racional")
        inner_set = set(inner)
        res = {p: (-a*pow(b, -1, p) % p if p in inner_set else 0) for p in S}
        singular += len(S)-len(inner)
        count = 0
        for e in combinations(S, 2):
            x = prod(e)
            y, rem = divmod(x*x-a, b)
            if rem:
                continue
            require(inner_set.issuperset(e) and abs(y) <= 4*P**5
                    and (y-representative(e, res)) % x == 0,
                    "origen racional", a, b, e)
            count += 1
        require(count > 0, "ningún representante", b)
        lifted += count
        pair_bill = bill = 0
        for triple in combinations(S, 3):
            y = representative(triple, res)
            if y > n:
                continue
            k = sum(p in inner_set for p in triple)
            bill += comb(k, 2)
        for p in inner:
            for q in S:
                if q != p:
                    pair_bill += 1+(n-representative((p, q), res))//(p*q)
        require(bill <= pair_bill <= len(inner)*len(S)*K, "coste de centros", a, b)
        charged += bill
    require(singular and charged, "centros sin coste")
    return singular, lifted, charged


def example_sites():
    # Tres filas en el mismo grupo, con una diagonal y una tercera llegada.
    P, n, K = 20000, 470000000000, 1175
    require((K-1)*P**2 < n <= K*P**2 < P**3, "intervalo de sitios")
    first = (23689, 25693)
    second = (21517, 28307)
    third = (23011, 26737)
    special = 20011
    ps = sorted((*first, *second, *third, special))
    require(all(prime(p) and 2*P < 2*p <= 3*P for p in ps), "primos de la prueba")
    anchor = 235866785622
    cases = equal_origin = same = different = 0
    witnesses = []
    for move in (0, -special, special, 2*special):
        centers = (anchor, anchor+move, 238252016778)
        res = {special: anchor % special}
        for e, y in zip((first, second, third), centers):
            for p in e:
                res[p] = y % p
        # Primer procedimiento. Resolver exactamente todas las ternas.
        sites = defaultdict(set)
        for t in combinations(ps, 3):
            y = representative(t, res)
            if n <= 2*y <= 2*n:
                sites[y].update(t)
        accept = {y: sorted(h) for y, h in sites.items()
                  if len(h)**2 <= 4*len(ps)
                  and all(2*K*abs(p-q) > 81*P for p, q in combinations(h, 2))}
        for e, y in zip((first, second, third), centers):
            require(y in accept and set((*e, special)) <= set(accept[y])
                    and (y-1)//prod(e) == 387, "llegada no encontrada")
        for a, b in ((1, 1), (3, 2), (9, 9), (22, 7), (100, 100)):
            by_site = defaultdict(set)
            for y, hit in accept.items():
                taken = defaultdict(set)
                for e in combinations(hit, 2):
                    m = prod(e)
                    i, z = divmod(y-1, m)
                    z += 1
                    require(i and 2*K*(n-1) <= 81*P*P*i*(i+1), "ventana en M")
                    require(not taken[i].intersection(e), "mismo sitio e índice")
                    taken[i].update(e)
                    for r in set(hit).difference(e):
                        key = r, m % r, i, a*m//(P*P), 4*b*z//(9*P*P)
                        by_site[key].add((e, y))
            # Segundo procedimiento. Cada r encuentra por división el único
            # índice posible en cada fila. No se resuelve ninguna terna.
            by_prime = defaultdict(set)
            for r in ps:
                for e in combinations([p for p in ps if p != r], 2):
                    z, m = representative(e, res), prod(e)
                    i = (res[r]-z)*pow(m, -1, r) % r
                    y = z+i*m
                    if 2*y < n or y > n:
                        continue
                    hit = sorted(p for p in ps if (y-res[p]) % p == 0)
                    if len(hit)**2 > 4*len(ps) or any(
                            2*K*(q-p) <= 81*P for p, q in zip(hit, hit[1:])):
                        continue
                    key = (r, m % r, i, a*m//P**2, 4*b*z//(9*P**2))
                    by_prime[key].add((e, y))
            require(by_site == by_prime, "métodos incompatibles", a, b, move)
            M = sum(map(len, by_site.values()))
            for low, high in ((1, 3), (2, 2), (3, 3), (4, 9)):
                retained = mass2 = diag = off = 0
                for (r, _, i, _, _), edges in by_site.items():
                    h = len(edges)
                    if not low <= h <= high:
                        continue
                    retained += h
                    mass2 += h*h
                    for (e, y), (f, x) in combinations(sorted(edges), 2):
                        ma, mb = prod(e), prod(f)
                        za, zb = y-i*ma, x-i*mb
                        dm, dz = ma-mb, za-zb
                        require(0 < abs(dm)*a < P*P and 4*abs(dz)*b < 9*P*P,
                                "anchura de celda", r, e, f)
                        require(gcd(ma, mb) == 1 and gcd(dm, dz) % r == 0,
                                "aristas compartidas o sin divisor común")
                        require(y-x == r*(i*(dm//r)+dz//r), "dos diferencias")
                        equal_origin += dz == 0
                        if x == y:
                            diag += 2
                        else:
                            off += 2
                require(mass2 == retained+diag+off and 2*diag <= M,
                        "descomposición y diagonal", move, a, b, low, high)
                if (a, b, low) == (1, 1, 1):
                    witnesses.append((M, diag, off))
                same += diag
                different += off
                cases += 1
    require(witnesses[0][1:] == (2, 4) and witnesses[1][1:] == (0, 6)
            and equal_origin > 0, "testigos de la separación", witnesses)
    return cases, equal_origin, same, different, witnesses


def rank(rows, p):
    a = [list(row) for row in rows]
    h = 0
    for j in range(len(a[0])):
        pivot = next((k for k in range(h, len(a)) if a[k][j] % p), None)
        if pivot is None:
            continue
        a[h], a[pivot] = a[pivot], a[h]
        for k in range(h+1, len(a)):
            value = a[k][j]
            if value % p:
                for t in range(j, len(a[k])):
                    a[k][t] = (a[k][t]*a[h][j]-value*a[h][t]) % p
        h += 1
    return h


def field_model():
    # Matrices lineales completas de 17 variables, sin proyectar las etiquetas.
    splits = fibres = ranks = directions = 0
    for q in (5, 7, 11, 13, 17):
        params = tuple(range(1, q))
        s, k = len(params)*q**6, q**5
        double = s*(q**6-1)*k//2
        one = q**12-2*q**11+k
        require(q**17+double+s*one <= q**19 and q**11+(q**6-1)*k+one == q**12,
                "espacio y clases del modelo", q)
        parts = (combinations(params, q//2) if q < 10
                 else (params[::2], params[:q//2]))
        for A in parts:
            B = sorted(set(params)-set(A))
            splits += 1
            label = {}
            for t in params:
                eqs = [[0]*17 for _ in range(6)]
                for i in range(5):
                    eqs[i][i], eqs[i][i+5], eqs[i][i+10] = 1, t, t*t
                eqs[5][10], eqs[5][15], eqs[5][16] = int(t in B)*t*t, t, t*t
                label[t] = eqs
            for number, expected in ((1, 6), (2, 12), (3, 17)):
                for subset in combinations(params, number):
                    rows = [eq for t in subset for eq in label[t]]
                    require(rank(rows, q) == expected, "fibra en (20)", q, A, subset)
                    fibres += 1
            # v=0 elimina la penúltima coordenada. Cada k forma cinco ecuaciones.
            lab = {t: [eq[:15]+eq[16:] for eq in rows] for t, rows in label.items()}
            index = [[int(j == 10+i or (i == 0 and j == 15)) for j in range(16)]
                     for i in range(5)]
            N = comb(len(A), 2)*q**11
            slopes = Counter()
            for a, b in combinations(A, 2):
                base = lab[a]+lab[b]
                require(rank(base, q) == 11 and rank(base+index, q) == 16,
                        "filas e índices", q, a, b)
                for t in B:
                    h = (t-a)*(t-b)*pow(t*t, -1, q) % q
                    slopes[t, h] += 1
                    form = [x-h*y for x, y in zip(lab[t][0], lab[t][5])]
                    require(rank(base+lab[t], q) == 16 and rank(base+[form], q) == 11
                            and rank([form], q) == 1, "intercepto", q, a, b, t)
                    ranks += 1
            for t in B:
                require(rank(lab[t], q) == 6 and rank(index+lab[t], q) == 10
                        and lab[t][-1] == [t*t*x for x in index[0]],
                        "índice prefijado", q, t)
                directions += 1
            # Una ecuación no trivial para el intercepto deja q^10 filas por
            # cada pareja de parámetros. Usar N'=q^12 es el peor caso del tope.
            mult = max(slopes.values())*q**10
            require(2*max(slopes.values()) <= len(A) and
                    len(B)*(q**4*q**12+k*mult) <= 2*k*q**12,
                    "subfamilias del modelo", q)
            require(len(B)*q**10*(N//q**5)**2 == len(B)*N*N and
                    q*len(B)*q**6*(N//q)**2 == len(B)*k*N*N,
                    "dos energías", q)
    return splits, fibres, ranks, directions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="admitir una recta doble")
    args = parser.parse_args()
    conic = conics(args.self_test)
    plane = mixed()
    exceptional = bad_fibres()
    curves = strips_and_wronskians()
    integers = integer_profiles()
    centers = rational_centers()
    sites = example_sites()
    field = field_model()
    coefficients = scales()
    print("CONTROL_OK", "cónicas", conic, "plano", plane, "resultantes", exceptional,
          "tiras", curves, "perfiles", integers, "centros", centers,
          "sitios", sites, "modelo", field,
          "coeficientes x10^8", coefficients)


if __name__ == "__main__":
    main()
