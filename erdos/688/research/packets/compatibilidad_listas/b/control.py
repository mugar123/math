#!/usr/bin/env python3
"""B-381 B. Comprobaciones finitas de la elección y el cambio de ley."""
import sys
from fractions import Fraction as F
from itertools import permutations, product

P, S = (3, 5, 7), (11, 13)
L = {17: (0, 1), 19: (1, 4), 23: (1, 3)}
I = range(1, 229)


def verificar(bien, mensaje):
    if not bien:
        raise ValueError(mensaje)


def revisar_exponentes():
    # Unidades de 1/10000. 'menos_u' es el exponente de 1/u.
    menos_u, menos_eps, beta, h, r, bloque = 230, 10, 20, 260, 280, 580
    verificar(h - 2 * menos_eps - menos_u == 10, "concentración inicial")
    verificar(r - h > menos_eps and beta > menos_eps, "masa y coste")
    for inferior, superior in ((3680, 3690), (4975, 4975)):
        b = r - inferior
        gb = superior - bloque + b
        delta = beta + bloque + b + menos_u
        verificar(superior + 4930 < 10000, "producto del resto chino")
        verificar(-2 * menos_eps - menos_u - gb >= 40, "cola por bloque")
        verificar(4930 + 2 * delta <= -210, "segundo momento")


def grados(etiquetas):
    return [sum((x - 1) % p == 0 for p in etiquetas) for x in I]


def pesos(a, b):
    # La constante 2^h permite dividir por dos en cada una de las h etapas.
    return [(x * y) << len(L) for x, y in zip(grados(a), grados(b))]


def columna(w, q, z):
    return sum(w[(z - 1) % q::q])


def avance(w, q, z):
    return [v // 2 if (x - z) % q == 0 else v for x, v in zip(I, w)]


def control_minimo():
    w = pesos(P, S)
    visitas = [[sum((x - a) % q == 0 for q, a in zip(L, camino)) for x in I]
               for camino in product(*L.values())]
    phi = min(sum(v >> k for v, k in zip(w, t)) for t in visitas)
    for orden in permutations(L):
        f = w
        total = 0
        for q in orden:
            m, z = max((columna(f, q, a), a) for a in L[q])
            total += m
            f = avance(f, q, z)
        masa = sum(f)
        coste = sum(max(columna(f, q, z) for z in L[q]) for q in L)
        verificar(coste <= total == 2 * (sum(w) - masa), "telescopado")
        verificar(masa > 0 and phi <= masa, "mínimo entre las elecciones")
        verificar(masa ** masa <= (phi ** masa) << coste, "Jensen en (B2)")
        for t in visitas:
            for k in range(len(L) + 1):
                poca = sum(v for v, d in zip(w, t) if d <= k)
                verificar((masa - poca) * (k + 1) <= coste, "Markov en (B2)")
    return len(visitas)


def control_cambio(falsar):
    familias = P + S
    arboles, distintos = 0, 0
    orden = tuple(L)
    for bits in product((0, 1), repeat=len(familias)):
        muestra = {p for p, bit in zip(familias, bits) if bit}
        a, b = muestra.intersection(P), muestra.intersection(S)
        for a0, b0 in ((a - {3, 5}, b), (a, b - {11})):
            w, w0 = pesos(a, b), pesos(a0, b0)
            cotas = [0] * len(orden)

            def visitar(j, f, f0):
                if j == len(orden):
                    return F(1), F(1)
                q = orden[j]
                u = [q * columna(f, q, z) for z in L[q]]
                v = [q * columna(f0, q, z) for z in L[q]]
                delta = max(abs(x - y) for x, y in zip(u, v))
                cotas[j] = max(cotas[j], delta)
                a1 = [1 << x for x in u]
                a2 = [1 << y for y in v]
                uno, dos = F(0), F(0)
                for z, x, y in zip(L[q], a1, a2):
                    p0 = F(y, sum(a2))
                    # En la falsación se omite el cambio de normalizadores.
                    razon = F(x, y) if falsar else F(x, sum(a1)) / p0
                    verificar(razon <= 1 << (2 * delta)
                              and razon >= F(1, 1 << (2 * delta)), "razón local")
                    e1, e2 = visitar(j + 1, avance(f, q, z), avance(f0, q, z))
                    uno += p0 * razon * e1
                    dos += p0 * razon ** 2 * e2
                verificar(uno == 1, "la razón conjunta pierde su media uno")
                return uno, dos

            _, segundo = visitar(0, w, w0)
            tope = 1
            for delta in cotas:
                tope *= 1 + ((1 << (2 * delta)) - 1) ** 2
            verificar(1 <= segundo <= tope, "segundo momento conjunto")
            distintos += segundo > 1
            arboles += 1
    verificar(distintos > 0, "ningún cambio de ley no trivial")
    return arboles, distintos


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    try:
        revisar_exponentes()
        n = control_minimo()
        arboles, distintos = control_cambio(len(sys.argv) > 1)
    except ValueError as exc:
        print("VIOLATION:", exc)
        return 10
    print(f"CONTROL_OK elecciones={n} órdenes=6 árboles={arboles} cambios={distintos}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
