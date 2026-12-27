"""B-206. Dos muestras, máscaras y propuestas adaptativas en aritmética racional."""
from fractions import Fraction as R
from itertools import product
from math import comb
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def binomial(k, i, t):
    return comb(k, i)*t**i*(1-t)**(k-i)


def table(t, k, theta, V):
    rho, beta = 1-t, t*(2-t)
    c = []
    tail = R(1)
    for i in range(k+1):
        c.append((-1)**i * tail)
        tail -= binomial(k, i, beta)
    check(tail == 0, "probabilidad", t, k)
    G = [sum(comb(d, i)*a for i, a in enumerate(c)) for d in range(49)]
    W = [sum(comb(d, i)*a*theta**(-i) for i, a in enumerate(c))
         for d in range(V+1)]+[R(0)]*(48-V)
    return G, W, rho**(k+1)/t


def identity(mutant=False):
    tests = 0
    for t, k, theta, V in [(R(1, 3), 9, R(1, 5), 14),
                            (R(2, 5), 14, R(2, 7), 12),
                            (R(1, 8), 29, R(1, 10), 19)]:
        rho, beta = 1-t, t*(2-t)
        G, W, eta = table(t, k, theta, V)
        check(G[0] == W[0] == 1, "inicio")
        for d in range(1, 49):
            q = sum((-1)**i*comb(k, i)*comb(k+d-1-i, k)*rho**(2*k+d-2*i)
                    for i in range(min(k, d-1)+1))
            check(rho**d * G[d] == q and abs(q) <= eta, "círculo", d)
            check((1-beta)**d * G[d]**2 <= eta**2, "sesgo tras el primer muestreo")
            if d <= V:
                avg = sum(binomial(d, y, theta)*W[y] for y in range(d+1))
                # Al reutilizar la primera muestra, no hay marca en un punto superviviente.
                got = (1-beta)**d * (W[0] if mutant else avg)
                check(got == (1-beta)**d * G[d], "consulta sin muestra nueva", d)
            tests += 1
        check(all(W[d] == 0 for d in range(V+1, 49)), "tope")
    return tests


def subsets(R0, prob):
    for bits in product(range(2), repeat=len(R0)):
        yield (tuple(p for p, bit in zip(R0, bits) if bit),
               prob**sum(bits)*(1-prob)**(len(bits)-sum(bits)))


def stage():
    P, n, l = (2, 3, 5, 7), 37, 7
    X = range(n)
    theta, t, k, V, alpha = R(2, 5), R(1, 3), 6, 2, R(2, l)
    rho, beta = 1-t, t*(2-t)
    G, W, eta = table(t, k, theta, V)
    cap = max(map(abs, W))
    s = sum(R(1, p) for p in P)
    h = [R(1+(5*x+6) % 9, 9) for x in X]
    rows = {(p, z): tuple(range(z, n, p)) for p in P for z in (0, 1)}
    D = [sum(x % p == 0 for p in P) for x in X]

    def count(A):
        return [sum(x % p == 0 for p in A) for x in X]

    eu = ev = ey = total = R(0)
    cases = changed = high = 0
    for I, pi in subsets(P, beta):
        R0 = tuple(p for p in P if p not in I)
        F = [v if not i else R(0) for i, v in zip(count(I), h)]
        U = sum(F[x]*rho**(-2*D[x]) for x in X if D[x])/n
        Ut = sum(F[x] for x in X if D[x] > V)/n
        Y = sum(F[x]*D[x]**2 for x in X)/n
        eu += pi*U
        ev += pi*Ut
        ey += pi*Y
        bound = 2*(eta**2*U+cap**2*Ut)
        # La primera etiqueta de cada menú es la verdadera.
        dr = count(R0)
        yp = sum(F[x]*dr[x]**2 for x in X)/n
        check(yp <= Y, "perfil superviviente")
        Z = tuple((p, z) for p in R0 for z in (0, 1))
        d = {p: [dr[x]-(x % p == 0) for x in X] for p in R0}
        A = {z: sum((F[x] for x in rows[z] if d[z[0]][x] == 0), R(0))/n for z in Z}
        seeds = [tuple((u*(1+P.index(p))+v) % l < 2 for p in R0)
                 for u, v in product(range(l), repeat=2)]
        for S, ps in subsets(R0, theta):
            total += pi*ps
            counts = count(S)
            J = {p: [counts[x]-(p in S and x % p == 0) for x in X] for p in R0}
            est = {z: sum(F[x]*W[J[z[0]][x]] for x in rows[z])/n for z in Z}
            err = {z: sum((F[x]*(W[J[z[0]][x]]-G[d[z[0]][x]]) for x in rows[z]
                           if d[z[0]][x] <= V), R(0))/n for z in Z}
            cost = sum((max(abs(err[p, z]) for z in (0, 1)) for p in R0), R(0))
            best = None
            for b in product(range(2), repeat=len(R0)):
                B = [sum(x % p == z for p, z in zip(R0, b)) for x in X]
                yb = sum(F[x]*B[x]**2 for x in X)/n
                ahat = sum(est[p, z] for p, z in zip(R0, b))
                true = sum(A[p, z] for p, z in zip(R0, b))
                check(max(0, abs(ahat-true)-cost)**2 <= yb*bound, "error acumulado", I, S, b)
                score = ahat-alpha*yb
                if best is None or score > best[0]:
                    best = score, b, yb, true
                cases += 1
            score, b, yb, true = best
            if any(b):
                changed += 1
            if any(F[x] and counts[x] > V for x in X):
                high += 1
            # Selecciones por parejas mediante TODAS las semillas afines.
            losses = R(0)
            for mask in seeds:
                losses += sum(F[x]*(int(dr[x] > 0) -
                                    int(any(x % p == (z if keep else 0)
                                            for p, z, keep in zip(R0, b, mask))))
                              for x in X)
            change = losses/(n*l*l)
            check(change <= alpha*(sum(A[p, 0] for p in R0)-true)+alpha**2*(yp+yb)/2,
                  "selección", I, S)
            check(change <= alpha**2*(7*yp-yb)/4+2*alpha*cost+2*bound,
                  "propuesta de máximo exacto", I, S)
    check(total == 1 and eu == sum(h[x] for x in X if D[x])/n <= 2*s, "masa")
    check(ev <= 2*s*(1-beta)**V and ey <= 2*s/beta, "cola y grado")
    check(changed and high, "cobertura insuficiente en el control")
    return cases, changed, high


def parameters():
    for i in (38, 42, 48, 60, 90, 160, 240):
        T = 2**i
        j = 3*(i+1)
        k = T//(512*j)
        t = R(16*j, k)
        beta = t*(2-t)
        check(0 < t < R(1, 2) and beta*T >= 1, "muestreo", i)
        check(k.bit_length()+(2*i+12*j)*k <= T//16, "tope bruto", i)
        check(2*i+3+20*j+T//8 <= T//2, "exponente de diferencias")
        check(8*j+i+i+4 <= T//2, "semillas", i)
        check(T*(T+1) < 2**(3*j), "duración", i)
    return 7


def main():
    if "--self-test" in sys.argv:
        identity(True)
        raise SystemExit(11)
    print("CONTROL_OK", identity(), stage(), parameters())


if __name__ == "__main__":
    main()
