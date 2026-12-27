"""B-190. Controles exactos del muestreo, la reconstrucción y el criterio de menús."""
from fractions import Fraction as R
from itertools import combinations, product
from math import lcm
import sys


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def add(a, b):
    return [x+y for x, y in zip(a, b)]


def scale(c, a):
    return [c*x for x in a]


def dot(a, b):
    return R(sum(x*y for x, y in zip(a, b)), len(a))


def dist(a, b):
    return R(sum((x-y)**2 for x, y in zip(a, b)), len(a))


def mean(a):
    return R(sum(a), len(a))


def mass(P):
    return sum(R(1, p) for p in P)


def error(P, n):
    return R(len(P)**2, n)+sum(R(1, p*p) for p in P)


def degree(P, b, n):
    return [sum((x-b[p]) % p == 0 for p in P) for x in range(1, n+1)]


def excess(D):
    return [max(0, d-1) for d in D]


def rows(P, n):
    return {(p, z): tuple(range((z-1) % p, n, p)) for p in P for z in range(p)}


def row_sum(f, ids):
    return R(sum(f[i] for i in ids), len(f))


def joint(A, b, n, D, delta):
    # Dos listas con multiplicidades proporcionales a 1/p, colapsando entradas iguales.
    base = lcm(*A)
    counts = {p: base//p for p in A}
    t, m = mass(A), sum(counts.values())
    pairs = []
    F = [R(0)]*n
    for p, h in combinations(A, 2):
        c = 2*t*t*p*h*counts[p]*counts[h]/(m*m)
        check(c == 2, "multiplicidad")
        for i in range(n):
            if (i+1-b[p]) % p == 0 and (i+1-b[h]) % h == 0:
                pairs.append((i, p, h, c))
                F[i] += c
    check(F == [d*(d-1) for d in D], "media de F")
    check(mean([v/d if d else 0 for v, d in zip(F, D)]) == mean(excess(D)), "división")
    for (q, z), row in rows(A, n).items():
        empirical = sum(c/D[i] for i, p, h, c in pairs if q not in (p, h) and i in row)
        check(q*empirical/n <= q*row_sum(excess(D), row)+2*delta, "(4)", q, z)
    return pairs


def fw(A, pairs, n, delta, shift):
    # El gradiente no consulta ni las clases originales ni sus grados.
    first = tuple(0 for q in A)
    coeff = {first: R(1)}
    minimum = delta/(2*len(A)**2)
    patterns = [(i, p, h, c, tuple((q, (i+1) % q) for q in A if q not in (p, h)))
                for i, p, h, c in pairs]
    for step in range(3000):
        z = {(q, r): R(0) for q in A for r in range(q)}
        for v, w in coeff.items():
            for a in zip(A, v):
                z[a] += w
        grad = dict.fromkeys(z, R(0))
        values = []
        for i, p, h, c, terms in patterns:
            f0 = sum(z[a] for a in terms)
            values.append(f0)
            for a in terms:
                grad[a] += c/(shift+f0)
        v = tuple(max(range(q), key=lambda r: grad[q, r]) for q in A)
        taken = set(zip(A, v))
        gap = (sum(grad[a] for a in taken)-sum(z[a]*grad[a] for a in z))/n
        check(gap >= 0 and sum(coeff.values()) == 1, "vértice")
        if gap <= delta:
            return coeff, values, step
        motion = [sum(a in taken for a in terms)-f0
                  for (*_, terms), f0 in zip(patterns, values)]
        size = R(1)
        while size > minimum:
            slope = sum(c*diff/(shift+f0+size*diff)
                        for (_, _, _, c), f0, diff in zip(pairs, values, motion))
            if slope >= 0:
                break
            size /= 2
        size = max(size, minimum)
        coeff = {b: w*(1-size) for b, w in coeff.items() if size < 1}
        coeff[v] = coeff.get(v, R(0))+size
    check(False, "agotamiento del ensayo")


def run(A, P, b, n, shift=2):
    delta = R(1, 2000)
    D, D0 = degree(P, b, n), degree(A, b, n)
    gD, g0 = excess(D), excess(D0)
    w, w0 = mean(gD), mean(g0)
    s, t = mass(P), mass(A)
    r = s/t
    rho = error(P, n)
    Q = max(P)
    Delta = R(Q*Q, n)
    check(s <= 1 and Q*Q < n and min(P)**3 > n, "tamaño")
    pairs = joint(A, b, n, D0, delta)
    coeff, values, steps = fw(A, pairs, n, delta, shift)
    F = sum(c for i, p, h, c in pairs)/n
    test = sum(c*D0[i]/(shift+x) for (i, p, h, c), x in zip(pairs, values))/n
    check(test <= F+delta, "comparación D_A/(desplazamiento+f) con uno", shift, test, F+delta)
    score = sum(c*x/D0[i] for (i, p, h, c), x in zip(pairs, values))/n
    check(score >= F-delta-2*w0, "(6)")
    G = [0]*n
    pool = {}
    for v, a in coeff.items():
        g = excess(degree(A, dict(zip(A, v)), n))
        pool[v] = g
        G = add(G, scale(a, g))
    e = mean(G)
    check(dot(g0, G) >= F-3*w0-6*delta, "(7)")
    var = sum(coeff[v]*dist(G, g) for v, g in pool.items())
    check(dist(G, g0)+var+e <= 5*w0+2*rho+12*delta, "(8)")
    psi = scale(r, G)
    X = (2*r-1)*w+(1+r)**2*rho+r*r*(3*rho+12*delta)/5
    check(dist(psi, gD)+r*r*e <= 6*X and dot(psi, psi) >= s*s-5*X, "(9)")
    allrows = rows(P, n)
    a = {key: row_sum(psi, row) for key, row in allrows.items()}
    y = {p: max(range(p), key=lambda z: a[p, z]) for p in P}
    constant = s*s+rho+dot(psi, psi)+2*mean(psi)
    opt = constant-2*sum(a[p, y[p]] for p in P)
    dual = constant-2*dot(psi, D)
    check(mean(excess(degree(P, y, n))) <= opt <= dual <= w+2*rho+6*max(1, 2/r)*X, "(11)")
    for f in (D, D0, degree(P, y, n), degree(P, dict.fromkeys(P, 0), n)):
        g = excess(f)
        lhs = constant-2*dot(psi, f)-mean(g)
        rhs = s*s+rho-dot(f, [d-1 for d in f])+dist(psi, g)
        rhs += 2*row_sum(psi, [i for i, d in enumerate(f) if not d])
        check(lhs == rhs >= 0, "identidad dual")
    for j in range(len(P)+1):
        for S in combinations(P, j):
            check(dot(psi, degree(S, b, n)) >= mass(S)*s-16*X, "(13)")
    biggest = 0
    for theta in (R(1, 10), R(1, 2), R(9, 10)):
        menu = sorted((p, z) for (p, z), score in a.items() if p*score >= s*(1-theta))
        biggest = max(biggest, len(menu))
        check(mass([p for p in P if (p, b[p] % p) not in menu]) <= 16*X/(s*theta), "(14)")
        for choice in (menu, menu[::2], menu[1::2]):
            c = mass([p for p, z in choice])
            g = [0]*n
            for key in choice:
                for i in allrows[key]:
                    g[i] += 1
            check(mean(excess(g)) <= 2*(theta+Delta)*c*c+2*r*e*c/s, "(15)")
    return steps, len(coeff), biggest


def finite():
    P, n = (7, 11, 13, 17), 313
    # Verifica en 7*11*13 perfiles que la puntuación se separa por primer índice.
    psi = [R((17*x+1) % 13, 13) if x % 9 == 0 else R(0) for x in range(1, n+1)]
    A = P[:3]
    scores = {key: row_sum(psi, row) for key, row in rows(A, n).items()}
    top = sum(max(scores[p, z] for z in range(p)) for p in A)
    seen = 0
    best = R(0)
    for v in product(*(range(p) for p in A)):
        score = sum(scores[p, z] for p, z in zip(A, v))
        best = max(best, score)
        seen += 1
    check(top == best and seen == 1001, "máximo por etiquetas")
    # Comprueba la cota escalar clave de (9) en toda la cuadrícula.
    for i, j in product(range(61), repeat=2):
        left = i*i+j*j
        check((i+5*j)**2 <= 6*(left+4*j*j), "extensión")
    return seen


def main():
    P, n = (7, 11, 13, 17), 313
    if sys.argv[1:] == ["--self-test"]:
        run(P[:3], P, dict.fromkeys(P, 32), n, shift=1)
    check(len(sys.argv) == 1, "argumentos")
    results = [run(A, P, dict(zip(P, b)), n)
               for A in (P[:3], P)
               for b in [(32,)*4, (7,)*3+(11,), (1, 4, 8, 15), (3, 5, 6, 9)]]
    check(max(k for k, _, _ in results) > 0 and max(j for _, j, _ in results)>1, "mezclas")
    print("CONTROL_OK", "perfiles=", finite(), "pasos,vértices,opciones=", results)


if __name__ == "__main__":
    main()
