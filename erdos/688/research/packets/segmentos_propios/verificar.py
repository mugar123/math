"""Controles finitos independientes de las estimaciones asintóticas de B-365."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt, lcm, prod
import sys


class Fallo(Exception):
    """Una propiedad comprobable del modelo no se ha cumplido."""


def exigir(verdad, texto):
    if not verdad:
        raise Fallo(texto)


def margenes(mutar):
    a, b = F("0.582"), F("0.5821")
    e9 = sum(F(1, factorial(i)) for i in range(10))
    u, v = F("0.367880"), F("0.367882")
    h = (1 - b) / 2
    ahorro = (2 * a - 1 - F(".0001") - 2 * (b - a)) / 3
    d = F(".003")
    t = F(".03")
    z = F(".015" if mutar else ".005")
    c = F(1, 1000)
    datos = [
        a * (e9 - 1) - 1, u * e9 - 1, a * (1 - v) - v,
        F(1, 4) - 2 * c, 3 * F(".2085") - b,
        ahorro - F(".054"), a - F(".5815"),
        2 * F(".581") - b, F(".002") - (b - F(".581")) - (b - a) / 2,
        F(".054") - 3 * F(".002") - (b - a) - F(".047"),
        h - F(".1") - (b - a) / 2 - F(".108"),
        6 * a - 3, t - 8 * d, F(".2") - 3 * t - 8 * d,
        1 - F(".003") - (2 * b + F(".2") - F(".41")),
        F(".003") - F(".002"), 1 - 3*b/2, 1 - b - F(".41"),
        3*(1-b) - 2*b, F(".02") - 12*F(".001"),
        2*F(".001") - (b-a) - 4*F(".0001"),
        1 - b - F(".02"), a - F(".0001") - F(".581"),
        F(".005")/16 - F(".0002"), a - F(1, 2),
        F(".01") - 4 * F(208, 100000),
        F(".02") - (c + F(1, 100)),
        F(".1644") - (2 * b - 1),
        2 * a * F(999, 1000) - F("1.08") - F(".1644") / 2,
        b - (1 - a) / 2 - b / 2 - 6 * z,
    ]
    exigir(min(datos) > 0, "margen de exponentes")
    exigir(ahorro == F(1637, 30000), "sexto momento")
    return len(datos), str(ahorro), str(min(datos))


def productos(mutar):
    p, j = 43, 9
    vecinos = [47, 53, 59, 61, 71, 79, 83, 89, 131, 137, 139]
    a = Counter(q % p for q in vecinos)
    ab = Counter(q * h % p for q in vecinos for h in range(1, j + 1))
    ternas = Counter(prod(t) for t in product(range(1, j + 1), repeat=3))
    congruentes = Counter()
    for m, n in ternas.items():
        congruentes[m if mutar else m % p] += n
    sexto = sum(n * n for n in congruentes.values())
    directo = sum(n * m for x, n in ternas.items() for y, m in ternas.items()
                  if (x - y) % p == 0)
    exigir(sexto == directo, "productos congruentes")
    energia = sum(n * n for n in ab.values())
    exigir(energia**3 <= sum(n * n for n in a.values())**2 *
           len(vecinos)**2 * sexto, "Hölder al cubo")
    cuentas = []
    for u, v in product((-3, -1, 1, 2), repeat=2):
        rotado = sum(n * ab[x * u * pow(v, -1, p) % p] for x, n in ab.items())
        exigir(rotado <= energia, "rotación de los vecinos")
        cuentas.append(rotado)
    return energia, sexto, min(cuentas), max(cuentas)


def arcos(mutar):
    m, c = 6400, F(1, 16)
    primos = (257, 277, 317, 379, 409)
    fracciones = {}
    pasos = {}
    for p in primos:
        ts = [t for t in range(1, 25) if m <= p*t*t < 4*m]
        pasos[p] = [p*t for t in ts]
        lista = sorted((F(h, s), h, s) for s in pasos[p]
                       for h in range(1, s) if gcd(h, s) == 1)
        exigir(all(v[0] - u[0] > 2*c/m for u, v in zip(lista, lista[1:])),
               "dos fracciones de una etiqueta")
        fracciones[p] = lista
    aristas, suma = 0, F(0)
    for p, q in combinations(primos, 2):
        # d entre c raíz(pq)/4 y c raíz(pq)/2, sin redondear las raíces.
        def admisible(d):
            return d > 0 and p*q <= (64*d)**2 <= 4*p*q

        l1, l2 = fracciones[p], fracciones[q]
        directas = set()
        i = 0
        for f, h, s in l1:
            while i < len(l2) and l2[i][0] <= f - 2*c/m:
                i += 1
            if i < len(l2) and l2[i][0] < f:
                g, k, v = l2[i]
                d = h*v - k*s
                if gcd(s, v) == 1 and admisible(d):
                    directas.add((s, v, h, k))
                    suma += 2*c/m - (f-g)
                    exigir(2*c/m - (f-g) >= 3*c/(2*m), "longitud del arco")
        por_resto = set()
        for s, v in product(pasos[p], pasos[q]):
            if gcd(s, v) != 1:
                continue
            for d in range(1, 20):
                if not admisible(d) or gcd(d, s*v) != 1:
                    continue
                h = (-d if mutar else d) * pow(v, -1, s) % s
                k = (h*v + (d if mutar else -d)) // s
                por_resto.add((s, v, h, k))
        exigir(por_resto == directas, "signo del determinante")
        aristas += len(por_resto)
    exigir(aristas > 100 and suma > 0, "masa de arcos")
    return aristas, len(str(suma.denominator))


def covarianza(mutar):
    # Comparación de fracciones reducidas y descomposición por divisores,
    # incluidos los arcos que cruzan el cero del círculo.
    largo = F(1, 6000)

    def lista(s, signo, reducida):
        trozos = []
        for h in range(s):
            if reducida and gcd(h, s) != 1:
                continue
            inicio = (F(h, s) + signo*largo) % 1
            fin = inicio + largo
            trozos.append((inicio, min(1, fin)))
            if fin > 1:
                trozos.append((F(0), fin-1))
        return sorted(trozos)

    def corte(a, b):
        i = j = 0
        total = F(0)
        while i < len(a) and j < len(b):
            x, y = a[i]
            z, w = b[j]
            total += max(0, min(y, w)-max(x, z))
            if y <= w:
                i += 1
            if w <= y:
                j += 1
        return total

    def divisores(s):
        for d in range(1, s+1):
            if s % d:
                continue
            factores = [p for p in (2, 3, 5, 7, 11, 13) if d % p == 0]
            if prod(factores) == d:
                yield d, (-1)**len(factores)

    cuenta, positivos = 0, 0
    for s, t in product((77, 88, 99), (91, 104, 117)):
        a, b = lista(s, 1, True), lista(t, -2, True)
        real = corte(a, b)
        positivos += real > 0
        suma = F(0)
        for (d, u), (e, v) in product(divisores(s), divisores(t)):
            m, n = s//d, t//e
            valor = corte(lista(m, 1, False), lista(n, -2, False))
            exigir(abs(valor - m*n*largo**2) <= 2*gcd(m, n)*largo,
                   "malla condicionada")
            suma += (1 if mutar else u*v)*valor
            cuenta += 1
        exigir(suma == real, "reducción de Möbius")
    exigir(positivos > 0, "ningún arco con intersección")
    return cuenta, positivos


def repeticion(mutar):
    p, qs = 101, (103, 107, 109, 113, 127, 131, 137)
    ts = range(5, 11)
    total, por_cociente = set(), set()
    for q, r in combinations(qs, 2):
        for v, u in product((-2, -1, 1, 2), repeat=2):
            for b, c in product(ts, repeat=2):
                z = v*q*b-u*r*c
                if z % p:
                    continue
                exigir(z != 0, "numerador nulo en la repetición")
                datos = (q, r, v, u, b, c)
                for a in ts:
                    if z % (p*a) == 0:
                        total.add(datos + (a, z//(p*a)))
                for j in range(1 if mutar else -16, 17):
                    if j and z % (p*j) == 0 and z//(p*j) in ts:
                        por_cociente.add(datos + (z//(p*j), j))
    exigir(total and por_cociente == total, "signos del cociente")
    return len(total), sum(x[-1] < 0 for x in total)


def mcm_filas(mutar):
    # Dos vecinos previos, uno de ellos combinación racional no entera.
    # Los dos módulos comparten una potencia y aparecen en varias filas.
    casos = 0
    for d, e in ((12, 18), (18, 30), (45, 75), (20, 35)):
        m = lcm(d, e)
        for u, v in ((1, 1), (7, 11)):
            if gcd(u*v, d*e) != 1:
                continue
            base = [(5, 0, 0, 0), (0, 7, 0, 0)]
            anterior = (1, 1, 0, 0)
            filas = base + [(u*v, u*v, m, 0), (u*v, u*v, 0, m)]
            for f in filas[2:]:
                for modulo in (d, e):
                    exigir(all((a-u*v*b) % modulo == 0
                               for a, b in zip(f, anterior)), "congruencia")
            det = 35 * m * m
            exigir(det % ((d*e if mutar else m)**2) == 0,
                   "producto en lugar del mínimo común múltiplo")
            casos += 1
    return casos


def tres_pasos(mutar):
    p, t = 1000003, 20003
    m, s = p*t*t, p*t
    h = s//3 + 1
    while gcd(h, s) != 1:
        h += 1
    u = 100*t + (-pow(h, -1, t)) % t
    k = (1+h*u)//t
    pasos = ((s, h), (p*u, k), (s+p*u, h+k+(1 if mutar else 0)))
    exigir(all(gcd(v, w) == 1 for v, w in pasos), "primitividad")
    exigir(s*k-p*u*h == p, "índice del plano")
    x0 = m//10
    # Dirección h/s. Se centra la fase en 1/2 en la esquina inferior.
    rho2 = (s-2*h*x0) % (2*s)

    def altura(x):
        return (2*h*x+rho2)//(2*s)

    y0 = altura(x0)
    vistas = [dict() for _ in pasos]
    n = 127
    for i, j in product(range(n), repeat=2):
        x, y = x0+i*s+j*p*u, y0+i*h+j*k
        exigir(1 <= x <= m and altura(x) == y, "levantamiento")
        for r, ((v, w), indice) in enumerate(zip(pasos, (j, i, i-j))):
            valor = w*x-v*y
            if indice in vistas[r]:
                exigir(vistas[r][indice] == valor, "dirección diagonal")
            else:
                vistas[r][indice] = valor
                for a in ((1-x+v-1)//v, (m-x)//v):
                    exigir(altura(x+a*v) == y+a*w, "extremos del segmento")
    for tabla, (v, _) in zip(vistas, pasos):
        exigir(len({w % v for w in tabla.values()}) == len(tabla),
               "segmentos de un mismo paso")
    return (n*n, *(len(t) for t in vistas))


def rango(filas):
    """Eliminación racional dispersa."""
    pivotes = {}
    for datos in filas:
        fila = {k: F(v) for k, v in datos.items() if v}
        while fila:
            i = min(fila)
            if i not in pivotes:
                pivotes[i] = {k: v/fila[i] for k, v in fila.items()}
                break
            c = fila[i]
            for k, v in pivotes[i].items():
                valor = fila.get(k, 0) - c*v
                if valor:
                    fila[k] = valor
                else:
                    fila.pop(k, None)
    return len(pivotes)


def certificado(mutar):
    n = 127
    buenos = set(range(n)) - {23, 41}
    celdas, fijadas = set(), {1}

    def marca(i, j):
        return i in buenos and j in buenos and (i+2*j) % 31 != 7

    def par(h):
        return next(i for i in range(n-h) if i in buenos and i+h in buenos)

    def paso(i, h, vertical=False):
        a = par(h)
        if vertical:
            # La diferencia en V se iguala a la de un par admisible en U.
            u = next(j for j in range(n-h) if j in buenos and j+h in buenos
                     and marca(j, i) and marca(j+h, i+h))
            celdas.update(((u, i), (u+h, i+h)))
            paso(u, h)
        else:
            v = next(j for j in range(n-h) if marca(i, j) and marca(i+h, j+h)
                     and marca(a, j) and marca(a+h, j+h))
            celdas.update(((i, v), (i+h, v+h), (a, v), (a+h, v+h)))

    def fijar(h):
        if h in fijadas:
            return
        a, b = h//2, (h+1)//2
        fijar(a)
        fijar(b)
        i = next(i for i in range(n-h)
                 if {i, i+a, i+h}.issubset(buenos))
        paso(i, a)
        paso(i+a, b)
        paso(i, h)
        fijadas.add(h)

    terminales = ((3, 10), (28, 27), (32, 35), (38, 39))
    for i, j in terminales:
        exigir(marca(i, j), "terminal ausente")
        celdas.add((i, j))
        for a, vertical in ((i, False), (j, True)):
            fijar(a)
            paso(0, a, vertical)
    filas = [{(0, i): 1, (1, j): -1, (2, i-j if not mutar else i+j*n): -1}
             for i, j in sorted(celdas)]
    r = rango(filas)
    extra = [{(0, i): 1} for i, j in terminales]
    extra += [{(1, j): 1} for i, j in terminales]
    proyeccion = rango(filas + extra) - r
    exigir(proyeccion == 3, "partición de las diagonales")
    exigir(len(celdas) < n*n//10, "tamaño del certificado finito")
    return len(celdas), len(fijadas), r, proyeccion


def datos_caminos():
    m, p, q = 10000, 101, 103
    sitios = []
    ys = lambda x: (1357*x+1024)//5743
    for r in (107, 109, 113, 127, 131, 137, 139, 149):
        a, b = next((x, z) for x in range(1, m+1, p) for z in range(2, m+1, q)
                    if z != x and (z-x) % r == 0 and (ys(z)-ys(x)) % r != 0)
        sitios.append((r, a, b-a, ys(b)-ys(a)))
    return sitios, ys


def centros(mutar):
    sitios, ys = datos_caminos()
    testigos = Counter()
    for (r, a, n, u), (s, b, d, v) in combinations(sitios, 2):
        t = F(u, n)
        w = F(v, d)
        exigir(t != w, "dos conectores paralelos")
        x = (ys(b)-ys(a)-w*b+t*a)/(t-w)
        y = ys(a) + t*(x-a)
        testigos[x, y] += 1
        for extremo, primo in ((a, r), (b, s)):
            exigir((x.numerator + int(mutar)-x.denominator*extremo) % primo == 0,
                   "resto de la abscisa del centro")
    triangulos = sum(1 for c in testigos.values() if c >= 3)
    exigir(0 < triangulos and len(testigos) > triangulos, "ambas concurrencias")
    # Hacen falta tres conectores no concurrentes para igualar las transformaciones.
    def ecuaciones(seleccion):
        return [{0: n*ys(a)-u*a, 1: u, 2: -n} for r, a, n, u in seleccion]
    rr = (rango(ecuaciones(sitios[:3])), rango(ecuaciones(sitios)))
    exigir(rr == (2, 3), "rango de los conectores")
    return len(testigos), max(testigos.values()), rr


def criba(mutar):
    # Enumera por dos vías las rectas paralelas y sus progresiones de divisibilidad.
    u, v, s0, h0 = 5, 2, 143, 59
    t = 10
    directos = {(s, h) for s in range(t, 401, t) for h in range(-10, 191)
                if 0 < abs(u*h-v*s) <= 21}
    por_fibra = set()
    factores = [23, 29, 31]
    raices = 0
    g = gcd(u, t)
    for z in range(-21, 22):
        if z == 0 or z % g:
            continue
        s, h = next((a, (z+v*a)//u) for a in range(t, 101, t) if (z+v*a) % u == 0)
        escalon = (1 if mutar else t//g)
        a, b = u*escalon, v*escalon
        por_fibra.update((s+j*a, h+j*b) for j in range(-100, 101)
                         if 0 < s+j*a <= 400 and -10 <= h+j*b <= 190)
        if mutar:
            continue
        d0, d1 = s0*h-h0*s, s0*b-h0*a
        exigir((a//t)*d0 - (s//t)*d1 == s0*z//g, "resultante de las formas")
        for l in factores:
            restos = [j for j in range(l) if ((s+j*a)//t)*(d0+j*d1) % l == 0]
            exigir(len(restos) == 2, "raíces locales de la criba")
            raices += len(restos)
    exigir(directos == por_fibra, "paso de la fibra")
    return len(directos), raices


def divisores_fibra(mutar):
    # El divisor g elegido por un multiplicador debe ser exactamente el de z.
    u, v, t0 = 210, 11, 25
    primos = (211, 223, 227)
    total = suma = 0
    for t in range(t0, 3*t0+1):
        g = gcd(u, t)
        for q, h in product(primos, range(1, 12)):
            z = u*h-v*t*q
            exigir(gcd(u, z) == g, "divisor de la recta")
            total += 1
    ds = [g for g in range(1, u+1) if u % g == 0]
    for w in (1, 2, 19, 127, 301):
        suma_n = 0
        for g in ds:
            a = u//g
            phi = sum(gcd(i, a) == 1 for i in range(1, a+1))
            tau = sum(a % d == 0 for d in ds)
            ng = sum(1 for z in range(-w, w+1)
                     if z and (z % g == 0 if mutar else gcd(u, z) == g))
            suma_n += ng
            x = F(a, phi)*sum(F(g, t) for t in range(t0, 3*t0+1) if gcd(u, t) == g)
            exigir(x <= 2 + F(a*g*tau, phi*t0), "suma por multiplicadores")
            exigir(ng <= 2*w//g, "longitud de una fibra")
        exigir(suma_n == 2*w, "igualdad de los divisores de la fibra")
        suma += suma_n
    return total, suma


def selberg(mutar):
    primos = (5, 7, 11, 13, 17)
    ds = [prod(l for l, usar in zip(primos, b) if usar)
          for b in product((False, True), repeat=len(primos))]
    ds = sorted(d for d in ds if d <= 100)

    def omega(k):
        return sum(k % l == 0 for l in primos)

    def nu(l):
        return 1 if l <= 7 else 2

    def densidad(k):
        return F(prod(nu(l) for l in primos if k % l == 0), k)

    def h(k):
        return prod(F(l-nu(l), nu(l)) for l in primos if k % l == 0)

    total = sum(F(1, h(k)) for k in ds)
    pesos = {d: (-1)**omega(d) * sum(F(1, h(j)) for j in ds if j % d == 0)
             / (densidad(d)*total) for d in ds}
    exigir(pesos[1] == 1, "primer peso")
    forma = sum(pesos[d]*pesos[e]*densidad(d*e if mutar else lcm(d, e))
                for d in ds for e in ds)
    exigir(forma == 1/total, "forma cuadrática de la criba")
    # Una raíz en 5,7 y dos en 11,13,17, también por periodo completo.
    escala = lcm(*(x.denominator for x in pesos.values()))
    enteros = {d: int(escala*x) for d, x in pesos.items()}
    periodo = prod(primos)
    suma = 0
    for j in range(periodo):
        p0 = gcd(j, 5*7)*gcd(j*(j+1), 11*13*17)
        suma += sum(x for d, x in enteros.items() if p0 % d == 0)**2
    exigir(F(suma, periodo*escala**2) == forma, "periodo de la criba")
    return len(ds), periodo, str(forma)


def signos(mutar):
    sitios, _ = datos_caminos()
    posibles = no_triviales = 0
    for (r, a, n, u), (s, c, d, v) in combinations(sitios, 2):
        exigir(abs(n) != abs(d) and n % r == d % s == 0, "pasos de los caminos")
        b, e = a+n, c+d
        asignaciones = []
        for i, j, k, l in product((-1, 1), repeat=4):
            # La traslación en p se fija a cero.
            br, bs = (i-k)*a, (i-l)*c
            bq = br + (k-j)*b
            if (not mutar and bq != bs + (l-j)*e) or max(abs(br), abs(bs), abs(bq)) > 20000:
                continue
            asignaciones.append(((i, 0), (j, bq), (k, br), (l, bs)))
            posibles += 1
            no_triviales += i != j
        p0, q0, r0, s0 = zip(*asignaciones)
        exigir(r0 in (p0, q0) and s0 in (p0, q0), "dos cruces en un camino")
    exigir(no_triviales > 0, "falta un camino con signos opuestos")
    return posibles, no_triviales


def criba_grande(mutar):
    # La suma de cuadrados sobre todos los residuos se calcula por ortogonalidad.
    b = 4
    primos = (19, 23, 29, 31)
    fracciones = sorted(F(i, p) for p in primos for i in range(1, p))
    minimo = min(y-x for x, y in zip(fracciones, fracciones[1:]))
    exigir(minimo >= F(1, b**(2 if mutar else 6)), "separación de la criba grande")
    coef = Counter(prod(t) for t in product(range(1, b+1), repeat=6))
    norma = sum(v*v for v in coef.values())
    total, caracteres = 0, 0
    for p in primos:
        clases = Counter()
        for i, v in coef.items():
            clases[i % p] += v
        suma = sum(clases.values())
        energia = sum(v*v for v in clases.values())
        suma_aditiva = p*energia-suma**2
        suma_caracteres = (p-1)*(energia-clases[0]**2)-(suma-clases[0])**2
        exigir(0 <= suma_caracteres <= suma_aditiva, "cambio de caracteres")
        total += suma_aditiva
        caracteres += suma_caracteres
    exigir(total <= 14*b**6*norma, "integración de la criba grande")
    return len(fracciones), norma, caracteres, total


def triangulo(mutar):
    # Dos direcciones de determinante 21 y el factor marcado 7.
    u, v, l = (17, 5), (23, 8), 7

    def det(p, q):
        return p[0]*q[1] - p[1]*q[0]

    casos = Counter()
    for i, j in product(range(-7, 8), repeat=2):
        if not i or not j:
            continue
        x, y = (i*a-j*b for a, b in zip(u, v))
        k = gcd(x, y)
        if gcd(i, j, k) != 1 or (not mutar and k >= l):
            continue
        w = (x//k, y//k)
        exigir(det(u, v) % (k*l) == 0, "factor del tercer paso")
        exigir(det(u, w) % l == det(v, w) % l == 0, "dos factores compartidos")
        exigir(abs(k*det(v, w)) == abs(i*det(u, v)), "primera razón")
        exigir(abs(k*det(u, w)) == abs(j*det(u, v)), "segunda razón")
        casos[k] += 1
    exigir(set(casos) == {1, 3}, "faltan cocientes de prueba")
    return casos[1], casos[3]


def ejecutar():
    ensayos = (margenes, productos, arcos, covarianza, repeticion, mcm_filas, tres_pasos,
               certificado, centros, signos, criba, divisores_fibra, selberg,
               criba_grande, triangulo)
    if sys.argv[1:] == ["--self-test"]:
        detectados = []
        for f in ensayos:
            try:
                f(True)
            except Fallo as error:
                detectados.append(str(error))
            else:
                print("Mutación no detectada en", f.__name__)
                return 1
        print("VIOLATION:", ", ".join(detectados))
        return 10
    if sys.argv[1:]:
        print("Uso: verificar.py [--self-test]")
        return 2
    try:
        datos = [f(False) for f in ensayos]
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    sys.exit(ejecutar())
