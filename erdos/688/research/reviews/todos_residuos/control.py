"""B-201. Comprobaciones finitas independientes, con aritmética racional."""
from collections import Counter
from fractions import Fraction as R
from itertools import combinations
from math import factorial, isqrt, prod
import sys


def require(condition, *details):
    if not condition:
        print("VIOLATION:", *details)
        raise SystemExit(10)


def log_interval(num, den):
    # log(num/den) = -log(1-y), serie positiva y mayoración geométrica.
    y = 1 - R(den, num)
    require(0 < y < 1, "argumento del logaritmo")
    m = 40
    lower = sum(y**i / i for i in range(1, m + 1))
    return lower, lower + y**(m+1) / ((m+1)*(1-y))


def root_interval(x):
    unit = 10**22
    a = isqrt(x.numerator * unit**2 // x.denominator)
    lower, upper = R(a, unit), R(a + 1, unit)
    require(0 <= lower and lower**2 <= x < upper**2, "raíz", x)
    return lower, upper


def constants():
    s, S = log_interval(390, 368)
    b, B = log_interval(499, 390)
    lo2, _ = log_interval(2, 1)
    require(3*(1-lo2) < R("0.92056") and S + 3*B < R("0.79745"), "tercera")
    require(sum(R(1, factorial(i)) for i in range(8)) * R(368, 1000) > 1, "corte")
    c, C = s + 4*b, S + 4*B
    require(b > 2*S and 4*B < 1 < c and C < R("1.044") and 2*S*C < 1,
            "condiciones de las bandas")
    h = root_interval(1+(c-1)**2)[0]
    H = root_interval(1+(C-1)**2)[1]
    require(h/S - 1 > 16 and H/s - 1 < 17, "parámetro adicional")
    bounds = []
    for j, r2, other, tail in [(0, "0.00032226261660", "0.00062328634241", "0.00858513"),
                               (1, "0.00043134622175", "0.00083104845655", "0.01228370")]:
        k = 4 - j
        l = root_interval((1-S-j*B)/(k*B))[0]
        L = root_interval((1-s-j*b)/(k*b))[1]
        require(0 < l < L < 1, "pesos", j)
        lo, hi = s*b*(1-L), S*B*(1-l)
        require(R(r2) < lo < hi < R(r2)+R(1, 10**14), "R2", j)
        # Nuevo argumento de integralidad, separado de (R2).
        require(R(other) < s*(c-H)/k < S*(C-h)/k < R(other)+R(1, 10**14),
                "cuarta con grados enteros", j)
        t = R(tail)
        a = c - k*t
        require(a > 1 and a-k*(B-t)/100 > root_interval(1+(C-k*t-1)**2)[1],
                "masa con menos de cuatro opciones", j)
        bounds.append((r2, other, tail))
    return bounds


def bands(n, a=390):
    m0, m1, m2 = n**368, n**a, n**499
    lower, upper = [], []
    for p in range(2, isqrt(n)+1):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        x = p**1000
        if m0 < x <= m2:
            (lower if x <= m1 else upper).append(p)
    return lower, upper


def prepare(n, A, T, residues):
    require(len(A) == len(residues), "clases inferiores")
    low = {p: range(z or p, n+1, p) for p, z in zip(A, residues)}
    da = Counter(x for row in low.values() for x in row)
    table = {}
    for p in A+T:
        counts = Counter(x % p for x in da)
        table[p] = [R(p * counts[z], n) for z in range(p)]
    return low, da, table


def mass(primes):
    return sum((R(1, p) for p in primes), R(0))


def projection(n, A, T, low, da, table, omit_boundary=False):
    mu = R(len(da), n)
    H = max(A+T)**2
    energy = {}
    for p, values in table.items():
        require(sum(values) == p*mu, "media exacta de la partición", p)
        energy[p] = sum((x-mu)**2 for x in values)/p
    debit = sum((R(p*len(low[p]), n)-mu)**2/(p-1) for p in A)
    require(debit <= sum(energy[p] for p in A), "descuento en A")
    surplus = sum(energy[q] for q in T) + debit - mu*(1-mu)
    error = 0 if omit_boundary else 2*H*mu/n
    require(surplus <= error, "borde de R1", n, "exceso", surplus, "margen", error)
    return surplus


def boundary_example(mutate):
    n = 539
    A, T = bands(n)
    require(A == [11] and T == [13, 17, 19, 23], "bandas del borde", A, T)
    low, da, table = prepare(n, A, T, [1])
    excess = projection(n, A, T, low, da, table, mutate)
    require(excess == R(208, n*n), "exceso estricto", excess)
    # Sumar primero sobre las frecuencias mediante el núcleo de los residuos.
    total = sum(1+sum(p*int((x-y) % p == 0)-1 for p in A+T) for x in da for y in da)
    require(R(total, n*n) == R(len(da), n) + excess, "núcleo de Parseval")
    H = max(T)**2
    count = {x: max(0, min(H-1, n+H-1-x) - max(0, 1-x) + 1)
             for x in range(1-H, n+H+1)}
    require(sum(count.values()) == H*(n+H-1) and min(count.values()) == 0 and
            all(count[x] == H for x in range(1, n+1)), "mayorante")
    angles = [R(0)] + [R(i, p) for p in A+T for i in range(1, p)]
    for x in angles:
        forward = sorted((y-x) % 1 for y in angles if y != x)
        distances = [min(d, 1-d) for d in forward]
        require(sum(1/(4*H*d*d) for d in distances) <= H, "suma por fila", x)
        require(all(H*d >= j and H*(1-d) >= len(angles)-j
                    for j, d in enumerate(forward, 1)), "separación circular", x)
    return len(angles), excess


def weighted(n, A, T, low, da, table):
    # Versión finita de la tangente, incluyendo las dos correcciones de media.
    s, b = mass(A), mass(T)
    mu = R(len(da), n)
    w = R(sum(da.values())-len(da), n)
    V = s*s-w-w*w
    D = mu*(1-mu) + R(2*max(T)**2, n)*mu + s*(s-w)**2
    D -= sum((R(p*len(low[p]), n)-mu)**2/(p-1) for p in A)
    order = [sorted(table[q]) for q in T]
    costs = [sum(row[i]/q for row, q in zip(order, T)) for i in range(4)]
    require(1 < s+4*b and 2*s*(s+4*b) < 1, "condiciones de R2", n)
    for j in (0, 1):
        k = 4-j
        lam = root_interval((1-s-j*b)/(k*b))[0]
        t, ell = s+j*b+k*b*lam**2, s+j*b+k*b*lam
        cost = sum(costs[:j]) + lam*sum(costs[j:])
        shift = (s-w-mu)*(ell-s)
        require(0 < lam < 1 and t <= 1 and ell-t == k*lam*b*(1-lam), "peso finito")
        require(((s-w)*ell-cost-shift)**2 <= t*D, "Cauchy con borde", n, j)
        loss = (D-V)/(2*s)+shift
        require(cost >= s*(ell-1)+w*(1/(2*s)-ell)+w*w/(2*s)-loss,
                "tangente con signo", n, j)
        require(costs[3] >= s*b*(1-lam)-(j*costs[0]+loss+s*(1-t))/(k*lam),
                "R2 con redondeo inferior de lambda", n, j)
    return len(costs)


def factorial_moment(d, n):
    return R(sum(t*(t-1) for t in d.values()), n)


def list_check(n, A, T, da, signal, table, chosen, theta):
    s = mass(A)
    counts = Counter(q for q, z in chosen)
    beta = sum((R(k, q) for q, k in counts.items()), R(0))
    r = beta/s
    size = len(chosen)
    require(len(set(chosen)) == size <= max(T)*beta, "número de clases", size)
    db = Counter(x for q, z in chosen for x in range(z or q, n+1, q))
    d = sum(R(k, q)**2 for q, k in counts.items())
    dA = sum(R(1, p*p) for p in A)
    w = R(sum(da.values())-len(da), n)
    wb = R(sum(db.values())-len(db), n)
    h = R(sum(x in da for x in db), n)
    m = R(sum(t for x, t in db.items() if x in da), n)
    require(m == sum(table[q][z]/q for q, z in chosen) and m <= theta*s*beta,
            "perfil de coste")
    ca = factorial_moment(da, n)
    cb = factorial_moment(db, n)
    cross = R(sum(da[x]*t for x, t in db.items()), n)
    require(abs(cb-beta*beta+d)*n <= size**2-sum(k*k for k in counts.values()),
            "parejas distintas en B")
    require(abs(cross-s*beta)*n <= size*len(A), "cruces")
    f = {x: max(da[x]+db[x]-1, 0)-max(da[x]-1, 0) for x in da.keys() | db.keys()}

    def residual(a):
        return R(sum((a.denominator*t-a.numerator*max(da[x]-1, 0))**2
                     for x, t in f.items()), n*a.denominator**2)

    Y = residual(r)
    rest = cb+r*r*ca-2*r*cross
    require(Y+wb+r*r*w+h == 2*(1+r)*m+rest, "identidad con listas")
    require(abs(rest+d+r*r*dA)*n <= (size+r*len(A))**2, "diagonal y error mixto")
    L = 2*(1+r)*theta*s*beta + (max(T)+max(A))**2*beta**2/n
    require(Y+wb+r*r*w+h+d+r*r*dA <= L, "escala cuadrática de la masa")
    # Señales de Legendre con signos. No se supone cancelación asintótica aquí.
    Q = R(sum(signal[x]**2 for x in da if da[x] >= 2), n)
    score = sum((R(t*signal[x]**2, da[x]*n) for x, t in db.items() if da[x]), R(0))
    if r:
        off_bound = max(0, Q-2*w)
        require(max(0, score-m-r*Q)**2 <= Y*Q, "segunda desigualdad de (8)")
        require(score <= m+3*L/r+3*r*off_bound/2, "energía tras dividir por la masa")
    else:
        require(score == Y == h == d == wb == 0, "lista vacía")
    # Propuesta separada. Se ensayan también valores no enteros del parámetro.
    delta = s+beta-1
    alpha = root_interval(1+delta**2)[0]/s-1
    for a in (R(0), R(3), r, alpha):
        Z = residual(a)
        R0 = cb+a*a*ca-2*a*cross
        require(Z+wb+a*a*w+h == 2*(1+a)*m+R0, "identidad con parámetro libre")
        require(Z >= R(sum(f.values()), n)-(a+R(1, 4))*w, "integralidad")
        means = R(sum(da.values())+sum(db.values()), n)
        require(2*(1+a)*m >= 2*(means-1)+(a*a-a-R(9, 4))*w-R0,
                "desigualdad adicional con resto exacto")
        require(abs(R0-(beta-a*s)**2+d+a*a*dA)*n <= (size+a*len(A))**2,
                "presupuesto de restos")
    return r


def profiles():
    ratios = []
    singleton = None
    tests = 0
    for n, a in [(10392, 390), (64800, 399), (81922, 390)]:
        A, T = bands(n, a)
        if n == 64800:
            residues = [50, 39, 17, 3, 22, 55, 33]
            require(A == [59, 61, 67, 71, 73, 79, 83] and max(T) == 251,
                    "bandas del caso escaso")
        else:
            residues = [(p//2 + i*i) % p for i, p in enumerate(A)]
        low, da, table = prepare(n, A, T, residues)
        projection(n, A, T, low, da, table)
        if mass(A)+4*mass(T) > 1:
            tests += weighted(n, A, T, low, da, table)
        signal = Counter()
        for i, p in enumerate(A):
            squares = {j*j % p for j in range(1, p)}
            for j, x in enumerate(low[p]):
                signal[x] += (-1)**i * (0 if j % p == 0 else (1 if j % p in squares else -1))
        s = mass(A)
        for theta in (R(1, 3), R(1, 2)):
            chosen = [(q, z) for q in T for z, x in enumerate(table[q]) if x <= theta*s]
            ratio = list_check(n, A, T, da, signal, table, chosen, theta)
            if n == 64800:
                if theta == R(1, 2):
                    require(chosen == [(251, 0)] and table[251][0] == R(13*251, n),
                            "única opción", chosen)
                    require(ratio < R(1, 25), "masa pequeña")
                    singleton = ratio
                else:
                    require(not chosen, "umbral sin opciones")
            ratios.append(ratio)
        # Ensayo algebraico adicional sin imponer que las cuatro sean baratas.
        four = [(q, z) for q in T for z in sorted(range(q), key=table[q].__getitem__)[:4]]
        cutoff = max(table[q][z] for q, z in four)/s
        ratios.append(list_check(n, A, T, da, signal, table, four, cutoff))
    require(min(ratios) == 0 and max(ratios) > 30, "razones extremas")
    return tests, len(ratios), singleton


def abstract(k, j):
    # Espacio de probabilidad. Enumeramos las etiquetas y todas las parejas.
    n = 81922
    A, T = bands(n)
    s, b = mass(A), mass(T)
    C = s+k*b
    eps = R(1, 3)
    require(0 < eps < 1 and (C < 1) == (k == 3), "régimen abstracto")
    require(min(eps*min(A)**3, (min(A)-k)**3) > n, "masas de ternas")
    if k == 3:
        lam = R(1)
    else:
        lam = (root_interval(1+(C-1)**2)[0] - s - j*b)/((k-j)*b)
        require(R(9, 10) < lam < 1, "tasas del modelo")
    labels = [(p, 0) for p in A] + [(q, i) for q in T for i in range(1, k+1)]
    weight = {e: R(1, e[0]) for e in labels}
    rate = {e: (1 if e[1] <= j else lam)*weight[e]/eps for e in labels}
    require(all(sum(rate[e] for e in labels if e[0] == p) <= 1 for p in A+T),
            "probabilidades por primo")
    special = eps*eps
    singles = {e: weight[e]-special*rate[e] for e in labels}
    pair_total = R(0)
    low_joint = Counter()
    pairs = 0
    for e, f in combinations(labels, 2):
        if e[0] == f[0]:
            continue
        joint = weight[e]*weight[f]
        pair = joint - special*rate[e]*rate[f]
        require(pair >= 0, "peso de pareja")
        pair_total += pair
        singles[e] -= pair
        singles[f] -= pair
        if e[1] == 0 and f[1] > 0:
            low_joint[f] += pair
        pairs += 1
    empty = 1 - special - pair_total - sum(singles.values())
    require(min(singles.values()) > 0 and empty > 0, "masas de sencillos y vacío")
    # Segunda cuenta independiente del total mediante el cuadrado de las sumas.
    t = s + j*b + (k-j)*b*lam
    diag = sum((k*k-(j+(k-j)*lam)**2)/(q*q) for q in T)
    require(2*pair_total == C*C - t*t - diag, "parejas ordenadas")
    require(empty == 1-special-C+eps*t+pair_total, "total de masa")
    hit = 1-prod(1-rate[p, 0] for p in A)
    require(eps*hit < s and eps < lam, "orden en el modelo finito")
    mu = s*(1-eps)+special*hit
    energy = sum((1-mu)**2/(p-1) for p in A)
    rank = [R(0)]*k
    for q in T:
        scores = []
        for i in range(1, k+1):
            value = q*(low_joint[q, i]+special*rate[q, i]*hit)
            level = 1 if i <= j else lam
            require(value == s*(1-level)+eps*level*hit, "coste sobre la unión")
            scores.append(value)
            rank[i-1] += value/q
        inactive = (q*mu-sum(scores))/(q-k)
        require(scores == sorted(scores) and scores[-1] < inactive <= 1, "orden del menú")
        energy += (sum((x-mu)**2 for x in scores) + (q-k)*(inactive-mu)**2)/q
    require(energy <= mu*(1-mu), "R1 exacta del modelo")
    require(rank[-1] == b*(s*(1-lam)+eps*lam*hit), "coste agregado")
    if k == 3:
        require(rank[0] == rank[-1] < eps*b and pair_total == 0, "tercera clase")
    else:
        require(sum(rank) == s*(C-t)+eps*(t-s)*hit, "margen del modelo con cuatro")
    return pairs


def scarce_model():
    A, T = bands(81922)
    s = mass(A)
    q = max(T)
    beta = R(1, q)
    # Dentro de la única etiqueta especial se toman prefijos de A.
    prefix = [R(1, p) for p in A]+[R(0)]
    layers = [beta*(x-y) for x, y in zip(prefix, prefix[1:])]
    require(min(layers) > 0 and sum(layers) < beta, "capas anidadas")
    single = [(1-beta)/p for p in A]
    double = R(0)
    for i, p in enumerate(A):
        require(sum(layers[i:]) == beta/p, "pareja con la etiqueta alta")
        for j in range(i+1, len(A)):
            both = R(1, p*A[j])-sum(layers[j:])
            require(both > 0, "pareja fuera del evento")
            double += both
            single[i] -= both
            single[j] -= both
    require(min(single) > 0 and beta+double+sum(single) <= 1, "distribución")
    mu = sum(layers)+double+sum(single)
    loss = double+sum(i*t for i, t in enumerate(layers))
    require(mu+loss == s and loss >= (1-max(A)*beta)*sum(R(1, p*h)
            for p, h in combinations(A, 2)), "pérdida de la familia inferior")
    value = sum(layers)/beta
    rest = (q*mu-value)/(q-1)
    require(value == R(1, min(A)) and value <= s/2 < mu < rest <= 1,
            "una sola opción en el umbral")
    energy = sum((1-mu)**2/(p-1) for p in A)+(value-mu)**2/(q-1)
    require(energy <= mu*(1-mu), "proyección de la lista escasa")
    return beta, value


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    frequencies, excess = boundary_example(bool(sys.argv[1:]))
    bounds = constants()
    costs, lists, small = profiles()
    pairs = [abstract(k, j) for k, j in [(3, 0), (4, 0), (4, 1)]]
    beta, value = scarce_model()
    print("CONTROL_OK", "frecuencias", frequencies, "exceso", excess, "cotas", bounds,
          "costes", costs, "listas", lists, "razón", small, "parejas", pairs, "escasa", beta, value)


if __name__ == "__main__":
    main()
