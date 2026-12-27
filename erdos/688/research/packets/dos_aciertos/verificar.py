"""B-331. Ensayos finitos de incidencias, muestreo y emparejamientos."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import sys


class Fallo(Exception):
    """Una propiedad contrastada con el recuento directo no se cumple."""


def exigir(condicion, causa, *datos):
    if not condicion:
        raise Fallo(causa, *datos)


def muestras(etiquetas, prob):
    for bits in product((False, True), repeat=len(etiquetas)):
        activos = frozenset(q for q, bit in zip(etiquetas, bits) if bit)
        peso = prob ** len(activos) * (1 - prob) ** (len(etiquetas) - len(activos))
        yield activos, peso


def tamano(aristas):
    """Emparejamiento bipartito máximo por subconjuntos de la parte derecha."""
    posibles = {frozenset()}
    for q in sorted({q for q, _ in aristas}):
        vecinos = {r for a, r in aristas if a == q}
        posibles |= {ya | {r} for ya in posibles for r in vecinos - ya}
    return max(map(len, posibles))


def busqueda(aristas):
    """Contraste por fuerza bruta de cada tamaño en orden decreciente."""
    if not aristas:
        return 0
    for m in range(min(len({q for q, _ in aristas}), len({r for _, r in aristas})), 0, -1):
        for elegidas in combinations(aristas, m):
            if len(set().union(*elegidas)) == 2*m:
                return m
    raise Fallo("búsqueda", aristas)


def dos_colores(mutacion=""):
    n = 3203
    bajos = (7, 11, 13)
    a, b = (17, 19, 23, 29), (31, 37, 41, 43)
    clases = {**dict.fromkeys(a+b+bajos, 1), 23: 2, 37: 24, 43: 25}
    sitios = {}
    filas = {(p, z): {} for p in bajos for z in range(p)}
    for x in range(1, n+1):
        altos = frozenset(q for q in a+b if x % q == clases[q])
        if len(altos) < 2:
            continue
        rp = frozenset(p for p in bajos if x % p == clases[p])
        sitios[x] = altos, rp
        for q in altos.intersection(a):
            for r in altos.intersection(b):
                for p in bajos:
                    fila = filas[p, x % p]
                    exigir((q, r) not in fila, "dos puntos de la terna", x)
                    fila[q, r] = x
    delta = max(sum(q in par for par in f) for f in filas.values() for q in a+b)
    prob = F(1, 16)
    h = sum(max(len(filas[p, z]) for z in range(p)) for p in bajos)
    masa, ev, perdidas = F(), F(), F()
    recuento = dict.fromkeys(sitios, F())
    potencias = dict.fromkeys(filas, F())
    # Cada subconjunto de las bajas se prueba en cada muestra. Se usa el
    # cuadrado de la forma lineal, que evita raíces no racionales.
    masa_baja = sum(F(1, p) for p in bajos)
    vectores = []
    for u, _ in muestras(bajos, F(1, 2)):
        t = sum((F(1, p) for p in u), F()) / masa_baja
        vectores.append({p: F(p in u)-t for p in bajos})
    buenos = {x for x, (altos, rp) in sitios.items() if rp and len(altos) <= 5}
    cuadros = {x: [(sum(c[p] for p in sitios[x][1])/len(sitios[x][1]))**2
                   for c in vectores] for x in buenos}
    previsto = [sum(len(sitios[x][0].intersection(a))*len(sitios[x][0].intersection(b))
                    *cuadros[x][i] for x in buenos) for i in range(len(vectores))]
    observado = [F() for _ in vectores]
    def masa_vecinas(aristas, f, quitar_segundo=False):
        pesos = {e: F(1, len(sitios[f[e]][1])) for e in aristas}
        otras = {e: sum((1 if quitar_segundo else pesos[g]) for g in aristas
                        if g != e and set(e).intersection(g)) for e in aristas}
        return pesos, otras, sum(pesos[e]*otras[e] for e in aristas)
    prediccion = F()
    ambos = F()
    for p in bajos:
        f = filas[p, clases[p]]
        admitidas = {e for e in f if f[e] in buenos}
        prediccion += prob**3*masa_vecinas(admitidas, f)[2]
    casos = [0]*4
    for v, peso in muestras(a+b, prob):
        masa += peso
        dobles = set()
        for x, (altos, _) in sitios.items():
            etiqueta = altos & v
            if len(etiqueta) == 2:
                recuento[x] += peso
                if etiqueta.intersection(a) and etiqueta.intersection(b):
                    dobles.add(x)
        por_fila = {}
        conflictos = dict.fromkeys(buenos, 0)
        for (p, z), f in filas.items():
            muestra = {(q, r) for q, r in f if q in v and r in v}
            exactas = {e for e in muestra if f[e] in dobles}
            directas = {tuple(next(iter(sitios[x][0].intersection(col) & v)) for col in (a, b))
                        for x in dobles if x % p == z}
            exigir((muestra if mutacion == "tercero" else exactas) == directas,
                   "tercero", p, z, v)
            m = tamano(exactas) if mutacion != "reuso" else len(exactas)
            exigir(m == busqueda(sorted(exactas)), "reuso", p, z, v)
            por_fila[p, z] = m
            potencias[p, z] += peso*2**m
            casos[0] += 1
            casos[1] += int(m < len(exactas))
            casos[2] += int(muestra != exactas)
            if z == clases[p]:
                buenas = {e for e in muestra if f[e] in buenos}
                pesos, otras, carga = masa_vecinas(buenas, f, mutacion == "peso")
                ambos += peso*carga
                conservadas = {e for e in buenas if otras[e] <= 1}
                exigir(sum(pesos[e] for e in buenas-conservadas) <= carga, "poda")
                exigir(sum(pesos[e] for e in conservadas & exactas) <= 2*m, "maximal")
                solas = {e for e in buenas if all(e == g or not set(e).intersection(g)
                                                   for g in buenas)}
                exigir(solas <= exactas and len(solas) <= m, "aisladas", v, p)
                for e in buenas-solas:
                    conflictos[f[e]] += 1
        ev += peso*sum(max(por_fila[p, z] for z in range(p)) for p in bajos)
        for x in buenos:
            perdidas += peso*F(conflictos[x], len(sitios[x][1]))
            encontrados = sitios[x][0] & v
            veces = len(encontrados.intersection(a))*len(encontrados.intersection(b))
            casos[3] += int(veces > 1)
            if mutacion == "gram":
                veces = min(veces, 1)
            for i, t in enumerate(cuadros[x]):
                observado[i] += peso*veces*t
    exigir(masa == 1 and min(casos) > 0, "casos", masa, casos)
    for x, (s, _) in sitios.items():
        exigir(recuento[x] == comb(len(s), 2)*prob**2*(1-prob)**(len(s)-2),
               "binomial", x)
    exigir((1-2*prob*delta)*prob**2*h <= ev, "primera cota", h, ev)
    for indice, valor in potencias.items():
        # Expansión binomial antes de mayorar por la exponencial.
        exigir(valor <= (1+prob**2)**len(filas[indice]), "potencias", indice, valor)
    exigir(observado == [prob**2*z for z in previsto], "gram", observado, previsto)
    banderas = sum(len(sitios[x][0].intersection(a))*len(sitios[x][0].intersection(b))
                   for x in buenos)
    exigir(0 < perdidas <= 2*prob**3*delta*banderas, "conflictos", perdidas)
    exigir(ambos == prediccion and ambos > 0, "peso", ambos, prediccion)
    return len(sitios), banderas, tuple(casos), str(ev), str(perdidas), str(ambos)


def productos(mutacion=""):
    p = 11
    grupos = (((17, 19), (31, 37)), ((23, 29), (41, 43)))
    altos = tuple(q for gr in grupos for col in gr for q in col)
    k = 3
    tasas = F(1, 3)
    aristas = []
    for a, b in grupos:
        filas = [set() for _ in range(p)]
        for q, r, t in product(a, b, range(1, k+1)):
            x = t*q*r
            exigir({h for h in altos if not x % h} == {q, r}, "producto", x)
            filas[x % p].add((q, r))
        exigir(sum(map(len, filas)) == k*len(a)*len(b) and not filas[0], "índices")
        aristas.append(filas)
    momentos = []
    shared = [0]*3
    for gr, filas in zip(grupos, aristas):
        directo = [[F() for _ in range(p)] for _ in range(p)]
        for v, peso in muestras(gr[0]+gr[1], tasas):
            x = [sum(q in v and r in v for q, r in f) for f in filas]
            for i, j in product(range(1, p), repeat=2):
                directo[i][j] += peso*x[i]*x[j]
        for i in range(1, p):
            rep = F()
            for j in range(1, p):
                cuenta = F()
                for e, f in product(filas[i], filas[j]):
                    comun = len(set(e).intersection(f))
                    shared[comun] += 1
                    if comun == 2 and mutacion == "pareja":
                        continue
                    cuenta += tasas**(4-comun)
                exigir(cuenta == directo[i][j], "pareja", i, j, cuenta, directo[i][j])
                rep += tasas**2*len(filas[i] & filas[j])
            exigir(rep == k*tasas**2*len(filas[i]), "pasos", i)
        momentos.append(directo)
    z1, z2, mayor, no_vacio = F(), F(), F(), F()
    media = [F() for _ in range(p)]
    for v, peso in muestras(altos, tasas):
        valores = [prod(sum(q in v and r in v for q, r in filas[z]) for filas in aristas)
                   for z in range(1, p)]
        z = sum(valores)
        z1 += peso*z
        z2 += peso*z*z
        no_vacio += peso*int(z > 0)
        todos = [tamano({(q, r) for filas in aristas for q, r in filas[i]
                          if q in v and r in v}) for i in range(p)]
        if z:
            exigir(max(todos) >= len(grupos), "dos parejas", v)
        mayor += peso*max(todos)
        for i in range(p):
            media[i] += peso*todos[i]
    exigir(min(shared) > 0 and 0 < max(media) < mayor, "orden", media, mayor)
    exigir(z1 == sum(prod(tasas**2*len(filas[i]) for filas in aristas) for i in range(p)),
           "primer momento", z1)
    exigir(z2 == sum(prod(m[i][j] for m in momentos) for i, j in product(range(p), repeat=2)),
           "segundo momento", z2)
    exigir(z1**2 <= z2*no_vacio and no_vacio > 0, "soporte")
    return tuple(shared), tuple(map(str, (z1, z2, no_vacio, mayor, max(media))))


def bloques(mutacion=""):
    """Un bloque dependiente. Se enumeran traslaciones y monedas distintas."""
    altas = (5, 7, 11)
    clases = {5: 1, 7: 6, 11: 4}
    bajos = (2, 3)
    # Lista auxiliar de incidencias con columnas de peso 1, 1/2 o 0.
    lista = ((5, (2,)), (5, (2, 3)), (7, (3,)),
             (11, (2, 3)), (11, (2,)))
    tope = {2: F(3, 2), 3: F(1)}
    h = prod(altas)+59
    tam = {q: q//2 for q in altas}
    ocurren = dict.fromkeys(altas, 0)
    juntas = dict.fromkeys(combinations(altas, 2), 0)
    iguales = juntas.copy()
    hist = {}
    opciones = tuple(product((False, True), repeat=len(altas)))
    for t, monedas in product(range(h), opciones):
        restos = {q: (t+clases[q]) % q for q in altas}
        grupo = tuple(q for i, q in enumerate(altas)
                      if 1 <= restos[q] <= tam[q]
                      and monedas[0 if mutacion == "moneda" else i])
        hist[grupo] = hist.get(grupo, 0)+1
        for q in grupo:
            ocurren[q] += 1
        for q, r in combinations(grupo, 2):
            juntas[q, r] += 1
            iguales[q, r] += int(restos[q] == restos[r])
    for q in altas:
        exigir(4*tam[q]*(h//q) <= ocurren[q] <= 4*tam[q]*((h+q-1)//q),
               "periodo", q)
    for (q, r), cuenta in juntas.items():
        total = 2*tam[q]*tam[r]
        vueltas = (h+q*r-1)//(q*r)
        exigir(total*(h//(q*r)) <= cuenta <= total*vueltas, "moneda", q, r)
        exigir(iguales[q, r] <= 2*min(tam[q], tam[r])*vueltas, "resto común")
    def peso(s, p):
        return F(p in s, len(s))
    cambios = 0
    momentos = dict.fromkeys(bajos, F())
    for grupo, frec in hist.items():
        elegidas = [s for q, s in lista if q in grupo]
        masa = {p: sum((peso(s, p) for s in elegidas), F()) for p in bajos}
        for p in bajos:
            momentos[p] += frec*masa[p]**2
        recorte = {p for p in bajos if masa[p] > tope[p]}
        cambios += int(bool(recorte))
        perdida = sum(masa[p] for p in recorte)
        if mutacion == "recorte":
            recorte.clear()
        for p in bajos:
            exigir(p in recorte or masa[p] <= tope[p], "recorte", p, grupo)
        for signos in product((-1, 0, 1), repeat=len(bajos)):
            def valor(omitidos):
                return sum(sum(c*peso(s, p) for c, p in zip(signos, bajos)
                               if p not in omitidos)**2 for s in elegidas)
            exigir(abs(valor(())-valor(recorte)) <= 2*perdida, "coste de borrar")
            mayor = sum(tope[p]*c*c for c, p in zip(signos, bajos))
            exigir(valor(recorte) <= mayor, "forma recortada")
    exigir(0 < cambios < len(hist) and min(iguales.values()) > 0, "casos del bloque")
    for p in bajos:
        fila = {q: sum(peso(s, p) for etiqueta, s in lista if etiqueta == q)
                for q in altas}
        diagonal = sum(ocurren[q]*fila[q]**2 for q in altas)
        cruces = sum(2*n*fila[q]*fila[r] for (q, r), n in juntas.items())
        exigir(momentos[p] == diagonal+cruces, "dos etiquetas", p)
    return sum(hist.values()), tuple(juntas.values()), tuple(iguales.values()), cambios


def centros(mutacion=""):
    """Ensayos de la factorización y del Cauchy en cada fila de (18)."""
    n = 1801
    primos = (29, 31, 37, 41, 43, 47)
    casos = coincidencias = desviaciones = 0
    for a, b in ((0, 1), (521, 1), (-17, 3), (23, 5)):
        visitas = {x: {q for q in primos if (b*x-a) % q == 0}
                   for x in range(1, n+1)}
        for activa, _ in muestras(primos, F(1, 2)):
            d = {x for x in visitas if len(visitas[x] & activa) == 2}
            productos = set()
            for q, r in combinations(activa, 2):
                for l in range(-12, 13):
                    y = a+l*q*r
                    if b <= y <= n*b and (mutacion == "modulo" or y % b == 0):
                        if l or len(activa) == 2:
                            productos.add(y//b)
            exigir(productos == d, "modulo", a, b, activa)
            for p in (13, 17):
                directo = max(sum(x % p == z for x in d) for z in range(p))
                exigir(p*directo >= len(d), "promedio", p)
            casos += 1
        for p in (13, 17):
            residuos = {q % b for q in primos}
            m = {c: sum(q % b == c for q in primos) for c in residuos}
            energia = sum(((p-1)*sum(q % b == c and q % p == u for q in primos)
                           - m[c])**2 for c in residuos for u in range(1, p))
            for z, l in product(range(p), range(-12, 13)):
                if not l or (b*z-a) % p == 0:
                    continue
                directo = sum((l*q*r-b*z+a) % (b*p) == 0
                              for q, r in product(primos, repeat=2))
                base = sum(m[c]*m[d] for c in residuos for d in residuos
                           if (l*c*d+a) % b == 0)
                error = abs((p-1)*directo-base)
                exigir((p-1)*error <= energia, "producto y energía", p, z, l)
                coincidencias += directo
                desviaciones += int(error > 0)
    exigir(min(coincidencias, desviaciones) > 0, "rama del centro")
    ejemplo = {11: 0, 13: 0, 31: 1}
    for x, q in ((143, 11), (559, 31)):
        exigir({r for r in ejemplo if x % r == ejemplo[r]} == {q, 13}, "dos clases")
        exigir(0 <= x-13*q < 13*q, "índice uno")
    exigir(11 % 5 == 31 % 5 and 143 % 5 != 559 % 5, "sin permutación")
    return casos, coincidencias, desviaciones


def reparto(mutacion=""):
    """Grafo auxiliar para el reparto y el descarte de sitios enteros."""
    primos = (13, 17, 19, 37)
    pares = ((5, 23), (5, 29), (7, 23), (11, 31))
    adm = [frozenset(primos)-{p} for p in primos]
    k = 2
    conflictos = [(i, j) for i, j in combinations(range(len(pares)), 2)
                  if set(pares[i]).intersection(pares[j])]
    previsto = sum(F(k*k*len(adm[i] & adm[j]), len(adm[i])*len(adm[j]))
                   for i, j in conflictos)
    masa = sum(F(1, p) for p in primos)
    total = casos = pruebas = 0
    for eleccion in product(*(tuple(combinations(sorted(x), k)) for x in adm)):
        usos = [set(y) for y in eleccion]
        retirar = set()
        for i, j in conflictos:
            colision = usos[i] & usos[j]
            total += len(colision)
            if colision:
                retirar.update((i, j))
        if mutacion == "sitio" and retirar:
            indice = min(retirar)
            usos[indice].remove(min(usos[indice]))
            retirar.remove(indice)
        quedan = sorted(set(range(len(pares)))-retirar)
        exigir(all(len(usos[i]) == k for i in quedan), "sitio")
        for p in primos:
            aristas = [pares[i] for i in quedan if p in usos[i]]
            exigir(tamano(aristas) == len(aristas), "reparto", p)
        casos += 1
        for s, _ in muestras(quedan, F(1, 2)):
            error = {p: sum(p in usos[i] for i in s)-F(k*len(s), p)/masa
                     for p in primos}
            mejor = max(sum(error[p] for p in b) for b, _ in muestras(primos, F(1, 2)))
            exigir(2*mejor == sum(map(abs, error.values())), "signo", s)
            pruebas += 1
    exigir(F(total, casos) == previsto and total > 0, "peso doble")
    return casos, pruebas, str(previsto)


def potencias(mutacion=""):
    # Exponentes en millonésimas. Incluye la variante en franjas estrechas.
    datos = ((368000, 369000, 490000, 499000, 115000),
             (367900, 367910, 367940, 367950, 115000))
    salidas = []
    for a, b, u, v, t in datos:
        g = (1000000-b)//2
        if mutacion == "escala":
            g = 1000000-a-u
        margen = (g-(1000000-a-u), t-3*b+1000000, g-t,
                  a+2*u-1000000, 1000000-2*v, b+2*u-1010000, u-g)
        if u == 490000:
            margen += (u-b-115000-5000-500,)
        exigir(min(margen) > 0, "escala", margen)
        exigir(sum(F(1, prod(range(1, j+1))) for j in range(10))*a > 1000000,
               "corte", a)
        salidas.append((v-g, margen))
    return tuple(salidas)


def principal():
    if sys.argv[1:] == ["--self-test"]:
        negativos = []
        for prueba, causa in ((dos_colores, "tercero"), (dos_colores, "reuso"),
                              (dos_colores, "gram"), (productos, "pareja"),
                              (potencias, "escala"), (bloques, "moneda"),
                              (bloques, "recorte"), (centros, "modulo"),
                              (dos_colores, "peso"), (reparto, "sitio")):
            try:
                prueba(causa)
            except Fallo as error:
                if error.args[0] != causa:
                    raise
                negativos.append(causa)
            else:
                raise Fallo("mutación no detectada", causa)
        print("VIOLATION: rechazadas", *negativos)
        return 10
    if sys.argv[1:]:
        raise Fallo("opción", sys.argv[1:])
    print("CONTROL_OK", dos_colores(), productos(), potencias(), bloques(), centros(), reparto())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as fallo:
        print("VIOLATION:", *fallo.args)
        sys.exit(10)
