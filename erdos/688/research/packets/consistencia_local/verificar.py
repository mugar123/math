"""B-325. Ensayos finitos de las fórmulas del informe. Solo aritmética exacta."""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod
import sys


class Fallo(Exception):
    """Una igualdad o desigualdad sometida al control ha fallado."""


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(*datos)


def primos(n):
    return tuple(p for p in range(2, n + 1)
                 if all(p % d for d in range(2, isqrt(p) + 1)))


def log_intervalo(a, b):
    z = F(a - b, a + b)
    exigir(0 <= z < 1, "logaritmo", a, b)
    lo = 2 * sum(z**i / i for i in range(1, 65, 2))
    return lo, lo + 2 * z**65 / (65 * (1 - z*z))


def parametros():
    # log_2 n = 10^6. Se comprueban también los primos después de reservar la cola.
    nivel = 2600
    m, p = 10**6, 367850
    error = 6 / (p * log_intervalo(2, 1)[0])
    for extremo in (m, m - 15):
        inferior, superior = log_intervalo(extremo, p)
        inferior, superior = inferior - error, superior + error
        exigir(inferior > 1 + F(4, 100000), "masa inferior", inferior)
        exigir(superior < 1 + F(11, 100000), "masa superior", superior)
        exigir(superior**2 / (inferior - 1) <= 26000, "D", extremo)
    exigir(2**15 >= 8 * nivel and p >= 3*p-m > 0, "extremos", m, p)
    h = 26000 + 8*nivel
    entero = 240 * nivel**2 * (150 * h**2)**nivel
    exigir(entero * 2**4000 < 2**(3*p-m), "error relativo", nivel)
    exigir(96 * nivel * 50**nivel < 2**p, "contracción", nivel)
    # En milésimas, exponentes de los errores del contraste por momentos.
    a, b, u, v, s, t = 368, 369, 490, 499, 110, 115
    exponentes = (b+v-1000, 2*v-1000, 3*b-1000-s, s-t, 2*b+2*t-1000,
                  b+t-u, b+1000-3*u, b-u, 2*b-1000)
    exigir(max(exponentes) < 0 and a < b < u < v, "potencias", exponentes)
    return nivel, 3*p-m-entero.bit_length(), exponentes


def rango(n, clases):
    """Eliminación sobre todas las ternas incidentes, con columnas por primo."""
    lista = sorted(clases)
    pivotes = {}
    for x in range(1, n + 1):
        aciertos = [p for p in lista if x % p == clases[p]]
        for a, b, c in combinations(aciertos, 3):
            fila = {a: b-c, b: c-a, c: a-b}
            v = [F(fila.get(p, 0)) for p in lista]
            exigir(sum(v) == 0 and sum(i*p for i, p in zip(v, lista)) == 0,
                   "relación afín", x)
            for i in range(len(v)):
                coef = v[i]
                if not coef:
                    continue
                if i not in pivotes:
                    pivotes[i] = [z / coef for z in v]
                    break
                v = [z - coef*w for z, w in zip(v, pivotes[i])]
    return len(pivotes)


def incrementos():
    n = 30
    suma = [0, 0, 0]
    for restos in product(range(7), range(11), range(3), range(3)):
        clases = dict(zip((7, 11, 13, 17), restos))
        antes = rango(n, clases)
        for a in range(5):
            sitios = [x for x in range(1, n+1) if x % 5 == a and
                      sum(x % p == r for p, r in clases.items()) >= 2]
            inc = rango(n, {**clases, 5: a}) - antes
            exigir(0 <= inc <= 2, "rango", restos, a, inc)
            suma[inc] += 1
            if len(sitios) <= 1:
                exigir(inc == len(sitios), "ampliación aislada", restos, a, sitios)
    varios = {7: 1, 11: 1, 13: 6, 17: 6}
    exigir(rango(n, {**varios, 5: 1})-rango(n, varios) == 2, "dos cruces")
    centro = {p: 1 for p in (5, 7, 11, 13, 17)}
    exigir(rango(n, centro) == 3, "rango del centro")
    return tuple(suma)


def ensayo_mixto(alterar):
    """Celdas completas de anchura tres. Los índices -x representan a los responsables."""
    n = 7
    ps = primos(n)
    masa = sum(F(1, p) for p in ps)
    d = masa**2 / (masa-1)
    theta = d
    h = [F(0), 1/masa, 1/d, (1 - 2/d)/theta]
    exigir(3 <= d/2, "recurrencia racional")
    for j in range(3):
        exigir(j*h[j] + (masa if j < 2 else theta)*h[j+1] == 1, "saldo", j)
    pesos = {p: 1 / (p*masa) for p in ps}
    dominios = {p: range(p) for p in ps}
    dominios.update({-x: ps for x in range(1, n + 1)})
    # Cada entrada es la masa de una observación, sin dividir por su peso.
    tabla, soporte, etiquetas = {}, {}, {}
    for t in range(4):
        for variables in combinations(sorted(dominios), t):
            for valores in product(*(dominios[i] for i in variables)):
                e = tuple(zip(variables, valores))
                b = {p for x, p in e if x < 0}
                etiquetas[e] = b
                clases = {p: a for p, a in e if p > 0}
                correcta = True
                for i, p in e:
                    if i < 0 and clases.setdefault(p, -i % p) != -i % p:
                        correcta = False
                soporte[e] = tuple(z for z in e if z[0] not in b) if correcta else None
                if not correcta:
                    tabla[e] = F(0)
                    continue
                valor = (theta/masa)**rango(n, clases) / prod(clases)
                for i, _ in e:
                    if i < 0:
                        valor *= h[sum(-i % p == a for p, a in clases.items())]
                tabla[e] = valor
    # El orden de cada lista de caras es creciente por tamaño.
    caras = {i: {} for i in dominios}
    for e in tabla:
        for i, _ in e:
            base = tuple(z for z in e if z[0] != i)
            caras[i].setdefault(base, []).append(e)
    for i, filas in caras.items():
        exigir(all(len(fila) == len(dominios[i]) for fila in filas.values()), "cara", i)

    def recortar(m):
        return {e: m[f] if f is not None else F(0) for e, f in soporte.items()}

    def discrepancia(m, i, e):
        return m[e] - sum(m[z] for z in caras[i][e])

    def comprobar_caras(m, indices):
        for i in indices:
            for e in caras[i]:
                fallo = discrepancia(m, i, e)
                exigir(fallo == 0, "marginal", i, e, fallo)

    exigir(tabla == recortar(tabla), "soporte inicial")
    exigir(tabla[((-3, 2), (-1, 2))] > 0 and tabla[((-2, 2), (-1, 2))] == 0,
           "etiqueta repetida")
    for p in ps:
        for e, hijos in caras[p].items():
            if p in etiquetas[e] or soporte[e] != e:
                continue
            ajuste = discrepancia(tabla, p, e)/p
            for z in hijos:
                tabla[z] += ajuste
    tabla = recortar(tabla)
    comprobar_caras(tabla, ps)
    historial = []
    for _ in range(2):
        vistos = list(ps)
        for x in range(1, n + 1):
            filas = caras[-x]
            defecto = {e: discrepancia(tabla, -x, e) for e in filas}
            v = {}
            for e, dato in defecto.items():
                div = 1 - sum(pesos[p] for p, a in e if p > 0)
                exigir(div > 0, "diagonal", e)
                otros = sum(pesos[p]*v[tuple(z for z in e if z[0] != p)]
                             for p, a in e if p > 0 and x % p == a)
                v[e] = (dato - otros)/div
            for e, hijos in filas.items():
                for p, hijo in zip(ps, hijos):
                    exigir((-x, p) in hijo, "orden de hijos", -x, p)
                    if dict(e).get(p, x % p) != x % p:
                        continue
                    f = tuple(z for z in e if z[0] != p)
                    tabla[hijo] += pesos[p] * (defecto[f] if alterar else v[f])
            vistos.append(-x)
            comprobar_caras(tabla, vistos)
        otra = recortar(tabla)
        comprobar_caras(otra, ps)
        exigir(otra == recortar(otra), "idempotencia")
        rotas = sum(discrepancia(otra, -x, e) != 0
                    for x in range(1, n+1) for e in caras[-x])
        historial.append((sum(tabla[e] != otra[e] for e in tabla), rotas))
        tabla = otra
    exigir(all(c > 0 and r > 0 for c, r in historial), "falta de contraste", historial)
    return len(tabla), sum(map(len, caras.values())), tuple(historial)


def subconjuntos(lista, maximo):
    for j in range(maximo + 1):
        yield from map(frozenset, combinations(lista, j))


def interpolacion():
    """Matriz de la corrección por sitio para un responsable ya fijado."""
    ps = primos(19)
    p = ps[-1]
    masa = sum(F(1, q) for q in ps)
    w = {q: 1/(masa*q) for q in ps}
    universo = frozenset(ps) - {p}
    orden = 2
    indices = list(subconjuntos(sorted(universo), orden))
    medidas = {}
    for s in indices:
        nodos = range(3, 3 + orden-len(s)+1)
        coef = {r: prod((F(-j, r-j) for j in nodos if j != r), start=F(1))
                for r in nodos}
        for i in range(orden-len(s)+1):
            exigir(sum(c*r**i for r, c in coef.items()) == int(i == 0), "Lagrange", s, i)
        medida = {}
        for r in nodos:
            pesos = {frozenset(h): prod(w[q] for q in h)
                     for h in combinations(sorted(universo-s), r)}
            total = sum(pesos.values())
            for t in subconjuntos(sorted(s), len(s)):
                signo = (-1)**(len(s)-len(t))
                for h, z in pesos.items():
                    medida[h | t] = medida.get(h | t, 0) + signo*coef[r]*z/total
        medidas[s] = medida
    matriz = {(u, s): sum(z for h, z in ley.items() if h >= u)
              for s, ley in medidas.items() for u in indices}
    for (u, s), valor in matriz.items():
        if not s < u:
            exigir(valor == int(u == s), "triangularidad", u, s, valor)
    no_nulos = sum(bool(v) for (u, s), v in matriz.items() if s < u)
    exigir(no_nulos > 0, "el residuo de la interpolación desapareció")
    datos = {s: F((-1)**len(s), prod(s)) for s in indices}
    ajuste = {}
    for u in indices:
        ajuste[u] = datos[u]-sum(matriz[u, s]*z for s, z in ajuste.items())
    ley = {}
    for s, c in ajuste.items():
        for h, v in medidas[s].items():
            ley[h] = ley.get(h, 0)+c*v
    for s in indices:
        exigir(sum(z for h, z in ley.items() if s <= h) == datos[s], "inversión", s)
    return len(indices), len(ley), no_nulos


def energia():
    """Dos cálculos de la energía. Se desglosan diagonal, etiquetas repetidas y resto."""
    n = 517
    bajos = (5, 7)
    altos = (11, 13, 17, 19)
    a = {5: 1, 7: 2, 11: 1, 13: 1, 17: 3, 19: 3}
    sitios = range(1, n+1)
    d = {x: sum(x % p == a[p] for p in bajos) for x in sitios}
    q = {x: [p for p in altos if x % p == a[p]] for x in sitios}
    parejas = {x: [(p, r) for p in q[x] for r in q[x] if p != r] for x in sitios}
    f = {x: len(parejas[x]) for x in sitios}
    total = sum(f.values())
    s = sum(F(1, p) for p in bajos)
    var = F(0)
    coste = sum(d[x]*f[x] for x in sitios)
    for p in bajos:
        filas = [0]*p
        for x in sitios:
            filas[x % p] += f[x]
        var += sum(F((p*z-total)**2, p) for z in filas)
    exigir((coste-s*total)**2 <= s*var, "Cauchy de filas")
    partes = [0, 0, 0]
    activos = [x for x in sitios if f[x]]
    for x, y in product(activos, repeat=2):
        nucleo = sum(p*((x-y) % p == 0)-1 for p in bajos)
        for e, g in product(parejas[x], parejas[y]):
            caso = 0 if x == y else 1 if set(e) & set(g) else 2
            partes[caso] += nucleo
    exigir(all(partes) and var == sum(partes), "núcleo", partes, var)
    cruces = sum(d[x]*len(q[x]) for x in sitios)
    gasto = sum(max(0, d[x]+len(q[x])-1) for x in sitios)
    exigir(cruces**2 <= gasto*(coste+cruces), "Cauchy de incidencias")
    return cruces, gasto, coste, tuple(partes)


def main():
    alterar = sys.argv[1:] == ["--self-test"]
    exigir(alterar or len(sys.argv) == 1, "opciones", sys.argv[1:])
    mixto = ensayo_mixto(alterar)
    if alterar:
        raise RuntimeError("No se detectó la supresión de la inversa")
    print("CONTROL_OK", mixto, incrementos(), interpolacion(), energia(), parametros())


if __name__ == "__main__":
    try:
        main()
    except Fallo as error:
        print("VIOLATION:", *error.args)
        raise SystemExit(10) from error
