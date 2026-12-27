#!/usr/bin/env python3
"""B-292. Pruebas independientes con enteros y fracciones en una franja real."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def primo(k):
    return k >= 2 and all(k % i for i in range(2, isqrt(k) + 1))


def criba(q, modulos):
    # Bloque (1000,2000], z de ensayo. Resolver el sistema triangular desde arriba.
    z = 17
    mu = {1: 1}
    for l in range(2, z + 1):
        mu[l] = -sum(v for d, v in mu.items() if not l % d)
    libres = [d for d in mu if mu[d]]
    phi = {d: sum(gcd(j, d) == 1 for j in range(1, d + 1)) for d in libres}
    m = lcm(*phi.values())
    g = sum(m // phi[d] for d in libres)
    coef = {}
    for d in reversed(libres):
        resto = sum(c // e for e, c in coef.items() if e % d == 0)
        coef[d] = d * (mu[d] * (m // phi[d]) - resto)
    exigir(coef[1] == g, "normalización de la criba")
    principal = sum(Fraction(a * b, lcm(d, e))
                    for d, a in coef.items() for e, b in coef.items())
    exigir(principal == m * g, "forma cuadrática", principal)
    cuentas = Counter(r % q for r in modulos)
    exigir(q > z and not cuentas[0], "clase cero", q)
    for b in range(q):
        puntos = range(1001 + (b - 1001) % q, 2001, q)
        suma = sum(sum(c for d, c in coef.items() if j % d == 0) ** 2 for j in puntos)
        exigir(suma >= g * g * cuentas[b], "mayoración", b)
        exigir(abs(q * suma - 1000 * principal) <= q * sum(map(abs, coef.values())) ** 2,
               "error del recuento", b)
    return len(libres), q, g, m


def franjas(n, ps):
    centros = (0, 0, 0, 1, 1, 2)
    a = {p: (1 + k * 1201 * ps[0]) % p for p, k in zip(ps, centros)}
    etiquetas = {}
    filas = {}
    for p in ps:
        fila = {}
        for x in range(a[p] or p, n + 1, p):
            aciertos = frozenset(q for q in ps if x % q == a[q])
            if len(aciertos) > 1:
                etiquetas[x] = aciertos
                fila[x] = len(aciertos) - 1
        filas[p] = fila
    # Ley de X por el segundo factorial frente a parejas y representantes.
    masa = {x: len(s) * (len(s) - 1) for x, s in etiquetas.items()}
    parejas = Counter()
    for p, q in combinations(ps, 2):
        z = a[p] + p * (((a[q] - a[p]) * pow(p, -1, q)) % q)
        for x in range(z or p * q, n + 1, p * q):
            parejas[x] += 2
    exigir(masa == parejas, "ley de X")
    w = sum(len(s) - 1 for s in etiquetas.values())
    exigir(w == sum(Fraction(masa[x], len(s)) for x, s in etiquetas.items()), "inversa")
    exigir(w <= sum(map(len, filas.values())) <= 2 * w, "soporte")
    exigir(sum(masa.values()) == sum(sum(f.values()) for f in filas.values()), "filas")
    return filas, etiquetas, masa, w


def alternativas(n, filas, etiquetas, mutar):
    # Factorizar cada diferencia de índices. Cada una admite a lo sumo un r.
    canales = estrictos = testigos = 0
    ejemplo = None
    for p, fila in filas.items():
        mods = [r for r in range(n // (23 * p) + 1, 2 * n // (23 * p) + 1) if primo(r)]
        exigir(min(mods) ** 2 > n // p, "longitud", p)
        divisor = {j: r for r in mods for j in range(r, n // p + 1, r)}
        vecinos = defaultdict(Counter)
        for x, y in combinations(fila, 2):
            r = divisor.get(abs(x - y) // p)
            if r:
                exigir(etiquetas[x] & etiquetas[y] == {p}, "etiqueta compartida", x, y)
                vecinos[r][x] += fila[y]
                vecinos[r][y] += fila[x]
        k = sum(fila.values())
        exigir(k * k <= len(fila) * (k + (len(filas) - 1) * (len(filas) - 2)), "ternas", p)
        for r in mods:
            cubos = defaultdict(list)
            for x, d in fila.items():
                cubos[x % r].append(d)
            colisiones = [v for v in cubos.values() if len(v) > 1]
            j = sum(map(sum, colisiones))
            e = sum(sum(v) - max(v) for v in colisiones)
            coste = sum(vecinos[r].values())
            doble = sum(fila[x] * c for x, c in vecinos[r].items())
            exigir(len(fila) - r <= e <= j <= coste <= doble, "errores", p, r)
            exigir(doble == sum(sum(v)**2 - sum(d * d for d in v) for v in colisiones),
                   "parejas distintas", p, r)
            exigir(j == sum(fila[x] for x in vecinos[r]), "masa de (22)", p, r)
            if (p, r) == (379, 1201):
                exigir(sorted(cubos[1]) == [1, 2, 2], "tres sitios")
                uniforme = Fraction(len(vecinos[r]), len(fila))
                correcta = Fraction(j, k)
                elegida = uniforme if mutar else correcta
                exigir(elegida == Fraction(sum(fila[x] for x in vecinos[r]), k),
                       "ley de X en la fila", p, r, elegida, "!=", correcta)
                exigir(uniforme != correcta, "mutación sin contraste")
                ejemplo = (e, j, coste, doble, k, len(vecinos[r]), len(fila))
            canales += 1
            estrictos += e < j < coste < doble
            testigos += j
    exigir(ejemplo and estrictos, "falta contraste")
    return canales, estrictos, testigos, ejemplo


def proyecciones(modulos, filas, masa):
    # Las entropías se exponencian tras multiplicar por el peso entero total.
    t = sum(masa.values())
    k = {p: sum(f.values()) for p, f in filas.items()}
    den = prod(c ** c for c in k.values())
    tot = t ** t
    pruebas = adaptados = 0
    for r in modulos:
        globales = Counter()
        nucleo = Counter()
        for x, w in masa.items():
            globales[x % r] += w
            if w == 2:
                nucleo[x % r] += w
        tc = sum(nucleo.values())
        norma = r * r * sum(c * c for c in nucleo.values()) - r * tc * tc
        hist = Counter(globales.values())
        hist[0] = r - len(globales)
        triangular = sum(Fraction(c * (r * b - t)**2, r * t * (r * b + t))
                         for b, c in hist.items())
        exigir(triangular <= Fraction(2 * norma, r * t * t) + Fraction(4 * (t - tc), t),
               "núcleo y cola", r)
        conjunta = Counter()
        numerador = info = base = 1
        for p, fila in filas.items():
            local = Counter()
            for x, d in fila.items():
                local[x % r] += d
            conjunta.update(local)
            numerador *= prod((r * a) ** a for a in local.values())
            info *= prod((t * a) ** a for a in local.values())
            base *= prod((k[p] * globales[z]) ** a for z, a in local.items())
            # Si solo p=379 usa la mitad inferior, dado r de ella P es constante.
            if p == 379 and 2 * r <= 3000:
                exigir(any(t * a != k[p] * globales[z] for z, a in local.items()),
                       "mezcla adaptada", r)
                adaptados += 1
            u = sum(min(a * r, k[p]) for a in local.values())
            b = sum(min(a * t, k[p] * globales[z]) for z, a in local.items())
            resto = max(0, abs(r * b - t * u) - 2 * k[p] * r * (t - tc))
            exigir(resto**2 <= k[p] * u * norma, "solapamiento relativo", p, r)
            segundo = r * sum(a * a for a in local.values())
            exigir(u * (k[p]**2 + segundo) >= r * k[p]**3, "Jensen", p, r)
            exigir(all(globales[z] >= a for z, a in local.items()), "soporte KL", p, r)
            pruebas += 1
        exigir(conjunta == globales, "mezcla", r)
        global_kl = prod((r * a) ** a for a in globales.values())
        exigir(numerador * base * tot == den * info * global_kl and info > base,
               "cadena KL", r)
    return len(modulos), pruebas, adaptados


def control(mutar):
    n = 10 ** 7
    exigir(500**500 > n**187 and 23**500 <= n**101 and n**212 <= 1000**500,
           "extremos de las bandas")
    ps = [p for p in range(2, 501) if primo(p) and n**184 < p**500 <= n**187]
    exigir(ps == [379, 383, 389, 397, 401, 409], "primos", ps)
    filas, etiquetas, masa, w = franjas(n, ps)
    casos = alternativas(n, filas, etiquetas, mutar)
    mods = [r for r in range(1001, 2001) if primo(r)]
    exigir(2000 * max(ps) <= n, "bloque común")
    for a in range(21):
        for b in range(21):
            for u in range(1, 21):
                exigir(u * abs(min(a, b) - min(a, u)) <= min(a, u) * abs(b - u),
                       "mínimos", a, b, u)
    muestra = len(masa), sum(masa.values()), w
    return muestra, casos, criba(ps[0], mods), proyecciones(mods, filas, masa)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    try:
        datos = control(parser.parse_args().self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
