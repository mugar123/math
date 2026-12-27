"""B-335. Controles exactos de las identidades de la prueba."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd


class Violation(ValueError):
    """Una identidad o distinción del informe no se cumple."""


def need(statement, label):
    if not statement:
        raise Violation(label)


def scales(fault):
    a, b, u, v, lam = 367900, 367910, 367940, 367950, 18000
    lower_e = sum(F(1, factorial(j)) for j in range(10))
    need(1000000 < a * lower_e and a < b < u < v < 500000, "franjas")
    unit = 1000000
    full = 2 * v + lam - unit
    sampled = 2 * 51905 + lam - b
    common = 104000 + lam - 368000
    if fault == "partes":
        full += 1000
    dense_cost = tuple(j * full + (j-1)*b for j in (1, 2, 3))
    need(max(dense_cost) == -2480 and full == sampled, "partes")
    need(3 * common + 2 * 367950 == -2100, "traslado")
    need(3*common + 2*367950 + 1240 < 0 and b-51905-a < 0, "ventanas")
    need(a + 2*u > unit and unit-2*v == 264100 and unit-2*u == 264120, "índices")
    h = (1+1)*(1+2)//2
    need(4*h*(h+1)+2 == 50, "potencia")
    return dense_cost


def visits(fault):
    # Una sola asignación con un centro compartido, visitas múltiples y sin color.
    n = 5689
    low, left, right = (11, 13, 17), (19, 23), (29, 31)
    labels = low + left + right
    a = {p: (1471 if p in (17, 31) else 1371) % p for p in labels}
    inc = {x: {p for p in labels if (x-a[p]) % p == 0} for x in range(1, n+1)}
    rounds = {}
    for q, l in product(left, right):
        m = q*l
        y = 1 + (a[q]-1 + q*(a[l]-a[q])*pow(q, -1, l)) % m
        sites = tuple(range(y, n+1, m))
        need(sites == tuple(x for x in inc if {q, l} <= inc[x]), "crt")
        for p in low:
            need(sum(p in inc[x] for x in sites) <= 1, "unicidad")
        rounds[m] = sites
    size = sum(map(len, rounds.values()))
    expected = sum(len(set(left) & hits)*len(set(right) & hits) for hits in inc.values())
    if fault == "multiplicidad":
        size = len(set().union(*rounds.values()))
    need(size == expected, "multiplicidad")

    # (16), con el principal negativo exacto y los redondeos por pareja.
    H = [hits for hits in inc.values() if len(hits) >= 2]
    excess = sum(len(hits)-1 for hits in H)
    s = sum(F(1, p) for p in low)
    for k in range(len(low)+1):
        for chosen in combinations(low, k):
            mass = sum(F(1, p) for p in chosen)/s
            c = {p: int(p in chosen)-mass for p in low}
            lhs = sum(sum(c[p] for p in hits if p in low)**2 for hits in H)
            diag = sum(sum(c[p]**2 for p in hits if p in low) for hits in H)
            base = -sum(n*c[p]**2/(p*p) for p in low)
            rest = sum(2*c[p]*c[q]*(sum(p in h and q in h for h in H)-F(n,p*q))
                       for p, q in combinations(low, 2))
            if fault == "diagonal":
                base = 0
            need(diag <= 2*excess and lhs == diag+base+rest, "diagonal")

    accepted = corrected = total = F(0)
    independent = independent_crt = F(0)
    ignored = 0
    for m, sites in rounds.items():
        y = sites[0]
        for t, x in enumerate(sites):
            active = sorted(set(low) & inc[x])
            if not active:
                ignored += 1
            r = max(1, len(active))
            total += F(len(active), r)
            # Lista con una corrección por índice. (21) rompe el coste.
            shift = -t if fault != "signo" else t
            accepted += F(sum((t+shift) % p == 0 for p in active), r)
            for p in low:
                z = x if fault == "clase" else a[p]
                lifted = (z-y + m*shift) % p == 0
                independent += F(int(lifted), p)/s
                raw = (a[p]-y)*pow(m, -1, p) % p
                independent_crt += F(int(raw == t), p)/s
                if p in active:
                    corrected += F(int(lifted), r)
                    need(raw == t, "índice")
            # (8) para dos imágenes enteras, incluyendo la pendiente negativa.
            for slope, intercept in ((-1, n+1), (2, 0)):
                x1, x2 = sites[0], sites[-1]
                ax, bx = slope*x1+intercept, slope*x2+intercept
                A, B, C = ax-bx, x1*bx-x2*ax, x1-x2
                if fault == "afín":
                    B = -B
                need(A*x+B == C*(slope*x+intercept), "afín")
                for p in active:
                    target = (slope*a[p]+intercept) % p
                    need((A*a[p]+B-C*target) % p == 0, "segunda")
    need(accepted == corrected == total and total == size-ignored and 0 < ignored < size,
         "signo")
    need(independent == independent_crt and independent < total, "clase")
    return size, ignored, str(independent/size), str(total/size)


def polynomial(seq):
    coeff = list(seq)
    while len(coeff) > 1 and coeff[-1] == 0:
        coeff.pop()
    return tuple(coeff) or (0,)


def add(a, b):
    c = [0]*max(len(a), len(b))
    for f in (a, b):
        for i, t in enumerate(f):
            c[i] += t
    return polynomial(c)


def multiply(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return polynomial(c)


def evaluate(f, x):
    return sum(c*x**i for i, c in enumerate(f))


def sylvester(f, g):
    # Polinomios en Y con coeficientes en Z[X], en grados crecientes.
    u, v = len(f)-1, len(g)-1
    rows = []
    for coeff, count in ((f, v), (g, u)):
        for j in range(count):
            rows.append(((0,),)*j+coeff+((0,),)*(count-1-j))
    answer = (0,)
    for perm in permutations(range(u+v)):
        odd = sum(perm[j] > perm[k] for j, k in combinations(range(u+v), 2)) % 2
        term = (-1 if odd else 1,)
        for i, j in enumerate(perm):
            term = multiply(term, rows[i][j])
        answer = add(answer, term)
    return answer


def scalar_resultant(f, g):
    return sylvester(tuple((x,) for x in f), tuple((x,) for x in g))[0]


def resultants(fault):
    # Intersecciones auténticas y coincidencias accidentales, incluida la parte entera.
    f = ((0, -1), (1,))
    g = ((1, -2), (1,))
    good = ((2, -3), (1,))
    impostor = ((-9, -3), (1,))
    content = ((-13, -1), (1,))
    h = sylvester(f, g)
    need(evaluate(h, 1) == 0 and len(h) == 2, "resultante")
    need(scalar_resultant(h, sylvester(f, good)) == 0, "común")
    bad = scalar_resultant(h, sylvester(f, impostor))
    if fault == "ternas":
        bad = scalar_resultant(h, sylvester(f, good))
    need(abs(bad) == 11 and evaluate(sylvester(f, impostor), 1) % 11 == 0, "ternas")
    need(gcd(*sylvester(f, content)) == 13, "contenido")

    # Especialización compleja de X^2+1, con raíz 5 módulo 13.
    up = ((-1, -1, -1), (1,))
    down = ((-2, -1, -2), (1,))
    first, second = sylvester(f, up), sylvester(f, down)
    need(len(first) == 3 and evaluate(first, 5) % 13 == 0, "raíz")
    need(scalar_resultant(first, second) == 0 and
         scalar_resultant(first, sylvester(up, down)) == 0, "factor")

    # En X=0 caen los dos grados, con raíces finitas diferentes.
    f2 = ((-1,), (1,), (0, 1))
    g2 = ((-2,), (1,), (0, 1))
    projected = evaluate(sylvester(f2, g2), 0)
    if fault == "infinito":
        projected = scalar_resultant((-1, 1), (-2, 1))
    need(projected == 0 and scalar_resultant((-1, 1), (-2, 1)) != 0, "infinito")
    return h, bad, first, sylvester(f2, g2)


def rational_changes(fault):
    # La parte acotada del Vandermonde y los pasos coprimos de §2.3.
    D = 6 if fault != "interpolación" else 12
    determinants = []
    for m in (11*13, 17*19):
        pts = [1+t*m for t in (0,1,3)]
        need(all((x*x-x) % D == 0 for x in pts), "interpolación")
        a, b, c = pts
        det = (c-b)*(c-a)*(b-a)
        need(det == 6*m**3 and det % D == 0, "pasos")
        determinants.append(det)
    need(gcd(*determinants) == D, "coprimos")
    P, Q = (5,0,1), (1,1)
    res = scalar_resultant(P, Q)
    for x in (1,2,5):
        need(evaluate(P, x) % evaluate(Q, x) == 0 and res % evaluate(Q, x) == 0, "divisor")
    # P_i(t)=G(y_i+m_i t) conserva la misma expresión en X.
    for m in (11*13, 17*19):
        y = 31
        square = multiply((-y,1), (-y,1))
        linear = multiply((2*y+1,),(-y,1))
        constant = (y*y+y,) if fault != "índice_global" else (y*y,)
        need(add(add(square, linear), constant) == (0,1,1), "índice_global")
        need(F(1, m*m).denominator == m*m, "denominador cuadrático")
    return D, res


def lift(fault):
    # G=X²-2, H=Y²-2, Z=X+2Y. Hay dos órbitas racionales de pares.
    P, Q = (0, -28, 0, 2), (0, 26, 0, -1)
    D = 24 if fault != "denominador" else 12
    need(add(P, multiply((2,), Q)) == (0, D), "denominador")

    def reduce_pair(poly, value):
        out = [0, 0]
        for j, a in enumerate(poly):
            out[j % 2] += a*value**(j//2)
        return polynomial(out)

    p, x = 7, 3
    costs = []
    for y, value in ((3, 18), (-3, 2)):
        z = x+2*y
        for num, t in ((P, x), (Q, y)):
            square = reduce_pair(multiply(num, num), value)
            need(square == (2*D*D,) and (evaluate(num, z)-D*t) % p == 0, "raíces")
        if fault == "órbita":
            value = 20-value
        U = (-value, 0, 1)
        need(evaluate(U, z) % p == 0, "órbita")
        for a, b, c in ((1, -1, 0), (1, 1, 0), (1, 0, -3), (0, 0, 0)):
            W = add(add(multiply((a,), P), multiply((b,), Q)), (c*D,))
            exact = reduce_pair(W, value) == (0,)
            modular = (a*x+b*y+c) % p == 0
            need(not exact or modular, "ida")
            if not exact:
                resultant = scalar_resultant(U, W)
                need(resultant != 0 and (not modular or resultant % p == 0), "vuelta")
                if modular:
                    costs.append(resultant)
    need(len(costs) == 2, "accidente")
    return tuple(costs)


def common_field(fault):
    # Varianza para la ley uniforme sobre el plano, antes de quitar A=0.
    r = 5
    field = range(r)
    weights = {(m,c):F((2*m*c+3*c+m*m+2) % 7, 7) for m,c in product(field, repeat=2)}
    mean = sum(weights.values())/(r*r)
    exact = F(0)
    for m in field:
        row_mean = sum(weights[m,c] for c in field)/r
        exact += sum((weights[m,c]-row_mean)**2 for c in field)/(r**3)
    variance = restricted = F(0)
    for a, b in product(field, repeat=2):
        intercepts = [(b-m*a) % r if fault != "marcas" else b for m in field]
        values = [weights[m,c] for m,c in enumerate(intercepts)]
        value = (sum(values)/r-mean)**2
        variance += value/(r*r)
        if a:
            need(len(set(intercepts)) == r, "marcas")
            restricted += value/(r*(r-1))
    need(variance == exact and restricted <= F(r, r-1)*variance <= F(1, r-1), "campo")
    return str(variance), str(restricted)


def weighted(fault):
    # Coincidencias de rectas Y=A X+B. No se suponen coprimas las pendientes.
    rows = ((1, 0), (2, -1), (3, -2), (3, 9), (1, 13), (2, -1))
    primes = (11, 13, 17)
    raw = ((5, 2, 1), (1, 5, 2), (2, 1, 6), (7, 1, 1), (1, 4, 1), (1, 1, 2))
    total = sum(map(sum, raw))
    points = range(len(rows))
    colors = range(len(primes))
    mu = {(i, j): F(raw[i][j], total) for i in points for j in colors}
    # La mezcla usada en (10) tiene marginal de color distinta de las dos originales.
    ref = {(i,j):F(1, len(points)*primes[j])/sum(F(1, p) for p in primes)
           for i in points for j in colors}
    first = mu
    divisor = 2 if fault != "mezcla" else 1
    mu = {ix:(first[ix]+ref[ix])/divisor for ix in first}
    nu = [sum(mu[i,j] for i in points) for j in colors]
    need(sum(nu) == 1 and all(nu[j] >= sum(ref[i,j] for i in points)/2
                              for j in colors), "mezcla")
    sigma = [sum(mu[i,j] for j in colors) for i in points]
    tau, omega = min(nu), max(mu.values())
    terms = []
    for order in (2, 3):
        mass = recomputed = F(0)
        count = 0
        for indices in product(points, repeat=order):
            i, j = indices[:2]
            A, B = rows[i]
            D, E = rows[j]
            if order == 2:
                test = gcd(A-D, B-E)
            else:
                C, G = rows[indices[-1]]
                test = (A-D)*(G-B)-(C-A)*(B-E)
            if test == 0:
                continue
            for col, p in enumerate(primes):
                if test % p != 0:
                    continue
                count += 1
                conditional, joint = F(1), F(1)
                for pos in indices:
                    joint *= mu[pos, col]
                    conditional *= mu[pos, col]/nu[col]
                mass += nu[col]*conditional
                power = order-1 if fault != "pesos" else order
                recomputed += joint/nu[col]**power
        need(count > 0 and mass == recomputed and
             mass <= count*omega**order/tau**(order-1), "pesos")
        terms.append((count, str(mass)))

    # En (15) se cuenta el error de sustituir la aceptación por la condición real.
    queries = ((1, 1), (1, 1), (3, 5))
    active = [[A*x+B == y for A, B in rows] for x, y in queries]
    wrong = []
    for i, j in product(points, colors):
        a, b = rows[i]
        x, y = queries[j]
        modular = (a*x+b-y) % primes[j] == 0
        if modular != active[j][i]:
            wrong.append((i,j))
    need(wrong and 2*sum(mu[ix] for ix in wrong) ==
         sum(first[ix]+ref[ix] for ix in wrong), "reemplazo")
    # Los factores iguales en partes distintas se agregan en el caso dominante.
    exact = sum(nu[c]*sum(sigma[i] for i in points if active[c][i])**2 for c in colors)
    same = distinct = F(0)
    for i, j in product(points, repeat=2):
        m = sigma[i]*sigma[j]*sum(nu[c] for c in colors if active[c][i] and active[c][j])
        if i == j or (rows[i] == rows[j] and fault != "repetido"):
            same += m
        else:
            distinct += m
    by_line = sum(nu[c]*sum(sum(sigma[i] for i in points
                                 if rows[i] == line and active[c][i])**2
                            for line in set(rows)) for c in colors)
    need(same == by_line and exact == same+distinct, "repetido")
    return *terms, str(exact)


def geometry(fault):
    # Símplex y caras. Las coordenadas dadas son baricéntricas, sin normalizar.
    bary = ((1,0,0), (0,1,0), (0,0,1), (2,1,1), (0,1,1), (3,1,2))
    planes = ((0,1,0), (0,0,1), (1,0,0), (-1,1,1), (0,1,-1))
    indexes, colors = range(len(bary)), range(len(planes))
    weights = [[1+((2*i+1)*(3*j+2)) % 7 for j in colors] for i in indexes]
    norm = sum(map(sum, weights))
    mu = {(i,j):F(weights[i][j], norm) for i in indexes for j in colors}
    sigma = [sum(mu[i,j] for j in colors) for i in indexes]
    nu = [sum(mu[i,j] for i in indexes) for j in colors]
    error = {(i,j):mu[i,j]-sigma[i]*nu[j] for i in indexes for j in colors}
    best = rectangle = F(0)
    # En cada cara se toman los signos de las sumas por columna.
    def face_of(index):
        return tuple(j for j, a in enumerate(bary[index]) if a > 0)

    for face in set(face_of(i) for i in indexes):
        sums = [sum(error[i,j] for i in indexes if face_of(i) == face) for j in colors]
        best = max(best, sum(map(abs, sums))/F(2))
        rectangle = max(rectangle, sum(x for x in sums if x > 0))
    need(best == rectangle and best > 0, "cortes")
    hits = exceptions = F(0)
    cells = set()
    for i, coords in enumerate(bary):
        face = face_of(i)
        cells.add(face)
        for j, plane in enumerate(planes):
            value = sum(a*b for a, b in zip(coords, plane))
            signs = [plane[k] for k in face]
            crossing = min(signs) < 0 < max(signs)
            if fault == "caras":
                signs = list(plane)
            if crossing:
                exceptions += sigma[i]*nu[j]
            else:
                need((value == 0) == all(x == 0 for x in signs), "caras")
            if value == 0:
                hits += error[i,j]
    need(abs(hits) <= 2*(exceptions+len(cells)*rectangle), "geometría")
    return len(cells), str(rectangle), str(exceptions), str(hits)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    checks = ((scales, ("partes",)), (visits, ("multiplicidad", "diagonal", "signo", "clase", "afín")),
              (resultants, ("ternas", "infinito")), (lift, ("denominador", "órbita")),
              (rational_changes, ("interpolación", "índice_global")),
              (weighted, ("pesos", "repetido", "mezcla")), (common_field, ("marcas",)),
              (geometry, ("caras",)))
    if args.self_test:
        rejected = []
        for control, faults in checks:
            for fault in faults:
                try:
                    control(fault)
                except Violation as exc:
                    if str(exc) != fault:
                        raise
                    rejected.append(fault)
                else:
                    raise RuntimeError(("mutación no detectada", fault))
        print("VIOLATION: se rechazaron", *rejected)
        return 10
    print("CONTROL_OK", *(control("") for control, _ in checks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
