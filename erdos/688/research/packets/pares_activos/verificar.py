"""Controles de B-347. Toda la aritmética de los ensayos es entera o racional."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def margenes():
    l, a, b, v, beta = map(F, (".36817", ".36821", ".4902", ".49501", ".35322"))
    t = 3*a-1
    r = 1-2*v
    e = sum(F(1, k) for k in (1, 1, 2, 6, 24, 120, 720))
    exigir(l*e > 1 and 2*v < 1 and 3*l > 1, "bandas")
    exigir(t == F(".10463") and r == F(".00998"), "momentos")
    exigir(F(".009")*F(".505") < F(".005"), "radio")
    exigir(3*l-1 > F(".04") and 5*a < 2, "poda B-218")
    exigir(F(".39") < 3*l/2 and F(".005")*2 < 3*l-1, "restos")
    m2 = beta-2*F(".005")-F(".10")-a+l
    m3 = 1-3*a+beta-3*F(".005")
    m4 = 1-2*(a+b)+F(".85")-F(".01")-2*F(".005")
    exigir((m2, m3, m4) == tuple(map(F, (".24318", ".23359", ".11318"))), "exponentes")
    exigir(m2-2*t > 3*r and m3-2*t-F(".0001") > 3*F(".008"), "dos o tres")
    exigir(m3-t-F(".0001") > 3*r and m4-t > 3*F(".0028"), "determinante")
    exigir(1-3*a+beta-3*F(".08")-F(".0001") > 2*F(".0042"), "todos")
    exigir(1-3*a+2*beta-3*F(".20") == F(".00181"), "fijo")
    sigma, lam = F(".35"), F(".010")
    exigir(sigma < l+beta-a and sigma > max(t+24*lam, 2*t+5*lam), "códigos")
    exigir((sigma-5*lam)/2 == F(".15"), "vecindades")
    sigma, lam = F(".10466"), F(".000001")
    exigir(l-F(".2635") > sigma > t+24*lam, "intervalos")
    exigir(sigma <= 2*t+5*lam, "se requiere el recorte")
    return tuple(int(100000*x) for x in (t, r, m2, m3, m4, m4-t))


def listas():
    a = (11, 13, 17, 19, 23, 29, 31)
    j = (-3, -2, -1, 1, 2, 3)
    pares, ternas, modulos = set(), set(), set()
    for v in range(8, 2*max(a)*max(j)+1):
        familias = defaultdict(set)
        for q, h in product(a, j):
            t = q*h % v
            if gcd(t, v) == 1:
                familias[t].add(q)
        for s in familias.values():
            pares.update(combinations(sorted(s), 2))
            ternas.update(combinations(sorted(s), 3))
            if len(s) >= 3:
                modulos.add(v)
    exigir(pares == set(combinations(a, 2)), "dos no alcanzables")
    por_divisores = set()
    for q, q2 in combinations(a, 2):
        for i, h in product(j, repeat=2):
            d = abs(q*i-q2*h)
            exigir(d > 0, "producto repetido", q, q2, i, h)
            for v in range(8, d+1):
                if d % v or gcd(q*i, v) != 1:
                    continue
                for k in j:
                    if gcd(k, v) != 1:
                        continue
                    resto = q*i*pow(k, -1, v) % v
                    candidatos = [r for r in a if r > q2 and r % v == resto]
                    exigir(len(candidatos) <= 1+max(a)//v, "ocupación")
                    por_divisores.update((q, q2, r) for r in candidatos)
    exigir(por_divisores == ternas and ternas, "ternas móviles")
    for v in (8, 16, 32, 64, 128, 256):
        raices = defaultdict(list)
        for r in range(1, v, 2):
            raices[(r*r) % v].append(r)
        exigir(max(map(len, raices.values())) == 4, "raíces", v)
    return len(pares), len(ternas), len(modulos)


def cruces():
    n = 1175
    a, p, b = (11, 13, 17, 19), (23, 29), (31, 37)
    qs = a+p+b
    exigir(max(q*r for q, r in combinations(qs, 2)) < n < 11*13*17, "escala")
    masa = lambda c: sum(F(1, q) for q in c)
    sa, sp, sb = map(masa, (a, p, b))
    revisiones, repetidos, productos = 0, 0, 0
    for i, k in product(range(7), range(6)):
        clases = {q: (1+i*(u+1)+k*u*u) % q for u, q in enumerate(qs)}
        sitios = defaultdict(set)
        for q, z in clases.items():
            for x in range(z or q, n+1, q):
                sitios[x].add(q)
        grados = []
        vistas = set()
        for x, activos in sitios.items():
            aa, pp, bb = [activos.intersection(c) for c in (a, p, b)]
            da, dp, db = map(len, (aa, pp, bb))
            ga, gp, gb = (max(0, d-1) for d in (da, dp, db))
            g = len(activos)-1
            exigir(0 <= dp*db-gp*gb <= g, "exceso", x)
            exigir(ga*ga == da*(da-1)-ga, "identidad")
            for terna in combinations(sorted(activos), 3):
                exigir(terna not in vistas, "terna repetida", terna)
                vistas.add(terna)
            conteos = defaultdict(set)
            for q, r in product(aa, bb):
                for h in (-2, -1, 1, 2):
                    conteos[(q*r*h) % 53].add((q, r))
            for conjunto in conteos.values():
                if len(conjunto) > 1:
                    productos += 1
                    for e, f in combinations(conjunto, 2):
                        exigir(len(set(e+f)) >= 3, "repitió producto")
            grados.append((x, da, dp, db, ga, gp, gb, g))
            repetidos += len(activos) >= 3
        w = sum(t[-1] for t in grados)
        def error(c):
            return F(len(c)**2, 1)
        for si, c, idx in ((sp, p, 5), (sb, b, 6)):
            distancia = sum((t[idx]/si-t[4]/sa)**2 for t in grados)
            resto = error(c)/si**2+error(a)/sa**2+2*len(c)*len(a)/(si*sa)
            exigir(distancia <= 2*w/(si*sa)+resto, "equilibrio")
        for f in (lambda t: 1, lambda t: int(t[1] < 2), lambda t: F(t[0] % 7, 7)):
            izq = sum(t[2]*t[3]*f(t) for t in grados)
            der = w+sum(((sp*sp+sb*sb)/sa**2)*t[4]**2*f(t) for t in grados)
            for si, idx in ((sp, 5), (sb, 6)):
                der += sum((t[idx]-si*t[4]/sa)**2 for t in grados)
            exigir(izq <= der, "transferencia", i, k)
            revisiones += 1
    exigir(productos and repetidos, "faltan coincidencias")
    return revisiones, repetidos, productos

def caminos():
    k = 6
    vertices = range(k)
    total = energia = triunfos = 0
    for ruido in ((0, 0, 0, 0, 0, 0), (1, 0, 1, 1, 0, 0), (0, 0, 1, 0, 1, 0)):
        alfa = [32*q-ruido[q] for q in vertices]
        rutas = defaultdict(set)
        for t, r, m, s, q in product(vertices, repeat=5):
            colores = (t+r, m+r, m+s, q+s)
            exigir((t, q) not in rutas[colores], "camino duplicado")
            rutas[colores].add((t, q))
            z = 32*(colores[0]-colores[1]+colores[2]-colores[3])
            exigir(abs(alfa[t]-alfa[q]-z) <= 2, "cociente")
            total += 1
        e = sum(len(pares)**2 for pares in rutas.values())
        exigir(e*len(rutas) >= k**10, "Cauchy")
        energia += e
        for pares in rutas.values():
            for (t, q), (u, r) in product(pares, repeat=2):
                exigir(abs(alfa[t]+alfa[r]-alfa[q]-alfa[u]) <= 4, "reagrupación")
        xy, yz, xz = {}, {}, {}
        for t, q in product(vertices, repeat=2):
            x = 32*(t-q)
            z = 32*(t+q)-1
            exigir(abs(alfa[t]-alfa[q]-x) <= 2 and abs(alfa[t]+alfa[q]-z) <= 4,
                   "representantes")
            exigir((x, t) not in xy and (t, z) not in yz and (x, z) not in xz,
                   "triángulos no disjuntos")
            xy[x, t] = yz[t, z] = xz[x, z] = q
        base = 0
        triples = defaultdict(int)
        for x, z in xz:
            for t in vertices:
                if (x, t) not in xy or (t, z) not in yz:
                    continue
                q1, q2, q3 = xy[x, t], yz[t, z], xz[x, z]
                d = abs(alfa[q1]+alfa[q2]-2*alfa[q3])
                exigir(d <= 12, "margen del triángulo", d)
                if q1 == q2 == q3:
                    base += 1
                else:
                    exigir(len({q1, q2, q3}) == 3, "semidiagonal")
                    triples[q1, q2, q3] += 1
        exigir(base == k*k and triples and max(triples.values()) <= k, "triángulos")
        triunfos += sum(triples.values())
    return total, energia, triunfos


def limpieza():
    # Aplicación de los dos tipos de retirada en un grupo aditivo cíclico.
    n = 181
    k = 3
    codigos = tuple(range(5))+(7, 9, 10, 32, 52, 75, 96, 123, 123)
    vecinos = lambda z, h: {i for i, t in enumerate(codigos)
                            if min((z-t) % n, (t-z) % n) <= h}
    pesadas = [i for i, z in enumerate(codigos) if len(vecinos(z, 1)) >= k]
    cubiertas, centros = set(), []
    for i in pesadas:
        v = vecinos(codigos[i], 1)
        if not v.intersection(cubiertas):
            centros.append(codigos[i])
            cubiertas.update(v)
    exigir(centros and k*len(centros) <= len(codigos), "centros")
    exigir(all(any(i in vecinos(c, 2) for c in centros) for i in pesadas), "cubrimiento")
    ligeras = sorted(set(range(len(codigos)))-set(pesadas))
    consultas = [{i for i, t in enumerate(codigos) if (t-z) % n in (0, 1)}
                 for z in range(n)]
    eliminadas = 0
    for mascara in range(1 << len(ligeras)):
        activas = {i for j, i in enumerate(ligeras) if mascara >> j & 1}
        malas = {i for i in activas if (vecinos(codigos[i], 1) & activas)-{i}}
        eliminadas += len(malas)
        restantes = activas-malas
        for i, j in combinations(restantes, 2):
            exigir(i not in vecinos(codigos[j], 1), "pareja ligera")
        for consulta in consultas:
            exigir(len(restantes & consulta) <= 1, "dos colores")
    exigir(eliminadas > 0, "ensayo sin retiradas")
    return len(pesadas), len(centros), eliminadas


def mutacion():
    # Ignorar la condición de los cuadrados en el grupo de vectores binarios.
    n = 8
    diagonales = set()
    for t, q in product(range(n), repeat=2):
        x, z = t ^ q, t ^ q
        exigir((x, z) not in diagonales,
               "omitir los cuadrados repite la arista", x, z, "en el grupo de exponente dos")
        diagonales.add((x, z))


def principal():
    if sys.argv[1:] == ["--self-test"]:
        mutacion()
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", margenes(), listas(), cruces(), caminos(), limpieza())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
