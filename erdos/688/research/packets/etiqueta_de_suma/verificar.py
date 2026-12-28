"""B-354. Cuentas exactas de fases, listas, códigos y dilataciones."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def escalas():
    a, b = F(".582"), F(".583")
    t, u = F(".36790"), F(".36792")
    p, P = F(".36793"), F(".36795")
    c, C = F(".368"), F(".36808")
    q, Q = F(".36814"), F(".3682")
    exigir(t*sum(F(1, factorial(i)) for i in range(10)) > 1, "corte")
    exigir(t < u < p < P < c < C < q < Q and
           a*(1-t) < p and Q < b*(1-u), "franjas")
    s = 2-2*t-p-q-c
    exigir(s == F(".16013") < F(".161") < 1-u-P == F(".26413"), "mensajes")
    z = F(".001")
    exigir(b-F(".5") < F(".084") == 3-5*b-z and 3*b-2 < 0, "grupos")
    mu, d = 1-2*b-z, 3-5*b-z
    for v in (mu, (5*b-3+mu)/2, (3*b-2+d)/2):
        exigir(v+b-F(".5") < 0, "transferencia", v)
    exigir(3*b-F(7, 4) < b-F(".5"), "media del cuadrado")
    return str(s), str(1-u-P)


def dilataciones():
    # Coeficientes sin término constante. Se cuentan todas las colisiones.
    n, choques, ensayos = 0, 0, 0
    for L, H in product(range(2, 20), range(1, 21)):
        f = {m: (m*m+5*L*m+3) % 17-8 for m in range(1, 2*L)}
        total, mult = Counter(), Counter()
        for h in range(1, H+1):
            for m, v in f.items():
                total[m*h] += v
                mult[m*h] += 1
        e = sum(a*a for a in total.values())
        e0 = sum(a*a for a in f.values())
        exigir(e <= H*max(mult.values())*e0, "Parseval de dilataciones")
        e1 = 0
        for h, g in product(range(1, H+1), repeat=2):
            for m, v in f.items():
                if h*m % g == 0:
                    e1 += v*f.get(h*m//g, 0)
        exigir(e == e1, "colisiones", L, H)
        choques += sum(d*(d-1)//2 for d in mult.values())
        n += e
        ensayos += 1
    return ensayos, choques, n


def primo(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))


def modab(x, d):
    return min(x % d, (-x) % d)


def redondear(a, b):
    return (2*a+b)//(2*b)


def fases(mutacion=False):
    p, q, M, N = 10007, 21001, 1810061, 3
    x0, y0, t = 521, 1532, 1300777
    k, L = (M-x0)//p+1, (M-y0)//q+1
    D, G = N*N, N**3
    T = L*G
    exigir(primo(p) and primo(q) and p*p > M, "primos")
    ondas, vueltas, casos = 0, Counter(), 0
    for c in range(13000, 17500):
        if not primo(c):
            continue
        a, ip = (1321*M+97*c+3124) % c, pow(p, -1, c)
        for h in range(1, c//(G*k)+1):
            alineado = G*modab(h*M*ip, c) <= c
            if not mutacion and not alineado:
                continue
            if mutacion and alineado:
                continue
            if any(L*modab(d*h*q*ip, c) <= 2*D*c for d in range(1, N)):
                continue
            ondas += 1
            for u, v in product((-1, 1), repeat=2):
                A = u*x0+v*y0+t
                d0 = (A+min(0, u*p*(k-1))+min(0, v*q*(L-1))-1)//M
                beta = redondear(T*u*v*h*q*ip, c) % T
                phi = redondear(G*h*u*ip*(a-A+d0*M), c) % G
                exigir(all(L*modab(d*beta, T) >= D*T for d in range(1, N)),
                       "frecuencia redondeada")
                for m, d in product(range(L), range(d0, d0+3)):
                    l = (u*ip*(a-A+d*M-v*q*m)) % c
                    if l >= k:
                        continue
                    w = A+u*p*l+v*q*m-d*M
                    if not 1 <= w <= M:
                        continue
                    exigir(w % c == a, "congruencia")
                    distancia = modab(G*beta*m-T*phi, T*G)
                    exigir(distancia <= 5*T, "corrección de la vuelta", c, h, m, d-d0)
                    vueltas[d-d0] += 1
                    casos += 1
    exigir(len(vueltas) == 3 and ondas > 0, "frontera", vueltas)
    return ondas, casos, tuple(vueltas[i] for i in range(3))


def mensajes():
    M, p, q, C = 74, 11, 31, (13, 17, 19, 23, 29)
    X, Y = range(2, M+1, p), range(1, M+1, q)
    k, L = len(X), len(Y)
    r = J = 2
    ensayos = 0
    mayor = 0
    distintos = 0
    for u, t in ((1, 2), (-1, 29), (1, 58)):
        B = {}
        for i, j in product(range(k), range(L)):
            z = (X[i]+u*Y[j]+t-1) % M+1
            B[i, j] = [d for d, c in enumerate(C) if z % c == (M+1) % c]
        S = sum(map(len, B.values()))
        pesos = Counter(d for a in B.values() for d in a)
        exigir(S > 0 and sum(pesos.values()) == S, "masa")
        for d in range(len(C)):
            for j in range(L):
                exigir(sum(d in B[i, j] for i in range(k)) <= 2, "candidatos")
        tablas = list(product(range(J), repeat=len(C)))
        for f in product(range(r), repeat=k):
            n, n1, T = Counter(), Counter(), {}
            for i, j in B:
                m = f[i], j
                n[m] += 1
                n1[m] += len(B[i, j])
                T.setdefault(m, set()).update(B[i, j])
            llaves = tuple(n)
            base = J*sum(abs(n1[m]*k*L-S*n[m]) for m in llaves)
            suma = rechazo = tipo0 = 0
            por_m = {m:Counter(d for i in range(k) if f[i] == m[0]
                               for d in B[i, m[1]]) for m in llaves}
            for g in tablas:
                conteo = Counter()
                for m in llaves:
                    for d, cuenta in por_m[m].items():
                        conteo[m, g[d]] += cuenta
                h = Counter()
                for d in pesos:
                    h[g[d]] += pesos[d]
                t1, t0, tv = 0, 0, 0
                for m, b in product(llaves, range(J)):
                    a = conteo[m, b]
                    t1 += abs(J*a-n1[m])
                    t0 += abs(J*h[b]-S)*n[m]
                    tv += J*abs(k*L*a-h[b]*n[m])
                    error = int(b not in {g[d] for d in T[m]})
                    exigir(not error or not a, "rechazo en ley 1")
                    rechazo += n[m]*error
                    tipo0 += n[m]*h[b]*(1-error)
                exigir(base <= tv <= base+k*L*t1+t0, "triangular", t, f, g)
                distintos += int(tv > base)
                mayor = max(mayor, tv)
                ensayos += 1
                suma += t1
            exigir(suma**2 <= 2*r*L*J*S*len(tablas)**2, "varianza")
            exacto = sum(n[m]*(J-1)**len(T[m])*J**(len(C)-len(T[m])+1)
                         for m in llaves)
            exigir(rechazo == exacto, "ningún grupo disponible")
            tope = sum(n[m]*(J*sum(pesos[d] for d in T[m])+S*len(T[m]))
                       for m in llaves)
            exigir(J*tipo0 <= len(tablas)*tope, "falsos positivos")
    exigir(0 < distintos < ensayos, "discriminación")
    return ensayos, distintos, mayor


def principal():
    if sys.argv[1:] == ["--self-test"]:
        fases(True)
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", escalas(), dilataciones(), fases(), mensajes())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
