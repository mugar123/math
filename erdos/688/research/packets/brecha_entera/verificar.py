"""B-228. Controles finitos independientes, con enteros y fracciones."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, islice, product
from math import comb, factorial, gcd, isqrt, lcm, prod
import sys


def need(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def log_bounds(x, count=20):
    """Encierra log(x) para x racional en [1,2], con cola geométrica."""
    need(1 <= x <= 2, "argumento de log", x)
    t = F(x - 1, x + 1)
    lo = 2 * sum(t**j / j for j in range(1, 2 * count, 2))
    tail = 2 * t**(2 * count + 1) / ((2 * count + 1) * (1 - t*t))
    return lo, lo + tail


def cube_bounds(x):
    """Raíz cúbica encerrada entre racionales consecutivos de paso 10^-10."""
    unit = 10**10
    x = F(x)
    need(0 <= x <= 3, "rango de raíz cúbica", x)
    target = x.numerator * unit**3
    lo, hi = 0, 2 * unit
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**3 * x.denominator <= target:
            lo = mid
        else:
            hi = mid
    need(lo**3*x.denominator <= target < hi**3*x.denominator, "cubos")
    return F(lo, unit), F(hi, unit)


def moment_bounds(j, q):
    """(22c). Mayoración monótona de la integral y dos tangentes afines."""
    sigma = F(1, 3)
    c_lo, c_hi = cube_bounds(3)

    def w0(x):
        lo, hi = cube_bounds(1/x)
        return c_lo - F(2, 3)*hi, c_hi - F(2, 3)*lo

    cap = w0(F(2, 3))[1] + (w0(F(5, 6))[1] - w0(F(1, 2))[0])/2
    need(cap < F(3, 4), "coeficiente de niveles")
    count = 4096
    scale = 10**12
    amount = 0
    left = sigma
    wleft = w0(left)
    for k in range(1, count+1):
        right = sigma + sigma*k/count
        wright = w0(right)
        upper = (2*wright[1]/(2*left+sigma)
                 + (w0(left+sigma)[1]-wleft[0])/(2*left+2*sigma))
        # Cada redondeo se realiza hacia arriba antes de multiplicar por el ancho.
        amount += -((-upper.numerator*scale)//upper.denominator)
        left, wleft = right, wright
    c0 = c_lo - sigma*F(amount, count*scale)
    need(left == 2*sigma and c0 > F(1114, 1000), "integral de los niveles")
    m0 = F(1474, 1000)
    upper_log = log_bounds(m0)[1]
    upper_root = cube_bounds(m0)[1]
    for m in (1, 2):
        inc = m/m0-1
        tangent = (F(1114, 1000)-F(3, 4)*(j-m+1+upper_log+inc)
                   - q*upper_root*(1+inc/3))
        need(tangent > F(2, 10000), "tangentes en el extremo", m)
    return c0.numerator*10**6//c0.denominator


def constants():
    j = F(14923041, 10**8)
    r = F(1650015, 10**6)
    q = F(937, 1000)
    upper_log_two = log_bounds(F(2))[1]
    theta = F(30303, 50000)
    need(j + log_bounds(1/theta)[1] < r * (1 - theta), "tope de posición")
    grid = moment_bounds(j, q)
    e_lo = sum(F(1, factorial(k)) for k in range(21))
    e_hi = e_lo + F(22, 21 * factorial(21))
    alpha_lo, alpha_hi = 1/e_hi, 1/e_lo
    delta_hi = (3 * alpha_hi - 1) / 2
    need(F(17, 20) < (e_lo-1)/2 < (e_hi-1)/2 < F(87, 100),
         "ventana de primos")
    need(delta_hi < F(1, 10) and alpha_hi/2 < F(1, 5), "bordes")
    lam, eta = F(102, 1000), F(1, 1000)
    need(F(1, 10) < lam and lam + eta < 3*alpha_lo - 1, "celda de producto")
    need(1 + (lam + eta)/(2*alpha_lo) < F(8, 3), "factores de grado acotado")
    need(F(39, 100) + F(37, 200) < 1 - F(37, 100) + eta < 1 - alpha_lo + eta,
         "últimas filas")
    # A² = (1-log 2)² 3e/8 exp(-3J/e). Truncación impar por debajo.
    x = 3 * j * alpha_hi
    need(0 < x < 1, "serie alternada")
    exp_lo = sum((-x)**k / factorial(k) for k in range(18))
    a2_lo = (1 - upper_log_two)**2 * 3 * e_lo / 8 * exp_lo
    need(a2_lo > F(285318, 10**6)**2, "constante A")
    for q2, gap in ((1/q**3, F(9520, 10**5)), (r, F(8171, 10**5))):
        need(alpha_lo**2 * a2_lo > gap**2 * q2, "brecha", q2, gap)
    for kappa, margin in ((F(1, 25), F(909, 10000)), (F(9, 100), F(85, 10000))):
        need(a2_lo*q**3 > (r*margin + e_hi*kappa)**2, "huecos", kappa, margin)
    need((1-alpha_hi)**2 * a2_lo > 16 * r * F(3510, 10**5)**2, "criba")
    return grid, "9520/100000", "8171/100000", "3510/100000"


def is_prime(k):
    return k >= 2 and all(k % j for j in range(2, isqrt(k)+1))


def column_masses(w, q):
    """El índice de la lista corresponde a la posición i-1."""
    return tuple(sum(w[a::q]) for a in range(q))


def smooth(v, h, cyclic=False):
    """v y la salida son pesos enteros. Denominadores sum(v) y h sum(v)."""
    n = len(v)
    prefix = [0]
    for x in v:
        prefix.append(prefix[-1] + x)
    w = [prefix[i] - prefix[max(0, i-h)] for i in range(1, n+1)]
    if cyclic:
        for i in range(h-1):
            w[i] += prefix[n] - prefix[n+i-h+1]
    return w


def check_smoothing(v, h, cyclic=False):
    n = len(v)
    w = smooth(v, h, cyclic)
    mass = sum(v)
    t = sum(w)
    for q in range(1, 2*n+3):
        m = column_masses(w, q)
        cap = h * max(column_masses(v, q))
        need(max(m) <= cap, "capacidad de clase", n, h, q, max(m), cap)
        need(max(abs(q*a - t) for a in m) <= q * mass, "discrepancia", n, h, q)
    other = [0] * n
    for j in range(h):
        for i in range(n-j):
            other[i+j] += v[i]
    need(other == w, "suma por traslaciones")
    need(2*(mass*h-t) <= max(v)*h*(h-1), "borde", v, h)
    need(max(w) <= h*max(v) and min(w) >= 0, "peso")
    need(all(abs(x-y) <= max(v) for x, y in zip(w, w[1:])), "diferencias")
    return w


def smoothed_profiles(distort):
    v = (0, 1, 1)
    w = check_smoothing(v, 2, distort)
    need(w == [0, 1, 2], "ejemplo del borde")
    need(F(max(column_masses(w, 2)), sum(w)) == F(2, 3), "renormalización")
    need(F(max(column_masses(smooth(v, 2, True), 2)), 4) == F(3, 4), "ciclo")
    profiles = 0
    for n in range(2, 7):
        for v in product(range(3), repeat=n):
            if not any(v):
                continue
            for h in range(1, n+1):
                check_smoothing(v, h)
                profiles += 1
    return profiles


def fractional_degree(n, distributions):
    """La entrada de cada primo está indexada por los residuos 0,...,p-1."""
    for p, values in distributions.items():
        need(is_prime(p) and len(values) == p, "módulo fraccionario", p)
        need(min(values) >= 0 and sum(values) == 1, "distribución", p)
    return [sum(z[i % p] for p, z in distributions.items()) for i in range(1, n+1)]


def six():
    n = 6
    v = (2, 3, 4, 4, 3, 2)
    distributions = {3: [F(2, 9), F(2, 9), F(5, 9)],
                     5: [F(0), F(1, 3), F(0), F(1, 3), F(1, 3)]}
    for cutoff, value in ((2, F(5, 9)), (1, F(19, 18))):
        if cutoff == 1:
            distributions[2] = [F(1, 2)]*2
        primal = min(fractional_degree(n, distributions))
        dual = F(sum(max(column_masses(v, p)) for p in distributions), sum(v))
        need(primal == value == dual, "óptimo finito", cutoff, primal, dual)
    tests = 0
    for residues in product(range(2), range(3), range(5)):
        for add in (False, True):
            choices = list(zip((2, 3, 5), residues))[0 if add else 1:]
            degrees = [sum(i % p == a for p, a in choices) for i in range(1, n+1)]
            for h in range(1, n+1):
                den = h*sum(v)
                weights = [F(t, den) for t in smooth(v, h)]
                tau = sum(weights)
                excess = sum(w*max(d-1, 0) for w, d in zip(weights, degrees))
                holes = sum(w for w, d in zip(weights, degrees) if not d)
                hits = sum(w*d for w, d in zip(weights, degrees))
                need(hits == tau + excess - holes, "balance de masa")
                cost = tau/2 + F(1, h) if add else F(0)
                need(F(max(v)*degrees.count(0), sum(v)) >= holes
                     >= excess + tau - F(5, 9) - cost, "contabilidad del salto")
                tests += 1
    return tests


def can_cover(n, primes, target):
    """Recorre uniones. Poda solo si ni las clases más largas bastarían."""
    masks = {0}
    left = sum((n+p-1)//p for p in primes)
    for p in primes:
        left -= (n+p-1)//p
        classes = [sum(1 << (i-1) for i in range(1, n+1) if i % p == a)
                   for a in range(p)]
        masks = {x | y for x in masks for y in classes
                 if (x | y).bit_count() + left >= target}
        if not masks:
            return False
    return any(x.bit_count() >= target for x in masks)


def twenty_three():
    n = 23
    primes = [p for p in range(2, n+1) if is_prime(p)]
    dist = {p: [F(1, p)]*p for p in primes if p > 2}
    dist[3] = [F(3, 10), F(7, 20), F(7, 20)]
    dist[23] = [F(36 if i % 3 == 0 else 13, 460) for i in range(1, n+1)]
    dist[23] = dist[23][-1:] + dist[23][:-1]
    profile = fractional_degree(n, dist)
    need(min(profile) == max(profile) > 1, "fraccionario con el primo 3")
    need(sum(F(1, p) for p in dist) < 1, "fase uniforme insuficiente")
    need(sum((n+p-1)//p for p in primes if p > 3) < n, "sin el primo 3")
    for cut, best in ((1, 23), (2, 21), (3, 17)):
        available = [p for p in primes if p > cut]
        need(can_cover(n, available, best), "unión alcanzable", cut)
        need(not can_cover(n, available, best+1), "unión imposible", cut)
    return str(min(profile)), "0/2/6"


def check_levels(values):
    """Diferencias de dos niveles, integral exacta por capas y Cauchy."""
    n = len(values)
    top = max(values)
    total = sum(values)
    lip = max(abs(x-y) for x, y in zip(values, values[1:]))
    # Se multiplica la escala U por total/n.
    pairs = [max([top]+[x+y for x, y in zip(values, values[step:])])
             for step in range(1, n+1)]
    for step, b in enumerate(pairs, 1):
        need(b <= max(column_masses(values, step)), "precio de una pareja")
        if step < n-1:
            need(abs(b-pairs[step]) <= lip, "cambio de paso")
    knots = set(pairs) | {F(total, j) for j in range(1, n+1)} | {0, 2*top}
    knots = sorted(knots)
    integral = sum((y-x)*sum(total <= x*j and x < b for j, b in enumerate(pairs, 1))
                   for x, y in zip(knots, knots[1:]))
    need(integral == sum(max(0, b-F(total, j)) for j, b in enumerate(pairs, 1)),
         "integración por niveles")
    tests = 0
    # Los dos índices de nivel recorren una malla de paso 1/2.
    for x, y in product(range(2*top), repeat=2):
        if x+y < 2*top:
            continue
        a = [i for i, t in enumerate(values) if 2*t > x]
        b = [i for i, t in enumerate(values) if 2*t > y]
        diff = {i-j for i in a for j in b}
        need(len(diff) >= len(a)+len(b)-1, "diferencias con signo")
        steps = {abs(t) for t in diff if t}
        need(all(2*pairs[j-1] > x+y for j in steps), "parejas de dos niveles")
        above = sum(2*total <= j*(x+y) < 2*j*p for j, p in enumerate(pairs, 1))
        need((len(a)+len(b)-2*above-2)*(x+y) <= 4*total, "cota de dos niveles")
        tests += 1
    # f=t³, l=t², b=t en la desigualdad que conduce a (12a).
    degrees = [2 + (n-i) % 4 for i in range(n)]
    mid = sum(t*t*d*d for t, d in zip(values, degrees))
    first = sum(t**3*d for t, d in zip(values, degrees))
    last = sum(t*d**3 for t, d in zip(values, degrees))
    need(mid**2 <= first*last, "tres pesos del mismo sitio")
    return tests


def levels():
    tests = 0
    profiles = 0
    for n in range(2, 9):
        for v in product((0, 1), repeat=n):
            if any(v):
                tests += check_levels(v)
                tests += check_levels(smooth(v, max(2, n//2)))
                profiles += 2
    for v in ((2, 3, 4, 4, 3, 2), (1, 3, 0, 0, 1, 4, 2)):
        tests += check_levels(v)
        profiles += 1
    return profiles, tests


def sieve():
    """Gram de frecuencias reducidas, evaluada por sumas de Ramanujan."""
    tests = []
    for left, length, z in ((1000, 200, 3), (2400, 700, 5), (4900, 1700, 7),
                            (10500, 3000, 10)):
        primes = [x for x in range(left+1, left+length+1) if is_prime(x)]
        need(z*z <= length and left*left > length, "dominio de criba")
        number = len(primes)
        mu = {1: 1}
        phi = {1: 1}
        for d in range(2, z+1):
            mu[d] = -sum(mu[a] for a in range(1, d) if d % a == 0)
            phi[d] = sum(gcd(a, d) == 1 for a in range(d))
        harmonic = sum(F(1, d) for d in mu)
        multiplier = sum(F(mu[d]**2, phi[d]) for d in mu)
        need(multiplier >= harmonic, "radicales")
        differences = Counter(abs(p-q) for p in primes for q in primes)
        energy_sum = 0
        for d in mu:
            coeff = [sum(a*mu[d//a] for a in range(1, d+1)
                         if d % a == k % a == 0) for k in range(d)]
            need(all(coeff[p % d] == mu[d] for p in primes), "frecuencia reducida")
            value = sum(m*coeff[t % d] for t, m in differences.items())
            need(phi[d] * value >= (number*mu[d])**2, "Cauchy en denominador")
            energy_sum += value
        row = length + 2*z*z*sum(F(1, j) for j in range(1, z*z//2 + 1))
        need(number**2 * multiplier <= energy_sum <= row * number, "Gram")
        tests.append((number, energy_sum))
    return tests


def determinant(matrix):
    """Eliminación entera de Bareiss, con intercambio de filas."""
    a = [list(row) for row in matrix]
    size = len(a)
    sign, divisor = 1, 1
    for k in range(size-1):
        if not a[k][k]:
            idx = next((i for i in range(k+1, size) if a[i][k]), None)
            if idx is None:
                return 0
            a[k], a[idx] = a[idx], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, size):
            for j in range(k+1, size):
                num = pivot*a[i][j] - a[i][k]*a[k][j]
                a[i][j], rem = divmod(num, divisor)
                need(rem == 0, "división del determinante")
        divisor = pivot
    return sign*a[-1][-1]


def plane(rows, left, degree):
    powers = [(i, s-i) for s in range(degree+1) for i in range(s+1)]
    need(len(powers) == len(rows), "dimensión")
    need(3*sum(i for i, j in powers) == 3*sum(j for i, j in powers)
         == degree*len(rows), "suma de grados")
    original = determinant([[x**i*y**j for i, j in powers] for x, y, _ in rows])
    shifted = determinant([[(x-left)**i*y**j for i, j in powers] for x, y, _ in rows])
    integral = determinant([[comb(x-left, i)*comb(y, j) for i, j in powers]
                            for x, y, _ in rows])
    divisor = prod(factorial(i)*factorial(j) for i, j in powers)
    need(original == shifted == divisor*integral, "traslado y factoriales")
    if not integral:
        return 0, 0
    counts = Counter(mark for _, _, marks in rows for mark in marks)
    factors = 0
    for (r, t), v in sorted(counts.items()):
        need(gcd(divisor, r) == 1, "divisor permitido", r)
        for j in range(v):
            power = j//(degree+1)
            integral, rem = divmod(integral, r**power)
            need(rem == 0, "valoración tras desplazar", r, t)
            factors += power
    return 1, factors


def balanced(primes, coeffs, active, weights, residual):
    denominator = lcm(*primes)
    need(sum(c*(denominator//p) for p, c in coeffs.items()) == 0, "centrado")
    norm = max(map(abs, coeffs.values()))
    l1 = sum(map(abs, coeffs.values()))
    w = sum(f * max(len(hits)-1, 0) for f, hits in zip(weights, active))
    error = sum(f * sum(coeffs.get(p, 0) for p in hits)**2
                for f, hits in zip(weights, active) if len(hits) >= 2)
    need(error <= 2*w*norm**2 + residual*l1**2, "energía centrada")
    moments = [sum(f*len(hits)**k for f, hits in zip(weights, active) if len(hits) >= 2)
               for k in (1, 2, 3)]
    need(moments[0] <= 2*w and moments[1]**2 <= moments[0]*moments[2],
         "Cauchy ponderada")


def cell_norm(rows, left, kmax, weights, omega):
    n = len(weights)
    values = [weights[t*left] if t*left < n else 0 for t in range(kmax)]
    lip = max(abs(x-y) for x, y in zip(weights, weights[1:]))
    top = max(weights)
    need(left * sum(x*x for x in values) <= sum(x*x for x in weights)
         + (n//left)*top*lip*left*(left-1) + left*top**2, "bloques del peso")
    table = Counter()
    sites, index, error = 0, 0, 0
    for m, z, marks in rows:
        for r, t in marks:
            y = z + t*m
            offset = y-1-t*left
            need(0 <= t < kmax and 0 <= offset, "límites del índice")
            need(abs(weights[y-1] - values[t]) <= lip*offset, "sustitución del sitio")
            table[r, t] += 1
            sites += weights[y-1]*omega[r]
            index += values[t]*omega[r]
            error += lip*offset*omega[r]
    need(abs(sites-index) <= error, "error acumulado")
    norm = sum(num*num for num in table.values())
    need(index**2 <= norm * sum(x*x for x in values) * sum(y*y for y in omega.values()),
         "Cauchy por índice y primo")
    return norm


def row_profile(phase, n=9000, p0=29, h=3620):
    s = tuple(p for p in range(p0+1, 60) if is_prime(p))
    small = s[:-1]
    full = tuple(p for p in range(p0+1, 90) if is_prime(p))
    kmax = (n+p0**2-1)//p0**2
    need(p0**3 > n and kmax < p0, "término único")
    need(h**10 <= n**9 < (h+1)**10, "redondeo del promedio")
    residues = {p: phase(p) % p for p in full}
    v = [((i//733)**2 + (i//47)) % 5 for i in range(n)]
    weights = smooth(v, h)
    active = [tuple(p for p in full if i % p == residues[p]) for i in range(1, n+1)]
    active_s = [tuple(p for p in a if p in s) for a in active]
    tail = [len(a) for a in active_s if len(a)**2 > 4*len(s)]
    need(sum(tail) <= 2*len(s) and sum(x*x for x in tail) <= 2*len(s)**2, "cola")
    unit = lcm(*full)
    reciprocal = {p: unit//p for p in full}
    omega = {r: p0 * reciprocal[r] for r in s}
    m0 = sum(reciprocal[p] for p in s)
    m = sum(reciprocal.values())
    for test in ({p: int(p in small) for p in s}, omega):
        mass = sum(test[p]*reciprocal[p] for p in s)
        coeffs = {p: m0*test[p]-mass for p in s}
        balanced(s, coeffs, active, weights, sum(v))
    balanced(full, {p: m0 - m*int(p in s) for p in full}, active, [1]*n, 1)
    direct, lower, count = 0, 0, 0
    for a, weight in zip(active_s, weights):
        if len(a)**2 > 4*len(s):
            continue
        x = sum(p in small for p in a)
        y = sum(omega[r] for r in a)
        subtract = sum(omega[r] for r in a if r in small)
        direct += weight*(x*(x-1)*y - 2*(x-1)*subtract)
        lower += weight*x*(x-1)*(y-2*unit)
        count += len(a)*(len(a)-1)*(len(a)-2)
    cells = {}
    total, marked = 0, 0
    for p, q in combinations(s, 2):
        step = p*q
        b = residues[p] + p * (((residues[q]-residues[p])*pow(p, -1, q)) % q)
        z = 1 + (b-1) % step
        marks = []
        for t, site in enumerate(range(z, n+1, step)):
            a = active_s[site-1]
            need(p in a and q in a, "resto chino")
            if len(a)**2 > 4*len(s):
                continue
            for r in a:
                if r == p or r == q:
                    continue
                need(t == ((residues[r]-z)*pow(step, -1, r)) % r, "índice de marca")
                marks.append((r, t))
                if p in small and q in small:
                    total += weights[site-1]*omega[r]
        need(len(set(r for r, _ in marks)) == len(marks), "primo repetido en la fila")
        marked += len(marks)
        # Celdas más gruesas en este ejemplo para tener bases no singulares.
        left = step//(p0*p0)*(p0*p0)
        cells.setdefault(left, []).append((step, z, marks))
    need(2*total == direct >= lower, "tercer primo ponderado")
    need(2*marked == count, "factor dos en las ternas")
    norms, bases, nonsingular, divisors = 0, 0, 0, 0
    for left, rows in cells.items():
        norms += cell_norm(rows, left, kmax, weights, omega)
        for degree in (2, 3):
            size = comb(degree+2, 2)
            for batch in islice(combinations(rows, size), 96):
                good, factors = plane(batch, left, degree)
                bases += 1
                nonsingular += good
                divisors += factors
    return marked, len(tail), norms, bases, nonsingular, divisors


def marks():
    def split(p):
        return 100 if p in (31, 37, 47, 59) else 131

    profiles = [row_profile(split), row_profile(lambda p: 178)]
    for k in range(1, 13):
        profiles.append(row_profile(lambda p: (k*853)//p + p//3))
    totals = tuple(map(sum, zip(*profiles)))
    need(min(totals) > 0, "cobertura del ensayo de filas", totals)
    return totals


def main():
    need(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    profiles = smoothed_profiles(sys.argv[1:] == ["--self-test"])
    cases, table = six(), twenty_three()
    counts, cells = levels(), marks()
    print("CONTROL_OK", "pesos", profiles, "saltos", cases, "n23", table,
          "niveles", counts, "filas", cells, "criba", sieve(), "brechas", constants())


if __name__ == "__main__":
    main()
