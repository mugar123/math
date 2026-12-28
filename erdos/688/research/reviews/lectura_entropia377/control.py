#!/usr/bin/env python3
"""Lectura B-377. Contrastes aritméticos de identidades y de sus dominios."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial


class Desacuerdo(Exception):
    pass


def comprobar(condicion, causa):
    if not condicion:
        raise Desacuerdo(causa)


def margenes(mutar):
    a, b = F(291, 500), F(5821, 10000)
    g = F(3, 2) - 2*a
    comprobar(sum(F(1, factorial(i)) for i in range(8)) - (1+a)/a
              == F(1, 24444), "corte")
    comprobar(2*g+4*a-3 == 0 and 2*(g+b-1) < 0, "partes")
    for d in (F(1, 10000), F(1, 10**7)):
        h, escala = g+10*d, (b+g)/2+100*d
        comprobar(h+b-2*escala == -190*d and h < 1-b, "celdas")
        comprobar(h+2*a-2 == -F(1, 2)+10*d, "mayorante")
        comprobar(2*(-40*d)+180*d-4*d > 0 and
                  2*(-F(1, 2)+3*d)+1-4*d > 0, "desviaciones")
        comprobar(20*d*(4/d-1)+40*d > 70, "residuo")
    inicial = F(3, 2)*(1-b)-F(1, 2)
    mejor = 2*(1-b)-F(1, 2)
    comprobar(inicial-F(3, 40) > F(1, 20) and
              mejor == 2*F(1679, 10000), "costes")
    comprobar(2-3*b > 0 and 33*(b-F(1, 2)) > 1, "etiquetas")
    margen = 4*(1-b)-3*F(30 if mutar else 26, 1000)-(1+b)
    comprobar(margen > 0, "cuatro_nodos")
    return margen


def caracteres(mutar):
    # La suma de los caracteres ajenos al subgrupo se hace por pares.
    cuenta = 0
    for p in (3, 7, 11):
        for largo in range(2, 8):
            n = p*largo
            datos = [(x, 1+(x*x+2*x) % 13) for x in range(1, 2*n+2)]
            clases = Counter()
            celdas = Counter()
            for x, valor in datos:
                clases[x % p] += valor
                celdas[x % n] += valor
            ordinaria = sum((largo*celdas[i]-clases[i % p])**2
                             for i in range(n))
            energia = sum(u*v*(n*((x-y) % n == 0) -
                               p*((x-y) % (largo if mutar else p) == 0))
                          for x, u in datos for y, v in datos)
            comprobar(energia*largo == p*ordinaria, "subgrupo")
            cuenta += 1
    return cuenta


def componentes(mutar):
    # Todos los soportes no vacíos en una fila con dos módulos distintos.
    r, l = 5, 3
    cuenta = 0
    for mascara in range(1, 1 << (r+l)):
        aristas = [(x % r, r+x % l, x+1)
                   for x in range(r+l) if mascara >> x & 1]
        grupo = list(range(r+l))
        cargas = [0]*(r+l)
        total = 0
        for a, b, peso in aristas:
            ia, ib = grupo[a], grupo[b]
            grupo = [ia if z == ib else z for z in grupo]
            cargas[a] += peso
            cargas[b] += peso
            total += peso
        partes = set(grupo)
        num = sum(abs(l*grupo[:r].count(c)-r*grupo[r:].count(c))
                  for c in partes)
        error = sum(abs(r*x-total)*l for x in cargas[:r])
        error += sum(abs(l*x-total)*r for x in cargas[r:])
        comprobar(total*num <= error, "componentes")
        if mutar:
            partes = {grupo[x] for x in range(r+l) if cargas[x]}
        comprobar(len(aristas) >= r+l-len(partes), "aislados")
        cuenta += 1
    return cuenta


def proyector(mutar):
    # Unión de dos familias de caracteres por inclusión y exclusión.
    m = 60
    escala = 3+5-(0 if mutar else 1)
    fila = [3*(x % 3 == 0)+5*(x % 5 == 0)-(0 if mutar else 1)
            for x in range(m)]
    comprobar(max(map(abs, fila)) == escala, "entrada")
    producto = [sum(fila[x]*fila[(x-y) % m] for x in range(m))
                for y in range(m)]
    comprobar(producto == [m*x for x in fila] and
              producto[0] == m*escala, "interseccion")
    return producto[0]


def nucleos(mutar):
    # Soportes no constantes de los núcleos centrados de (33).
    cuenta = 0
    for m in (64, 83, 91):
        ciclo = m if mutar else 4*m
        conocidos = set()
        for p in (11, 13, 17, 19, 23):
            h, k, f = 1, m//p, Counter()
            while h <= k:
                for j in range(1-h, h):
                    f[(j*p) % ciclo] += F(h-abs(j), h)
                h *= 2
            comprobar(f.pop(0) == k.bit_length(), "media")
            comprobar(conocidos.isdisjoint(f), "alias")
            comprobar(sum(v*v for v in f.values()) <= 16*k, "norma")
            conocidos.update(f)
            cuenta += len(f)
    return cuenta


def dos_bordes(mutar):
    # Identidad en el anillo de grupo de orden L al multiplicar por 1-z^p.
    cuenta = 0
    for largo in (35, 44, 71):
        for p in (5, 7, 11, 13):
            k, resto = divmod(largo, p)
            for c in range(1, p+1):
                coef = Counter()
                for j in range(k+(1 if mutar else 0)):
                    coef[(c+j*p) % largo] += 1
                    coef[(c+(j+1)*p) % largo] -= 1
                esperado = Counter({c: 1})
                esperado[(c-resto) % largo] -= 1
                comprobar(coef == esperado, "longitud")
                cuenta += 1
    return cuenta


def sumar(c, y, z, cantidad, largo):
    cociente, exponente = divmod(z, largo)
    c[y, exponente] += (-1 if cociente % 2 else 1)*cantidad


def nodos(mutar):
    # Se conserva formal la raíz V de orden 2L con V^L=-1.
    # Se retira el factor común (2i)^(-d) y se invierte el otro ciclo.
    largo = 41
    eta = F(1, 16)
    cuenta = 0
    for d in (1, 3):
        g = 4*largo if d == 1 else 2*largo+17+1
        for p in (7, 11, 17):
            k = largo//p
            a = [(1/(eta+F(j*p, largo))-F(1, 2))**d
                 for j in range(k+1)]
            for x in range(1, largo+1):
                nodal, directo = Counter(), Counter()
                for i in range(d+1):
                    h = d-2*i
                    b = (-1)**i * comb(d, i)
                    for signo in (-1, 1):
                        for j in range(k+1):
                            for paso, valor in ((0, 1), (1, -1)):
                                y = (x+signo*(j+paso)*p) % g
                                if 1 <= y <= largo:
                                    z = h*x
                                    if not (mutar and d == 3):
                                        z += h*signo*paso*p
                                    sumar(nodal, y, z, b*a[j]*valor, largo)
                    sumar(directo, x, h*x, 2*b*a[0], largo)
                    for y in range(1, largo+1):
                        j, resto = divmod(abs(y-x), p)
                        if j and not resto:
                            sigma = 1 if y > x else -1
                            sumar(directo, y, h*x, b*a[j], largo)
                            sumar(directo, y, h*(x+sigma*p),
                                  -b*a[j-1], largo)
                comprobar(nodal == directo, "traslado")
                cuenta += 1
    return cuenta


def soporte(mutar):
    # Verifica (36) incluso si hay dos representantes módulo pK.
    cuenta = 0
    for largo in (9, 10, 11):
        for p in (3, 5, 7):
            k = largo//p
            n = p*k
            for mascara in range(1, 1 << largo):
                u = [x+1 for x in range(largo) if mascara >> x & 1]
                residuos = Counter(x % p for x in u)
                celdas = Counter(x % n for x in u)
                maximo = max(F(residuos[c % p], (largo-c)//p+1)
                             for c in range(1, p+1))
                valor = sum(k*celdas[x % n]-residuos[x % p] for x in u)
                paso = k if mutar else k+1
                comprobar(valor >= len(u)*(k-paso*maximo), "redondeo")
                cuenta += 1
    return cuenta


PRUEBAS = (
    (margenes, "cuatro_nodos"),
    (caracteres, "subgrupo"),
    (componentes, "aislados"),
    (proyector, "interseccion"),
    (nucleos, "alias"),
    (dos_bordes, "longitud"),
    (nodos, "traslado"),
    (soporte, "redondeo"),
)


def principal():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    negativo = parser.parse_args().self_test
    datos = []
    for control, esperado in PRUEBAS:
        resultado = control(False)
        if negativo:
            try:
                control(True)
            except Desacuerdo as error:
                comprobar(error.args == (esperado,), "otro_motivo")
            else:
                raise Desacuerdo("mutacion_no_detectada", esperado)
            datos.append(esperado)
        else:
            datos.append(f"{control.__name__}={resultado}")
    if negativo:
        print("VIOLATION:", *datos)
        return 10
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Desacuerdo as error:
        print("ERROR", *error.args)
        raise SystemExit(1) from error
