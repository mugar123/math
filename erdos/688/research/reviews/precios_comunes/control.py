"""B-199. Control independiente del modelo, los dos certificados y el ascenso."""
import sys
from fractions import Fraction as R
from functools import cache
from itertools import combinations, product
from math import factorial, isqrt, prod


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


M = R(4, 45)
ORIGINAL = R(39, 25)
PRICES = ((R(33, 25), R(3, 50)), (R(4, 3), R(1, 18)), (R(787, 600), R(33, 500)))
ZERO = R(0)


def g(k):
    return k - int(k > 0)


@cache
def h(b, old):
    if b < 2:
        return ZERO
    return R(67, 100) if old and b == 3 else 1 - R(1, b)


@cache
def k(d, old):
    if d < 2:
        return ZERO
    if old:
        j = d - 1
        return R(1, 2*d) if j < 3 else R(j*j-2, 2*j**3)
    if d <= 5:
        return (R(1, 6), R(1, 6), R(49, 400), R(111, 1000))[d-2]
    return R(5*d-2, 10*d*(d-1)) if d <= 10 else R(1, 2*d-2)


def anchors(d, b, c):
    # Parejas libres al cambiar una clase. Si ya era verdadera quedan d-1.
    return (d-c)*(d-1)*(d-2) - (b-c)*d*(d-1)


@cache
def J(d, b, c, old):
    return (anchors(d, b, c)*k(d, old)
            + (b-c)*h(b, old) - (d-c)*h(b+1, old)
            + R(d*b-c-d*(d-1), 2))


def cost(d, b, c, price):
    K, A = price
    return J(d, b, c, False) + K*g(d) + A*(d-c)*(d-c-1) - g(b)


def tables():
    old = {(0, 5, 0): 6, (1, 1, 0): 34, (1, 2, 1): 28, (4, 2, 0): 3,
           (5, 3, 0): 4, (6, 4, 0): 5, (1, 0, 0): 34}
    new = old.copy()
    n = new.pop((1, 2, 1))
    for row in ((1, 1, 0), (1, 0, 0), (0, 2, 0)):
        new[row] = new.get(row, 0) + n
    for data, mass, first, defect in ((old, 114, 158, 28), (new, 170, 186, 0)):
        sums = [0]*10
        dh = [0]*8
        scores = [ZERO]*3
        for (d, b, c), m in data.items():
            require(anchors(d, b, c) == 0, "anclas", d, b, c)
            require(J(d, b, c, True) == g(b)-ORIGINAL*g(d), "igualdad", d, b, c)
            x = d-c
            values = [1, d, b, d*(d-1), b*(b-1), d*b-c, g(d), g(b), c*(b-d), b*x]
            sums = [a+m*v for a, v in zip(sums, values)]
            dh[b] += m*(b-c)
            dh[b+1] -= m*x
            if data is new:
                z = d*(d-1)*k(d, True)
                scores[0] += m*d*((d-1)*(d-2)*k(d, True)-h(b+1, True))
                scores[1] += m*b*(z-h(b, True))
                scores[2] += m*(z-h(b+1, True))
        require(sums == [mass, first, first, 266, 266, 266, 50, 78, defect, 266-defect]
                and not any(dh), "tabla", sums, dh)
        if data is old:
            u = R(sums[-1], sums[4])
            require(u == R(17, 19) and 266*(1-u*u) == R(1008, 19), "vértice Q")
        else:
            require(scores == [R(3823, 300)]*2 + [R(-5483, 150)], "precios", scores)
    return new


def labelled(rows):
    # Denominador común para TODOS los átomos. Distinguimos en cada primo
    # los símbolos 2*i y 2*i+1. Se enumeran pares de conjuntos disjuntos.
    primes = (31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
    A = prod(primes)
    weights = tuple(A//p for p in primes)
    Z = sum(weights)
    den = 266*A*A*Z**8
    require(3*Z < A, "masa")
    single = [0]*(2*len(primes))
    pairs = {(i, j): 0 for i, j in combinations(range(len(single)), 2) if i//2 != j//2}
    atoms = {}
    loss = [0, 0]

    def put(support, weight):
        require(weight >= 0, "átomo negativo", support, weight)
        atoms[support] = atoms.get(support, 0) + weight
        for i in support:
            single[i] += weight
        for pair in combinations(support, 2):
            pairs[pair] += weight
        for mark in range(2):
            loss[mark] += weight*g(sum(i % 2 == mark for i in support))

    for (d, b, c), m in rows.items():
        require(c == 0, "símbolos distintos")
        unit = m*factorial(d)*factorial(b)*Z**(10-d-b)
        for sites in combinations(range(len(primes)), d+b):
            amount = unit*prod(weights[j] for j in sites)
            for D in combinations(sites, d):
                put(tuple(2*i+int(i not in D) for i in sites), amount)
    discarded = 170*Z**10-sum(atoms.values())
    require(0 <= discarded*Z <= 45*max(weights)*170*Z**10, "repeticiones")
    bad = [186*Z**9*weights[i//2]-v for i, v in enumerate(single)]
    repairs = [0]*len(single)
    for i, drop in enumerate(bad):
        require(0 <= drop <= 45*max(weights)*186*Z**8*weights[i//2], "descarte por etiqueta")
    added = 0
    for (i, j), count in pairs.items():
        full = den//(primes[i//2]*primes[j//2])
        require((full-count)*Z <= 45*max(weights)*full, "corrección de pareja")
        repairs[i] += full-count
        repairs[j] += full-count
        added += full-count
        put((i, j), full-count)
    for i, count in enumerate(single):
        put((i,), den//primes[i//2]-count)
    require(sum(atoms.values())*A <= 2*Z*den, "soporte")
    put((), den-sum(atoms.values()))
    for mark, total in enumerate((50, 78)):
        require(-5*discarded <= loss[mark]-total*Z**10 <= added, "pérdidas tras reparar")
    require(added*Z <= 90*max(weights)*266*Z**10, "coste de las correcciones")
    # Puntuaciones por símbolo al promediar exactamente las dos listas.
    # El rellenado en soporte de un acierto no aporta a las dos señaladas.
    scores = [ZERO]*len(single)
    fillers = [ZERO]*len(primes)
    for support, weight in atoms.items():
        d = sum(i % 2 == 0 for i in support)
        b = len(support)-d
        require(d < 2 or b == d-2, "comparación de anclas", d, b)
        p0 = d*(d-1)*k(d, True)
        values = ((d-1)*(d-2)*k(d, True)-h(b+1, True), p0-h(b, True))
        for i in support:
            scores[i] += weight*values[i % 2]
        for j, p in enumerate(primes):
            if 2*j not in support and 2*j+1 not in support:
                fillers[j] += weight*(p0-h(b+1, True))/(p-2)
    for i, score in enumerate(scores):
        ideal = R(3823, 300)*weights[i//2]*Z**9
        require(abs(score-ideal) <= 6*(bad[i]+repairs[i]), "dirección", i)
    require(max(fillers) < 0, "símbolos restantes")
    # El relleno por complemento se comprueba por los nueve tipos de par.
    for p, q in combinations(range(len(primes)), 2):
        u, v = primes[p], primes[q]
        shape = [[pairs[2*p+i, 2*q+j] for j in range(2)] for i in range(2)]
        for i in range(2):
            shape[i].append(single[2*p+i]-sum(shape[i]))
        shape.append([single[2*q+j]-shape[0][j]-shape[1][j] for j in range(2)])
        shape[2].append(den-sum(map(sum, shape)))
        for i, j in product(range(3), repeat=2):
            require(shape[i][j]*u*v == den*(1, 1, u-2)[i]*(1, 1, v-2)[j],
                    "complemento", p, q, i, j)
    return len(atoms), len(pairs)


def T(j, b):
    return R(1, b+1) - R(1, j+1) + R(b-j, (j+1)*(j+2))


def tangents(d, alt):
    if d == 3:
        return ZERO, (R(9, 4),)
    if d == 4:
        return ZERO, ((R(158, 75), R(41, 25)) if alt else (2, R(9, 5)))
    if d == 5:
        return (R(9, 50), (0, R(1, 2), 4)) if alt else (R(21, 100), (0, 0, 4))
    return M*(d-1), ()


def newton(values):
    column = []
    while values:
        column.append(values[0])
        values = [b-a for a, b in zip(values, values[1:])]
    return column


def prices():
    published = (
        "4/225 0 0 1/125 2/225 106/525 592/1575 193/350 251/350",
        "1/45 0 0 13/900 0 62/315 487/1260 359/630 1891/2520",
        "193/9000 29/1500 0 3/50 353/9000 2351/10500 24541/63000 2923/5250 4999/7000")
    count = tails = 0
    for i, price in enumerate(PRICES):
        K, A = price
        B = 10 + (i != 0)
        low = []
        for d in range(2, 11):
            base, rs = tangents(d, i)
            credit = sum(r*R(j, (j+1)**2*(j+2)) for j, r in enumerate(rs, 1))
            require(base+credit >= M*g(d), "crédito", i, d)
            require(0 < k(d+1, False) <= k(d, False) <= R(1, d), "monotonía", d)

            def margin(b, c):
                return cost(d, b, c, price)-base-sum(r*T(j, b) for j, r in enumerate(rs, 1))

            region = [margin(b, c) for c in range(d+1) for b in range(c, B+1)]
            low.append(min(region))
            count += len(region)
            for c in range(d+1):
                # b(b+1) por el residuo es cúbico desde b=B.
                diffs = newton([b*(b+1)*margin(b, c) for b in range(B, B+5)])
                require(diffs[4] == 0 and min(diffs) >= 0, "Newton", i, d, c, diffs)
                tails += 1
        require(low == list(map(R, published[i].split())) and min(low) >= 0, "mínimos", i, low)
        x = (5, 5, 4)[i]
        require(2*A*(x-1) <= R(1, 2) <= 2*A*x, "mínimo entero", i)
        require(10*(K-M)-11+A*x*(x-1)-R(x, 2) >= 0 and K-M > 1, "cola en d", i)
    return count, tails


LATER = R(59, 500)
LIMIT = R(3, 16)


def stability(budget, target):
    """Tramos infinitos por diferencias exactas. El texto resuelve d,b >= 4."""
    count = 0

    def residual(d, b, c):
        j = d-1
        val = J(d, b, c, True)+ORIGINAL*j-g(b)+budget*j*min(b-2, 0)
        if d <= 3:
            return val-j*(target+R(6*c-3*d, 100))
        return val-(R(3*j, 50)+R(c-1, 4) if c else ZERO)

    for d in (2, 3):
        for c in range(d+1):
            for b in range(c, 4):
                require(residual(d, b, c) >= 0, "estabilidad pequeña", d, b, c)
            diffs = newton([b*(b+1)*residual(d, b, c) for b in range(4, 9)])
            require(diffs[4] == 0 and min(diffs) >= 0, "b sin tope", d, c, diffs)
            count += 1
    for b in range(4):
        for c in range(b+1):
            require(residual(4, b, c) >= 0, "arranque de la cola", b, c)
            diffs = newton([j*j*residual(j+1, b, c) for j in range(4, 9)])
            require(diffs[4] == 0 and min(diffs) >= 0, "d sin tope", b, c, diffs)
            count += 1
    for d in (4, 5, 6, 105, 10**8):
        for b in (4, 5, d, d+10, 10**9):
            j = d-1
            q = b+1
            square = R(d*(j-q)**2, j*j*q)
            val = square + R(1, j) + R(3*j, 50) - R(1, 2)
            coef = R(1, 2)-R(2, j*j)+R(1, b*q)
            for c in (0, 1, min(d, b)):
                require(val+coef*c == J(d, b, c, True)+ORIGINAL*j-g(b)
                        and residual(d, b, c) >= 0, "cuadrado", d, b, c)
    return count


def product_laws():
    # Probabilidades en quintos. Ley conjunta (b,c) mediante dos polinomios
    # de coeficientes enteros, uno para los aciertos comunes y otro para el resto.
    size = 0

    def poly(terms):
        coeff = [1]
        for num in terms:
            coeff = [v*(5-num)+u*num for v, u in zip(coeff+[0], [0]+coeff)]
        return coeff

    for probs in product((0, 1, 3, 5), repeat=4):
        v = R(sum(q*q for q in probs), 25)
        den = 5**len(probs)
        for j in (1, 2, 3):
            expected = sum(a*T(j, b) for b, a in enumerate(poly(probs)))/den
            require(expected >= max(0, (j-v)/((j+1)**2*(j+2))), "integral", probs, j)
        for d in (2, 3, 4, 5, 6):
            marked = min(3, d)
            left = poly(probs[:marked])
            right = poly(probs[marked:])
            for price in PRICES:
                val = sum(a*b*cost(d, i+j, i, price) for i, a in enumerate(left)
                          for j, b in enumerate(right) if a and b)/den
                require(val >= M*g(d)*max(0, 1-v), "producto", d, probs, price)
                size += 1
    return size


def log_bounds(q):
    # log(1+q), serie alternada hasta índices consecutivos.
    require(0 < q < 1, "serie")
    low = sum((-1)**(i-1)*q**i/i for i in range(1, 161))
    return low, low+q**161/161


def decimals(lo, hi, places=14):
    unit = 10**places
    val = int(lo*unit)
    require(lo <= hi and hi*unit < val+1, "intervalo", lo, hi)
    return f"{val//unit}.{val%unit:0{places}d}"


def thresholds():
    s, S = log_bounds(R(1, 3))
    w, W = (2*z-1 for z in log_bounds(R(2, 3)))
    eps = R(2, 10**7)
    u, U = w+eps, W+eps
    den = 10**20
    t = R(isqrt(int(den**2*u)), den)
    T0 = t+R(1, den)
    require(t*t <= u < U < T0*T0 and 2*S/5 < t < T0 < R(147145, 10**6) < s,
            "raíz")
    (K, A), (K1, A1), (K2, A2) = PRICES
    require(K-M == R(277, 225) and 2-M/A == R(14, 27) and U < (14*s/27)**2,
            "primera regla")
    require(2-M/A1 == R(2, 5) and 6*A2/5 < M < 2*A2, "punto de corte")
    require((K-M)*U+A*S*S < R(31621, 10**6), "umbral sencillo")
    require(R(3162074, 10**8) < (K-M)*w+A*s*s and (K-M)*W+A*S*S < R(3162076, 10**8),
            "sin margen")
    require(ORIGINAL*W < R(33776, 10**6) and R(9, 25)/(1+eps) < R(35999993, 10**8),
            "capacidad")
    a = (K1-M)*u+A1*s*s, (K1-M)*U+A1*S*S
    b = (K2-M)*u+A2*(s-T0)**2+M*s*t, (K2-M)*U+A2*(S-t)**2+M*S*T0
    q = ORIGINAL-11*S*(5-4*s)/1600, ORIGINAL-11*s*(5-4*S)/1600
    require(max(a[1], b[1]) < R(31542, 10**6) and q[1] < R(155239, 10**5), "B-199")
    # Propuesta separada. Cada comprobación afín se hace en ambos extremos.
    require(K-M+A/LIMIT == R(349, 225) and LIMIT < (2-M/A)**2, "pérdida grande")
    require(LATER*LIMIT/3 < R(3, 160) and R(59, 55)*LIMIT/9 < 1, "índice")
    for x in (ZERO, R(1, 3)):
        for r, L, B in ((R(1), R(11, 100), R(1, 100)), (R(3, 4), LATER, R(1, 500))):
            a0 = (9-4*x)/16
            b0 = r-a0
            c0 = a0-r*r/4
            w0 = (2-x)*r+r*r/4-4*a0
            if r == 1:
                require(w0 == 0 and c0 == (5-4*x)/16 and 0 <= b0*R(3, 160) <= B,
                        "cancelación original")
            else:
                require(0 <= b0*L*LIMIT/3 <= B and w0 < 0 and
                        c0+LIMIT*w0 == (315-208*x)/1024, "cancelación alternativa")
    extra = ORIGINAL-LATER*S*(315-208*s)/1024, ORIGINAL-LATER*s*(315-208*S)/1024
    require(R(349, 225) < extra[0] and extra[1] < R(155155, 10**5), "nueva estimación")
    return [decimals(*interval) for interval in (a, b, q, extra)]


def moments(dependent):
    # Selección simultánea de B=D o bien B disjunto con pesos 1/2.
    # En el modo habitual se elige de manera independiente por primo.
    P = (17, 19, 23)
    n = 4912
    require(P[-1]**2 <= n < P[0]**3, "intervalo")
    U = R(len(P)**2, n)
    s = sum(R(1, p) for p in P)
    outcomes = [(R(1, 8), b) for b in product((0, 1), repeat=3)]
    if dependent:
        outcomes = [(R(1, 2), (j,)*3) for j in (0, 1)]
    require(all(sum(q*b[i] for q, b in outcomes) == R(1, 2) for i in range(3)),
            "marginales")
    t = s/2
    D = [tuple(int(x % p == 1) for p in P) for x in range(1, n+1)]
    moment = ZERO
    for q, b in outcomes:
        unshared = [sum(x*y for x, y in zip(b, row)) for row in D]
        moment += q*sum(v*(v-1) for v in unshared)/n
    require(moment <= (s-t)**2+U, "momento de las discrepancias con redondeo", moment, (s-t)**2+U)

def recover():
    """Tres primos. Potencial cúbico explícito, sin interpolaciones numéricas."""
    n = 169
    P = (7, 11, 13)
    U = R(9, n)
    delta = R(1, 1000)
    s = sum(R(1, p) for p in P)
    D = tuple(85 % p for p in P)
    require(P[2]**2 == n < P[0]**3 and s < R(1, 3), "hipótesis")
    rows = [tuple(x % p for p in P) for x in range(1, n+1)]
    truth = [tuple(int(a == u) for a, u in zip(x, D)) for x in rows]
    deg = list(map(sum, truth))
    w = R(sum(map(g, deg)), n)
    C = R(sum(d*(d-1) for d in deg), n)
    require(w == R(4, n) and w < (14*s/27)**2, "pérdida")
    L = ((2*n)**10-1).bit_length()
    m2 = R(P[2]**3, n)*(256*L/delta**2)**2
    m = isqrt(int(m2))
    m += int(m*m < m2)
    require((m-1)**2 < m2 <= m*m, "longitud")
    cnt = [int(m/(s*p)) for p in P]
    missing = m-sum(cnt)
    freq = [[v+int(j < missing) for j, v in enumerate(cnt)],
            [v+int(2-j < missing) for j, v in enumerate(cnt)]]
    require(all(sum(row) == m for row in freq), "frecuencias")
    pos = range(3)
    complement = [(1, 2), (0, 2), (0, 1)]
    weights = [s*s*P[j]*P[l]*(freq[0][j]*freq[1][l]+freq[0][l]*freq[1][j])/m**2
               for j, l in complement]
    F = [tuple(v*hits[j]*hits[l] for v, (j, l) in zip(weights, complement)) for hits in truth]
    require(sum(map(sum, F)) <= 2*n, "masa de la palabra")
    start = tuple(tuple(R(int(a == 0)) for a in range(p)) for p in P)

    @cache
    def loss(B):
        return R(sum(g(sum(a == b for a, b in zip(row, B))) for row in rows), n)

    def vertices(z):
        supports = [[a for a, q in enumerate(z[i]) if q] for i in pos]
        return {B: prod(z[i][B[i]] for i in pos) for B in product(*supports)}

    def vertex(B):
        return tuple(tuple(R(int(a == b)) for a in range(p)) for b, p in zip(B, P))

    def blend(z, y, size):
        return tuple(tuple(v+size*(r-v) for v, r in zip(a, b)) for a, b in zip(z, y))

    def norm(z):
        return sum(sum(q*q for q in t)/p for t, p in zip(z, P))

    def run(rate, old, selected):
        theta = rate*(9-4*s)/16 if old else ZERO

        def slope(d):
            return k(d, old)+(theta/d if d >= 2 else ZERO)

        k2 = slope(2)
        dk = slope(3)-k2
        h2 = h(2, old)
        h3 = h(3, old)
        require(sum((sum(v)-d*(d-1))*slope(d)*(d-2) for v, d in zip(F, deg)) >= -delta*n,
                "constante")
        for i in pos:
            for a in range(P[i]):
                err = sum((fx[i]-(d-y[i])*(d-y[i]-1))*slope(d)
                          for x, y, d, fx in zip(rows, truth, deg, F) if x[i] == a)
                require(P[i]*err <= 2*delta*n, "consulta", i, a)

        def potential(z, compute_grad=False):
            grad = [[-rate*q/p for q in t] for t, p in zip(z, P)]
            val = -n*rate*norm(z)/2
            for x, fx in zip(rows, F):
                f = [z[i][x[i]] for i in pos]
                if not any(f):
                    if not compute_grad:
                        continue
                    if not any(fx):
                        continue
                e2 = sum(f[j]*f[l] for j, l in complement)
                val -= h2*e2+(h3-2*h2)*prod(f)
                for i, (j, l) in enumerate(complement):
                    if fx[i]:
                        val += fx[i]*f[i]*(k2+dk*f[i]/2)
                    if compute_grad:
                        local = h2*(f[j]+f[l])+(h3-2*h2)*f[j]*f[l]
                        grad[i][x[i]] += (fx[i]*(k2+dk*f[i])-local)/n
            return val/n, grad

        z = start
        for steps in range(101):
            val, grad = potential(z, True)
            B = tuple(max(range(p), key=grad[i].__getitem__) for i, p in enumerate(P))

            def gap(B0):
                return sum(grad[i][B0[i]]-sum(q*v for q, v in zip(z[i], grad[i])) for i in pos)

            best = gap(B)
            if best <= delta:
                break
            gamma = delta/36
            step = R(1)
            y = vertex(B)
            while True:
                tested = blend(z, y, step)
                if potential(tested)[0] >= val+best*step/2:
                    break
                require(step > gamma, "respaldo", steps)
                step = max(gamma, step/2)
            z = tested
        else:
            require(False, "duración del ensayo", rate)
        actual = gap(D)
        require(0 <= best <= delta and actual <= best, "parada")
        vals = [potential(blend(z, vertex(D), R(i, 3)))[0] for i in range(1, 4)]
        require((-11*val+18*vals[0]-9*vals[1]+2*vals[2])/2 == actual, "derivada cúbica")
        V = norm(z)
        t = sum(z[i][D[i]]/p for i, p in enumerate(P))
        require(t*t <= V*s <= s*s, "Cauchy")
        mix = vertices(z)
        require(sum(mix.values()) == 1, "probabilidad")
        risk = sum(q*loss(B0) for B0, q in mix.items())
        direction = rate*(V-t)
        master = direction
        gv = gf = var = xx = ZERO
        for x, d, fx in zip(rows, deg, F):
            f = [z[i][x[i]] for i in pos]
            direction += sum(v*(d-2-u)*(k2+dk*u) for u, v in zip(f, fx))/n
            gv += g(d)*sum(u*u for u in f)/n
            gf += g(d)*sum(f)/n
            var += (sum(f)-s)**2/n
        for B0, q in mix.items():
            shared = [i for i in pos if D[i] == B0[i]]
            tau = sum((R(1, P[i]) for i in shared), ZERO)/s
            bracket = 0
            census = {}
            for x, d in zip(rows, deg):
                b = sum(a == u for a, u in zip(x, B0))
                c = sum(x[i] == D[i] for i in shared)
                key = (d, b, c)
                census[key] = census.get(key, 0)+1
            for (d, b, c), mult in census.items():
                mass = q*mult/n
                direction += mass*((b-c)*h(b, old)-(d-c)*h(b+1, old))
                master += mass*(J(d, b, c, old)+anchors(d, b, c)*(slope(d)-k(d, old)))
                xx += mass*(d-c)*(d-c-1)
                bracket += mult*(c*(c-1)-2*tau*c*(d-1)+tau*tau*d*(d-1))
            require(bracket <= 4*P[-1]*s*len(P)*tau, "error uniforme", tau)
        require(direction == actual, "ley producto y derivada", rate)
        require(master <= actual+(1+2*s)*delta+R(6, n) <= 4*delta+U, "maestra")
        require(gv <= s*V+U and xx <= (s-t)**2+U and var <= V+2*U, "momentos")
        if old:
            require(var >= gf-s*w-(C-w)/4, "cuadrado")
            require(var >= R(3, 4)*(gf-s*w)-R(9, 64)*(C-w), "cuadrado alternativo")
            if selected:
                bound = ORIGINAL*w-(5-4*s)*rate*C/16 + 4*delta+(1+2*rate)*U
                require(risk <= bound+R(3, 25)*P[-1]*s*len(P)/n, "regla II")
        else:
            for K, A in PRICES:
                slack = master-rate*(V-t)+K*w-risk+A*xx
                require(slack >= M*max(0, w-gv), "tangente global")
                bound = K*w+A*(s-t)**2+M*s*t-M*max(w, t*t)
                require(risk <= bound+4*delta+(1+A+M)*U, "regla I")
        # Elegir por la media de la pérdida de perfiles completos condicionados.
        before = risk
        for i in pos:
            average = {}
            for a in {B0[i] for B0 in mix}:
                support = {B0: q for B0, q in mix.items() if B0[i] == a}
                average[a] = sum(q*loss(B0) for B0, q in support.items())/sum(support.values())
            chosen = min(average, key=lambda a: (average[a], a))
            require(average[chosen] <= before, "redondeo", i)
            before = average[chosen]
            mix = {B0: q for B0, q in mix.items() if B0[i] == chosen}
        require(len(mix) == 1 and loss(next(iter(mix))) == before <= risk, "salida")
        return steps, before, actual

    rates = [min(R(11*i, 100*n)/s, R(3, 160)) for i in range(n+1)]
    results = {r: run(r, True, r == rates[int(w*n)]) for r in sorted(set(rates))}
    add = run(M*s, False, True)
    picked = min(range(n+1), key=lambda i: results[rates[i]][1])
    require(add[0] and results[rates[int(w*n)]][0], "ejecuciones sin actualizaciones")
    return m, len(results), add[0], str(add[1]), picked, str(results[rates[picked]][1])


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    moments(bool(sys.argv[1:]))
    model = labelled(tables())
    prices_count = prices()
    old = stability(R(1, 100), R(11, 100))
    extra = stability(R(1, 500), LATER)
    print("CONTROL_OK", "modelo", model, "precios y colas", prices_count, "estabilidad", old,
          "variante", extra, "leyes", product_laws(), "ascenso", recover(), "cifras", thresholds())


if __name__ == "__main__":
    main()
