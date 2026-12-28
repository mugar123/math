#!/usr/bin/env python3
"""Control entero de la rotación con acarreos y de la proyección triple."""
import sys
from itertools import product


def exigir(condicion, detalle):
    if not condicion:
        print("VIOLATION:", detalle)
        raise SystemExit(10)


def comprobar_saltos():
    largo, partes, tramos = 73, 7, 45
    n = largo * tramos
    total, acarreo, borde = 0, [0, 0], 0
    for p in (3, 5, 7):
        r = 29
        m = p * r
        d, resto = divmod(m, largo)
        for a in range(p):
            for b in range(r):
                base = next(x for x in range(1, m + 1)
                            if x % p == a and x % r == b)
                directo = []
                for x in range(1, n - m + 1):
                    if x % p != a or x % r != b:
                        continue
                    j, t = divmod(x - 1, largo)
                    jp, tp = divmod(x + m - 1, largo)
                    i = ((t + 1) * partes - 1) // largo
                    ip = ((tp + 1) * partes - 1) // largo
                    directo.append((j, jp, i, ip, jp - j - d))
                    borde += int(t == largo - 1 or tp == largo - 1)
                rotacion = []
                for j in range(tramos):
                    t = 1 + (base - j * largo - 1) % m
                    if t > largo:
                        continue
                    e = int(t + resto > largo)
                    jp = j + d + e
                    if jp >= tramos:
                        continue
                    tp = t + resto - e * largo
                    rotacion.append((j, jp, (t * partes - 1) // largo,
                                     (tp * partes - 1) // largo, e))
                    acarreo[e] += 1
                exigir(directo == rotacion, ("acarreo", p, r, a, b))
                total += len(directo)
    exigir(min(acarreo) > 0 and borde > 0, "faltan extremos")
    return total, tuple(acarreo), borde


def marcar(grado, factor):
    return factor * int(grado > 2) - 1


def diferencia(grado, orden, factor):
    fila = [marcar(grado + j, factor) for j in range(orden + 1)]
    while len(fila) > 1:
        fila = [b - a for a, b in zip(fila, fila[1:])]
    return fila[0]


def comprobar_proyeccion(alterar):
    primeras, otras = (3, 5, 7), (11, 13, 17)
    columnas = list(product(*(range(q) for q in primeras)))
    fuera = list(product(*(range(q) for q in otras)))
    tabla = dict.fromkeys(columnas, 0)
    predicha = dict.fromkeys(columnas, 0)
    mixtos = []
    for x, y in ((1, 39), (39, 77), (77, 115)):
        def cuentas(z, modulos):
            return (sum(u == x % q for u, q in zip(z, modulos)),
                    sum(u == y % q for u, q in zip(z, modulos)))
        externos = [cuentas(z, otras) for z in fuera]
        coef = [sum(diferencia(i, d, 4) * diferencia(j, 3 - d, 6)
                    for i, j in externos) for d in range(4)]
        exigir(coef[1] == coef[2] and coef[1] > 0, "diferencia mixta")
        mixtos.append(coef[1])
        if alterar:
            coef[1] = -coef[1]
        for z in columnas:
            a, b = cuentas(z, primeras)
            tabla[z] += sum(marcar(i + a, 4) * marcar(j + b, 6)
                            for i, j in externos)
            for sigma in product((x, y), repeat=3):
                peso = coef[sigma.count(x)]
                for v, u, q in zip(sigma, z, primeras):
                    peso *= q * int(v % q == u) - 1
                predicha[z] += peso
    for k, q in enumerate(primeras):
        tabla = {z: q * tabla[z] - sum(
            tabla[z[:k] + (v,) + z[k + 1:]] for v in range(q))
                 for z in columnas}
    exigir(tabla == predicha, "proyección sobre tres etiquetas")
    return len(columnas) * len(fuera), len(tabla), tuple(mixtos)


if __name__ == "__main__":
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    saltos = comprobar_saltos()
    proyeccion = comprobar_proyeccion("--self-test" in sys.argv)
    print("CONTROL_OK", "saltos", saltos, "proyección", proyeccion)
