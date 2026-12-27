"""B-180. Inversión binomial, primer impacto y cruce del umbral."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as T
from itertools import product
from math import comb, factorial


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def log_bound(y):
    z = (y-1)/(y+1)
    j = 22
    a = sum(2*z**k/k for k in range(1, 2*j, 2))
    return a, a+2*z**(2*j+1)/((2*j+1)*(1-z*z))


def exp_alt(t, m):
    return sum((-t)**i / factorial(i) for i in range(m+1))


def thresholds():
    a, b = log_bound(T(25, 18))
    c, d = log_bound(T(2))
    x, y = T(21829365, 10**9), T(21829366, 10**9)
    check(0 < a < b < 1 and y < c < d < 1, "intervalos")
    lhs = (1-a)*exp_alt(x, 12)-(c-x)/(1+x)
    rhs = (1-b)*exp_alt(y, 13)-(d-y)/(1+y)
    z = T(1, 50000)
    check(lhs < z < rhs, "corte")
    return int(10**12*(z-lhs)), int(10**12*(rhs-z))


def bin_prob(d, p, k):
    return comb(d, k)*p**k*(1-p)**(d-k)


def finite_coefficients(n, a, expneg):
    """Truncación de f/f(0) para un parámetro racional en vez de exp(-a)."""
    tail = [1] + [sum(T((-a)**j*comb(i-1, j-1), factorial(j))
                      for j in range(1, i+1)) for i in range(1, n+1)]
    f = [a-1+expneg] + [int(i == 1) + expneg*(tail[i]-tail[i-1])
                          for i in range(1, n+1)]
    return [v/f[0] for v in f]


def inverse_trials(count, fake):
    eta, n = T(1, 12), 15
    a = 20
    den = sum(T(a**k, factorial(k)) for k in range(101))
    tail = T(a**101, factorial(101))/(1-T(a, 102))
    lo, hi = 1/(den+tail), 1/den
    check(0 < lo < hi < 1 and hi-lo < T(1, 10**38), "exponencial")
    uu, vv = (finite_coefficients(n, a, t) for t in (lo, hi))
    check(sum(max(abs(u), abs(v))**2 for u, v in zip(uu[1:], vv[1:])) < eta,
          "cola finita")
    check(T(16, (a-1)**2) < eta, "cota por Parseval")
    for q in (uu, vv):
        for p in (T(1, 8), T(1, 19), T(1, 200)):
            w = [sum(comb(j, k)*(p-1)**(j-k)*q[k] for k in range(j+1))/p**j
                 for j in range(n+1)]
            check(w[0] == 1, "cero")
            m, r = (1-2*p)/(1-p), (1-2*p)/(2*(1-p))
            M = max(abs(z) for z in w)
            kernel = []
            for d in range(n+1):
                check(sum(bin_prob(d, p, k)*w[k] for k in range(d+1)) == q[d],
                      "inversión", p, d)
                pr = [bin_prob(d, 2*p, k) for k in range(d+1)]
                mu = sum(pr[k]*r**k*w[k] for k in range(d+1))
                ss = sum(pr[k]*(r**k*w[k])**2 for k in range(d+1))
                u = (1-p)**d
                kd = mu**2+eta*p*u
                second = ss**2+2*eta*p*u*mu**2+(eta*p)**2*u
                check(mu == m**d*q[d] and kd >= int(d == 0), "media", d)
                check(kd**2 <= second <= 4*M**4*kd/(eta*p), "varianza")
                kernel.append(kd)
                count["inversiones"] += 1
                if mu < 0:
                    count["signos_negativos"] += 1
                if d <= 4:
                    brute = sum(pr[i]*pr[j]*(r**(i+j)*w[i]*w[j]+eta*p*u)
                                for i, j in product(range(d+1), repeat=2))
                    check(brute == kd, "producto independiente")
                    count["doble_muestra"] += 1
            check(sum(kernel) <= 1+2*eta, "presupuesto")
            for hits in product(range(4), repeat=3):
                d = sum(hits)
                k0 = int(fake)
                charged = sum(kernel[k0:k0+d])
                check(int(d > 0) <= charged <= int(d > 0)+2*eta,
                      "el índice debe excluir la propia fila de C", hits)
                count["prefijos"] += 1
    check(count["signos_negativos"] > 0, "hace falta el cuadrado")


def smoothed(t, degree):
    return (1-(1-t)**degree)/t


def positions(count):
    n = 115
    ps = [11, 13, 17, 19, 23, 29]
    B, C = ps[1::2], ps[::2]
    all_x = range(1, n+1)
    # Cada clase consultada usa solo filas de B distintas de p y q de C anteriores.
    for p in ps:
        for z in range(p):
            xx = [x for x in all_x if x % p == z]
            for q in B+[q for q in C if q < p]:
                if p == q:
                    if len(xx) > 1:
                        count["propias_con_dependencia"] += 1
                    continue
                check(len(set(x % q for x in xx)) == len(xx), "moneda repetida", p, z, q)
                count["consultas"] += 1
    check(count["propias_con_dependencia"] > 0, "sin contraensayo")
    for residues in product((1, 7), repeat=len(ps)):
        sets = {p: {x for x in all_x if x % p == z} for p, z in zip(ps, residues)}
        db = {x: sum(x in sets[q] for q in B) for x in all_x}
        y = {x for x in all_x if x % 5 != 3}
        for p, o in zip(C, (T(1, 16), T(1, 8), T(1, 4))):
            i = C.index(p)
            after = y - sets[p]
            charge = sum(smoothed(o, db[x]) for x in y-after)
            check(sum(smoothed(o, db[x]) for x in y) ==
                  charge+sum(smoothed(o, db[x]) for x in after), "recurrencia")
            for x in sets[p]:
                induced = sum(x in sets[q] for q in C[:i])
                if x % 5 != 3:
                    check((x in y) == (induced == 0), "primero")
                inferred = sum(o**sum(row)*(1-o)**(len(B)-sum(row))/o
                               for row in product((0, 1), repeat=len(B))
                               if any(bit and x in sets[q] for q, bit in zip(B, row)))
                check(inferred == smoothed(o, db[x]), "unión muestreada")
                check(int(db[x] > 0) <= smoothed(2*o, db[x]) <= inferred <= db[x],
                      "monotonía")
                count["uniones"] += 1
            y = after
            count["bloques"] += 1


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count = Counter()
    inverse_trials(count, args.self_test)
    positions(count)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in count.items()),
          "márgenes_1e-12", thresholds())


if __name__ == "__main__":
    main()
