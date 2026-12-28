"""Revisión C de B. Fronteras exactas de (1) e identidad (7) por dos cuentas."""
import sys
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def exigir(condicion, descripcion):
    if not condicion:
        raise ValueError(descripcion)


def saltos(mutacion):
    L, M, B = 127, 6, 5
    n = L * M
    total = ceros = extremos = 0
    for p, r in product((3, 5), (47, 53, 59)):
        op = p * r
        d, resto = divmod(op, L)
        observados = Counter()
        for x0 in range(op):
            puestos = []
            for x in range(x0 or op, n + 1 - op, op):
                j, t = divmod(x - 1, L)
                jj, tt = divmod(x + op - 1, L)
                puestos.append((j, jj, (B * (t + 1) - 1) // L, (B * (tt + 1) - 1) // L))
            rotacion = []
            for j in range(M):
                t = (x0 - j * L - 1) % op + 1
                ceros += t == op
                if t > L:
                    continue
                extremos += t + resto == L
                e = int(t + resto >= L) if mutacion else int(t + resto > L)
                jj = j + d + e
                if jj >= M:
                    continue
                i = (B * t - 1) // L
                ii = (B * (t + resto - e * L) - 1) // L
                rotacion.append((j, jj, i, ii))
                observados[j, e, i, ii] += 1
            exigir(puestos == rotacion, "el extremo derecho requiere acarreo estricto")
            total += len(puestos)
        for j, e, i, ii in product(range(M), range(2), range(B), range(B)):
            if j + d + e >= M:
                continue
            bajo = max(i * L, ii * L + B * (e * L - resto))
            alto = min((i + 1) * L, (ii + 1) * L + B * (e * L - resto))
            esperado = max(0, alto - bajo)
            exigir(abs(B * observados[j, e, i, ii] - esperado) < B,
                   "longitud tras promediar el origen")
    exigir(ceros > 0 and extremos > 0, "extremos ausentes")
    return total, ceros, extremos


def proyeccion():
    primos = (2, 3, 5, 7, 11, 13)
    # Cada transición lleva su propio par de constantes sustraídas en sextos.
    transiciones = ((1, 324, 1, 3, 1), (324, 647, 2, 1, 2), (647, 970, 5, 4, 4))
    indices = range(len(primos))
    terminos = []
    for z in product(*(range(q) for q in primos)):
        valor = 0
        for x, y, a, b, c in transiciones:
            mx = sum((x - z[i]) % primos[i] == 0 for i in indices) > 2
            my = sum((y - z[i]) % primos[i] == 0 for i in indices) > 2
            valor += c * (6 * mx - a) * (6 * my - b)
        terminos.append((z, valor))

    def diferencia(t, a, d):
        return sum((-1) ** (d - h) * comb(d, h) * (6 * (t + h > 2) - a)
                   for h in range(d + 1))

    controles = mixtos = 0
    for A in combinations(indices, 3):
        i, j, l = A
        objetivo = (1 % primos[i], 324 % primos[j], 324 % primos[l])
        sal = [tuple(primos[k] * (t == v) - 1 for t in range(primos[k]))
               for k, v in zip(A, objetivo)]
        # 36 |G| veces P_A F, calculado directamente sobre todos los residuos.
        directo = sum(valor * sal[0][z[i]] * sal[1][z[j]] * sal[2][z[l]]
                      for z, valor in terminos)
        fuera = [primos[k] for k in indices if k not in A]
        expansion = 0
        for x, y, a, b, c in transiciones:
            frecuencias = Counter()
            for u in product(*(range(q) for q in fuera)):
                X = sum((x - t) % q == 0 for q, t in zip(fuera, u))
                Y = sum((y - t) % q == 0 for q, t in zip(fuera, u))
                frecuencias[X, Y] += 1
            for eleccion in product((x, y), repeat=3):
                d = eleccion.count(x)
                delta = sum(numero * diferencia(X, a, d) * diferencia(Y, b, 3 - d)
                            for (X, Y), numero in frecuencias.items())
                if d in (1, 2):
                    exigir(delta > 0, "diferencia mixta no positiva")
                    mixtos += 1
                factor = prod(primos[h] * (v % primos[h] == w) - 1
                              for h, v, w in zip(A, eleccion, objetivo))
                expansion += c * factor * delta
        exigir(directo == expansion, "la proyección no coincide con (7)")
        controles += 1
    return controles, mixtos


if __name__ == "__main__":
    try:
        datos = saltos("--self-test" in sys.argv)
        print("CONTROL_OK", "saltos", datos, "proyecciones y signos", proyeccion())
    except ValueError as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10)
