#!/usr/bin/env python3
"""Controles finitos de los retornos y del lector racional de B."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product


def comprobar(condicion, texto):
    if not condicion:
        raise ValueError(texto)


def retornos(mutacion):
    n = 3801
    primos = (11, 13, 31)
    izquierda, derecha = (17, 19), (23, 29)
    z = {11: 1, 13: (1 + 17 * 23) % 13, 31: 1}
    b = sum(F(1, q) for q in izquierda)
    c = sum(F(1, r) for r in derecha)
    cruce = {}
    total = 0
    for q, r in product(izquierda, derecha):
        sitios = list(range(1, n + 1, q*r))
        reales = [x for x in range(1, n + 1) if x % q == x % r == 1]
        if mutacion and (q, r) == (17, 23):
            sitios[1] += 1
        comprobar(sitios == reales, "paso qr alterado")
        total += len(sitios)
        for p in primos:
            comprobar(p*q*r > n and len({x % p for x in sitios}) == len(sitios),
                       "un residuo repetido en la trayectoria")
        soportes = [{p for p in primos if x % p == z[p]} for x in sitios]
        comprobar(sum(map(len, soportes)) == len(set().union(*soportes)),
                   "productos exteriores sobre soportes repetidos")
        for x in sitios:
            cruce[x] = cruce.get(x, F(0)) + F(1, q*r)/b/c * F(1, len(sitios)) * F(len(sitios)*q*r, n)
    for x in range(1, n+1):
        t = sum(x % q == 1 for q in izquierda)
        s = sum(x % r == 1 for r in derecha)
        comprobar(cruce.get(x, 0) == F(t*s, n)/b/c, "densidad del cruce")
    comprobar(len(cruce) < total, "faltan empates")
    return total


def lector():
    # Ejemplo fuera del régimen asintótico, con un dato sustituido.
    rho, B, delta = F(19, 20), F(3, 2), F(1, 10)
    n, p = 2, 2
    comprobar(B > rho**-4 and (1+delta)**2 < B*rho**4, "parámetros")
    tau = delta/(4*B*n*n)
    y = [F(0), F(0)]
    ley = [1-rho, rho]
    for j in range(1000):
        grad = [p*ley[i]/(1+y[i]) for i in range(p)]
        fuera = [i for i in range(p) if y[i] < 1-delta]
        malos = [i for i in fuera if grad[i] > (1+delta)/B]
        if not malos:
            comprobar(fuera == [0] and j > 0, "clases elegidas")
            return j
        k = malos[0]
        vector = [p*(i == k) - y[i]/B for i in range(p)]
        pendiente = sum(vector[i]*grad[i]/p for i in range(p))
        comprobar(pendiente > delta/B, "ascenso del potencial")
        y = [y[i] + tau*vector[i] for i in range(p)]
        comprobar(min(y) >= 0 and max(y) <= 1 and sum(y)/p <= B, "coste")
    raise ValueError("lector sin parada")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        n = retornos(args.self_test)
        pasos = lector()
    except ValueError as exc:
        print("VIOLATION:", exc)
        return 10
    print(f"CONTROL_OK retornos={n} pasos={pasos}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
