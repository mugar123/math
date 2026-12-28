#!/usr/bin/env python3
"""B-353. Controles exactos del contenido, la evaluación y los cobros por clase."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


class Desacuerdo(ArithmeticError):
    """Fallo de una comprobación identificada."""


def exigir(condicion, causa, *datos):
    if not condicion:
        raise Desacuerdo(causa, *datos)


def escalonar(filas):
    """Escalonamiento racional y columnas pivote."""
    a = [list(map(F, f)) for f in filas]
    pivotes = []
    for j in range(len(a[0])):
        r = len(pivotes)
        k = next((k for k in range(r, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        t = a[r][j]
        a[r] = [x/t for x in a[r]]
        for k, fila in enumerate(a):
            if k != r and fila[j]:
                a[k] = [x-fila[j]*y for x, y in zip(fila, a[r])]
        pivotes.append(j)
        if len(pivotes) == len(a):
            break
    return a, tuple(pivotes)


def determinante(filas):
    """Bareiss con divisiones exactas, independiente del cálculo de rango."""
    a = [list(f) for f in filas]
    n = len(a)
    anterior = signo = 1
    for j in range(n-1):
        k = next((k for k in range(j, n) if a[k][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            signo *= -1
        for i in range(j+1, n):
            for t in range(j+1, n):
                x = a[i][t]*a[j][j]-a[i][j]*a[j][t]
                a[i][t], residuo = divmod(x, anterior)
                exigir(not residuo, "división", j, i, t)
        anterior = a[j][j]
    return signo*a[-1][-1]


def factores(n):
    v = Counter()
    d = 2
    exigir(n > 0, "contenido positivo", n)
    while d*d <= n:
        while n % d == 0:
            v[d] += 1
            n //= d
        d += 1
    if n > 1:
        v[n] += 1
    return v


def orden(n, q):
    exigir(n != 0, "orden de cero")
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def contenido(p, q):
    x, y, z = p
    a, b, c = q
    return gcd(x*b-a*y, x*c-a*z, y*c-b*z)


# Las filas de B-337 §11. Solo se imponen los contactos elegidos.
M = 288
PRIMOS = (17, 19, 23, 29, 31, 37, 41, 43, 47)
INICIOS = (17, 19, 23, 5, 6, 22, 23, 23, 21)
FILAS = tuple(tuple(range(c, M+1, p)) for p, c in zip(PRIMOS, INICIOS))


def contactos(etiquetas):
    lista = []
    ecuaciones = []
    for i, j in product(range(3), range(3, len(etiquetas))):
        x, = set(FILAS[etiquetas[i]]) & set(FILAS[etiquetas[j]])
        lista.append((i, j, x))
        fila = [0]*(2*len(etiquetas))
        for k, s in ((i, 1), (j, -1)):
            fila[2*k] = s
            fila[2*k+1] = s*FILAS[etiquetas[k]].index(x)
        ecuaciones.append(fila)
    return lista, ecuaciones


def configuracion(visitas):
    etiquetas = (0, 1, 2)+visitas
    lista, ec = contactos(etiquetas)
    n = 2*len(etiquetas)
    exigir(n-len(escalonar(ec)[1]) == 3, "dimensión", visitas)
    # Fijo los dos datos del ancla cero y la pendiente en índice del ancla uno.
    condiciones = [[int(i == j) for j in range(n)]+[1] for i in (0, 1, 3)]
    base, piv = escalonar([f+[0] for f in ec]+condiciones)
    exigir(piv == tuple(range(n)), "normalización", visitas)
    puntos = []
    datos = []
    for i, k in enumerate(etiquetas):
        u, v = base[2*i][-1], base[2*i+1][-1]
        d = lcm(u.denominator, v.denominator)
        a, b = int(u*d), int(v*d)
        p, c = PRIMOS[k], INICIOS[k]
        exigir((b*d) % p and gcd(a, b, d) == 1, "vertical", k)
        datos.append((a, b, d))
        puntos.append((b, p*a-c*b, p*d))
        exigir(gcd(*puntos[-1]) == 1, "primitivo", i)
    exigir(len({F(x, z) for x, _, z in puntos}) == len(etiquetas), "pendientes")
    return etiquetas, lista, datos, tuple(puntos)


def verificar_contactos(cambio):
    exigir(len(set(PRIMOS)) == len(PRIMOS) and min(PRIMOS)**2 > M, "pasos")
    exigir(all(all(p % i for i in range(2, isqrt(p)+1)) for p in PRIMOS), "primos")
    _, ec = contactos(tuple(range(7)))
    exigir(14-len(escalonar(ec)[1]) == 2, "dimensión dos")
    medidas = []
    for visitas in ((3, 4, 5), (3, 5, 7), (3, 4, 8)):
        etiquetas, lista, datos, puntos = configuracion(visitas)
        valores = []
        por_sitio = defaultdict(set)
        peso = 0
        for j in range(3, 6):
            x, y, z = (s for _, k, s in lista if k == j)
            r = PRIMOS[etiquetas[j]]
            h, h0 = divmod(y-x, r)
            l, l0 = divmod(z-x, r)
            exigir(not (h0 or l0) and len({x, y, z}) == 3, "visita")
            (m, n), (b, a), (d, c) = [(F(t, w), F(u, w)) for t, u, w in puntos[:3]]
            a, b, c, d = a-n, b-m, c-n, d-m
            exigir((a+b*x)*l-(c+d*x)*h+(b-d)*r*h*l == 0, "cuádrica", r)
            peso += r*r
        for i, j, x in lista:
            por_sitio[x].update((i, j))
            valores_y = []
            e = []
            for k in (i, j):
                u, v, d = datos[k]
                t = FILAS[etiquetas[k]].index(x)
                e.append(gcd(d, u+t*v))
                valores_y.append(F(u+t*v, d))
            exigir(valores_y[0] == valores_y[1], "acuerdo")
            p, q = (PRIMOS[etiquetas[k]] for k in (i, j))
            g = contenido(puntos[i], puntos[j])
            w = puntos[i][0]*puntos[j][2]-puntos[j][0]*puntos[i][2]
            den = 1 if cambio == "denominador" else valores_y[0].denominator
            exigir(g*den == abs(w), "denominador", x, g, w, den)
            prueba = datos[i][1]*e[1]*q-datos[j][1]*e[0]*p
            exigir(abs(prueba) == g, "contenido", i, j)
            if gcd(p, e[1]) == 1:
                signo = 1 if prueba > 0 else -1
                r = signo*g*pow(datos[i][1]*e[1], -1, p) % p
                exigir(r == q % p, "residuo", i, j)
            valores.append(g)
        cuentas = Counter(x for _, _, x in lista)
        registradas = 2*len(lista) if cambio == "sitio" else sum(map(len, por_sitio.values()))
        exigir(registradas == len(cuentas)+len(lista), "sitio", visitas)
        for k, (u, v, d) in enumerate(datos):
            largo = len(FILAS[etiquetas[k]])
            for tope in range(1, d+1):
                malas = sum(gcd(d, u+t*v) > tope for t in range(largo))
                divisores = sum(d % l == 0 for l in range(tope+1, d+1))
                exigir(malas*tope <= divisores*(largo+tope), "poda", k, tope)
        medidas.append((sum(valores), registradas, peso))
    return tuple(medidas)


@lru_cache(maxsize=None)
def evaluar(puntos):
    """Base afín por grados, valor de N y un determinante homogeneizado."""
    if len(puntos) <= 1:
        return 0, 0, 1
    pares = [(F(x, z), F(y, z)) for x, y, z in puntos]
    monomios = []
    deficit = 0
    for d in range(len(puntos)):
        monomios += [(i, d-i) for i in range(d+1)]
        filas = [[x**i*y**j for i, j in monomios] for x, y in pares]
        _, pivotes = escalonar(filas)
        deficit += len(puntos)-len(pivotes)
        if len(pivotes) == len(puntos):
            base = [monomios[i] for i in pivotes]
            exigir(deficit == sum(i+j for i, j in base), "rango por grados")
            delta = determinante([[x**i*y**j*z**(d-i-j) for i, j in base]
                                  for x, y, z in puntos])
            exigir(delta != 0, "base")
            return deficit, d, abs(delta)
    raise Desacuerdo("interpolación", len(puntos))


def clases(puntos):
    """Enumera solo potencias a las que al menos dos puntos podrían coincidir."""
    maximos = Counter()
    for a, b in combinations(puntos, 2):
        maximos |= factores(contenido(a, b))
    for q, h in sorted(maximos.items()):
        for v in range(1, h+1):
            t = q**v
            grupos = defaultdict(list)
            for i, (x, y, z) in enumerate(puntos):
                if z % q:
                    inv = pow(z, -1, t)
                    grupos[x*inv % t, y*inv % t].append(i)
            yield q, v, [tuple(g) for g in grupos.values() if len(g) >= 2]


def parte(puntos, indices):
    return tuple(puntos[i] for i in indices)


def verificar_menores(cambio):
    familias = [
        ((0, 0, 1), (25, 0, 1)),
        tuple((x, x*x, 1) for x in range(0, 15, 2)),
        tuple((x+1, x+3*y, 1) for x, y in product(range(3), range(3))),
        tuple((1+3*i, 2+3*j, 1) for i in range(4) for j in range(4-i)),
        tuple((2*i+1, 3*i-2, 1) for i in range(7)) + ((0, 0, 1), (0, 3, 1)),
    ]
    familias += [configuracion(v)[-1] for v in ((3, 4, 5), (3, 5, 7), (3, 4, 8))]
    pruebas = iguales = 0
    for puntos in familias:
        total, _, delta = evaluar(puntos)
        usado = Counter()
        for q, v, grupos in clases(puntos):
            n = sum(evaluar(parte(puntos, g))[0] for g in grupos)
            exigir(n <= total, "superaditividad")
            cota = v*n
            if cambio == "potencias":
                usado[q] += cota
                cota = usado[q]
            exigir(orden(delta, q) >= cota, "potencias", q, v, delta, cota)
            iguales += int(orden(delta, q) == cota and cota > 0)
            pruebas += 1
    exigir(iguales >= 2, "igualdad en menores")
    # El coste por grado de los cuatro puntos colineales excede al del plano genérico.
    recta = tuple((i, 0, 1) for i in range(4))
    cuadrado = tuple((i, j, 1) for i, j in product(range(2), repeat=2))
    exigir(evaluar(recta)[0] == 6 and evaluar(cuadrado)[0] == 4, "posición")
    return pruebas, iguales, evaluar(familias[3])[:2], evaluar(familias[4])[:2]


def verificar_cruces(cambio):
    # Dos partes pequeñas en las que todas las coincidencias en 5 cruzan partes.
    recta = tuple((i, 0, 1) for i in range(4))
    otros = tuple((i, 25, 1) for i in range(4))
    puntos = recta+otros
    cargos = Counter()
    nulos = 0
    for q, v, grupos in clases(puntos):
        if q != 5:
            continue
        for g in grupos:
            a = tuple(i for i in g if i < len(recta))
            b = tuple(i for i in g if i >= len(recta))
            n = evaluar(parte(puntos, g))[0]
            interno = evaluar(parte(puntos, a))[0]+evaluar(parte(puntos, b))[0]
            exigir(n and not interno, "clases singulares")
            nulos += 1
            if cambio != "cruce":
                for i in b:
                    cargos[i] += 1
                    exigir(puntos[i][1] % q**v == 0, "evaluación de recta")
            exigir(len(g) <= 2*(interno+sum(cargos[i] > 0 for i in b)), "cruce", g)
    exigir(nulos == 8 and all(cargos[i] == orden(puntos[i][1], 5) for i in range(4, 8)),
           "cobro por punto")
    # (12). Comprueba la interpolación de reuniones sobre particiones no triviales.
    particiones = 0
    for mascara in range(1, 2**len(puntos)-1):
        a = tuple(p for i, p in enumerate(puntos) if mascara >> i & 1)
        b = tuple(p for i, p in enumerate(puntos) if not (mascara >> i & 1))
        na, da, _ = evaluar(a)
        nb, db, _ = evaluar(b)
        n, d, _ = evaluar(puntos)
        exigir(na+nb <= n and d <= da+db+1, "reunión", mascara)
        particiones += 1
    return nulos, sum(cargos.values()), particiones


def sitios_marcados(lista):
    marcas = defaultdict(set)
    for i, j, x in lista:
        marcas[x].update((i, j))
    return {x: tuple(sorted(m)) for x, m in sorted(marcas.items())}


def verificar_cobros(cambio):
    recibidas = invisibles = 0
    for visitas in ((3, 4, 5), (3, 5, 7), (3, 4, 8)):
        _, lista, _, puntos = configuracion(visitas)
        n = evaluar(puntos)[0]
        ficha = list(clases(puntos))
        grandes = {q for q, _, gs in ficha if any(2*evaluar(parte(puntos, g))[0] >= n for g in gs)}
        # También se cobran dos visitantes que comparten un sitio de ancla.
        parejas = [par for sitios in sitios_marcados(lista).values()
                   for par in combinations(sitios, 2)]
        exigir(len(parejas) == len(set(parejas)), "repetición de una pareja")
        for i, j in parejas:
            g = contenido(puntos[i], puntos[j])
            f = factores(g)
            visibles = Counter(q for q, _, gs in ficha if any(i in a and j in a for a in gs))
            invisibles += sum((f-visibles).values())
            propios = set() if cambio == "carta" else set(factores(puntos[i][2]))
            resto = {q: v for q, v in f.items() if q not in grandes | propios}
            cobrado = Counter(q for q, _, gs in ficha if q not in grandes | propios
                              and any(i in a and j in a and 2*evaluar(parte(puntos, a))[0] < n
                                      for a in gs))
            exigir(cobrado == resto, "carta", i, j, g, resto, cobrado)
            exigir(prod(q**v for q, v in f.items()) == g, "factorización")
            recibidas += sum(cobrado.values())
    exigir(invisibles and recibidas, "ambas cartas")
    return recibidas, invisibles


def verificar_flechas(cambio):
    # Dos posibilidades. Todas las rectas coinciden o la solución es adicional.
    _, lista, _, dual = configuracion((3, 4, 8))
    marcas = sitios_marcados(lista)
    flechas = {}
    for x, sitios in marcas.items():
        for i, j in zip(sitios, sitios[1:]+sitios[:1]):
            exigir((i, j) not in flechas, "flecha repetida")
            flechas[i, j] = x
    n = len(dual)
    visitas = 0
    for i in range(n):
        cuenta = 0
        for j in range(n):
            if i == j:
                continue
            destinos = [k for k in range(n) if (i, k) in flechas and (j, k) in flechas
                        and flechas[i, k] != flechas[j, k]]
            cuenta += len(destinos)
        por_destino = sum(sum(k in sitio for sitio in marcas.values())-1
                          for j, k in flechas if j == i)
        exigir(cuenta == por_destino, "doble cuenta")
        visitas += cuenta
    pruebas = 0
    for puntos in (((0, 0, 1),)*n, dual):
        for mascara in range(1, 2**n):
            origenes = {i for i in range(n) if mascara >> i & 1}
            recibidas = Counter(j for i, j in flechas if i in origenes)
            b = max(Counter(puntos[i] for i in origenes).values())
            if cambio == "repetidas":
                b = 0
            for limite in range(1, max(recibidas.values())+1):
                nuevas = Counter(puntos[j] for j in range(n)
                                 if j not in origenes and recibidas[j] >= limite)
                for g in nuevas.values():
                    exigir(g*(limite-b) <= len(origenes), "repetidas", mascara, limite, g, b)
                    pruebas += 1
    return visitas, pruebas


def verificar_rectas(cambio):
    # G = X(Y+2X)+13Z², T = Y+2X en el primo 13.
    sitios = tuple(range(2, 100, 13))
    raices = []
    for x in sitios:
        valor = 2+x if cambio == "infinito" else 2-x
        exigir(valor % 13 == 0, "infinito", x)
        if not valor:
            raices.append(x)
    exigir(raices == [2], "raíz entera", raices)
    # Orden en (36) con y sin el factor prohibido de (34).
    r = 5
    q = 13
    j = 2*r+1
    cota = sum(l//2 for l in range(j))
    mediciones = []
    for prohibido in (False, True):
        if prohibido:
            # G = XY - 13Z², T = Y divide a G reducido.
            puntos = [(t*t, 13, t) for t in range(1, j+1)]
            exigir(all(x*y == 13*z*z and y % q == 0 for x, y, z in puntos), "factor")
            base = [(a, b) for a, b in product(range(r+1), repeat=2) if a*b == 0]
        else:
            # G = Y² - XZ, T = Y-X no divide a G reducido.
            valores = [q*(h//2)+(h % 2) for h in range(j)]
            puntos = [(t*t, t, 1) for t in valores]
            exigir(all(y*y == x*z and (y-x) % q == 0 for x, y, z in puntos), "recta")
            base = [(a, b) for a, b in product(range(r+1), range(2)) if a+b <= r]
        exigir(len(base) == len(puntos), "base sobre curva")
        delta = determinante([[x**a*y**b*z**(r-a-b) for a, b in base] for x, y, z in puntos])
        valor = orden(delta, q)
        mediciones.append(valor)
        if not prohibido or cambio == "factor":
            exigir(valor >= cota, "factor", valor, cota)
    exigir(mediciones == [25, 15], "valoraciones")
    return len(sitios), cota, tuple(mediciones)


def verificar_compresion(cambio):
    etiquetas, lista, datos, _ = configuracion((3, 4, 8))
    revisados = recuento_sitios = 0
    for q in range(2, min(PRIMOS)):
        totales = Counter()
        for z in range(1, q+1):
            n = 1+(M-z)//q
            for i, k in enumerate(etiquetas):
                p = PRIMOS[k]
                inicio = 1+(INICIOS[k]-z)*pow(q, -1, p) % p
                indices = [t for t, x in enumerate(FILAS[k]) if (x-z) % q == 0]
                esperados = [1+(FILAS[k][t]-z)//q for t in indices]
                exigir(esperados == list(range(inicio, n+1, p)), "clase comprimida")
                exigir(abs(q*len(indices)-len(FILAS[k])) < q, "longitud comprimida")
                totales[i] += len(indices)
                u, v, d = datos[i]
                for h, t in enumerate(indices):
                    pendiente = v if cambio == "compresion" else q*v
                    estimado = F(u+indices[0]*v+pendiente*h, d)
                    exigir(estimado == F(u+v*t, d), "compresion", q, z, i, t)
                    revisados += 1
            marcas = [x for x in sitios_marcados(lista) if (x-z) % q == 0]
            recuento_sitios += len(marcas)
        exigir(all(totales[i] == len(FILAS[k]) for i, k in enumerate(etiquetas)),
               "masa al comprimir", q)
    exigir(recuento_sitios == len(sitios_marcados(lista))*(min(PRIMOS)-2), "sitios al comprimir")
    return revisados, recuento_sitios


def verificar_margenes(cambio):
    eps = F(1, 100)
    a, b = F(4, 7), F(3, 5)
    umbral = F(19, 50)
    exponente = b-a+3*eps+eps*(1+eps)+b*(1+3*eps)/2
    exigir(exponente < umbral < 1-b-eps/4, "exponentes", exponente)
    rondas = 80 if cambio == "rondas" else 100
    aumento = 2*(1-b)+rondas*eps/4
    exigir(aumento > 1, "rondas", rondas, aumento)
    for altura in (1, 10, 10**100):
        b0 = 2*altura+1
        theta = eps/(7*b0)
        sigma = 3*theta
        exigir(b0*sigma < eps and (1+2*theta)*(1-sigma) < 1, "lista", altura)
    for d in range(1, 1001):
        j = (4*d+1)*(4*d+2)//2
        k = (3*d+1)*(3*d+2)//2
        exigir(9*(j-k) <= 7*k, "altura de la curva", d)
    for u in (F(59, 100), F(5999, 10000), F(3, 5)-F(1, 10**30)):
        xi = min(F(1, 1000), (3-5*u)/4)
        exigir(2*xi < 3-5*u and xi+xi/4 < eps/2, "multiplicidad")
        grupos = (xi.denominator+xi.numerator-1)//xi.numerator
        if cambio == "consecutivas":
            grupos //= 2
        exigir(2*(1-u)+grupos*xi/4 > 1, "consecutivas", grupos, xi)
    return str(umbral-exponente), str(1-b-eps/4-umbral), str(aumento)


PRUEBAS = {
    "denominador": verificar_contactos, "sitio": verificar_contactos,
    "potencias": verificar_menores, "cruce": verificar_cruces,
    "carta": verificar_cobros, "repetidas": verificar_flechas,
    "infinito": verificar_rectas, "factor": verificar_rectas,
    "rondas": verificar_margenes, "consecutivas": verificar_margenes,
    "compresion": verificar_compresion,
}


def principal():
    lector = ArgumentParser()
    lector.add_argument("--self-test", action="store_true")
    opciones = lector.parse_args()
    base = [fn("") for fn in dict.fromkeys(PRUEBAS.values())]
    if not opciones.self_test:
        print("CONTROL_OK", *base)
        return 0
    rechazadas = []
    for nombre, fn in PRUEBAS.items():
        try:
            fn(nombre)
        except Desacuerdo as error:
            exigir(error.args[0] == nombre, "causa distinta", nombre, error.args)
            rechazadas.append(nombre)
        else:
            raise RuntimeError(f"No se detectó el cambio en {nombre}")
    print("VIOLATION:", ", ".join(rechazadas))
    return 10


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Desacuerdo as error:
        print("VIOLATION:", *error.args)
        raise SystemExit(10) from error
