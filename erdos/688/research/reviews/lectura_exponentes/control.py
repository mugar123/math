"""Revisión B-228. Pruebas independientes con enteros y fracciones."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(a, b):
    return [p for p in range(a + 1, b + 1)
            if p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))]


def jump(mutate):
    """El salto de 3 sitios llega exactamente a uno. En 6 lo sobrepasa."""
    count = 0
    for v, primal, value in [
        ([1, 1, 1], {3: [1, 1, 1]}, F(1, 3)),
        ([2, 3, 4, 4, 3, 2], {3: [2, 2, 5], 5: [0, 1, 0, 1, 1]}, F(5, 9)),
    ]:
        n = len(v)
        sites = range(1, n + 1)
        for add in (False, True):
            if add:
                if n == 3:
                    primal[3] = [0, 0, 1]
                primal[2] = [0, 1] if n == 3 else [1, 1]
            dual = F(sum(max(sum(v[i-1] for i in sites if i % p == a)
                             for a in range(p)) for p in primal), sum(v))
            low = min(sum(F(mu[i % p], sum(mu)) for p, mu in primal.items())
                      for i in sites)
            check(dual == low and ((dual >= 1) == add), "salto", n, add)
            check(add or dual == value, "valor en el corte", n)
            for residues in product(*map(range, primal)):
                degree = [sum(i % p == a for p, a in zip(primal, residues)) for i in sites]
                for h in sites:
                    w = [F(sum(v[max(0, i-h):i]), h*sum(v)) for i in sites]
                    mass = sum(w)
                    holes = sum(t for t, d in zip(w, degree) if d == 0)
                    excess = sum(t*(d-1) for t, d in zip(w, degree) if d > 1)
                    # Se puede pagar el coste exacto de la clase añadida.
                    cost = sum(w[i-1] for i in sites if i % 2 == residues[-1]) if add else 0
                    check(cost <= mass/2 + F(1, h), "coste de la clase")
                    if mutate and n == 3 and not holes:
                        cost = 0
                    check(holes >= mass + excess - value - cost,
                          "falta el primo del salto", n, residues, h)
                    count += 1
    return count


def optimum_23():
    """Se completa la etapa pequeña por emparejamientos de distintas diferencias."""
    n = 23
    sites = set(range(1, n+1))
    all_p = primes(1, n)
    large = all_p[-4:]

    def pairs(uncovered, steps):
        if not steps or len(uncovered) < 2:
            return 0
        p = steps[0]
        return max([pairs(uncovered, steps[1:])] +
                   [1 + pairs(uncovered - {i, i+p}, steps[1:])
                    for i in uncovered if i+p in uncovered])

    maxima = []
    for threshold in (1, 2, 3):
        small = [p for p in all_p[:-4] if p > threshold]
        best = 0
        for residues in product(*map(range, small)):
            free = {i for i in sites if all(i % p != r for p, r in zip(small, residues))}
            best = max(best, min(n, n - len(free) + len(large) + pairs(free, large)))
        maxima.append(best)
    check(maxima == [23, 21, 17], "óptimos enteros", maxima)
    uniform = sum(F(1, p) for p in all_p if 3 < p < 23)
    check(uniform + F(1, 3) + F(1, 23) < 1, "uniforme")
    bonus = {i: F(36 if i % 3 == 0 else 13, 460) for i in sites}
    check(sum(bonus.values()) == 1, "masa 23")
    degrees = {uniform + bonus[i] + F(6 if i % 3 == 0 else 7, 20) for i in sites}
    check(degrees == {F(74394429, 74364290)}, "primal 23")
    check(sum((n+p-1)//p for p in all_p if p > 3) < 23, "sin 3")
    return maxima


def windows():
    count = 0
    for n in range(2, 9):
        for bits in range(1, 1 << n):
            selected = [i for i in range(n) if bits >> i & 1]
            for h in range(1, n+1):
                f = [sum(i <= j < i+h for j in selected) for i in range(n)]
                check(sum(f) == sum(min(h, j+1) for j in selected), "preimágenes")
                check(sum(t*t for t in f) <= h*sum(f), "norma del peso")
                check(max(abs(t-u) for t, u in zip(f, f[1:])) <= 1, "pendiente")
                for q in range(1, n+2):
                    sums = [sum(f[a::q]) for a in range(q)]
                    size = max(sum(j % q == a for j in selected) for a in range(q))
                    check(max(sums) <= h*size and
                          max(abs(q*x-sum(f)) for x in sums) <= q*len(selected),
                          "pérdida de masa", n, bits, h, q)
                count += 1
    return count


def levels():
    """Todas las parejas reales de umbrales, con extremos semiabiertos."""
    profiles = pieces = regularized = 0
    for n in range(2, 8):
        for v in product((0, 1, 3), repeat=n):
            m, total = max(v), sum(v)
            if not total:
                continue
            profiles += 1
            top = [max([m] + [v[i] + v[i+j] for i in range(n-j)]) for j in range(1, n+1)]
            # Las alturas crudas usan total/j en vez de n/j.
            knots = sorted({0, 2*m, *top, *(F(total, j) for j in range(1, n+1))})
            spans = [(x, y, sum(total <= x*j and x < t for j, t in enumerate(top, 1)))
                     for x, y in zip(knots, knots[1:]) if x < 2*m]
            check(sum((y-x)*k for x, y, k in spans) ==
                  sum(max(0, t-F(total, j)) for j, t in enumerate(top, 1)), "capas")
            vals = sorted({0, *v})
            bands = [(x, y, {i for i, t in enumerate(v) if t > x})
                     for x, y in zip(vals, vals[1:])]
            for (a, b, left), (c, d, right) in product(bands, repeat=2):
                size = len(left) + len(right)
                steps = {abs(i-j) for i in left for j in right if i != j}
                check(2*len(steps) >= size-2, "pérdida del paso cero")
                for x, y, k in spans:
                    stop = min(b+d, y)
                    if max(m, a+c, x) < stop:
                        # En el tramo abierto a la derecha, el peor caso es su límite.
                        check((size - 2*k - 2)*stop <= 2*total, "dos niveles", v, x, y)
                        pieces += 1
            # f=(r³-1)/64 y zeta=1/64. Tres pesos multiplicados por 64.
            r = [x+1 for x in v]
            f = [x**3-1 for x in r]
            ell = [4*t//x for t, x in zip(f, r)]
            beta = [16*t//x**2 for t, x in zip(f, r)]
            check(all(a*a == b*c for a, b, c in zip(ell, f, beta)), "peso geométrico")
            deg = [2 + i % 3 for i in range(n)]
            moment = lambda weight, j: sum(t*x**j for t, x in zip(weight, deg))
            check(moment(ell, 2)**2 <= moment(f, 1)*moment(beta, 3), "Cauchy")
            regularized += 1
    return profiles, pieces, regularized


def det(matrix):
    """Expansión por la última fila de cada submatriz, sin divisiones."""
    size = len(matrix)
    values = {0: 1}
    for mask in range(1, 1 << size):
        row = matrix[mask.bit_count()-1]
        values[mask] = sum((-1)**((mask >> (i+1)).bit_count()) * row[i] *
                           values[mask ^ (1 << i)] for i in range(size) if mask >> i & 1)
    return values[(1 << size)-1]


def evaluation(points, degree, left, moduli, on_curve=False):
    powers = [(i, j) for j in range(degree+1) for i in range(degree+1-j)
              if not on_curve or i < 2]
    check(len(points) == len(powers), "base")
    raw = det([[x**i * y**j for i, j in powers] for x, y, _ in points])
    shifted = det([[(x-left)**i * y**j for i, j in powers] for x, y, _ in points])
    reduced = det([[comb(x-left, i)*comb(y, j) for i, j in powers] for x, y, _ in points])
    divisor = prod(factorial(i)*factorial(j) for i, j in powers)
    check(raw == shifted == divisor*reduced != 0, "traslado o factoriales")
    D = 2 if on_curve else degree+1
    required = []
    for p, a in moduli.items():
        check(p > degree and divisor % p, "factor común")
        hits = Counter(t for x, y, marks in points for r, t in marks if r == p)
        check(all((y+t*x-a) % p == 0 for x, y, marks in points
                  for r, t in marks if r == p), "congruencia")
        exponent = sum(j//D for size in hits.values() for j in range(size))
        check(reduced % p**exponent == 0, "pendientes", p, exponent)
        required.append(exponent)
    return required


def cell():
    """Una celda de anchura real en u=7/19, con dos grupos de cinco filas."""
    n, P, K = 3**19, 3**7, 3**5
    m = P**2
    low, high = 1, n
    while low+1 < high:
        mid = (low+high)//2
        if mid**10 <= n**9:
            low = mid
        else:
            high = mid
    h = low
    check(h**10 <= n**9 < (h+1)**10 and 2*h < n, "promedio")
    p0, p1, *ends = primes(P, 2351)
    check(len(ends) == 20 and n == m*K and K < P, "banda")
    residues = {p0: 1, p1: 17}
    seeds = []
    for i, (p, q) in enumerate(zip(ends[:10], ends[19:9:-1])):
        x = p*q
        check(0 < x-m and (x-m)**500*n**51 < m**500, "ancho de celda")
        z = 1 - (23+i//5)*x
        z += p0*((17-120*x-z)*pow(p0, -1, p1) % p1)
        z = (z-1) % (p0*p1)+1
        check(1 <= z <= x, "origen")
        residues[p], residues[q] = z % p, z % q
        seeds.append((p, q, x, z))
    weight = lambda i: min(h, i, n+1-i)
    samples = [weight(1+t*m) for t in range(K)]
    energy = (n-2*h)*h*h + h*(h+1)*(2*h+1)//3
    check(abs(m*sum(a*a for a in samples) - energy) <= n*h*(m-1), "bloques")
    rows = []
    groups = Counter()
    direct = approx = budget = 0
    for p, q, x, z in seeds:
        seen = set()
        marks = []
        for t, y in enumerate(range(z, n+1, x)):
            active = {r for r, a in residues.items() if y % r == a}
            check({p, q} <= active and t < K, "fila")
            if len(active)**2 > 4*len(residues):
                continue
            for r in active - {p, q}:
                check(r not in seen and y >= 1+t*m, "índice repetido")
                seen.add(r)
                marks.append((r, t))
                groups[r, t] += 1
                direct += weight(y)
                approx += samples[t]
                budget += y - 1 - t*m
        rows.append((x, z, marks))
    check(abs(direct - approx) <= budget and
          approx**2 <= sum(v*v for v in groups.values()) * len(residues) *
          sum(t*t for t in samples), "peso por celda")
    factors = evaluation(rows, 3, m, {p0: 1, p1: 17})
    check(factors == [2, 8], "pendientes del plano", factors)
    # En Y=1+(X-1003)² la base no contiene ningún múltiplo de X².
    curve = [(1003+i, 1+i*i, [(7, 0)]) for i in (1, 6, 8, 13, 15, 20, 22, 27, 29)]
    powers = evaluation(curve, 4, 1003, {7: 2}, True)
    check(powers == [16], "pendientes del cociente", powers)
    return len(rows), sum(groups.values()), factors, powers


def upper_log(x):
    """Serie de -log(1-z) para z=1-1/x, con cola geométrica."""
    check(1 <= x <= 2, "argumento")
    z = 1 - 1/F(x)
    return sum(z**i/i for i in range(1, 49)) + z**49/(49*(1-z))


def exponential(x):
    check(0 < x <= 1, "exponencial")
    part = sum(x**i/factorial(i) for i in range(17))
    return part, part + x**17/(factorial(17)*(1-x/18))


def root(x, degree):
    x = F(x)
    scale = 10**12
    t = x.numerator*scale**degree//x.denominator
    check(t > 0, "raíz")
    # Newton entero, partiendo por encima de la raíz.
    a = 1 << ((t.bit_length()+degree-1)//degree)
    while True:
        b = ((degree-1)*a + t//a**(degree-1))//degree
        if b >= a:
            break
        a = b
    check(a**degree <= t < (a+1)**degree, "redondeo")
    return F(a, scale), F(a+1, scale)


def layers_bound(J, Q):
    s = F(1, 3)
    c, _ = root(3, 3)

    def w(x):
        lo, hi = root(1/x, 3)
        return c - 2*hi/3, c + F(1, 10**12) - 2*lo/3

    cap = w(2*s)[1] + (w(F(5, 6))[1] - w(F(1, 2))[0])/2
    check(F(3, 2)**4 < 2**3 and cap < F(3, 4), "coeficiente Phi")
    # En [1/3,2/3] se tiene |integrando''| <= 48.
    N = 64
    step = s/N
    area = 0
    for i in range(N):
        x = s + (i+F(1, 2))*step
        lo, hi = w(x)
        area += 2*hi/(2*x+s) + (w(x+s)[1]-lo)/(2*x+2*s)
    c0 = c - step*area - 48*s*step**2/24
    check(c0 > F('1.114'), "cuadratura")
    # La diferencia con Q M^(1/3) tiene segunda derivada entre 0 y 1.
    N = 128
    lower = []
    for i in range(N+1):
        m = 1 + F(i, N)
        lower.append(F('1.114') - F(3, 4)*(J-m+1+upper_log(m)) - Q*root(m, 3)[1])
    margin = min(lower) - F(1, 8*N*N)
    check(margin > F('.0002'), "interpolación en M")
    return [int(x*10**6) for x in (c0, margin)]


def bounds():
    J, R, Q = map(F, ('.14923041', '1.650015', '.937'))
    low, high = (x**4 for x in exponential(F(1, 4)))
    al, ah = 1/high, 1/low
    delta_max = (3*ah-1)/2
    log2 = upper_log(2)
    theta = F('.60606')
    check((1-theta)*R > J+upper_log(1/theta), "R")
    check(F(1, 3) < al < F(7, 19) < F('.37') and ah < F(7, 19), "u")
    check(F('.1') < F('.102') and F('.103') < 3*al-1, "celda")
    check(1 + F('.103')/(2*al) < F(8, 3), "curva")
    check(F('.39') + F('.37')/2 < 1-F('.37')+F('.001'), "últimas filas")
    check(delta_max < F('.1') and ah/2 < F('.2'), "borde")
    check(F(17, 30) + F(1, 10) < F('.8') < (low-1)/2 < (high-1)/2 <
          1-delta_max <= 1-(3*al-1)/2 < F('.99'), "intervalos de primos")
    C = (1-log2)*root(3*low/8, 2)[0]
    A = C/exponential(3*ah*J/2)[1]
    core = A*Q*root(Q, 2)[0]
    basic = A/root(R, 2)[1]
    results = [al*core, al*basic, (1-ah)*basic/4, core/R,
               (core-high*F('.04'))/R, (core-high*F('.09'))/R]
    targets = map(F, ('.09520', '.08171', '.03510', '.15683', '.0909', '.0085'))
    for result, target in zip(results, targets, strict=True):
        check(result > target, "separación", target)
    check(C > F('.30980826'), "C")
    values = []
    # Se evalúa directamente el máximo en z = raíz de x.
    for rate, a, b, q, k in [
        ('.857', '.124461', '.48', '.5', '.21439'),
        ('.822', '.10847', '.5', '.5', '.21467'),
        ('2.29', '.37075', '.19', '.5', '.16884'),
        ('2.29', '.37075', '.19', '.537282', '.25421'),
        ('.417', '0', log2, '.268641', '.07475'),
    ]:
        rate, a, b, q, k = map(F, (rate, a, b, q, k))
        z = 2*rate*b/(3*C)
        margin = rate*(q-a) - (rate*b*z**2 - C*z**3)
        check(margin > k, "plan", rate, k)
        values.append(margin)
    for k, t, p, bound in [('.16884', '2.29', '.037282', '.25421'),
                           ('.21467', '.822', '.0035738', '.21760')]:
        margin = F(k) + F(t)*F(p)
        check(margin > F(bound), "precio", bound)
        values.append(margin)
    check(F('.21467') - F('.2146') > F('.00006'), "primera pareja")
    return layers_bound(J, Q), [int(x*10**7) for x in results + values]


def main():
    check(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    jumps = jump(bool(sys.argv[1:]))
    if sys.argv[1:]:
        raise SystemExit("La mutación pasó inadvertida")
    print("CONTROL_OK saltos", jumps, "n23", optimum_23(), "ventanas", windows(),
          "niveles", levels(), "celda", cell(), "cotas", bounds())


if __name__ == "__main__":
    main()
