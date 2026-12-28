#!/usr/bin/env python3
"""B-339. Contrastes enteros y racionales del dictamen independiente."""
import argparse
from collections import Counter
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, lcm


class Violation(ValueError):
    """Fallo de una identidad o de una hipótesis finita."""


def check(ok, where):
    if not ok:
        raise Violation(where)


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def sieve(z):
    # Resolver C u = e_1, C[d,e] = 1/mcm(d,e), sin usar la fórmula de b_d.
    idx = range(1, z + 1)
    mat = [[F(1, lcm(d, e)) for e in idx] + [F(d == 1)] for d in idx]
    for j in range(z):
        pivot = mat[j][j]
        check(pivot > 0, "cuadrado de Selberg")
        row = mat[j] = [t / pivot for t in mat[j]]
        for k, other in enumerate(mat):
            if k != j:
                mat[k] = [s - other[j] * t for s, t in zip(other, row)]
    g = mat[0][-1]
    b = {d: mat[d-1][-1] / g for d in idx}
    mu = {1: 1}
    for d in range(2, z + 1):
        mu[d] = -sum(mu[i] for i in divisors(d) if i < d)
    for d in idx:
        phi = sum(gcd(i, d) == 1 for i in range(1, d + 1))
        check(g * phi * sum(b[i]/i for i in idx if i % d == 0) == mu[d],
              "inversión de pesos")
    check(g >= sum(F(1, d) for d in idx), "masa de radicales")
    coef = Counter()
    for d in idx:
        for e in idx:
            coef[lcm(d, e)] += b[d] * b[e]
    check(sum(v/q for q, v in coef.items()) == 1/g, "normalización de la criba")
    return b, g, coef


def shortest(a, c, den, d):
    # Base escalada en Z². Reducción de Gauss, con desempate al parar.
    x, y = a*d, c*d
    u, v = 0, den
    while True:
        n = x*x + y*y
        if n > u*u + v*v:
            x, y, u, v = u, v, x, y
            continue
        dot = x*u + y*v
        if 2*abs(dot) <= n:
            return n
        k = (2*dot+n)//(2*n)
        u, v = u-k*x, v-k*y


def arcs(fault=False):
    # P=581, H=2, omega=2/5, M^eta=6/5 < min(K,D)^(1/10).
    K, D = 7, 83
    P, M, Q = K*D, K*K*D, 5*D//6
    primes = [p for p in range(P+1, 2*P+1) if prime(p)]
    b, g, coef = sieve(isqrt(Q))
    ds = range(1, Q+1)
    by_divisor = {m: [d for d in ds if m % d == 0] for m in range(1, 2*P+1)}
    # Centros en unidades de 1/M. Bordes exactos, arco que envuelve 0 y racionales.
    centers = [F(M, 20), F(0), M-F(1, 10)] + [F(M, i) for i in range(2, 17)]
    centers += [F(i) for i in range(1, M, 47)]
    centers += [F(M*(p//3), p) + sign*F(1, 5) for p in primes[::7] for sign in (-1, 1)]
    total = exceptional = short = edge = minima = discs = 0
    Y = 36*K//25
    for center in centers:
        c, a = center.numerator, center.denominator
        den, scale = a*M, a*P
        # Sólo hace falta comprobar el entero más cercano a m*alfa.
        dist = [min(c*m % den, (-c*m) % den) for m in range(2*P+1)]
        rows = [m for m in range(P+1, 2*P+1) if 5*dist[m] <= a*m]
        regular = 0
        direct = []
        for p in primes:
            for h in range(ceil((center-F(1, 5))*p/M), floor((center+F(1, 5))*p/M)+1):
                if not h % p:
                    continue
                direct.append(p)
                edge += 5*abs(c*p - den*h) == a*p
                witness = any(25*P*min((s*h) % p, (-s*h) % p) <= 36*p
                              for s in range(1, Y+1))
                inverses = {j*pow(s, -1, p) % p for s in range(1, Y+1)
                            for j in (-2, -1, 1, 2) if 25*P*abs(j) <= 36*p}
                check(witness == (h % p in inverses), "frecuencia excepcional")
                exceptional += witness
                regular += not witness
        lifted = [p for p in rows if prime(p) and ((2*c*p+den)//(2*den)) % p]
        check(direct == lifted, "arco levantado")
        total += len(direct)
        lengths = {d: shortest(a, c, den, d) for d in ds}
        if regular:
            check(25*lengths[1] >= 36*(a*K)**2, "arco con vector corto")
        short += 25*lengths[1] < 36*(a*K)**2
        if fault and center == F(M, 20):
            check(regular > 0, "falta contraste regular")
            lengths[2] = 4*lengths[1]  # Impone la regla falsa lambda_2 = 2 lambda.
        # Reconstrucción independiente por incidencia de divisores para r <= 1.
        brute = {}
        vectors = []
        for m in range(1, P+1):
            n = (a*m)**2 + dist[m]**2
            if n <= scale**2:
                vectors.append((m,n))
                for d in by_divisor[m]:
                    brute[d] = min(brute.get(d, n), n)
        check(brute == {d: n for d, n in lengths.items() if n <= scale**2},
              "mínimos de subred por divisores")
        minima += len(brute)
        # Discos r=1/v hasta que desaparecen los vectores, sin raíces redondeadas.
        v = 1
        while v*v*lengths[1] <= scale**2:
            ball = [m for m, n in vectors if n*v*v <= scale**2]
            hits = sum(n*v*v <= scale**2 for n in lengths.values())
            check(0 < hits <= min(Q, sum(len(by_divisor[m]) for m in ball)),
                  "carga del disco por divisores")
            error = max(0, 2*len(ball)*v*v - 4*D)
            check(error**2*lengths[1] <= (7*v*scale)**2, "puntos del disco")
            discs += 1
            v *= 2
        counts = Counter(d for m in rows for d in by_divisor[m])
        for d in ds:
            # Área 3/5, diámetro < 6/5. Error <= 1+4/lambda_d.
            excess = max(0, abs(5*d*counts[d]-3*D) - 5*d)
            check(excess**2 * lengths[d] <= (20*d*scale)**2, "error geométrico")
        exact = sum(sum(v for d, v in b.items() if m % d == 0)**2 for m in rows)
        residual = sum(v*(counts[q]-F(3*D, 5*q)) for q, v in coef.items())
        check(len(direct) <= exact == F(3*D, 5)/g + residual, "cuadrado agrupado")
    check(0 < exceptional < total and edge and short, "arcos sin contraste")
    return len(centers), total, exceptional, edge, short, minima, discs


def characters():
    # Calcular la energía primitiva por sustracción de conductores propios.
    M, P = 11**3, 11**2
    primes = [p for p in range(P+1, 2*P+1) if prime(p)]
    idx = [0, 1, 3, 19, 81, 127, 131, 146, 254, 473, M-1, M]
    v = {t: (i+1)*(-1)**i for i, t in enumerate(idx)}
    B = sum(F(1, p) for p in primes)
    square = sum(t*t for t in v.values())
    cross = 0
    for p in primes:
        w = Counter()
        for t, val in v.items():
            w[t % p] += val
        cross += F(sum(val**2 for val in w.values()), p)
    pairs = [(p, t, u) for t in idx for u in idx if t != u
             for p in primes if (t-u) % p == 0]
    check(len({(t, u) for p, t, u in pairs}) == len(pairs) > 0, "colisiones por par")
    check(cross == B*square + sum(F(v[t]*v[u], p) for p, t, u in pairs), "norma por pares")
    check(cross <= B*square + F(sum(map(abs, v.values()))**2-square, P),
          "coeficientes plegados")
    mu = {1: 1}
    ds = {s: divisors(s) for s in range(1, 64)}
    for s in range(2, 64):
        mu[s] = -sum(mu[i] for i in ds[s] if i < s)
    blocks = 0
    for shift in (0, 1):  # u = 0 o 1/2
        for derivative in (0, 1):
            seq = {t: a*(-1)**(t*shift)*t**derivative for t, a in v.items()}
            auto = Counter()
            for s, x in seq.items():
                for t, y in seq.items():
                    auto[abs(s-t)] += x*y
            primitive = {}
            for s, divs in ds.items():
                groups = Counter()
                for t, val in seq.items():
                    groups[t % s] += val
                energy = s*sum(t*t for t in groups.values())
                primitive[s] = energy - sum(primitive[d] for d in divs if d < s)
                expected = sum(val*sum(d*mu[s//d] for d in divs if m % d == 0)
                               for m, val in auto.items())
                check(primitive[s] == expected >= 0, "carácter primitivo")
            for R in (1, 2, 4, 8, 16, 32):
                diagonal = auto[0]*sum(gcd(i, s) == 1 for s in range(R, 2*R)
                                       for i in range(s))
                tail = sum(primitive[s] for s in range(R, 2*R)) - diagonal
                check(abs(tail) <= 2*R*sum(abs(v)*len(divisors(m))
                                          for m, v in auto.items() if m), "bloque de (15)")
                blocks += 1
    return blocks, len(primes), len(pairs)


def fourth_moment():
    result = []
    for p, y in ((19, 9), (67, 25), (137, 11), (307, 30), (601, 10)):
        check(prime(p) and 2*y < p, "intervalo de inversos")
        inv = {s: pow(s, -1, p) for s in range(1, y+1)}
        hits, plus, minus = Counter(), Counter(), Counter()
        for s, x in inv.items():
            for t, w in inv.items():
                weight = (s % 7 - 3)*(t % 7 - 3)
                hits[(x+w) % p] += 1
                plus[(x+w) % p] += weight
                minus[(x-w) % p] += weight
        energy = sum(a*a for a in plus.values())
        peak = max(hits.values())
        check(not hits[0] and energy == sum(a*a for a in minus.values()),
              "energías de sumas y diferencias")
        check(energy <= peak*sum((s % 7 - 3)**2 for s in inv)**2, "cota de (22)")
        # Resolver t directamente para cada u. Contrastar el producto entero.
        L = 1 + isqrt((p-1)//y)
        for u, count in hits.items():
            sols = [(s, s*pow(u*s-1, -1, p) % p) for s in inv if (u*s-1) % p]
            sols = [(s, t) for s, t in sols if t <= y]
            check(len(sols) == count, "número de representaciones")
            r, d = min((((i*pow(u, -1, p)+p//2) % p-p//2, i)
                        for i in range(1, L+1)), key=lambda pair: abs(pair[0]))
            check(0 < abs(r)*L <= p, "aproximación corta")
            signatures = set()
            for s, t in sols:
                k, rem = divmod(d*s*t-r*(s+t), p)
                height = r*r+d*k*p
                check(rem == 0 and abs(k)*p*L <= L*L*y*y + 2*p*y, "altura de k")
                check((d*s-r)*(d*t-r) == height != 0, "producto no nulo")
                signatures.add((k, d*s-r))
            check(len(signatures) == count, "inyección en divisores con signo")
        result.append((peak, energy))
    return result


def adjoint(M, primes, V, ell):
    # Elegir los mayores errores después de ver V. Satura la dualidad ponderada.
    g = {x: M*(x in V)-len(V) for x in range(1, M+1)}
    norm, dual, centered, lower = F(), 0, F(), F()
    row = Counter()
    for p in primes:
        discrepancies = Counter()
        for x, val in g.items():
            discrepancies[x % p] += val
        complete = set(range(p)) - {x % p for x in g if x not in V}
        lower += F(min(len(complete), ell)*(M-p)**2*(M-len(V))**2, p)
        best = sorted(discrepancies, key=lambda r: -abs(discrepancies[r]))[:ell]
        b = {r: p*discrepancies[r] for r in best}
        dual += p*sum(discrepancies[r]**2 for r in best)
        norm += F(sum(weight**2 for weight in b.values()), p)
        centered += F(sum(b.values()), p)
        for x in g:
            row[x] += b.get(x % p, 0)
    check(sum(g.values()) == 0 and sum(a*a for a in g.values()) == M*len(V)*(M-len(V)),
          "norma del test centrado")
    check(sum((row[x]-centered)*w for x, w in g.items()) == norm == dual > 0,
          "adjunto con peso p")
    check(0 < lower <= dual, "clases completas con error relativo")
    return dual


def copies(fault=False):
    n = 16
    P, M = n**2, n**3
    primes = [p for p in range(P+1, 11*P//10+1) if prime(p)]
    B = sum(F(1, p) for p in primes)
    I = range(1, M+1)
    z = {p: (p*p//17+11) % p for p in primes}
    rows = {p: [x for x in I if x % p == z[p]] for p in primes}
    V = {x+r for p in primes for x in rows[p] for r in range(4) if x+r <= M}
    results = []
    for mode in ("común", "libre", "repetida"):
        offsets = {}
        for p in primes:
            if mode == "común":
                offsets[p] = [100*M+i*primes[0]+r for i in range(4) for r in range(4)]
            elif mode == "libre":
                offsets[p] = [(p % 13 + 1)*(i-7) for i in range(n)]
            else:
                offsets[p] = [i*p+r for i in range(4) for r in range(4)]
        check(all(len(set(t)) == n for t in offsets.values()), "traslados distintos")
        left = 1+max(max(t) for t in offsets.values())
        right = M+min(min(t) for t in offsets.values())
        J = range(left, right+1)
        full = Counter(x+t for p in primes for x in rows[p] for t in offsets[p])
        folded = {p: Counter((z[p]+t) % p for t in offsets[p]) for p in primes}
        weight = sum(F(sum(v*v for v in m.values()), p) for p, m in folded.items())
        if mode == "común":
            check(n*B < weight <= n*B + F(n*(n-1), P), "colisión común")
            check(left > M and sum(full[x] for x in I) == 0, "ventana desplazada")
        elif mode == "libre" or fault:
            check(weight == n*B, "energía de las listas sin colisiones")
        else:
            check(weight == 4*n*B, "amplificación por repetición")
            check(all(y in V for y in I if full[y]), "soporte repetido")
        periodic = {x: sum(m[x % p] for p, m in folded.items()) for x in J}
        check(all(periodic[x] == full[x] for x in J), "copia en J")
        mass, length = sum(periodic.values()), len(J)
        support = sum(v > 0 for v in periodic.values())
        energy = sum(v*v for v in periodic.values())
        check(mass**2 <= energy*support and abs(mass-n*B*length) <= n*len(primes),
              "soporte y media en J")
        if mode != "común":
            extended = sum(m[y % p] for y in V for p, m in folded.items())
            cost = sum(F(abs(t), p)+1 for p in primes for t in offsets[p])
            check(0 <= extended - sum(full[y] for y in V) <= cost, "borde")
        results.append((length, support, mass))
    near_full = adjoint(M, primes, set(range(1, M)), n)
    return len(V), adjoint(M, primes, V, n), near_full, results


def log_lower(x):
    # Serie de 2 atanh(r) y cota geométrica del resto en valor absoluto.
    r = (x-1)/(x+1)
    n = 24
    tail = 2*abs(r)**(2*n+1)/((2*n+1)*(1-r*r))
    return 2*sum(r**(2*i+1)/(2*i+1) for i in range(n)) - tail


def constants():
    for i in range(501, 1000, 7):
        a = F(i, 1000)
        k, d = 1-a, 2*a-1
        sigma = min(k, d/2)
        for kappa in (F(), sigma/2, 999*sigma/1000):
            eta = min(k/11, d/11, (sigma-kappa)/8)
            check(max(4*eta-d, 2*eta-k) < 0, "ahorro en (14)")
            exponent = 2*eta + (kappa-k+max(0, (3*(k+2*eta)-a)/2))/2
            check(exponent <= -(sigma-kappa-7*eta)/2 < 0, "ahorro en (23)")
    a, H = F(2, 3), F(101, 100)
    c = 2*a/(2*a-1)
    lower = 1/(1+c)
    check(lower-F(1, 7) == F(2, 35) and 1/(1+3*c/2) == F(1, 7), "densidades")
    check(6*c < (7*F(843, 1000)-1)**2 and 6*c*H*(H+1)/2 < (7*F(17, 20)-1)**2,
          "descuento para franja fija")
    payment = log_lower(F(10, 9))/7 + log_lower(F(35, 32)) + 9*log_lower(F(15, 16))/7
    margin = payment + 1 + log_lower(F(35999, 100000))
    check(margin > F(6536, 10**9), "margen condicional de B-336")
    return floor(margin*10**12)


def self_test():
    errors = []
    try:
        arcs(fault=True)
    except Violation as exc:
        if str(exc) != "mínimos de subred por divisores":
            raise
        errors.append(str(exc))
    else:
        raise RuntimeError("no se ha detectado el mínimo erróneo")
    try:
        copies(fault=True)
    except Violation as exc:
        if str(exc) != "energía de las listas sin colisiones":
            raise
        errors.append(str(exc))
    else:
        raise RuntimeError("no se ha detectado la pérdida de multiplicidad")
    print("VIOLATION:", " / ".join(errors))
    return 10


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    if parser.parse_args().self_test:
        return self_test()
    print("CONTROL_OK", arcs(), characters(), fourth_moment(), copies(), constants())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
