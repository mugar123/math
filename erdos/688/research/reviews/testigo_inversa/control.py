"""B-174. Controles racionales del testigo y una variante de la comparación."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import factorial, isqrt, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def mass(primes):
    return sum((Q(1, p) for p in primes), Q())


def psi(d, variant=False):
    if d == 0:
        return Q()
    value = Q(1, d)
    if variant and d >= 3:
        value += Q(1, 3*d*(d-2))
    return value


def witness_law(law, labels):
    # La ley contiene conjuntos de aciertos con sus probabilidades.
    a = sum((prob for hits, prob in law if hits), Q())
    m = {p: sum((prob for hits, prob in law if p in hits), Q()) for p in labels}
    b = sum(m.values())
    r = {p: sum((prob/len(hits) for hits, prob in law if p in hits), Q())
         for p in labels}
    h = {p: m[p]-r[p] for p in labels}
    check(sum(r.values()) == a and sum(h.values()) == b-a, "normalización")
    first = a*a-sum(v*v for v in r.values())
    chi = first+a*(b-a)+sum(v*v for v in h.values())
    check(chi == a*b+sum(m[p]*(2*h[p]-m[p]) for p in labels), "cuadrados")
    extra = Q()
    for hits, prob in law:
        d = len(hits)
        if d >= 3:
            z = b-2*sum(m[p] for p in hits)/d
            check(0 <= z <= b, "dos etiquetas excluidas")
            extra += prob*(d-1)*(1-z/(d-2))/3
    return a, b, m, r, first, chi, extra


def test_positions(alter):
    # Solo se paga la pérdida de los primeros y el número de no primeros.
    labels = (0, 1, 2)
    a, b, m, r, _, chi, _ = witness_law(
        [((), Q(7, 8)), (labels, Q(1, 8))], labels)
    beta = Q(1, 2)
    cost = sum(max(0, sum(flags)-1)*3**(3-sum(flags))
               for flags in product(range(2), repeat=3)) * Q(1, 64)
    check((a, b, r[0], chi, cost) == (Q(1, 8), Q(3, 8), Q(1, 24), Q(1, 16), Q(11, 64)),
          "ejemplo de tres etiquetas")
    check(m[0]/b != r[0], "cociente de medias")
    target = chi/(2*beta*beta)
    if alter:
        check(cost <= target, "cobro puntual sin reposición", cost, target)
    check(cost > target, "la obstrucción desapareció")

    # Todas las leyes de cuatro átomos equiprobables sobre cuatro etiquetas.
    labels = tuple(range(4))
    atoms = [tuple(p for p in labels if mask >> p & 1) for mask in range(16)]
    count = failures = 0
    for sets in combinations_with_replacement(atoms, 4):
        law = [(hits, Q(1, 4)) for hits in sets]
        a, b, m, r, first, chi, extra = witness_law(law, labels)
        w = b-a
        check(3*extra >= min(1-3*a, b-2*a)*w, "variante puntual", sets)
        for beta in (Q(1, 4), Q(1, 2), Q(2, 3), Q(1)):
            # Incluir sin acertar completa cada marginal hasta beta si hace falta.
            prob = [v/max(beta, v) for v in m.values()]
            cost = sum(prob)-1+prod(1-t for t in prob)
            scaled = 2*beta**2*cost
            check(scaled <= first+2*beta*w, "reponer no primeros", sets, beta)
            check(scaled <= chi+min(b, 2*beta-a)*w, "dos presupuestos", sets, beta)
            check(scaled <= chi+extra+(2*beta-min(Q(1, 3), 2*beta/3))*w,
                  "nueva comparación", sets, beta)
            failures += int(scaled > chi)
            count += 1
    check(failures > 0, "falta un caso que distinga el cobro puntual")
    return count, failures


N = 933
P = tuple(p for p in range(2, isqrt(N)+1)
          if p**100 > N**37 and p**200 <= N**99
          and all(p % q for q in range(2, isqrt(p)+1)))
I = range(1, N+1)
M = {p: 2*p//3 for p in P}
LEFT, RIGHT = (13, 17, 13), (17, 13, 17)


def stress():
    # Leyes de grados sin imponer una geometría, al dar a Z su tope b.
    count = 0
    for d in (3, 4, 5, 6, 9, 22, 100):
        check(psi(d, True) <= psi(d-1, True), "monotonía", d)
        for i, j, k in combinations_with_replacement(range(13), 3):
            p1, p2, pd = Q(i, 12), Q(j-i, 12), Q(k-j, 12)
            a, b = p1+p2+pd, p1+2*p2+d*pd
            lower = pd*(d-1)*(1-b/(d-2))
            check(lower >= min(1-3*a, b-2*a)*(b-a), "picos y frontera", d, i, j, k)
            count += 1
    return count


def profile(classes):
    return {x: tuple(p for p in classes if x % p == classes[p]) for x in I}


def word(center):
    # Cada casilla sigue pesando 1/9, aunque se borren repeticiones diagonales.
    F = {}
    deleted = {p: {} for p in P}
    for x in I:
        pairs = [(p, q) for p, q in product(LEFT, RIGHT)
                 if p != q and (x-center) % p == (x-center) % q == 0]
        if pairs:
            F[x] = Q(sum(p*q for p, q in pairs), 9)
            for l in P:
                deleted[l][x] = Q(sum(p*q for p, q in pairs if l not in (p, q)), 9)
    check(F and all(v == Q(5*13*17, 9) for v in F.values()), "multiplicidad")
    return F, deleted


def queries(classes, hits, deleted, variant):
    # Construcción de la matriz por cada (l,z), incluidos los residuos ausentes.
    t = mass(classes)
    error = {}
    weights = {p: 1/(t*p) for p in classes}
    Y = {x: len(A)*(len(A)-1)*psi(len(A), variant) for x, A in hits.items() if A}
    for l in P:
        matrix = Counter()
        for x, A in hits.items():
            for p, q in permutations(A, 2):
                if l != p and l != q:
                    matrix[x % l, p, q] += p*q*l*psi(len(A), variant)/N
        for z in range(l):
            mu = sum((weights[p]*weights[q]*matrix[z, p, q]
                      for p, q in product(classes, repeat=2)), Q())
            exact = sum((Y[x]*(1-Q(2*(l in hits[x]), len(hits[x]))) for x in Y
                         if x % l == z), Q())*l/N
            check(t*t*mu == exact, "media exacta de H", l, z, classes)
            empirical = sum((v*psi(len(hits[x]), variant) for x, v in deleted[l].items()
                             if x % l == z), Q())*l/N
            error[l, z] = t*t*empirical-exact
    return Y, error


def compare(classes, hits, F, deleted, variant):
    records = {S: queries(c, hits[S], deleted, variant) for S, c in classes.items()}
    lhs = {}
    gap = {}
    for A, B in product(classes, repeat=2):
        H, J = hits[A], hits[B]
        t, u = mass(A), mass(B)
        Y, errors = records[A]
        measured = sum((errors[p, z]/p for p, z in classes[B].items()), Q())
        # Se cuenta aparte la diagonal de clases realmente comunes.
        c = {x: len(set(H[x]) & set(J[x])) for x in I if H[x] and J[x]}
        yz = sum((Y[x]*(len(J[x])-Q(2*c.get(x, 0), len(H[x]))) for x in Y), Q())/N
        query = sum((v*psi(len(H[x]), variant)*(len(J[x])-2) for x, v in F.items()), Q())/N
        check(yz+measured == t*t*query, "suma de consultas", A, B)
        crt = Q(sum(len(H[x])*len(J[x]) for x in I)-sum(c.values()), N)
        diag = sum(Q(1, p*p) for p in A & B)
        check(abs(crt-t*u+diag) <= Q(len(A)*len(B)-len(A & B), N), "diagonal CRT")
        ref = sum((v*psi(len(H[x]), variant)*(len(H[x])-2) for x, v in F.items()), Q())/N
        correction = sum((Y[x]*(len(H[x])-2) for x in Y), Q())/N
        lhs[A, B] = yz-correction
        gap[A, B] = (lhs[A, B]+measured+correction)/t**2-ref
        if not variant:
            inv = sum((v/len(H[x]) for x, v in F.items()), Q())/N
            gap[A, B] = yz+measured+2*t*t*inv-t*u*sum(F.values())/N
    for A, B in product(classes, repeat=2):
        value = gap[A, B]+gap[B, A]
        check(value >= 0, "comparación simétrica", A, B, variant)
        if not variant:
            t, u = mass(A), mass(B)
            exact = sum(v*(t*len(hits[B][x])-u*len(hits[A][x]))**2
                        /(len(hits[A][x])*len(hits[B][x])) for x, v in F.items())/N
            check(exact == value, "cuadrado de las masas")
    return lhs


def conditional(classes):
    weights = {S: prod(M[p] if p in S else p-M[p] for p in P) for S in classes}
    prob = {S: Q(w, sum(weights.values())) for S, w in weights.items()}
    rho = {p: sum((prob[S] for S in classes if p in S), Q()) for p in P}
    # Cota superior racional de la exponencial para comprobar (D).
    h = 2*sum((rho[p]-Q(M[p], p))**2 for p in P)
    check(h < 10, "dominio de la serie")
    upper = sum(h**j/factorial(j) for j in range(24))+h**24/factorial(24)/(1-h/25)
    check(upper*sum(weights.values()) <= prod(P), "condicionamiento")
    return prob, rho


def check_cell(center, kind):
    F, deleted = word(center)
    classes = {}
    for mask in range(8):
        S = frozenset((13, 17, *(p for i, p in enumerate(P[2:]) if mask >> i & 1)))
        if kind == 1 and len(S) != 3:
            continue
        if kind == 2 and (29 in S or len(S) == 2):
            continue
        classes[S] = {p: (center+(0 if p < 19 or len(S) == 5 else mask % 3)) % p for p in S}
    hits = {S: profile(c) for S, c in classes.items()}
    prob, rho = conditional(classes)
    trials = 0
    # Se aplica cada permutación a I entero. Dos posiciones congruentes para p
    # siempre reciben la misma clase, aunque pueda cambiar su condición de testigo.
    freq = Counter()
    for S, c in classes.items():
        degree = {x: len(H) for x, H in hits[S].items()}
        check(any(d == 0 for d in degree.values()), "falta un grado nulo")
        count = Counter()
        for order in permutations(sorted(S)):
            occupied = set()
            for p in order:
                row = set(range((c[p]-1) % p+1, N+1, p))
                for x in row-occupied:
                    count[p, x] += 1
                occupied |= row
            trials += 1
        for x, A in hits[S].items():
            for p in A:
                check(count[p, x]*degree[x] == factorial(len(S)), "testigo por copia")
                freq[p, x] += prob[S]*count[p, x]/factorial(len(S))
    values = {}
    cert = [Q(), Q()]
    for x in I:
        law = [(hits[S][x], prob[S]) for S in classes]
        a, b, m, r, first, chi, extra = witness_law(law, P)
        check(all(r[p] == freq[p, x] for p in P), "posición y permutación", x)
        values[x] = a, b, m, r, first
        cert[0] += chi/N
        cert[1] += (chi+extra)/N
    pair = sum(prob[A]*prob[B]*sum(len(hits[A][x])*len(hits[B][x])-
                                  len(set(hits[A][x]) & set(hits[B][x])) for x in I)
               for A, B in product(classes, repeat=2))/N
    own = sum(prob[A]*sum(len(H)*(len(H)-1) for H in hits[A].values())
              for A in classes)/N
    W = sum(b-a for a, b, *_ in values.values())/N
    for variant in (False, True):
        lhs = compare(classes, hits, F, deleted, variant)
        val = sum(prob[A]*prob[B]*lhs[A, B] for A, B in product(classes, repeat=2))
        check(cert[variant]-2*W == pair-own-val, "balance con errores finitos", variant)
    plans = 0
    for beta in (Q(1, 3), Q(2, 3), rho[19]):
        good = [p for p in P if rho[p] >= beta]
        bad = [p for p in P if rho[p] < beta]
        check(beta > 0, "umbral nulo")
        options = {}
        for p in good:
            choices = Counter()
            for S, c in classes.items():
                if p in S:
                    choices[c[p]] += prob[S]/rho[p]
            options[p] = choices
            if len(choices) > 1:
                z = next(iter(choices))
                x = z or p
                chance = choices[z]
                both = sum(v for r, v in choices.items() if r == x % p == (x+p) % p)
                check(both == chance > chance**2, "independencia indebida entre posiciones")
        cost = full = joined = Q()
        for result in product(*(options[p] for p in good)):
            weight = prod(options[p][z] for p, z in zip(good, result))
            chosen = dict(zip(good, result))
            cost += weight*sum(max(len(H)-1, 0) for H in profile(chosen).values())
            chosen.update(dict.fromkeys(bad, 0))
            full += weight*sum(max(len(H)-1, 0) for H in profile(chosen).values())
            joined += weight
            plans += 1
        check(joined == 1 and 0 <= full-cost <= N*mass(bad)+len(bad), "coste excepcional")
        separate = Q()
        for a, b, m, r, first in values.values():
            probs = [m[p]/rho[p] for p in good]
            loss = sum(probs)-1+prod(1-t for t in probs)
            separate += loss
            check(2*beta**2*loss <= 2*beta*(b-a)+first, "primeros y restantes")
        check(cost == separate, "clases únicas para todas las posiciones")
    return trials, plans, len(classes)**2


def fill():
    menus = {p: tuple((j+1) % p for j in range(M[p])) for p in P}
    # Las marcas y sus clases se deciden con todos los menús ya fijados.
    cases = 0
    for rest in ((13, 17), (17, 19), (23, 29), ()):
        fixed = {p: menus[p][sum(menus[q][-1] for q in P) % M[p]] for p in P if p not in rest}
        holes = spread = Q()
        for x, active in profile(fixed).items():
            v = [Q(x % p in menus[p], M[p]) for p in rest]
            spread += (sum(v)-mass(rest))**2
            if not active:
                holes += prod(1-t for t in v)
        k = len(rest)
        bound = sum((Q(1, p)+Q(1, N))/M[p] for p in rest)+(k*(k-1)+2*k*mass(rest))/N
        check(spread/N <= bound, "error del relleno")
        direct = []
        for vals in product(*(menus[p] for p in rest)):
            direct.append(sum(not H for H in profile(fixed | dict(zip(rest, vals))).values()))
        check(sum(direct) == len(direct)*holes, "evitación condicional")
        cases += len(direct)
    return cases


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    check(P == (13, 17, 19, 23, 29), "banda exacta")
    positions, failures = test_positions(args.self_test)
    totals = [0, 0, 0]
    for center, kind in product((1, N, 0), range(3)):
        for i, value in enumerate(check_cell(center, kind)):
            totals[i] += value
    print(f"CONTROL_OK leyes={positions} fallos_puntuales={failures} celdas=9 "
          f"permutaciones={totals[0]} asignaciones={totals[1]} pares={totals[2]} "
          f"rellenos={fill()} picos={stress()}")


if __name__ == "__main__":
    main()
