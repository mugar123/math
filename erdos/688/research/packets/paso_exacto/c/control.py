"""Control exacto de B-382 C. Las fracciones tienen denominador pequeño."""

import itertools
import sys
from fractions import Fraction


def exigir(condicion, mensaje):
    if not condicion:
        print("VIOLATION:", mensaje)
        raise SystemExit(10)


def ensayo(falsar):
    primos_p = (5, 7, 11)
    primos_r = (53, 59)
    listas = {37: (2, 4, 17), 41: (7,), 43: (0, 3), 47: ()}
    saltos = (1, 2, 3)
    n = 3851
    exigir(max(saltos) < min(primos_p)
           and max(saltos) * max(primos_p) < min(listas), "escala")
    visibles = 0
    centros = 0
    interior = 0
    exteriores = 0
    for r in primos_r:
        for x in range(1, n + 1):
            acumuladas = {q: Fraction() for q in listas}
            for p in primos_p:
                directo = Fraction()
                todas = Fraction()
                externas = Fraction()
                suprimibles = 0
                for q, opciones in listas.items():
                    if not opciones:
                        continue
                    origen = x % q
                    suprimibles += origen in opciones
                    reales = sum((x + k * p * r) % q in opciones for k in saltos)
                    calculadas = sum(
                        (origen + k * p * (r + int(falsar))) % q in opciones
                        for k in saltos)
                    directo += Fraction(reales, len(opciones))
                    masa = Fraction(calculadas, len(opciones))
                    todas += masa
                    acumuladas[q] += masa
                    if origen not in opciones:
                        externas += masa
                    else:
                        centros += calculadas
                exigir(todas == directo, f"paso real en p={p}, r={r}, x={x}")
                exigir(0 <= directo - externas <= suprimibles, "coste de borrado")
                visibles += externas > 0
                if x % p == 2 and x % r == 1:
                    for k in saltos:
                        y = x + k * p * r
                        if y <= n:
                            interior += 1
                            exigir(y % p == 2 and y % r == 1, "traslado de fila")
                        else:
                            exteriores += 1
            exigir(max(acumuladas.values()) <= 1, "reutilización entre primos")
    exigir(min(visibles, centros, interior, exteriores) > 0, "ensayo vacío")
    return visibles, centros, interior, exteriores


def condicionales():
    # Diez sitios, dos en la distinguida 0 y dos en cada otra columna.
    n, q, lote = 10, 5, 3
    inventario = tuple(i for i in range(1, q) for _ in range(2))
    recuentos = {}
    for ruta in itertools.permutations(range(8), lote):
        nombres = tuple(inventario[i] for i in ruta)
        for j in range(lote):
            caja = recuentos.setdefault(nombres[:j], [0] * q)
            caja[nombres[j]] += 1
    pruebas = 0
    for mascara in range(1, 1 << q):
        lista = {j for j in range(q) if mascara & (1 << j)}
        for paso in range(1, q):
            aportes = [
                Fraction(sum((k * paso + i) % q in lista for k in (1, 2)), len(lista))
                if i not in lista else Fraction() for i in range(q)]
            exigir(sum(aportes) <= 2 and max(aportes) <= 1, "media sobre residuos")
            for prefijo, cuentas in recuentos.items():
                esperado = sum(a * b for a, b in zip(aportes, cuentas)) / sum(cuentas)
                exigir(esperado <= Fraction(2 * 2, n - 2 - len(prefijo)),
                       "probabilidad condicionada")
                pruebas += 1
    return pruebas


def prueba_armonica():
    # Un salto llega al centro y los otros tienen grado nulo.
    q_lista = (37, 41, 43, 47)
    D = 7 * 53
    J = 3
    x0 = 2000
    resultados = []
    for k in range(1, J + 1):
        x = x0 - k * D
        perfil = [sum(x % q != x0 % q and (x + h * D - x0) % q == 0
                      for q in q_lista) for h in range(1, J + 1)]
        b = Fraction(sum(perfil), J)
        r = J / sum(Fraction(1, 1 + u) for u in perfil) - 1
        exigir(b == Fraction(4, 3) and r <= Fraction(1, J - 1), "centro único")
        resultados.append(str(r))
    return resultados


if __name__ == "__main__":
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    datos = ensayo(bool(sys.argv[1:]))
    print("CONTROL_OK visitas", datos, "medias", condicionales(),
          "armónicas", prueba_armonica())
