"""B-239. Pruebas aritméticas de la lectura independiente, sin importar el paquete."""

import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, prod


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


P = 4**7
N = 4**19
K = N // P**2
S = tuple(p for p in range(P + 1, 3 * P // 2 + 1)
          if all(p % j for j in range(2, isqrt(p) + 1)))
TAU = 10**10


def potencias():
    """Márgenes afines, incluido el borde beta = 0 donde procede."""
    e_inf = sum(F(1, factorial(j)) for j in range(7))
    e_sup = e_inf + F(8, 7*factorial(7))
    exigir(F(11, 30) < 1/e_sup < 1/e_inf < F(37, 100), "dominio de u")
    a = F(1, 50)
    rect = 4 * (4 - 3*a) - 6 - 4 * (1 + a)
    incid = max(F(3, 2) * (3 + a), 4 + 2*a) - 2*(1 - a)
    exigir(rect > max(5 + a, 3 + incid), "energía", rect, incid)
    minimos = []
    for u, t in product((F(11, 30), F(37, 100)), (0, F(1, 1000))):
        k, d = 1 - 2*u, (3*u - 1)/2
        b, q, B = d*t, F(6, 5)*d, k + d
        A, L, R = d + b, B - 3*b, u - q/2 - 8*b
        V, H, F0 = (1 - a)*A, d/2 - 8*b, 2*B + 12*b
        margen = {
            "poda del grado": u/2 - d - 3*b/2,
            "centro local": (u - q)/2 - A,
            "cercanía": 1 - (2*u + 2*A),
            "resto de (10)": 1 - u - F(39, 100) - u/2,
            "completar filas": 2*u - 3*b - F0,
            "bloques (12)": R - B - b,
            "descarte (12)": B - (u - (d+q)/2 + 5*b/2) - 2*b,
            "progresiones": k - q,
            "grandes (15)": L - (k + V) - 8*b,
            "pequeños (15)": L/2 - q - A - V/2 - 8*b,
            "altura": H,
            "rectas (16)": L - H - u/2 - 6*b,
            "anclajes (18)": k + 4*u - (u + 2*F0),
            "ventanas (20)": 4*u - 19*b - (20*b + 2*F0),
            "altura (21)": d - 23*b,
            "elección final": 3*u - 12*b - (u + 4*40*b),
        }
        exigir(min(margen.values()) > 0, u, b, margen)
        exigir(H + (k - L)/2 == -F(13, 2)*b, "direcciones de (16)")
        exigir(F0/2 - (B + 2*b) == 4*b, "error de (10)")
        minimos.append(str(min(margen.values())))
    return str(rect - 3 - incid), minimos


def rectangulo():
    # Umbral finito 2. El grado respeta la condición d² ≤ 4s.
    A = (16411, 16417, 16421, 16553, 17291, 17573, 17581, 17957,
         18307, 18427, 18587, 19051, 19309, 19433, 19541)
    r0 = 16421
    exigir(set(A) <= set(S) and len(A)**2 <= 4*len(S), "grado del ejemplo")
    grupos = {}
    X = {}
    for r in A:
        g = defaultdict(list)
        for p, q in combinations(A, 2):
            if r not in (p, q):
                g[p*q % r].append(p*q)
        grupos[r] = {m: xs for m, xs in g.items() if len(xs) >= 2}
        X[r] = {x for xs in grupos[r].values() for x in xs}
    # Orden y multiplicidad de (5) para un r0 fijo.
    encontrados = {}
    for r, s in permutations(sorted(set(A) - {r0}), 2):
        comun = X[r] & X[s] & X[r0]
        for x, y, z, w in permutations(comun, 4):
            if len({2*m // P**2 for m in (x, y, z, w)}) != 1:
                continue
            if (x-y) % r or (z-w) % r or (x-z) % s or (y-w) % s:
                continue
            exigir(x + w == y + z, "suma entera", x, y, z, w)
            exigir((x, y, z, w) not in encontrados, "testigo múltiple", r, s)
            encontrados[x, y, z, w] = (r, s)
    exigir(encontrados.get((315351203, 308950913, 340272209, 333871919))
           == (16411, 16417), "rectángulo de la banda")

    C = tuple(p % r0 for p in A if p != r0)
    Y = tuple(sorted(grupos[r0]))
    planos = [(p, -q % r0, -z % r0) for p, q, z in product(C, C, Y)]
    puntos = list(product(C, C, Y))
    m = len(puntos)
    exigir(m == len(set(planos)) == len(set(puntos)) <= r0**2, "cardinal")
    # Rectas de la carta dual. Se normaliza la primera coordenada no nula.
    inverso = [0] + [pow(x, -1, r0) for x in range(1, r0)]
    k = 1
    for i, (x, y, z) in enumerate(planos):
        direcciones = Counter()
        for u, v, w in planos[i+1:]:
            a, b, c = (x-u) % r0, (y-v) % r0, (z-w) % r0
            h = inverso[a or b or c]
            direcciones[a*h % r0, b*h % r0, c*h % r0] += 1
        k = max(k, 1 + max(direcciones.values(), default=0))
    exigir(k == max(len(C), len(Y)), "haz de planos", k)

    inc = sum((a*x + b*y + z + c) % r0 == 0
              for a, b, c in planos for x, y, z in puntos)
    E = sum((x+y-z) % r0 in Y for x, y, z in product(Y, repeat=3))
    EZ = sum(x+y-z in X[r0] for x, y, z in product(X[r0], repeat=3))
    h = min(len(xs) for xs in grupos[r0].values())
    exigir(len(encontrados) <= EZ <= len(A)**3 * E, "elevaciones", E, EZ)
    # Primero representaciones con orientación única, después sin restricciones.
    orientadas = Counter((x+y) % r0 for x in X[r0] for y in Y)
    completas = Counter((a*b+c) % r0 for a, b, c in puntos)
    exigir(h*h*E <= sum(t*t for t in orientadas.values()) <= inc
           == sum(t*t for t in completas.values()), "incidencias", inc)
    return len(encontrados), EZ, E, m, k, inc


def origen(e, clases, tau=0):
    p, q = e
    z = ((clases[p]+tau)*q*pow(q, -1, p) + (clases[q]+tau)*p*pow(p, -1, q))
    return 1 + (z-1) % (p*q)


def clases_y_marcas(etiquetas):
    """Una clase para todo S. Se toman todas las marcas de los sitios indicados."""
    clases = {}
    for y, L in etiquetas.items():
        exigir(N <= 2*y and 4*y <= 3*N and L <= set(S), "sitio", y)
        exigir(3 <= len(L) and len(L)**2 <= 4*len(S), "recorte", y)
        exigir(all(abs(p-q) > 648 for p, q in combinations(L, 2)), "separación", y)
        for p in L:
            exigir(clases.setdefault(p, y % p) == y % p, "clases", y, p)
    for p in S:
        if p not in clases:
            evitar = {y % p for y in etiquetas}
            clases[p] = next(j for j in range(len(evitar)+1) if j not in evitar)
    marcas = defaultdict(dict)
    for y, L in etiquetas.items():
        sitios = {p for p in S if y % p == clases[p]}
        exigir(sitios == L, "grado real", y, sitios)
        for e in combinations(sorted(sitios), 2):
            for r in sitios.difference(e):
                exigir(r not in marcas[e], "repetición de terna")
                marcas[e][r] = y
    return clases, marcas


def ventanas(M, y, M2, y2):
    """Intersecciones disjuntas en tau, una por índice común."""
    for t in range(K):
        inicio = max(0, t*M - y + 1, t*M2 - y2 + 1)
        fin = min(N//4, (t+1)*M - y, (t+1)*M2 - y2)
        if inicio <= fin:
            yield inicio, fin, t


def auxiliar():
    # Tres marcas en un sitio y dos en otro. Todos comparten el auxiliar s.
    r, s = 16411, 17077
    y, z = 137603067677, 180481416668
    L = {y: {r, s, 17729, 18379, 19577, 22787, 21523, 24469},
         z: {r, s, 17783, 24043, 21599, 22453}}
    _, marcas = clases_y_marcas(L)
    gamma = {prod(e): rs[r] for e, rs in marcas.items()
             if r in rs and prod(e) % r == 886 and prod(e) // P**2 == 1}
    por_sitio = Counter(gamma.values())
    por_indice = Counter((x, (x-1)//m) for m, x in gamma.items())
    E = {p: {m for m, x in gamma.items() if p in L[x]} for p in L[y] | L[z] if p != r}
    exigir(E[s] == set(gamma) and L[y] & L[z] == {r, s}, "auxiliar común")
    exigir(por_sitio == {y: 3, z: 2} and max(por_indice.values()) == 1,
           "etapas de la multiplicidad", por_sitio, por_indice)
    exigir(max(len(a & b) for a, b in combinations(E.values(), 2)) == 3,
           "intersección en un sitio")
    coincidencias = 0
    for m, l in combinations(gamma, 2):
        x, w = gamma[m], gamma[l]
        for lo, hi, t in ventanas(m, x, l, w):
            exigir((x-w) % (r*s) == 0 and x != w, "progresión común")
            exigir((x+lo-1)//m == (w+hi-1)//l == t, "ventana")
            coincidencias += hi-lo+1
    exigir(coincidencias > 0, "sin coincidencia auxiliar")
    return sorted(por_sitio.values()), len(por_indice), coincidencias


# En cada fila se dan primero la raíz y luego la segunda marca de una lista.
# Sitios tras sumar TAU. Las dos primeras listas de cada grupo adaptan B-232.
GRUPOS = {
    16411: (
        (((19051, 21067), 192646792502), ((18433, 19763), 174859877851)),
        (((18947, 22481), 204454835222), ((18839, 22751), 205730938171)),
        (((17207, 18043), 149023728742), ((17579, 22469), 189591655098)),
    ),
    16603: (
        (((17341, 22549), 195511137034), ((18433, 19763), 182145705431)),
        (((17389, 23869), 207529052554), ((18839, 22751), 214303059951)),
        (((17291, 24137), 208676519090), ((18307, 19489), 178392580678)),
    ),
}


def preparar():
    L = {y-TAU: {r, *e} for r, listas in GRUPOS.items() for lista in listas
         for e, y in lista}
    # Un tercer anclaje en las filas repetidas, con índices ahora distintos.
    L[161016805449-TAU] = {16421, 18433, 19763}
    L[211302817328-TAU] = {16421, 18839, 22751}
    exigir(len(L) == 14, "sitio repetido")
    return clases_y_marcas(L)


def anclajes(clases, marcas):
    # Expansión de (18) mediante las reducciones modulares de los orígenes nuevos.
    por_ancla = Counter()
    por_filas = Counter()
    coinciden = Counter()
    for e, filas in marcas.items():
        M = prod(e)
        for r, y in filas.items():
            t = (y-1)//M
            exigir(y == origen(e, clases) + t*M, "origen primitivo")
            for s, w in filas.items():
                v = (clases[s]-y) * pow(M, -1, s) % s
                signo = v if 2*v < s else v-s
                exigir(signo == (w-1)//M - t, "signo del anclaje")
                por_ancla[r, s, signo] += 1
            for f, segundas in marcas.items():
                if r in segundas:
                    otro = segundas[r]
                    por_filas[e, f, t-(otro-1)//prod(f)] += 1
                    if (y+TAU-1)//M == (otro+TAU-1)//prod(f):
                        coinciden[e, f] += 1
    a = sum(v*v for v in por_ancla.values())
    exigir(a == sum(v*v for v in por_filas.values()), "energía (18)")
    # Todas las traslaciones, sin muestrear. Los intervalos se suman por diferencia.
    cuenta = total = 0
    for e, f in combinations(marcas, 2):
        rs = sorted(marcas[e].keys() & marcas[f].keys())
        if not rs:
            continue
        M, m = prod(e), prod(f)
        z, w = origen(e, clases), origen(f, clases)
        j = (z+TAU-1)//M
        k = (w+TAU-1)//m
        exigir(coinciden[e, f] == por_filas[e, f, k-j], "signo del traslado")
        duraciones = {}
        for r in rs:
            y, x = marcas[e][r], marcas[f][r]
            d = (y-1)//M - (x-1)//m
            intervalos = list(ventanas(M, y, m, x))
            longitud = sum(hi-lo+1 for lo, hi, _ in intervalos)
            exigir(longitud * abs(M-m) <= 2*M*m + abs(M-m), "anchura (13)")
            exigir(duraciones.setdefault(d, longitud) == longitud, "misma diferencia")
            for lo, hi, t in intervalos:
                for tau in {lo, hi}:
                    exigir(t == (y+tau-1)//M == (x+tau-1)//m, "índices comunes")
                    exigir((w+tau-1)//m - (z+tau-1)//M == d, "piso del origen")
                    exigir(y+tau == origen(e, clases, tau) + t*M, "origen trasladado")
                cuenta += 1
        # Segundo método. Se parte el dominio donde cambia alguno de los dos
        # cocientes y se vuelven a enfrentar directamente los sitios originales.
        fin = N//4 + 1
        cortes = sorted({0, fin} | set(range(M-z+1, fin, M))
                        | set(range(m-w+1, fin, m)))
        suma = 0
        for lo, hi in zip(cortes, cortes[1:]):
            c = sum((marcas[e][r]+lo-1)//M == (marcas[f][r]+lo-1)//m for r in rs)
            d = (w+lo-1)//m - (z+lo-1)//M
            exigir(c == por_filas[e, f, d], "multiplicidad anterior a la selección")
            suma += (hi-lo) * c*c
        exigir(suma == sum(h * por_filas[e, f, d]**2 for d, h in duraciones.items()),
               "dos cuentas del cuadrado", e, f)
        total += suma
    e, f = (18433, 19763), (18839, 22751)
    dis = {d: v for (i, j, d), v in por_filas.items() if (i, j) == (e, f)}
    exigir(len(dis) == 2 and coinciden[e, f] == 2 and sum(dis.values()) == 3,
           "terceros frente a coincidencias", dis)
    return (a, cuenta, total, sorted(dis.items())), coinciden


def alturas(r, listas, clases, marcas):
    grupos = [(i, e, y-TAU) for i, lista in enumerate(listas) for e, y in lista]
    minimos = {False: P**2, True: P**2}
    bajos = Counter()
    revisados = 0
    for (i, e, y), (j, f, x) in combinations(grupos, 2):
        M, m = prod(e), prod(f)
        cruce = i != j
        exigir(marcas[e][r] == y and marcas[f][r] == x, "sitio de origen")
        exigir(set(e).isdisjoint(f) and y != x, "sitios con r único")
        exigir(M // P**2 == m // P**2 == 1, "celda")
        exigir((M % r != m % r) == cruce, "residuos de las dos listas")
        eps = 1 if cruce else r
        h, nu = (M-m)//eps, (y-x)//r
        exigir(eps*h == M-m and r*nu == y-x, "cocientes")
        pendiente = F(y-x, M-m)
        v, w = pendiente.numerator, pendiente.denominator
        if cruce:
            exigir(v % r == 0 and v != 0, "numerador múltiplo del tercero")
        # Cortes finitos para explorar las dos cuentas de pendientes.
        H = 2**21 if cruce else 900
        U = 1 << (w.bit_length()-1)
        buenos = []
        presente = False
        for lo, hi, t in ventanas(M, y, m, x):
            salto = origen(e, clases, lo) - origen(f, clases, lo)
            k = salto//eps
            g = gcd(h, nu)
            exigir(salto == eps*k and eps*(t*h+k) == r*nu, "identidad de altura")
            exigir(gcd(h, k) == g > 0, "reducción entera")
            altura = max(w, abs(v-t*w))
            exigir(altura*g == max(abs(h), abs(k)), "altura primitiva")
            if lo <= TAU <= hi:
                presente = True
                minimos[cruce] = min(minimos[cruce], altura)
            if altura <= H:
                buenos.append(t)
                bajos[cruce] += hi-lo+1
                exigir(U <= H and abs(v) <= 2*K*U + H, "pendiente admisible")
            revisados += 1
        exigir(presente, "traslado de las seis filas")
        exigir(len(buenos) <= min(K, (2*H)//w + 1), "coste de los índices")
    exigir(all(bajos[i] > 0 for i in [True, False]), "umbrales sin ejemplos")
    return revisados, minimos[False], minimos[True], bajos[False], bajos[True]


def proyeccion(r, listas, clases, origen_intervalo):
    raices = [L[0] for L in listas]
    indices = {(y-1)//prod(e) for L in listas for e, y in L}
    exigir(len(indices) == 1, "índice de grupo", r)
    t = indices.pop()
    choques = []
    for theta in range(origen_intervalo, origen_intervalo + P):
        datos = {((p+theta)*(q+theta) % r,
                  (origen((p, q), clases, TAU) - t*theta*(p+q)) % r)
                 for (p, q), _ in raices}
        if len(datos) < len(listas):
            exigir(len(datos) == 1 and theta % r != 0, "fibra de raíces")
            choques.append(theta)
    exigir(len(choques) == 1, "dirección única", r, choques)
    theta = choques[0]
    otras = {(p+theta)*(q+theta) % r for (_, ((p, q), y)) in listas}
    exigir(len(otras) == len(listas), "sin segunda congruencia automática")
    return theta


def solapamiento(clases):
    """Las dos apariciones de la pareja oculta, a lo largo de todo el traslado."""
    familias = []
    direcciones = {}
    pares_raiz = set()
    cortes = {0, N//4+1}
    for r, listas in GRUPOS.items():
        # Ensayo separado. Designar primero las segundas marcas como raíces
        # de las dos primeras listas y solo después consultar la dirección.
        nuevas = [L[::-1] for L in listas[:2]]
        pares_raiz.add(tuple(sorted(prod(L[0][0]) for L in nuevas)))
        direcciones[r] = proyeccion(r, nuevas, clases, 0)
        filas = [(e, prod(e), y-TAU) for L in listas[:2] for e, y in L]
        for e, M, y in filas:
            z = origen(e, clases)
            cortes.update(range(M-z+1, N//4+1, M))
        # Método 1. Intersecar las ventanas de las cuatro filas y comprobar
        # las seis alturas directamente por las pendientes en cada índice.
        intervalos = {}
        for t in range(K):
            lo = max([0] + [t*M+1-y for _, M, y in filas])
            hi = min([N//4] + [(t+1)*M-y for _, M, y in filas])
            if lo > hi:
                continue
            altas = True
            for i, j in combinations(range(4), 2):
                _, M, y = filas[i]
                _, m, x = filas[j]
                f = F(y-x, M-m)
                w = f.denominator
                H = 900 if i//2 == j//2 else 2**21
                altas &= max(w, abs(f.numerator-t*w)) > H
            intervalos[t] = lo, hi, altas
        familias.append((r, filas, intervalos))
    exigir(pares_raiz == {(364291379, 428606089)}, "pareja de raíces fija")
    exigir(len(set(direcciones.values())) == 2, "direcciones de la pareja fija")
    a, b = [v for _, _, v in familias]
    dobles = [(max(l, x), min(h, y), o and p)
              for (l, h, o), (x, y, p) in product(a.values(), b.values())
              if max(l, x) <= min(h, y)]
    # Método 2. Partir por cambios de cualquiera de los ocho índices y
    # recalcular en cada tramo con el resto chino y la definición de (3).
    barrido = Counter()
    bordes = sorted(cortes)
    for lo, fin in zip(bordes, bordes[1:]):
        activos = []
        for r, filas, intervalos in familias:
            ts = {(y+lo-1)//M for _, M, y in filas}
            if len(ts) != 1:
                continue
            t = ts.pop()
            theta = direcciones[r]
            proy = {(origen(e, clases, lo) - t*theta*sum(e)) % r
                    for e, _, _ in filas[1::2]}
            exigir(len(proy) == 1, "segunda coordenada de las raíces nuevas")
            pasa = []
            for i, j in combinations(range(4), 2):
                e, M, y = filas[i]
                f, m, x = filas[j]
                eps, H = (r, 900) if i//2 == j//2 else (1, 2**21)
                h = (M-m)//eps
                k = (origen(e, clases, lo)-origen(f, clases, lo))//eps
                pasa.append(max(abs(h), abs(k)) > H*gcd(h, (y-x)//r))
            u, v, altas = intervalos[t]
            exigir(u <= lo < fin <= v+1 and all(pasa) == altas, "cuatro ventanas")
            activos.append(altas)
        if len(activos) == 2:
            barrido[all(activos)] += fin-lo
    comun = sum(h-l+1 for l, h, _ in dobles)
    alto = sum(h-l+1 for l, h, o in dobles if o)
    cantidades = [sum(h-l+1 for l, h, _ in vs.values()) for vs in (a, b)]
    exigir(comun == sum(barrido.values()) and alto == barrido[True], "dos barridos")
    exigir(0 < alto < comun == cantidades[1] < cantidades[0], "ventanas anidadas")
    altos = [(l, h) for l, h, o in dobles if o]
    return list(direcciones.values()), len(a), len(b), len(dobles), cantidades, comun, alto, altos


def candidatas(clases, marcas, coinciden):
    r1, r2 = sorted(GRUPOS)
    # Inicio alejado que sitúa múltiplos de r1 y r2 en posiciones diferentes.
    base = -2 + r1*((-5*pow(r1, -1, r2)) % r2) - 10**60*r1*r2
    salida, frecuencia, cuentas = [], Counter(), []
    filas = {prod(e): e for e in marcas}
    for r, listas in GRUPOS.items():
        cuentas.append(alturas(r, listas, clases, marcas))
        theta = proyeccion(r, listas, clases, 0)
        lejano = proyeccion(r, listas, clases, base)
        sitio_cero = (-base) % r
        exigir(sitio_cero == (2 if r == r1 else 7)
               and lejano == base + sitio_cero + theta, "intervalo lejano", r)
        for L, M in combinations(listas, 2):
            claves = tuple(tuple(sorted((prod(e), prod(f))))
                           for (e, _), (f, _) in product(L, M))
            exigir(len(set(claves)) == 4, "cuatro comparaciones")
            salida.append((theta, claves))
            frecuencia.update(claves)
    for (m, n), h in frecuencia.items():
        exigir(h <= coinciden[filas[m], filas[n]], "coste por terceros", m, n)
    exigir(len(frecuencia) == 23 and sum(frecuencia.values()) == 24,
           "colisión oculta", frecuencia)
    repetida = (364291379, 428606089)
    exigir([claves.index(repetida) for _, claves in salida if repetida in claves] == [3, 3],
           "repetición entre segundas marcas")
    return salida, cuentas


def elegir(vertices, solo_raices):
    # La mutación solo mira la primera comparación de cada par de listas.
    recursos = [set(claves[:1] if solo_raices else claves) for _, claves in vertices]
    vecinos = [{j for j, b in enumerate(recursos) if i != j and a & b}
               for i, a in enumerate(recursos)]
    grados = [len(v) for v in vecinos]
    direcciones = sorted({t for t, _ in vertices})
    tamanos = Counter(t for t, _ in vertices)
    frecuencias = Counter()
    for orden in permutations(range(len(vertices))):
        elegidos = [i for i in orden if all(orden.index(i) < orden.index(j)
                                           for j in vecinos[i])]
        vistos, cuenta = {}, Counter()
        for i in elegidos:
            theta, claves = vertices[i]
            cuenta[theta] += 1
            for par in claves:
                exigir(par not in vistos, "pareja cruzada repetida", par,
                       vistos.get(par), theta)
                vistos[par] = theta
        perfil = tuple(cuenta[t] for t in direcciones)
        frecuencias[perfil] += 1
    total = sum(frecuencias.values())
    for i, theta in enumerate(direcciones):
        media = F(sum(p[i]*n for p, n in frecuencias.items()), total)
        exacta = sum(F(1, 1 + grados[j]) for j, (t, _) in enumerate(vertices)
                     if t == theta)
        exigir(media == exacta, "esperanza de mínimos")
        exigir(all(2*(max(grados)+1)*p[i] >= tamanos[theta] for p in frecuencias),
               "pérdida de una dirección")
    return direcciones, sorted(frecuencias.items())


def main():
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    exigir(len(S) == 825 and K == 1024 and P**3 > N, "escalas")
    exigir(81*P == 2*K*648, "espaciado exacto")
    exigir(origen((S[0], S[1]), {S[0]: 0, S[1]: 0}) == S[0]*S[1], "residuo cero")
    clases, marcas = preparar()
    datos, coinciden = anclajes(clases, marcas)
    vertices, cuentas = candidatas(clases, marcas, coinciden)
    if sys.argv[1:]:
        elegir(vertices, True)
        raise SystemExit("La mutación escapó a la prueba")
    seleccion = elegir(vertices, False)
    print("Márgenes", potencias())
    print("Rectángulo e incidencias", rectangulo())
    print("Auxiliar", auxiliar())
    print("Anclajes", datos)
    print("Alturas", cuentas)
    print("Ventanas de cuatro sitios", solapamiento(clases))
    print("Selección", seleccion)
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
