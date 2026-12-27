"""B-278. Identidades finitas de los productos, la criba y las fases."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt, prod
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % a for a in range(2, isqrt(p) + 1))


def subsets(values):
    for j in range(len(values) + 1):
        yield from combinations(values, j)


# Enteros de Gauss, sin aritmética de coma flotante.
def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def scale(x, a):
    return x[0]*a, x[1]*a


def conjugate(x):
    return x[0], -x[1]


def sum_gauss(seq):
    a = (0, 0)
    for x in seq:
        a = add(a, x)
    return a


def prime_factor(p):
    # Contrastar la órbita en frecuencias y las correlaciones en espacio.
    v = list(product(range(p), repeat=2))
    n = len(v)
    matrices = [(a, b, c, d) for a, b, c, d in product(range(p), repeat=4)
                if (a*d - b*c) % p]
    require(len(matrices) == (n-1)*(n-p), "grupo lineal", p)
    for x, y in v[1:]:
        seen = Counter(((a*x+b*y) % p, (c*x+d*y) % p) for a, b, c, d in matrices)
        require(seen == Counter({z: n-p for z in v[1:]}), "órbita", p, x, y)
    h = {z: ((2, 0) if i < (n+1)//2 else (0, 1)) for i, z in enumerate(v)}
    g = {z: scale(x, x[0]**2 + x[1]**2) for z, x in h.items()}
    corr = {}
    for a, b in v:
        corr[a, b] = sum_gauss(
            mul(h[(x-a) % p, (y-b) % p], conjugate(g[x, y])) for x, y in v)
    total, im = corr[0, 0]
    require(total > 0 and not im, "norma cuarta", p)
    c = mul(sum_gauss(h.values()), conjugate(sum_gauss(g.values())))
    require(sum_gauss(corr.values()) == c, "suma de correlaciones", p)
    z = add((n*total, 0), scale(c, -1))
    # Fórmula de (7) para r=4 y valores 1, i/2, ajustando el tamaño de las partes.
    upper, lower = (n+1)//2, n//2
    require(z == (upper*lower*17, -upper*lower*6), "coeficiente complejo", p, z)
    return total, c, z, sum_gauss(corr[d] for d in v[1:])


def tensor(broken):
    # Comparar la contracción de K ⊗ K* por retardos con la expansión
    # espectral condicionada a que cada par de un factor activo sea no nulo.
    tables = {p: prime_factor(p) for p in (2, 3, 5, 7)}
    cases = terms = gaps = 0
    for anchor, primes in [(1, (2, 3)), (4, (3, 5)), (5, (2, 3, 7)),
                           (6, (5, 7)), (7, (2, 3, 5))]:
        for kernel in [{1: 1}, {anchor: 1, 2*anchor: -1},
                       {-15: 2, 14: 3, -28: 4, 21: -1, 60: -2, 105: 3},
                       {j: (j*j + 3*j) % 7 - 3 for j in range(-13, 30) if j}]:
            def sample(q):
                return sum(a for h, a in kernel.items() if not h % q)
            direct = (0, 0)
            for x, ax in kernel.items():
                for y, ay in kernel.items():
                    if x % anchor or y % anchor:
                        continue
                    u = (ax*ay, 0)
                    for p in primes:
                        norm, _, _, off = tables[p]
                        shift = off if x % p or y % p else ((p*p-1)*norm, 0)
                        u = mul(u, scale(shift, p*p))
                    direct = add(direct, u)

            spectral = (0, 0)
            for active in subsets(primes):
                # Inclusión y exclusión sobre los pares nulos, con la suma
                # total de cada grupo obtenida por ortogonalidad aditiva.
                den = prod(p*p-1 for p in active)
                free = sample(anchor*prod(active))**2
                val = sum((-1)**(len(active)-len(g)) * prod(g)**2
                          * sample(anchor*prod(g))**2 for g in subsets(active))
                require(abs(Q(val, den)-free) <=
                        2*sum(map(abs, kernel.values()))**2
                        * sum(Q(1, p*p) for p in active), "error par nulo", active)
                gaps += int(val != free*den)
                if broken:
                    val = free*den  # Mutante. Omite la condición de par no nulo.
                u = (val, 0)
                for p in primes:
                    _, c, z, _ = tables[p]
                    u = mul(u, z if p in active else scale(c, p*p-1))
                spectral = add(spectral, u)
                terms += 1
            require(spectral == direct, "par nulo", anchor, primes, spectral, direct)
            cases += 1
    require(gaps > 0, "la exclusión de los pares nulos no fue puesta a prueba")
    return cases, terms, gaps


def weighted_sums():
    cases = copies = repeated = 0
    for n, primes in [(300, (2, 3, 5)), (999, (3, 5, 7, 11)),
                      (1250, (5, 7, 11, 13))]:
        shifts = {-n: 1, 7: -3, 45: 2, -140: 5, 210: 1, 315: -2, 1925: 1}

        def b(q):
            return sum(c for a, c in shifts.items() if a % q == 0)
        for j in range(len(primes)+1):
            # Se multiplica (4) por H**j log n. Se mide también la cola q>n.
            small = large = Q(0)
            by_modulus = Counter()
            for group in permutations(primes, j):
                d = prod(group)
                for r in range(1, n+1):
                    q = r*d
                    if q > n:
                        if q <= max(map(abs, shifts)):
                            large += Q(b(q)**2, q)
                    else:
                        small += Q(b(q)**2, q)
                        by_modulus[q] += 1
                        repeated += int(gcd(r, d) > 1)
            other = Q(0)
            for q in range(1, n+1):
                count = sum(q % p == 0 for p in primes)
                lists = prod(range(count-j+1, count+1)) if count >= j else 0
                require(lists == by_modulus[q], "listas ordenadas", q, j)
                other += Q(lists*b(q)**2, q)
                copies += lists
            require(small == other and small+large >= other, "peso por módulo", n, j)
            cases += 1
    require(repeated > 0, "coincidencias con el factor común")
    return cases, copies, repeated


def dilations():
    cases = collapsed = most = 0
    for q in range(3, 81):
        divisors = sum(q % d == 0 for d in range(1, q+1))
        roots = Counter(pow(t*t, -1, q) for t in range(q) if gcd(t, q) == 1)
        most = max(most, max(roots.values()))
        require(max(roots.values()) <= 2*divisors, "raíces de uno", q)
        for cutoff, length in product((3, 5, 9), (3, 7, 12, 31)):
            column = {}
            rows = Counter()
            for a in range(1, q):
                order = q//gcd(q, a)
                if order < cutoff:
                    continue
                count = Counter((a*t) % q for t in range(1, length+1))
                require(max(count.values()) <= (length+order-1)//order,
                        "orden aditivo", q, a, length)
                require(sum(count.values()) == length, "suma de columna", q, a)
                column[a] = count
                rows.update(count)
            if not column:
                continue
            row = max(rows.values())
            require(row <= sum(gcd(q, t) for t in range(1, length+1))
                    <= divisors*length, "suma de fila", q, length)
            largest = max(max(c.values()) for c in column.values())
            collapsed += int(rows[0] > 0)
            for k in (0, 1, 2):
                v = {a: ((a*a+k*a+2*k) % 9)-4 for a in column}
                out = [0]*q
                for a, c in column.items():
                    for h, weight in c.items():
                        out[h] += weight*v[a]**3
                # (15), r=4, matriz sin dividir por length, potencias enteras.
                lhs = sum(y*y for y in out)**2
                rhs = largest*row*length**2*sum(x**4 for x in v.values())**3
                require(lhs <= rhs, "dilataciones", q, cutoff, length, lhs, rhs)
                cases += 1
    require(collapsed > 0, "ausencia de dilataciones no invertibles")
    return cases, collapsed, most


def sieve():
    # (19) en tres bloques, incluidos minorantes negativos.
    truncations = lower_wrong = 0
    for d in (1, 2):
        for hits in product(range(13), repeat=3):
            high, low = [], []
            for i, t in enumerate(hits):
                h = 2*(d+i)
                a = sum((-1)**j*comb(t, j) for j in range(h+1))
                high.append(a)
                low.append(a-comb(t, h+1))
            actual = int(sum(hits) == 0)
            upper = prod(high)
            lower = upper - sum((high[i]-low[i])*prod(high[:i]+high[i+1:])
                                for i in range(len(hits)))
            require(lower <= actual <= upper, "Bonferroni", hits, lower, actual, upper)
            lower_wrong += int(prod(low) > actual)
            truncations += 1
    require(lower_wrong, "minorantes negativos sin tensión")

    pairs = repeated = conditional = 0
    # Formas L_(i,j)=b+i*x+j*y. Condicionar la primera no conserva
    # independencia de tres, pero sí la de cada pareja restante.
    for p in (2, 3, 5, 7):
        for base in [None, *range(p)]:
            if base is None:
                rows = [(b, b+x, b+y, b+x+y) for b, x, y in product(range(p), repeat=3)]
            else:
                rows = [(base+x, base+y, base+x+y) for x, y in product(range(p), repeat=2)]
                conditional += 1
            total = len(rows)
            m = len(rows[0])
            event = sum(any(x % p == 0 for x in row) for row in rows)
            require(m*p-comb(m, 2) <= Q(p*p*event, total) <= m*p,
                    "inclusión y exclusión local", p, base)
            for i, j in combinations(range(m), 2):
                counts = Counter((row[i] % p, row[j] % p) for row in rows)
                require(len(counts) == p*p and min(counts.values())*p*p == total,
                        "independencia de dos", p, base, i, j)
                pairs += 1
            all_zero = sum(all(x % p == 0 for x in row) for row in rows)
            require(p*p*all_zero <= total, "primo repetido", p, base)
            repeated += int(p**m*all_zero > total)
    require(repeated, "independencia falsa de tres sin tensión")
    return truncations, lower_wrong, pairs, conditional, repeated


def signed_cube():
    q, ell, w = 1521031, 1009, 6
    steps = (2, 9, 38)
    cube = list(product(range(2), repeat=3))
    sign = {a: (-1)**(a[0]*a[1]+a[1]*a[2]) for a in cube}
    offset = {a: w*sum(x*y for x, y in zip(steps, a)) for a in cube}
    labels = {a: q + ell*offset[a] for a in cube}
    require(prime(ell) and gcd(ell, w*q) == 1, "unidad del cubo")
    require(all(prime(p) == (sign[a] == 1) for a, p in labels.items()),
            "esquinas positivas", labels)
    aux = (5, 13, 23, 29)
    negatives = {p: tuple(a for a in aux if p % a == 0)
                 for x, p in labels.items() if sign[x] < 0}
    require(negatives == {1805569: (23, 29), 1587625: (5, 13)},
            "productos de dos factores", negatives)
    for d in product(range(-3, 4), repeat=3):
        if any(d):
            require(sum(x*y for x, y in zip(d, steps)) % ell != 0, "relación", d)
    inv = pow(q, -1, ell*ell)
    cases = reduced = 0
    for t in range(1, 31):
        frequencies = set()
        for a, p in labels.items():
            n = t*pow(ell*ell, -1, p) % p
            r = (-t*inv + ell*t*inv*inv*offset[a]) % (ell*ell)
            require(r == (-t*pow(p, -1, ell*ell)) % (ell*ell),
                    "afinidad", t, a, r)
            require((Q(n, p)-Q(r, ell*ell)-Q(t, p*ell*ell)).denominator == 1,
                    "fase", p, t)
            require(gcd(n, p) == gcd(t, p), "reducción", n, p, t)
            reduced += int(gcd(t, p) > 1)
            frequencies.add(r)
            cases += 1
        require(len(frequencies) == len(labels), "frecuencias repetidas", t)
    require(reduced > 0, "sin numeradores no coprimos")
    return len(negatives), cases, reduced



def mobius_model():
    # Valores prescritos de medias. La tabla de cada fracción se reduce
    # antes de consultar el mismo valor en cualquier grupo cíclico.
    cutoff = 19
    means = [min(5, q, max(0, cutoff-q)) for q in range(251)]
    reduced = {}
    changed = leakage = 0
    for q in range(1, len(means)):
        primes = tuple(p for p in range(2, q+1) if q % p == 0 and prime(p))
        phi = sum(gcd(a, q) == 1 for a in range(q))
        num = sum((-1)**len(s) * (q//prod(s)) * means[q//prod(s)]
                  for s in subsets(primes))
        reduced[q] = Q(num, phi)
        orders = [q//gcd(q, a) for a in range(q)]
        observed = sum(reduced[t] for t in orders)
        require(observed == q*means[q], "media de Möbius", q, observed)
        changed += int(reduced[q] != means[q])
        leakage += int(q >= cutoff and sum(means[t] for t in orders) > 0)
    require(leakage > 0, "la tabla sin invertir no detecta fuga")
    return len(reduced), changed, leakage


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    a = tensor(bool(sys.argv[1:]))
    print("CONTROL_OK tensor", *a, "pesos", *weighted_sums(),
          "dilataciones", *dilations(), "criba", *sieve(), "cubo", *signed_cube(),
          "Möbius", *mobius_model())


if __name__ == "__main__":
    main()
