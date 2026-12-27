#!/usr/bin/env python3
"""B-246. Inversión triangular, filas del núcleo y extremos. Solo aritmética exacta."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import product
from math import factorial, gcd, isqrt, lcm, prod


class Fallo(Exception):
    pass


def check(ok, *datos):
    if not ok:
        raise Fallo(" ".join(map(str, datos)))


def primo(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def tablas(maximo):
    primos = [p for p in range(2, maximo + 1) if primo(p)]
    mu, rad, phi = {0: 0}, {}, {}
    for n in range(1, maximo + 1):
        bases = [p for p in primos if n % p == 0]
        rad[n] = prod(bases)
        mu[n] = (-1)**len(bases) if rad[n] == n else 0
        phi[n] = sum(gcd(n, a) == 1 for a in range(n))
    for n in range(maximo + 1):
        divisores = [d for d in range(1, n + 1) if n % d == 0]
        check(sum(mu[d] for d in divisores) == int(n == 1), "Möbius", n)
        check(sum(phi[d] for d in divisores) == n, "Euler", n)
    return mu, rad, phi


def pesos(D, mu, mutar):
    # L deja simultáneamente enteras las coordenadas, b_k/k y b_k.
    I = range(1, D + 1)
    L = lcm(*I)
    v = {d: mu[d] * (L // d) for d in I}
    z = {}
    for k in reversed(I):
        z[k] = v[k] - sum(z[j] for j in range(2 * k, D + 1, k))
    b = {k: k * z[k] for k in I}

    # C(k,d) es la coordenada b_k/k para el dato v = delta_d.
    # El mutante omite índices k con un factor cuadrado. No afecta al v de la criba.
    C = {(k, d): mu[d // k] if d % k == 0 and (not mutar or mu[k]) else 0
         for k in I for d in I}
    for k in I:
        check(z[k] == sum(C[k, d] * v[d] for d in I), "descenso triangular", D, k)
        check(abs(b[k]) <= (D - k + 1) * L <= D * L, "peso", D, k)
    for d in I:
        for r in range(1, D + 2):
            valor = sum(C[k, d] for k in range(r, D + 1, r))
            check(valor == int(r == d), "inversión", f"D={D} d={d} r={r}",
                  "obtenido", valor, "esperado", int(r == d))

    B = sum(L // d for d in I if mu[d])
    check(b.get(1, 0) == B, "masa", D)
    norma = sum(map(abs, b.values()))
    cota = sum((D // q) * (L // q) for q in I)
    check(norma <= cota and cota * (D + 1) <= 2 * D**2 * L, "suma absoluta", D)
    check(2 * norma <= D * (D + 1) * L, "coste triangular", D)
    check(norma**2 <= D**4 * L**2, "coste", D)
    return L, b, B


def nucleo(b, phi):
    D = len(b)
    v = {r: sum(b[k] // k for k in b if k % r == 0) for r in b}
    filas, parejas = {}, []
    for k in b:
        check(b[k] % k == 0, "escala", D, k)
        filas[k] = 0
        for j in (*b, 0, D + 1):
            g = gcd(k, j)
            check(sum(phi[r] for r in b if k % r == j % r == 0) == g,
                  "divisores comunes", D, k, j)
            if j in b:
                m, t = lcm(k, j), b[k] * b[j]
                check(g * m == k * j and t % m == 0, "mcm", D, k, j)
                filas[k] += g * (b[j] // j)
                parejas.append((m, t))
    Q = sum(t // m for m, t in parejas)
    check(Q == sum(phi[r] * v[r]**2 for r in b), "forma principal", D)
    return filas, parejas, Q


def signo(x):
    return (x > 0) - (x < 0)


def intervalo(A, H, b, parejas, Q, signos):
    D = len(b)
    J = range(A + 1, A + H + 1)
    check(A >= 0 and len(J) == H, "dominio", A, H, D)
    P = S = pequenos = 0
    for x in J:
        divisores = [k for k in b if x % k == 0]
        valor = sum(b[k] for k in divisores)
        S += valor**2
        if primo(x):
            P += 1
            if x <= D:
                pequenos += 1
            elif D:
                check(all(gcd(k, x) == 1 for k in b) and divisores == [1] and valor == b[1],
                      "primo", A, H, D, x)
    cuentas = {}
    desarrollo = 0
    for m, t in parejas:
        if m not in cuentas:
            N = sum(x % m == 0 for x in J)
            check(N == (A + H) // m - A // m, "extremos", A, H, m, N)
            check(abs(N * m - H) < m, "discrepancia", A, H, m)
            cuentas[m] = N
        N = cuentas[m]
        signos.add((signo(t), signo(N * m - H)))
        check(N * t <= H * (t // m) + abs(t), "signo", A, H, m, t)
        desarrollo += N * t
    check(S == desarrollo and abs(S - H * Q) <= sum(map(abs, b.values()))**2,
          "cuadrado", A, H, D)
    if D:
        check((P - pequenos) * b[1]**2 <= S, "aporte primo", A, H, D)
        check(pequenos <= D - 1 and (A < D or pequenos == 0), "primos pequeños", A, H, D)
    return P, S, pequenos


def expansion():
    # Todas las relaciones entre dos sitios y tres índices, con signos en ambas listas.
    u, b = (-2, 3), (5, -7, 11)
    for bits in product((0, 1), repeat=6):
        U, T = range(len(u)), range(len(b))
        M = {(i, k): bits[3 * i + k] for i in U for k in T}
        izq = sum(u[i] * sum(b[k] for k in T if M[i, k])**2 for i in U)
        der = sum(b[k] * b[j] * sum(u[i] for i in U if M[i, k] and M[i, j])
                  for k in T for j in T)
        check(izq == der, "expansión con signos", bits)


def fronteras(mu, phi):
    L, b, B = pesos(2, mu, False)
    _, parejas, Q = nucleo(b, phi)
    check((Fraction(B, L), Fraction(b[2], L), Fraction(Q, L**2)) ==
          (Fraction(3, 2), -1, Fraction(5, 4)), "control D=2")
    P, S, pequenos = intervalo(1, 1, b, parejas, Q, set())
    check(pequenos == P == 1 and S == 1 < P * B**2, "testigo exterior A=1")
    P, S, pequenos = intervalo(2, 1, b, parejas, Q, set())
    check(P == 1 and S == B**2 and pequenos == 0, "extremos primos")
    t = b[1] * b[2]
    N = sum(x % 2 == 0 for x in range(3, 4))
    check((2, t) in parejas and 2 * N * t > (1 + 2) * t, "signo unilateral")
    P, S, _ = intervalo(3, 1, b, parejas, Q, set())
    check(P == 0 and S == (b[1] + b[2])**2, "derecha incluida")
    # Ser coprimo con D no basta para tener un único divisor en [1,D].
    L, b, B = pesos(4, mu, False)
    _, parejas, Q = nucleo(b, phi)
    P, S, _ = intervalo(8, 1, b, parejas, Q, set())
    check(gcd(9, 4) == 1 and P == 0 and S < B**2, "compuesto coprimo con D")
    g, m = gcd(6, 10), lcm(6, 10)
    check(28 % g == 0 and 28 % m != 0 and 30 % m == 0 and 30 % (6 * 10) != 0,
          "mcd, mcm, producto")
    # El núcleo y el intervalo valen aun con coeficientes ajenos a la criba.
    b = {k: (-1)**k * k * (k + 1) for k in range(1, 13)}
    _, parejas, Q = nucleo(b, phi)
    intervalo(12, 39, b, parejas, Q, set())


def verificar(mutar):
    maximo = 48
    mu, rad, phi = tablas(maximo)
    expansion()
    fronteras(mu, phi)
    signos = set()
    columnas = filas = casos = pares = ampliados = vacios = 0
    for D in range(maximo + 1):
        L, b, B = pesos(D, mu, mutar)
        columnas += D
        R, parejas, Q = nucleo(b, phi)
        check(Q <= B * L, "mayorante principal", D)
        for k in b:
            check(R[k] * rad[k] == L, "fila por el radical", D, k)
            filas += 1
        # En la ventana inmensa, 80! + j es compuesto para 2 <= j <= D+2.
        ventanas = {(D, 0), (D, 1), (D, 2 * D + 1), (2 * D + 1, D),
                    (D * D + 1, D + 2), (factorial(80) + 1, D + 1)}
        if D <= 8:
            ventanas.update(product(range(D, D + 8), range(12)))
            ventanas.update(product(range(D), range(12)))
        if D:
            ventanas.update(((0, D + 1), (D - 1, 1), (D // 2, 2 * D + 1)))
        if D == 10:
            ventanas.update(((27, 1), (29, 1)))
        for H in (2981, 4095, 4096, 4097):
            if isqrt(isqrt(H)) == D:
                ventanas.update(((H, H), (0, H)))
        for A, H in sorted(ventanas):
            P, S, pequenos = intervalo(A, H, b, parejas, Q, signos)
            if D and A >= D:
                check(P * B**2 <= S <= H * B * L + D**4 * L**2, "cota", A, H, D)
                casos += 1
            elif A < D:
                ampliados += 1
            else:
                vacios += 1
            # Extensión escrita: pagar por separado los primos pequeños.
            coste4 = (4 * D**4 - 3 * D**2 * (D - 1)**2) * L**2
            check(4 * P * B**2 <= 4 * (S + pequenos * B**2) <= 4 * H * B * L + coste4,
                  "extensión", A, H, D)
            pares += len(parejas)
    check(signos == set(product((-1, 0, 1), repeat=2)), "cobertura de signos", signos)
    print("CONTROL_OK columnas", columnas, "filas", filas, "intervalos_B246", casos,
          "intervalos_A_menor_D", ampliados, "intervalos_D0", vacios,
          "pares", pares, "signos", len(signos))


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true",
                     help="truncar la inversión a k libres de cuadrados")
    try:
        verificar(cli.parse_args().self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
