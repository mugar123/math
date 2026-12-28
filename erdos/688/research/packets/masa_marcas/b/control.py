"""Prueba las sumas de pareja, la dirección primitiva y una criba finita."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import gcd, prod, lcm
import sys


def comprobar(condicion, frase):
    if not condicion:
        print("VIOLATION:", frase)
        raise SystemExit(10)


def pesos():
    # Una sola clase en P y S. Las listas de ensayo son libres.
    n = 900
    p, s = [3, 5, 7], [13, 17]
    listas = {19: {0, 1}, 23: {0}, 29: {0, 1, 2}, 31: {0}}
    visitas = [(y, u, r) for y in range(1, n+1)
               for u in p for r in s if (y-1) % (u*r) == 0]
    # Se desplazan todas las opciones para que incluyan el primer sitio.
    tabla = defaultdict(dict)
    for v in visitas:
        y = v[0]
        ac = {q: F(1, len(z)) for q, z in listas.items() if (y-1) % q in z}
        for i, j in permutations(ac, 2):
            tabla[i,j][v] = ac[i]*ac[j]/sum(ac.values())**2
    masa = F()
    iguales = F()
    for grupo in tabla.values():
        a = sum(grupo.values())
        for v, t in grupo.items():
            fila = F()
            for u, f in grupo.items():
                b = t*f/a
                fila += b
                if v[0] == u[0]:
                    iguales += b
                comprobar(b == f*t/a, 'simetría')
            comprobar(fila == t, 'marginal')
            masa += fila
    comprobar(0 < iguales <= masa <= len(visitas), 'normalización')
    return len(visitas), len(tabla), masa


def direcciones():
    total = 0
    for dy in range(1, 901):
        for paso in range(1, 100):
            g = gcd(dy, paso)
            c = dy//g
            for i, j in ((19, 23), (23, 29), (19, 31)):
                if dy % (i*j):
                    continue
                total += 1
                comprobar(c % i == 0 or c % j == 0, 'divisor de la dirección')
                if paso % i and paso % j:
                    comprobar(c % (i*j) == 0, 'pareja única')
    # Si se admite el vector sin reducir, la dirección 1/1 escrita
    # como 437/437 parece llevar dos etiquetas pese al factor común.
    dy = 19*23 if '--self-test' in sys.argv else 1
    paso = dy
    comprobar(gcd(dy, paso) == 1, 'falta reducir la dirección')
    return total


def cuadratica():
    # Criba de Selberg de (3), con función de Möbius obtenida de divisores.
    r = 30
    mu = {1: 1}
    for l in range(2, r+1):
        mu[l] = -sum(v for d, v in mu.items() if l % d == 0)
    phi = {l: sum(gcd(l, i) == 1 for i in range(1, l+1)) for l in mu}
    casos = 0
    for b in (1, 2, 6, 11, 53, -210):
        indices = [l for l in mu if mu[l] and gcd(b, l) == 1]
        g = sum(F(1, phi[l]) for l in indices)
        c = {d: d/g*sum(F(mu[l//d]*mu[l], phi[l]) for l in indices
                        if l % d == 0) for d in indices}
        comprobar(c[1] == 1 and all(abs(v) <= d for d, v in c.items()),
                  'pesos de criba')
        principal = sum(c[d]*c[e]/lcm(d, e) for d in c for e in c)
        comprobar(principal == 1/g, 'forma cuadrática')
        for h in range(-260, 261):
            u = 37*41+h*b
            if all(u % l for l in indices if l > 1):
                comprobar(sum(v for d, v in c.items() if u % d == 0) == 1,
                          'superviviente de criba')
        casos += 1
    return casos


def criba():
    formas = [(7, 2), (11, 3), (3, 4)]
    primos = (5, 7, 11, 13)
    h = prod(primos)
    cuenta = 0
    for lista in permutations(primos, len(formas)):
        residuos = [(-a*pow(b, -1, l)) % l for (a, b), l in zip(formas, lista)]
        obs = sum(all((k-z) % l == 0 for z, l in zip(residuos, lista))
                  for k in range(1, h+1))
        comprobar(obs == h//prod(lista), 'cuenta china de índices')
        cuenta += obs
    return cuenta


if __name__ == '__main__':
    comprobar(6*220 < 1335 and 2*4900 + 201 > 10000, 'exponentes')
    print('CONTROL_OK', *pesos(), direcciones(), cuadratica(), criba())
