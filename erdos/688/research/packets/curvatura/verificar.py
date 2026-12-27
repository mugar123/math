#!/usr/bin/env python3
"""B-241. Altura, curvatura, menores y cambio de escala. Solo aritmética exacta."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def constantes():
    # log 2 < 0.694, log 1.21 < 0.2, por sumas parciales de la exponencial.
    def parcial(x, k):
        return sum(x**j / factorial(j) for j in range(k + 1))

    log2 = Q("0.694")
    e = parcial(Q(1), 12)
    check(parcial(log2, 6) > 2 and parcial(Q("0.2"), 3) > Q("1.21"),
          "logaritmos para alturas")
    check(e**360 > 10**150 and e**131 > 10**50, "tamaño inicial")
    check(2 + Q("0.4") / 360 < Q("2.002"), "tamaño de coordenadas")
    check(1 + 1/e**263 <= Q("1.001"), "techo")
    check(Q("50.05") * 1000 * 10**28 < e**80, "K/s")
    check(5 * Q(1, 10**14) + 2/e**131 < Q("0.01"), "recta")
    check(Q("2.002") + Q(25, 9) < Q("4.8") and e**72 > 3, "intercepto")

    # H(32d) <= 600 d² para d >= 2. Usar d<=2^d y 1800<=2^(11d/2).
    check(1800 <= 2**11 and Q(15, 2)*log2 < Q("0.02")*360,
          "logaritmo de 3J")
    check((32 * Q("2.002") + Q("0.02")) * Q(63, 961) < Q("4.21"),
          "caja del múltiplo")
    check(Q("4.21") + 33*log2/360 + Q("0.02") < Q("4.30"),
          "altura del factor")
    check(4*log2/360 < Q("0.008") and
          Q("6.31")*3 + 2*log2/360 < 19, "curvatura")
    for d in range(2, 501):
        h = comb(32*d+2, 2)
        b = comb(31*d+2, 2)
        check(h <= 600*d*d and 961*(h-b) <= 63*b, "dimensión y rango", d)
    z = Q("7.7")
    a = Q("0.29")
    check(Q(2, 10000) + 2*Q("2.002")/3 < Q("1.34"), "plano")
    check(z*z > Q("5.36") + 2*z/a and z > 1/a, "raíz del plano")
    y = Q("2.1")
    check(Q(2, 10000) + Q("2.002") < Q("2.01"), "curva")
    check(y*y > Q("4.02")*101/99 + y/99 and y > Q(1, 198), "raíz de la curva")
    check(y + 19*a < z and 35*a*a+101*a < 33, "poda")
    check(z + Q(99, 10**14) < 8, "filas sueltas")

    # Cambio de escala en U, sin evaluar log n en los enteros del teorema.
    x = Q("0.0175")
    check((8*x)**2 < Q("0.02") / Q("1.001"), "lambda")
    check(x*x*e**80 > 1000, "lambda mayor que uno")
    check(x * 1000**2 * 32 * 10**9 < e**40, "presupuesto de U")
    v = Q("0.00755")
    check(x*x*Q(4, 7)**3 > v*v, "escala U")
    check(Q("0.999")**3 * Q("0.17") >
          Q("0.0313") * Q("3.051") * Q("1.001") * Q("1.21")**3,
          "Hölder")
    c = Q("0.0312") * v
    d = Q("0.000020")
    check(c > Q("8.3") * Q("0.000028") and
          c > (Q("8.3")+Q("3.05"))*d, "márgenes")
    check(3/e-1 < 2*Q("0.052") and e**15 > 1600000 and
          Q(32, 1600000) == d, "potencia pura")
    return c/Q("8.3"), (c-Q("8.3")*d)/Q("3.05")


def grado(n, S, residuos):
    x = [0] * (n + 1)
    for p, a in zip(S, residuos):
        for i in range(1+(a-1) % p, n+1, p):
            x[i] += 1
    return x


def curvatura(mutacion):
    # G=(Y+tX-a)(1+X)+b(X-M)^2, con a=z+tM. Para cada r|b,
    # la primera recta es componente módulo r. M y z son de una fila real.
    S = (101, 103, 107, 109, 113)
    M = S[0] * S[1]
    z = 71
    t = 3
    a = z + t * M
    b = S[2] * S[3]
    D = grado(50000, S, (a, a, a, a, a+1))
    check(D[a] == 4 and D[a]**2 <= 4*len(S), "sitio con marcas", D[a])
    gx, gy = t * (M+1), M+1
    gxx, gxy, gyy = 2*(t+b), 1, 0
    k = gy*gy*gxx - (1 if mutacion else 2)*gx*gy*gxy + gx*gx*gyy
    for r in S[2:4]:
        check(all((b*(X-M)**2) % r == 0 for X in range(r)), "recta", r)
        check(k % r == 0, "factor modular y numerador de curvatura", r, k % r)
    check(k == 2*b*(1+M)**2 and k != 0, "curvatura entera")
    # Parabola con rebaja de grado, reducible singular, inflexión de la cúbica.
    n = 0
    for r in (3, 5, 7, 11, 13):
        for i, t0, j, c0 in product(range(r), range(r), range(r), range(2)):
            # (Y+t0 X-j)(c0 X+Y*r+h)+r X^2 en el punto (i,j-t0*i) módulo r.
            h = (-i if j % 2 else j)
            Q0 = c0*i + h
            px, py = t0*Q0, Q0
            pxx, pxy, pyy = 2*t0*c0+2*r, c0+t0*r, 2*r
            check((py*py*pxx-2*px*py*pxy+px*px*pyy) % r == 0,
                  "factor tras reducción", r, i, t0, j, c0)
            n += 1
    # y=x^3 tiene K=-6x. Dos primos dividen K fuera de la inflexión en x=0.
    check([x for x in range(-9, 10) if -6*x == 0] == [0] and
          (-6*35) % 35 == 0, "inflexión")
    return k, n


def det(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    d, sign = 1, 1
    for i in range(n-1):
        if not a[i][i]:
            k = next((k for k in range(i+1, n) if a[k][i]), None)
            if k is None:
                return 0
            a[i], a[k] = a[k], a[i]
            sign = -sign
        for j in range(i+1, n):
            for k in range(i+1, n):
                x = a[i][i]*a[j][k]-a[j][i]*a[i][k]
                value, rem = divmod(x, d)
                check(rem == 0, "división en determinante", i, j, k)
                a[j][k] = value
        d = a[i][i]
    return a[-1][-1]*sign


def estimar(points, monomials, prime, D, c, forbidden):
    J = len(monomials)
    check(J == len(points), "grupo cuadrado")
    delta = abs(det([[x**i*y**j for i, j in monomials] for x, y in points]))
    check(delta > 0, "rango")
    valuation = 0
    while delta % prime == 0:
        valuation += 1
        delta //= prime
    groups = [0]*prime
    for x, y in points:
        if x % prime:
            t = ((c-y)*pow(x, -1, prime)) % prime
            if t not in forbidden:
                groups[t] += 1
    gain = sum(j//D for v in groups for j in range(v))
    lower = sum(Q(v*(v-D), 2*D) for v in groups)
    check(valuation >= gain >= lower, "valoración", prime, groups, valuation, D)
    return int(gain > 0), int(valuation == gain > 0)


def menores():
    num = gain = sharp = 0
    for l in range(2, 6):
        allmon = [(i, j) for i in range(l+1) for j in range(l-i+1)]
        for r in (3, 5, 7):
            for c in range(r):
                # Plano. Todos los puntos están en la misma recta módulo r.
                for slope in range(3):
                    pts = [(1+i, c-slope*(1+i)+r*j) for i, j in allmon]
                    a, b = estimar(pts, allmon, r, l+1, c, ())
                    num, gain, sharp = num+1, gain+a, sharp+b
                # Curvas G=Y-f(X). La componente prohibida se halla por
                # coeficientes del polinomio, no solo por evaluar en F_r.
                for d in range(2, l+1):
                    mon = [(i, j) for i, j in allmon if i < d]
                    for coeff, extra in ((1, 0), (r, 1), (r, 0)):
                        pts = [(i, coeff*i**d+extra*i**(d-1)+2*i+c)
                               for i in range(1, len(mon)+1)]
                        forbidden = ()
                        if coeff == r and (d == 2 or not extra):
                            forbidden = ((-2-extra) % r,)
                        a, b = estimar(pts, mon, r, d, c, forbidden)
                        num, gain, sharp = num+1, gain+a, sharp+b
    # Cuatro puntos caen en una recta módulo r y los otros dos no.
    mon = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    for r in (7, 11, 13, 17):
        pts = [(1, 0), (2, 0), (3, 0), (4, r), (1, 1), (2, 1)]
        a, b = estimar(pts, mon, r, 3, 0, ())
        num, gain, sharp = num+1, gain+a, sharp+b
    check(gain >= 5 and sharp > 0, "pruebas no triviales de valoración")
    return num, gain, sharp


def marcas():
    counts = [0]*5
    for n, P, S in ((97, 5, (7, 11, 13, 17, 19)),
                    (890, 10, (11, 13, 17, 19, 23, 29)),
                    (50000, 100, (101, 103, 107, 109, 113))):
        s = len(S)
        K = (n+P*P-1)//(P*P)
        check(K < P and min(S) > P and n < P**3, "rango finito")
        samples = list(product((0, 1), repeat=s))
        for center in (1, n//2, n, -1, 3*n+1):
            samples.append((center,)*s)
        for a in samples:
            D = grado(n, S, a)
            num = 0
            for i, j in combinations(range(s), 2):
                p, q = S[i], S[j]
                M = p*q
                z = 1 + (a[i]-1+p*((a[j]-a[i])*pow(p, -1, q) % q)) % M
                check(z % p == a[i] % p and z % q == a[j] % q, "origen")
                used = set()
                for t, y in enumerate(range(z, n+1, M)):
                    check(t < K, "índice", t)
                    if D[y]**2 > 4*s:
                        counts[3] += 1
                        continue
                    for k, r in enumerate(S):
                        if k in (i, j) or (y-a[k]) % r:
                            continue
                        check(r not in used and (z+t*M-a[k]) % r == 0, "etiqueta")
                        used.add(r)
                        num += 1
            lhs = sum(x*(x-1)*(x-2) for x in D if x*x <= 4*s)
            check(lhs == 2*num, "pares y ternas", n, a)
            counts[0] += 1
            counts[1] += num
            counts[2] += lhs
            counts[4] += sum(x*(x-1)*(x-2) for x in D if x*x > 4*s)
    check(counts[1] > 0 and counts[3] > 0, "marcas retenidas y descartadas")
    return tuple(counts)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        K = curvatura(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        c = constantes()
        m = menores()
        a = marcas()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK curvatura", K, "menores", m, "marcas", a, "constantes", c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
