"""Contrastes finitos de la revisión B-365. Solo se usa aritmética exacta."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, lcm, prod
import sys


class Fallo(Exception):
    """Una igualdad o desigualdad contrastada falla."""


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def primo(n):
    if n < 3 or not n % 2:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def margenes(mutar):
    a, b = Q(".582"), Q(".5821")
    e = sum(Q(1, factorial(i)) for i in range(10))
    u, v = Q(".367880"), Q(".367882")
    ahorro = (2 * a - 1 - Q(".0001") - 2 * (b - a)) / 3
    c = Q(1, 1000)
    d, t = Q(".003"), Q(".03")
    altura = Q("1.081" if mutar else "1.08")
    resto = 2 * a * Q(999, 1000) - altura - Q(".1644") / 2
    datos = (
        u * e - 1, a * (1 - v) - v, a * (e - 1) - 1,
        Q(1, 10**9) - (b - a) * (v - u) / (a * u),
        3 * Q(".2085") - b, ahorro - Q(".054"),
        Q(".054") - 3 * Q(".0001") - 2 * (b - a),
        Q(1, 4) - 2 * c, Q(".02") - c - Q(1, 100),
        2 * Q(".581") - b, a - Q(".5815"),
        Q(".002") - b + Q(".581") - (b - a) / 2,
        Q(".054") - Q(".006") - (b - a) - Q(".047"),
        a - Q(".5001"), 6 * a - 3, a - 2 * t,
        t - 8 * d, Q(".2") - 3 * t - 8 * d,
        1 - d - (2 * b + Q(".2") - Q(".41")),
        1 - b - Q(".41"), 1 - 3 * b / 2,
        (1 - b) / 2 - Q(".1") - (b - a) / 2 - Q(".108"),
        12 * Q(".108") - 1, 1 - b - (1 - a) / 2,
        Q(".1644") - (2 * b - 1), resto,
        b - Q(".53"), Q(".005") / 16 - Q(".0002"),
        3 * (1 - b) - 2 * b, Q(".02") - 12 * Q(".001"),
        a - Q(".0001") - Q(".581"), Q(".0019") - 4 * Q(".0001"),
        Q(".001") - Q(".0001"),
    )
    exigir(min(datos) > 0, "prefijo de Hadamard")
    exigir(ahorro == Q(1637, 30000) and resto == Q(159, 250000), "fracciones")
    exigir((b - a) * (v - u) / (a * u) == Q(1, 1070530800), "tope de la franja")
    return len(datos), str(ahorro), str(resto)


def productos(mutar):
    # La energía de la convolución y el momento se calculan contando enteros.
    casos = estrictas = envueltos = 0
    for p in (23, 29, 37, 41):
        vecinos = [q for q in range(43, 191) if primo(q)]
        a = Counter(q % p for q in vecinos)
        exigir(max(a.values()) > 1, "sin residuos repetidos")
        for b in (5, 7, 10):
            ter = Counter(prod(t) for t in product(range(1, b + 1), repeat=3))
            sexto = sum(i * j for x, i in ter.items() for y, j in ter.items()
                        if (x - y) % p == 0)
            sin_reducir = sum(i * i for i in ter.values())
            envueltos += sexto - sin_reducir
            grupos = Counter()
            for x, i in ter.items():
                grupos[x if mutar else x % p] += i
            exigir(sexto == sum(i * i for i in grupos.values()), "productos módulo p")
            valores = Counter(q * j % p for q in vecinos for j in range(1, b + 1))
            energia = sum(x * x for x in valores.values())
            exigir(energia**3 <= sum(i*i for i in a.values())**2 * len(vecinos)**2 * sexto,
                   "sexto momento con el principal")
            for k in range(1, p):
                cuenta = sum(i * valores[k * x % p] for x, i in valores.items())
                exigir(cuenta <= energia, "rotación")
                estrictas += cuenta < energia
                casos += 1
    exigir(estrictas > 0 and envueltos > 0, "ensayo degenerado")
    return casos, estrictas, envueltos


def divisores_mu(n):
    # Solo se necesitan divisores libres de cuadrados.
    ps = []
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        ps.append(n)
    for k in range(len(ps) + 1):
        for f in combinations(ps, k):
            yield prod(f), (-1)**k


def signos_arco(mutar):
    # Las dos ventanas de (14) tienen ancho w y centros distantes 3w
    # antes de desplazar los centros a las fracciones correspondientes.
    m = 10**6
    w = Q(1, 64000 * m)

    def comunes(s, t, reducir):
        g = gcd(s, t)
        n = s * t
        medida = Q(0)
        for d in range(g, int(4 * w * n) + 1, g):
            tramo = max(0, w - abs(Q(d, n) - 3 * w))
            if not tramo:
                continue
            if reducir:
                h0 = (d // g) * pow(t // g, -1, s // g) % (s // g)
                for h in range(h0, s, s // g):
                    j = (h * t - d) // s
                    if 0 < j < t and gcd(h, s) == gcd(j, t) == 1:
                        medida += tramo
            else:
                medida += g * tramo
        return medida

    p, q = 22259, 22279
    total = distintos = compuestos = 0
    for i, j in product(range(7, 14), repeat=2):
        s, t = p * i, q * j
        exigir(m <= p * i*i < 4*m and m <= q * j*j < 4*m, "pasos propios")
        directo = comunes(s, t, True)
        reconstruido = Q(0)
        for (u, a), (v, b) in product(divisores_mu(s), divisores_mu(t)):
            n, r = s // u, t // v
            z = comunes(n, r, False)
            exigir(abs(z - n*r*w*w) <= 2*gcd(n, r)*w, "malla")
            reconstruido += (1 if mutar else a*b) * z
            total += 1
        exigir(reconstruido == directo, "Möbius en las dos ventanas")
        distintos += directo > 0
        compuestos += directo > 0 and gcd(s, t) > 1
    exigir(0 < compuestos < distintos, "coprimalidad sin contraste")
    return total, distintos, compuestos


def tres_primos(mutar):
    # Dos visitas a p tienen el mismo factor, en lados de un corte diádico.
    m, x = 10**6, 500000
    datos = ((5581, 16, 56287), (22259, 9, 126277), (22279, 13, 182564))
    p, q, r = (z[0] for z in datos)
    a, b, d = (l * t for l, t, h in datos)
    f, g, k = (z[2] for z in datos)
    exigir((a + b, f + g) == (d, k), "tercer segmento")
    theta = Q(f, a)
    rho = (Q(1, 2) - theta*x) % 1

    def y(z):
        return (theta*z + rho) // 1

    for l, t, h in datos:
        s = l*t
        exigir(primo(l) and m <= l*t*t < 4*m and gcd(s, h) == 1, "fracción")
        exigir(abs(Q(h, s) - theta) <= Q(1, 1000*m), "arco común")
    for s, h, l in ((b, g, q), (d, k, r)):
        delta = f*s - h*a
        exigir(delta == 5 and gcd(s, a) == 1, "determinante 5")
        exigir(p*l <= (4000*delta)**2 <= 4*p*l, "intervalo del determinante")
    exigir(b - d == -a and q < 22269 < r, "cociente negativo")
    # Las tres clases pasan primero por x. Después cambio solo la clase de r.
    for z, paso, h in ((x, a, f), (x, b, g), (x, d, k), (x-b, d, k)):
        for i in range((1-z+paso-1)//paso, (m-z)//paso+1):
            exigir(y(z+i*paso) == y(z)+i*h, "segmento completo")
    c, e = x + a, x - b
    exigir((c-e) % r == 0 and (c-x) % r != 0 and y(c)-y(e) == k, "triángulo")
    exigir(p*q > m and r*p > m and q*r > m, "unicidad de los sitios")
    grupos = Counter(((l > 22269 if mutar else 0), 5) for l in (q, r))
    exigir(max(grupos.values()) == 2, "repetición entre franjas")
    return 5, c, e


def visitas(mutar):
    # Las tres clases se cortan dos a dos en sitios seguros. Ninguna de
    # las tres divisibilidades para cerrar con los mismos segmentos es automática.
    m, x, a, b = 10**6, 500000, 36777, 430288
    datos = ((5581, 17, 43858), (4357, 27, 54380), (6451, 20, 59641))
    theta = Q(43858, 5581*17)
    rho = (Q(1, 2)-theta*x) % 1
    indices = []
    for (p, t, h), z in zip(datos, (a-x, b-x, b-a)):
        s = p*t
        exigir(primo(p) and p*p > m and gcd(h, s) == 1, "dirección de la visita")
        exigir(m <= p*t*t < 4*m and abs(Q(h, s)-theta) <= Q(1, 1000*m), "activación")
        exigir(z % p == 0, "clases completas")
        indices.append(z//p)
        exigir(z % (p if mutar else s) != 0, "confundir clases y segmentos")
    exigir(all(Q(1, 10) <= (theta*y+rho) % 1 <= Q(9, 10) for y in (x, a, b)),
           "fases de los sitios")
    for (p, t, h), (q, u, k) in combinations(datos, 2):
        d = abs(h*q*u-k*p*t)
        exigir(gcd(p*t, q*u) == 1 and (32000*d)**2 >= p*q >= (2000*d)**2,
               "determinantes de las visitas")
    return tuple(indices)


def auxiliar(mutar):
    # Los dos primeros candidatos de (11) se descartan por razones distintas.
    p, t = 10000000000037, 3000001
    m, s = p*t*t, p*t
    exigir(primo(p) and p*p > m, "primo de ensayo")
    a = 100*t + 1
    h = -pow(a+t, -1, s) % s
    candidatos = [(u, (1+h*u)//t) for u in (a, a+t, a+2*t)]
    exigir(all(t*k - h*u == 1 for u, k in candidatos), "determinante auxiliar")
    exigir((candidatos[0][1]+h) % p == candidatos[1][1] % p == 0, "rechazos")
    u, k = candidatos[1 if mutar else 2]
    pasos = ((s, h), (p*u, k), (s+p*u, h+k))
    exigir(all(gcd(v, w) == 1 for v, w in pasos), "tercer representante")
    n = t//100000
    visitados = 0
    for x0, signo in ((1, 1), (m, -1)):
        rho2 = (s - 2*h*x0) % (2*s)
        y0 = (2*h*x0+rho2)//(2*s)
        for i, j in product(range(4*n+1), repeat=2):
            x = x0+signo*(i*s+j*p*u)
            y = y0+signo*(i*h+j*k)
            exigir(1 <= x <= m and y == (2*h*x+rho2)//(2*s), "extremo del cuadrado")
            exigir(2*s <= 50*(2*h*x+rho2-2*s*y) <= 98*s, "seguridad")
            visitados += 1
    return n, visitados


def determinante(filas):
    # Expansión recursiva. Solo se piden órdenes pequeños.
    if not filas:
        return 1
    return sum((-1)**i * a * determinante([r[:i] + r[i+1:] for r in filas[1:]])
               for i, a in enumerate(filas[0]) if a)


def factores(mutar):
    # Las filas 2 y 3 dependen sobre Q de las primeras. Las otras forman
    # una cadena en la que el mejor vecino puede cambiar con el primo.
    filas = [(6, 0, 0, 0, 0), (0, 35, 0, 0, 0),
             (1, 1, 0, 0, 0), (7, 7, 0, 0, 0),
             (7, 7, 144, 0, 0), (49, 49, 1008, 144, 0),
             (49, 49, 1008, 144, 144)]
    previos = {4: [(2, 7, 48), (3, 1, 72)],
               5: [(4, 7, 16), (3, 7, 18)],
               6: [(5, 1, 72), (4, 7, 48)]}
    for i, lista in previos.items():
        for j, u, d in lista:
            exigir(j < i and gcd(u, d) == 1, "unidad")
            exigir(all((a-u*b) % d == 0 for a, b in zip(filas[i], filas[j])),
                   "congruencia de filas")

    def potencia(n, p):
        v = 1
        while n % p == 0:
            n //= p
            v *= p
        return v

    cuenta = 0
    for tam in (3, 4, 5):
        base = [0, 1] + list(range(4, tam+2))
        for cols in permutations(range(tam)):
            mat = [[fila[i] for i in cols] for fila in filas]
            delta = determinante([mat[i] for i in base])
            exigir(delta != 0, "prefijo singular")
            for p in (2, 3):
                copia = mat.copy()
                cobro = 1
                for i in reversed(base[2:]):
                    j, u, d = max(previos[i], key=lambda z: potencia(z[2], p))
                    copia[i] = [x-u*y for x, y in zip(copia[i], copia[j])]
                    exigir(all(x % potencia(d, p) == 0 for x in copia[i]), "resta inversa")
                    cobro *= potencia(d, p)
                exigir(delta == determinante([copia[i] for i in base]), "invariancia")
                exigir(delta % cobro == 0, "potencia de un primo")
            coste = prod((prod(ds) if mutar else lcm(*ds))
                         for ds in ([d for j, u, d in previos[i]] for i in base[2:]))
            exigir(delta % coste == 0, "producto de módulos solapados")
            cuenta += 1
    return cuenta, determinante([filas[i] for i in (0, 1, 4, 5, 6)])


def representantes(mutar):
    # Las filas representantes de 17 y 19 tienen denominadores no invertibles
    # si se expresan en las dos primeras filas. Se cobra 17 en dos filas.
    filas = [(17, 0, 0, 0, 0), (0, 19, 0, 0, 0),
             (1, 1, 0, 0, 0), (2, 3, 0, 0, 0)]
    rep = {5: 0, 7: 0, 11: 1, 13: 1, 17: 2, 19: 2, 23: 3, 29: 3}
    aristas = [(17, 5), (17, 11), (19, 23)]
    for i, (p, q) in enumerate(aristas):
        crt = [a + p*((b-a)*pow(p, -1, q) % q)
               for a, b in zip(filas[rep[p]], filas[rep[q]])]
        crt[i+2] += p*q
        if mutar and i == 2:
            crt[i+2] -= p
        filas.append(tuple(crt))
    cantidades = []
    for j in (3, 4, 5):
        indices = [0, 1] + list(range(4, j+2))
        original = [fila[:j] for fila in filas]
        delta = determinante([original[i] for i in indices])
        requeridos = Counter(v for par in aristas[:j-2] for v in par)
        for p, n in requeridos.items():
            nueva = original.copy()
            for i in indices[2:]:
                if p in aristas[i-4]:
                    nueva[i] = tuple(x-y for x, y in zip(nueva[i], original[rep[p]]))
            exigir(delta == determinante([nueva[i] for i in indices]), "fila anterior")
            exigir(delta % p**n == 0, "segundo primo de la pareja")
        precio = prod(p**n for p, n in requeridos.items())
        exigir(delta == 17*19*precio, "dos factores por fila")
        cantidades.append(precio)
    return tuple(cantidades)


def rango(filas):
    """Eliminación exacta de ecuaciones dispersas."""
    base = {}
    for ecuacion in filas:
        r = {i: Q(v) for i, v in ecuacion.items() if v}
        while r:
            i = min(r)
            c = r[i]
            if i not in base:
                base[i] = {k: v/c for k, v in r.items()}
                break
            for k, v in base[i].items():
                a = r.get(k, 0) - c*v
                if a:
                    r[k] = a
                else:
                    r.pop(k, None)
    return len(base)


def cuadrado(mutar):
    # Exactamente 10^-4 de ausencias. La columna 6 no es buena.
    n = 200
    ausentes = {(6, j) for j in (0, 2, 3)} | {(0, 1)}
    buenos = {i for i in range(n) if sum(a == i for a, b in ausentes) <= n//100}
    exigir(len(ausentes)*10000 == n*n and buenos == set(range(n)) - {6}, "ausencias")
    terminales = [(0, 0), (199, 199), (0, 199), (199, 0), (193, 9), (50, 138)]
    datos = set(terminales)

    def paso(i, h):
        a = next(k for k in range(n-h) if {k, k+h} <= buenos)
        for b in range(n-h):
            celdas = {(a, b), (a+h, b+h), (i, b), (i+h, b+h)}
            if not (celdas & ausentes):
                datos.update(celdas)
                return
        raise Fallo("comparación de diferencias")

    fijadas = {1}

    def fijar(h):
        if h in fijadas:
            return
        a = 1 if h % 2 else h//2
        b = h-a
        fijar(a)
        fijar(b)
        i = next(i for i in range(n-h) if {i, i+a, i+h} <= buenos)
        paso(i, a)
        paso(i+a, b)
        paso(i, h)
        fijadas.add(h)

    for t in terminales:
        for vertical, fin in enumerate(t):
            desde = 0
            while desde < fin:
                hasta = min(desde + n//3, fin)
                if hasta not in buenos:
                    hasta -= 1
                h = hasta - desde
                exigir(0 < h <= n//3, "longitud de comparación")
                fijar(h)
                if vertical:
                    a = next(a for a in range(n-h) if {a, a+h} <= buenos
                             and not ({(a, desde), (a+h, hasta)} & ausentes))
                    datos.update(((a, desde), (a+h, hasta)))
                    paso(a, h)
                else:
                    paso(desde, h)
                desde = hasta
    exigir(not datos & ausentes, "celda sin marca")
    # Eliminar cada constante de diagonal restando la primera celda de su grupo.
    primeras = {}
    filas = []
    for i, j in sorted(datos):
        etiqueta = (i, j) if mutar else i-j
        a, b = primeras.setdefault(etiqueta, (i, j))
        if a != i:
            filas.append({i: 1, n+j: -1, a: -1, n+b: 1})
    pedir = [{i: 1} for i, j in terminales] + [{n+j: 1} for i, j in terminales]
    dim = rango(filas + pedir) - rango(filas)
    exigir(dim == 3, "diagonales ausentes")
    exigir(rango(pedir) > dim, "dos particiones")
    return len(datos), len(fijadas), rango(pedir), dim


def conectores(mutar):
    # Los primos 29 y 31 tienen las clases 1 y 2 respectivamente.
    # Hay una lista concurrente exactamente en un extremo y otra fuera de I x Z.
    m = 840
    extremo = [(47, 1, 95), (109, 1, 219), (83, 1, 250)]
    interior = [(107, 639, 746), (89, 146, 591), (71, 117, 188), (127, 523, 777)]

    def y(x):
        return (399*x+114)//1223

    def sistema(tramos):
        aristas = {}
        rectas = []
        for j, (r, a, b) in enumerate(tramos, 2):
            exigir(primo(r) and 1 <= a <= m and 1 <= b <= m, "sitio")
            exigir(a % 29 == 1 and b % 31 == 2 and a != b and (a-b) % r == 0,
                   "contactos primos")
            exigir((y(a)-y(b)) % r != 0, "paso primitivo en r")
            for i, x in enumerate((a, b)):
                aristas[i, j] = x
            pendiente = Q(y(a)-y(b), a-b)
            rectas.append((pendiente, y(a) - pendiente*a))
        centros = set()
        for (u, v), (s, t) in combinations(rectas, 2):
            exigir(u != s, "pendientes")
            z = (t-v)/(u-s)
            centros.add((z, u*z+v))
        n = len(tramos)+2

        def resolver():
            eq = [{3*i: val, 3*i+k: 1, 3*j: -val, 3*j+k: -1}
                  for (i, j), x in aristas.items() for k, val in enumerate((x, y(x)), 1)]
            r0 = rango(eq)
            iguales = [(i, j) for i, j in combinations(range(n), 2)
                       if rango(eq+[{3*i+k: 1, 3*j+k: -1} for k in range(3)]) == r0]
            return 3*n-r0, iguales

        dimension, mismos = resolver()
        if len(centros) == 1:
            z, w = next(iter(centros))
            for r, a, b in tramos:
                exigir((z.numerator-a*z.denominator) % r == 0, "centro racional")
            fuera = sum(mutar or z not in (a, b) for r, a, b in tramos)
            exigir(fuera == (0 if z == 1 else len(tramos)), "inclusión de extremos")
            if fuera:
                exigir((z, w) == (Q(1061, 3), Q(344, 3)), "valor del centro")
        # Tras un corte se vuelven a determinar los grupos racionales.
        fases, usados = [], set()
        while aristas:
            cruces = set(aristas) - set(mismos)
            if not cruces:
                break
            fases.append(len(cruces))
            pares = set()
            for e, f in combinations(cruces, 2):
                if aristas[e] == aristas[f] or not (set(e) & set(f)):
                    continue
                p, q = sorted(set(e) ^ set(f))
                exigir((p, q) not in mismos and (p, q) not in usados, "camino cobrado dos veces")
                pares.add((p, q))
            usados.update(pares)
            for e in cruces:
                aristas.pop(e)
            mismos = resolver()[1]
        return dimension, tuple(fases)

    res = [sistema(lista) for lista in (extremo, interior, extremo+interior)]
    exigir(res == [(4, (3, 3)), (4, (8,)), (3, ())], "grupos de las transformaciones")
    return tuple(res)


def fibra(mutar):
    u, v, t0 = 420, 13, 16
    sp, hp = 5*479, 71
    ps = [q for q in range(u+1, 551) if primo(q)]
    divisores = [d for d in range(1, u+1) if u % d == 0]
    numero = 0
    for w in (1, 6, 51, 193):
        conteos = Counter(gcd(u, z) for z in range(-w, w+1) if z)
        exigir(sum(conteos.values()) == 2*w, "partición de z")
        directas = set()
        reconstruidas = set()
        for t in range(t0, 3*t0+1):
            g = gcd(u, t)
            for q in ps:
                k = v*t*q//u
                for h in (k, k+1):
                    z = u*h-v*t*q
                    exigir(gcd(u, z) == g, "divisor exacto")
                    if 0 < abs(z) <= w:
                        directas.add((t, q, h))
            pendiente = u//g
            for z in range(-w, w+1):
                if not z or gcd(u, z) != g:
                    continue
                q0 = (-z//g)*pow(v*t//g, -1, pendiente) % pendiente
                h0 = (z+v*t*q0)//u
                b = sp*h0 - hp*t*q0
                a = t//g * (sp*v-hp*u)
                exigir(pendiente*b-q0*a == sp*z//g, "resultante de la progresión")
                for q in range(q0, 551, pendiente):
                    if q in ps:
                        j = (q-q0)//pendiente
                        h = h0 + j*v*t//g
                        reconstruidas.add((t, q, h))
        exigir(directas == reconstruidas, "entero j en la fibra")
        numero += len(directas)
        cuenta = sum(2*(w//g) if mutar else conteos[g] for g in divisores)
        exigir(cuenta == 2*w, "sustituir el mcd por divisibilidad")
    exigir(numero > 0, "fibras vacías")
    return len(ps), numero


def formas(mutar):
    # Hasta 5 se criba 2j+1. De 5 a 19 se añade 11j+12.
    # Se omiten 2, 11 y 13 por la pendiente o por el resultante.
    usados = (3, 5, 7, 17, 19)
    periodo = prod(usados)
    nu = {l: 1 + (l > 5) for l in usados}
    for l in usados:
        num = sum((2*j+1) % l == 0 or (l > 5 and (11*j+12) % l == 0)
                  for j in range(l))
        exigir(num == nu[l], "raíces prohibidas")
    ds = [d for d in range(1, 20) if periodo % d == 0]

    def alfa(d):
        return prod((Q(nu[l], l) for l in usados if d % l == 0), start=Q(1))

    inv_h = {d: prod((Q(nu[l], l-nu[l]) for l in usados if d % l == 0),
                     start=Q(1)) for d in ds}
    g = sum(inv_h.values())
    pesos = {}
    for d in reversed(ds):
        mu = (-1)**sum(d % l == 0 for l in usados)
        otros = sum(alfa(j)*x for j, x in pesos.items() if j % d == 0)
        pesos[d] = (mu*inv_h[d]/g - otros)/alfa(d)
    exigir(pesos[1] == 1, "peso principal")
    escala = lcm(*(x.denominator for x in pesos.values()))
    enteros = {d: int(escala*x) for d, x in pesos.items()}
    suma = aceptadas = 0
    for j in range(-31, periodo-31):
        f, h = 2*j+1, 11*j+12
        z = gcd(f, 15)*gcd(f*h, 7*17*19)
        valor = sum(a for d, a in enteros.items() if z % d == 0)
        if gcd(f, 2*15*7*11*13*17*19) == 1 and gcd(h, 7*11*13*17*19) == 1:
            exigir(valor == escala, "cuadrado mayorante")
            aceptadas += 1
        suma += valor*valor
    teorica = sum(x*y*(alfa(d)*alfa(e) if mutar else alfa(lcm(d, e)))
                  for d, x in pesos.items() for e, y in pesos.items())
    exigir(teorica == Q(suma, periodo*escala**2) == 1/g, "diagonal de la criba")
    exigir(0 < aceptadas <= periodo/g, "cuenta cribada")
    return periodo, aceptadas, str(teorica)


def incidencias(mutar):
    # Clases auténticas. Dos concentraciones distintas y grados sin ponderar.
    m = 840
    ps = (29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
    cuentas = []
    for k in (6, len(ps)):
        clases = [set(range(1+(i >= k), m+1, p)) for i, p in enumerate(ps)]
        d = Counter(x for t in clases for x in t)
        j = sum(v*(v-1)//2 for v in d.values())
        aristas = [(a, b) for a, b in combinations(range(len(ps)), 2)
                   if clases[a] & clases[b]]
        exigir(j == len(aristas), "una arista por pareja")
        grados = Counter(i for par in aristas for i in par)
        exigir(sum(d.values()) + 2*j == sum(v*v for v in d.values()), "diagonal")
        for mascara in range(1 << len(ps)):
            indices = [i for i in range(len(ps)) if mascara >> i & 1]
            ds = Counter(x for i in indices for x in clases[i])
            h = sum(grados[i] for i in indices)
            masa = sum(ds.values())
            energia = sum(v*v for v in ds.values())
            exigir(energia <= masa + len(indices)*(len(indices)-1), "energía restringida")
            exigir(h == sum(v*(d[x]-1) for x, v in ds.items()), "grados de S")
            exigir((h+masa)**2 <= energia*(2*j+sum(d.values())), "Cauchy ponderado")
        corte = sum(v*(v-1)//2 for v in d.values() if v*m <= 100*j)
        cuentas.append((j, corte, max(d.values())))
    exigir(cuentas[1][1] == (cuentas[1][0] if mutar else 0), "masa bajo el umbral")
    return tuple(cuentas)


def ejecutar():
    ensayos = (margenes, productos, signos_arco, tres_primos, visitas, auxiliar, factores,
               representantes, cuadrado, conectores, fibra, formas, incidencias)
    if sys.argv[1:] == ["--self-test"]:
        errores = []
        for f in ensayos:
            try:
                f(True)
            except Fallo as error:
                errores.append(str(error))
            else:
                print("Mutación no detectada en", f.__name__)
                return 1
        print("VIOLATION:", ", ".join(errores))
        return 10
    if sys.argv[1:]:
        print("Uso: control.py [--self-test]")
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
