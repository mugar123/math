"""B-77. Controles exactos de las cotas sobre bloques y de la ley relajada."""
import argparse
from fractions import Fraction as F
from itertools import product, combinations


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def dot(a, b):
    return F(sum(x*y for x, y in zip(a, b)), len(a))


def loss(d):
    return [max(0, x-1) for x in d]


def mean(d):
    return F(sum(d), len(d))


def arithmetic(plant):
    primes = (5, 7, 11)
    t = sum(F(1, p) for p in primes)
    r = F(1, min(primes))
    cases = 0
    for T in (127, 17, 61):
        rho = F(max(primes)**2, T)
        R = 4*t*t*rho+2*r+F(2, T)
        starts = (0, 5, 35, T)
        for residues in product(range(5), range(7), (0, 1, 10)):
            rows = [[[int((y+x-b) % p == 0) for x in range(T)]
                     for p, b in zip(primes, residues)] for y in starts]
            D = [list(map(sum, zip(*row))) for row in rows]
            G = list(map(loss, D))
            W = list(map(mean, G))
            U = [[int(x > 0) for x in d] for d in D]
            for i, j in combinations(range(len(starts)), 2):
                h = starts[j]-starts[i]
                for p, left, right in zip(primes, rows[i], rows[j]):
                    expected = F(1, p) if h % p == 0 and not plant else 0
                    check(abs(dot(left, right)-expected) <= F(1, T),
                          "diagonal", T, residues, p, h, dot(left, right), expected)
                dist = sum((x-y)**2 for x, y in zip(G[i], G[j])) / (T*t*t)
                H = dot(D[i], D[j])-dot(G[i], G[j])
                E = dot(U[i], D[j])+dot(U[j], D[i])
                check(H <= E <= 2*H and
                      abs(H-(t*t*dist+W[i]+W[j])/2) <= R,
                      "reciprocidad", T, residues, h)
                for mask in range(1, 8):
                    selected = [k for k in range(3) if mask >> k & 1]
                    a = sum(F(1, primes[k]) for k in selected)
                    d = list(map(sum, zip(*(rows[j][k] for k in selected))))
                    g = loss(d)
                    e = dot(U[i], d)
                    for z, cost in ((i, e), (j, 0)):
                        cross = dot(g, G[z])
                        check(cross >= a*t*(1-rho)-a*r-W[z]-cost,
                              "producto", T, residues, h, mask)
                        err = dot(g, g)-2*a*cross/t+(a/t)**2*dot(G[z], G[z])
                        bound = 4*a*a*rho+2*a*(a*r+W[z]+cost)/t
                        check(err <= bound, "aproximación", T, residues, h, mask)
                    check(dist <= 16*rho+8*r/t+4*(W[i]+W[j]+e)/(a*t),
                          "distancia", T, residues, h, mask)
                    cases += 1
            for k in range(1, len(starts)+1):
                total = list(map(sum, zip(*D[:k])))
                var = dot(total, total)-2*k*t*mean(total)+(k*t)**2
                check(var <= k*t+k*k*R, "varianza", T, residues, k)
    return cases


def relaxed():
    count = 0
    for primes, L in (((5, 7), 2), ((7, 11), 4)):
        t = sum(F(1, p) for p in primes)
        for m in range(2, min(primes)+1):
            labels = primes*L
            law = {}
            for bits in product((0, 1), repeat=len(labels)):
                prob = F(1, m*m)
                for p, bit in zip(labels, bits):
                    prob *= F(m if bit else p-m, p)
                if sum(bits) == 1:
                    prob += F(m-1, m*labels[bits.index(1)])
                if not any(bits):
                    prob += 1-F(1, m*m)-L*t*F(m-1, m)
                law[bits] = prob
            check(sum(law.values()) == 1 and min(law.values()) >= 0, "ley", m)
            for i, p in enumerate(labels):
                check(sum(v for b, v in law.items() if b[i]) == F(1, p), "media", i)
                for j in range(i):
                    prob = sum(v for b, v in law.items() if b[i] and b[j])
                    check(prob == F(1, p*labels[j]), "pareja", i, j)
            for j in range(1, L):
                e = sum(v*sum(b[2*j:2*j+2]) for b, v in law.items() if any(b[:2]))
                check(e <= t/m, "traslado", j, m)
            count += len(law)
    return count


def threshold():
    # Parámetros abstractos para comprobar el signo del criterio estricto.
    t, k = F(1, 4), 5
    rho = r = eta = lam = F(1, 10**7)
    a0 = t
    R = 4*t*t*rho+2*r+2*r
    d2 = 16*rho+8*r/t+4*(2*lam+eta)/t
    b = t*(1-rho-r/t-lam*a0/t**2-(k-1)**2*d2/2)-lam*a0
    margin = k*b*b-(1+rho)*(t+k*R)
    check(b > 0 and margin > 0, "umbral", b, margin)
    return float(margin)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    print("CONTROL_OK", "comparaciones", arithmetic(args.self_test),
          "átomos", relaxed(), "margen", threshold())
