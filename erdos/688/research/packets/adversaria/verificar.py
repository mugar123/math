"""Control finito de B-72. Python 3, solo enteros y fracciones."""
import sys
from fractions import Fraction as F
from itertools import product


def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def run(plant):
    n = 251
    primes = (3, 5, 7, 11, 13)
    # Se fijan 3 en cero y 5 en uno. Todas las clases de los otros tres.
    rows = {p: [set(range(b or p, n + 1, p)) for b in range(p)] for p in primes}
    a, b = F(1, 5) + F(1, 7), F(1, 11) + F(1, 13)
    beta = a + b
    rho = F(13**2, n)
    k = 3
    count = errors = edges = 0
    for z in range(7):
        seed = (rows[5][1], rows[7][z])
        g = seed[0] & seed[1]
        scores = {q: [q * len(r & g) for r in rows[q]] for q in (11, 13)}
        for h in (1, 2):
            # f = 1_g / a. Las tres copias se prolongan por cero.
            J = range(1 - (k - 1) * h, n + 1)
            norm = var = 0
            for x in J:
                norm += sum(x + i*h in g for i in range(k))**2
                d = sum(((x+i*h-1) % 5 == 0) + ((x+i*h-z) % 7 == 0)
                        for i in range(k))
                var += (35*d - k*12)**2
            c = sum(x+h in g for x in g)
            check(norm >= k*k*len(g)-k**4*(len(g)-c), "telescopio")
            check(norm*35**2 <= var + 2*k*k*12*35*len(g), "varianza")
            check(F(var, 35**2*n) <= k*a*F(len(J), n) +
                  k*k*(1+2*k*a)*rho, "redondeo en J")
        for r, s in product(range(11), range(13)):
            classes = (0, 1, z, r, s)
            sets = [rows[p][u] for p, u in zip(primes, classes)]
            covered = set().union(*sets[1:])
            support = sets[0] & covered
            w = F(sum(map(len, sets[1:])) - len(covered), n)
            check(len(support) == sum(any(x % p == u for p, u in
                  zip(primes[1:], classes[1:])) for x in range(3, n+1, 3)),
                  "soporte")
            # w/beta^2 <= 4 rho + 2 sqrt(sigma) * sqrt(E d_Q^2)/(beta/3)
            second = sum(sum(x in S for S in sets[1:])**2 for x in range(1, n+1))
            check(max(0, w/beta**2-4*rho)**2 <=
                  36*len(support)*second/(beta*n)**2, "transferencia")
            for h in (1, 2):
                bad = [(q, u) for q, u in ((11, r), (13, s))
                       if scores[q][(u+h) % q] >= scores[q][u]]
                mass = sum((F(1, q) for q, _ in bad), F(0))
                errors += len(bad)
                gA = set.intersection(*(rows[q][u] for q, u in bad)) if len(bad)==2 else set()
                dist = len(gA)-2*mass/a*len(gA & g)+(mass/a)**2*len(g)
                check(dist/n <= 4*mass**2*rho + 2*mass*w/a, "distancia")
                actual = sum(scores[q][u]*F(1, q) for q, u in bad)
                alt = sum(scores[q][(u+h) % q]*F(1, q) for q, u in bad)
                inner = sum(x+h in g for q, u in bad for x in rows[q][u])
                edge = alt-inner
                edges += int(edge)
                check(actual >= n*a*mass*(1-rho)-n*w, "puntuación real")
                check(0 <= edge <= (0 if plant else a*mass*(h+n*rho)),
                      f"borde suprimido clases={classes} h={h} pérdida={edge}")
                delta = inner - n*w - mass/a*sum(x+h in g for x in g)
                check(max(0, delta)**2 <= dist*len(g), "Cauchy desplazado")
            count += 1
    check((count, len(rows[5][0] & rows[7][0])) == (1001, 7), "referencia")
    check((edges, errors) == (48, 2904), "referencia de desplazamientos")
    print(f"CONTROL_OK perfiles={count} alternativas_no_peores={errors} borde={edges}")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: verificar.py [--self-test]")
    run(bool(sys.argv[1:]))
