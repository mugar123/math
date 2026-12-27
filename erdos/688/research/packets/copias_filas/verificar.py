#!/usr/bin/env python3
"""B-253. Pruebas exactas del recorte, las copias y la elección de factores."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def intervalos():
    for P in (7, 11, 13, 17, 19, 23, 29, 43):
        primes = tuple(r for r in range(P+1, 2*P+1)
                       if all(r % a for a in range(2, isqrt(r)+1)))
        yield P, primes


def casos(P, S):
    # Centro fuera del extremo, coincidencias dispersas y representante M.
    for n in (1, P**2, P**2+1, 2*P**2, P**3-1):
        for h in (0, 1, n, n//3, 2*P**2):
            yield n, {p: h % p for p in S}
        yield n, {p: (p//2)**2 % p for p in S}
    if P == 13:
        for a in product(range(3), repeat=len(S)):
            yield P**3-1, dict(zip(S, a))


def marcas(mut):
    tot = Counter()
    for P, S in intervalos():
        s = len(S)
        for r in S:
            root = Counter((p*q) % r for p, q in combinations(S, 2)
                           if r != p and r != q)
            check(all(2*v <= s for v in root.values()), "residuos", r)
        for n, a in casos(P, S):
            K = (n+P**2-1)//P**2
            D = Counter(i for p in S for i in range(a[p] or p, n+1, p))
            U = sum(x*(x-1)*(x-2) for x in D.values() if x*x <= 4*s)
            star = sum(x*(x-1)*min(max(0, x-2), 2*K) for x in D.values())
            check(star**2 <= 24**2*s**5*K, "cota", P, n, a)
            check(s > K*K or U <= star, "recorte", P, n, a)
            if any(x > 2*K+2 for x in D.values()):
                tot["recorte"] += 1
            J = 0
            for p, q in combinations(S, 2):
                M = p*q
                z = a[p]+p*((a[q]-a[p])*pow(p, -1, q) % q)
                z = z or M
                tot["vertical"] += (z == M)
                marks = {}
                for t, i in enumerate(range(z, n+1, M)):
                    check(t < K, "largo", P, n, M)
                    others = [r for r in S if r not in (p, q) and i % r == a[r]]
                    check(len(others)+2 == D[i], "grado", i)
                    for r in others[:2*K]:
                        check(r not in marks, "doble", M, r)
                        marks[r] = t
                J += len(marks)
                for j in range(K):
                    Y = z+j*M
                    cap = Counter()
                    for r, t in marks.items():
                        tau = t+j if mut else t-j
                        check((Y+tau*M) % r == a[r], "signo", M, z, r, t, j)
                        check(-K < tau < K, "intervalo")
                        tot["negativas"] += (tau < 0)
                        tot["fuera"] += (Y > n)
                        cap[tau] += 1
                    check(all(m <= 2*K for m in cap.values()), "tope")
            check(2*J == star, "factor dos", n, a)
            tot["casos"] += 1
            tot["marcas"] += J
    check(min(tot[k] for k in ("vertical", "recorte", "negativas", "fuera")) > 0,
          "casos frontera", tot)
    return dict(tot)


def orbitas():
    count = 0
    for K in range(1, 8):
        A = range(-5, 6)
        for mask in range(2**len(A)):
            L = [j for i, j in enumerate(A) if mask >> i & 1]
            for t in range(K):
                part = [j for j in L if j % K == t]
                if K*len(part) <= len(L):
                    break
            check(K*len(part) <= len(L), "grado")
            for b in L:
                if all(b-j in L for j in range(K)):
                    C = [c for c in part if b-K < c <= b]
                    check(len(C) == 1, "bloque de índices", b, part)
                    c = C[0]
                    # h=Y²−X−1 tiene h(8,3)=0, T^b h(8,3-8b)=0.
                    M, z, j = 8, 3-8*b, b-c
                    check((z+j*M+c*M)**2-M-1 == 0, "traslado de factor")
                    count += 1
    return count


def rango(A, r):
    A = [[x % r for x in row] for row in A]
    j = 0
    for i in range(len(A[0])):
        k = next((h for h in range(j, len(A)) if A[h][i]), None)
        if k is None:
            continue
        A[j], A[k] = A[k], A[j]
        for h in range(j+1, len(A)):
            c = A[h][i]*pow(A[j][i], -1, r) % r
            A[h] = [(x-c*y) % r for x, y in zip(A[h], A[j])]
        j += 1
    return j


def polinomios():
    count = 0
    for r in (13, 17, 19, 23, 29):
        for ell in range(1, 6):
            for K in range(1, 4):
                M = [[x**i * ((5-t*x) % r)**j for i in range(ell+1)
                      for j in range(ell+1-i)]
                     for x in range(r) for t in range(1-K, K)]
                check(rango(M, r) <= (2*K-1)*(ell+1), "rango de las rectas")
                count += 1
        # F=(Y−3X+1)(Y+11X−5). Dirección racional, mala reducción y raíces.
        bad = clean = 0
        for tau in range(-9, 10):
            Z = (-tau-3)*(11-tau)
            if not Z or Z % r == 0:
                bad += int(Z != 0)
                continue
            for a in range(r):
                roots = [x for x in range(r) if ((a-tau*x-3*x+1)
                         * (a-tau*x+11*x-5)) % r == 0]
                check(len(roots) <= 2, "raíces", r, tau, a)
                clean += 1
        check(clean > 0 and (r != 13 or bad > 0), "dirección mala", r)
    for d in range(1, 2049):
        J, h = comb(2*d+2, 2), comb(d+2, 2)
        check(J-h < 3*h and J <= 6*d*d and 2*d+1 <= 4**d, "palomar", d)
    # La suma incluye el coste excepcional de grados 48d+4d, dos sentidos.
    threshold, scale = 23, 5
    exceptions = 4+2*(48+4)
    coefficient = next(c for c in range(1, 50)
                       if threshold*scale**2+4*(1+scale) <= c*scale**2)
    check(coefficient == 24 and exceptions < threshold*scale, "absorción")
    ratio = 2*10**13 * (3*coefficient) * isqrt(4000000)
    check(ratio*1000 == 288*10**19 and ratio < 10**19, "interfaz")
    return count


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        cases = marcas(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        n = orbitas()
        m = polinomios()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK copias", cases, "bloques", n, "matrices", m)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
