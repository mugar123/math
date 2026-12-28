"""C. Control finito de los paquetes y de la proyección por parejas."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial


def exigir(condicion, motivo):
    if not condicion:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def revisar_constantes():
    # Aproximaciones alternas de log(1+1/x).
    def cota(x, n):
        return sum(Fraction((-1) ** (k + 1), k * x**k)
                   for k in range(1, n + 1))

    exigir(cota(370, 3) / cota(368, 2) / Fraction(999, 1000)**2
           < Fraction(997, 1000), "margen de parejas")
    exp_menos_dos = sum(Fraction((-2)**i, factorial(i)) for i in range(12))
    exigir((1 + exp_menos_dos) / 2 > Fraction(567, 1000), "potencial de dos")
    coseno = sum(Fraction(1, factorial(2*i)) for i in range(1, 5))
    exigir(coseno + Fraction(2, factorial(10)) < Fraction(544, 1000),
           "constante del incremento")
    exigir((Fraction(63, 64) * 567 - 16 - 8) / 544 > Fraction(98, 100),
           "telescopio")


def revisar_peso():
    # Se agrupan los sumandos con igual densidad. El polinomio de Taylor
    # de grado impar es una cota por debajo de exp(-x) para x no negativo.
    k = 256
    n = 160 * k
    fila = [0] * n
    fila[n//2:n//2+k//2] = [2] * (k//2)
    pref = [0]
    for v in fila:
        pref.append(pref[-1] + v)
    total = Fraction()
    h = k//128
    while h <= 16*k:
        datos = Counter()
        for i in range(n - 2*h + 1):
            delta = 2*pref[i+h] - pref[i] - pref[i+2*h]
            if delta:
                datos[pref[i+2*h] - pref[i]] += delta**2
        for d, peso in datos.items():
            t = Fraction(-d, 2*h)
            exp_inf = sum(t**i / factorial(i) for i in range(10))
            total += peso * exp_inf / (4*h*h)
        h *= 2
    exigir(total > k * Fraction(97, 100), "signo o peso del grupo")
    return int(1000*total/k)


def contactos(xs, ys):
    return {(x, y) for x in xs for y in ys if abs(x-y) < 3}


def revisar_tablas(mutante):
    primos = (53, 59, 67, 73)
    plazas = (1, 1, 10, 11, 20, 20, 28, 30)
    aristas = [(i, i+1) for i in range(0, 8, 2)]
    largo = 105
    casos = comparaciones = vacias = 0
    for etiquetas in sorted(set(permutations(primos * 2))):
        if any(etiquetas[i] == etiquetas[j] for i, j in aristas):
            continue
        parejas = {tuple(sorted((etiquetas[i], etiquetas[j])))
                   for i, j in aristas}
        if not mutante and len(parejas) < len(aristas):
            continue
        sitios = {p: [x for x, q in zip(plazas, etiquetas) if q == p]
                  for p in primos}
        exigir(all(5 <= y-x < p for p, (x, y) in sitios.items()),
               "dos ventanas lejanas incompatibles con una fase")
        for p in primos:
            for q in primos:
                if p >= q:
                    continue
                tabla = contactos(sitios[p], sitios[q])
                if tabla:
                    x, y = min(tabla)
                    reconstruida = contactos(range(x, largo, p), range(y, largo, q))
                    exigir(tabla == reconstruida,
                           "reutilizar una pareja altera su tabla aritmética")
                else:
                    vacias += 1
                    exigir(any(not contactos(range(0, largo, p), range(b, largo, q))
                                for b in range(largo-q)), "tabla vacía imposible")
                comparaciones += 1
        casos += 1
    exigir(casos > 0 and comparaciones == 6*casos and vacias == 2*casos,
           "conteo de proyecciones")
    return casos, comparaciones, vacias


def main():
    analizador = argparse.ArgumentParser()
    analizador.add_argument("--self-test", action="store_true")
    args = analizador.parse_args()
    revisar_constantes()
    milesimas = revisar_peso()
    casos, pares, vacias = revisar_tablas(args.self_test)
    print("CONTROL_OK", "milésimas", milesimas, "asignaciones", casos,
          "tablas", pares, "vacías", vacias)


if __name__ == "__main__":
    main()
