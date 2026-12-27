#!/usr/bin/env python3
"""B-332. Contrastes enteros de las fórmulas, sin búsqueda de coberturas."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod


class Violation(ValueError):
    pass


def require(ok, label):
    if not ok:
        raise Violation(label)


def logarithm(x):
    z = (x - 1) / (x + 1)
    require(0 < z < F(1, 2), "dominio")
    a = sum(2 * z ** j / j for j in range(1, 81, 2))
    return a, a + 2 * z ** 81 / (81 * (1-z*z))


def dilog(x):
    require(0 < x <= F(1, 2), "serie")
    a = sum(x**j / (j*j) for j in range(1, 66))
    return a, a + x**66 / (66*66*(1-x))


def target(fault):
    a, b = logarithm(F(25, 9))
    c, d = logarithm(F(25, 18))
    u, v = dilog(F(9, 25))
    j, k = dilog(F(1, 2))
    low = a*c + u - k
    high = b*d + v - j
    if fault == "orientación":
        low -= c*c/2
    require(F("0.15233433071") < low < high < F("0.15233433073"), "orientación")
    require(F("0.02165124753") < a-1 < b-1 < F("0.02165124754"), "capacidad")
    require(F("0.00077559799") < low-7*(b-1) < high-7*(a-1) < F("0.00077559801"), "margen")
    require(F("0.14212979") < (a-1)/high < (b-1)/low < F("0.14212980"), "completo")
    require(F("0.20063256") < (a-1)/(d*d) < (b-1)/(c*c) < F("0.20063257"), "bajo")
    require(sum(F(1, factorial(i)) for i in range(9))*36790 > 100000, "extremo")
    return int(10**12*low), int(10**12*(low-7*(b-1)))


def exponents(fault):
    u, v, b, t, h, k, d = 36790, 36795, 36800, 29600, 99900, 10500, 26000
    beta = (b-100000)//2
    s = b+beta
    if fault == "dispersión":
        t -= 1500
    triple = 4*b-h-t
    quad = 2*(b-v) + 2*(b-t) + 4*b-h
    require(triple <= 17700 and quad < 61800 < 100000-v, "dispersión")
    deg = 100000-u-v
    require(b+triple < 61800 and max(deg, triple) + beta <= -5180, "incidencias")
    require(2*b-h < 0 and 3*v > 100000 and beta+v > 0, "franjas")
    require(2*s-t < 0 and s == 5200 and 3*s < b, "muestra")
    bad3 = 2*b + 2*k + 3*s - h
    bad2 = b + k + d + 2*beta
    require(max(bad3, bad2) < 10350 < b-(100000-2*v), "filtros")
    require(k+t < d+v and 2*k < u, "alturas")
    center = u+2*v-100000
    require(4*s+2*k-center < b and s-center < 0, "repeticiones")
    require(2*s-199*(k-3*b+100000) <= -9500, "colas")
    return triple, quad, deg+beta, bad3, bad2


def local(fault):
    count = 0
    for r in range(21):
        for d in range(21):
            for cross in range(r*d+1):
                mass = r*(r-1) + cross
                if fault == "cargo":
                    mass += cross
                cost = max(r+d-1, 0)
                require(mass <= r*cost, "cargo")
                debit = F(mass, r) if r else 0
                require(mass - max(0, r-7)*debit <= 7*debit <= 7*cost, "escala")
                count += 1
    return count


def shifts(fault):
    primes = (5, 7, 11, 13)
    # Pesos triangulares enteros de la diferencia y de la suma.
    b, h = 2, 43
    start = (1, 6, 9, 11)
    weights = [0]*4
    for i, j in product(range(1, b+1), repeat=2):
        weights[i+j-1] += 1
    count, denom = 0, 60
    laws = {}
    for q in primes:
        w = [F(q*(weights[r] if r < 4 else 0), b*b) for r in range(q)]
        require(sum(w) == q and max(w) <= denom, "ley")
        laws[q] = w
    for size in range(1, 5):
        for family in combinations(range(4), size):
            def profile(t):
                return prod(laws[primes[i]][(start[i]+t) % primes[i]] for i in family)
            counts = {t:h-abs(t) for t in range(1-h, h)}
            if fault == "triángulo":
                counts[0] = 0
            require(sum(counts.values()) == h*h, "triángulo")
            a = sum(w*profile(t) for t, w in counts.items())
            ref = sum(profile(i-j) for i in range(h) for j in range(h))
            require(a == ref, "traslado")
            if size == 2:
                p, q = (primes[i] for i in family)
                require(abs(a-h*h) <= p*q*h, "dos módulos")
            count += 1
    return count


def frequency(fault):
    q, l = 5, 7
    pairs = list(combinations((11, 13, 17), 2))
    ctr = [0, 0, 0]
    for m, r in pairs:
        pp = (q, l, m, r)
        a = prod(pp)
        for i in range(a):
            j = i if 2*i <= a else i-a
            modes = [(j * pow(a//p, -1, p)) % p for p in pp]
            require((sum(x*(a//p) for x, p in zip(modes, pp)) - j) % a == 0, "reconstrucción")
            if not (modes[0] and modes[1]):
                ctr[0] += 1
                continue
            h, k = modes[:2]
            mq = (j * pow(h*l, -1, q)) % q
            ml = (j * pow(k*q, -1, l)) % l
            if fault == "producto":
                ml = (ml+1) % l
            require(m*r % q == mq and m*r % l == ml, "producto")
            exact = [f for f in pairs if prod(f) == m*r]
            require(exact == [(m, r)], "pareja")
            ctr[1] += 1
    for m in (11, 13, 17):
        a = m*q*l
        for j in range(-(a//2), a//2+1):
            t = (j*pow(q*l, -1, m)) % m
            h = t if 2*t < m else t-m
            if j == 0:
                continue
            if fault == "divisor":
                h += 1
            require((h*q*l-j) % m == 0, "divisor")
            if h*q*l == j:
                require(j % q == j % l == 0, "excepción")
                ctr[2] += 1
    return tuple(ctr)


def phase(fault):
    p, q, l = 13, 17, 19
    r = p*q*l
    m = q*l
    direct = {(x % p, x % q, x % l):x for x in range(r)}
    n = 0
    for z, b, d in product(range(p), range(1, 7), range(1, 7)):
        if b == d:
            continue
        x = direct[z, b, d]
        for h in (-2, -1, 1, 2):
            c = (h*(b-d)*pow(l, -1, q)) % q
            e = (h*(d-b)*pow(q, -1, l)) % l
            a = c*l + h*d
            require(0 <= a < m and a == e*q+h*b == (h*x) % m, "restos")
            y = a + m*(h*z-a)*pow(m, -1, p)
            w = c*p*l*pow(p, -1, q) + h*(z-d)*m*pow(m, -1, p) + h*d
            if fault == "reciprocidad":
                w -= h*d
            require((y-h*x) % r == 0 and (w-y) % r == 0, "reciprocidad")
            n += 1
    return n


def coloring(fault):
    sites = ((1, 2, 4), (1, 2, 3, 5), (1, 4, 5))
    edges = ((7, 11), (7, 13), (11, 17))
    colors = [list(combinations(s, 2)) for s in sites]
    pairs = [(i, j) for i, j in combinations(range(3), 2) if set(edges[i]) & set(edges[j])]
    expected = sum(F(len(set(sites[i]) & set(sites[j])) * 4, len(sites[i])*len(sites[j]))
                   for i, j in pairs)
    seen, harm = 0, 0
    for groups in product(*colors):
        dropped = set()
        for i, j in pairs:
            hits = set(groups[i]) & set(groups[j])
            if hits:
                harm += len(hits)
                dropped.update((i, j))
        kept = [i for i in range(3) if i not in dropped]
        for i, j in combinations(kept, 2):
            require(not (set(groups[i]) & set(groups[j]) and set(edges[i]) & set(edges[j])), "colores")
        seen += 1
    if fault == "conflictos":
        harm *= 2
    require(harm == expected*seen, "conflictos")
    # El orden de los máximos importa incluso con dos colores y un mismo emparejamiento.
    pay = ((2, 0), (0, 3), (1, 1))
    score = max(map(min, pay))
    if fault == "orden":
        score = min(map(max, zip(*pay)))
    require(score == 1, "orden")
    return seen, harm


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    checks = (target, exponents, local, shifts, frequency, phase, coloring)
    if args.self_test:
        faults = ("orientación", "dispersión", "cargo", "triángulo", "producto",
                  "divisor", "reciprocidad", "conflictos", "orden")
        for f, err in zip((target, exponents, local, shifts, frequency, frequency, phase, coloring, coloring), faults):
            try:
                f(err)
            except Violation as exc:
                if str(exc) != err:
                    raise
            else:
                raise RuntimeError(("se aceptó la mutación", err))
        print("VIOLATION: se rechazaron", *faults)
        return 10
    print("CONTROL_OK", *(f("") for f in checks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
