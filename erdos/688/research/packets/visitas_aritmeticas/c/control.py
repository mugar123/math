"""Pruebas finitas de la separación de valores, B-380 C."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import sys

P = (11, 13, 17, 19)
T = (23, 29, 31)
S = (37, 41, 43, 47)
N = 5000
H = 1200


def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)


def exponentes():
    # Unidades de 10^(-5), con epsilon = 5.
    bajo, alto, medio, r = 36800, 36900, 49000, 49750
    longitud = 13200 - 5
    primero = max(2 * alto, 75100) - (100000 - r - 2 * 5)
    segundo = max(0, 86800 - bajo - medio) + 100000 - r - 2 * longitud + 5
    exigir((primero, segundo) == (24860, 24865), "coste de las listas")
    exigir(2 * max(primero, segundo) + 2 * 5 < r, "separación sin margen")
    exigir(2 * bajo + r > 100000 and 49300 + r < 100000, "productos reales")
    exigir(max(alto + r, 86800) + longitud < 100000, "pérdida de filas")
    exigir(3 * bajo > 86800 and 2 * r > 86800, "divisores del diámetro")
    return r - 2 * max(primero, segundo)


def filas():
    # Clases auténticas centradas en 1, salvo dos testigos de T.
    testigo = dict(zip(T, (1, 1 + 11 * 37, 1 + 13 * 37)))
    aceptadas = 0
    centros = []
    mayor = 0
    for r in S:
        bloques = defaultdict(dict)
        for p in P:
            # Primer modelo con segundas clases 1, y=x si cabe e y=1 si no.
            por_valor = defaultdict(set)
            for x in range(1, N + 1):
                if (x - 1) % p or (x - 1) % r:
                    continue
                y = x if x <= H + 1 else 1
                por_valor[y].add(x)
                # Segundo modelo con valor y=1 para todas las visitas con testigo.
                if any((x - testigo[q]) % q == 0 for q in T):
                    bloques[1].setdefault(p, set()).add(x)
            mayor = max(mayor, len(por_valor))
            exigir(len(por_valor) <= 1 + H // (p * r), "lista de pareja")
        for y, grupo in bloques.items():
            for m in range(1, 6):
                filas_largas = [f for f in grupo.values() if len(f) >= m]
                l = len(filas_largas)
                if l < m:
                    # Análogo finito con factor de recorte l/m.
                    raras = Counter(x for f in filas_largas for x in f)
                    exigir(m * sum(k * k for k in raras.values()) <= (m + l) * sum(raras.values()),
                           "segundo momento de los grupos escasos")
                    continue
                grado = Counter(x for f in filas_largas for x in f)
                total = sum(grado.values())
                exigir(sum(k * k for k in grado.values()) <= total + l * (l - 1),
                       "dos filas comparten dos sitios")
                exigir(2 * len(grado) >= m * m, "unión de las filas")
                exigir(len(grado) <= sum(1 + N // (q * r) for q in T),
                       "capacidad de testigos")
                aceptadas += 1
                if m >= 2:
                    centros.append((r, y, m, l, len(grado)))
    exigir((37, 1, 2, 2, 4) in centros, "centro con testigos distintos")
    exigir(mayor == 3, "fila con varias posibilidades")
    return aceptadas, centros


def colores():
    def masa(banda, bits):
        pesos = [Fraction(1, v) for v in banda]
        return sum(w * b for w, b in zip(pesos, bits)) / sum(pesos)

    casos = 0
    for bits in product(range(2), repeat=len(P) + len(S)):
        a = masa(P, bits[:len(P)])
        b = masa(S, bits[len(P):])
        u, v = a * b, (1 - a) * (1 - b)
        exigir((u + v) ** 2 <= max(u, v), "masa de los colores")
        casos += 1
    return casos


def diferencias(limite):
    for delta in range(1, limite + 1):
        exigir(sum(delta % r == 0 for r in S) <= 1,
               f"dos primos altos dividen la diferencia {delta}")
        exigir(sum(delta % p == 0 for p in P) <= 2,
               f"tres primos bajos dividen la diferencia {delta}")


if __name__ == "__main__":
    margen = exponentes()
    grupos = filas()
    casos = colores()
    diferencias(S[0] * S[1] if "--self-test" in sys.argv else H)
    print("CONTROL_OK", "margen", margen, "grupos", grupos, "colores", casos)
