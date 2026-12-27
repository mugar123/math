"""B-199. Certificados racionales, dos modelos adversarios y ensayo modular independiente."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


K, A, M = F(33, 25), F(3, 50), F(4, 45)
OLD = F(39, 25)
PRICES = ((F(4, 3), F(1, 18)), (F(787, 600), F(33, 500)))
# a_d, término libre, pesos de J_1, J_2, J_3
DATA = {
    2: (F(2, 3), M),
    3: (F(1, 2), 0, F(9, 4)),
    4: (F(53, 100), 0, 2, F(9, 5)),
    5: (F(7, 25), F(21, 100), 0, 0, 4),
}


def g(d):
    return max(0, d-1)


def coeff(d):
    return DATA.get(d, (F(1, 5) if d <= 10 else F(0), M*g(d)))


@lru_cache(None)
def h(b, old=False):
    if old and b == 3:
        return F(67, 100)
    return F(g(b), max(1, b))


@lru_cache(None)
def k(d, old=False):
    if d < 2:
        return F(0)
    if old:
        return F(1, 2*d) if d <= 3 else F(1, 2*(d-1))-F(1, (d-1)**3)
    return (F(d, 2)-coeff(d)[0])/(d*(d-1))


def slack(d, b, c, old=False):
    # Fórmula de la derivada antes de reorganizar términos.
    x = d-c
    heat = g(d)*k(d, old)*(d*(d-2-b)+2*c)
    cost = (b-c)*h(b, old)-x*h(b+1, old)
    value = heat+cost+F(d*b-c-d*g(d), 2)-g(b)
    return value+(OLD*g(d) if old else K*g(d)+A*x*(x-1))


def tangent(j, b):
    return F((b-j)*(b-j-1), (b+1)*(j+1)*(j+2))


def lower(d, b):
    _, base, *weights = coeff(d)
    return base+sum(r*tangent(j, b) for j, r in enumerate(weights, 1))


def local():
    minima = []
    count = 0
    for d in range(2, 11):
        a, base, *weights = coeff(d)
        slope = a-sum(F(r, (j+1)*(j+2)) for j, r in enumerate(weights, 1))
        bonus = base+sum(F(r*j, (j+1)**2*(j+2)) for j, r in enumerate(weights, 1))
        check(slope >= F(d, 110) and bonus >= M*g(d), "cola o pago", d)
        values = []
        for b in range(11):
            for c in range(min(b, d)+1):
                val = slack(d, b, c)
                check(val >= lower(d, b), "precio local", d, b, c, val)
                values.append(val-lower(d, b))
                count += 1
        minima.append(str(min(values)))
    for d in (0, 1, 11, 12, 19, 129, 10**5):
        for b in (0, 1, 3, 10, 11, 27, d, d+1, 10**6):
            for c in {0, min(d, b), min(b, max(0, d-5))}:
                check(slack(d, b, c) >= M*g(d), "extremo", d, b, c)
    for d in range(2, 100):
        for old in (True, False):
            check(0 < k(d+1, old) <= k(d, old) <= F(1, d), "pendiente", old, d)
    return count, minima


def repricing():
    mins = []
    count = 0
    for new_k, new_a in PRICES:
        for d in range(2, 11):
            a, base, *terms = coeff(d)
            if d == 4:
                terms = [F(158, 75), F(41, 25)]
            if d == 5:
                base, terms = F(9, 50), [0, F(1, 2), 4]
            slope = a-sum(F(r, (j+1)*(j+2)) for j, r in enumerate(terms, 1))
            pay = base+sum(F(r*j, (j+1)**2*(j+2)) for j, r in enumerate(terms, 1))
            check(slope >= F(d, 132) and pay >= M*g(d), "nuevo precio", d)
            vals = []
            for b in range(12):
                test = base+sum(r*tangent(j, b) for j, r in enumerate(terms, 1))
                for c in range(min(b, d)+1):
                    x = d-c
                    margin = slack(d, b, c)+(new_k-K)*g(d)+(new_a-A)*x*(x-1)-test
                    check(margin >= 0, "precio alternativo", new_k, d, b, c)
                    vals.append(margin)
                    count += 1
            mins.append(str(min(vals)))
        check(new_k-1 >= M, "pendiente alta")
        for x in range(12):
            check(11*(new_k-1)-new_k+new_a*x*(x-1)-F(x, 2) >= 10*M,
                  "grado once", new_k, x)
    return count, mins


def quadratic(d, b, c, u):
    x = d-c
    return u*u*b*(b-1)+x*(x-1)-2*u*b*x


def tables():
    raw = [(0, 5, 0, 6), (1, 1, 0, 34), (1, 2, 1, 28), (4, 2, 0, 3),
           (5, 3, 0, 4), (6, 4, 0, 5), (1, 0, 0, 34)]
    alt = [(0, 5, 0, 6), (1, 1, 0, 62), (0, 2, 0, 28), (4, 2, 0, 3),
           (5, 3, 0, 4), (6, 4, 0, 5), (1, 0, 0, 62)]
    for tbl, first, defect in ((raw, 158, 28), (alt, 186, 0)):
        def tot(f):
            return sum(m*f(d, b, c) for d, b, c, m in tbl)
        check(tot(lambda d, b, c: d) == tot(lambda d, b, c: b) == first, "medias")
        check(tot(lambda d, b, c: d*(d-1)) == tot(lambda d, b, c: b*(b-1)) ==
              tot(lambda d, b, c: d*b-c) == 266, "pares")
        check(tot(lambda d, b, c: g(d)) == 50 and tot(lambda d, b, c: g(b)) == 78,
              "pérdidas")
        check(tot(lambda d, b, c: c*(b-d)) == defect, "defecto común")
        check(tot(lambda d, b, c: abs(slack(d, b, c, True))) == 0, "igualdades")
        for j in range(8):
            check(tot(lambda d, b, c: (b-c)*(b == j)-(d-c)*(b+1 == j)) == 0,
                  "incrementos", j)
            check(tot(lambda d, b, c: (d == j)*g(d)*(d*(d-2-b)+2*c)) == 0,
                  "pendientes", j)
        if defect:
            for u in (F(0), F(1), F(17, 19), F(3, 4)):
                price = tot(lambda d, b, c: quadratic(d, b, c, u))
                check(price == 266*(u-F(17, 19))**2+F(1008, 19), "precio", u)
        else:
            support = tot(lambda d, b, c: d*(d-1)*b*k(d, True)-b*h(b, True))
            other = tot(lambda d, b, c: d*(d-1)*k(d, True)-h(b+1, True))
            check(support == F(3823, 300) and other == F(-5483, 150), "direcciones")
    for x, b in product(range(61), repeat=2):
        u = min(F(1), F(x, b-1)) if b >= 2 else F(1)
        check(quadratic(x, b, 0, u) >= -2*x, "mínimo de la cola", x, b)
    return alt


def moment_model(alt):
    # La minoración de los pares supervivientes se calcula suprimiendo
    # dos etiquetas en las funciones simétricas elementales, sin simular el CRT.
    primes = (41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89)
    s = sum(F(1, p) for p in primes)
    mu = {p: 1/(s*p) for p in primes}
    a = s*s/266
    rows = [(d, b, m*a) for d, b, _, m in alt]

    @lru_cache(None)
    def good(excluded):
        vec = [F(1)]+[F(0)]*10
        for p in primes:
            if p not in excluded:
                for j in range(10, 0, -1):
                    vec[j] += j*mu[p]*vec[j-1]
        return vec

    space = sum(m*good(())[d+b] for d, b, m in rows)
    first, pairs = {}, {}
    labels = tuple(product(primes, range(2)))
    for p, i in labels:
        first[p, i] = sum(m*(d, b)[i]*mu[p]*good((p,))[d+b-1] for d, b, m in rows)
    for left, right in product(labels, repeat=2):
        p, i = left
        q, j = right
        if p >= q:
            continue
        mass = sum(m*(d, b)[i]*((d, b)[j]-(i == j))*mu[p]*mu[q]*
                   good((p, q))[d+b-2] for d, b, m in rows if d+b >= 2)
        delta = F(1, p*q)-mass
        check(delta >= 0, "signo de la corrección", p, q, i, j)
        pairs[left, right] = mass+delta
        first[left] += delta
        first[right] += delta
        space += delta
    for left in labels:
        delta = F(1, left[0])-first[left]
        check(delta >= 0, "masa restante", left)
        space += delta
        first[left] += delta
    check(0 <= space <= 1, "masa del modelo", space)
    check(all(v == F(1, p*q) for ((p, _), (q, _)), v in pairs.items()), "reparación")
    check(all(v == F(1, p) for (p, _), v in first.items()), "marginales")
    return len(pairs)

def stability():
    # Minimizar exactamente en tau de (0,1] tras multiplicar por tau.
    count = 0
    for d in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 20, 33, 50, 80):
        j = d-1
        for c in range(d+1):
            space = set(range(c, 12)) | {max(c, d-r) for r in range(-2, 5)}
            space.update([c, c+1, 10**4])
            for b in space:
                base = slack(d, b, c, True)+F(j*min(0, b-2), 100)
                u = F(3*d-11, 100)*j
                v = base-F(6*c*j, 100)
                w = F(3*c*(c-1), 100)
                if u > 0 and -2*u < v < 0:
                    val = w-v*v/(4*u)
                else:
                    val = min(w, u+v+w)
                check(val >= 0, "estabilidad", d, b, c, val)
                count += 1
    return count


def law(probs):
    # Enumeración de subconjuntos, independiente del cálculo por recurrencia.
    for hits in product((0, 1), repeat=len(probs)):
        mass = prod(q if j else 1-q for q, j in zip(probs, hits))
        if mass:
            yield mass, hits


def product_test(probs, d, marked, dependent=False):
    v = sum(t*t for t in probs)
    cases = list(law(probs))
    if dependent:
        cases = [(F(1, 2), (1, 0)), (F(1, 2), (0, 1))]
    check(sum(p for p, _ in cases) == 1, "ley")
    for i, t in enumerate(probs):
        check(sum(p*h0[i] for p, h0 in cases) == t, "marginal", i)
    gain = sum(p*slack(d, sum(bits), sum(bits[:marked])) for p, bits in cases)
    check(gain >= M*g(d)*(1-v), "pago del producto", probs, gain, M*g(d)*(1-v))
    for j in (1, 2, 3):
        expect = sum(p*tangent(j, sum(bits)) for p, bits in cases)
        check(expect >= max(0, F(j-v, (j+1)**2*(j+2))), "tangente", probs, j)


def products():
    count = 0
    for probs in product((F(0), F(1, 4), F(2, 3), F(1)), repeat=4):
        for d in (2, 3, 4, 5, 7):
            product_test(probs, d, min(d, 2))
            count += 1
    for d in (3, 4, 5):
        product_test((F(1, 9),)*8, d, 0)
    return count+3


def logs(t):
    x = F(t-1, t+1)
    left = 2*sum(x**j/j for j in range(1, 48, 2))
    return left, left+2*x**49/(49*(1-x*x))


def target():
    s0, s1 = logs(F(4, 3))
    w0, w1 = (v-1 for v in logs(F(25, 9)))
    check(M/A == F(40, 27) and K-M == F(277, 225), "coeficientes")
    rho = F(31621, 10**6)
    lower = F(9, 25)/(1+F(2, 10**7))
    check(lower < F(35999993, 10**8), "exponencial")
    check((K-M)*(w1+F(2, 10**7))+A*s1*s1 < rho, "separación")
    check(w1+F(2, 10**7) < (F(14, 27)*s0)**2, "cambio de rama")
    check(F(3162074, 10**8) < (K-M)*w0+A*s0*s0, "extremo inferior")
    check((K-M)*w1+A*s1*s1 < F(3162076, 10**8), "extremo superior")
    check(OLD-F(11, 100)*s0*(5-4*s1)/16 < F(155239, 100000), "factor")
    # El máximo cambia en t=2s/5 y t=raíz(w).
    (k1, a1), (k2, a2) = PRICES
    target2 = F(31542, 10**6)
    wmax = w1+F(2, 10**7)
    root = F(147145, 10**6)
    check(root**2 > wmax and w0 > (F(2, 5)*s1)**2 and root < s0, "raíz")
    check(2-M/a1 == F(2, 5) and M > a2 and M >= F(6, 5)*a2,
          "monotonía por tramos")
    check((k1-M)*wmax+a1*s1*s1 < target2, "casi sin coincidencias")
    check((k2-M)*wmax+a2*(s1-root)**2+M*s1*root < target2, "con coincidencias")
    for i in range(101):
        t = F(i, 100)
        for u in (F(0), F(1, 5), F(14, 27)):
            price = M*max(t*t, u*u)+(2*A-M)*t-A*t*t
            check(price >= M*u*u, "dos ramas", t, u)


def values(n, primes, z, sites, rate, gradient=False):
    grad = {(p, u): -rate*z[p].get(u, F(0))/p for p in primes for u in range(p)}
    loss = -rate*sum(t*t/p for p in primes for t in z[p].values())/2
    for x in range(1, n+1):
        f = {p: z[p].get(x % p, F(0)) for p in primes}
        if not any(f.values()) and not sites[x]:
            continue
        if gradient:
            for p in primes:
                grad[p, x % p] -= sum(t*h(1+sum(bits)) for t, bits in
                                       law(tuple(f[q] for q in primes if q != p)))/n
        else:
            loss -= penalty(list(f.values()))/n
        for p, q, weight in sites[x]:
            rest = [r for r in primes if r not in (p, q)]
            f0 = sum((f[r] for r in rest), F(0))
            j = int(f0)
            end = k(j+2)+(f0-j)*(k(j+3)-k(j+2))
            if gradient:
                for r in rest:
                    grad[r, x % r] += weight*end/n
            else:
                phi = sum(k(i+2)+k(i+3) for i in range(j))+(f0-j)*(k(j+2)+end)
                loss += weight*phi/(2*n)
    return grad if gradient else loss


def decode(n, primes, sites, delta):
    rate = M*sum(F(1, p) for p in primes)
    z = {p: {0: F(1)} for p in primes}
    hist = []
    step = delta/(4*len(primes)**2)
    for it in range(20):
        grad = values(n, primes, z, sites, rate, True)
        best = {p: max(range(p), key=lambda r: grad[p, r]) for p in primes}
        gap = sum(grad[p, best[p]]-sum(t*grad[p, a] for a, t in z[p].items())
                  for p in primes)
        check(gap >= 0, "máximo por residuos")
        hist.append(gap)
        if gap <= delta:
            break
        base = values(n, primes, z, sites, rate)
        size = F(1)
        while True:
            new = {p: {u: (1-size)*z[p].get(u, 0)+size*(best[p] == u)
                       for u in set(z[p]) | {best[p]}} for p in primes}
            if values(n, primes, new, sites, rate) >= base+size*gap/2:
                break
            check(size > step, "respaldo")
            size = max(step, size/2)
        z = new
    else:
        check(False, "límite del ejemplo")
    def risk():
        return sum(mass*g(sum(bits)) for x in range(1, n+1) for mass, bits in
                   law(tuple(z[p].get(x % p, F(0)) for p in primes)))/n
    before = risk()
    for p in primes:
        pick = min((a for a in z[p] if z[p][a] > 0),
                   key=lambda a: (sum(1-prod(1-z[q].get(x % q, F(0)) for q in primes if q != p)
                                       for x in range(a or p, n+1, p)), a))
        z[p] = {pick: F(1)}
    after = risk()
    check(after <= before, "redondeo condicional")
    return len(hist)-1, str(after)


def decoded():
    n, primes = 239, (7, 11, 13)
    delta = F(1, 2000)
    profile = dict.fromkeys(primes, 3)
    _, sites = word(n, primes, profile, delta)
    result = decode(n, primes, sites, delta)
    check(result[0] > 0, "ascenso no vacío")
    return result


def word(n, primes, profile, delta):
    L = ((2*n)**10-1).bit_length()
    square = F((256*L)**2*max(primes)**3, n)/delta**4
    m = 1+isqrt((square.numerator-1)//square.denominator)
    s = sum(F(1, p) for p in primes)
    inputs = []
    for order in (primes, tuple(reversed(primes))):
        freq = {p: int(m/(s*p)) for p in primes}
        for p in order[:m-sum(freq.values())]:
            freq[p] += 1
        check(sum(freq.values()) == m and (m-1)**2 < square <= m*m, "tamaño")
        inputs.append(freq)
    by_site = [[] for _ in range(n+1)]
    for p, q in product(primes, repeat=2):
        if p != q:
            w = s*s*inputs[0][p]*inputs[1][q]*p*q/(m*m)
            for x in range(profile[p] or p, n+1, p):
                if x % q == profile[q]:
                    by_site[x].append((p, q, w))
    return m, by_site


def penalty(f):
    # Función generatriz en la ley producto.
    poly = [F(1)]
    for p in f:
        poly = [(1-p)*a+p*b for a, b in zip(poly+[0], [0]+poly)]
    return sum(t*sum(h(i) for i in range(1, j+1)) for j, t in enumerate(poly))


def derivative(f, true):
    # Derivada en 0 de un polinomio de grado <= N por diferencias sucesivas.
    size = len(f)
    vals = [penalty([a+F(i, size)*(b-a) for a, b in zip(f, true)])
            for i in range(size+1)]
    result = F(0)
    for i in range(1, size+1):
        vals = [b-a for a, b in zip(vals, vals[1:])]
        result += F((-1)**(i-1)*size, i)*vals[0]
    return result


def modular(n, primes, profile, z):
    s = sum(F(1, p) for p in primes)
    delta = F(1, 2000)
    N = len(primes)
    U = F(N*N, n)
    check(max(primes)**2 <= n < min(primes)**3 and s <= F(1, 3), "hipótesis")
    m, sites = word(n, primes, profile, delta)
    t = sum(z[p].get(profile[p], 0)/p for p in primes)
    V = sum(v*v/p for p in primes for v in z[p].values())
    check(V*s >= t*t, "norma y coincidencia")
    check(all(sum(z[p].values()) == 1 for p in primes), "ley global")
    stop = M*s*(V-t)
    loss = w = row = raw = error = collision = F(0)
    pert = F(0)
    const = F(0)
    checks = {(p, u): F(0) for p in primes for u in range(p)}
    for x in range(1, n+1):
        y = tuple(int(x % p == profile[p]) for p in primes)
        f = tuple(z[p].get(x % p, F(0)) for p in primes)
        d = sum(y)
        w += F(g(d), n)
        row += g(d)*sum(a*a for a in f)/n
        rate = F(0)
        for q, r, value in sites[x]:
            check(d >= 2, "anclas activas")
            free = sum((a for p, a in zip(primes, f) if p not in (q, r)), F(0))
            j = int(free)
            phi = k(j+2)+(free-j)*(k(j+3)-k(j+2))
            rate += value*(d-2-free)*phi
        const += (sum(v for q, r, v in sites[x])-d*g(d))*k(d)*(d-2)
        for p, bit in zip(primes, y):
            left = sum(v for q, r, v in sites[x] if p not in (q, r))
            checks[p, x % p] += (left-(d-bit)*(d-bit-1))*k(d)
        pay = F(0)
        for mass, hits in law(f):
            b = sum(hits)
            c = sum(r*v for r, v in zip(y, hits))
            pay += mass*((b-c)*h(b)-(d-c)*h(b+1))
            loss += mass*g(b)/n
            error += mass*(b*d-c-d*g(d))/(2*n)
            collision += mass*(d-c)*(d-c-1)/n
            raw += mass*slack(d, b, c)/n
        if sum(f) or d:
            check(pay == -derivative(f, y), "derivada producto", x)
        stop += (rate+pay)/n
        pert += (sum(f)-s)**2/n
    check(const >= -delta*n and all(p*v <= 2*delta*n for (p, _), v in checks.items()),
          "consultas simultáneas")
    check(abs(error) <= U and collision <= (s-t)**2+U, "pares cruzados")
    check(row <= s*V+U and pert <= V+2*U, "cotas de norma")
    check(raw >= max(0, M*(w-row)), "pago global")
    check(loss-K*w+raw+M*s*(V-t) <= stop+3*delta+A*collision+error,
          "transferencia antes de imponer parada")
    if w <= (F(14, 27)*s)**2:
        check(loss <= (K-M)*w+A*s*s+(1+A+M)*U+stop+3*delta, "conclusión con brecha")
    return m, str(w), str(loss)


def systems():
    primes = (11, 13, 17, 19, 23)
    n = 601
    cases = []
    for mode in range(4):
        true = {p: 0 if mode == 0 else (i*i+3) % p for i, p in enumerate(primes)}
        if mode == 3:
            n = 529
            true = dict(zip(primes, (2, 5, 3, 1, 21)))
        cand = {}
        for i, p in enumerate(primes):
            a = true[p]
            q = F(1) if mode == 0 else F(0) if mode == 1 else F(i, len(primes))
            cand[p] = {a: q, (a+2) % p: (1-q)/3, (a-1) % p: 2*(1-q)/3}
        cases.append(modular(n, primes, true, cand))
    return cases


def main():
    check(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    product_test((F(1, 2), F(1, 2)), 3, 0, bool(sys.argv[1:]))
    count, mins = local()
    price_count, price_mins = repricing()
    alt = tables()
    labels = moment_model(alt)
    near = stability()
    laws = products()
    target()
    cases = systems()
    print("CONTROL_OK", count, mins, "precios", price_count, price_mins, "pares", labels, "estabilidad", near,
          "leyes", laws, "modular", cases, "ascenso", decoded())


if __name__ == "__main__":
    main()
