"""Control finito de B3–B9. Las cotas asintóticas se justifican en el informe."""
from cmath import exp, pi
from fractions import Fraction as F
from math import gcd, prod
from sys import argv


def exigir(condicion, motivo):
    if not condicion:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def raiz(z):
    return F(17, 25) if z == 0 else F(31, 25) if z == 1 else F(1)


def truncado(x, primos):
    fila = [F(1)]
    for p in primos:
        mu = sum(raiz(j) for j in range(p)) / p
        y = raiz(x % p) - mu
        fila = [mu * a + y * b for a, b in zip(fila + [0], [0] + fila)]
    exigir(sum(fila) == prod(raiz(x % p) for p in primos), "producto")
    return sum(fila[:3]) ** 2


def verificar(fallo):
    primos = (3, 5, 7)
    periodo = prod(primos)
    n = 49
    tor = range(periodo)
    for p in primos:
        exigir(sum(raiz(j) ** 2 for j in range(p)) == p, "media local")
    g = [float(truncado(x, primos)) for x in tor]
    onda = [exp(2j * pi * j / periodo) for j in tor]
    dft = [sum(g[x] * onda[-j * x % periodo] for x in tor) / periodo for j in tor]
    delta = [sum(onda[t * x % periodo] for x in range(1, n + 1)) / n for t in tor]
    orden = [sum(j % p != 0 for p in primos) for j in tor]
    pruebas = [j for j in tor if orden[j] <= 1]
    cuentas = 0
    for salida in pruebas:
        for orden_obj in (2, 3):
            pieza = [(j, dft[j] * delta[(j - salida) % periodo])
                     for j in tor if orden[j] == orden_obj]
            diagonal = sum(abs(v) ** 2 for _, v in pieza)
            traslados = sum(abs(sum(v * onda[j * t % periodo] for j, v in pieza)) ** 2
                            for t in tor) / periodo
            if fallo and cuentas == 0:
                traslados += 1
            exigir(abs(diagonal - traslados) < 1e-10, "traslados de caracteres")
            cuentas += 1
        directo = sum(g[x] * onda[-salida * x % periodo] for x in range(1, n + 1)) / n
        suma = sum(dft[j] * delta[(j - salida) % periodo] for j in tor)
        exigir(abs(suma - directo) < 1e-10, "transporte al intervalo")
    print("CONTROL_OK", periodo, n, cuentas)


if __name__ == "__main__":
    verificar("--self-test" in argv)
