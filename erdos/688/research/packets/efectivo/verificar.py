#!/usr/bin/env python3
"""B-240. Comparaciones racionales y pruebas de regresión de las cuentas finitas."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, isqrt, lcm


class Fallo(Exception):
    pass


def check(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def log_corto(x):
    """Serie de log x en z=(x-1)/(x+1), con 1 <= x <= 2."""
    check(1 <= x <= 2, "reducción de log", x)
    z = Q(x - 1, x + 1)
    n = 20
    bajo = sum(2 * z ** j / j for j in range(1, 2 * n, 2))
    resto = 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z))
    return bajo, bajo + resto


def log_intervalo(x):
    x = Q(x)
    check(x >= 1, "dominio de log", x)
    k = 0
    while x > 2:
        x /= 2
        k += 1
    a, b = log_corto(x)
    c, d = log_corto(2)
    return a + k * c, b + k * d


def log_inf(x):
    return log_intervalo(x)[0]


def log_sup(x):
    return log_intervalo(x)[1]


def ensayo_previo():
    # Decimales del §5 en unidades de 10^(-8). Distingo las dos cotas de e.
    u, v, eta, tau, sigma, rho = (Q(k, 10**8) for k in (
        36787950, 36787960, 20, 10363940, 10363970, 10364000))
    L = 10**9
    y = 1 - eta / 2
    e0 = sum(Q(1, factorial(k)) for k in range(11))
    e1 = Q(5, 2) + Q(2, 9)
    check(1 - e1 / 3 == Q(5, 54) > Q(30, L), "frontera inferior")
    check(1 - 1 / (u * e0) == Q(120851, 806400120851) > (10 / u + 9) / L,
          "techo en u")
    check(Q(9, 25) < 1 / e1 < 1 / e0 < u < v < y < 1, "bandas del ensayo")
    m, t = Q(1, 5000000), Q(1, 12500000)
    check(1 - u / v - 10 / (u * L) == Q(16554577, 67667681654100) > m,
          "masa de la banda del ensayo")
    check(1 - y - 10 / (y * L) == Q(8999999, 99999990000000) > t,
          "cola del ensayo")
    margenes = (eta / 2, u, 1 - tau - 2 * v, tau + 1 - 3 * v - 2 * eta,
                tau - eta, sigma, sigma - tau, Q(1, 4) - tau)
    check(tuple(d * L for d in margenes) ==
          (100, 367879500, 160601400, 200, 103639200, 103639700, 300, 146360600),
          "exponentes de los ocho restos")
    check(0 < eta < tau < sigma < rho < Q(1, 8) and 3 / e0 - 1 < tau,
          "orden de potencias")
    q, k = Q(1, 2**100), Q(1, 10**14)
    check(q < min(t, m, k, Q(1, 12)) and m * (m - q) >= 2 * k,
          "pesos, diagonal y redondeo")
    check((3 + 6 * k) * q < k**2 and q * L < Q(1, 16), "coste del ensayo")
    check(q + 2 * (2 * q * L + q) < Q(5, 8), "coste de descenso")


def factoriales():
    # Chebyshev con un cociente de cinco factoriales.
    franjas = tuple(j - j // 2 - j // 3 - j // 5 + j // 30 for j in range(30))
    check(Q(1, 2) + Q(1, 3) + Q(1, 5) - Q(1, len(franjas)) == 1 and
          set(franjas) == {0, 1} and franjas[:6] == (0, 1, 1, 1, 1, 1),
          "valores en un período")
    c0 = sum(log_inf(d) / d for d in (2, 3, 5)) - log_sup(30) / 30
    c1 = sum(log_sup(d) / d for d in (2, 3, 5)) - log_inf(30) / 30
    check(Q(".9212") < c0 < c1 < Q(".9214") and log_inf(6) > 1, "constante")
    a, b = Q(".921"), Q("1.106")
    check(c0 - Q(5 * 51, 2**50) - Q(50, 2**25) > a, "theta inferior")
    check(6 * c1 / 5 + Q(5 * 51**2, 2**50) < b, "psi superior")
    for t, tope in ((440, Q("1.12")), (998, Q("1.111"))):
        check(Q(t, 2 ** (t // 2)) + b * (1 + Q(4, t)) < tope, "pi", t)
    eps = Q(1, 10**6)
    check(Q(101, 2**100) + Q(100, 2**50) + Q(6, 2**25) < eps, "cola de potencias")
    check(b + 2 * eps < Q("1.107"), "resto de Abel")
    bajo = Q()
    for j in (1, 2, 3):
        v = (j + 1) * a / b - j
        check(0 < v < 1, "límites de la integral inferior", j)
        bajo += a * log_inf(1 + v / j) - b * v / (j + 1)
    check(bajo > Q(".127"), "parte fraccionaria inferior")
    K = 1 + log_sup(500) - sum(Q(1, j) for j in range(1, 501)) + Q(1, 500)
    check(K < Q(".424") and b + K * (b + 2 * eps) < 2, "integral media")
    return a, b, eps


def banda_y_traslado(a, b, eps):
    L = 1000
    e0 = sum(Q(1, factorial(j)) for j in range(16))
    e1 = e0 + Q(17, 16 * factorial(16))
    check(Q("2.7") < e0 < e1 and Q(".367") < 1/e1 < 1/e0 < Q(".36788"),
          "intervalo para 1/e")
    a0 = 1/e1 - Q("1.12")/L
    check(a0 > Q(".36") and Q("1.12") * e0 > Q("1.107") / a0, "corte inferior")
    factor = Q(7, 4)
    check(log_sup(factor) < Q(".56") and
          1/e0 + log_sup(factor)/L < Q(".3685"), "corte superior")
    check(Q(2*L, 2**500) < eps, "potencias omitidas en el techo")
    techo = ((Q("1.111") + eps) * Q(".369") - Q(".127")
             + Q(".424") * Q(".633") + Q(2, 367) + 2 * eps)
    check(techo < log_inf(factor), "cancelación del extremo superior")
    check(log_sup(3) < 2, "cola n/3")
    mitad, tercio = Q(".557"), Q(".372")
    for d, meta in ((2, mitad), (3, tercio)):
        check(Q("1.111") * L / (d * (L - 2)) < meta, "pi(n/d)", d)
    B = Q("3.05")
    check((2 - B) * a + mitad + (B - 2) * tercio < -Q(".019")
          and Q(2*L, 2**360) < Q(".019"), "tope de peso")
    ratio = Q("1.21")
    check(log_sup(ratio) < Q("1.5") and ratio * a - b > Q(".37") * Q(".02"),
          "tamaño mínimo de la primera banda")
    apoyo = Q(".17")
    check(log_inf(Q(44, 37)) - Q("1.107") / 370 > apoyo,
          "masa de la banda de apoyo")
    check(Q("1.12") / Q(".44") < 3, "tamaño de la banda de apoyo")
    check(Q(1, 2**70) < Q(".001") and 3 * (1 + Q(1, 2**140)) + 1 < 5,
          "pares en la ventana")
    check(Q(".02")**3 * 2**80 / L**3 > 5000, "tercer momento")
    y = Q(".0313")
    check(Q(9, L**2) + y / 2**80 < Q(".001") * apoyo**2, "diagonal de apoyo")
    check(Q(".999")**3 * apoyo > y * (B + Q(".001")) * Q("1.001") * ratio**3,
          "exceso por Hölder")
    check(2 * B / Q("2.7")**14 < Q(".00001"), "borde desplazado")
    return e0, factor, B, y


def descenso(e0, factor, B, y):
    L, eps = 1000, Q(1, 10**6)
    check(log_sup(250) < 6 and 1/(Q(1, 2) - Q(6, 250)) + Q(1, 250) < Q("2.11"),
          "criba elemental")
    check(log_sup(1000) < 7 and Q(1) - 2 * Q(".3685") - Q(7, L) >= Q(".256"),
          "longitud mínima cribada")
    check(eps * L * 2**263 > 1 and (Q(".004") + 2 * eps) * L / 2**80 < Q(".00001"),
          "redondeo de la franja añadida")
    check(1 / (1 - Q(".00001")) + Q(1, 2**500) < Q("1.001"),
          "coste medio de una clase nueva")
    v, c = Q("8.3"), Q(".0312")
    check(Q("2.11") * Q("1.001") < v * Q(".256"), "coste de los primos nuevos")
    check(y - 2 * eps * v - Q(".00001") > c, "suma de costes")
    check(Q(".0007") < c / (v * factor**3) and c / v < Q(".004"), "distancia")
    for k, huecos in (("0", ".0019"), (".0005", ".0005"), (".0006", ".00025")):
        check(c / factor**3 > v * Q(k) + B * Q(huecos), "huecos", k)
    check((Q(".10364") + 1 - 3 / e0) * 4600000 > log_sup(2000),
          "umbral del ejemplo")


def recorte():
    # Márgenes de la extensión condicional del §7.
    L, B = 1000, Q("3.05")
    beta, r0 = Q(".17"), Q(".02")
    cap = Q(1, 10**9)
    check(Q(L**3, 2**80) < cap and r0**3/cap > 5000, "dominio de la mejora")
    check(6 * B < 5**2 and 5 * Q("1.21") / beta < 36, "cola de grado alto")
    relativo = Q(".0313") * Q("1.21") / (10**5 * r0 * beta)
    check(relativo + Q(36, 2**130) + Q(1, 2**70) < Q(".001"), "cruce retenido")
    check(Q(9, L**2) + Q(".0313") * cap / L**3 < Q(".001") * beta**2,
          "diagonal retenida")
    check((Q(".004") + Q(2, 10**6)) * cap / L**2 < Q(".00001"),
          "intervalo en la mejora")
    check(L**5 / Q("2.7")**80 < cap**2, "elección de la escala condicional")
    # Dos centros de grado 9, con dos primos comunes entre los 16 de la franja.
    n, h = 1000, 257
    P = [p for p in range(13, 100) if es_primo(p)][:16]
    s = len(P)
    check(min(P)**25 > n**9 and s == 16, "corte de la prueba de grado")
    u = 1 + P[0]*P[1]
    clases = {p: 1 if k < 9 else u for k, p in enumerate(P)}
    grados = {i: sum((i-clases[p]) % p == 0 for p in P) for i in range(1-h, n)}
    for j in range(1, h+1):
        altos = {i: grados[i-j] for i in range(1, n+1) if grados[i-j]**2 > 4*s}
        check(altos.get(1+j) == altos.get(u+j) == 9, "centros", j)
        check(sum(altos.values()) <= 2*s and sum(x*x for x in altos.values()) <= 2*s*s,
              "recorte alto", j)
    return h


def mu_phi(n):
    primos = [p for p in range(2, n + 1) if n % p == 0 and es_primo(p)]
    mu = 0 if any(n % (p*p) == 0 for p in primos) else (-1)**len(primos)
    return mu, sum(gcd(n, k) == 1 for k in range(1, n+1))


def es_primo(n):
    return n >= 2 and all(n % k != 0 for k in range(2, isqrt(n)+1))


def cuadrados():
    datos = {n: mu_phi(n) for n in range(1, 33)}
    casos = 0
    for z in range(1, 33):
        D = range(1, z+1)
        G = sum(Q(datos[d][0]**2, datos[d][1]) for d in D)
        check(G >= sum(Q(1, i) for i in D), "radicales", z)
        v = {d: Q(*datos[d])/G for d in D}
        b = {d: d * sum(datos[j//d][0] * v[j] for j in range(d, z+1, d)) for d in D}
        check(b[1] == 1 and max(map(abs, b.values())) == 1, "pesos de Selberg", z)
        for i in D:
            check(sum(b[d] / d for d in range(i, z+1, i)) == v[i], "inversión", z, i)
        check(sum(b[d]*b[e]/lcm(d, e) for d in D for e in D) == 1/G, "forma", z)
        for inicio, longitud in ((z, 1), (2*z, z+1), (5*z+1, z*z+3)):
            intervalo = range(inicio+1, inicio+longitud+1)
            N = sum(map(es_primo, intervalo))
            total = sum(sum(b[d] for d in D if m % d == 0)**2 for m in intervalo)
            check(N <= total and abs(total-longitud/G) <= z*z, "intervalo", z, inicio)
            casos += 1
    return casos


def cruces(mutar):
    casos = giros = 0
    for n, S, T, R, h in ((6, (2,), (3,), (), 6),
                          (20, (5, 7, 11), (13, 17, 19), (3,), 257)):
        I = range(1, n+1)
        P = S + T
        A = P + R
        m, t = sum(Q(1, p) for p in S), sum(Q(1, p) for p in T)
        apoyos = (tuple(1 for _ in I), tuple(20 + (i % 3) for i in I))
        for w in apoyos:
            W = sum(w)
            M = {p: max(sum(w[i-1] for i in I if i % p == r)
                        for r in range(p)) for p in P}
            check(sum(M.values()) < W, "precio estricto", n, w)
            for residuos in product((0, 1), repeat=len(A)):
                a = {p: r + 10**15*p for p, r in zip(A, residuos)}
                G = {i for i in I if all((i-a[p]) % p for p in A)}
                # En un traslado j, el grado del sitio i solo depende de i-j.
                grados = {k: tuple(sum((k-a[p]) % p == 0 for p in lista)
                                   for lista in (S, T, R)) for k in range(1-h, n)}
                xy = x3 = y2 = yoff = exceso = nuevos = 0
                for j in range(1, h+1):
                    antiguos = perdidos = 0
                    for i, wi in enumerate(w, 1):
                        x, y, d = grados[i-j]
                        xy += wi*x*y
                        x3 += wi*x**3
                        y2 += wi*y*y*(x > 0)
                        yoff += wi*y*(y-1)
                        exceso += wi*max(0, x+y-1)
                        antiguos += wi*(x+y)
                        nuevos += wi*d
                        if x + y + d == 0:
                            check(i <= j or i-j in G, "pérdida de borde", n, i, j)
                            perdidos += wi
                    check(antiguos <= sum(M.values()) and
                          perdidos <= max(w)*(j+len(G)), "traslado", n, j)
                    giros += 1
                den = W*h
                check(abs(Q(xy, den)-m*t) <= Q(len(S)*len(T), h), "pares", n)
                check(x3 <= h*max(w)*len(S)**3 + den * (3*(m*m + Q(len(S)**2, h))+1),
                      "ternas", n)
                check(Q(yoff, den) <= t*t + Q(len(T)**2, h), "apoyo", n)
                check(xy**3 <= x3*y2*exceso, "Hölder", n)
                rhs = yoff + (0 if mutar else exceso)
                check(y2 <= rhs, "diagonal en el apoyo, n =", n, Q(y2, den), ">", Q(rhs, den))
                check(nuevos <= W*sum(1 + Q(h, p) for p in R) and
                      exceso < h*max(w)*(len(G)+h)+nuevos, "presupuesto", n)
                casos += 1
    return casos, giros


def frontera():
    # 1 (mod 2), 2 (mod 3), 4 (mod 5). El extremo 2 desaparece al subir el corte.
    a = {2: 1, 3: 2, 5: 4}
    def libres(corte, j):
        return {i for i in range(1, 6)
                if all((i-j-r) % p for p, r in a.items() if p > corte)}
    check(not libres(Q(19, 10), 0) and libres(2, 0) == {1, 3},
          "primo de frontera")
    check(libres(Q(19, 10), 1) == {1}, "traslado con coste")
    check(2*5*(Q(2, 1)/Q(19, 10)-1) < len(libres(2, 0)), "coste sin redondeo")


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true", help="omitir la diagonal en el apoyo")
    args = cli.parse_args()
    try:
        ensayo_previo()
        parametros = factoriales()
        descenso(*banda_y_traslado(*parametros))
        centros = recorte()
        intervalos = cuadrados()
        frontera()
        casos, giros = cruces(args.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK intervalos", intervalos, "casos", casos, "traslados", giros,
          "dos_centros", centros, "log_n_min 1000 ejemplo 4600000")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
