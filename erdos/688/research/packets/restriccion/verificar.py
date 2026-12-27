"""B-188. Comprobaciones finitas de la transferencia y de la separación de fases."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


PRIMES = (5, 7, 11, 13)
N = 337
Y = 12


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def powers():
    u, v = F("0.368"), F("0.3685")
    r, g = F("0.001"), F("0.106")
    check(u * sum(F(1, factorial(k)) for k in range(10)) > 1, "1/e")
    check(u < v < F(2, 5) and 3*u > 1 and 2*v < 1 and 3*v-1 < g, "banda")
    check(2*v > F(1, 2) > v and 2*v-F(1, 2) < v, "cuadrados")
    variants = [
        ("0.735", "0.107", "0.020", "0.115", "0.116", "0.404", "0.411", "0.39975"),
        ("0.50", "0.064", "0.002", "0.001", "0.002", "0.369", "0.305", "0.33775"),
    ]
    for j, variant in enumerate(variants, start=1):
        y, t, phi, eta, eta0, target, total, fluct = map(F, variant)
        b = r+t
        check(max(-r-u, 2*v-1, -2*u) + 2*(r+eta0) < -3*r, "masa inicial", j)
        check(v < y < 2*u and j*y <= 1, "longitud", j)
        for beta, error in ((r, eta0), (b, eta)):
            check(2*v-y-u < -r-beta-2*error and u > r+error,
                  "referencia de las filas", j)
        before = ((4*v-1-y+phi-3*r)/2, (v-y+phi)/2)
        expected = (("-0.122", "-0.17325"), ("-0.0135", "-0.06475"))[j-1]
        check(before == tuple(map(F, expected)), "dos términos de (11)", j, before)
        check(max(before)+2*r+eta0 <= F("-0.004") < -3*r,
              "descarte de desplazamientos", j)
        check(2*v-(1+y)/2+3*r/2 <= F("-0.0115") and u > 3*r,
              "ofertas de las ternas", j)
        check(b+2*eta < u, "masa tras adelgazar", j)
        check(y-2*b-eta == target and y-3*b == total, "escalas", j)
        check(max(y-2*b-eta0, max(v, y-u)-t, v-b, F(0)) < target,
              "términos deterministas", j)
        check(max((phi+v+y-3*b)/2, (phi+v-t)/2) == fluct < target,
              "fluctuación", j)
        check(v-b+r < total, "poda de etiquetas", j)
        if j == 1:
            check(t > g, "cuarto acierto")
            check(target+F("0.006") < total, "dispersión")
            freq = y-2*b-v
            check(freq == F("0.1505") and v-b-freq/2 == F("0.18525"),
                  "tamaño de la muestra")
        else:
            check(5*t-3*g == F("0.002"), "Jensen")
            check(36*F(9, 10)**7 > F(4**5, 16**2), "pago mínimo")


def fiber(p, q, j, a, start, weights, c, factor):
    # Se calcula la energía en el período y por las fibras, multiplicada por q².
    h = [((a+p*k)**j-a**j)//p for k in range(start, start+len(weights))]
    sums = Counter()
    for value, w in zip(h, weights):
        sums[value % q] += w
    direct = [q*sum(w for value, w in zip(h, weights) if (l+value-c) % q == 0)
              - sum(weights) for l in range(q)]
    energy = q*sum(z*z for z in sums.values()) - sum(weights)**2
    check(sum(d*d for d in direct) == q*energy, "Parseval", p, q, h)
    upper = factor*q*sum(w*w for w in weights)
    check(energy <= upper, "factor de fibra", factor, "energía", F(energy, q*q),
          "cota", F(upper, q*q), "p q a", p, q, a)


def fibers(fake, count):
    # y = 1, 6 dan h = 0, 7. El factor ficticio 1 viola la desigualdad.
    fiber(5, 7, 2, 1, 0, (1, 1), 0, 1 if fake else 2)
    for p, q in ((5, 7), (7, 5), (11, 13), (13, 11)):
        for j in (1, 2):
            for a in range(1, p):
                for start in (-2, 0, 3):
                    for length in (0, 1, q-1, q):
                        for weights in ((1,)*length,
                                        tuple((a+2*k) % 3-1 for k in range(length))):
                            fiber(p, q, j, a, start, weights, p+a, j)
                            count["fibras"] += 1


def kept_roots(p, x, j, b, menu):
    # Cada opción tiene probabilidad 1/j. El cero y los restos no ofrecidos
    # representan la omisión de la etiqueta, incluso cuando hay dos signos.
    roots = [a for a in range(1, p) if (x+a**j-b) % p == 0]
    check(len(roots) in (0, j), "raíces", p, x, roots)
    if not roots:
        return (None,)*j
    return tuple(a if a in menu else None for a in roots)


def transport(j, centre, shifted, count):
    limit = N-Y**j
    b = {p: (centre+int(shifted and p == 13)-1) % p+1 for p in PRIMES}
    menus = {p: set(range(1, 1+p//2)) for p in PRIMES}
    # Las ternas originales se obtienen directamente, incluidos extremos.
    triples = {}
    predicted = F(0)
    for z in range(Y**j+1, limit+1):
        hits = [p for p in PRIMES if (z-b[p]) % p == 0]
        if len(hits) < 3:
            continue
        for tri in combinations(hits, 3):
            check(tri not in triples, "repetición de terna", z, tri)
            weight = F(3, len(hits))
            triples[tri] = (z, weight)
            predicted += weight*sum(all(y % p in menus[p] for p in tri)
                                    for y in range(1, Y+1))/j**3

    measured = F(0)
    for x in range(1, limit+1):
        options = [kept_roots(p, x, j, b[p], menus[p]) for p in PRIMES]
        for p, opts in zip(PRIMES, options):
            for y in range(1, Y+1):
                expected = int(y % p in menus[p] and (x+y**j-b[p]) % p == 0)
                check(opts.count(y % p) == expected, "probabilidad (7)", x, p, y)
            for a in set(opts)-{None}:
                l, residue = divmod(x+a**j-b[p], p)
                check(residue == 0, "rama", p, a)
                for k, y in enumerate(range(a, Y+1, p)):
                    h = k if j == 1 else 2*a*k+p*k*k
                    check(x+y**j == b[p]+p*(l+h), "parametrización", x, y)
                    for q in PRIMES:
                        if q != p:
                            c = (b[q]-b[p])*pow(p, -1, q)
                            check(((l+h-c) % q == 0) == ((x+y**j-b[q]) % q == 0),
                                  "signo de la fase", p, q, x, y)
        for profile in product(*options):
            pairs = set()
            count["perfiles"] += 1
            for y in range(1, Y+1):
                hits = [p for p, a in zip(PRIMES, profile) if y % p == a]
                for pair in combinations(hits, 2):
                    check(pair not in pairs, "pareja repetida", x, pair)
                    pairs.add(pair)
                for tri in combinations(hits, 3):
                    z = x+y**j
                    if Y**j < z <= limit:
                        check(triples[tri][0] == z, "origen de la terna", tri)
                        measured += triples[tri][1]
                        count["ternas"] += 1
    measured /= j**len(PRIMES)
    check(measured == predicted, "peso en (15) antes de dividir por X", j,
          centre, shifted, measured, predicted)
    if Y**j < centre <= limit:
        check(measured > 0, "control no vacío", j, centre)


def row_variance(count):
    # Una fila donde una posición puede tener varios compañeros, pero cada
    # compañero tiene un solo impacto. t = 1/2 y los pesos pueden tener signo.
    row = list(range(1, 34, 5))
    rest = (7, 11, 13, 17, 19, 23)
    assigned = {q: z % q for q, z in zip(rest, [1, 6, 6, 6, 21, 31])}
    windows = [row[i:k] for i in range(len(row)+1) for k in range(i, len(row)+1)]
    levels = (len(row)-1).bit_length()+1
    for fixed_size in range(4):
        for fixed in combinations(rest, fixed_size):
            free = [q for q in rest if q not in fixed]
            masks = list(product((0, 1), repeat=len(free)))
            for signed in (False, True):
                def weight(y, q):
                    return (-1 if signed and (q+y) % 3 else 1)*int(y % q == assigned[q])
                maxima = [0]*len(masks)
                total = sum(weight(y, q)**2 for y in row for q in free)
                for window in windows:
                    direct = []
                    full = sum(weight(y, q) for y in window for q in rest)
                    drift = sum(weight(y, q) for y in window for q in fixed)
                    for i, mask in enumerate(masks):
                        kept = set(fixed) | {q for q, yes in zip(free, mask) if yes}
                        fluct = 2*sum(weight(y, q) for y in window for q in kept)-full-drift
                        direct.append(fluct)
                        maxima[i] = max(maxima[i], abs(fluct))
                    expected = sum(weight(y, q)**2 for y in window for q in free)
                    check(sum(direct) == 0 and sum(x*x for x in direct) == len(masks)*expected,
                          "varianza de compañeros", fixed, window, signed)
                    count["intervalos"] += 1
                check(sum(x*x for x in maxima) <= len(masks)*2*levels**2*total,
                      "máximo diádico", fixed, signed)


def thinning(count):
    # Comprobación racional con sucesos buenos que dependen del grado.
    for d in range(3, 41):
        for cutoff in range(3, d):
            check(F(d*d, cutoff*comb(d-1, 2)) <=
                  F(2*(cutoff+1)**2, cutoff**2*(cutoff-1)), "cola (6)", d, cutoff)
        check(d*comb(d-1, 2) == 3*comb(d, 3), "peso", d)
        check((d-2)*d**5 >= 36*comb(d, 3)**2, "pago cuadrático", d)
        check(4*(d//3)**2 >= d-2, "empaquetado", d)
        for t in (F(1, 2), F(1, 5), F(1, 13)):
            prob = {k: comb(d-3, k-3)*t**(k-3)*(1-t)**(d-k)
                    for k in range(3, d+1)}
            check(sum(prob.values()) == 1 and
                  sum(k*w for k, w in prob.items()) == 3+t*(d-3),
                  "media condicionada", d, t)
            check(1-prob[3] <= (d-3)*t, "cuarto acierto", d, t)
            for good in (list(prob), [k for k in prob if k % 3],
                         [k for k in prob if k >= d-2]):
                if not good:
                    continue
                mass = sum(prob[k] for k in good)
                mean = sum(k*prob[k] for k in good)/mass
                tangent = F(0)
                for k in good:
                    u = k/mean
                    line = 1-F(5, 2)*(u-1)
                    check(line <= 0 or line**2*u**5 <= 1, "tangente de Jensen", u)
                    tangent += line*prob[k]
                check(tangent == mass and mean*mass <= 3+t*d,
                      "descarte en Jensen", d, t, good)
                count["Jensen"] += 1


def phases(count):
    for p in PRIMES:
        roots = Counter(y*y % p for y in range(p))
        chi = [(0 if z == 0 else 1 if pow(z, (p-1)//2, p) == 1 else -1)
               for z in range(p)]
        for z in range(p):
            check(1+chi[z] == roots[z], "símbolo cuadrático", p, z)
            # Ortogonalidad en la inversión para fases de Gauss conjugadas.
            inverse = sum(p*int((z-y*y) % p == 0)-1 for y in range(p))
            check(inverse == p*chi[z], "inversión", p, z)
            corr = sum(chi[y]*chi[(y+z) % p] for y in range(p))
            check(corr == p*int(z == 0)-1, "módulo de Gauss", p, z)
        for ell in (3, p-1):
            # Se enumeran los dos coeficientes tras la eliminación en el cuerpo.
            degree = [sum((a+t*b) % p == 0 for t in range(1, ell+1))
                      for a, b in product(range(p), repeat=2)]
            check(sum(degree) == ell*p and sum(d*d for d in degree if d > 2) == ell**2,
                  "cola sobre el cuerpo", p, ell)
    for p, q in combinations(PRIMES, 2):
        check(p*q > Y, "longitud de fila")
        for a, b in product(range(p), range(q)):
            hits = sum(y*y % p == a and y*y % q == b for y in range(1, p*q))
            check(hits <= 4, "aciertos sobre cuadrados", p, q, a, b)
            count["parejas de clases"] += 1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="fuerza una cota falsa en una fibra doble")
    args = parser.parse_args()
    count = Counter()
    powers()
    fibers(args.self_test, count)
    check(prod(PRIMES[:3]) > N and 2*Y**2 < N, "dimensiones finitas")
    for j in (1, 2):
        for centre in (Y**j, Y**j+1, N-Y**j, N-Y**j+1):
            for shifted in (False, True):
                transport(j, centre, shifted, count)
    row_variance(count)
    thinning(count)
    phases(count)
    print("CONTROL_OK", dict(count))


if __name__ == "__main__":
    main()
