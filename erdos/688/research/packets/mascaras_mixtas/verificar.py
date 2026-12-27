"""B-155. Fibras locales de los dos cambios de peso y proyección geométrica."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from math import ceil, gcd, isqrt, prod


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primo(r):
    return r > 1 and all(r % a for a in range(2, isqrt(r) + 1))


def factor(r, x, z):
    a = F((r - 1) * (r - 2), r * (r - 3))
    return a * F(r - 3, r - 2) ** ((x % r == 0) + (z % r == 0))


def carta(c, r):
    # Numeradores con denominador común (r-1)(r-3), incluidos los dos pesos primos.
    den = (r - 1) * (r - 3)
    tabla = {(i, j): factor(r, i, j) * F(r, r - 1) ** 2 * den
             for i in (0, 1) for j in (0, 1)}
    filas = [[0] * r for _ in range(4)]
    for p in range(1, r):
        for ell in range(1, r):
            b, q = (p, ell) if c == 1 else (ell, p)
            h, u = q - b, 2 * b - q
            x, z = (c * ell - 2 * p) % r, (c * ell - p) % r
            xx, zz = (-u, h) if c == 1 else (-2 * h, u)
            exigir((xx % r, zz % r) == (x, z), "formas", c, r, p, ell)
            especial = (q - b) % r == 0 or (q - 2 * b) % r == 0
            num = r * (r - 3 if especial else r - 2)
            exigir(tabla[bool(x), bool(z)] == num, "razón", c, r, p, ell)
            for fila, a in zip(filas, (x, z, p, ell)):
                fila[a] += num
    for i, fila in enumerate(filas):
        esperado = [r * den] * r if i < 2 else [0] + [r * r * (r - 3)] * (r - 1)
        exigir(fila == esperado, "fibras locales", c, r, i)
    return 4 * r


def modelo(m):
    # Todos los módulos usados son múltiplos de 12. Para c=2, m/2 tiene
    # los mismos divisores primos y el mismo peso en las unidades.
    unidad = [gcd(i, m) == 1 for i in range(m)]
    peso = F(m, sum(unidad))
    grandes = [r for r in range(5, m + 1) if m % r == 0 and primo(r)]
    correccion = {d: prod(factor(r, d, 1) for r in grandes)
                  for d in range(1, m + 1) if m % d == 0}
    return unidad, peso, correccion


def mascaras(m, c, mutar):
    unidad, peso, correccion = modelo(m)
    viejo, nuevo = Counter(), Counter()
    perdida_tres = 0
    for x in range(m):
        for z in range(m):
            p, y = (z - x) % m, 2 * z - x
            if not unidad[p] or y % c:
                continue
            ell = (y // c) % (m // c)
            # Antes del corte en tres hay un déficit detectable por tres máscaras.
            if ell % 2:
                saldo = (x % 3 == 0) + (z % 3 == 0) - 1
                exigir(saldo == -(ell % 3 == 0), "obstrucción en tres", m, c, x, z)
                perdida_tres -= saldo * peso
            # El control negativo quita la condición de imparidad de ell para c=2.
            if gcd(ell, 3 if mutar and c == 2 else 6) != 1:
                continue
            mixto = peso ** 2 * correccion[gcd(x * z, m)] / 3 if unidad[ell] else 0
            for par in (None, (p % 6, ell % 6)):
                for rol, a in (("x", x), ("z", z), ("p", p)):
                    viejo[par, rol, a] += peso
                    nuevo[par, rol, a] += mixto
                nuevo[par, "ell", ell] += mixto

    exigir(perdida_tres == F(m * m, 6 * c), "pérdida en tres", c, m, perdida_tres)
    contadas = 0

    def comparar(par, rol, a, meta):
        nonlocal contadas
        clave = par, rol, a
        if rol != "ell":
            exigir(viejo[clave] == nuevo[clave] == meta,
                   "c", c, "mod", m, rol, a, "par", par, "ordinaria", viejo[clave],
                   "mixta", nuevo[clave], "prevista", meta)
        else:
            exigir(nuevo[clave] == meta, "cuarta", c, m, par, a, nuevo[clave], meta)
        contadas += 1

    for a in range(m):
        valida_x = a % 2 == 1 if c == 1 else a % 4 == 0
        comparar(None, "x", a, F(m * valida_x * (1 + (a % 3 == 0)), 2))
    for a in range(m):
        valida_z = (a + c) % 2 == 1
        k = 1 + (a % 3 == 0)
        comparar(None, "z", a, F(m * valida_z * k, 2 * c))
        comparar(None, "p", a, m * peso * unidad[a] / (3 * c))
        if a < m // c:
            comparar(None, "ell", a, m * peso * unidad[a] / 3)
    for aa in (1, 5):
        for bb in (1, 5):
            par = aa, bb
            for a in range(m):
                comparar(par, "x", a, F(m, 2) if (a - c * bb + 2 * aa) % (6 * c) == 0 else 0)
                comparar(par, "z", a, F(m, 2 * c) if (a - c * bb + aa) % 6 == 0 else 0)
                comparar(par, "p", a, m * peso / (6 * c) if unidad[a] and a % 6 == aa else 0)
                if a < m // c:
                    comparar(par, "ell", a, m * peso / 6 if unidad[a] and a % 6 == bb else 0)
    exigir(sum(viejo[None, "x", a] for a in range(m)) == F(m * m, 3 * c), "masa", c, m)
    return contadas


def geometria(c):
    # W = 1 en t=y/(cn) entre 99/500 y 101/500, con p/n en una franja
    # de semiancho 1/1000 en torno a 1/4 + c t/3. Intervalos [a,b).
    m, n = 60, 30_000
    unidad, peso, correccion = modelo(m)
    t0, t1, radio = F(99, 500), F(101, 500), F(1, 1000)
    bajo, alto = ceil(n * t0), ceil(n * t1)
    ordinaria = parte = 0
    por_ell = Counter()
    for y in range(c * bajo, c * alto):
        d = F(n, 4) + F(y, 3)
        for p in range(ceil(d - radio * n), ceil(d + radio * n)):
            x, z = y - 2 * p, y - p
            exigir(-n < 2 * x < 2 * z < n and n < 4 * p < 2 * n and x * z != 0,
                   "soporte", c, x, z)
            exigir(2 * (x - p) < -n and n < 2 * (y + p), "salto exterior", c, x, z)
            if not unidad[p % m]:
                continue
            ordinaria += peso
            if y % c or gcd(y // c, 6) > 1:
                continue
            parte += peso
            ell = y // c
            if unidad[ell % m]:
                por_ell[ell] += peso ** 2 * correccion[gcd(x * z, m)] / 3
    area = 2 * radio * c * (t1 - t0)
    exigir(ordinaria == n * n * area, "jacobiano", c, ordinaria)
    exigir(parte == sum(por_ell.values()) == ordinaria / (3 * c), "fracción", c, parte)
    for ell in range(bajo, alto):
        meta = n * 2 * radio * peso * unidad[ell % m] / 3
        exigir(por_ell[ell] == meta, "sección", c, ell, por_ell[ell], meta)
    return ordinaria, parte, por_ell


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    mutar = parser.parse_args().self_test
    modulos = (12, 24, 60, 420)
    filas = sum(mascaras(m, c, mutar) for m in modulos for c in (1, 2))
    primos = [r for r in range(5, 128) if primo(r)]
    locales = sum(carta(c, r) for r in primos for c in (1, 2))
    a, b = geometria(1), geometria(2)
    exigir(a[2] == b[2], "distintas cuartas marginales")
    print("CONTROL_OK", "fibras", filas, "locales", locales, "primos", len(primos),
          "masas", a[0], b[0], "partes", a[1], b[1], "secciones positivas", len(a[2]))


if __name__ == "__main__":
    main()
