"""Contrastes finitos de B-214 con pesos exactos y recuentos independientes."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import isqrt, prod


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def mass(primes):
    return sum(F(1, p) for p in primes)


def changes():
    # Valuaciones firmadas y pesos no uniformes. Elevamos al denominador de kappa.
    p = 7
    left = {F(p)**i * a: F(1+i*i, 6) for i in range(-2, 3) for a in (1, -2)}
    right = {F(p)**j * a: F(4-j, 7) for j in range(-1, 4) for a in (1, -3)}
    M, N = sum(left.values()), sum(right.values())
    A, B, E = Counter(), Counter(), Counter()
    for i, j in product(range(-2, 3), range(-1, 4)):
        for a, b in product((1, -2), (1, -3)):
            x, y = F(p)**i*a, F(p)**j*b
            if j == -1 and b == 1:
                A[i] += left[x]
            if i == -2 and a == 1:
                B[j] += right[y]
            r = x/y
            if abs(r.numerator) <= 23 and r.denominator <= 51:
                small = F(a, b)
                check(abs(small.numerator)*p**max(0, i-j) == abs(r.numerator)
                      and small.denominator*p**max(0, j-i) == r.denominator,
                      "altura del corte", x, y)
                E[i, j] += left[x]*right[y]
    check(sum(A.values()) == M and sum(B.values()) == N, "pesos iniciales")
    T = sum(E.values())
    answers = []
    for u, v in ((5, 2), (3, 1), (9, 2)):
        gain = 0
        for (i, j), e in E.items():
            factor = p**(v*abs(i-j))*(e/T)**u/(A[i]*B[j]/(M*N))**(u-v)
            before = (T/(M*N))**u*(M*N/(23*51))**v
            after = (e/(A[i]*B[j]))**u*(A[i]*B[j]*p**abs(i-j)/(23*51))**v
            check(after == before*factor, "exponente variable", u, v, i, j)
            gain += factor >= 1
        check(0 < gain < len(E), "cortes sin contraste", u, v, gain)
        answers.append(gain)
    return len(E), answers


def injection():
    # Mismo experimento de la prueba, momento de base 2 para evitar aproximaciones.
    Y, Q, D = 109, (11, 13, 17), (19, 23, 29, 31, 37)
    targets = [max(range(0, Y, q)) for q in Q]
    draws = list(permutations(D, len(Q)))
    trials = witnesses = zeros = 0
    for q in Q:
        for z in range(q):
            sites = list(range(z or q, Y//2, q))
            m = len(sites)
            special = {r: {h for h in D if any((t-r) % h == 0 for t in sites)}
                       for r in targets}
            check(all(len(s) <= m for s in special.values()), "diferencias", q, z)
            ordinary = {}
            for h in D:
                rs = {t % h for t in sites}
                check(len(rs) == m, "repetición de hoja", h, q, z)
                ordinary[h] = F(0 in rs, 100) + F(99*len(rs), 100*h)
                zeros += 0 in rs
            moment = 0
            for chosen in draws:
                fixed = sum(h in special[r] for h, r in zip(chosen, targets))
                witnesses += fixed > 0
                free = [ordinary[h] for h in D if h not in chosen]
                check(sum(free) <= m*(F(1, 100)+mass(D)), "ceros ordinarios", q, z)
                moment += 2**fixed * prod(1+p for p in free)
            # La suma sobre todas las hojas ordinarias potenciales mayora todo resto.
            upper = prod(1+p for p in ordinary.values())*(1+F(m, len(D)-len(Q)))**len(Q)
            check(moment/len(draws) <= upper, "momento condicional", q, z)
            trials += len(draws)
    check(witnesses and zeros, "experimento degenerado")
    return trials, witnesses, zeros


def cost(x, y, alpha):
    v = x+y
    return 1+(x-alpha*v)**2/v if v else F(0)


def anchor(mutate):
    # Recuento directo en I y, por separado, con residuos transformados en cada bloque.
    n = 38819
    Y = isqrt(n)
    A, P, Q, D = (2, 3), (5, 7, 11), (13, 17, 19), (23, 29, 31, 37)
    T = P+Q+D+(41,)
    alpha, beta, r = mass(Q)/mass(Q+D), mass(P)/mass(Q+D), mass(T)/mass(A)
    seen = blocks = positive = 0
    for seed in product(*map(range, A)):
        b = dict(zip(A, seed))
        low = set().union(*(range(b[p] or p, n+1, p) for p in A))
        opt = 0
        for p in T:
            histogram = Counter(t % p for t in low)
            minimum = min(histogram[a] for a in range(p))
            opt += minimum
            b[p] = max(a for a in range(p) if histogram[a] == minimum)
        def values(family):
            seq = [0]*(n+1)
            for p in family:
                for i in range(b[p] or p, n+1, p):
                    seq[i] += 1
            return seq[1:]
        hist = Counter(zip(values(A), values(T), values(P), values(Q), values(D)))
        W = f2 = g2 = pay = dup = charge = 0
        for (l, m, d, x, y), count in hist.items():
            W += count*max(0, l+m-1)
            charge += count*m*bool(l)
            if l+m >= 2:
                f2 += count*(x-alpha*(x+y))**2
                g2 += count*(d-beta*(x+y))**2
            # Mutación natural. Cobrar una vez por sitio aunque participe en varias filas.
            weight = int(d > 0) if mutate else d
            pay += count*weight*cost(x, y, alpha)
            dup += count*int(d > 1 and x+y > 0)
        check(opt == charge and W <= max(1, 1/r**2) *
              (2*(1+r)*opt+(len(T)+r*len(A))**2), "primera opción", seed)
        check(f2 <= 2*W+len(Q+D)**2 and g2 <= max(1, beta)**2*(2*W+len(T)**2),
              "cuadrados truncados", seed)
        check(pay <= W+(beta+F(1, 2))*f2+g2/2, "cota de anclaje", seed)
        paid = 0
        for p in P:
            for j in range(n//(p*Y)):
                start = (b[p] or p)+p*j*Y
                check(0 < start and start+p*(Y-1) <= n, "extremos", p, j)
                row = {q: set(range(((b[q]-start)*pow(p, -1, q)) % q, Y, q))
                       for q in Q+D}
                xy = Counter((sum(i in row[q] for q in Q), sum(i in row[h] for h in D))
                             for i in range(Y))
                X = sum(c*x for (x, y), c in xy.items())
                Z = sum(c*y for (x, y), c in xy.items())
                check(abs(X-Y*mass(Q)) <= len(Q) and abs(Z-Y*mass(D)) <= len(D),
                      "longitudes", seed, p, j)
                paid += sum(c*cost(x, y, alpha) for (x, y), c in xy.items())
                for L in (F(1), F(5, 4), F(3, 2)):
                    score = penalty = 0
                    for (x, y), c in xy.items():
                        if x+y:
                            h = F(x*y, x+y)
                            score += c*max(h-L, 0)
                            penalty += c*(min(h, L)+(x-alpha*(x+y))**2/(x+y))
                    check(score+penalty == (1-alpha)**2*X+alpha**2*Z,
                          "puntuación exacta", seed, p, j, L)
                    positive += score > 0
                blocks += 1
        check(paid <= pay, "anclaje", seed, "sitios múltiples", dup,
              "pago de bloques", paid, "presupuesto", pay)
        seen += dup
    check(seen > 0, "anclajes sin coincidencias")
    return blocks, seen, positive


def planes():
    # Las longitudes por color son idénticas en las dos configuraciones.
    r, alpha = 23, F(3, 5)
    sizes = ((5, 5, 4, 5, 4), (2, 3, 2, 3, 3, 2, 3, 2, 3))
    records = []
    for groups in (((12, 8),), ((3, 6), (9, 2))):
        counts, pairs, errors = Counter(), set(), []
        for g, (u, v) in enumerate(groups):
            points = [[0, 0] for _ in range(r*r)]
            for slope, base in product(range(u+v), range(r)):
                c = int(slope >= u)
                x = 0
                for length in sizes[c]:
                    line = [r*i+(slope*i+base) % r for i in range(x, x+length)]
                    x += length
                    counts[c, length] += 1
                    for i in line:
                        points[i][c] += 1
                    for i, j in combinations(line, 2):
                        check((g, i, j) not in pairs, "doble intersección", g, i, j)
                        pairs.add((g, i, j))
                check(x == r, "recta incompleta", c, x)
            check(all(min(d) >= 2 for d in points), "umbral dos", g)
            energy = sum(cost(x, y, alpha)-1 for x, y in points)
            drift = sum(x-alpha*(x+y) for x, y in points)
            check(energy*sum(map(sum, points)) >= drift**2, "Cauchy", g)
            errors.append(energy)
        records.append((counts, sum(errors)))
    check(records[0][0] == records[1][0] and records[0][1] == 0 < records[1][1],
          "separación por proporciones", records)
    return sum(records[0][0].values()), str(records[1][1])


def shifts():
    # Nota propia. Para la criba uso el máximo exacto de cada clase, sin constantes.
    Y, T, R = 5003, 5, 2200
    n, J = T*Y, (0, 2, 4)
    def prime(a):
        return all(a % d for d in range(2, isqrt(a)+1))
    Q = [q for q in range(17, 150) if prime(q)]
    D = [h for h in range(R, 3100) if prime(h)][::14]
    alpha = mass(Q)/mass(Q+D)
    check(R*R > n*max(Q) and n < R*min(Q), "margen de la partición")
    origin = {(i, h): h*((i*Y)//h) for i in J for h in D}
    # Forzar un residuo bueno en las tres ventanas con dos primos de Q por sitio.
    b = {q: 7 for q in Q}
    spare = iter(Q)
    for i in J:
        for t in range(0, Y, D[0]):
            for _ in range(2):
                q = next(spare)
                b[q] = (origin[i, D[0]]+t) % q
    x = [sum(t % q == b[q] for q in Q) for t in range(n)]
    y = [sum(t % h == 0 for h in D) for t in range(n)]
    V = [a+d for a, d in zip(x, y)]
    P = prod(D)
    w = {h: P//h for h in D}
    overlap, starts, good = 0, 0, 0
    for i, j in permutations(J, 2):
        steps = {h: (origin[j, h]-origin[i, h])//h for h in D}
        parts = {}
        for h, k in steps.items():
            check(0 < abs(k) < min(Q) and abs(k*h) >= Y, "bloques disjuntos", i, j, h)
            parts.setdefault((h-R)*n//(R*R), set()).add(k)
        check(all(len(z) <= 4 for z in parts.values()), "variación del cociente", i, j)
        C = 0
        for q in Q:
            table = Counter()
            for h in D:
                table[(steps[h]*h) % q] += w[h]
            C += max(table.values())
        left = 0
        for h in D:
            u, v = origin[i, h], origin[j, h]
            for t in range(0, Y, h):
                check(y[t+u] and y[t+v], "fila fija", i, j, h)
                starts += 1
            left += w[h]*sum(V[t+v] for t in range(Y) if V[t+u])
        support = [u for u in range(max(0, i*Y-max(D)), (i+1)*Y) if V[u]]
        for u in support:
            mix = sum(w[h]*x[u+steps[h]*h] for h in D if 0 <= u+steps[h]*h < n)
            check(mix <= C, "clases de pasos", u, i, j)
        hist = Counter((x[t], y[t]) for t in range(max(0, j*Y-max(D)), (j+1)*Y))
        err = sum(c*(cost(a, d, alpha)-1) for (a, d), c in hist.items() if a+d)
        check(left <= 2*C*len(support)/alpha + 4*sum(w.values())*err/alpha**2,
              "juego de traslados", i, j)
        overlap += left
    queried = 0
    for h in D:
        for z in range(h):
            row = range(z, Y, h)
            terms = [[x[t+origin[i, h]] for i in J] for t in row]
            c = sum(F(1, 1+a) for triple in terms for a in triple)/(len(J)*len(row))
            mixed = sum(b for triple in terms for a, b in permutations(triple, 2) if a)
            W = F(mixed, len(row)*len(J)*(len(J)-1))
            check(2*c*(1+W) >= 1, "presupuesto de residuos", h, z)
            if c <= F(1, 3):
                check(W >= F(1, 2), "puntuación insuficiente", h, z)
                good += 1
            queried += 1
    check(good and starts and overlap, "contraste vacío")
    return len(D), starts, queried, good


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    blocks = anchor(args.self_test)
    print("CONTROL_OK", "bloques", blocks, "cortes", changes(), "inyección", injection(),
          "planos", planes(), "traslados", shifts())


if __name__ == "__main__":
    main()
