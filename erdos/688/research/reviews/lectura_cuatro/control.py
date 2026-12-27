#!/usr/bin/env python3
"""B-265. Revisión por órbitas, intervalos en residuos y costes de una baja."""
from argparse import ArgumentParser
from itertools import accumulate, combinations, product
from math import gcd, isqrt, prod


class Desacuerdo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Desacuerdo(" ".join(map(str, data)))


def simetrico(limite):
    return range(-limite, limite + 1)


def cambios_de_fila():
    # Modelo entero de (6). Solo se amplía la familia en la llegada.
    n, radio, jmax = 4000, 60, 16
    banda = (17, 19, 23, 29, 31)
    amplia = banda + (37, 41)
    centros = {q: n//2 + i*i for i, q in enumerate(amplia)}
    grado = [sum((x-centros[q]) % q == 0 for q in amplia) for x in range(n+1)]
    perdida = sum(max(0, d-1) for d in grado[1:])
    marcadas = extra = estrictas = 0

    def interior(x):
        return min(x-1, n-x) > jmax*radio+1

    for p in banda:
        fila = range((centros[p]-1) % p+1, n+1, p)
        cruzan = {x for x in fila if grado[x] >= 2}
        marcadas += len(cruzan)
        pasos = simetrico(radio//p)

        def otros(x):
            return sum((x-centros[q]) % q == 0 for q in banda if q != p)

        extra += sum(otros(x) == 0 for x in cruzan)
        for j in simetrico(jmax):
            if j == 0:
                continue
            for q in banda:
                if q != p:
                    check(len({j*t % q for t in pasos}) == len(pasos), "máscara", p, q, j)
            ida = sum(otros(x) for x in fila if interior(x) for t in pasos
                      if x+j*p*t in cruzan)
            origenes = [y-j*p*t for y in cruzan for t in pasos]
            vuelta = sum(otros(x) for x in origenes if interior(x))
            extendido = sum(otros(x) for x in origenes)
            check(ida == vuelta <= extendido, "cambio de índice", p, j)
            estrictas += ida < extendido
    check(0 < extra < marcadas <= 2*perdida and estrictas, "ampliación o borde")
    return extra, estrictas


def dual():
    # Tres pasos que por parejas tienen factores comunes. Cotejo de toda
    # la órbita con el núcleo de la ecuación del determinante módulo c.
    tamanos = []
    for a, b, c in ((6*17, 10*19, 15*23), (6*17, 10*19, 14*23)):
        puntos = [(-h*a % c, -h*b % c) for h in range(c)]
        nucleo = {(i, j) for i in range(c) for j in range(c) if (a*j-b*i) % c == 0}
        g = gcd(a, b, c)
        check(len(nucleo) == g*c and len(set(puntos))*g == c, "índice", g)
        check(puntos.count((0, 0)) == g and (set(puntos) == nucleo) == (g == 1),
              "multiplicidad dual", g)
        tamanos.append((len(set(puntos)), len(nucleo)))
    return tamanos


def palabras(n, radio, ps):
    primos = [p for p in range(2, 1001)
              if n**46 < p**125 and p**8 <= n**3
              and all(p % q for q in range(2, isqrt(p)+1))]
    check(len(primos) == 17 and set(ps) <= set(primos), "banda")
    check(radio**8 == n**5 and 2*radio < n//2, "escala y borde de las letras")
    grupos = [ps, tuple(p for p in primos if p not in ps)]
    # Umbrales de ensayo para (3), independientes del H asintótico.
    malas = []
    for h in (7, 15, 16):
        pares = set()
        for grupo in grupos:
            for a, b, c in combinations(grupo, 3):
                if any(abs(a*i+b*j) <= h*c and (a*i+b*j) % c == 0
                       for i in range(1, h+1) for j in simetrico(h)):
                    pares.update(combinations((a, b, c), 2))
        check(bool(pares.intersection(combinations(ps, 2))) == (h >= 16), "relación", h)
        malas.append(len(pares))
    listas = []
    for p in ps:
        indices = set(simetrico(radio//p))
        for q in primos:
            if q != p:
                for j in (-2, -1, 1, 2):
                    r = int(q not in ps)*pow(j*p, -1, q) % q
                    indices.difference_update((r, r-q))
        listas.append(indices)
    return listas, malas


def terna(pasos, limites):
    # Cada suma de los dos primeros índices produce un intervalo de
    # posiciones consecutivas dentro de una sola clase del último paso.
    a, b, c = pasos
    u, v, w = limites
    escala = a*u+b*v+c*w
    cuentas = [0]*(2*escala+1)
    for i, j in product(range(2*u+1), range(2*v+1)):
        lo = a*i+b*j
        hi = lo+(2*w+1)*c
        cuentas[lo] += 1
        if hi < len(cuentas):
            cuentas[hi] -= 1
    for r in range(c):
        cuentas[r::c] = accumulate(cuentas[r::c])
    check(sum(cuentas) == prod(2*t+1 for t in limites) and min(cuentas) >= 0,
          "masa de la terna")
    return cuentas


def centrales(hist, paso, limite, radio):
    # Prefijos de la terna en cada residuo de la fila que se fijó.
    centro = len(hist)//2
    salida = [0]*(2*radio+1)
    for r in range(paso):
        prefijo = list(accumulate(hist[r::paso], initial=0))
        inicio = (r-centro+radio) % paso
        k = (centro-radio+inicio-r)//paso
        for i in range(inicio, len(salida), paso):
            salida[i] = prefijo[min(k+limite+1, len(prefijo)-1)]-prefijo[max(k-limite, 0)]
            k += 1
    return salida


def proyecciones(ps, radio, listas, mutante):
    limites = tuple(radio//p for p in ps)
    bajas = [2*h+1-len(s) for h, s in zip(limites, listas)]
    check(bajas == [9, 17, 5, 11], "bajas", bajas)
    triples = [(i, j, k) for i, j, k in product(*listas[:3])
               if ps[0]*i+ps[1]*j+ps[2]*k == 0]
    check(len(triples) == len({t[0] for t in triples}) == 36, "recorte de tres")
    datos = []
    for m in (1, 2):
        pesos = tuple(p if i < 2 else p*m for i, p in enumerate(ps))
        cota = 0
        referencia = None
        for i, paso in enumerate(pesos):
            restantes = pesos[:i]+pesos[i+1:]
            lados = limites[:i]+limites[i+1:]
            check(gcd(*restantes) == 1, "mcd de la proyección", m, i)
            # Intersecar la caja de radio 1 con el dual mediante la
            # congruencia del determinante, sin recorrer frecuencias h.
            a, b, c = restantes
            p, q, r = ps[:i]+ps[i+1:]
            check(c == m*r, "peso de la proyección", m, i)
            check(not any((x or y) and (a*y-b*x) % c == 0
                          for x in simetrico(c*p//radio)
                          for y in simetrico(c*q//radio)), "dual corto", m, i)
            hist = terna(restantes, lados)
            maximo = max(hist)
            check(maximo*m*p*q*r <= 17*radio**2, "cota de terna", m, i)
            cota += maximo*bajas[i]
            corte = centrales(hist, paso, limites[i], m*radio//2)
            if referencia is None:
                referencia = corte
            check(referencia == corte, "proyecciones incompatibles", m, i)
            for d in (-m*radio//2, 0, m*radio//2):
                k = len(hist)//2+d
                costes = {t: hist[k-paso*t] for t in simetrico(limites[i])}
                total = corte[d+len(corte)//2]
                check(sum(costes.values()) == total, "suma puntual", m, i, d)
                t = max(costes, key=costes.get)
                # Mutación de (11). Sustituir el máximo por el coste medio
                # redondeado hacia arriba, con baja elegida después de d.
                presupuesto = (total+len(costes)-1)//len(costes) if mutante else maximo
                check(costes[t] <= presupuesto, "baja adaptativa", m, i, d, t,
                      "coste", costes[t], "presupuesto", presupuesto)
        datos.append((len(referencia), min(referencia), max(referencia), cota))
    check(datos == [(100001, 6388, 6969, 1634), (200001, 3800, 4360, 1036)],
          "recuento central", datos)
    return datos


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        filas = cambios_de_fila()
        red = dual()
        ps = (883, 919, 947, 997)
        listas, malas = palabras(10**8, 10**5, ps)
        datos = proyecciones(ps, 10**5, listas, args.self_test)
    except Desacuerdo as error:
        print("VIOLATION:", error)
        return 10
    if args.self_test:
        print("Mutación inadvertida")
        return 1
    print("CONTROL_OK filas", filas, "red", red, "malas", malas, "centrales", datos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
