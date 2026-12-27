"""R156. Controles exactos del producto, las clases completas y ambos ajustes.

Los diez puntos activos, n y w se toman del ejemplo de R147. Se eligen
directamente las clases de prueba. En estos tamaños también se permiten
limpiezas individuales con R, como en B-151. No se simula el régimen límite.
"""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
import sys


def exigir(ok, *datos):
    if not ok:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


X = (-349241, -349211, -349187, -349121, -349529)
Y = (2018, 2048, 2036, 2102, 1814)
ACTIVOS = set(X + Y)
GRUPOS = {
    117427: (184351, 191027, 234733, 234931),
    117437: (196477, 207367, 235009, 235349),
}
TIPOS = (1, -1, 2, -2)


def brazo(ell, c, p):
    paso = p if c > 0 else -p
    return (p, c*ell-paso, c*ell-2*paso)


def acoplar():
    # Dos posibilidades por brazo, con colisiones reales de paso entre signos.
    # La última selección puede faltar. Su masa la limita el mínimo común.
    b = F(1, 20)
    total = perdidos = 0
    tamanos = set()
    for ell, pasos in GRUPOS.items():
        listas = []
        for j, c in enumerate(TIPOS):
            alternativas = [brazo(ell, c, pasos[j]), brazo(ell, c, pasos[j ^ 1])]
            listas.append(dict(zip(alternativas, (F(j+1, 120), F(5, 120)))))
        x = -331177 if ell == 117427 else -326095
        minima = min(F(1, 18), *(sum(t.values()) for t in listas))
        exigir(minima == b, "mínimo")
        listas = [{k: b*v/sum(t.values()) for k, v in t.items()} for t in listas]
        listas.append({(x, x+ell): b*F(2, 3), (): b/3})
        recibidos = [Counter() for _ in listas]
        pesos = Counter()
        for seleccion in product(*listas):
            peso = b * prod(t[a]/b for t, a in zip(listas, seleccion))
            vs = (ell,) + sum(seleccion, ())
            for salidas, arista in zip(recibidos, seleccion):
                salidas[arista] += peso
            total += 1
            if len(set(vs)) != len(vs):
                perdidos += 1
                continue
            pesos[tuple(sorted(vs))] += peso
            tamanos.add(len(vs))
        exigir(recibidos == listas, "marginales")
        # Se evita la colisión del par de signos si ambos escogen su primera
        # opción o ambos su segunda. Calcular también el valor tras la purga.
        sin_choque = prod(
            sum(v*w for a, v in listas[i].items() for c, w in listas[i+1].items()
                if a[0] != c[0])/b**2 for i in (0, 2))
        valor = sum((9 + int(len(g) == 15))*w for g, w in pesos.items())
        exigir(sum(pesos.values()) == b*sin_choque, "masa acoplada")
        exigir(valor == b*(9 + F(2, 3))*sin_choque, "valor tras colisiones")
        exigir(sum(len(g)*w for g, w in pesos.items()) == b*(13+F(4, 3))*sin_choque,
               "incidencias sin repetir el paso adicional")
    exigir(tamanos == {13, 15}, "rangos")
    return total, perdidos


def recortes():
    # Integrar los segmentos de (8) por los puntos de corte en v. Se usan
    # unidades de 1/12 para las posiciones, y 1 para el parámetro v.
    casos = 0
    for e in [F(0)] + [F(1, 108)-F(1, 108*j) for j in (2, 5, 100, 10**6, 10**20)]:
        sigma = (F(1, 108)-e)/2
        delta = sigma/10
        masa = 0
        for i, coef in ((0, 2), (5, 1)):
            cortes = {0, 1, 12*delta, 1-12*delta, F(1, 4)-12*delta, F(1, 4)+12*delta}
            formas = ((i-6, 2), (i-4, 3))
            for a, b in formas:
                for punto, signo in product((-6, 0, 6), (-1, 1)):
                    v = (punto+signo*24*delta-a)/b
                    if 0 < v < 1:
                        cortes.add(v)
            cortes = sorted(cortes)
            for u, v in zip(cortes, cortes[1:]):
                medio = F(u+v, 2)
                if min(medio, 1-medio, abs(medio-F(1, 4))) < 12*delta:
                    continue
                if any(abs(a+b*medio-punto) < 24*delta
                       for (a, b), punto in product(formas, (-6, 0, 6))):
                    continue
                masa += 2*coef*e*(v-u)/12
        exigir(masa == e*(F(1, 2)-28*delta), "masa de V")
        largo = F(1, 12)-4*delta
        valor = 2*(F(1, 4)-delta/25)+largo/18+masa
        exigir(valor > F(1, 2)+e+3*sigma/4, "margen de valor")
        exigir((2*largo/3+4*delta/400)/12 < F(1, 216), "capacidad de paso")
        casos += 1
    return casos


def redondeo():
    # Enumerar marcas. Las monedas de los vértices se integran condicionalmente.
    # Hay una arista unitaria y dos copias con el mismo conjunto de vértices.
    aristas = [frozenset(a) for a in ((0,), (0, 1, 2), (1, 3, 4),
               (0, *range(5, 17)), (0, 1, *range(17, 30)), (0, 1, 2))]
    pesos = [F(1, j) for j in (5, 7, 5, 6, 8, 12)]
    valores = (1, 2, 2, 9, 10, 2)
    theta = F(1, 40)
    s = 1-theta
    idx = range(len(aristas))
    vs = set().union(*aristas)
    prob = [theta*w for w in pesos]
    monedas = {v: s/prod(1-prob[i] for i in idx if v in aristas[i]) for v in vs}
    exigir(max(monedas.values()) <= 1, "monedas")
    pruebas = {frozenset((v,)) for v in vs}
    pruebas.update(a | b for a, b in product(aristas, repeat=2))
    libres = Counter()
    ganancia = 0
    for marcas in product((False, True), repeat=len(aristas)):
        masa = prod(p if m else 1-p for m, p in zip(marcas, prob))
        usadas = [i for i in idx if marcas[i]]
        tocados = set().union(*(aristas[i] for i in usadas))
        ganancia += masa*sum(valores[i] for i in usadas if all(
            i == j or aristas[i].isdisjoint(aristas[j]) for j in usadas))
        for A in pruebas:
            if A.isdisjoint(tocados):
                libres[A] += masa
    valor = sum(v*w for v, w in zip(valores, pesos))
    exigir(ganancia >= theta*(1-15*theta)*valor, "valor aislado")
    for A in pruebas:
        exacta = libres[A] * prod(monedas[v] for v in A)
        prevista = s**len(A) * prod((1-p)**(1-len(a & A))
                                    for p, a in zip(prob, aristas) if a & A)
        exigir(exacta == prevista, "supervivencia", sorted(A))
        if A in aristas:
            exigir(s**(1-len(A))*exacta >= s, "multiplicador por tamaño")
            if len(A) in (13, 15):
                exigir(exacta/s**2 < s, "contraste con el rango tres")
    return len(pruebas)


def primos(n):
    tabla = bytearray(b"\x01")*(n+1)
    for p in range(2, isqrt(n)+1):
        if tabla[p]:
            tabla[p*p::p] = bytes(len(range(p*p, n+1, p)))
    return {p for p in range(2, n+1) if tabla[p]}


def comprobar_altos(H, altos):
    # Un primo alto es impar, por lo que toda pareja tiene un extremo par.
    posibles = {(min(x, y), max(x, y), abs(y-x))
                for x in H if x % 2 == 0 for y in H if abs(y-x) in altos}
    ciclos = {(X[i], Y[j], Y[j]-X[i]) for i in range(4) for j in range(4)
              if i//2 == j//2}
    adicional = (X[-1], Y[-1], Y[-1]-X[-1])
    exigir(posibles == ciclos | {adicional, (X[0], Y[3], 351343)}, "aristas altas")
    maximo = 0
    for k in range(1, len(posibles)+1):
        for familia in combinations(posibles, k):
            if (len({x for a, b, p in familia for x in (a, b)}) == 2*k
                    and len({p for a, b, p in familia}) == k):
                maximo = max(maximo, k)
    carga = Counter()
    colores = Counter()
    for x, z, p in ciclos | {adicional}:
        peso = 2 if (x, z, p) == adicional else 1
        carga[x] += peso
        carga[z] += peso
        colores[p] += peso
    exigir(carga == {x: 2 for x in ACTIVOS} and max(colores.values()) == 2, "cargas")
    exigir(2*len(altos)-sum(colores.values()) == 2*len(H-ACTIVOS), "aislados")
    exigir(maximo == 4 and len(altos)+maximo == len(H)-1, "óptimo entero")
    return len(H), len(altos)+maximo


def ensayo(n, y, trampa):
    D, w = n//2, 160
    lo, hi = 1-D, n-D
    ps = primos(n)
    altos = {p for p in ps if p > D}
    R = {p for p in ps if n+4*w < 4*p and 2*p < n-60*w}
    U = {p for p in ps if n+3600 < 6*p and 4*p < n-2400 and abs(16*p-3*n) >= 9600}
    CR = {s*p for p in R for s in (-1, 1)}
    CU = {s*p for p in U for s in TIPOS}
    veto = ACTIVOS | CR

    def fila(p, a):
        return range(lo + (a-lo) % p, hi+1, p)

    exigir(veto.isdisjoint(CU) and set(GRUPOS) | {117389} <= U, "reservas")
    ordinarios = {p for p in ps if y < p <= D and p not in R}
    clases = {p: next(a for a in range(17) if all((t-a) % p for t in ACTIVOS))
              for p in ordinarios}
    clases[117389] = 3
    # Calcular supervivientes antes y después de retirar todas las clases de U.
    vivos = set(range(lo, hi+1))
    for p in ordinarios-U:
        vivos.difference_update(fila(p, clases[p]))
    antes = vivos.copy()
    for p in U:
        antes.difference_update(fila(p, clases.pop(p)))
    exigir(ACTIVOS <= antes and 0 not in vivos, "ordinarios")
    exigir((vivos-antes)-CU == {3, 234781}, "reapariciones")
    B = vivos-veto-CU
    completos = {p for p in R if p in vivos and -p in vivos}
    exigir(3 in B and 234781 in completos and 234781 not in antes, "deshacer")
    r1 = min(p for p in completos if 28*n < 100*p < 29*n)
    r2 = min(p for p in completos if 40*n < 100*p < 41*n)
    quinto = 311951
    libres = completos-{r1, r2, quinto}
    exigir(quinto in completos and -275184+5*117427 == quinto, "quinto salto")
    lisos = set(range(1, hi+1))
    for p in ps:
        if p > y:
            lisos.difference_update(range(p, hi+1, p))
    lisos = {t for t in B if abs(t) in lisos}
    tomados = set()

    def pareja(p, x, z):
        exigir(abs(x-z) == p and {x, z} <= lisos and tomados.isdisjoint((x, z)),
               "pareja", p, x, z)
        exigir(p not in clases, "paso repetido", p)
        impactos = set(fila(p, x))
        if trampa and p == 117427:
            exigir(impactos & veto == {quinto}, "testigo")
            impactos.remove(quinto)  # Defecto plantado en el filtro.
        exigir(impactos.isdisjoint(veto), "protegidos", p)
        tomados.update((x, z))
        clases[p] = x % p

    for ell, pasos in GRUPOS.items():
        exigir(set(fila(ell, 0)) == {0} | {c*ell for c in TIPOS}, "múltiplos")
        for c, p in zip(TIPOS, pasos):
            libres.remove(p)
            pareja(*brazo(ell, c, p))
            exigir(c*ell in fila(p, clases[p]), "impacto perdido")
    x = -275184 if trampa else -331177
    pareja(117427, x, x+117427)
    exigir(3 not in tomados and veto.isdisjoint(fila(117437, 3)), "pendiente")
    clases[117437] = 3
    tomados.add(3)
    for ell in U-GRUPOS.keys():
        clases[ell] = 0
    exigir(len(tomados) == 19, "valor de los dos grupos")

    # En la prueba finita se completa el resto con el procedimiento de B-151.
    pares = sorted((t for t in lisos-tomados if t%2 == 0), key=lambda t: (abs(t), t))
    impares = sorted((t for t in lisos-tomados if t%2), key=lambda t: (-abs(t), t))
    for x in impares:
        for i in range(bisect_left(pares, n//4-abs(x), key=abs), len(pares)):
            z = pares[i]
            p = abs(z-x)
            if p in libres and veto.isdisjoint(fila(p, x)):
                pareja(p, x, z)
                libres.remove(p)
                pares.pop(i)
                break
    M = len(R & clases.keys())
    sobrantes = sorted(libres, reverse=True)
    for t in sorted(B-tomados):
        for i in range(len(sobrantes)-1, -1, -1):
            p = sobrantes[i]
            if veto.isdisjoint(fila(p, t)):
                clases[p] = t % p
                sobrantes.pop(i)
                break
        else:
            exigir(False, "agotamiento")
    usados = R & clases.keys()
    exigir(len(usados) == M+len(B-tomados) and len(B) == 2*M+3+len(B-tomados),
           "contabilidad")
    f = len(altos)-5-2*len(usados)
    impar = f%2
    k = (f-3*impar)//2
    exigir(1 <= k <= len(sobrantes)+1, "paridad", f)
    soltar = {quinto} | set(sobrantes[:k-1])
    for p in R-usados:
        clases[p] = int(p in soltar)
    if impar:
        clases[r1], clases[r2] = r2 % r1, 1
    H = ACTIVOS | {s*p for p in soltar | usados for s in (1, -1)}
    if impar:
        H.update((r1, -r1, -r2))
    exigir(len(H) == len(altos)+5 and quinto in H, "tamaño")
    exigir(set(clases) == {p for p in ps if y < p <= D}, "dominio")
    # Volver a cribar desde cero en [1,n], incluido el cambio de cada corte.
    for signo in (1, -1):
        cubiertos = bytearray(n+1)
        for p, a in clases.items():
            a = signo if p in soltar else a
            b = (D+a) % p or p
            cubiertos[b::p] = b"\x01" * len(range(b, n+1, p))
        reales = {j-D for j in range(1, n+1) if not cubiertos[j]}
        exigir(reales == H, "lista al quinto salto", n, sorted(reales ^ H)[:4])
        for p in sorted((p for p in ps if 2 < p <= y), reverse=True):
            exigir(all(t % p for t in reales), "coprimalidad", p)
            reales.difference_update(fila(p, 0))
            exigir(reales == H, "corte", p)
    Fh, Ih = comprobar_altos(H, altos)
    return (n, len(B), len(completos), M, len(B-tomados), f, Fh, Ih)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    cortes, leyes = recortes(), redondeo()
    casos, colisiones = acoplar()
    ensayos = [ensayo(n, y, len(sys.argv) > 1)
               for n, y in ((700701, 23), (700702, F(47, 2)))]
    exigir({r[5] % 2 for r in ensayos} == {0, 1}, "ajustes")
    print(f"CONTROL_OK cortes={cortes} leyes={leyes} productos={casos} colisiones={colisiones} ensayos={ensayos}")
