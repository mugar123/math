"""B-196. Controles finitos racionales. No certifican los límites asintóticos."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial, gcd, prod


def require(condition, *message):
    if not condition:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def leg(x, p):
    value = pow(x, (p - 1) // 2, p)
    return -1 if value == p - 1 else value


def crt(a, p, b, q):
    return (a + p * ((b - a) * pow(p, -1, q) % q)) % (p * q)


def change_of_variable(p, q, b, c, z, w, start, naive=False):
    x0 = crt(b, p, c, q)
    m = (x0-b)//p
    h = (x0-c)//q
    shift = crt((m-z)*pow(q, -1, p), p, (h-w)*pow(p, -1, q), q)
    factor = 1 if naive else leg(q, p)*leg(p, q)
    for i in range(start, start+6):
        x = x0+p*q*i
        original = leg((x-b)//p-z, p)*leg((x-c)//q-w, q)
        lifted = factor*leg(i+shift, p)*leg(i+shift, q)
        require(original == lifted, "factores del cambio de variable", p, q,
                "x", x, "original", original, "producto", lifted)
    return 6


def indicators(n, primes, origins):
    return [sum((x-b) % p == 0 for p, b in zip(primes, origins)) for x in range(1, n+1)]


def signals(n, primes, origins):
    return [[leg((x-b)//p, p) if (x-b) % p == 0 else 0
             for p, b in zip(primes, origins)] for x in range(1, n+1)]


def mass(primes):
    return sum(F(1, p) for p in primes)


def count_pairs(degree):
    return sum(d*(d-1) for d in degree)


def profile(n, a, t, aa, tt):
    # Las cantidades de posición de este control van sin dividir por n.
    da = indicators(n, a, aa)
    dt = indicators(n, t, tt)
    ratio = mass(t)/mass(a)
    m = sum(y for x, y in zip(da, dt) if x)
    h = sum(bool(x and y) for x, y in zip(da, dt))
    wa = sum(max(0, x-1) for x in da)
    wt = sum(max(0, y-1) for y in dt)
    loss = sum(max(0, x+y-1) for x, y in zip(da, dt))
    require(loss == wa+wt+h and m <= loss, "pérdida", n, aa, tt)
    f = [y if x else max(0, y-1) for x, y in zip(da, dt)]
    mixed = sum(x*y for x, y in zip(da, dt))
    err = count_pairs(dt)+ratio**2*count_pairs(da)-2*ratio*mixed
    numer, denom = ratio.numerator, ratio.denominator
    e2 = F(sum((denom*y-numer*max(0, x-1))**2 for x, y in zip(da, f)), denom**2)
    require(e2+wt+ratio**2*wa+h == 2*(ratio+1)*m+err, "cuadrado", n, aa, tt)
    require(wt+(ratio**2-2*ratio)*wa <= 2*ratio*m+err, "ficha", n, aa, tt)
    counts = signals(n, a, aa)
    for signs in [(1, 1), (-1, 1)]:
        row = [l*signs[0]+r*signs[1] for l, r in counts]
        off = sum(2*l*r*signs[0]*signs[1] for l, r in counts)
        energy = sum(z*z for z, x in zip(row, da) if x >= 2)
        require(energy <= 2*wa+off, "diagonal", n, aa, tt, signs)
        weak = sum(y*abs(z) for y, z in zip(dt, row))
        strong = sum(F(y*z*z, x) for y, z, x in zip(dt, row, da) if y and z)
        require(max(0, weak-m)**2 <= energy*sum(y*y for y in dt), "norma uno")
        require(max(0, strong-m-ratio*energy)**2 <= e2*energy, "norma dos")
        require(strong <= weak, "suelo de la señal")
    return m, ratio


def list_test(n, a, t, origins):
    da = indicators(n, a, origins)
    g = [max(0, d-1) for d in da]
    s = mass(a)
    w = F(sum(g), n)
    v = s*s-w-w*w
    threshold = F(1, 2)
    require(v > 0 and 1-threshold > 2*s, "condiciones de la lista")
    weights = {}
    second = first = s
    label_square = F(0)
    for q in t:
        row = [0]*q
        for x, d in enumerate(da, 1):
            row[x % q] += bool(d)
        total = F(0)
        for z, hits in enumerate(row):
            u = F(q*hits, n)
            c = 1-u/s if u <= threshold*s else F(0)
            require(c*c >= 1-2*u/s, "cota por clase", q, z)
            if c:
                weights[q, z] = c
                total += c/q
                second += c*c/q
        first += total
        label_square += total**2
    ell = list(da)
    for (q, z), weight in weights.items():
        for i in range((z-1) % q, n, q):
            ell[i] += weight
    mean_l = F(sum(ell), n)
    var_l = F(sum(x*x for x in ell), n)-mean_l**2
    cov = F(sum(x*y for x, y in zip(ell, g)), n)-w*mean_l
    r_g = abs(F(count_pairs(da), n)-s*s)
    total_weight = len(a)+sum(weights.values())
    r_l = (total_weight**2+(1+2*first)*total_weight)/n
    r_cov = r_g+(len(a)*sum(weights.values())+w*total_weight)/n
    require(var_l <= second-label_square+r_l, "varianza de L")
    require(abs(cov-s*second+w*first) <= r_cov, "covarianza")
    gamma = second/first
    require(1-threshold <= gamma <= 1, "razón de los pesos")
    correction = gamma*(gamma-2*s)*w+(1+gamma**2)*w*w
    require((s*second-w*first)**2 == v*second**2+first**2*correction, "identidad de (2)")
    err = r_g*(second-label_square)+(v+r_g)*r_l+2*abs(cov)*r_cov+r_cov**2
    require(second**2+label_square+first**2*correction/s**2 <= second+err/v,
            "presupuesto de listas con errores finitos", n, origins)
    paired = 0
    if weights:
        primes, choices = zip(*weights)
        m, ratio = profile(n, a, primes, origins, choices)
        db = indicators(n, primes, choices)
        b = mass(primes)
        diagonal = sum(F(primes.count(q), q)**2 for q in t)
        require(abs(F(count_pairs(db), n)-b*b+diagonal) <= F(len(weights)**2, n),
                "diagonal de la lista completa")
        require(ratio == b/s and F(m, n) <= threshold*s*b, "coste de la lista completa")
        paired = int(len(set(primes)) < len(primes))
    return len(weights), paired


def log_bounds(x, order=10):
    y = (x-1)/(x+1)
    lo = 2*sum(y**(2*i+1)/(2*i+1) for i in range(order))
    return lo, lo+2*y**(2*order+1)/((2*order+1)*(1-y*y))


def numbers():
    u, a, v = F(368, 1000), F(39, 100), F(499, 1000)
    lower_e = sum(F(1, factorial(j)) for j in range(7))
    require(u*lower_e > 1 and lower_e+F(8, 7*factorial(7)) < F(11, 4), "corte")
    s, upper_s = log_bounds(a/u)
    b, upper_b = log_bounds(v/a)
    require(b > 2*upper_s and 4*upper_b < F(986, 1000), "masa de las bandas")
    require(s*(s+4*b-1)/8 > F(3186, 10**7), "cuarta clase")
    require(b-(1-s)/(4*F(99, 100)**2) > F(619, 100000), "masa con tres opciones")
    for d in range(10):
        zeta = 2-5*a
        length = 1+d*(d+1)//2
        k = ceil(2*a*length/zeta)
        eta = zeta/(64*k)
        require(k >= 4*length and a*length/k <= zeta/2, "exponente", d)
        require((6+8*(d+1))*eta < zeta/4, "coste de fase", d)
        require(1-2*a > a/k+8*eta and 2*eta < u/2, "amplificación", d)
    require(s > F(58, 1000), "extremo inferior")
    return 10


def poly_mul(a, b, p):
    result = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                result[i+j] = (result[i+j]+x*y) % p
    return result


def poly_der(a, p):
    return [i*y % p for i, y in enumerate(a) if i] or [0]


def poly_eval(a, x, p):
    total = 0
    for v in reversed(a):
        total = (total*x+v) % p
    return total


def kernel(matrix, p):
    # Eliminación sobre el cuerpo primo y una coordenada libre fijada a uno.
    cols = len(matrix[0])
    pivots = []
    for j in range(cols):
        i = len(pivots)
        first = next((h for h in range(i, len(matrix)) if matrix[h][j]), None)
        if first is None:
            continue
        matrix[i], matrix[first] = matrix[first], matrix[i]
        inv = pow(matrix[i][j], -1, p)
        matrix[i] = [v*inv % p for v in matrix[i]]
        for k in range(i+1, len(matrix)):
            a = matrix[k][j]
            if a:
                matrix[k] = [(x-a*y) % p for x, y in zip(matrix[k], matrix[i])]
        pivots.append(j)
    free = sorted(set(range(cols))-set(pivots))
    require(free, "sistema sin núcleo")
    solution = [0]*cols
    solution[free[-1]] = 1
    for row, j in reversed(list(zip(matrix, pivots))):
        solution[j] = -sum(x*y for x, y in zip(row, solution)) % p
    return solution


def stepanov(p, m, f, a, b):
    # Dimensiones de ensayo. Se comprueban las hipótesis de dimensión directamente.
    d = len(f)-1
    h = (p-1)//m
    r = m*b-1
    require((p-1) % m == 0 and a < h and r < p, "intervalos de órdenes")
    require(2*a*b*m > 2*r*(a+b)+d*r*r, "número de condiciones")
    roots = [x for x in range(1, p) if pow(x, m, p) == 1]
    require(len(roots) == m and f[0] == 0 and f[1] % p, "raíces simples")
    labels = list(product(range(a), range(b), range(m)))
    powers = [[1]]
    for _ in range((m-1)*h):
        powers.append(poly_mul(powers[-1], f, p))
    for xi in roots:
        rows = []
        polynomials = [[0]*i+[1] for i, j, c in labels]
        for l in range(r):
            constraints = [[0]*len(labels) for _ in range(a+b+l*(d-1))]
            for u, (i, j, c) in enumerate(labels):
                part = polynomials[u]
                for index, value in enumerate(part):
                    constraints[j+index][u] = pow(xi, c, p)*value % p
                a1 = poly_mul(f, poly_der(part, p), p)
                a2 = poly_mul(poly_der(f, p), part, p)
                polynomials[u] = [((a1[k] if k < len(a1) else 0)+(h*c-l)*v) % p
                                  for k, v in enumerate(a2)]
            rows.extend(constraints)
        solution = kernel([row[:] for row in rows], p)
        require(all(sum(x*y for x, y in zip(row, solution)) % p == 0 for row in rows),
                "ecuaciones de Stepanov")
        phi = [0]*(a+(b-1)*p+(m-1)*h*d)
        for coefficient, (i, j, c) in zip(solution, labels):
            for exponent, value in enumerate(powers[h*c]):
                index = exponent+i+j*p
                phi[index] = (phi[index]+coefficient*value) % p
        require(any(phi), "polinomio auxiliar nulo")
        degree = max(index for index, value in enumerate(phi) if value)
        hits = [x for x in range(p) if pow(poly_eval(f, x, p), h, p) == xi]
        require(r*len(hits) <= degree, "multiplicidad, grado", p, m, xi)
        for l in range(r):
            require(all(poly_eval(phi, x, p) == 0 for x in hits), "derivadas", p, m, l)
            phi = poly_der(phi, p)
    return len(roots)


def fourth_moment(p, q, b):
    mod = p*q
    chars = [leg(i, p)*leg(i, q) for i in range(mod)]
    weights = [(-1)**i for i in range(1, b+1)]
    direct = sum(sum(a*chars[(y+i) % mod] for i, a in enumerate(weights, 1))**4
                 for y in range(mod))
    expansion = 0
    exceptional = 0
    for indices in product(range(1, b+1), repeat=4):
        lp = sum(prod(leg(y+i, p) for i in indices) for y in range(p))
        lq = sum(prod(leg(y+i, q) for i in indices) for y in range(q))
        expansion += lp*lq*prod(weights[i-1] for i in indices)
        exceptional += all(indices.count(i) != 1 for i in indices)
    require(expansion == direct and exceptional == 3*b*b-2*b, "momento completo", mod)
    n = 8
    h = 3
    require(2*n*h < mod and n < min(p, q), "rango de colisiones")
    for start in range(-mod, mod):
        count = [0]*mod
        for x in range(start, start+n):
            for t in range(1, h+1):
                count[x*pow(t, -1, mod) % mod] += 1
        limit = h*h+sum(F(n*gcd(a, c), max(a, c)) for a in range(1, h+1) for c in range(1, h+1))
        require(sum(count) == n*h and sum(value**2 for value in count) <= limit,
                "colisiones en el intervalo", start)
    return 2*mod


def sign_family():
    # Para cuatro coordenadas, cada tupla de residuos tiene R^4 preimágenes.
    n, q = 251, 17
    a, origins = (5, 7, 11, 13), (5, 1, 7, 4)
    d = indicators(n, a, origins)
    rows = signals(n, a, origins)
    nodes = (3, 5, 7, 11, 13, 17, 19, 23)
    r = 29
    for i, p in enumerate(nodes):
        den = prod(p-h for h in nodes if h != p)
        for j, t in enumerate(nodes):
            value = prod(t-h for h in nodes if h != p)*pow(den, -1, r) % r
            require(value == int(i == j), "interpolación en ocho primos")
    u = [0]*q
    simple = [0]*q
    for x, v in enumerate(d, 1):
        u[x % q] += bool(v)
        if v:
            simple[x % q] += F(sum(t*t for t in rows[x-1]), v)
    total = q**len(a)
    outputs = []
    for signs in product([-1, 0, 1], repeat=len(a)):
        weight = prod((q-1)//2 if t else 1 for t in signs)
        scores = [0]*q
        for x, (v, row) in enumerate(zip(d, rows), 1):
            if v:
                s = sum(t*c for t, c in zip(row, signs))
                scores[x % q] += F(s*s, v)
        outputs.append((F(weight, total), scores))
    require(sum(w for w, row in outputs) == 1, "ley de signos")
    means = [sum(w*row[i] for w, row in outputs) for i in range(q)]
    require(means == [F(q-1, q)*v for v in simple], "media de la diagonal")
    require(all(0 <= F(q, n)*(u[i]-means[i]) <= F(n+q, q*n)+F(q*len(a), n)
                for i in range(q)), "ceros del carácter")
    size = sum(F(8, p)**2 for p in a)
    moments = [sum(w*(F(q, n)*(row[i]-means[i]))**4 for w, row in outputs)
               for i in range(q)]
    require(all(v <= size**2 for v in moments), "cuarto momento por clase")
    gap = F(q, n)*(min(means)-sum(w*min(row) for w, row in outputs))
    require(0 < gap and gap**4 <= sum(moments), "mínimo antes de la media", gap)
    return len(outputs), gap


def finite_plane():
    q = 17
    a, t = 3, 8
    d = []
    for x, y in product(range(q), repeat=2):
        hit = [int((y-i*x) % q == 0) for i in range(a+t)]
        d.append((sum(hit[:a]), sum(hit[a:])))
    require(sum(v*w for v, w in d) == a*t, "parejas del plano")
    require(sum(w for v, w in d if v) == t, "soporte del plano")
    return len(d)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="omitir las constantes del cambio de índice")
    args = parser.parse_args()
    shifts = change_of_variable(7, 11, 7, 11, -1, -1, 1, args.self_test)
    for b, c, z, w in product(range(1, 6), range(1, 8), range(5), range(7)):
        shifts += change_of_variable(5, 7, b, c, z, w, -2)
    profiles = 0
    for aa in product(range(1, 4), range(1, 6)):
        for tt in product(range(1, 8), range(1, 12)):
            profile(127, (3, 5), (7, 11), aa, tt)
            profiles += 1
    t = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
    a = (11, 13)
    # Centro único en 1. Se comprueba también el ejemplo de conjunto denso.
    n = 4001
    m, ratio = profile(n, a, t, (1, 1), (1,)*len(t))
    profiles += 1
    require(m > 0 and ratio > 2, "ejemplo en la razón solicitada", m, ratio)
    dt = indicators(n, t, (1,)*len(t))
    complement = [i for i, b in enumerate(dt) if not b][:int(n*mass(a))]
    require(len(complement) == int(n*mass(a)) and sum(dt[i] for i in complement) == 0,
            "conjunto denso")
    lists = [list_test(n0, a, t[:5], pair) for n0 in (215, 251, 401)
             for pair in product(range(1, 12), range(1, 14))]
    marked, repeated = map(sum, zip(*lists))
    require(repeated > 0, "faltan listas con varias opciones en un primo")
    margins = numbers()
    auxiliary = stepanov(257, 2, [0, 2, -3, 1], 20, 2)
    auxiliary += stepanov(127, 3, [0, -1, 1], 36, 2)
    intervals = fourth_moment(11, 13, 4)+fourth_moment(13, 17, 6)
    signs, gap = sign_family()
    plane = finite_plane()
    print("CONTROL_OK", f"perfiles={profiles}", f"centro={m}/{n}", f"marcadas={marked}",
          f"listas_múltiples={repeated}",
          f"cambios={shifts}", f"auxiliares={auxiliary}", f"intervalos={intervals}",
          f"signos={signs}", f"brecha={gap}", f"plano={plane}", f"márgenes={margins}")


if __name__ == "__main__":
    main()
