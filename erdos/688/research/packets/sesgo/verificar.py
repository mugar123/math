"""B-76. Controles exactos de exponentes, filas y corrección de Fourier."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod, isqrt


def check(ok, label):
    if not ok:
        print("VIOLATION:", label)
        raise SystemExit(10)


def powers():
    beta = F(596968, 10**6)
    x = 1 / beta
    gap = x**3 - 4*x + 2
    check(x > F(3, 2) and gap > 0, "rama de Katz y Tao")
    d = F(9, 25)/(1-beta)
    check(F(88, 100) < d < F(9, 10), "corte para 9/25")
    print("beta", beta, "margen cúbico", float(gap), "d", float(d))
    for theta in (F(9, 25), F(41, 100)):
        kexp = F(1, 200)
        loss = F(12, 200) + 3*kexp - theta/4
        check(loss < 0 and 2*theta < F(88, 100), "potencias espectrales")
        print("theta", float(theta), "exponente de error", float(loss))


def prime(x):
    return x >= 2 and all(x % j for j in range(2, isqrt(x)+1))


def rows():
    tested = 0
    for n in (71, 257, 1024, 4093, 16381):
        ps = [p for p in range(2, n) if n**9 < p**25 <= (2**25)*n**9 and prime(p)]
        qs = [q for q in range(isqrt(n)+1, n) if q**20 <= n**19 and prime(q)]
        for mode in range(3):
            D = [0]*(n+1)
            for q in qs:
                a = (1, q, (q*q//7 + n) % q + 1)[mode]
                for i in range(a, n+1, q):
                    D[i] += 1
            for mask in (lambda i: True, lambda i: i % 7 < 3, lambda i: D[i] > 1):
                w = [v if mask(i) else 0 for i, v in enumerate(D)]
                for p in ps:
                    excess = [p*sum(w[j::p])-sum(w) for j in range(p)]
                    check(sum(map(abs, excess)) == 2*sum(max(0, z) for z in excess),
                          f"recorte n={n},p={p}")
                    check(sum(map(abs, excess)) <= 2*p*sum(w), "masa")
                    tested += 1
    print("filas y máscaras, casos por módulo", tested)


def subsets(S):
    for j in range(len(S)+1):
        yield from combinations(S, j)


def equality_cases():
    # Tras fijar un punto en cero, todo soporte candidato está en la ventana.
    cases = 0
    for m in (13, 17, 35, 77, 143):
        for length in range(1, min(6, (m-1)//3)+1):
            window = tuple(j for j in range(1-length, length) if j)
            for extra in subsets(window):
                points = (0,) + extra
                if any(min((x-y) % m, (y-x) % m) >= length
                       for x in points for y in points):
                    continue
                check(max(points)-min(points) < length, "diámetro modular")
                if len(points) == length:
                    for q in (1, 487):
                        support = {(q*x) % m for x in points}
                        starts = [a for a in support if (a-q) % m not in support]
                        check(starts == [q*min(points) % m], "origen modular")
                cases += 1
    print("soportes compatibles con la ventana de diferencias", cases)


def spectral(mutate):
    # Fila real en [1,1000] con origen 50 y paso 487, de longitud dos.
    q, n, origin = 487, 1000, 50
    check(prime(q) and len(range(origin, n+1, q)) == 2, "fila de referencia")
    primes = (5, 7, 11)
    T = F(1, 3)
    c = {(): 1}
    full = {(): F(1)}
    erased = restored = 0
    for S in subsets(primes):
        if not S:
            continue
        m = prod(S)
        for coords in product(*(range(1, p) for p in S)):
            key = tuple(zip(S, coords))
            phase = q*sum(a*(m//p) for p, a in key) % m
            check(gcd(phase, m) == 1, "carácter primitivo")
            # |cos(pi phase/m)| >= |m-2 phase|/m
            lower = F(abs(m-2*phase), m)
            bad = lower < T**len(S)
            subtotal = sum(c[A] for A in subsets(key) if A != key)
            c[key] = -subtotal if bad else 0
            if mutate and bad and len(S) == 1:
                c[key] = 0
            total = sum(c[A] for A in subsets(key))
            check(not bad or total == 0, f"anulación de frecuencia {key}")
            erased += int(bad)
            restored += int(total != 0 and c[key] == 0 and subtotal != 1)
            # h_p=(1_{0}-1/p)/8, coeficientes no triviales 1/(8p).
            full[key] = F(total, 8**len(S)*m)
            check(abs(full[key]) <= lower, "envolvente de la fila")
            check(abs(total) <= (2*len(primes))**len(S), "recurrencia")
    for S in subsets(primes):
        entries = {k:v for k,v in full.items() if all(p in S for p,a in k)}
        check(sum(abs(v) for k,v in entries.items() if k) < 1, "positividad")
        for key,v in entries.items():
            check(entries[tuple((p,p-a) for p,a in key)] == v, "simetría")
        for p in S:
            bias = sum(entries[((p,a),)] for a in range(1,p))/p
            check(bias > 0, "sesgo unilateral")
    check(erased > 0 and any(c[k] for k in c if len(k)>1), "correcciones conjuntas")
    print("caracteres", len(full), "borrados", erased, "otros pesos modificados", restored)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    spectral(args.self_test)
    equality_cases()
    powers()
    rows()
    print("CONTROL_OK")
