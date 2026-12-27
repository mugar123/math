"""B-223. Libros con clases comunes, listas fuera del centro y restos exactos."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt, prod
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def primes(a, b):
    return [q for q in range(a+1, b+1) if all(q % j for j in range(2, isqrt(q)+1))]


def row(n, q, y):
    return sum(1 << (x-1) for x in range(y % q or q, n+1, q))


def unions(n, qs):
    words = [0]
    for q in qs:
        words = [w | row(n, q, y) for w in words for y in range(q)]
    return words  # Con repeticiones cuando dos elecciones dan la misma unión.


def book_optima(holes, words):
    # Cada partición de las etiquetas en <= 2^b grupos admite una palabra por grupo.
    # Se recuperan testigos y se reevalúan en TODAS las etiquetas de cada grupo.
    count = len(holes)
    whole = (1 << count)-1
    scores = {}
    for w in words:
        scores[tuple((w & h).bit_count() for h in holes)] = w
    best = [(-1, ()) for _ in range(whole+1)]
    for s, w in scores.items():
        sums = [0]
        for x in s:
            sums += [z+x for z in sums]
        for mask, value in enumerate(sums):
            if value > best[mask][0]:
                best[mask] = (value, (w,))
    maxima = []
    for b in range((count-1).bit_length()+1):
        if b:
            old = best
            best = []
            for group in range(whole+1):
                sub, high, pair = group, -1, ()
                while True:
                    a, wa = old[sub]
                    c, wc = old[group ^ sub]
                    if a+c > high:
                        high, pair = a+c, wa+wc
                    if not sub:
                        break
                    sub = (sub-1) & group
                best.append((high, pair))
        value, book = best[whole]
        paid = [max((h & w).bit_count() for w in book) for h in holes]
        check(sum(paid) == value and len(book) <= 1 << b, "testigo", b, paid)
        left = [h & ~next(w for w in book if (h & w).bit_count() == z)
                for h, z in zip(holes, paid)]
        maxima.append((F(value, count), left))
    check(value == sum(map(max, zip(*scores))), "saturación del presupuesto")
    return maxima


def experiment(n, boundary, mutate):
    # n^(1/5) está en (1,2). P={2,3}, K=n/3 y H=n/boundary.
    # Son pruebas de desigualdades finitas, con H libre y productos qq'>n.
    low, long, short = [2, 3], primes(3, boundary), primes(boundary, n)
    check(all(q*q > n for q in long+short), "geometría", n)
    total = (1 << n)-1
    holes = [total ^ u for u in unions(n, low)]
    L, D = unions(n, long), len(long)
    W = unions(n, short)
    rho = sum((F(1, q) for q in long), F(0))
    nu = 1-prod((1-F(1, q) for q in long), start=F(1))
    mean = F(sum(h.bit_count() for h in holes), len(holes))
    check(mean == n*prod(1-F(1, p) for p in low), "huecos medios")
    check(F(sum(w.bit_count() for w in L), len(L)) == n*nu, "unión larga", n)
    max_rows = sum(max((row(n, q, a) & h).bit_count() for a in range(q))
                   for q in long for h in holes)
    opt = book_optima(holes, (u | w for w in W for u in L))
    base = book_optima(holes, W)
    conditional = {u: book_optima(holes, (w | u for w in W)) for u in set(L)}
    centers = []
    for a in range(1, n+1):
        union = sum(1 << (x-1) for x in range(1, n+1)
                    if any((x-a) % q == 0 for q in long))
        rest = union & ~(1 << (a-1))
        check(union in conditional and rest.bit_count() ==
              sum(row(n, q, a).bit_count()-1 for q in long), "centro", n, a)
        centers.append((union, rest))
    freq = []
    for y in range(1, n+1):
        z = sum((r >> (y-1)) & 1 for _, r in centers)
        check(z == sum((y-1)//q+(n-y)//q for q in long), "extremos", n, y)
        check(0 <= n*rho-z <= 2*D, "resto de centro", n, y)
        freq.append(z)
    results = []
    for b, (t0, left) in enumerate(base):
        t = opt[b][0]
        al = sum(conditional[u][b][0] for u in L)/len(L)
        center = max(conditional[u][b][0] for u, _ in centers)
        # Primera elección óptima corta, independiente de los dos sorteos auxiliares.
        def gain(w):
            return sum((w & h).bit_count() for h in left)
        before = t0+F(sum(map(gain, L)), len(L)*len(holes))
        avg = t0+F(sum(gain(r) for _, r in centers), n*len(holes))
        exact = sum(z for h in left for i, z in enumerate(freq) if (h >> i) & 1)
        check(avg == t0+F(exact, n*len(holes)), "centro por sitio", n, b)
        check(t0+rho*(mean-t0)-2*D <= avg <= center <= t, "(8)", n, b)
        check(t <= t0+F(max_rows, len(holes)), "proyección de (7)", n, b)
        check(before == t0+nu*(mean-t0), "estrategia independiente", n, b)
        check(before <= al <= min(t, t0+nu*mean), "(9)", n, b)
        if b == 0:
            check(t == mean*max((w | u).bit_count() for w in W for u in L)/n,
                  "palabra única", n)
            # Mutación: hacer pasar la optimización del libro corto fuera de la
            # esperanza sobre las clases largas. Con cero bits se calcula directamente.
            blind = max(F(sum((h & (w | u)).bit_count() for u in L for h in holes),
                          len(L)*len(holes)) for w in W)
            predicted = al if mutate else before
            check(blind == predicted, "orden de elección", n, boundary, blind, predicted)
        results.append((t0, before, al, center, t))
    return len(L)*len(W)*len(holes), results


def books(mutate):
    cases = pages = strict = reversed_order = 0
    sample = []
    for n, endpoint in ((11, 7), (12, 7), (9, 5), (13, 3), (14, 7),
                        (15, 7), (16, 7), (17, 11)):
        size, rows = experiment(n, endpoint, mutate)
        pages += size
        cases += len(rows)
        strict += int(rows[0][1] < rows[0][2])
        reversed_order += int(rows[0][2] > rows[0][3])
        if n in (11, 12):
            sample.append((n, [str(x) for x in rows[0]]))
    check(0 < reversed_order < strict and sample, "falta separación entre los libros")
    return cases, pages, strict, reversed_order, sample


def long_rows():
    # Un p inferior ve a sitios distintos en una fila de longitud a < p.
    # Si hay j sitios libres puede suprimir uno en exactamente j de sus p clases.
    tests = strict = 0
    for n, low, high, q in ((379, 17, 19, 23), (4096, 113, 137, 139),
                            (16384, 227, 251, 257), (65536, 479, 509, 521)):
        P = primes(low, high)
        check(P and q in primes(high, q) and q*q > n, "fila", n, q)
        for a in sorted({row(n, q, y).bit_count() for y in range(q)}):
            check(a < min(P), "residuos distintos", a, P)
            count = [0]*a+[1]
            factor = w = F(1)
            for p in P:
                count = [count[j]*(p-j)+(count[j+1]*(j+1) if j < a else 0)
                         for j in range(a+1)]
                w *= 1-F(1, p)
                tv = F(a, p)*(1-(1-F(1, p))**(a-1))
                factor *= 1+tv/(1-F(a, p))
            m = prod(P)
            check(sum(count) == m and sum(j*x for j, x in enumerate(count)) == m*a*w,
                  "ley y media", n, a)
            exact = independent = F(0)
            for j in range(a, -1, -1):
                exact += F(count[j], m)
                independent += comb(a, j)*w**j*(1-w)**(a-j)
                check(exact <= independent*factor and independent <= exact*factor,
                      "comparación relativa", n, a, j)
                tests += 1
                strict += int(exact > independent)
    check(0 < strict < tests, "colas indistinguibles")
    return tests, strict


def selected(n, a, revealed):
    # Se ensaya el umbral de libertad total. Las clases largas son las de a.
    block = [17, 19]
    occupied = row(n, 17, a) | row(n, 19, a)
    holes = [((1 << n)-1) ^ z for z in unions(n, revealed)]
    choices, data, omit = {}, {}, 0
    degree = [F(0) for _ in range(n)]
    diag = F(0)
    for q in primes(max(block), n):
        M = (n+q-1)//q
        rows = [row(n, q, y) for y in range(q)]
        eligible = [r for r in rows if r.bit_count() == M and not r & occupied]
        # Listas de tamaños distintos, formadas sin usar la parte revelada.
        eligible = eligible[::1+q % 3]
        if not eligible:
            continue
        choices[q] = eligible
        size = len(eligible)
        support = sum(eligible)  # Suma sin acarreo porque las filas son disjuntas.
        for i in range(n):
            degree[i] += F((support >> i) & 1, size)
        diag += F(M, size)
        p = prod((1-F(M, r) for r in revealed), start=F(1))
        mu = size*p
        states = []
        for h in holes:
            wins = [r for r in eligible if r & h == r]
            active = 2*len(wins) >= mu
            omit += int(not active)
            states.append((len(wins), sum(wins), active))
        check(mu > 0 and sum(x for x, _, _ in states) == mu*len(holes), "media", n, q)
        var = sum((x-mu)**2 for x, _, _ in states)/len(holes)
        check(sum(not ok for _, _, ok in states)*mu**2 <= 4*var*len(holes),
              "omisión", n, q)
        data[q] = states, mu, p
    square = sum(z*z for z in degree)
    uniform = actual = estimate = C = F(0)
    count = 0
    for q, r in combinations(choices, 2):
        X, mx, px = data[q]
        Y, my, py = data[r]
        expected = F(0)
        for A in choices[q]:
            for B in choices[r]:
                overlap = (A & B).bit_count()
                check(overlap <= 1, "intersección", n, a, q, r)
                if overlap:
                    count += 1
                    uniform += F(1, len(choices[q])*len(choices[r]))
                    # Probabilidad conjunta real, por las clases prohibidas en cada p.
                    sites = [i+1 for i in range(n) if ((A | B) >> i) & 1]
                    joint = prod((1-F(len({x % p for x in sites}), p)
                                  for p in revealed), start=F(1))
                    expected += joint
                    C = max(C, joint/(px*py))
        hits = 0
        paid = F(0)
        for (x, A, on), (y, B, ok) in zip(X, Y):
            j = (A & B).bit_count()
            hits += j
            if on and ok:
                paid += F(j, x*y)
        check(expected*len(holes) == hits, "probabilidad conjunta", q, r)
        charge = 4*expected/(mx*my)
        check(paid <= len(holes)*charge, "denominadores", n, a, q, r)
        actual += paid/len(holes)
        estimate += charge
    check(square == diag+2*uniform, "diagonal de (12)", n, a)
    check(actual <= estimate <= 2*C*(square-diag), "coste de (12)", n, a)
    return count, omit, int(actual > 0), int(C > 1), len(choices)


def lists():
    cases = [selected(n, a, P) for n in (69, 71, 91) for a in (1, (n+1)//2, n)
             for P in ((), (11,), (11, 13))]
    totals = [sum(col) for col in zip(*cases)]
    check(min(totals) > 0, "faltan cruces u omisiones", totals)
    return len(cases), totals


def logarithm(v):
    # Intervalo para -log(1-v) a partir de log((1+z)/(1-z)).
    check(0 <= v <= F(1, 2), "serie", v)
    z = v/(2-v)
    lo = 2*sum(z**k/k for k in range(1, 41, 2))
    return lo, lo+2*z**41/(41*(1-z*z))


def rates():
    tests = equal = 0
    for j in (2, 4, 8, 24, 80):
        h = F(1, 2**j)
        for x in (h, h+h*h, 2*h, F(1, 2**(j//2)), F(1, 2)):
            nu = (x-h)/(1-h)
            a, b = logarithm(x)
            c, d = logarithm(h)
            low, high = logarithm(nu)
            check(max(a-d, low) <= min(b-c, high), "masa larga", h, x)
            if x == h:
                check(low == high == nu == 0, "franja vacía", h)
                equal += 1
            else:
                check(nu**2/2 < low-nu <= high-nu < nu**2/(2*(1-nu)),
                      "pérdida al unir", h, x)
            check(h <= c <= d <= h+h*h/(2*(1-h)), "extremo de (10)", h)
            check(nu+h-x == h*nu, "término aleatorio", h, x)
            first = x+F(3, 2)*x*x
            check(first < a/(1-x) <= b/(1-x) < first+8*x**3, "(3)", h, x)
            check(x/(1-x)-x-x*x == x**3/(1-x), "resto aleatorio", x)
            tests += 1
    return tests, equal


def main():
    report = books("--self-test" in sys.argv)
    print("CONTROL_OK libros", report, "filas", long_rows(),
          "listas", lists(), "restos", rates())


if __name__ == "__main__":
    main()
