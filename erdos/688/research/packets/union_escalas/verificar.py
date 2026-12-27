#!/usr/bin/env python3
"""B-339. Controles finitos racionales. No prueba la uniformidad asintótica."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt, lcm


def check(ok, *info):
    if not ok:
        raise ValueError(info)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    return sum(gcd(n, a) == 1 for a in range(1, n + 1))


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def mobius(n):
    x = n
    sign = 1
    for p in range(2, isqrt(n) + 1):
        if x % p == 0:
            x //= p
            sign = -sign
            if x % p == 0:
                return 0
    return sign if x == 1 else -sign


def geometry():
    # m/P, K(m alpha - h) sobre una ventana que atraviesa 0.
    P, K, H, width, Z = 81, 9, 3, 5, 3
    M, D = P*K, P//K
    A = Q(width * (H*H - 1), 2)
    u = range(1, Z+1)
    G = sum(Q(mobius(d)**2, phi(d)) for d in u)
    check(G >= sum(Q(1, j) for j in u), "radical")
    y = {d: Q(mobius(d), phi(d)) / G for d in u}
    b = {d: d*sum(mobius(j//d)*y[j] for j in u if j % d == 0) for d in u}
    check(b[1] == 1 and all(abs(b[d]) <= Q(d, phi(d)) for d in u), "pesos")
    for d in u:
        check(sum(b[j]/j for j in u if j % d == 0) == y[d], "inversion")
    check(sum(b[d]*b[e]/lcm(d, e) for d in u for e in u) == 1/G, "termino principal")
    total = exceptional = 0
    for alpha in (Q(0), Q(1, 2000), Q(9, 17), Q(33, 113), Q(7, 26)):
        rows, arc, direct = [], [], []
        for m in range(P+1, H*P+1):
            h0 = int(m*alpha)
            for h in (h0, h0+1):
                inside = abs(K * (m*alpha-h)) <= Q(width*m, 2*P)
                check(inside == (abs(alpha-Q(h, m)) <= Q(width, 2*M)), "arco")
                if inside:
                    rows.append(m)
                    if prime(m) and h % m != 0:
                        arc.append(Q(h % m, m))
        for p in range(P+1, H*P+1):
            if prime(p):
                for h in range(1, p):
                    r = (Q(h, p)-alpha) % 1
                    if min(r, 1-r) <= Q(width, 2*M):
                        direct.append(Q(h, p))
        check(sorted(arc) == sorted(direct), "extremos")
        total += len(arc)
        # Para lambda_d<=1 hay un vector con 1<=m<=P salvo cambio de signo.
        lengths = {}
        for m in range(1, P+1):
            z = (m*alpha) % 1
            lengths[m] = Q(m, P)**2 + (K*min(z, 1-z))**2
        for radius in (Q(1, D), Q(1, 3), Q(1, 2), Q(1)):
            fine = [m for m in lengths if lengths[m] <= radius**2]
            hits = [d for d in range(1, Z*Z+1) if any(m % d == 0 for m in fine)]
            check(set(hits) == {d for m in fine for d in divisors(m) if d <= Z*Z},
                  "red y divisores")
            check(len(hits) <= min(Z*Z, sum(len(divisors(m)) for m in fine)), "media")
        count = {d: sum(m % d == 0 for m in rows) for d in range(1, Z*Z+1)}
        quadratic = sum(sum(b[d] for d in u if m % d == 0)**2 for m in rows)
        residual = sum(b[d]*b[e]*(count[lcm(d,e)]-A*D/lcm(d,e)) for d in u for e in u)
        check(len(arc) <= quadratic == A*D/G + residual, "criba")
        for r in arc:
            s = next((s for s in range(1, 2*K+1)
                      if min(s*r % 1, -s*r % 1) <= Q(2, P)), None)
            if s is not None:
                j = r.numerator*s % r.denominator
                j = min(j, j-r.denominator, key=abs)
                check(0 < abs(j) <= 2*H and
                      j*pow(s, -1, r.denominator) % r.denominator == r.numerator,
                      "arco excepcional")
                exceptional += 1
    check(0 < exceptional < total, "faltan clases de arcos")
    return total, exceptional


def harmonic(fault=False):
    # Norma exacta sumando frecuencias de un mismo primo antes de evaluar.
    support = [-15, -12, 0, 7, 14, 17, 22, 38, 42, 59]
    if fault:
        support.append(17*19)
    v = {t: (i+3)*(-1)**i for i,t in enumerate(support)}
    P, primes = 13, [17, 19, 23, 29, 31]
    B = sum(Q(1,p) for p in primes)
    square, mass = sum(a*a for a in v.values()), sum(abs(a) for a in v.values())
    cost = Q()
    for p in primes:
        w = [sum(a for t,a in v.items() if t % p == j) for j in range(p)]
        energy = p*sum(a*a for a in w) - sum(w)**2
        check(energy == sum(a*b*(p*(t % p == r % p)-1)
                            for t,a in v.items() for r,b in v.items()), "Parseval")
        cost += Q(energy, p*p)
    for t in support:
        for r in support:
            if t != r:
                check(sum((t-r) % p == 0 for p in primes) <= 1, "par repetido")
    check(cost <= B*square + Q(mass*mass,P), "coste de colisiones")
    def ramanujan(s, m):
        return sum(d*mobius(s//d) for d in divisors(gcd(m,s)))
    for m in range(1, 77):
        for s in range(1, 32):
            # La suma de los caracteres de todos los conductores es la completa.
            check(sum(ramanujan(j, m) for j in divisors(s)) == s*(m%s == 0),
                  "caracteres")
        for R in (1, 2, 4, 8, 16):
            check(sum(abs(ramanujan(s,m)) for s in range(R, 2*R))
                  <= 2*R*len(divisors(m)), "Ramanujan")
    return cost.numerator, cost.denominator


def short_rows():
    products = 0
    peaks = []
    for p, Y in ((17, 6), (83, 9), (127, 17), (229, 24), (401, 21)):
        check(prime(p) and 2*Y < p, "intervalo")
        L = isqrt(p//Y)
        L += (L*L*Y < p)
        check((L-1)**2 * Y < p <= L**2 * Y and L < p, "longitud")
        inv = {s: pow(s,-1,p) for s in range(1,Y+1)}
        c = {s: (s % 5)-2 for s in inv}
        hits, weights = Counter(), Counter()
        for s in inv:
            for t in inv:
                u = (inv[s]+inv[t]) % p
                check(u, "suma nula")
                d, r = min(((d, (d*pow(u,-1,p) + p//2) % p - p//2)
                            for d in range(1,L+1)), key=lambda a: abs(a[1]))
                check(0 < abs(r)*L <= p, "palomar")
                k, rem = divmod(d*s*t-r*(s+t), p)
                check(rem == 0 and abs(k) <= Q(L*Y*Y,p)+Q(2*Y,L), "coeficiente")
                check((d*s-r)*(d*t-r) == r*r+d*k*p != 0, "producto")
                products += 1
                hits[u] += 1
                weights[u] += c[s]*c[t]
        peak = max(hits.values())
        peaks.append(peak)
        check(sum(w*w for w in weights.values()) <= peak*sum(w*w for w in c.values())**2,
              "cuarto momento")
    return products, tuple(peaks)

def translated(fault=False):
    M = 9**3
    primes = [83,89,97,101,103,107,109,113]
    B = sum(Q(1,p) for p in primes)
    center = 311
    results = []
    for mode in range(3):
        z = {p: (center if mode == 0 else (p**2//11 + 43)) % p for p in primes}
        rows = {p: [x for x in range(1,M+1) if x % p == z[p]] for p in primes}
        U = set().union(*rows.values())
        if mode == 0:
            check(len(U) == 1+sum(len(v)-1 for v in rows.values()), "centro")
        shifts = {p: [-11,-7,-4,-1,0,2,5,11,72 if fault else 71] if mode == 0 else
                  [0,1,2,3,7,9,10,83,166] if mode == 1 else
                  [i*(1+p%11)-15 for i in range(9)] for p in primes}
        check({len(set(t)) for t in shifts.values()} == {9}, "traslaciones")
        lower = 1+max(max(t) for t in shifts.values())
        upper = M+min(min(t) for t in shifts.values())
        J = range(lower, upper+1)
        F = Counter(x+t for p in primes for x in rows[p] for t in shifts[p])
        L = len(J)
        total = sum(F[y] for y in J)
        energy = sum(F[y]**2 for y in J)
        mean = Q(total,L)
        variance = Q(energy,L) - mean*mean
        check(abs(mean - 9*B) <= Q(9*len(primes),L), "media")
        check(variance <= sum((F[y]-9*B)**2 for y in J)/L, "varianza")
        check(Q(sum(F[y] > 0 for y in J),L) >= mean**2/(mean**2+variance), "soporte")
        E = {p: Counter((z[p]+t)%p for t in shifts[p]) for p in primes}
        norm = sum(Q(sum(v*v for v in E[p].values()),p) for p in primes)
        check((norm > 9*B) == (mode == 1), "colision en un primo")
        H = {y:sum(E[p][y%p] for p in primes) for y in range(1,M+1)}
        check(all(H[y] == F[y] for y in J), "ventana")
        loss = sum(H[y]-F[y] for y in U)
        check(0 <= loss <= sum(Q(abs(t),p)+1 for p in primes for t in shifts[p]), "borde")
        delta = Q(len(U),M)
        left = sum((H[y]-9*B)*((y in U)-delta) for y in H)
        check(left == sum(H[y] for y in U)-delta*sum(H.values()), "centrar")
        check(left**2 <= M*delta*(1-delta)*sum((v-9*B)**2 for v in H.values()),
              "dualidad")
        weighted = Q(0)
        for p in primes:
            for r in E[p]:
                w = sum((x in U)-delta for x in H if x % p == r)
                weighted += p*w*w
                if r == z[p]:
                    check(w == (1-delta)*len(rows[p]), "clase completa")
        check(left**2 <= weighted*norm, "peso por primo")
        results.append((L,len(U),total,energy,loss))
    return results


def constants():
    for a in (Q(583,1000),Q(2,3),Q(3,4),Q(99,100)):
        D, K = 2*a-1, 1-a
        sigma = min(K, D/2)
        for kappa in (Q(0), sigma/3, 99*sigma/100):
            eta = min(K,D,sigma-kappa)/13
            check(4*eta < D and 2*eta < K and 7*eta < sigma-kappa, "margen")
            exp = 2*eta + kappa/2 + max(-K, 3*eta-D/2)/2
            check(exp <= -(sigma-kappa-7*eta)/2 < 0, "ahorro")
    a = Q(2,3)
    c = 2*a/(2*a-1)
    check(c == 4 and 1/(1+c) == Q(1,5) and 1/(1+c*Q(3,2)) == Q(1,7),
          "cubos")
    check((Q(843,1000)*7-1)**2 > 24 and Q(1,5)-Q(1,7) == Q(2,35), "umbral")


def adversary():
    try:
        translated(fault=True)
    except ValueError as exc:
        if exc.args != (("colision en un primo",),):
            raise
    else:
        raise SystemExit("no se ha descartado una colision")
    try:
        harmonic(fault=True)
    except ValueError as exc:
        if exc.args != (("par repetido",),):
            raise
    else:
        raise SystemExit("no se ha descartado un par repetido")
    print("VIOLATION: dos traslaciones no dan dos restos. Fuera del rango se repite el par.")
    return 10


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return adversary()
    constants()
    print("CONTROL_OK",geometry(),harmonic(),short_rows(),translated())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
