"""Contraste independiente de B-347. Ejemplos finitos y exponentes exactos."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def masa(primos):
    return sum(F(1, q) for q in primos)


def exponentes():
    l, a, b, v, beta = map(F, (".36817", ".36821", ".4902", ".49501", ".35322"))
    tau, rho = 3*a-1, 1-2*v
    exigir(l * sum(F(1, factorial(i)) for i in range(7)) > 1, "corte")
    exigir(2*v < 1 < 3*l and F(".009")*F(".505") < F(".005"), "escalas")
    exigir((tau, rho) == (F(".10463"), F(".00998")), "pérdida")
    for t in (l, a):
        s, k, nfilas = t, 1-2*t, 2*t
        h, raiz = s/2, (s+k)/2
        exigir(nfilas > 1-t+F(".04") and h < k < raiz, "filas", t)
        exigir(F(".39")+h < nfilas and 3*h < nfilas, "resto", t)
        exigir(F(".16") < F(".39")/2-F(".005") and
               raiz+F(".005") < nfilas/2, "determinantes", t)
        exigir(2*s+raiz-1 == (3*t-1)/2, "tercer momento", t)
        exigir(2*s-1 < -rho, "cola", t)
    dos = l+beta-a-F(".10")-2*F(".005")
    tres = lambda radio: beta-tau-3*radio
    cuatro = 1+F(".85")-F(".01")-2*(a+b+F(".005"))
    exigir(dos-2*tau > 3*rho, "parejas")
    exigir(tres(F(".005"))-F(".0001") > max(2*tau+3*F(".008"), tau+3*rho),
           "ternas")
    exigir(tres(F(".08"))-F(".0001") > 2*F(".0042"), "radio ampliado")
    exigir(tres(F(".20"))+beta == F(".00181"), "módulo fijo")
    exigir(a+b > F(".85") and cuatro-tau > 3*F(".0028"), "productos")
    sigma, lam = F(".35"), F(".010")
    exigir(l+beta-a > sigma > max(tau+24*lam, 2*tau+5*lam), "potencias de dos")
    sigma, lam = F(".10466"), F(".000001")
    h = (sigma-5*lam)/2
    exigir(l-F(".2635") > sigma > tau+24*lam and tau > h > tau/2,
           "uso del recorte en (30)")
    # Ensayo adicional del lector con una franja interior de A.
    m, j, sig = F(".36818"), 1-2*a, F(".10458")
    exigir(l < m < a and l-j > sig and (sig-5*lam)/2 > (3*m-1)/2,
           "franja auxiliar")
    exigir(sig-24*lam > (3*m-1)/2, "coste de las largas")
    return tuple(int(10**7*x) for x in (dos, tres(F(".005")), cuatro, h-tau/2, j))


def repertorio(a, modulos):
    listas = defaultdict(set)
    for v in modulos:
        for q, j in product(a, (-3, -2, -1, 1, 2, 3)):
            t = q*j % v
            if gcd(t, v) == 1:
                listas[v, t].add(q)
    grupos = set(map(frozenset, listas.values()))
    pares, ternas = ({e for s in grupos for e in combinations(sorted(s), k)} for k in (2, 3))
    return grupos, pares, ternas


def aciertos(n, datos, activas):
    grupos, pares, ternas = datos
    coste2 = sum(F(n, q*r)+1 for q, r in pares)
    coste3 = len(ternas)
    d = Counter((len(aa)-1, max(len(aa & s) for s in grupos)) for aa in activas)
    exigir(sum(m*comb(j, 2) for (g, j), m in d.items()) <= coste2, "listas de dos")
    total3 = sum(m*comb(j, 3) for (g, j), m in d.items())
    exigir(total3 <= coste3, "listas de tres")
    g1 = sum(g*m for (g, j), m in d.items())
    g2 = sum(g*g*m for (g, j), m in d.items())
    for k, cota in ((2, 2*g2*coste2), (3, 6*g1*g2*coste3)):
        exigir(sum(m*g*max(0, j+1-k) for (g, j), m in d.items())**k <= cota,
               "coste de etiqueta sorteada", k)
    return total3


def filas():
    # Números primos en (30,60], (60,80] y (80,100]. Se ensayan los
    # recuentos en una escala donde hay parejas y las ternas son únicas.
    n, radio = 10000, 30
    a = (31, 37, 41, 43, 47, 53, 59)
    b = (61, 67, 71, 73, 79)
    p = (83, 89, 97)
    etiquetas = a+b+p
    exigir(max(etiquetas)**2 < n < radio**3, "intervalo")
    sa, sb, sp = map(masa, (a, b, p))
    umbral = (n+radio**2-1)//radio**2
    exigir(umbral < radio, "índices")
    conjuntos = tuple(map(set, (a, b, p)))
    fijo = repertorio(a, (64,))
    # Por encima de 6*max(a) no se junta ninguna pareja de etiquetas distintas.
    libre = repertorio(a, range(90, 6*max(a)+1))
    exigir(len(libre[1]) == comb(len(a), 2) and len(fijo[1]) < len(libre[1]),
           "parejas con módulo libre")
    perfiles = [dict.fromkeys(etiquetas, c) for c in (0, 1, n)]
    perfiles.extend({q: 13+(k*i+i*i) % (1+k) for i, q in enumerate(etiquetas)}
                    for k in range(1, 12))
    marcas = altos = cruces = vacios = contrastes = colisiones = 0
    triples = 0
    for clases in perfiles:
        sitios = defaultdict(set)
        for q, c in clases.items():
            for x in range(c % q or q, n+1, q):
                sitios[x].add(q)
        activas = [s & conjuntos[0] for s in sitios.values() if s & conjuntos[0]]
        aciertos(n, fijo, activas)
        triples += aciertos(n, libre, activas)
        grados = Counter(tuple(len(activos & grupo) for grupo in conjuntos)
                          for activos in sitios.values())
        w = sum((sum(d)-1)*m for d, m in grados.items())
        cota = w
        for i, banda, si in ((1, b, sb), (2, p, sp)):
            escala = si/sa
            dist = sum(m*(max(d[i]-1, 0)-escala*max(d[0]-1, 0))**2
                       for d, m in grados.items())
            error = (len(banda)*(len(banda)-1)+escala**2*len(a)*(len(a)-1)
                     +2*escala*len(banda)*len(a))
            exigir(dist <= 2*escala*w+error, "equilibrio", i)
            cota += dist
        # Maximizar directamente sobre toda función admisible de (4).
        exceso = sum(m*max(0, db*dp-(sb**2+sp**2)*max(0, da-1)**2/sa**2)
                     for (da, db, dp), m in grados.items())
        exigir(exceso <= cota, "transferencia")
        altos2 = sum(m*d[0]**2 for d, m in grados.items() if d[0]**2 > 4*len(a))
        exigir(altos2 <= 2*len(a)**2, "cola alta")
        altos += altos2
        por_sitio = sum(m*3*comb(d[0], 3) for d, m in grados.items()
                        if d[0]**2 <= 4*len(a))
        por_fila = set()
        for u, v in combinations(a, 2):
            paso = u*v
            z = (clases[u]+u*((clases[v]-clases[u])*pow(u, -1, v))) % paso or paso
            for q in set(a)-{u, v}:
                indice = ((clases[q]-z)*pow(paso, -1, q)) % q
                y = z+indice*paso
                if y <= n and len(sitios[y] & conjuntos[0])**2 <= 4*len(a):
                    exigir({u, v, q} <= sitios[y] and indice < umbral, "marca", y)
                    por_fila.add((u, v, q))
        exigir(por_sitio == len(por_fila), "terceros primos")
        marcas += por_sitio
        vistos = {}
        ceros = all(c % q == 0 for q, c in clases.items())
        for x, activos in sorted(sitios.items()):
            aa, bb, pp = (activos & grupo for grupo in conjuntos)
            if not pp or not bb:
                continue
            cruces += len(pp)*len(bb)
            if not aa:
                vacios += len(pp)*len(bb)
                if ceros:
                    exigir(all(x % (r*h) == 0 for r, h in product(bb, pp)), "múltiplo")
                continue
            exigir(not ceros, "terna de residuos cero")
            for u in range(1, 16, 2):
                conjuntos_r = [{r for r in bb if (r*q-u) % 16 == 0} for q in aa]
                sorteo = F(sum(map(len, conjuntos_r)), len(aa))
                comun = max(map(len, conjuntos_r))
                favorable = len(set.union(*conjuntos_r))
                exigir(sorteo <= comun <= favorable, "elección")
                contrastes += sorteo < comun < favorable
            # 4370 = 31*61 + 37*67. Los dos productos coprimos dan una colisión.
            filas_u = defaultdict(set)
            for q, r, j in product(aa, bb, (-1, 1)):
                u = q*r*j % 4370
                if gcd(u, 4370) == 1:
                    filas_u[u].add((q, r))
            for familia in filas_u.values():
                for par in combinations(sorted(familia), 2):
                    exigir(vistos.setdefault(par, x) == x and len(set(par[0]+par[1])) >= 3,
                           "productos", x, par)
        colisiones += len(vistos)
    exigir(min(altos, marcas, contrastes, colisiones, vacios, triples) > 0, "cobertura del ensayo")
    return len(perfiles), altos, marcas, cruces, vacios, contrastes, colisiones, triples


def centrado(z, modulo):
    return (z+modulo//2) % modulo-modulo//2


def triangulos(limite):
    # Grupo aditivo de orden 288, L={0,1}. E_i es el intervalo simétrico
    # de radio i. Faltan nueve aristas y el elemento de L varía por arista.
    k = 9
    g, vertices = 32*k, range(k)
    alfa = [32*i+j for i, j in enumerate((3, -3, 3, 1, -1, -3, -3, -1, -1))]
    gamma = [32*i+j for i, j in enumerate((0, 1, 1, 0, 0, 0, 0, 0, 0))]
    ruido = {(6, 1): 1, (5, 1): 0, (5, 3): 1, (2, 3): 0,
             (7, 0): 0, (6, 0): 1, (6, 2): 0, (3, 2): 1}
    colores = {(i, j): (alfa[i]+gamma[j]+ruido.get((i, j), (i+j) % 2)) % g
               for i, j in product(vertices, repeat=2) if (i+j) % k}
    for i, j in combinations(vertices, 2):
        for factor in (1, 2):
            exigir(abs(centrado(factor*(alfa[i]-alfa[j]), g)) > 12, "separación", i, j)
    for h in (0, 1):
        exigir(len({(e[h], p) for e, p in colores.items()}) == len(colores), "colores")
    palabras = defaultdict(set)
    disponibles = defaultdict(set)
    caminos, comunes = Counter(), Counter()
    for t, r, b, s, q in product(vertices, repeat=5):
        aristas = (t, r), (b, r), (b, s), (q, s)
        if not all(e in colores for e in aristas):
            continue
        w = tuple(colores[e] for e in aristas)
        x = (w[0]-w[1]+w[2]-w[3]) % g
        exigir((t, q) not in palabras[w], "recorrido ambiguo")
        palabras[w].add((t, q))
        disponibles[t, q, x].add(w)
        caminos[centrado(x-alfa[t]+alfa[q], g)] += 1
    for extremos in palabras.values():
        for (i, j), (s, r) in product(extremos, repeat=2):
            comunes[centrado(alfa[i]+alfa[r]-alfa[j]-alfa[s], g)] += 1
    exigir(set(caminos) == set(range(-2, 3)), "margen de camino")
    exigir(max(map(abs, comunes)) == 4 and
           len(palabras)*sum(comunes.values()) >= sum(caminos.values())**2, "energía")

    # Un producto por múltiplo de 32 alcanzable, a lo sumo k en total.
    zetas = {(alfa[i]+alfa[j]) % g for i, j in product(vertices, repeat=2)
             if (alfa[i]+alfa[j]) % 32 == 0}
    candidatos = {}
    for t, q in product(vertices, repeat=2):
        x, z = 32*((t-q) % k), 32*((t+q) % k)
        if (disponibles[t, q, x] and z in zetas and
                abs(centrado(alfa[t]+alfa[q]-z, g)) <= 4):
            candidatos[t, q] = (x, z)
    # Elección concreta de dos repertorios para (25), sin sorteo.
    semillas = ((3, 0), (3, 2), (4, 1))
    elegidas = {min(disponibles[t, q, candidatos[t, q][0]]) for t, q in semillas}
    cubiertas = set.union(*(palabras[w] for w in elegidas)) & candidatos.keys()
    while len(elegidas) < k:
        libres = candidatos.keys()-cubiertas
        posibles = {w for t, q in libres for w in disponibles[t, q, candidatos[t, q][0]]}
        if not posibles:
            break
        w = max(posibles, key=lambda a: (len(palabras[a] & libres), a))
        elegidas.add(w)
        cubiertas.update(palabras[w] & libres)
    exigir(len(elegidas) <= k and len(zetas) <= k, "repertorios")
    izq, der, base = {}, {}, {}
    for t, q in sorted(cubiertas):
        x, z = candidatos[t, q]
        exigir(elegidas & disponibles[t, q, x] and z in zetas, "origen de (25)")
        datos = (alfa[t]-x-alfa[q], z-alfa[t]-alfa[q], z-x-2*alfa[q])
        for valor, tope in zip(datos, (2, 4, 6)):
            exigir(abs(centrado(valor, g)) <= tope, "lado", valor, tope)
        exigir((x, t) not in izq and (t, z) not in der and (x, z) not in base,
               "arista repetida")
        izq[x, t] = der[t, z] = base[x, z] = q
    diagonales = 0
    adicionales = Counter()
    maximo = 0
    for x, z in sorted(base):
        for t in vertices:
            if (x, t) not in izq or (t, z) not in der:
                continue
            i, j, h = izq[x, t], der[t, z], base[x, z]
            error = abs(centrado(alfa[i]+alfa[j]-2*alfa[h], g))
            exigir(error <= limite, "margen", limite, "insuficiente en", (x, t, z),
                   "etiquetas", (i, j, h), "error", error)
            maximo = max(maximo, error)
            if i == j == h:
                exigir((t, i) in cubiertas, "diagonal")
                diagonales += 1
            else:
                exigir(len({i, j, h}) == 3, "semidiagonal")
                adicionales[i, j, h] += 1
    exigir(maximo == 12 and diagonales == len(cubiertas) and
           max(adicionales.values()) <= k, "cuenta de triángulos")
    return (sum(caminos.values()), len(palabras), sum(comunes.values()),
            diagonales, sum(adicionales.values()), len(adicionales), maximo)


def limpieza():
    # Etiquetas pesadas por masa recíproca. Las ligeras pueden coincidir
    # literalmente. Dos códigos de largas separados en 128 se duplican igual.
    g = 256
    xi = dict(zip((211, 223, 227, 229, 233, 239, 241, 251, 257),
                  (0, 1, 2, 3, 4, 48, 49, 80, 120)))
    gamma = dict(zip((263, 269, 271, 277, 281, 283, 293, 307, 311, 313),
                     (0, 1, 2, 3, 4, 32, 32, 64, 96, 160)))
    alfa = dict(zip((101, 103, 107, 109, 113, 127, 131), (0, 3, 16, 144, 48, 80, 120)))
    umbral = F(19, 2000)
    fibra = max(masa(r for r in alfa if (2*alfa[r]-2*z) % g == 0) for z in alfa.values())

    def vecinas(c, d):
        return abs(centrado(c-d, g)) <= 1

    def cubrir(codigo):
        vec = {i: {j for j in codigo if vecinas(codigo[i], codigo[j])} for i in codigo}
        pesadas = {i for i in codigo if masa(vec[i]) > umbral}
        centros, usadas = set(), set()
        for i in sorted(pesadas):
            if not (vec[i] & usadas):
                centros.add(i)
                usadas.update(vec[i])
        distancias = [min(abs(centrado(codigo[i]-codigo[j], g)) for j in centros)
                      for i in pesadas]
        exigir(len(centros)*umbral < masa(codigo) and max(distancias) == 2, "centros")
        return pesadas, centros

    def filtrar(activas, codigo):
        return {i for i in activas if not any(vecinas(codigo[i], codigo[j])
                                             for j in activas-{i})}

    def candidatos(valores):
        posibles = {(v+e-j) % g for v, e, j in product(valores, range(-2, 3), (0, 1))}
        largas = {q for q in alfa if alfa[q] in posibles}
        exigir(masa(largas) <= len(posibles)*fibra, "masa de fibras")
        return largas

    pesp, cp = cubrir(xi)
    pesb, cb = cubrir(gamma)
    por_r = {r: candidatos([xi[i]-gamma[r] for i in cp]) for r in gamma}
    por_p = {p: candidatos([xi[p]-gamma[i] for i in cb]) for p in xi}
    moviles = (239, 241, 283, 293, 101, 103, 107, 109)
    perfiles = pesadas = ligeras = largas = finales = fallos_previos = 0
    for bits in product((0, 1), repeat=len(moviles)):
        ausentes = {i for i, bit in zip(moviles, bits) if not bit}
        pp, bb, aa = (set(c)-ausentes for c in (xi, gamma, alfa))
        inicial = {(p, r, q) for p, r, q in product(pp, bb, aa)
                   if (xi[p]-gamma[r]-alfa[q]) % g in (0, 1)}
        zr = {r for r in bb if aa & por_r[r]}
        zp = {p for p in pp if aa & por_p[p]}
        exigir(all((p not in pesp or r in zr) and (r not in pesb or p in zp)
                   for p, r, q in inicial), "cobertura de pesadas")
        fase1 = {(p, r, q) for p, r, q in inicial if p not in pesp and r not in pesb}
        pc, bc = filtrar(pp-pesp, xi), filtrar(bb-pesb, gamma)
        fase2 = {(p, r, q) for p, r, q in fase1 if p in pc and r in bc}
        malas = {q for q in aa if any(abs(centrado(k*(alfa[q]-alfa[i]), g)) <= 12
                                      for i, k in product(aa-{q}, (1, 2)))}
        fase3 = {(p, r, q) for p, r, q in fase2 if q not in malas}
        previos = Counter((p, q) for p, r, q in fase1 if q in malas)
        fallos_previos += max(previos.values(), default=0) > 1
        exigir(len(fase2-fase3) <= len(pc)*len(malas), "coste de las largas")
        for i, j in combinations(range(3), 2):
            exigir(len({(e[i], e[j]) for e in fase3}) == len(fase3),
                   "proyección no inyectiva", i, j)
        perfiles += 1
        pesadas += len(inicial-fase1)
        ligeras += len(fase1-fase2)
        largas += len(fase2-fase3)
        finales += len(fase3)
    exigir(min(pesadas, ligeras, largas, finales, fallos_previos) > 0, "retiradas vacías")
    return perfiles, pesadas, ligeras, largas, finales, fallos_previos


def redondeos():
    total, bordes = 0, 0
    errores = set()
    for j in (F(1, 2), F(7, 3), F(5)):
        rangos = range(-11, 12)
        fibras = Counter(2*(b//j) for b in rangos)
        exigir(max(fibras.values()) <= 1+j, "rango")
        # Escala común de sextos. Incluye valores negativos y ambos bordes.
        for u, v, b in product(range(-19, 20), range(-19, 20), rangos):
            d = abs(6*b-u-v)
            if d <= 6*j:
                error = u//(6*j)+v//(6*j)-b//j
                exigir(-2 <= error <= 1, "redondeo", u, v, b, j)
                total += 1
                bordes += d == 6*j
                errores.add(error)
    exigir(errores == {-2, -1, 0, 1} and bordes, "fronteras")
    return total, bordes


def compatibilidad():
    # En la primera visita de cada pareja se contrasta el radio mínimo
    # para los rectángulos con el que impone un ciclo de longitud seis.
    filas, columnas = (307, 311, 313), (251, 257, 263)
    largas = (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173)
    ix = range(3)
    aristas = list(product(ix, repeat=2))
    n = 170000
    sitios = {(i, j, h): filas[i]*columnas[j]*h for h in (1, 2) for i, j in aristas}
    exigir(all(2*u*v <= n < 3*u*v for u, v in product(filas, columnas)), "dos visitas")
    q = dict(zip((e for e in sitios if e[2] == 1 or e[0] != e[1]), largas))
    clases = {t: sitios[e] % t for e, t in q.items()}
    for e, x in sitios.items():
        esperado = {q[e]} if e in q else set()
        exigir({t for t in largas if x % t == clases[t]} == esperado, "testigo", e)
    b = {(i, j): 350*(i <= j)+3*i+j for i, j in aristas}
    valores = {(i, j): (v, None if i == j else v+20*(i+j+1)) for (i, j), v in b.items()}
    exigir(len({w for t in valores.values() for w in t if w is not None}) == len(largas),
           "rangos repetidos")
    r4 = max(abs(b[i, j]+b[k, h]-b[i, h]-b[k, j])
             for i, j, k, h in product(range(3), repeat=4))
    r6 = abs(sum(b[i, i]-b[(i+1) % 3, i] for i in range(3)))
    radio = max(abs(3*i+j+F(350*(2+j-i), 3)-b[i, j]) for i, j in aristas)
    exigir(r4 < 4*100 and r6 > 6*100 and 6*radio == r6, "ciclo de seis")
    # Probabilidad de rectángulo por cuenta de cuatro visitas y por elección
    # independiente de una fila y una columna de apoyo, con el mismo peso.
    wp, wr = ([prod(grupo)//p for p in grupo] for grupo in (filas, columnas))
    peso = {(i, j): wp[i]*wr[j] for i, j in aristas}
    total = sum(peso.values())
    resultados = []
    for radio in (50, 100):
        aciertos = sum(peso[i, j] for i, j in aristas for v in valores[i, j]
                       if v is not None and abs(v-3*i-j-100) <= radio)
        directos = apoyos = 0
        for a, d in aristas:
            for i, j in aristas:
                for t, u, v, z in product(valores[a, d], valores[i, d],
                                          valores[a, j], valores[i, j]):
                    if None not in (t, u, v, z) and abs(t+z-u-v) <= 4*radio:
                        directos += peso[a, d]*peso[i, j]
            for t in valores[a, d]:
                if t is None:
                    continue
                for u in product(*(valores[i, d] for i in ix)):
                    for v in product(*(valores[a, j] for j in ix)):
                        apoyos += peso[a, d]*sum(
                            peso[i, j] for i, j in aristas for z in valores[i, j]
                            if None not in (u[i], v[j], z) and abs(z-(u[i]+v[j]-t)) <= 4*radio)
        prob = F(directos, 16*total**2)
        exigir(0 < F(aciertos, 2*total)**4 <= prob < 1 and apoyos == 16*directos,
               "rectángulos", radio)
        # La misma cuenta mediante las diferencias de dos filas.
        por_filas = 0
        for a, i in product(ix, repeat=2):
            nu = Counter()
            for j in ix:
                for t, u in product(valores[a, j], valores[i, j]):
                    if t is not None and u is not None:
                        nu[t-u] += wr[j]
            m = max(sum(nu[z] for z in nu if v <= z <= v+4*radio) for v in nu)
            cerca = sum(nu[z]*nu[w] for z, w in product(nu, repeat=2)
                        if abs(z-w) <= 4*radio)
            exigir(m*m <= cerca <= 2*m*sum(nu.values()), "concentración", a, i)
            por_filas += wp[a]*wp[i]*cerca
        exigir(por_filas == directos, "diferencias", radio)
        resultados.append(int(prob*10**6))
    return len(aristas), r4, r6, tuple(resultados)


def principal():
    if sys.argv[1:] == ["--self-test"]:
        triangulos(11)
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", exponentes(), filas(), triangulos(12), limpieza(), redondeos(),
          compatibilidad())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
