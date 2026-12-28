#!/usr/bin/env python3
"""B-340. Controles independientes en grafos, franjas, ternas y cierres."""

import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import accumulate, combinations, product
from math import comb, factorial, isqrt, lcm, prod


class Infraccion(Exception):
    """Fallo de una consecuencia comprobable."""


def exigir(condicion, *datos):
    if not condicion:
        raise Infraccion(" ".join(map(str, datos)))


def logaritmo(x):
    """Intervalo racional por la serie de 2 atanh con cola geométrica."""
    exigir(x >= 1, "argumento del logaritmo", x)
    r = (x - 1) / (x + 1)
    lo = 2 * sum(r**j / j for j in range(1, 65, 2))
    return lo, lo + 2 * r**65 / (65 * (1 - r*r))


def cifras(lo, hi, decimales):
    a, b = (int(x * 10**decimales) for x in (lo, hi))
    exigir(0 < lo <= hi and a == b, "precisión de las cifras", a, b)
    return a


def margenes():
    s0, S0 = logaritmo(F(6, 5))
    s, S = logaritmo(F(590, 583))
    c = F(1, 7)
    exigir((s0-c)/16 > F("0.00246652587"), "ocho primos")
    exigir(s0-c-F(3, 8000000) > 16*F("0.0024665"), "delta fija")
    exigir((9*s0/10-c)/16 > F("0.00132") and S0/5 < F(1, 16), "cintura")
    exigir(S0-F(11, 72) < F("0.02955") < 16*F("0.0024665"), "paridad")
    exigir(F(5, 4)/(1-F(5, 112)) < F(3, 2), "pérdida por delta")
    exponente = F(1, 8) - (1-4*(F(1, 8)+F(1, 100)))/3
    exigir(exponente == -F(17, 600), "extracción", exponente)
    # Milésimas de exponente. La última raíz se calcula sin redondear.
    a, b, paso, bloque, ventana = 583, 590, 10, 320, 910
    repetidos = max(0, ventana-a-bloque) + paso
    por_sitio = paso+b-a+paso
    por_par = paso + max(repetidos+paso, paso, por_sitio)
    por_ventana = max(b+repetidos, F(3*b+por_par, 2))
    exigir(ventana == b+bloque and b+paso < ventana, "cortes")
    exigir(1000-ventana+por_ventana == F(1987, 2), "resto", por_ventana)
    exigir(F(1, 4)+2*S < 1 and (1-S)/2 > F(1, 3), "criterio con xi")
    azar = F(a, b)**2 / 16
    exigir(azar*s**3 > F(1, 10**7), "ternas al azar")
    e = sum(F(1, factorial(j)) for j in range(9))
    exigir(1/e < F(3679, 10000) < F(3682, 10000) < F(a, 1000+a), "banda")
    x, X = logaritmo(F(10, 9))
    y, Y = logaritmo(F(35, 32))
    z, Z = logaritmo(F(16, 15))
    w, W = logaritmo(F(100000, 35999))
    bajo, alto = 1+x/7+y-9*Z/7-W, 1+X/7+Y-9*z/7-w
    exigir(bajo > F("0.000006536"), "transferencia B-336")
    return (cifras((s0-c)/16, (S0-c)/16, 12), cifras(s**3*azar, S**3*azar, 14),
            cifras(bajo, alto, 12))


def vueltas(colores, aristas):
    """Dos mitades independientes y cuenta directa de la traza, con escala entera."""
    n = len(colores)
    ady = [dict() for _ in colores]
    for i, j, marca in aristas:
        exigir(i != j and j not in ady[i], "grafo simple")
        ady[i][j] = ady[j][i] = marca
    grados = [len(v) for v in ady]
    d, escala = min(grados), lcm(*grados)
    exigir(d > 0, "aislado")
    pasos = [escala//k for k in grados]
    # tr((escala D^{-1} A)^j), por propagación desde cada origen.
    w = Counter()
    for i in range(n):
        actual = [int(i == j) for j in range(n)]
        for k in range(1, 9):
            actual = [sum(actual[u]*pasos[u] for u in ady[v]) for v in range(n)]
            w[k] += actual[i]
    exigir(w[8] >= escala**8 and w[6]**3 <= w[2]*w[8]**2, "momentos")
    exceso = w[6]*escala**2
    en_par = defaultdict(list)

    def mitad(camino, marcas, peso):
        v = camino[-1]
        if len(camino) == 5:
            en_par[camino[0], v].append((camino, marcas, peso))
            return
        for u, m in ady[v].items():
            mitad(camino+(u,), marcas+(m,), peso*(pasos[v] if marcas else 1))

    for v in range(n):
        mitad((v,), (), 1)
    etiqueta, marca = [0]*8, [0]*8
    total = fallo = distintos = sitios = 0
    limpios = Counter()
    for (u, v), lista in en_par.items():
        factor = pasos[u]*pasos[v]
        # Los tres grados interiores están en cada mitad. Los dos extremos
        # se pagan una sola vez en el producto de las dos mitades.
        masa = sum(f for _, _, f in lista)**2*factor
        revisada = 0
        for (c, a, f), (z, b, g) in product(lista, repeat=2):
            h = f*g*factor
            revisada += h
            camino = c + z[3:0:-1]
            cs = tuple(colores[i] for i in camino)
            ms = a+b[::-1]
            for j in range(1, 8):
                if cs[j] == cs[0]:
                    etiqueta[j] += h
                if ms[j] == ms[0]:
                    marca[j] += h
            if len(set(cs)) == len(set(ms)) == 8:
                limpios[u, v] += h
            else:
                fallo += h
                if len(set(camino)) == 8:
                    distintos += int(len(set(cs)) < 8 and len(set(ms)) == 8)
                    sitios += int(len(set(cs)) == 8 and len(set(ms)) < 8)
        exigir(revisada == masa, "masa condicionada", u, v)
        total += masa
    exigir(total == w[8] == sum(limpios.values())+fallo, "traza cerrada")
    exigir(fallo <= 4*sum(etiqueta+marca), "unión de las 56 parejas")
    return (d*max(etiqueta) <= exceso, d*max(marca) <= exceso,
            distintos, sitios, F(sum(limpios.values()), total))


def grafos():
    # Una etiqueta y una marca repetidas, cada una en caminos distintos.
    cols = list(range(17))
    cols[12] = cols[2]
    aristas = []
    for k in (1, 4, 7, 11, 14):
        camino = (0, k, k+1, k+2, 10)
        for u, v in zip(camino, camino[1:]):
            aristas.append((u, v, 1 if u == 14 else len(aristas)))
    aristas.append((1, 9, 20))
    for w in range(17):
        estrella = [(cols[i if j == w else j], m) for i, j, m in aristas if w in (i, j)]
        exigir(all(c != cols[w] for c, _ in estrella), "lazo de colores")
        exigir(all(len(set(s)) == len(estrella) for s in zip(*estrella)), "estrella")
    e, m, c, z, limpio = vueltas(cols, aristas)
    exigir(e and m and c and z and limpio > 0, "prueba de las dos repeticiones")
    # Quitar solo una de las dos hipótesis de inyectividad hace fallar su cota.
    cuadrado = [(i, (i+1) % 4, i) for i in range(4)]
    exigir(vueltas([0, 1, 0, 1], cuadrado)[:2] == (False, True), "vecinos")
    sin_marcas = [(u, v, 0) for u, v, _ in cuadrado]
    exigir(vueltas(range(4), sin_marcas)[:2] == (True, False), "marcas")
    # K_{n,n} sin diagonal. Etiqueta i a ambos lados, marca i+j (mod n).
    n, t = 425, 3
    exigir((112*t)**3*2*n < (n-1)**4, "hipótesis (2)")
    exigir((112*t)**3*2*(n-1) >= (n-2)**4, "frontera (2)")
    caminos = [(0, 10*i+1, 10*i+2, 10*i+3, 100) for i in range(t)]
    usados = {v for camino in caminos for v in camino}
    marcas = {(i+j) % n for camino in caminos for i, j in zip(camino, camino[1:])}
    exigir(len(usados) == 2+3*t and len(marcas) == 4*t, "grupo de tres")
    return c, z, str(limpio)


def en_banda(m, q):
    exigir(all(q % i for i in range(2, isqrt(q)+1)) and q > 1, "primo", q)
    exigir(m**583 < q**1000 <= m**590, "franja", q)


def opciones(m, terna, fijas):
    """Enumera el sitio inicial de una terna unitaria desde dos clases conocidas."""
    p, q, r = terna
    exigir(len(fijas) == 2 and fijas.keys() <= set(terna), "dos clases")
    u = next(iter(fijas))
    inicio = (fijas[u]-q*(u == r)-1) % u + 1
    libre = (set(terna)-fijas.keys()).pop()
    return {(x, (x+q*(libre == r)-1) % libre+1)
            for x in range(inicio, m-q+1, u)
            if all((x+q*(v == r)-a) % v == 0 for v, a in fijas.items())}


def sentido(borrar):
    m, p, q, r = 8192, 197, 193, 199
    for v in (p, q, r):
        en_banda(m, v)
    fijas = {p: 170, r: 164}
    ida = opciones(m, (p, q, r), fijas)
    vuelta = opciones(m, (r, q, p), fijas)
    exigir(ida == {(170, 170)} and vuelta == {(1159, 1)}, "dos órdenes")
    exigir(all((x-a) % (2*q) == 0 for x, a in ida | vuelta), "primer comienzo")
    clases = sorted(a for _, a in (ida | vuelta if borrar else ida))
    exigir(len(clases) == 1, "sin dirección, clases posibles de 193", clases)
    return clases[0]


def progresiones():
    m, p, r = 2**18, 1447, 1451
    k, w = 55, 85285
    exigir((k-1)**25 < m**8 <= k**25 and (w-1)**100 < m**91 <= w**100, "techos")
    # Ambos grupos usan exactamente las mismas clases de p y r.
    datos = [(1, (1453,)), (10130, (1481,)), (13024, (1489,)),
             (56434, (1459, 1499, 1553)), (68010, (1471, 1549, 1523)),
             (39070, (1483, 1487, 1493))]
    clases, pasos, caminos, sitios = {}, [], [], set()
    for x, internos in datos:
        xs = tuple(accumulate((x,)+internos))
        qs = (p,)+internos+(r,)
        exigir(1 <= x and xs[-1] <= w and sitios.isdisjoint(xs), "ventana")
        sitios.update(xs)
        for u, v, y in zip(qs, qs[1:], xs):
            for primo in (u, v):
                en_banda(m, primo)
                a = (y-1) % primo+1
                exigir(clases.setdefault(primo, a) == a, "clases globales", primo)
                exigir((y-1)//primo < k, "primer bloque")
        for j in range(0, len(internos), 2):
            terna = qs[j:j+3]
            q = terna[1]
            exigir((xs[j]-clases[q]) % (2*q) == 0, "par inicial", terna)
            pasos.append((xs[j], terna))
        caminos.append((qs, xs))
    exigir(len(clases) == 14 and len(sitios) == 18, "disjunción")
    for x, terna in pasos:
        for libre in terna:
            dadas = {v: clases[v] for v in terna if v != libre}
            exigir(opciones(m, terna, dadas) == {(x, clases[libre])}, "regla", terna)
    recuento = Counter()
    for (a, xs), (b, ys) in combinations(caminos, 2):
        vs = xs+ys[::-1]
        filas = a[1:]+b[-2::-1]
        exigir(len(set(filas)) == len(vs), "primos del ciclo")
        saltos = []
        for j, (u, v, q) in enumerate(zip(vs, vs[1:]+vs[:1], filas)):
            h, resto = divmod(v-u, q)
            exigir(resto == 0 and 0 < abs(h) < k, "salto en bloque")
            exigir(j % 2 == 1 or abs(h) == 1, "paso alterno")
            saltos.append(h*q)
        exigir(sum(saltos) == 0, "cierre")
        recuento[len(filas)] += 1
    exigir(recuento == {4: 3, 6: 9, 8: 3}, "longitudes")
    # Una traslación común válida para (8) y (9) puede cambiar la partición.
    giro = 8*p
    exigir(max(sitios)+giro <= w, "misma ventana")
    bloques = {(xs[0]+giro-1)//(k*p) for _, xs in caminos[3:]}
    exigir(bloques == {0, 1} and giro//1453 == 7, "bloques y paridad")
    trasladadas = {v: (a+giro-1) % v+1 for v, a in clases.items()}
    for qs, xs in caminos:
        for i, x in enumerate(xs):
            exigir(all(x+giro in range(trasladadas[v], m+1, v) for v in qs[i:i+2]),
                   "traslación de clases")
    # Los dos extremos se encuentran. Los cuatro emparejamientos son válidos.
    malo = (643, 647, 653, 659, 661)
    xs = (1295, 1942, 636, 1295)
    for v in malo:
        en_banda(65536, v)
    for u, q, v, h in zip(xs, malo[1:], xs[1:], (1, -2, 1)):
        exigir(u+h*q == v, "salto de la plantilla degenerada")
        exigir(h < 0 or (u-1)//q % 2 == 0, "comienzo del par")
    usos = [(q, x) for j, x in enumerate(xs) for q in malo[j:j+2]]
    exigir(len(set(usos)) == 8 and len(set(xs)) == 3, "colisión extrema")
    return len(pasos), tuple(recuento[k] for k in (4, 6, 8))


def traslaciones():
    # Fuerza bruta sobre todas las traslaciones globales de los grupos de §5.1.
    m, p, r = 32**3, 1031, 1033
    grupos = [((3, 1601, 1759, 1811), (4, 1607, 1777, 1789), (5, 1609, 1867, 1699)),
              ((8, 1613, 1861, 1907), (9, 1619, 1753, 2011), (10, 1627, 2017, 1741))]
    dominios, extremos, interiores, vistos = [], [], set(), set()
    for grupo in grupos:
        visitas, usados, bases = [], {}, {}
        for i, *terna in grupo:
            exigir(interiores.isdisjoint(terna), "interior repetido")
            interiores.update(terna)
            sitios = list(accumulate([1+i*p]+terna))
            exigir(vistos.isdisjoint(sitios), "sitio usado")
            vistos.update(sitios)
            visitas.extend(sitios)
            etiquetas = [p]+terna+[r]
            for j, x in enumerate(sitios):
                for v in etiquetas[j:j+2]:
                    exigir(m**2 < v**3 and v**5 <= m**4, "fuera del cubo")
                    exigir(all(v % k for k in range(2, isqrt(v)+1)), "compuesto")
                    b, a = divmod(x-1, v)
                    exigir(usados.setdefault(v, b//8) == b//8, "bloque de ocho")
                    exigir(bases.setdefault(v, a+1) == a+1, "clase local")
        lo, hi = 1-min(visitas), m-max(visitas)
        extremos.append((lo, hi))
        dominios.append({((bases[p]+h) % p, (bases[r]+h) % r) for h in range(lo, hi+1)})
    exigir(dominios[0].isdisjoint(dominios[1]), "desplazamiento simultáneo")
    bajo = extremos[1][0]-extremos[0][1]
    alto = extremos[1][1]-extremos[0][0]
    exigir((bajo, alto) == (-30685, 20165), "intervalo")
    positivos = [i*p for i in range(r) if (i*p+200) % r == 0]
    exigir(positivos == [103100], "resto")
    return tuple(map(len, dominios))


def emparejamientos():
    for m in range(1, 45):
        # Se condiciona al lado + de la fila examinada.
        prob = sum(comb(m-1, k-1)*F(max(2*k-m, 0), k) for k in range(1, m+1))/2**(m-1)
        espera = sum(comb(m, k)*abs(2*k-m) for k in range(m+1))
        exigir(prob == F(espera, m*2**m) and m*prob**2 <= 1, "simetría", m)
    casos = 0
    for longitud in range(110):
        for d in range(1, 21):
            union = Counter()
            for inicio in (0, 1):
                pares = [(i, i+d) for i in range(longitud-d) if (i//d)%2 == inicio]
                indices = [i for par in pares for i in par]
                exigir(len(set(indices)) == len(indices) >= longitud-2*d, "restos")
                union.update(pares)
            exigir(union == {(i, i+d): 1 for i in range(longitud-d)}, "dos comienzos")
            casos += 1
    return casos


def cierre(inicial, reglas):
    s = inicial
    while True:
        previo = s
        for terna in reglas:
            if (s & terna).bit_count() >= 2:
                s |= terna
        if previo == s:
            return s


def propagacion():
    # Rectas de F_3^3, suprimiendo una de ellas para romper la regularidad.
    n = 27
    puntos = list(product(range(3), repeat=3))
    reglas = [sum(1 << i for i in t) for t in combinations(range(n), 3)
              if t != (0, 1, 2) and all(sum(puntos[i][j] for i in t) % 3 == 0
                                         for j in range(3))]
    bits = [1 << i for i in range(n)]
    grados = []
    for b in bits:
        usados = 0
        for r in reglas:
            if b & r:
                exigir((r ^ b) & usados == 0, "parejas disjuntas")
                usados |= r ^ b
        grados.append(usados.bit_count()//2)
    k = min(grados)
    exigir((k, max(grados)) == (12, 13), "grados de recuperación")

    def componentes(s):
        partes = [b for b in bits if b & s == 0]
        for r in reglas:
            if (r & s).bit_count() == 1:
                con = [c for c in partes if r & c]
                exigir(1 <= len(con) <= 2, "grafo de incógnitas")
                if len(con) == 2:
                    partes = [c for c in partes if not c & r] + [sum(con)]
        return partes

    # Añadir una semilla y cerrar genera todos los conjuntos cerrados.
    estados = {0: componentes(0)}
    pila = [0]
    casos = 0
    while pila:
        s = pila.pop()
        partes = estados[s]
        m = len(partes)
        chicas = sum(2*c.bit_count() <= k for c in partes)
        descenso = 0
        for b in bits:
            nuevo = cierre(s | b, reglas)
            if nuevo not in estados:
                estados[nuevo] = componentes(nuevo)
                pila.append(nuevo)
            siguientes = estados[nuevo]
            exigir(all(c & nuevo == c or any(c & a == c for a in siguientes)
                       for c in partes), "escisión de componente")
            descenso += m-len(siguientes)
        exigir(2*descenso >= chicas*k, "suma de los descensos", m)
        if m*k > 4*n:
            exigir(4*descenso >= m*k, "descenso exigido")
            casos += 1
    # Parejas de hermanos con cuatro anclas, sin disjunción en las hojas.
    hermanos = [(3 << (2*i)) | (1 << j) for i in range(4) for j in range(8, 12)]
    minimo = min(j for j in range(13)
                 if any(cierre(sum(t), hermanos) == 4095
                        for t in combinations([1 << i for i in range(12)], j)))
    exigir(casos > 1 and minimo == 5, "frontera del lema")
    return len(estados), casos, minimo


def visitantes():
    # Fila de 5 en [1,22], con clase 1. Se cuentan todas las clases y lados
    # de los visitantes, agrupando solo las opciones sin visita.
    xs = tuple(range(1, 23, 5))
    l = len(xs)
    otros = (7, 11, 13, 17)
    clases = []
    for p in otros:
        opciones_p = Counter()
        for valor, lado in product(range(p), (0, 1)):
            visita = [i for i, x in enumerate(xs) if x % p == valor]
            exigir(len(visita) <= 1, "doble visita")
            opciones_p[(visita[0], lado) if visita else (-1, 0)] += 1
        clases.append(list(opciones_p.items()))
    masas, exitos = Counter(), Counter()
    pares = 0
    for eleccion in product(*clases):
        peso = prod(v for _, v in eleccion)
        ocupacion = [[] for _ in xs]
        h = 0
        for (i, lado), _ in eleccion:
            if i >= 0:
                ocupacion[i].append(lado)
                h += 1
        masas[h] += peso
        exitos[h] += peso*sum(ocupacion[j] == ocupacion[j+1] == [1] for j in (0, 2))
        pares += peso*(2*((1+len(ocupacion[0]))//2))
    total = sum(masas.values())
    exigir(total == prod(2*p for p in otros) and len(masas) == 5, "espacio muestral")
    for h in masas:
        par = F(h*(h-1), 4*l*l)*F(l-2, l)**(h-2) if h >= 2 else 0
        exigir(exitos[h] == masas[h]*(l//2)*par, "ley condicionada", h)
    media = 1+sum(F(1, p) for p in otros)
    impar = (1+prod(1-F(2, p) for p in otros))/2
    exigir(F(pares, total) == media-impar, "paridad con etiqueta fija")
    return total, sum(exitos.values())


def main():
    negativo = sys.argv[1:] == ["--self-test"]
    exigir(negativo or not sys.argv[1:], "argumentos inesperados")
    q = sentido(negativo)
    if negativo:
        raise RuntimeError("se perdió la ambigüedad de orientación")
    print("CONTROL_OK", margenes(), grafos(), q, progresiones(), traslaciones(),
          emparejamientos(), propagacion(), visitantes())


if __name__ == "__main__":
    try:
        main()
    except Infraccion as error:
        print("VIOLATION:", error)
        raise SystemExit(10)
