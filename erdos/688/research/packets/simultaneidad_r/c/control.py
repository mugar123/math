"""B-383 C. Aritmética de seis congruencias y de los bloques disjuntos."""
from itertools import product
from math import gcd, prod
import sys


def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)


N, COTA = 3000, 500
ORIGEN, PASO = 1000, 100
PRIMOS = (109, 43, 107, 61, 41, 71)
SUSTITUTOS = (23, 29, 31, 37, 47, 53)


def soluciones(pares):
    base = prod(q for _, q in pares[:3])
    pesos = [base//q * pow(base//q, -1, q) for _, q in pares[:3]]
    exigir(base > N, "ventana demasiado larga")
    lista = set()
    for d in range(1, COTA+1):
        x = sum((ORIGEN+i*(PASO-d))*peso
                for (i, _), peso in zip(pares[:3], pesos)) % base
        if 1 <= x <= N and all((x-ORIGEN+i*(d-PASO)) % q == 0 for i, q in pares):
            lista.add((x, d))
    return lista


def direccion(x, d):
    a, b = x-ORIGEN, d-PASO
    g = gcd(a, b)
    exigir(b != 0, "alternativa con el mismo paso")
    return (a//g, b//g) if b > 0 else (-a//g, -b//g)


def sextetos(alterar):
    exigir(min(SUSTITUTOS)**5 > 2*N*COTA, "determinante grande")
    exigir(min(SUSTITUTOS)**3 > N+6*COTA, "tres divisores")
    ambiguos = 0
    comprobaciones = 0
    for qs in product(*zip(PRIMOS, SUSTITUTOS)):
        datos = tuple(enumerate(qs, 1))
        todas = soluciones(datos)
        exigir((ORIGEN, PASO) in todas, "solución de referencia")
        if qs == PRIMOS:
            exigir((ORIGEN+3, PASO+106) in todas, "ambigüedad construida")
        forzadas = 0
        for j, (i, q) in enumerate(datos):
            parciales = soluciones(datos[:j] + datos[j+1:])
            exigir(todas <= parciales, "completar restricciones")
            vectores = {direccion(x, d) for x, d in parciales if (x, d) != (ORIGEN, PASO)}
            exigir(len(vectores) <= 1, "rango uno")
            if vectores:
                h, e = vectores.pop()
                exigir(h+i*e != 0, "forma nula")
                forzadas += (h+i*e) % q == 0
            comprobaciones += 1
        if len(todas) > 1:
            ambiguos += 1
            exigir(forzadas >= 4, "pocos divisores primitivos")
        if alterar:
            exigir(soluciones(datos[:-1]) == todas, "se ha omitido la sexta congruencia")
    exigir(0 < ambiguos < 64, "ensayo sin contraste")
    return ambiguos, comprobaciones


def grupos():
    J = 7200
    omitidos = {17, 18, 19, 356, 890, 1000}
    usados = set()
    cuenta = 0
    for k in range(1, J//6+1):
        grupo = {j*k for j in range(1, 7)}
        if not grupo & (usados | omitidos):
            usados.update(grupo)
            cuenta += 1
    exigir(cuenta*288 >= J and len(usados) == 6*cuenta, "selección disjunta")
    primos = (11, 13, 17)
    for q in (173, 179, 181):
        indices = {(29*p*t) % q for p in primos for t in range(1, 11)}
        exigir(len(indices) == 30, "reutilización entre incidentes")
    return cuenta


if __name__ == "__main__":
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    print("CONTROL_OK ambigüedades y omisiones", sextetos(bool(sys.argv[1:])),
          "grupos", grupos())
