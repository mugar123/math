#!/usr/bin/env python3
"""B-250. Recuento, redondeo y pérdida de huecos con aritmética exacta."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, floor, gcd, isqrt, lcm, prod


class Fallo(Exception):
    pass


def check(ok, *datos):
    if not ok:
        raise Fallo(" ".join(map(str, datos)))


def primo(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


@cache
def log_uno_menos(r):
    """Intervalo racional de -log(1-r), por la serie de potencias."""
    check(0 <= r <= Q(1, 2), "argumento de la serie", r)
    s = sum(r**j / j for j in range(1, 81))
    return s, s + r**81 / (81 * (1-r))


@cache
def logaritmo(z):
    z = Q(z)
    check(z >= 1, "dominio de log", z)
    k = floor(z).bit_length() - 1
    a, b = log_uno_menos(1 - 2**k / z)
    c, d = log_uno_menos(Q(1, 2))
    return a + k*c, b + k*d


def suelo_izquierdo(y, w):
    """x=y/exp(w/y). La serie positiva y su cola dan dos divisores."""
    u = Q(w, y)
    check(0 < u <= Q(1, 8), "rango de v log n", u)
    s = t = Q(1)
    for k in range(1, 21):
        t *= u/k
        s += t
    cola = t*u/21 / (1-u/22)
    inferior, superior = y/(s + cola), y/s
    check(floor(inferior) == floor(superior), "suelo indeterminado", y, w)
    check(2*w <= inferior and y <= inferior + w and y <= 2*inferior, "anchura", y, w)
    return floor(inferior)


@cache
def pi(z):
    """Criba sobre los valores distintos de floor(z/i), de mayor a menor."""
    if z < 2:
        return 0
    raiz = isqrt(z)
    valores = [z // i for i in range(1, raiz+1)]
    valores.extend(range(min(raiz, valores[-1]-1), 0, -1))
    g = {t: t-1 for t in valores}
    for p in range(2, raiz+1):
        ya = g[p-1]
        if g[p] == ya:
            continue
        inicio = p*p
        for t in valores:
            if t < inicio:
                break
            g[t] -= g[t//p] - ya
    return g[z]


def lucas(p, a, factores):
    """Certificado con la factorización completa de p-1."""
    check(prod(factores) == p-1 and all(map(primo, factores)), "factores de", p-1)
    check(pow(a, p-1, p) == 1, "primera congruencia", p)
    for q in set(factores):
        check(gcd(p, pow(a, (p-1)//q, p)-1) == 1, "orden", p, q)


def extremo_primo(mutar):
    n = 2**61-1
    q = n-390
    lucas(n, 37, [2, 3, 3, 5, 5, 7, 11, 13, 31, 41, 61, 151, 331, 1321])
    lucas(q, 7, [2, 2, 2, 3, 5, 13, 13, 461, 2297, 4603, 23327])
    w = Q(20001, 4)
    L0, L1 = logaritmo(n)
    check(L0 >= 40 and w**5 >= n, "tamaño y longitud", n)
    A = suelo_izquierdo(n, w)
    check(A == n-5001 and n//2+1 < A < q < n, "dos primos incorporados", A)
    # d=1. Las únicas clases elegidas son {n} para n y {n//2} para los demás.
    # Ambas se realizan ya con los dos primos certificados.
    def fila(p):
        r = 2*p if p == n else 2*p+n//2
        return set(range(1+(r-1) % p, n+1, p))

    sitios = fila(q) | fila(n)
    check(sitios == {n//2, n} and len(sitios)*L1 <= 640*w, "coste de dos sitios")
    H = floor(w) if mutar else ceil(w)
    # Incluso concediendo todos los módulos compuestos de la franja cobrada.
    cobrados = {i for p in range(A+1, min(A+H, n)+1) for i in fila(p)}
    check(sitios <= cobrados, "d=1, H =", H, "sitio perdido", sorted(sitios-cobrados))
    check(n <= (n-len(sitios))+len(cobrados), "unión de clases", n, H)
    return H


def intervalo(A, H):
    """Reconstruir los pesos por sustitución hacia atrás, sin inversión explícita."""
    D = isqrt(isqrt(H))
    check(1 <= D <= H <= A and D**4 <= H < (D+1)**4, "raíz", A, H, D)
    I = range(1, D+1)
    mu = {k: prod(-1 for p in I if primo(p) and k % p == 0)
          if all(k % (j*j) for j in range(2, isqrt(k)+1)) else 0 for k in I}
    B = sum(Q(mu[k]**2, k) for k in I)
    b = {}
    for k in reversed(I):
        b[k] = k * (Q(mu[k], k) - sum(b[j]/j for j in range(2*k, D+1, k)))
    check(b[1] == B and sum(map(abs, b.values()))**2 <= D**4, "pesos", D)
    # Poner a escala entera para evaluar directamente los H cuadrados.
    c = lcm(*I)
    check(all((b[k]*c).denominator == 1 for k in I), "escala", D)
    a = {k: int(c*b[k]) for k in I}
    J = range(A+1, A+H+1)
    S = Q(sum(sum(a[k] for k in I if j % k == 0)**2 for j in J), c*c)
    P = sum(map(primo, J))
    base, techo = logaritmo(H)
    check(pi(A+H)-pi(A) == P, "dos recuentos", A, H)
    check(P*B**2 <= S <= H*B + D**4 <= 2*H*B, "cuadrado", A, H)
    check(8 <= base <= techo <= 8*B and P*techo <= 16*H, "masa y división", A, H)
    return P


def franjas():
    n0 = 235385266837019986
    check(logaritmo(n0-1)[1] < 40 < logaritmo(n0)[0], "umbral de n")
    check(logaritmo(2980)[1] < 8 < logaritmo(2981)[0], "umbral de H")
    directos = [intervalo(h, h) for h in (2981, 2999, 4095, 4096, 4097)]
    check(directos == [352, 353, 463, 464, 464], "A=H", directos)
    check(primo(2999) and primo(5981) and intervalo(3000, 2981) == 352, "extremos enteros")
    # w=exp(8), x=2w, y=3w. El techo recoge todos los enteros aunque y>A+H.
    check(logaritmo(Q(8942, 3))[1] < 8 < logaritmo(2981)[0], "log w = 8")
    check(intervalo(5961, 2981) == 331 and 5961+2981 == 8942, "igualdades del acolchado")
    casos = [
        (2**60, 2**31-1, 4096, 2147479551, 4096, (184, 184)),
        (2**60, 2**31-1, Q(16385, 4), 2147479550, 4097, (184, 184)),
        (2**120, 10**9+7, 2**24, 983362744, 2**24, (803437, 810199)),
        (2**60, 2**60, 2**57, 1017449656738713795, 2**57, None),
        (n0, 23857, 2981, 21054, 2981, (286, 306)),
        (2**60, 2**24, 2**21, 14805841, 2**21, (118848, 126410)),
    ]
    for n, y, w, a, h, esperado in casos:
        L0, L1 = logaritmo(n)
        check(40 <= L0 and y <= n and n <= w**5, "dominio", n, y, w)
        A, H = suelo_izquierdo(y, w), ceil(w)
        check((A, H) == (a, h) and w <= H <= A < y <= A+H, "redondeo", n, y)
        bajo, alto = logaritmo(H)
        check(8 <= bajo and 16*H*L1 <= 160*w*bajo, "gasto de la criba", H)
        if 8*w == y:
            # n=2^60. En el borde V=1/(12L), n^(-3/20)=1/512.
            check(n**3 == 512**20 and 12*L1 <= 512 and y**25 >= n**9, "ventana", n)
        if esperado is None:
            continue
        m, M = pi(y)-pi(A), pi(A+H)-pi(A)
        check((m, M) == esperado, "recuento", y, m, M)
        check(m <= M and M*alto <= 16*H and m*L1 <= 160*w, "cota", m, M)
        check(2*m*y*L1 <= 640*A*w, "coste de las clases", n, y)
        if w != floor(w):
            check(A+floor(w) == y-1 and primo(y), "primo perdido con el suelo", y)
        if n == 2**120:
            check(16*H < (y-A)*bajo, "ahorro frente a todos los enteros")
    # Los dos extremos son primos exactos. w = y log(y/x).
    n, x, y = 2**60, 95003, 100003
    lo, hi = logaritmo(Q(y, x))
    check(primo(x) and primo(y) and 0 < lo <= hi <= Q(1, 8), "dos extremos primos")
    check(y <= n and (y*lo)**5 >= n and y-x <= y*lo and 2*y*hi <= x, "dos cortes")
    H = ceil(y*lo)
    check(H == ceil(y*hi) == 5130 and H <= x and y <= x+H, "techo de una longitud real")
    P = [p for p in range(x, y+1) if primo(p)]
    m, M = pi(y)-pi(x), pi(x+H)-pi(x)
    check(P[0] == x and P[-1] == y and len(P[1:]) == m == 435 and M == 443, "Ioc")
    check(M*logaritmo(H)[1] <= 16*H and m*logaritmo(n)[1] <= 160*y*lo, "recuento real")
    check(2*m*logaritmo(n)[1] <= 640*x*lo, "coste real")
    return len(casos), len(directos)+2, m


def cuantificadores():
    # Si cambiasen las clases antiguas, en n=2^60 y d=59/60 podrían
    # desaparecer al menos k-1 huecos, con k el número de primos en (n/2,n].
    n = 2**60
    y = n//2
    w = 4096
    L = logaritmo(n)[0]
    check(y**60 == n**59 and w**5 == n and 8*w <= y and L >= 40, "cortes")
    # Comparar potencias de dos en los dos límites del binomial central.
    b = n.bit_length()-1
    check(2**b == n and isqrt(n)**2 == n, "potencia de dos")
    exponente = n - (b+1) - b*isqrt(n) - 2*(n//3)
    minimo = exponente//b + 1
    check(minimo > 2**52 and Q(640*n*w, y)/L < 2**17 < minimo-1, "clases distintas")
    return minimo


def ventana():
    # d=1, V=1/(12L), vL=1/8, w=H=n/8, g(1,a)=n para toda a.
    n = 2**1000
    H = n//8
    bajo, alto = logaritmo(n)
    check(bajo >= 40 and 12*alto <= 2**150 and n**3 == (2**150)**20, "Admits")
    check(12*bajo > 1000 and 8*H == n and H**5 >= n, "premisa de huecos")
    # Cada primo nuevo recorre como mucho dos sitios porque x >= 7H.
    h = logaritmo(H)[0]
    check(h >= 8 and 32*H*alto <= 80*n*h, "presupuesto cribado")
    check(bajo > 320, "el presupuesto anterior supera n/4")
    desplazamiento = Q(3, 2)
    check(desplazamiento/12 == Q(1, 8) and 1000-640*desplazamiento == 40, "margen")


def huecos_pequenos():
    """Casos finitos de old_holes y slice_class, sin imponer log n >= 40."""
    elecciones = cambios = vacias = solapamientos = 0
    for n in range(2, 11):
        I = range(1, n+1)
        P = [p for p in I if primo(p)]
        cortes = range(2, 2*n+1)  # dos veces el umbral en los módulos
        for residuos in product(*(range(p) for p in P)):
            elecciones += 1
            a = {p: p*2**80 + r for p, r in zip(P, residuos)}
            G = {u: {i for i in I if all(a[p] % p != i % p for p in P if u < 2*p)}
                 for u in cortes}
            filas = {p: set(range(1+(a[p]-1) % p, n+1, p)) for p in P}
            for p in P:
                check(len(filas[p]) <= (n+p-1)//p and p*len(filas[p]) <= 2*n,
                      "precio individual", n, p)
            for u in cortes:
                for t in range(u+1, 2*n+1):
                    nuevos = [filas[p] for p in P if u < 2*p <= t]
                    union = set().union(*nuevos)
                    coste = sum(map(len, nuevos))
                    check(G[u] == G[t]-union, "misma asignación", n, u, t)
                    check(len(G[t]) <= len(G[u])+coste and coste*u <= 4*n*len(nuevos),
                          "pérdida de huecos", n, u, t)
                    cambios += 1
                    vacias += not nuevos
                    solapamientos += len(union) < coste
    check(0 < vacias < cambios and solapamientos > 0, "casos vacíos o repetidos")
    return elecciones, cambios, vacias, solapamientos


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="usar el suelo en lugar del techo")
    args = parser.parse_args()
    try:
        H = extremo_primo(args.self_test)
        casos, intervalos, m = franjas()
        minimo = cuantificadores()
        ventana()
        e, c, v, s = huecos_pequenos()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK H", H, "intervalos", intervalos, "filas", casos, "dos_primos", m,
          "elecciones", e, "cambios", c, "vacías", v, "solapamientos", s, "mínimo", minimo)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
