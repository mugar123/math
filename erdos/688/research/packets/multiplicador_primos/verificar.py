"""Controles exactos del muestreo y las dilataciones en B-270."""
from collections import defaultdict
from fractions import Fraction as Q
import sys


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def kernel(n, primes):
    # N^2 por el núcleo de (14), incluidos los extremos del triángulo.
    return {j: (n - abs(j)) * sum((p if j % p == 0 else 0) - 1
                                for p in primes) for j in range(1-n, n)}


def fold(k, p):
    vec = [0] * p
    for j, a in k.items():
        vec[j % p] += a
    return vec


def triangle(n, step):
    m = (n-1)//step
    return n + 2*m*n - step*m*(m+1)


def measurements():
    checks = count = 0
    mass = Q(0)
    for n, primes, extra in [(41, (5, 7), (11, 13)),
                             (127, (5, 11, 13), (17, 19)),
                             (1009, (11, 13, 17, 19), (23, 29))]:
        k = kernel(n, primes)
        e = sum(a*a for a in k.values())
        require(k[0] == n*sum(p-1 for p in primes), "frecuencia media")
        corr = {h: sum(k[x]*k[x+h] for x in range(1-n, n-h))
                for h in range(2*n-1)}
        require(corr[0] == e, "diagonal")
        for p in primes + extra:
            v = fold(k, p)
            target = sum(q*triangle(n, p if q == p else p*q)
                         - triangle(n, p) for q in primes)
            require(v[0] == target, "primer promedio", p, v[0], target)
            if p in primes:
                require(v[0]*p >= (p-1)*n*n, "masa no nula", p, n)
            sq = sum(b*b for b in v)
            direct = e + 2 * sum(corr[h] for h in range(p, 2*n-1, p))
            require(sq == direct, "segundo promedio", p, sq, direct)
            if p in primes:
                mass += Q(abs(v[0]-k[0]), p*n*n)
            count += 1
        checks += len(k)
    return checks, count, mass


def dilution(broken):
    # Exponente r=4. k_p(a) es el cubo de una entrada entera.
    trials = equal = 0
    for p in (5, 7, 11, 13, 17, 23):
        base = [[int(a == 2) for a in range(p)]]
        for c in range(p):
            base.append([((a*a+3*a*c-c) % p)-p//2 for a in range(p)])
        for root in base:
            v = [x**3 for x in root]
            fourth = sum(x**4 for x in root[1:])
            g = [0] * p
            for length in range(1, p):
                t = 1 if broken else length
                for a, va in enumerate(v):
                    g[(a*t) % p] += va
                require(g[0] == length*v[0], "cero periódico")
                # L ||g/L||_2^4 <= ||v||_{4/3}^4 en los no nulos.
                left = sum(x*x for x in g[1:])**2
                right = (length*fourth)**3
                require(left <= right, "Young sobre no nulos", "p", p,
                        "L", length, "lhs", left, "rhs", right)
                trials += 1
                equal += int(left == right)
    return trials, equal


def periodic():
    # Balance exacto, recorte de bordes y centrado de las frecuencias.
    pset = (5, 7, 11, 13)
    labels = dict(zip(pset, (4, 2, 8, 2)))
    alpha = dict(zip(pset, (5, -7, -11, 13)))
    n = 1139
    require(sum(Q(alpha[p], p) for p in pset) == 0, "balance")
    xset = range(1, n+1)
    row = {x: sum(alpha[p] for p in pset if x % p == labels[p])
           for x in xset}
    hit = {x for x in xset if sum(x % p == labels[p] for p in pset) >= 2}
    excess = sum(max(0, sum(x % p == labels[p] for p in pset)-1)
                 for x in xset)
    count = errors = 0
    for size, length in [(13, 2), (25, 3), (33, 4)]:
        k = kernel(size, (5, 11))
        mix = defaultdict(int)
        for t in range(1, length+1):
            for j, val in k.items():
                mix[j*t] += val
        folded = {p: fold(mix, p) for p in pset}
        constant = sum(mix.values())
        core = {p: folded[p][0] for p in pset}
        bias = sum(Q(core[p]*alpha[p], p) for p in pset)
        require(bias != 0, "control del sesgo")
        for p in pset:
            require(core[p] == length*fold(k, p)[0], "dilatación", p)
            # Residuo periódico (9) sin divisiones.
            off = [0] + folded[p][1:]
            rem = [p*a - (constant-core[p]) for a in off]
            require(sum(rem) == 0, "centrado", p)
            require(sum(z*z for z in rem) <= p*p*sum(z*z for z in off),
                    "energía tras centrar")
        r = (size-1)*length
        interior = range(1+r, n+1-r)
        diag = sum(row[x]**2 for x in interior if x in hit)
        # Diagonal <= 2 W max |alpha|², fuera de ella CRT y b_alpha=0.
        require(diag <= (2*excess+len(pset)**2)*max(pset)**2,
                "cancelación en H", diag)
        for x in xset:
            result = sum(v*row.get(x-j, 0) for j, v in mix.items())
            exact = -bias
            for p in pset:
                a = (x-labels[p]) % p
                exact += alpha[p]*(core[p] if not a else 0)
                off = folded[p][a] if a else 0
                exact += alpha[p]*(off-Q(constant-core[p], p))
            if x in interior:
                require(result == exact, "recorte interior", x, result, exact)
                count += 1
            else:
                errors += int(result != exact)
    require(errors > 0, "deben importar los bordes")
    return count, errors, len(hit), excess


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    a = dilution(bool(sys.argv[1:]))
    b = measurements()
    c = periodic()
    print("CONTROL_OK dilataciones", *a, "muestras", *b, "interior", *c)


if __name__ == "__main__":
    main()
