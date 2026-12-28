#!/usr/bin/env python3
"""Lectura B-358. Cálculos independientes en enteros y racionales."""
import ast
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import gcd, prod
from pathlib import Path


M = 10**6
ORIGEN = Path(__file__).resolve().parents[2] / "packets" / "bases_comprimidas"
HUELLAS = {
    "informe.md": "b5af26344dd56b149e7d3adcdcc4c642882dddf7739f2022541b067483e2cbe6",
    "verificar.py": "b59c6d6721f37c254aec0f85454993ebd49a6f54d8ec956ebfe24b196a690bb4",
}


class Fallo(Exception):
    """Una condición concreta del control no se cumple."""


def verificar(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def muestras():
    for nombre, huella in HUELLAS.items():
        verificar(sha256((ORIGEN / nombre).read_bytes()).hexdigest() == huella, nombre)
    # Solo se extraen datos literales. No se carga código del autor.
    arbol = ast.parse((ORIGEN / "verificar.py").read_text(encoding="utf-8"))
    pedidos = {"SEMILLAS", "NUEVAS", "ANTERIORES", "SINGULAR", "ALTAS", "CON_ORDEN"}
    datos = {n.targets[0].id: ast.literal_eval(n.value) for n in arbol.body
             if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
             and n.targets[0].id in pedidos}
    verificar(datos.keys() == pedidos, "literales")
    return datos


@cache
def primos():
    candidatos = set(range(2, 4001))
    for j in range(2, 64):
        candidatos.difference_update(range(2*j, 4001, j))
    lista = sorted(p for p in candidatos if M**7 < p**12 and p**72 <= M**43)
    verificar((len(lista), lista[0], lista[-1]) == (85, 3163, 3823), "franja")
    return lista


@cache
def fila(p, c):
    return frozenset(range(c, M+1, p))


def cruce(a, b):
    x, = fila(*a) & fila(*b)
    return x


def patron(h, tipo):
    a, b, c = 2, h-2, h-1
    e = [(0, a), (0, b)] + [(1, r) for r in range(a, c+1)]
    e += [(j, j+1) for j in range(a, b)]
    e += [(a, c), (0 if tipo == 1 else b, c)]
    return sorted(e)


def datos_aristas(filas, pares):
    return {e: cruce(filas[e[0]], filas[e[1]]) for e in pares}


def matriz(tabla, origen, paso):
    """Fija en cero la primera semilla. Cada fila es una ecuación."""
    n = 2*(len(paso)-1)
    resultado = []
    for (i, j), x in tabla.items():
        r = [0]*n
        for v, signo in ((i, 1), (j, -1)):
            t, resto = divmod(x-origen[v], paso[v])
            verificar(resto == 0, "índice")
            if v:
                r[2*v-2:2*v] = [signo, signo*t]
        resultado.append(r)
    verificar(len(resultado) == n, "tamaño")
    return resultado


def resolver(mat):
    """Resuelve A^t y = e_0,e_1. Sus dos soluciones detectan los soportes."""
    n = len(mat)
    z = [list(map(F, col)) + [F(i == 0), F(i == 1)]
         for i, col in enumerate(zip(*mat))]
    det = F(1)
    r = 0
    for j in range(n):
        k = next((k for k in range(r, n) if z[k][j]), None)
        if k is None:
            continue
        if k != r:
            z[r], z[k] = z[k], z[r]
            det = -det
        d = z[r][j]
        det *= d
        z[r] = [v/d for v in z[r]]
        for k in range(n):
            if k != r and z[k][j]:
                z[k] = [v-z[k][j]*u for u, v in zip(z[r], z[k])]
        r += 1
    if r < n:
        return r, 0, set()
    verificar(det.denominator == 1, "entero")
    return r, abs(int(det)), {i for i in range(n) if any(z[i][-2:])}


def compresion(filas, tabla, q, alterar=""):
    h = len(filas)
    ps, cs = zip(*filas)
    xs = list(tabla.values())
    d = gcd(*(x-xs[0] for x in xs))
    por_fila = [[x for e, x in tabla.items() if i in e] for i in range(h)]
    mins = list(map(min, por_fila))
    ds = [gcd(*((x-mins[i])//ps[i] for x in lista)) for i, lista in enumerate(por_fila)]
    largos = [(max(lista)-mins[i])//ps[i] for i, lista in enumerate(por_fila)]
    verificar(d == gcd(*ds) and d % q == 0, "divisor")
    _, det, soporte = resolver(matriz(tabla, cs, ps))
    _, reducido, otro = resolver(matriz(tabla, mins, [p*r for p, r in zip(ps, ds)]))
    verificar(det > 0 and soporte == otro, "cambio de coordenadas")
    es = [r//d for r in ds]
    g, resto = divmod(det, ps[0])
    u, r = divmod(reducido, ps[0]*es[0])
    verificar(r == resto == 0, "integralidad")
    potencia = d**(h-1-(alterar == "potencia"))
    verificar(g == potencia*prod(es)*u, "potencia")
    verificar(g == d**(h-1)*(1 if alterar == "local" else prod(es))*u, "local")
    verificar(4**(h-1)*prod(l//t for l, t in zip(largos, ds))*d >=
              u*max(l*p for l, p in zip(largos, ps)), "diámetros")
    return d, g//potencia, u, ds, largos, {e for i, e in enumerate(tabla) if i in soporte}


def prolongaciones(tabla, soporte, h, q, simple=False):
    for r, v, u in permutations(range(2, h), 3):
        a, b = (0, r), (1, r)
        c, e = sorted((r, v)), sorted((v, u))
        if a not in tabla or b not in tabla or not {a, b} & soporte:
            continue
        if tuple(c) not in soporte or tuple(e) not in soporte:
            continue
        x, y = tabla[a], tabla[b]
        w, t = tabla[tuple(c)], tabla[tuple(e)]
        if x != y and gcd(w-x, t-w) == q and (simple or gcd(w-y, t-w) == q):
            yield r, v, u


def ensayos(datos, nombre, alterar=""):
    altas = nombre == "CON_ORDEN"
    inicio = datos["ALTAS" if altas else "SEMILLAS"]
    asignacion = dict(inicio)
    usados = set()
    resumen = []
    for q, z, tipo, mas, *opcion in datos[nombre]:
        filas = inicio + mas
        h = len(filas)
        tabla = datos_aristas(filas, patron(h, tipo))
        d, g, u, ds, largos, sop = compresion(filas, tabla, q, alterar)
        verificar(d == q and sop == tabla.keys(), "esenciales")
        resumen.append((g, u))
        if altas:
            filas += tuple(opcion)
            verificar(max(p for p, c in filas[2:]) < min(p for p, c in inicio),
                      "orden")
            ampliada = tabla | datos_aristas(filas, [(0, h), (1, h)])
            _, _, _, ds, largos, esenciales = compresion(filas, ampliada, q)
            verificar(all(ds[i] == q and largos[i]*300*filas[i][0] >= M
                          for i in (0, 1)), "ampliación")
            verificar(esenciales == (ampliada if alterar == "añadida" else tabla).keys(),
                      "añadida")
            camino = (3, 2, 4) if (h, tipo) == (5, 1) else (2, 3, 4)
            verificar(camino in prolongaciones(ampliada, esenciales, h+1, q), "camino")
            resumen[-1] = filas[camino[0]][0]
            tabla = ampliada
        for p, c in filas[2:]:
            verificar(p not in asignacion and 1 <= c <= p, "etiqueta")
            asignacion[p] = c
        for x in tabla.values():
            verificar(x not in usados and (x-z) % q == 0, "sitio")
            usados.add(x)
    esperado = {
        "ANTERIORES": [(142, 71), (12, 4), (104, 4)],
        "NUEVAS": [(60, 30), (2325, 25), (17435, 17435),
                   (51858, 67), (46430496, 23215248)],
        "CON_ORDEN": [3631, 3659, 3571, 3581, 3539],
    }
    verificar(resumen == esperado[nombre], "registros")
    return asignacion, usados


def completar(datos):
    elecciones, sitios = ensayos(datos, "NUEVAS")
    elecciones.update(datos["SINGULAR"])
    libres = [p for p in primos() if p not in elecciones]
    for x in sorted(sitios):
        p = next(p for p in libres if sum(y % p == x % p for y in sitios) == 1)
        elecciones[p] = 1+(x-1) % p
        libres.remove(p)
    for j, p in enumerate(libres):
        elecciones[p] = 1+(j*j+17*j+19) % p
    verificar(sorted(elecciones) == primos() and len(sitios) == 52, "asignación")
    grados = defaultdict(list)
    for p, c in elecciones.items():
        for x in fila(p, c):
            grados[x].append(p)
    verificar(min(len(grados[x]) for x in sitios) >= 3, "testigos")
    contactos = {}
    for x, us in grados.items():
        for i, j in permutations(us, 2):
            verificar((i, j) not in contactos, "unicidad")
            contactos[i, j] = x
    # (27) multiplicada por M, por parejas de etiquetas y por sitios.
    derecha = izquierda = 0
    for r, c in elecciones.items():
        ds = [len(grados[x])-1 for x in fila(r, c)]
        derecha += r*(sum(ds)**2-sum(d*d for d in ds))
        ys = [contactos[r, i] for i in elecciones if (r, i) in contactos]
        izquierda += r*sum(x != y for x, y in permutations(ys, 2))
    verificar(derecha == izquierda > 0, "agregada")
    return elecciones, contactos, derecha


def dos_filas(tabla, tipo, alterar):
    """Calcula el volumen por sustitución en dos pares de datos de la semilla."""
    def residuos(a, b):
        def valor(r, sitio):
            x, y = tabla[0, r], tabla[1, r]
            return F((sitio-x)*(a+b*y), y-x)
        z = tabla[2, 3]
        primero = valor(2, z)-valor(3, z)
        t = tabla[2, 4]
        if tipo == 1:
            return primero, valor(2, t)-valor(4, t)
        w, v = tabla[1, 4], tabla[3, 4]
        f = valor(2, t)-a-b*w
        g = valor(3, v)-a-b*w
        return primero, (v-w)*f + (1 if alterar == "signo" else -1)*(t-w)*g
    a, b = residuos(1, 0)
    c, d = residuos(0, 1)
    return abs((a*d-b*c)*prod(tabla[1, i]-tabla[0, i] for i in range(2, 6-tipo)))


def optimos(casos, alterar=""):
    recursos = [e | s if alterar != "sitios" else e for e, s, w in casos]
    vecinos = [sum(1 << j for j, y in enumerate(recursos) if x & y) for x in recursos]

    @cache
    def valorar(resto):
        if not resto:
            return 0, 0
        v = max((i for i in range(len(casos)) if resto >> i & 1),
                key=lambda i: (vecinos[i] & resto).bit_count())
        a, b = valorar(resto & ~vecinos[v])
        c, d = valorar(resto ^ (1 << v))
        return max(a+1, c), max(b+casos[v][-1], d)
    return valorar((1 << len(casos))-1)


def cinco(datos, alterar=""):
    elecciones, contactos, total = completar(datos)
    i, j = sorted(elecciones)[:2]
    verificar((i, j) not in contactos, "semillas")
    sup = [(r, s) for r, s in combinations(range(5), 2) if (r, s) != (0, 1)]
    grupos = defaultdict(list)
    # Probar K5 menos 01 y cada una de las otras nueve aristas.
    for terna in combinations(sorted(elecciones)[2:], 3):
        ps = (i, j) + terna
        presentes = {(a, b) for a, b in sup if (ps[a], ps[b]) in contactos}
        if len(presentes) < 8:
            continue
        faltas = set(sup) - presentes if len(presentes) == 8 else sup
        for falta in faltas:
            a, b = falta
            if a >= 2:
                tipo = 0
                orden = [0, 1, 9-a-b, a, b]
            else:
                tipo = a+1
                orden = [a, 1-a] + sorted({2, 3, 4}-{b}) + [b]
            etiquetas = [ps[v] for v in orden]
            filas = [(p, elecciones[p]) for p in etiquetas]
            forma = 1 if tipo == 0 else 2
            tabla = {e: contactos[etiquetas[e[0]], etiquetas[e[1]]] for e in patron(5, forma)}
            rango, vol, sop = resolver(matriz(tabla, [0]*5, [1]*5))
            verificar(vol == dos_filas(tabla, forma, alterar), "signo")
            sitios = set(tabla.values())
            d = gcd(*(x-min(sitios) for x in sitios))
            if vol:
                d2, _, _, _, _, soporte = compresion(filas, tabla, 1)
                verificar(d == d2 and {e for s, e in enumerate(tabla) if s in sop} == soporte,
                          "soporte")
            if set(terna) == set(dict(datos["SINGULAR"])) and tipo == 1 and d == 3:
                rango_usado = len(tabla) if alterar == "grafo" else rango
                verificar(rango_usado == 7 and len(sitios) == 8, "grafo")
            for q in (1, 2, 3):
                if d % q:
                    continue
                z = 1+(min(sitios)-1) % q
                caso = None
                if vol:
                    peso = max((etiquetas[r] for r, v, u in
                                prolongaciones(tabla, soporte, 5, q, alterar == "doble")),
                               default=0)
                    verificar(not peso or d == q, "exactitud")
                    # Etiquetas y sitios se distinguen aun si sus enteros coinciden.
                    caso = set(terna), {-x for x in sitios}, peso
                grupos[q, z, tipo].append(caso)
    blanco = (0, 0, 0, 0, 0)
    esperado = [
        ((34, 2, 4, 21, 14822), (18, 18, 6, 13, 14642), (10, 3, 2, 7, 3677), (6, 18361)),
        (blanco, blanco, blanco, (0, 0)),
        (blanco, (0, 2, 0, 0, 0), blanco, (0, 0)),
        ((1, 0, 1, 0, 0), (0, 1, 0, 0, 0), blanco, (1, 0)),
        (blanco, (1, 1, 1, 1, 3593), blanco, (1, 3593)),
        ((6, 0, 1, 5, 3701), (4, 2, 1, 4, 3643), (3, 0, 1, 3, 3643), (1, 3701)),
    ]
    cuadro, visitas = [], []
    for q in (1, 2, 3):
        for z in range(1, q+1):
            comunes = [r for r in elecciones if (r, i) in contactos and (r, j) in contactos
                       and (contactos[r, i]-z) % q == (contactos[r, j]-z) % q == 0]
            visitas.append(len(comunes))
            registro, todos = [], []
            for t in range(3):
                g = grupos[q, z, t]
                buenas = list(filter(None, g))
                n, w = optimos(buenas, alterar)
                registro.append((len(buenas), g.count(None), n, sum(p > 0 for _, _, p in buenas), w))
                todos.extend(buenas)
            cuadro.append((*registro, optimos(todos, alterar)))
    verificar(visitas == [18, 6, 4, 4, 5, 6], "visitas")
    verificar(cuadro == esperado, alterar or "cuadro")
    verificar(total == 38726800, "masa")
    return total, tuple(r[-1][1] for r in cuadro)


def filtros(datos, alterar=""):
    """Ensayo (19) con las filas enteras. Distingue los saltos nulos."""
    casos = coincidencias = buenos = ceros = 0
    for q, z, tipo, aux in datos["NUEVAS"]:
        sem = datos["SEMILLAS"]
        p = sem[0][0]
        a, b = [cruce(s, aux[0]) for s in sem]
        h = abs(a-b)//(q*aux[0][0])
        partes = [[x for x in fila(*f) if (x-z) % q == 0] for f in (*sem, aux[-3])]
        for r in sorted(set(primos())-set(dict(sem+aux[:-2]))):
            casos += 1
            segundo, tercero = [{y % r for y in parte} for parte in partes[1:]]
            for x in partes[0]:
                if x % r not in segundo or x % r not in tercero:
                    continue
                coincidencias += 1
                salto = (x-a)//(q*p)
                buenos += gcd(salto, h) == 1
                ceros += salto == 0
                if salto or alterar == "nulo":
                    verificar(gcd(x-a, b-a) == q*gcd(salto, h), "nulo")
    verificar((casos, coincidencias, buenos) == (404, 76, 42), "filtro")
    verificar(ceros == 4, "ceros")
    return ceros


def capas(datos, alterar=""):
    """Para cada arista se comprueba si alguna coordenada del par la necesita."""
    comunes = datos["ALTAS"] + ((3761, 3505), (3803, 829), (3413, 1700), (3323, 2897),
                                (3257, 2320), (3779, 1078))
    camino = ((3541, 2593), (3709, 590), (3359, 688))
    finales = ((3491, 3085), (3407, 3206), (3347, 2068), (3389, 2636))
    sitios, pares, valores = set(), set(), []
    for l, ultima in enumerate(finales):
        filas = comunes + camino[:l] + (ultima,)
        fin = len(filas)-1
        e = [(r, s) for r in range(6) for s in (2*(r//2)+2, 2*(r//2)+3)]
        e += [(6, 7), (4, fin), (5, fin)]
        e += [(7, v) for v in range(8, fin)]
        e += [(6 if v == 8 else v-1, v) for v in range(8, fin+1)]
        tabla = datos_aristas(filas, e)
        d, _, u, _, _, soporte = compresion(filas, tabla, 2)
        verificar(d == 2 and soporte == tabla.keys() and len(set(tabla.values())) == len(e),
                  "capas")
        valores.append(u)
        sitios.update(tabla.values())
        posibles = set(prolongaciones(tabla, soporte, len(filas), 2))
        for r, v in product((2, 3), (4, 5)):
            w = tabla[r, v]
            a, b = [abs(w-tabla[i, r])//(2*filas[r][0]) for i in (0, 1)]
            verificar(sum(F(1, p) for p in range(51, max(a, b)+1)
                          if a*b % p == 0 and all(p % j for j in range(2, p))) <= F(1, 20),
                      "cola")
            for u in (6, 7, fin):
                t = tabla[v, u]
                verificar((w % 4, t % 4) == (1, 3) and (r, v, u) in posibles, "caminos")
                if r == 2:
                    pares.add(frozenset((filas[v][0], filas[u][0])))
    verificar(valores == [725760, 36368640, 11934720, 931815360] and len(sitios) == 31,
              "valores locales")
    # El grafo de prolongación es K_{2,6}. Cálculo por sus dos partes.
    izq = {comunes[4][0], comunes[5][0]}
    der = set().union(*pares)-izq
    verificar(pares == {frozenset((i, j)) for i in izq for j in der}, "bipartito")
    t = F(1, 4)
    prob = (1-(1-t)**len(izq))*(1-(1-t)**len(der))
    verificar(prob == F(23569, 65536) and prob <= min(1, 4*t, len(pares)*t**(
              3 if alterar == "muestreo" else 2)), "muestreo")
    return prob


def prefijos(alterar=""):
    # Puntos y rectas de orden tres. Cada fila debe conservar sus cuatro marcas.
    puntos = [(1, j, k) for j, k in product(range(3), repeat=2)]
    puntos += [(0, 1, k) for k in range(3)] + [(0, 0, 1)]
    rectas = [{i for i, v in enumerate(puntos) if sum(a*b for a, b in zip(v, u)) % 3 == 0}
              for u in puntos]
    verificar(all(len(l) == 4 for l in rectas), "plano")
    total = set(range(13))
    viables = [s for n in range(14) for s in map(set, combinations(total, n))
               if all(len(l & s) not in (1, 2) for l in rectas)]
    activos = [{i for s in viables if max(s, default=-1) <= j for i in s} for j in range(13)]
    jotas = {i for i, s in enumerate(activos) if i in s}
    verificar(not any(s and s.isdisjoint(jotas) for s in viables), "fallidas")
    fuera = 0
    for i, j in combinations(sorted(jotas), 2):
        menores = (activos[i] & activos[j]) - {i, j}
        if alterar == "destinos":
            menores.intersection_update(jotas)
        fuera += sum(r not in jotas and not any({r, i, j} <= l for l in rectas)
                     for r in menores)
    verificar((len(viables), len(jotas), fuera) == (28, 3, 20), "destinos")
    return len(viables), len(jotas), fuera


def gram(alterar=""):
    # Pesos deliberadamente desiguales. Se calculan los 16 momentos con enteros.
    puntos = list(product(range(3), repeat=4))
    k = [1+sum(x) % 2 for x in puntos]
    total = sum(k)
    indice = range(81)
    capas = [[{r for r, y in enumerate(puntos)
               if [j for j in range(4) if x[j] == y[j]] == [l]} for x in puntos]
             for l in range(4)]
    verificar(all(len(s) == 8 for c in capas for s in c), "flechas")
    sumas = [0]*16
    fuera = [0]*16
    for i, j in product(indice, repeat=2):
        if i == j and alterar == "diagonal":
            continue
        factores, distintos = [], []
        for capa in capas:
            comunes = capa[i] & capa[j]
            factores.append(total*sum(2//k[r] for r in comunes))
            distintos.append(any(any((a+b+c) % 3 for a, b, c in
                                       zip(puntos[i], puntos[j], puntos[r])) for r in comunes))
        pesos, validos = [k[i]*k[j]], [i != j]
        for f, u in zip(factores, distintos):
            pesos += [x*f for x in pesos]
            validos += [v and u for v in validos]
        for s in range(16):
            sumas[s] += pesos[s]
            fuera[s] += validos[s]
    for s in range(1, 16):
        for l in range(4):
            if s >> l & 1:
                verificar(sumas[s] >= 128*sumas[s ^ (1 << l)], "diagonal")
        verificar(fuera[s] == [0, 1458, 648, 162, 0][s.bit_count()], "restricciones")
    return tuple(fuera[(1 << t)-1] for t in range(1, 5))


def disjuncion(alterar=""):
    """Tres familias, dos recursos por lista, 512 sorteos en el mismo par."""
    casos = [(f, {i, 3+(i+f) % 3}, (i+f) % 3+1) for f, i in product(range(3), repeat=2)]
    vec = [{j for j, (_, v, _) in enumerate(casos) if u & v} for _, u, _ in casos]
    verificar(all(len(v) == 5 for v in vec), "grado")
    exitos = 0
    pesos = [0]*3
    cuadrados = [0]*3
    for bits in range(512):
        elegidas = {j for j in range(9) if bits >> j & 1}
        retenidas = [i for i in elegidas if len(vec[i] & elegidas) == 1]
        w = [sum(casos[i][2] for i in retenidas if casos[i][0] == f) for f in range(3)]
        exitos += min(w) > 0
        for f in range(3):
            pesos[f] += w[f]
            cuadrados[f] += w[f]**2
    for f in range(3):
        ii = [i for i, t in enumerate(casos) if t[0] == f]
        var = sum(casos[i][2]*casos[j][2]*(F(1, 2**len(vec[i] | vec[j]))-F(1, 32**2))
                  for i, j in product(ii, repeat=2) if i == j or alterar != "varianza")
        verificar(F(pesos[f], 512) == F(6, 32) and 0 < var <= 25*6*3, "esperanza")
        verificar(var == F(cuadrados[f], 512)-F(pesos[f], 512)**2, "varianza")
    verificar(exitos == 3 and var == F(125, 256), "disjunción")
    return exitos, var


def compatible(alterar=""):
    # Tres restricciones en el mismo par. Se prohíbe compartir etiquetas.
    grupos = [((0, 1), (2, 3)), ((1, 4), (5, 6)), ((0, 7), (4, 7))]
    hip = {frozenset(a+b+c) for a, b, c in product(*grupos) if len(set(a+b+c)) == 6}
    verificar(hip, "hipergrafo")
    exito = conjunto = 0
    for n in range(9):
        for s in map(set, combinations(range(8), n)):
            u = all(any(set(e) <= s for e in g) for g in grupos)
            v = any(e <= s for e in hip)
            verificar(not v or u, "inclusión")
            exito += 3**(8-n)*(u if alterar == "solape" else v)
            conjunto += 3**(8-n)*u
    verificar(exito < conjunto and exito <= len(hip)*4**2, "solape")
    verificar((exito, conjunto) == (58, 373), "pesos de subconjuntos")
    return F(exito, 4**8), F(conjunto, 4**8)


def exponentes(alterar=""):
    a, b, delta, sigma, eps = F(7, 12), F(43, 72), F(1, 1000), F(4, 25), F(1, 500)
    rho = b-3*(2*b-1+delta)
    verificar(rho-6*delta == F(11, 2250) and b-a-eps-2*delta == F(89, 9000), "márgenes")
    verificar(min(a+b-1-sigma-eps, a-2*(2-3*b+eps), 2-3*b-2*delta, 3*(b-a)-eps-2*delta,
                  2*(b-a)-eps-delta, 2*b-1-eps, 2-2*b-a+eps-2*delta, 3*a-b-1) > 0, "potencias")
    verificar(all(2*l+2 > c*l+l*(l-1)//2 for c in range(2, 5)
                  for l in range(1, 5) if c+l < (6 if alterar == "nueve" else 5)), "nueve")


def principal():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--self-test", action="store_true", help="alteraciones deliberadas")
    negativo = ap.parse_args().self_test
    datos = muestras()
    ensayos(datos, "ANTERIORES")
    ensayos(datos, "CON_ORDEN")
    resultado = cinco(datos)
    ceros = filtros(datos)
    par = capas(datos)
    poda = prefijos()
    fuera = gram()
    retenidas = disjuncion()
    juntos = compatible()
    exponentes()
    if negativo:
        pruebas = {
            "potencia": lambda c: ensayos(datos, "ANTERIORES", c),
            "local": lambda c: ensayos(datos, "ANTERIORES", c),
            "añadida": lambda c: ensayos(datos, "CON_ORDEN", c),
            **{nombre: lambda c: cinco(datos, c) for nombre in ("grafo", "signo", "sitios", "doble")},
            "nulo": lambda c: filtros(datos, c), "muestreo": lambda c: capas(datos, c),
            "destinos": prefijos, "diagonal": gram, "varianza": disjuncion,
            "solape": compatible, "nueve": exponentes,
        }
        for cambio, prueba in pruebas.items():
            try:
                prueba(cambio)
            except Fallo as error:
                verificar(str(error) == cambio, "causa inesperada para "+cambio)
            else:
                raise Fallo("alteración aceptada "+cambio)
        print("VIOLATION: alteraciones detectadas", ", ".join(pruebas))
        return 10
    print("CONTROL_OK B-358")
    print("M por (27)", resultado[0], "máximos", resultado[1], "saltos nulos", ceros)
    print("prefijos", poda, "pares", fuera, "prolongación", par)
    print("sorteos simultáneos", retenidas[0], "varianza", retenidas[1])
    print("triple disjunta", juntos[0], "libre", juntos[1])
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Fallo as error:
        print("ERROR", error)
        raise SystemExit(1)
