"""B-217. Extremos reales, márgenes y sumas por niveles con intervalos racionales."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt, prod
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def endpoints():
    tests = ties = divisions = partial = 0
    for n in (31, 48, 77, 97, 121, 221, 997, 1009, 1024, 2017):
        primes = [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]
        def pi(x):
            return bisect_right(primes, x)
        # El cuadrado de la longitud binaria, cortes enteros y a ambos lados de n/q.
        cuts = {F(n.bit_length()**2), F(isqrt(n)), F(7, 2)}
        for p in primes:
            if p*p > n and n//p <= 7:
                cuts.update(F(n, p)+F(e, n*n) for e in (-1, 0, 1))
        for K in sorted(cuts):
            high = [q for q in primes if K*q > n]
            ties += int(any(K*q == n for q in primes))
            partial += int(K.denominator > 1)
            div = sum(n % q == 0 for q in high)
            divisions += div
            cap = sum((n+q-1)//q for q in high)
            counted = sum(pi(F(n, j))-pi(n/K) for j in range(1, ceil(K)))+len(high)-div
            check(cap == counted, "capa entera", n, K, cap, counted)
            for tau in (F(1, 3), F(1, 2), F(2, 3)):
                direct = sum(1+n//q for q in high if n % q < q*tau)
                grouped = sum((1+m)*(pi(F(n, m))-pi(n/min(K, m+tau)))
                              for m in range(1, ceil(K)))
                check(grouped == direct, "descarte", n, K, tau)
                tests += 1
    check(min(ties, divisions, partial) > 0, "extremos insuficientes")
    return tests, ties, divisions, partial


# Serie de 2 atanh(z), con z en [0,1/3]. Cada operación redondea hacia fuera.
UNIT = 1 << 192


def series(x):
    check(1 <= x <= 2, "argumento reducido", x)
    z = (x-1)/(x+1)
    lo, hi = int(z*UNIT), ceil(z*UNIT)
    l2, h2 = lo*lo//UNIT, -(-hi*hi//UNIT)
    left = right = 0
    for k in range(1, 131, 2):
        left += 2*lo//k
        right += -(-2*hi//k)
        lo, hi = lo*l2//UNIT, -(-hi*h2//UNIT)
    # Desde z^131, la suma restante es <= 2 z^131/(131 (1-z^2)).
    return F(left, UNIT), F(right+hi, UNIT)


LOG_TWO = series(F(2))


def log_bounds(x):
    x = F(x)
    check(x > 0, "logaritmo", x)
    h = x.numerator.bit_length()-x.denominator.bit_length()
    y = x*F(2)**(-h)
    if y < 1:
        y *= 2
        h -= 1
    a, b = series(y)
    shift = [h*t for t in LOG_TWO]
    return a+min(shift), b+max(shift)


def kl(t, w):
    lo, hi = log_bounds(t/w)
    x, y = log_bounds((1-t)/(1-w)) if t < 1 else (0, 0)
    return t*lo+(1-t)*x, t*hi+(1-t)*y


def margins():
    # L=mD(r||w), o L=2mD(1||w) ya en la zona de saturación.
    # Así se controla la transición incluso para r o w muy próximos a uno.
    mode = upper = lower = contacts = 0
    rad = 1 << 128
    for w in (F(1, 8), F(1, 4), F(3, 4), F(1023, 1024), 1-F(1, 65536)):
        for t, mul in ((F(1, 2), 1), (F(99, 100), 1), (F(1), 1), (F(1), 2)):
            r = w+(1-w)*t
            a, b = kl(r, w)
            if mul*b > 4:
                continue
            for m in (1 << 12, 1 << 20, 1 << 50, 1 << 80):
                L0, L1 = m*mul*a, m*mul*b
                if L0 < 16:
                    continue
                M = m+1
                e0 = F(isqrt(isqrt(rad**4//L1)), rad)
                e1 = F(isqrt(isqrt(rad**4//L0))+1, rad)
                check(e0**4*L1 <= 1 <= e1**4*L0 and M*e0 >= 2, "raíz", m, w)
                k = max(0, ceil(M*(r-e0)))
                check(k == max(0, ceil(M*(r-e1))), "techo ambiguo", m, w, r)
                root_hi = F(isqrt(int(L1*rad**2))+1, rad)
                if k <= M*w:
                    check(k <= int((M+1)*w), "moda", m, w)
                    mode += 1
                else:
                    s = F(k, M)
                    check(s <= r-e1/2, "margen de tipo", m, w)
                    check(M*kl(s, w)[1] <= L0+4-root_hi/8, "cola inferior", m, w)
                    lower += 1
                if r+e1 <= 1:
                    check(M*kl(r+e0, w)[0] >= L1+root_hi/2, "cola superior", m, w)
                    upper += 1
                contacts += int(r == mul == 1)
    check(min(mode, lower, upper, contacts) > 0, "sin transición de umbral")
    return mode, lower, upper, contacts


def quadrature(mutate):
    # Se discretiza el nivel t=i/N en vez de calcular la raíz en cada m.
    # n=2^16. En la suma usamos la razón de verosimilitudes exacta por tipo.
    # La integral se evalúa por separado usando la expresión aditiva de D.
    N, n = 64, 1 << 16
    L0, L1 = log_bounds(n)
    tests = exact = tails = 0
    for j in (8, 16, 48, 63, 64):
        w = F(j, N)
        levels = []
        for i in range(j+1, N+1):
            t = F(i, N)
            ratio = (t/w)**i * ((1-t)/(1-w))**(N-i)
            a, b = log_bounds(ratio)
            m0, m1 = (N*L0)//b, (N*L1)//a
            if m0 != m1:
                check(m1 == m0+1 and ratio**m1 == n**N, "contacto", j, i)
                exact += 1
            da, db = kl(t, w)
            check(max(da, a/N) <= min(db, b/N), "divergencia por tipo", j, i)
            levels.append((m1, da, db))
        for K in (F(13), F(33, 2), F(125), F(8191*3+1, 3), F(65536)):
            # El mutante conserva el extremo de B-215 aunque K haya crecido.
            stop = min(ceil(K), int(L0)+1) if mutate else ceil(K)
            thresholds = sorted(m+1 for m, _, _ in levels)
            total = sum((UNIT*bisect_right(thresholds, m))//(m*N)
                        for m in range(1, stop))
            s0, s1 = F(total, UNIT), F(total+stop, UNIT)
            i0 = i1 = tail = F(0)
            for _, da, db in levels:
                a = log_bounds(K*da/L1)[0]
                b = log_bounds(K*db/L0)[1]
                i0 += max(0, a)/N
                i1 += max(0, b)/N
                tail += max(0, -a)/N
            # g_N(c)/c tiene variación <= 2/c0, c0=1/4. Añadimos 1/c0
            # por el intervalo final. El resto de F usa niveles de la derecha.
            check(max(s1-i0, i1-s0)*L1 <= 12, "malla creciente", w, K,
                  "suma x1000", int(1000*s0), "integral x1000", int(1000*i0))
            check(tail**2*K <= 2*L0, "cola por niveles", w, K)
            tails += int(tail > 0)
            tests += 1
    check(exact and tails, "sin contacto o sin cola")
    return tests, exact, tails


def centers():
    # Se compara centrar TODAS las filas de un bloque con clases independientes.
    points = pairs = 0
    for n, primes in ((31, (7, 11)), (59, (11, 13, 17)), (77, (11, 13, 17))):
        check(min(primes)**2 > n, "banda de centros", n)
        freq = [0]*(n+1)
        for h in range(1, n+1):
            used = set()
            for p in primes:
                row = {x for x in range(1, n+1) if (x-h) % p == 0 and x != h}
                check(not used.intersection(row), "cruce ajeno al centro", n, h, p)
                used.update(row)
            for x in used:
                freq[x] += 1
        rho = sum(F(1, p) for p in primes)
        random = 1-prod(1-F(1, p) for p in primes)
        repeats = sum(F(1, p*q) for i, p in enumerate(primes) for q in primes[:i])
        check(0 < rho-random <= repeats, "exceso aleatorio", n)
        for x in range(1, n+1):
            direct = sum(any((x-a) % p == 0 for a, p in zip(labels, primes))
                         for labels in product(*(range(p) for p in primes)))
            check(F(direct, prod(primes)) == random, "modelo independiente", n, x)
            check(0 <= n*rho-freq[x] <= 2*len(primes), "centro", n, x)
            points += 1
        pairs += len(primes)*(len(primes)-1)//2
    return points, pairs


def simultaneous():
    # Modelo independiente de sitios. Una fila entera libre es rara por primo,
    # pero la unión de estos sucesos sobre todo el intervalo es muy probable.
    n, m, w = 1 << 20, 13, F(3, 8)
    a, b = log_bounds(n)
    check(int(a) == int(b) == m, "tramo de la prueba de estrés")
    primes = [q for q in range(n//(m+1)+1, 2*n//(2*m+1)+1)
              if all(q % k for k in range(2, isqrt(q)+1))]
    sizes = [n % q for q in primes]
    check(all(q*q > n and n//q == m and 2*s >= q for q, s in zip(primes, sizes)),
          "banda de pares")
    rows = sum(sizes)
    p = w**(m+1)
    per_prime = max(sizes)*p
    # Como mucho n pares que se tocan por par ordenado de primos distintos.
    variance = rows*p+n*len(primes)*(len(primes)-1)*p*p*(1/w-1)
    joint = 1-variance/(rows*p)**2
    check(per_prime < F(82, 1000) and joint > F(93, 100), "eventos distintos")
    return len(primes), rows, ceil(1000*per_prime), int(1000*joint)


def constants():
    # Cuadratura monótona de −log D para u=9/25, d=1. En la primera celda
    # se usa D(w+x||w) >= 2 x^2 para integrar la singularidad inicial.
    u, n = F(9, 25), 1024
    step = (1-u)/n
    left = right = F(0)
    for i in range(1, n+1):
        a, b = kl(u+i*step, u)
        left -= step*log_bounds(b)[1]
        if i < n:
            right -= step*log_bounds(a)[0]
    right += step*(2-log_bounds(2*step*step)[0])
    h = sum(UNIT//i for i in range(1, n+1))
    a, b = log_bounds(n)
    left += F(h, UNIT)-b-F(1, n)
    right += F(h+n, UNIT)-a
    lo = -2*u*log_bounds(LOG_TWO[1])[1]
    hi = -2*u*log_bounds(LOG_TWO[0])[0]
    check(0 < right-left < F(1, 50) and left+lo > right, "base del logaritmo")
    return int(1000*left), ceil(1000*right), int(1000*(left+lo)), ceil(1000*(right+hi))


def main():
    tests = quadrature("--self-test" in sys.argv)
    print("CONTROL_OK extremos", endpoints(), "márgenes", margins(),
          "cuadratura", tests, "centros", centers(), "sucesos", simultaneous(),
          "constantes", constants())


if __name__ == "__main__":
    main()
