#!/usr/bin/env python3
"""B-240. Intervalos racionales, cancelación, criba y recorte ponderado."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, gcd, isqrt, lcm


class Fallo(Exception):
    pass


def check(ok, *datos):
    if not ok:
        raise Fallo(" ".join(map(str, datos)))


def exponencial(t):
    """Suma hasta grado 48 y cola geométrica desde grado 49."""
    t = Q(t)
    check(0 <= t <= 8, "dominio de exp", t)
    a = s = Q(1)
    for k in range(1, 49):
        a *= t / k
        s += a
    return s, s + a * t / (49 * (1 - t / 50))


@lru_cache(maxsize=None)
def logaritmo(x):
    """Inversión de exp sin redondeo interior. Exigir separación en cada paso."""
    check(1 < x < exponencial(Q(8))[0], "dominio de log", x)
    den = 10**11
    i, j = 0, 8 * den
    while j - i > 1:
        k = (i + j) // 2
        a, b = exponencial(Q(k, den))
        check(x < a or b < x, "intervalo insuficiente", x, k)
        if b < x:
            i = k
        else:
            j = k
    return Q(i, den), Q(j, den)


def resto(a, b, inicio=1000):
    """Mayorar t^a exp(-bt) para t >= inicio usando el signo de su derivada."""
    m = Q(b) * inicio
    check(m >= a >= 0 and m > 0, "monotonía", a, b, inicio)
    return inicio**a * Q(10, 27)**int(m)


def lectura_previa():
    u, v, eta = Q(".36787950"), Q(".36787960"), Q(".0000002")
    tau, sigma, rho = Q(".1036394"), Q(".1036397"), Q(".10364")
    y, L = 1 - eta / 2, 10**9
    k, m, t = Q("1e-14"), Q("2e-7"), Q("8e-8")
    check(Q(9, 25) < u < v < y < 1 and 0 < eta < tau < sigma < rho, "orden")
    check(logaritmo(3)[0] - 1 > Q(30, L), "mezcla en un tercio")
    check(1 - logaritmo(1 / u)[1] > (10 / u + 9) / L, "capacidad en u")
    check(logaritmo(v / u)[0] > m + 10 / (u * L), "masa de S")
    check(logaritmo(1 / y)[0] > t + 10 / (y * L), "masa de la cola")
    e0 = sum(Q(1, factorial(j)) for j in range(11))
    check(1 - (Q(5, 2) + Q(2, 9)) / 3 == Q(5, 54) > Q(30, L)
          and 1 - 1 / (u * e0) == Q(120851, 806400120851) > (10 / u + 9) / L
          and 1 - u / v - 10 / (u * L) == Q(16554577, 67667681654100) > m
          and 1 - y - 10 / (y * L) == Q(8999999, 99999990000000) > t,
          "tabla de racionales")
    ds = (eta / 2, u, 1 - tau - 2 * v, tau + 1 - 3 * v - 2 * eta,
          tau - eta, sigma, sigma - tau, Q(1, 4) - tau)
    check([d * L for d in ds] ==
          [100, 367879500, 160601400, 200, 103639200, 103639700, 300, 146360600],
          "restos del ensayo")
    q = Q(1, 2**int(min(ds) * L))
    check(q < min(t, k, Q(1, 12)) and m * (m - q) > 2 * k, "traslado")
    check((3 + 6 * k) * q < k**2 and q * L < Q(1, 16), "ventana")
    check(q + 2 * (2 * q * L + q) < Q(5, 8), "coste del descenso")


def capas(cerrado):
    # d es una potencia prima. La sección de u tiene longitud 0, 1 o x/d-j.
    casos = 0
    d = 2**149
    check(149 * logaritmo(2)[0] > 100, "dominio del ensayo de capas")
    for bloque in range(1, 6):
        for r in (0, 1, d // 3, d // 2, d - 1):
            x = bloque * d + r
            longitud = Q()
            for j in (1, 2, 3):
                dentro = x <= (j + 1) * d if cerrado else x < (j + 1) * d
                if dentro:
                    longitud += max(0, min(1, Q(x, d) - j))
            esperado = Q(x % d, d) if d <= x < 4 * d else Q()
            check(longitud == esperado, "(11) d=2^149", f"x/d={Q(x, d)}",
                  "longitud", longitud, "!=", esperado)
            casos += 1
    return casos


def capacidad():
    a, d, eps = Q(".921"), Q("1.106"), Q("1e-6")
    # El cálculo para el periodo incluye ambos extremos y puntos no enteros.
    for j in range(120):
        x = Q(j, 2)
        b = int(x) - x // 2 - x // 3 - x // 5 + x // 30
        check(b in (0, 1) and (not 1 <= x % 30 < 6 or b == 1), "periodo", x)
    gi, gs = (sum(logaritmo(k)[i] / k for k in (2, 3, 5))
              - logaritmo(30)[1 - i] / 30 for i in (0, 1))
    check(Q(".92129202") < gi < gs < Q(".92129203") and logaritmo(6)[0] > 1,
          "Chebyshev")
    check(gi - 5 * 51 * resto(0, 1, 50) - resto(1, "0.5", 50) > a and
          6 * gs / 5 + 5 * 51**2 * resto(0, 1, 50) < d, "(7)")
    for t, meta in [(440, "1.12"), (998, "1.111")]:
        check(resto(1, ".5", t) + d * (1 + Q(4, t)) < Q(meta), "(8)", t)
    check(101 * resto(0, 1, 100) + resto(1, ".5", 100)
          + 6 * resto(0, ".25", 100) < eps and d + 2 * eps < Q("1.107"), "(9)-(10)")

    # (11) por rectángulos inferiores, contrastados con la primitiva.
    n = 512
    bajo, prim = Q(), Q()
    for j in (1, 2, 3):
        u = a * (j + 1) / d - j
        check(0 < u < 1, "cambio de signo", j)
        bajo += sum(max(0, a / (j + Q(k, n)) - d / (j + 1))
                    for k in range(1, n + 1)) / n
        prim += a * logaritmo(1 + u / j)[0] - d * u / (j + 1)
    check(bajo > Q(".12737") and prim > Q(".1278567"), "(11)")

    # Para m>=2, la cola a partir de m cuesta a lo sumo sum_{j>=m} 1/(2j²).
    for m, cola, cota in [(64, Q(1, 126), ".42293"), (500, Q(1, 500), ".423785")]:
        K = 1 + logaritmo(m)[1] - sum(Q(1, j) for j in range(1, m + 1)) + cola
        check(K < Q(cota) < Q(".424"), "(12) integral", m)
    check(d + Q(".424") * (d + 2 * eps) < 2, "(12) primitiva")

    # Serie alternada de exp(-1), independiente de la comparación de logaritmos.
    ai = sum(Q((-1)**j, factorial(j)) for j in range(18))
    af = ai + Q(1, factorial(18))
    check(Q(".367") < ai < af < Q(".36788") and 1 / af > Q("2.7"), "alfa")
    corte = ai - Q(".00112")
    check(corte > Q(".36") and Q("1.12") / af > Q("1.107") / corte, "a0")
    li, ls = logaritmo(Q(7, 4))
    check(af + ls / 1000 < Q(".3685") and 2 * resto(1, ".5") < eps, "a1")
    techo = ((Q("1.111") + eps) * Q(".369") - Q(".127") + Q(".424") * Q(".633")
             + Q(2, 367) + 2 * eps - li)
    check(techo < -Q(".0028"), "cancelación del techo")
    for k, meta in [(2, ".557"), (3, ".372")]:
        check(logaritmo(k)[1] < 2 and Q(1111, 998 * k) < Q(meta), "precio", k)
    b = Q("3.05")
    check((2 - b) * a + Q(".557") + (b - 2) * Q(".372") == -Q(".01945")
          and 2 * resto(1, ".36") < Q(".019"), "peso máximo")
    return af, a, d, b


def presupuestos(af, a, d, b):
    L, u, v = 1000, Q("1.21"), Q(".17")
    check(logaritmo(u)[1] < Q("1.5") and (u * a - d) / Q(".37") > Q(".02272"),
          "(14) franja S")
    check(logaritmo(Q(44, 37))[0] - Q("1.107") / 370 > Q(".1702798") > v
          and Q("1.12") / Q(".44") < 3, "(14) franja T")
    cap = Q("1e-9")
    check(resto(3, ".08") < cap and resto(5, ".08") < cap**2, "R y raíz de R/L")
    check(3 * (1 + resto(0, ".14")) + 1 < 5
          and Q(".02")**3 / cap == 8000, "(16) y (21)")
    c = Q(".0313")
    check(Q(9, L**2) + c * cap / L**3 < Q(".001") * v**2, "(17) diagonal")
    alta = 5 * u / v
    baja = c * u / (10**5 * Q(".02") * v)
    check(6 * b < 25 and alta < 36 and baja < Q(".000112") and
          resto(0, ".07") + baja + 36 * resto(0, ".13") < Q(".001"),
          "(15) y cruce tras el recorte")
    pago = Q(".999")**3 * v / ((b + Q(".001")) * Q("1.001") * u**3)
    check(pago > Q(".0313265") > c, "(18)")

    check(logaritmo(250)[1] < 6 and 1 / (Q(".5") - Q(6, 250)) + Q(1, 250)
          < Q("2.105"), "(19)")
    h, k, eps = Q("8.3"), Q(".0312"), Q("1e-6")
    check(logaritmo(L)[1] < 7 and 1 - 2 * Q(".3685") - Q(7, L) == Q(".256")
          and L * eps > resto(0, ".263"), "longitud inferior")
    check(k / h < Q(".004") and (Q(".004") + 2 * eps) * cap / L**2 < Q("1e-5"),
          "longitud superior")
    check(1 / (1 - Q("1e-5")) + resto(0, ".5") < Q("1.001")
          and Q("1.001") * Q("2.11") / Q(".256") < Q("8.251") < h, "(20)")
    check(2 * b * resto(0, ".0145") < Q("1e-5")
          and c - Q("1e-5") - 2 * eps * h == Q(".0312734") > k, "borde")
    ratio = Q(4, 7)**3
    check(k * ratio / h > Q(".00070139") and (k / h)**2 * ratio > Q(".00162375")**2,
          "escala de R y de la raíz")
    for descenso, minimo in [("0", ".0019087"), (".0005", ".000548"), (".0006", ".0002759")]:
        check((k * ratio - h * Q(descenso)) / b > Q(minimo), "tabla", descenso)
    e15 = sum(Q(1, factorial(i)) for i in range(16))
    check((Q("1.10364") - 3 / e15) * 4600000 > Q("7.7118")
          > logaritmo(2000)[1] and 1 / e15 > af, "ejemplo numérico")


def primo(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def primos(n):
    return tuple(p for p in range(2, n + 1) if primo(p))


def orden(n, p):
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def cancelacion():
    """Coeficientes de log q en (9) y en la suma de techos corregida con n V(n)."""
    casos = 0
    for n in (6, 9, 15, 16, 23, 30, 42, 63, 64, 71, 81, 97, 121, 125, 128, 169):
        P = primos(n)
        L = {p: orden(n, p) for p in P}
        potencias, V = {}, {}
        for p in P:
            potencias[p] = []
            d = p
            while d <= n:
                potencias[p].append(d)
                d *= p
            V[p] = sum(Q(n % d, d) for d in potencias[p])
            U = sum(Q(1, d) for d in potencias[p])
            check(n * U - V[p] == orden(factorial(n), p), "(9) factorial", n, p)
        for X in (1, *P):
            banda = {p for p in P if p > X}
            exceso = sum((n + p - 1) // p - Q(n, p) for p in banda)
            cuenta = sum(n % p != 0 for p in banda)
            for q in P:
                otros = sum(Q(n % d, d) for d in potencias[q] if d not in banda)
                resta = sum(Q(n % p, p) * (L[q] - (p == q)) for p in banda)
                check(L[q] * exceso + V[q] == L[q] * cuenta + otros - resta,
                      "techo y V(n)", n, X, q)
            casos += 1
    return casos


def integrales():
    """Contrastar (12) por tramos enteros de t y por cambios v=t/d, sin evaluar logs."""
    def parte(v):
        # Integral desde 1 a v de {u}/u^2, menos log v.
        m = int(v)
        return m / v - sum(Q(1, k) for k in range(1, m+1))

    extremos = [Q(t) for t in (1, "1.5", 2, "2.1", 3, "3.5", 4, 5, 8,
                                9, 10, 15, 16, 19, 23, 27, "31.5", 32)]
    casos = 0
    for X in extremos:
        for Y in extremos:
            if X >= Y:
                continue
            for p in primos(int(Y)):
                potencias = [p]
                while potencias[-1] * p <= Y:
                    potencias.append(potencias[-1] * p)
                # Para el coeficiente de log p multiplicado por D, guardar log(q)+r.
                D = potencias[-1]
                q = u = Q(1)
                r = v = Q()
                for m in range(int(X), int(Y)+1):
                    a, b = max(X, Q(m)), min(Y, Q(m+1))
                    q *= (b / a)**sum(D // d for d in potencias if d <= m)
                    r += D * orden(factorial(m), p) * (1/b - 1/a)
                for d in potencias:
                    a, b = max(Q(1), X/d), Y/d
                    u *= (b / a)**(D // d)
                    v += (D // d) * (parte(b) - parte(a))
                check(q == u and r == v, "(12) integral", X, Y, p)
            casos += 1
    return casos


def criba():
    """Pesos por producto y ecuaciones de la forma cuadrática, con denominador común."""
    casos = 0
    for z in (*range(1, 21), 25, 30, 36, 49, 64):
        D = range(1, z + 1)
        P = primos(z)
        phi = {d: sum(gcd(j, d) == 1 for j in range(1, d + 1)) for d in D}
        mu = {d: 0 if any(d % (p * p) == 0 for p in P)
              else (-1)**sum(d % p == 0 for p in P) for d in D}
        den = lcm(*phi.values())
        g = {d: mu[d]**2 * (den // phi[d]) for d in D}
        G = sum(g.values())
        check(Q(G, den) >= sum(Q(1, d) for d in D), "radicales", z)
        B = {}
        for d in D:
            sub = sum(g[k] for k in range(1, z // d + 1) if gcd(k, d) == 1)
            B[d], r = divmod(d * mu[d] * sub, phi[d])
            check(r == 0 and abs(B[d]) <= G, "coeficiente de criba", z, d)
        check(B[1] == G, "normalización", z)
        for d in D:
            # La suma por fila es 1/G_real en d=1 y cero en todas las otras filas.
            fila = sum(Q(B[j], lcm(d, j)) for j in D)
            check(fila == den * (d == 1), "fila de la forma", z, d)
        for inicio, H in [(1, z), (z, z + 1), (z + 1, z*z), (4*z, 3*z + 1)]:
            J = range(inicio, inicio + H)
            N = sum(p > z and primo(p) for p in J)
            cuadrado = sum(sum(B[d] for d in D if m % d == 0)**2 for m in J)
            check(N * G**2 <= cuadrado and abs(cuadrado - H * den * G) <= (z * G)**2,
                  "(19) mayorante y resto", z, inicio, H)
            casos += 1
    return casos


def salto():
    # B-228 §8.1. El residuo 0 módulo 23 lo ocupa i=23.
    n = 23
    P = primos(n)[2:]
    I = range(1, n + 1)
    precio = sum((n + p - 1) // p for p in P)
    q = (Q(3, 10), Q(7, 20), Q(7, 20))
    extra = {i % n: Q(36 if i % 3 == 0 else 13, 460) for i in I}
    fijo = sum(Q(1, p) for p in P if p != n)
    check(precio == 19 < n and sum(q) == sum(extra.values()) == 1
          and all(fijo + q[i % 3] + extra[i % n] > 1 for i in I), "salto en 23")
    G = [i for i in I if all((i - 1) % p for p in P)]
    H = [i for i in G if (i - 1) % 3]
    x = Q(2999, 1000)
    check((len(G), len(H)) == (10, 5) and
          2*n*(3/x - 1) < len(G) - len(H) <= 2*n*(3/x - 1 + 1/x), "(5)")


def grados(n, P, a, j):
    fila = [0] * n
    for p in P:
        for i in range((a[p] + j - 1) % p, n, p):
            fila[i] += 1
    return fila


def holder():
    # Ambos polinomios tienen grado <= 3 en cada variable. La malla determina la identidad.
    for u, v, w in product(range(4), repeat=3):
        a = 4*(u+v+w)**3 - 108*u*v*w
        b = (u+v-2*w)**2 * (4*u+4*v+w) + 27*w*(u-v)**2
        check(a == b >= 0, "(17) identidad de cubos", u, v, w)
    pares = ((0, 0), (0, 3), (2, 0), (1, 1), (3, 2), (8, 1), (9, 5))
    for (a, b), (c, d), (e, f) in product(pares, repeat=3):
        u, v, w = a**3*d*d*f, c**3*f*f*b, e**3*b*b*d
        check(u*v*w == (a*b*c*d*e*f)**3 and u+v+w >= 3*a*b*c*d*e*f,
              "(17) términos cíclicos", u, v, w)


def cruces():
    """Casos finitos del argumento con pesos, primo de frontera y dos grados contiguos."""
    n, h, r = 97, 57, 5
    P = tuple(p for p in primos(n) if p > r)
    S, T = P[:16], P[16:]
    s, t = len(S), len(T)
    m, beta = (sum(Q(1, p) for p in U) for U in (S, T))
    check((h-1)**25 < n**22 <= h**25 and min(S)**25 > n**9 and t > 1, "datos")
    casos = 0
    for w in ([1] * n, [0 if i in (0, 3, 65, 96) else 19+i % 2 for i in range(n)]):
        W, b = sum(w), max(w)
        den = h * W
        precio = sum(max(sum(w[k::p]) for k in range(p)) for p in P)
        check(precio < W and n * b < Q("3.05") * W, "(3)", W, precio)
        ventanas = {u: sum(w[u:u+h]) for u in range(1, n-h+1)}
        centro = max(ventanas, key=ventanas.get)
        check(sum(ventanas.values()) >= h * (W - h*b), "media de centros")
        for comun in (True, False):
            a = {p: centro if comun else (4 if p in S[:9] + T[:2] else 11)
                 for p in P}
            for p in P:
                a[p] += p * 10**17
            for nuevo in range(r):
                a[r] = nuevo
                G = {i for i in range(1, n+1) if all((i - a[p]) % p for p in a)}
                c = Counter()
                for j in range(1, h+1):
                    X, Y, R = (grados(n, U, a, j) for U in (S, T, (r,)))
                    if comun:
                        check(X[centro+j-1] == s and Y[centro+j-1] == t, "centro", j)
                    else:
                        check((X[3+j], X[10+j]) == (9, 8) and Y[3+j] * Y[10+j] > 0,
                              "grados a los dos lados", j)
                    altos = [x for x in X if x*x > 4*s]
                    check(sum(altos) <= 2*s and sum(x*x for x in altos) <= 2*s*s,
                          "recorte alto", j)
                    carga = perdidos = ternas = 0
                    for i, (x, y, d, v) in enumerate(zip(X, Y, R, w), 1):
                        carga += v * (x+y)
                        if x + y + d == 0:
                            check(i <= j or i-j in G, "hueco sin origen", i, j)
                            perdidos += v
                        c["extra"] += v*d
                        c["exceso"] += v*max(0, x+y-1)
                        c["xy"] += v*x*y
                        c["x3"] += v*x**3
                        c["xx"] += v*x*(x-1)
                        c["y2"] += v*y*y
                        c["yy"] += v*y*(y-1)
                        c["apoyo"] += v*y*y*(x > 0)
                        if x <= 2:
                            c["bajo"] += v*x*y
                        elif y:
                            f = x*(x-1)*(x-2)
                            c["todo"] += v*f
                            if x*x > 4*s:
                                c["alto"] += v*x*y
                            else:
                                c["retenido"] += v*x*y
                                c["cubo"] += v*x**3
                                c["poda"] += v*f
                                ternas += f
                    check(carga <= precio and perdidos <= b*(len(G)+j), "precio y huecos")
                    check(8 * ternas <= s**3, "(21) sin peso en la muestra", ternas)
                check(abs(Q(c["xy"], den) - m*beta) <= Q(s*t, h)
                      and Q(c["xx"], den) <= m*m + Q(s*s, h)
                      and Q(c["yy"], den) <= beta*beta + Q(t*t, h), "(15)")
                check(c["x3"] <= h*b*s**3 + 3*c["xx"] + den, "(16)")
                check(c["apoyo"] <= c["yy"] + c["exceso"] and
                      c["xy"]**3 <= c["x3"]*c["apoyo"]*c["exceso"], "(17)")
                check(c["extra"] <= W*(1 + Q(h, r))
                      and c["exceso"] < c["extra"] + b*h*(len(G)+h), "(20) y huecos")
                check(c["bajo"] <= 2*c["exceso"] and
                      c["alto"]**2 <= 2*b*h*s*s*c["y2"] and
                      c["xy"] == c["bajo"] + c["alto"] + c["retenido"], "cruce perdido")
                check(c["retenido"]**3 <= c["cubo"]*c["apoyo"]*c["exceso"]
                      and 8*c["poda"] <= h*b*s**3, "(21) con peso en la muestra")
                if comun:
                    check(c["poda"] == 0 and 8*n*c["todo"] > Q("3.05")*s**3*den,
                          "discriminación del recorte")
                else:
                    check(c["poda"] > 0 and c["alto"] > 0, "extremos del recorte")
                casos += 1
    return casos, h * casos


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="incluir x/(j+1) en el tramo de (11)")
    opt = parser.parse_args()
    try:
        lectura_previa()
        presupuestos(*capacidad())
        techos = cancelacion()
        por_tramos = integrales()
        intervalos = criba()
        salto()
        holder()
        casos, giros = cruces()
        secciones = capas(opt.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK capas", secciones, "integrales", por_tramos, "techos", techos,
          "intervalos", intervalos, "casos", casos, "traslados", giros)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
