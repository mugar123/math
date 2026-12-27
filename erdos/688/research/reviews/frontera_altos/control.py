"""B-169. Controles finitos independientes con enteros y fracciones."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


@cache
def prime(x):
    return x >= 2 and all(x % y for y in range(2, isqrt(x) + 1))


@cache
def B(d, x):
    return sum((Q(1, j) for j in range(1, x + 1) if gcd(j, d) == 1), Q(0))


def harmonic(stats):
    # La contribución del determinante w es un incremento de B_d.
    for d in (1, 4, 17, 30, 60, 2**15 * 3**7 * 29, 101 * 103 * 179,
              prod(p for p in range(2, 140) if prime(p))):
        all_primes = allowed = Q(1)
        for x in range(1, 181):
            if prime(x):
                all_primes *= Q(x, x - 1)
                if d % x:
                    allowed *= Q(x, x - 1)
            check(B(1, x)*allowed <= B(d, x)*all_primes and B(d, x) <= allowed,
                  "productos truncados", x, d)
            low = isqrt(x)
            omitted = prod(Q(p, p - 1) for p in range(low + 1, x + 1)
                           if prime(p) and d % p == 0)
            check(B(d, x)*B(1, low)*omitted <= B(d, low)*all_primes,
                  "comparación a la raíz", x, d)
            stats["productos"] += 1
        for L in (1, 2, 6, 15, 77):
            ratio = Q(1)
            small = sum(Q(1, w)/B(d, L) for w in range(1, L + 1) if gcd(w, d) == 1)
            check(small == 1, "primer tramo", L, d)
            for w in range(L + 1, 181):
                old, new = B(d, w - 1), B(d, w)
                term = Q(int(gcd(w, d) == 1), w)/new
                check(term == (new-old)/new <= 2*(new-old)/(new+old), "incremento", w, d)
                ratio *= new/old
                check(ratio == new/B(d, L), "producto telescópico", w, d)
                stats["incrementos"] += 1


def indicator(n, t, pairs, stats):
    # j es un levantamiento entero, incluso al atravesar cero.
    a, b = t.numerator, t.denominator
    bins = [[] for _ in range(8)]
    for x in range(1, (n + 7)//8 + 1):
        bins[8*(a*x % b)//b].append(x)
    Y = max(bins, key=len)[:(n+63)//64]
    m = len(Y)
    check(m == (n+63)//64, "tamaño del sector", n, t)
    for p, j in pairs:
        phases = [j*x - p*((a*x)//b) for x in Y]
        check(4*(max(phases)-min(phases)) <= p, "proyección sobre el cuarto de círculo", p, j)
        stats["fases"] += 1
    mass = sum(Q(n, p*p) for p, _ in pairs)
    quotient = Q(0)
    for p in {p for p, _ in pairs}:
        rows = Counter(x % p for x in Y)
        energy = p*sum(z*z for z in rows.values()) - m*m
        direct = sum((p*rows[z]-m)**2 for z in range(p))
        check(p*energy == direct, "normalización de (4)", p)
        quotient += Q(energy, p*p*m)
    check(quotient >= mass*m/(2*n) >= mass/128, "indicador y masa", n, t)
    stats["indicadores"] += 1
    return mass


def determinants(n, t, L, pairs, stats):
    a, b = t.numerator, t.denominator
    root = isqrt(n)
    # Hueco circular mínimo en los múltiplos de t.
    points = sorted((i*a % b, i) for i in range(root + 1))
    gap, c, f = min((y-x, i, j) for (x, i), (y, j) in
                    zip(points, points[1:]+[(points[0][0]+b, points[0][1])]))
    d = f-c
    h, rem = divmod(d*a-gap, b)
    check(d and not rem and (root+1)*gap <= b, "hueco circular", t, n)
    g = gcd(h, d) if d > 0 else -gcd(h, d)
    h, d = h//g, d//g
    e = d*a-h*b
    lam = max(d*b, n*abs(e))
    check(0 < d <= root and gcd(d, h) == 1 and lam*lam <= n*b*b, "aproximación", n, t)
    groups = defaultdict(list)
    for p, j in pairs:
        # P=s√n exactamente, sin redondear a la raíz entera.
        s = L
        while p*p > 4*s*s*n:
            s *= 2
        v = d*j-h*p
        check(s*s*n < p*p and 0 < v*v*n*b*b <= 16*lam*lam*s*s
              and gcd(d, v) == 1 and (b*v-p*e)**2*n <= 4*d*d*s*s*b*b,
              "determinante o intervalo", n, t, d, p, j)
        groups[s, v].append(p)
        stats["positivos" if v > 0 else "negativos"] += 1
    cost = Counter()
    for (s, v), ps in groups.items():
        # N=ceil(4P/λ)+2. Tanto e como λ llevan el factor b.
        N = isqrt(((4*s*b)**2*n - 1)//(lam*lam)) + 3
        check((N-3)**2*lam*lam < (4*s*b)**2*n <= (N-2)**2*lam*lam,
              "techo de la progresión", n, s)
        width = max(ps)-min(ps)
        check(len(set(ps)) == len(ps) and len({p % d for p in ps}) == 1
              and (width*lam)**2 <= (4*d*s*b)**2*n and width < N*d
              and max(2*L, abs(v)) <= N < min(ps)**2 and (N*lam)**2 <= (7*s*b)**2*n,
              "progresión reducida", n, t, s, v)
        check(len(ps)*B(d, isqrt(N)) <= 14*N, "criba con denominador truncado", n, s, v)
        cost[v] += Q(1, s)
        stats["corta" if lam > d*b else "larga"] += 1
        stats["empates"] += d*b == n*abs(e)
    for v, value in cost.items():
        check((v*b*value)**2*n <= (8*lam)**2, "suma diádica", n, v)


def arcs(n, L, H, stats):
    ps = [p for p in range(2, n+1) if L*L*n < p*p <= H*H*n and prime(p)]
    atoms = sorted((Q(j, p), p, j) for p in ps for j in range(1, p))
    check(bool(atoms), "franja vacía en el ensayo", n, L, H)
    # El máximo se alcanza cuando una frecuencia toca el borde izquierdo.
    circle = atoms + [(r+1, p, j+p) for r, p, j in atoms]
    best = Q(-1)
    right = 0
    for left, (r, _, _) in enumerate(atoms):
        t = r+Q(1, n)
        while right < len(circle) and circle[right][0] <= r+Q(2, n):
            right += 1
        pairs = [(p, j) for _, p, j in circle[left:right]]
        a, b = t.numerator, t.denominator
        expected = [(p, j) for p in ps for j in range(p*a//b - 1, p*a//b + 2)
                    if j % p and abs(j*b-p*a)*n <= b*p]
        check(sorted(pairs) == expected, "barrido circular", n, t)
        stats["bordes_dobles"] += circle[right-1][0] == r+Q(2, n)
        stats["dobles"] += len({p for p, j in pairs}) < len(pairs)
        stats["envueltos"] += any(j > p for p, j in pairs)
        determinants(n, t, L, pairs, stats)
        mass = sum(Q(n, p*p) for p, _ in pairs)
        if mass > best:
            best, top = mass, (t, pairs)
        stats["arcos"] += 1
    check(indicator(n, *top, stats) == best, "peso máximo", n)


def local(forms, q, stats):
    # Número de direcciones distintas por determinantes nulos módulo q.
    leaders = []
    for u, v in forms:
        check(u % q or v % q, "forma nula localmente", q, u, v)
        if all((u*s-r*v) % q for r, s in leaders):
            leaders.append((u, v))
    zeros = {((v*a) % q, (-u*a) % q) for u, v in forms for a in range(q)}
    good = q*q-len(zeros)
    if q <= 47:
        direct = sum(all((u*d+v*k) % q for u, v in forms) for d, k in product(range(q), repeat=2))
        check(good == direct, "enumeración de todo el plano", q)
        stats["planos"] += 1
    check(good == q*q-1-(q-1)*len(leaders), "factor local", q, good)
    if len(leaders) != len(forms):
        stats["coincidencias"] += 1
    else:
        stats["separaciones"] += 1
    return good


def powers(mutate, stats):
    cases = (((1, 1), (2, 1)), ((1, 1), (3, 1)), ((1, 1), (2, 1), (3, 2)))
    for forms in cases:
        for q in (2, 3, 5, 7):
            good = local(forms, q, stats)
            stats["obstrucciones"] += not good
            for exponent in (2, 3):
                modulus = q**exponent
                # La mutación confunde valor no nulo con unidad módulo q^e.
                count = sum(all((u*d+v*k) % (modulus if mutate else q) for u, v in forms)
                            for d, k in product(range(modulus), repeat=2))
                expected = good*q**(2*exponent-2)
                check(count == expected, "unidades módulo", modulus, "obtenidas", count,
                      "esperadas", expected)
                stats["potencias"] += 1


def admissible(M, U, stats):
    forms = [(u, v) for u in range(M, U+1) for v in range(1, u+1) if gcd(u, v) == 1]
    rules = {}
    chances = defaultdict(dict)
    for q in range(2, U*U + 1):
        if not prime(q):
            continue
        choices = [r for r in range(q) if all((u*r+v) % q for u, v in forms if (2*u)**4 <= q)]
        excluded = q-len(choices)
        check(16*excluded**2 <= q and len(choices) >= 2, "residuos protegidos", q)
        stats["protegidos"] += excluded
        rules[q] = choices
        for u, v in forms:
            chance = Q(sum((u*r+v) % q != 0 for r in choices), len(choices))
            check(chance >= 1-Q(1, len(choices)) and (q < (2*u)**4 or chance == 1),
                  "probabilidad de supervivencia", q, u, v)
            chances[u, v][q] = chance
    # Evaluar cada rama con su esperanza futura exacta.
    lower = sum(Q(1, u*u)*prod(chances[u, v].values()) for u, v in forms)
    first = lower
    for q, choices in rules.items():
        costs = {(u, v): Q(1, u*u)*prod(p for r, p in chances[u, v].items() if r > q)
                 for u, v in forms}
        values = [(sum(val for (u, v), val in costs.items() if (u*r+v) % q), r)
                  for r in choices]
        check(sum(v for v, r in values) == lower*len(choices), "esperanza condicional", q)
        lower, witness = max(values)
        forms = [(u, v) for u, v in forms if (u*witness+v) % q]
    check(lower == sum(Q(1, u*u) for u, v in forms) >= first > 0, "peso conservado", M, U)
    check(all(u*s-r*v for (u, v), (r, s) in combinations(forms, 2)), "proporcionalidad")
    for q in (*rules, next(p for p in range(U*U+1, 2*U*U+1) if prime(p))):
        good = local(forms, q, stats)
        check(good > 0, "admisibilidad", q)
        if q > U*U:
            check(good == q*q-1-(q-1)*len(forms), "direcciones distintas", q)
    stats["formas"] += len(forms)
    return forms


def frequencies(d, k, forms):
    check(d > 1 and gcd(d, k) == 1, "par de la caja", d, k)
    h = (-pow(k, -1, d)) % d
    pairs = []
    for u, v in forms:
        p = u*d+v*k
        j, rem = divmod(h*p+v, d)
        check(prime(p) and rem == 0 and 1 <= j < p and d*j-h*p == v, "frecuencia prima", p)
        pairs.append((p, j))
    check(len(set(p for p, _ in pairs)) == len(pairs), "primos repetidos")
    return Q(h, d), pairs


def boxes(stats):
    for M, U, X in ((2, 5, 18), (2, 6, 48), (3, 7, 120)):
        forms = admissible(M, U, stats)
        solutions = [(d, k) for d in range(X, 2*X+1) for k in range((X+99)//100, X//2+1)
                     if all(prime(u*d+v*k) for u, v in forms)]
        check(bool(solutions), "sin testigo en caja finita", M, U, X)
        d, k = solutions[0]
        t, pairs = frequencies(d, k, forms)
        for n in range((X-1)**2+1, X*X+1):
            check(all(M*M*n < p*p <= 25*U*U*n and p <= n and 0 < Q(j, p)-t <= Q(1, n)
                      for p, j in pairs), "caja ancha", n)
            check(indicator(n, t, pairs, stats) >= sum(Q(1, 25*u*u) for u, _ in forms),
                  "peso de la caja", n)
            stats["anchas"] += 1
    # Ensayo con pares protegidos no vacíos a varios niveles.
    admissible(1, 16, stats)
    # Franja estrecha L=2, H=5/2, δ=1/8, A=4. Desplazar el centro es esencial.
    d, k = 6, 595
    original, pairs = frequencies(d, k, [(i, 1) for i in range(1, 5)])
    t = Q(pairs[0][1], pairs[0][0])
    for n in (265**2-1, 265**2, 265**2+1):
        check((32*d)**2 <= n <= (64*d)**2 and 17**2*n <= (8*k)**2 <= 18**2*n,
              "dimensiones de la caja estrecha", n)
        check(all(4*n < p*p <= Q(25*n, 4) and Q(j, p)-original > Q(1, n)
                  and abs(Q(j, p)-t) < Q(1, n) for p, j in pairs),
              "desplazamiento del centro", n)
        check(indicator(n, t, pairs, stats) >= Q(1, 4), "masa de la progresión", n)
        stats["estrechas"] += 1


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    stats = Counter()
    powers(bool(sys.argv[1:]), stats)
    harmonic(stats)
    for n in (17, 25, 26, 49, 67, 81):
        arcs(n, 1, isqrt(n)+1, stats)
        arcs(n, 2, 3, stats)
    boxes(stats)
    for key in ("positivos", "negativos", "corta", "larga", "empates", "dobles", "envueltos",
                "bordes_dobles", "obstrucciones", "coincidencias", "separaciones", "protegidos"):
        check(stats[key] > 0, "falta un caso", key)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in sorted(stats.items())))


if __name__ == "__main__":
    main()
