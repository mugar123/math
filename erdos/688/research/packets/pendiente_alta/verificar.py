"""B-291. Contrastes finitos exactos. No comprueban los límites asintóticos."""

import argparse
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def thresholds():
    # Milésimas. Para los tres últimos errores se usan medias milésimas.
    u, v, a, b = 368, 369, 633, 634
    r, l, d = 363, 360, 45
    k = 1000 - b
    errors = (
        2*b - 1000 + r - a, l - r,
        l + 2*(2*d - k),
        b + 2*d - k - r, b + 4*d - 3*k,
        b + 2*d - 2*k, 2*b + 4*d - 5*k + v,
        b + 2*d - 2*r,
        b + 3*v - 3*a, b + 4*v - 1000 - 2*a,
        b + 2*v - 4*k, b + 2*d - 2*(2*u-v),
        l - (2*u-v), b - 1000, b - u - r,
        2*(2*b - 1000 - a)+729, 2*(r + 1)-729,
        2*(1000-a-u)+1,
    )
    for i, exponent in enumerate(errors):
        check(exponent < 0, "margen", i, exponent)
    check(49+b//2 == k and 2*k-b == 98, "amplificación", b, k)
    gains = (4*(u + a - 1000), u + a - 1000)
    check(min(gains) > 0, "potencias", gains)
    return errors, gains


def projection():
    # En el ciclo de cuatro sitios se usan las tres primeras ondas.
    # El producto de Gram no normalizado es 4I - vv*, v_x = i^(-x).
    # Las parejas racionales representan los complejos, sin redondeo.
    def add(a, b):
        return a[0]+b[0], a[1]+b[1]

    def mul(a, b):
        return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

    def scale(a, k):
        return a[0]*k, a[1]*k

    def inner(a, b):
        w = (0, 0)
        for (u, v), t in zip(a, b):
            w = add(w, mul((u, -v), t))
        return w

    root = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    vectors = [[root[(k*x) % 4] for k in range(3)] for x in range(4)]
    cases = 0
    for bitmask in range(16):
        basis = []
        residual = []
        for x in range(4):
            if bitmask >> x & 1:
                z = vectors[x]
                for b in basis:
                    c = scale(inner(b, z), F(-1, inner(b, b)[0]))
                    z = [add(u, mul(v, c)) for u, v in zip(z, b)]
                if inner(z, z)[0]:
                    basis.append(z)
        for x, v in enumerate(vectors):
            loss = 0
            for b in basis:
                a, c = inner(b, v)
                loss += F(a*a+c*c, 3*inner(b, b)[0])
            r = 1-loss
            check(0 <= r <= 1, "intervalo", bitmask, x, r)
            if bitmask >> x & 1:
                check(r == 0, "cero impuesto", bitmask, x, r)
            residual.append(r)
        check(sum(residual) == F(4*(3-len(basis)), 3), "traza", bitmask)
        cases += 1
    # El multiplicador plano se obtiene también como diferencia de triángulos.
    zeros = 0
    for n in (169, 205, 401):
        for h in range(1, n//4):
            for l in range(n):
                y = min(l, n-l)
                w = 2*max(0, 2*h-y) - 2*max(0, h-y)
                check(w == min(2*h, max(0, 4*h-2*y)), "trapecio", l, h)
                zeros += w == 2*h
    return cases, zeros


def blocks():
    # Constantes de la ventana en el argumento analítico, usando 9 < pi² < 10.
    central = F(15, 64)*(1-F(10, 384))**8
    tail = F(256, 5*3**8)
    check(central-tail > F(1, 8), "masa de la ventana", central-tail)
    for n in range(3, 80):
        m = (n+1)//2
        for x in range(-n, 2*n+1):
            t = n*n-4*(x-m)**2
            check(0 <= t <= n*n if 1 <= x <= n else t <= 0,
                  "signo exterior", n, x, t)
    # Partición maximal en bloques diádicos para todas las máscaras de 10 bits.
    count = 0
    for bitmask in range(1 << 10):
        parts = (bitmask & ~(bitmask << 1)).bit_count()
        covered = 0
        for j in reversed(range(5)):
            width = 1 << j
            used = 0
            for i in range(0, 16, width):
                block = ((1 << width)-1) << i
                if block & bitmask == block and not (block & covered):
                    covered |= block
                    used += 1
            check(used <= 2*parts, "coste de intervalos", bitmask, j, used)
        check(covered == bitmask, "partición", bitmask, covered)
        count += 1
    return count, str(central-tail)


def actual_rows():
    n = 1300
    small = [p for p in range(41, 280) if prime(p)]
    large = [q for q in range(293, 332) if prime(q)]
    anchors = [71, 107, 143]
    check(min(small)*min(large) > 2*n, "borde CRT")
    double = visits = tests = peaks = 0
    for centers in ([-n], [71], anchors):
        a = {p: centers[i % len(centers)] for i, p in enumerate(small)}
        degree = [0] + [sum((x-a[p]) % p == 0 for p in small)
                        for x in range(1, n+1)]
        for q in large:
            for z in range(q):
                row = range(z or q, n+1, q)
                hits = []
                for p in small:
                    j = (a[p]-z) * pow(q, -1, p) % p
                    x = z+q*j
                    if 1 <= x <= n:
                        hits.append(x)
                    check([t for t in row if (t-a[p]) % p == 0] ==
                          ([x] if 1 <= x <= n else []), "índice", p, q, z)
                u = sum(degree[x] > 0 for x in row)
                check(u == len(set(hits)) and len(hits) == sum(degree[x] for x in row),
                      "visitas", q, z)
                double += len(hits)-u
                visits += u
                tests += 1
                if centers == [-n] and z == -n % q:
                    check(not hits, "centro exterior", q)
                if centers == [71] and z == 71:
                    check(u == 1 and len(hits) == len(small), "centro interior", q)
                if centers == anchors and z in anchors:
                    check(degree[z]*q > n and len(hits) >= degree[z], "picos", q, z)
                    peaks += 1
    return tests, visits, double, peaks


def frequencies(mutate):
    # La DFT se evalúa en un cuerpo auxiliar con raíces de orden q*producto(P).
    # Aquí sólo se comprueban identidades algebraicas, nunca positividad.
    P = (5, 7, 11, 13, 17)
    q = 19
    order = q*prod(P)
    M, g = 3233231, 25
    check(prime(M) and pow(g, order, M) == 1, "cuerpo", M)
    for p in (*P, q):
        check(pow(g, order//p, M) != 1, "orden", p)
    b = {p: (p//2+2) % p for p in P}
    rho = [pow(g, (order//q)*j, M) for j in range(q)]
    Qinv = pow(q, -1, M)
    field = range(q)

    def spectrum(f):
        return [Qinv*sum(f[z]*rho[-l*z % q] for z in field) % M for l in field]

    def synth(c):
        return [sum(c[l]*rho[l*z % q] for l in field) % M for z in field]

    harmonics = range(-7, 8)
    coeff = {}
    mapping = {}
    checks = skipped = reciprocal = 0
    for p in P:
        tau = [pow(g, (order//(p*q))*j, M) for j in range(p*q)]
        amplitude = {h: (h*h + 3*p + 1) for h in harmonics}
        w = [sum(amplitude[h]*tau[h*x % (p*q)] for h in harmonics) % M
             for x in range(p*q)]
        invp = pow(p, -1, M)
        # Recuento literal en el período conjunto.
        vals = [invp*sum(w[x]*(int(x % p == b[p])-invp)
                           for x in range(z, p*q, q)) % M for z in field]
        coeff[p] = spectrum(vals)
        check(synth(coeff[p]) == vals, "DFT", p)
        for l in field:
            h = (l*p+q//2) % q - q//2
            expect = 0
            if h in harmonics and h % p:
                mapping[p, l] = h
                k = (l*p-h)//q
                check(0 < k < p, "elección de k", p, l, h)
                # Mutación. Se borra la fase baja, dejando intactos la ventana y z.
                phase = 1 if mutate else tau[-q*k*b[p] % (p*q)]
                expect = invp*amplitude[h]*phase % M
                for z in field:
                    lhs = tau[-q*k*b[p] % (p*q)]*rho[l*z % q] % M
                    rhs = tau[h*b[p] % (p*q)]*rho[h*(z-b[p])*pow(p, -1, q) % q] % M
                    check(lhs == rhs, "reciprocidad", p, q, h, z)
                    reciprocal += 1
            elif h in harmonics:
                skipped += 1
            check(coeff[p][l] == expect, "fase del centro", p, q, l, coeff[p][l], expect)
            checks += 1

    # Versión por reparto de sitios en I, con corte común de frecuencias.
    exact = 0
    for n in (19, 53, 89):
        owned = {p: [] for p in P}
        for x in range(1, n+1):
            owner = next((p for p in P if x % p == b[p]), None)
            if owner is not None:
                owned[owner].append(x)
        for p in P:
            tau = pow(g, order//(p*q), M)
            values = [q*pow(n, -1, M)*sum(x % q == z for x in owned[p]) % M
                      for z in field]
            for l, value in enumerate(spectrum(values)):
                if 2*min(P)*min(l, q-l) <= q:
                    continue
                h = (l*p+q//2) % q - q//2
                k = (l*p-h)//q
                check(h % p and 1 <= k < p, "corte común", p, l, k, h)
                amp = sum(pow(tau, -h*x, M) for x in owned[p])
                phase = pow(tau, q*h*b[p]*pow(q, -1, p), M)
                check((value*n - amp*phase) % M == 0, "reparto exacto", p, l)
                exact += 1

    # Dos proyecciones en frecuencia, una prohibición entre etiquetas y un plano.
    J, Omega = {1, q-1}, {0, 3, q-3}
    A = (1, 2, 4, 8)
    target = 2
    P4 = [t for t in permutations(P, 4) if not {5, 7} <= set(t)]
    rows = {p: synth([0 if l in J else coeff[p][l] for l in field]) for p in P}
    allowed = {p: [l for l in field if l not in J and coeff[p][l]] for p in P}
    lhs = removed = count = forbidden = negative = 0
    for t in P4:
        R = prod(t)
        x0 = sum(b[p]*(R//p)*pow(R//p, -1, p) for p in t) % R
        for l1, l2, l3 in product(*(allowed[p] for p in t[:3])):
            if (l1+l2) % q in Omega:
                continue
            ls = l1, l2, l3, (-l1-l2-l3) % q
            if ls[3] not in allowed[t[3]]:
                continue
            hs = [mapping[p, l] for p, l in zip(t, ls)]
            N = sum(h*(R//p) for p, h in zip(t, hs))
            check(N != 0 and gcd(N, R) == 1 and N % q == 0,
                  "divisor", t, ls, N)
            phase = sum(h*b[p]*pow(q, -1, p)*(R//p) for p, h in zip(t, hs))
            check((phase-(N//q)*x0) % R == 0, "centro CRT", t, N)
            term = q*prod(coeff[p][l] for p, l in zip(t, ls)) % M
            lhs += term
            if sum(a*l for a, l in zip(A, ls)) % q == target:
                removed += term
                forbidden += 1
            count += 1
            negative += N < 0

    # Evaluación independiente en z con corrimientos para imponer el plano.
    def shifted(d):
        y = [{p: [rows[p][(z+a*d) % q] for z in field] for p in P} for a in A]
        total = 0
        for p, r in permutations(P, 2):
            c = spectrum([y[0][p][z]*y[1][r][z] % M for z in field])
            pair = synth([0 if l in Omega else c[l] for l in field])
            for i, j, s, t in P4:
                if i == p and j == r:
                    total += sum(pair[z]*y[2][s][z]*y[3][t][z] for z in field)
        return total % M

    shifts = [shifted(d) for d in field]
    sub = Qinv*sum(rho[-target*d % q]*shifts[d] for d in field)
    check(lhs % M == shifts[0] and (removed-sub) % M == 0, "cuarta", lhs, removed)
    check(0 < forbidden < count and 0 < negative < count and skipped > 0,
          "cobertura de bordes", count, forbidden, negative, skipped)
    return checks, skipped, reciprocal, exact, count, negative, forbidden, (lhs-removed) % M


def cuts():
    planes = failures = cases = 0
    q = 5
    lines = list(product(range(q), repeat=3))
    tuples = [(i, j, k, (-i-j-k) % q) for i, j, k in lines]
    for coeff in lines:
        a = (*coeff, 0)
        pairs = [(i, j, s, t) for i, j, s, t in permutations(range(4))
                 if a[i] != a[j] and a[s] != a[t]]
        if max(a.count(v) for v in a) >= 3:
            check(not pairs, "plano degenerado", a)
            failures += 1
            continue
        check(len(pairs) > 0, "parejas", a)
        i, j, s, t = pairs[0]
        for target in range(q):
            valid = [l for l in tuples if sum(x*y for x, y in zip(l, a)) % q == target]
            check(len(valid) == len({(l[i], l[j]) for l in valid}) ==
                  len({(l[s], l[t]) for l in valid}) == q*q, "inyección", a, target)
            planes += 1
    for values in product(range(-2, 3), repeat=5):
        S = sum(values)
        B, C, D = [sum(v**j for v in values) for j in (2, 3, 4)]
        distinct = sum(prod(t) for t in permutations(values, 4))
        check(distinct == S**4-6*B*S*S+3*B*B+8*C*S-6*D,
              "cuarto momento distinto", values)
        # Una versión de Young con pérdida explícita y sin raíces irracionales.
        check(2*distinct >= S**4 - 1024*B*B, "resto", values)
        cases += 1
    return planes, failures, cases


def energy():
    # Se computa la cuenta por sumas y también por las cuaternas literales.
    q = 17
    freq = [(p, h*pow(p, -1, q) % q, F(1, p))
            for p in (5, 7, 11, 13) for h in (-2, -1, 1, 2)]
    mass = sum(w for _, _, w in freq)
    mx = max(sum(w for _, j, w in freq if i == j) for i in range(q))
    rows = []
    for mask in ({0}, {0, 4, 13}, {1, 16}):
        C = [F(0)]*q
        for (_, i, w), (_, j, v) in product(freq, repeat=2):
            if (i+j) % q not in mask:
                C[(i+j) % q] += w*v
        total = survive = F(0)
        for (p, i, w), (r, j, v), (s, k, u), (t, l, y) in product(freq, repeat=4):
            if (i+j+k+l) % q or (i+j) % q in mask:
                continue
            total += w*v*u*y
            if len({p, r, s, t}) == 4:
                survive += w*v*u*y
        check(total == sum(x*x for x in C) and q*total >= sum(C)**2,
              "energía", mask)
        check(sum(C) >= mass*mass-len(mask)*mass*mx and 0 < survive <= total,
              "poda", mask)
        rows.append((str(total), str(survive)))
    return tuple(rows)


def pair_signs():
    # Dos etiquetas por parte. Medias sobre signos por etiqueta, sin
    # independizar las cuatro parejas. Cada valor es una entrada de d.
    pairs = list(product((0, 1), (2, 3)))
    cases = 0
    for vals in product(range(-2, 3), repeat=4):
        d = dict(zip(pairs, vals))
        energy = sum(x*x for x in vals)
        mixed = sum(sum(d[p, r]*s[p]*s[r] for p, r in pairs)**2
                    for s in product((-1, 1), repeat=4))
        check(mixed == 16*energy, "signos por etiqueta", vals)
        left = sum(sum(d[p, r] for r in (2, 3))**2 for p in (0, 1))
        right = sum(sum(d[p, r] for p in (0, 1))**2 for r in (2, 3))
        disjoint = sum(d[p, r]*d[t, z] for p, r in pairs for t, z in pairs
                       if p != t and r != z)
        check(disjoint == sum(vals)**2 - left - right + energy,
              "cuatro etiquetas", vals)
        cases += 1
    return cases


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    spectral = frequencies(args.self_test)
    print("CONTROL_OK", spectral, projection(), actual_rows(), cuts(), energy(), blocks(), pair_signs(), thresholds())


if __name__ == "__main__":
    main()
