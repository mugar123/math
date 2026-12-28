#!/usr/bin/env python3
"""Lectura B-371. Contrastes enteros independientes del programa de autor."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd, isqrt


class Fallo(Exception):
    """Falsación de un contraste."""


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def margenes():
    a, b = F(".582"), F(".5821")
    k, t, l = 1 - b, F(".7905") - b, F(".0001")
    w = k - 2*t + l
    m, h = 2*b - 1, 2*a - 1
    e3 = b - h + F(2, 3)*(b - a - k)
    e7 = b - h + F(6, 7)*(b - a - k)
    z = F(".072")
    costes = [
        k - 2*t + l - F(".0012"),
        3*k - 2*b - F(".0895"),
        2*(1-a) + b - 2*a - 2*t + F(".1627"),
        b - 4*h + F(".0739"),
        F(".01") + k + F(".145") - F(".5729"),
        F(".01") + 4*F(".145") - b - F(".0079"),
    ]
    exigir(not any(costes), "identidades de escala")
    holguras = [
        a*(1-F(".367882"))-F(".367882"),
        F(".141") - e3 - 2*w/3, F(".1399") - e3, F(".060") - e7,
        7*l - 2*(b-a) - F(".0004"),
        F(".016") - w - F(".012"),
        F(".1627") - w - F(".150"),
        F(".16") - (2*w + F(".150"))*F("1.01"),
        F(".150") - F(".141") - w/3,
        2*z - F(".1399") - F(".004"),
        2*z - m*F(5, 6), z - m*F(5, 12),
        F(".5808") - 8*z - F(".004"),
        F(".5808") - 7*m/2,
        h - z - m/3, F(".155") - F(".1515"),
        200*(b-F(".5729"))-1,
    ]
    exigir(min(holguras) > 0, "una potencia carece de margen")
    return len(costes) + len(holguras), str(min(holguras))


def filtro(alterar):
    # Basta una familia de enteros para probar la retirada de la recta.
    # El divisor 4 no puede reemplazarse por factores primos entre 2 y 4.
    q, m = 101, 2400
    listas = defaultdict(dict)
    for p in range(61, 190):
        if not primo(p) or p == q:
            continue
        for i in range(1, (m-1)//p+1):
            for t in (i, -i):
                resto = t*p % q
                exigir(p not in listas[resto], "dos testigos por etiqueta")
                listas[resto][p] = t
    cuenta = Counter()
    for x, ix in listas.items():
        for y, iy in listas.items():
            for p in ix.keys() & iy.keys():
                t, otro = ix[p], iy[p]
                g = gcd(t, otro)
                h = max(abs(t), abs(otro))//g
                if h not in (2, 3, 4, 5):
                    continue
                exigir((t*y-otro*x) % q == 0 and p*g*h < m, "testigo reducido")
                # Como 2h² < q, la representación reducida ya es mínima.
                cuenta[h] += 1
                divisores = (3,) if alterar else (3, 4)
                ambos = all(t % d and otro % d for d in divisores)
                if h in (3, 4):
                    exigir(not ambos, f"sobrevive la recta de altura {h}")
                elif ambos:
                    cuenta["borde"] += 1
    exigir(len(cuenta) == 5, "frontera sin testigos")
    return [cuenta[h] for h in (2, 3, 4, 5, "borde")]


def reloj():
    q, m = 101, 403
    propios = [p for p in range(53, 200) if primo(p) and p != q]
    opciones = {p: frozenset(t*p % q for t in range(-m//p, m//p+1)
                              if 0 < abs(t)*p < m) for p in propios}
    resultados = []
    for tasa in (lambda p: 1, lambda p: p):
        w = sum(tasa(p) for p in propios)
        # Intersecciones sucesivas de las diferencias admisibles con reposición.
        ley = {frozenset(range(1, q)): 1}
        for paso in range(1, 5):
            nueva = Counter()
            for a, peso in ley.items():
                for p in propios:
                    nueva[a & opciones[p]] += peso*tasa(p)
            ley = nueva
            exigir(sum(ley.values()) == w**paso, "normalización de relojes")
        fallo = F(w**4-ley[frozenset()], w**4)
        union = F(sum(sum(tasa(p) for p in propios if x in opciones[p])**4
                      for x in range(1, q)), w**4)
        exigir(0 < fallo < union < F(1, 2), "unión de diferencias sin margen")
        llega = F(w, w+tasa(q))**4
        semilla = (1-llega)/(1-llega*fallo)
        exigir(0 < semilla < F(8*tasa(q), w) < 1, "riesgo de muestra")
        resultados.append(str(fallo))
    return resultados


def mayorante():
    # Coeficientes enteros de potencias de una raíz q-ésima. El producto
    # de dos frecuencias se calcula por convolución cíclica sin flotantes.
    q, h = 47, 5
    ps = [p for p in range(23, 200) if primo(p) and p != q]
    peso = {p: p % 5 + 1 for p in ps}
    origen = {p: (p*p//13 + 7) % q for p in ps}
    entradas = defaultdict(Counter)
    positivos = Counter()
    directos = Counter()
    for p in ps:
        inv = pow(p, -1, q)
        for j in range(1-h, h):
            l = j*inv % q
            entradas[l][-l*origen[p] % q] += peso[p]*(h-abs(j))
        for j in range(1, h+1):
            positivos[j*inv % q] += peso[p]
            directos[j*p % q] += peso[p]
    exigir(entradas[0] == {0: h*sum(peso.values())}, "media de Fejér")
    exigir(sum(x*x for x in positivos.values()) == sum(x*x for x in directos.values()),
           "energía de las direcciones")
    for l in range(1, q):
        exigir(sum(entradas[l].values()) <= h*(positivos[l]+positivos[q-l]),
               "dos signos del mayorante")
    def energia(lista):
        c = Counter()
        for v in lista:
            for a, va in v.items():
                for b, vb in v.items():
                    c[(a-b) % q] += va*vb
        return c
    espectro = energia(entradas[l] for l in range(1, q))
    valores = []
    for r in range(q):
        serie = Counter()
        for p in ps:
            i = (r-origen[p])*pow(p, -1, q)
            for x in range(h):
                for y in range(h):
                    if x != y:
                        serie[(x-y)*i % q] += peso[p]
        valores.append(serie)
    espacial = energia(valores)
    errores = {espacial[r]-q*espectro[r] for r in range(q)}
    # La suma de todas las potencias de una raíz primitiva es cero.
    exigir(len(errores) == 1, "Parseval con traslaciones")
    return len(ps), errores.pop()


def mascaras():
    q, k = 1009, 3
    m = q*k
    ps = [p for p in range(isqrt(m)+1, m) if primo(p) and p != q]
    # Pesos en medias unidades. Clases libres y máscaras variables.
    puntos = defaultdict(dict)
    pesos = {}
    ancla = ps[0]
    for i, p in enumerate(ps):
        pesos[p] = 1 + int(i % 5 != 3)
        base = ancla if i % 2 else 0
        for j in range((m+p-1)//p):
            r = (base + p*j) % q
            w = pesos[p] if r in (0, ancla) else (p+j) % (1+pesos[p])
            if w:
                puntos[r][p] = w
    masa = {r: sum(lista.values()) for r, lista in puntos.items()}
    d = sum(pesos.values())
    picos = sorted((r for r in puntos if masa[r]**2 > 16*d*2*k),
                   key=lambda r: -masa[r])
    exigir(set(picos) == {0, ancla}, "picos no discriminados")
    usados = set()
    coste = 0
    for i, r in enumerate(picos):
        perdido = sum(w for p, w in puntos[r].items() if p in usados)
        exigir(perdido <= 3*i*2*k and masa[r]*(i+1) <= 2*d, "pérdida de pico")
        coste += perdido*masa[r]**3
        usados.update(puntos[r])
    exigir(0 < coste < 48*d**3*2*k, "pérdida vacía o fuera de cota")
    bloques = 0
    t = 1
    while t <= max(masa.values()):
        s = {r for r in masa if t <= masa[r] < 2*t}
        if s:
            bloques += 1
            segundo = 0
            cota = sum(masa[r] for r in s)
            for p in ps:
                ws = {r: puntos[r][p] for r in s if p in puntos[r]}
                segundo += F(sum(ws.values())**2, pesos[p])
                for r in ws:
                    for z in s - {r}:
                        v = (z-r)*pow(p, -1, q) % q
                        if min(v, q-v)*p < m:
                            cota += ws[r]
                        else:
                            exigir(z not in ws, "máscara sin testigo")
            exigir((t*len(s))**2 <= d*segundo <= d*cota, "expansión con máscaras")
        t *= 2
    return bloques, len(usados), coste


def visitantes():
    q, m = 2029, 2250000
    ps = [p for p in range(1501, 15001) if primo(p) and p != q]
    factores = [2, 3, 5, 7]
    indices = [i for i in range(1, 211) if 210 % i == 0]
    sitios = range(53, m+1, q)
    k = len(sitios)
    buenos = sum(m <= 4*x <= 2*m for x in sitios)
    resultados = []
    for h in (1, 2):
        entradas = defaultdict(lambda: defaultdict(set))
        previstos = 0
        for p in ps:
            limite = m//(100*p)
            for t in range(1, limite+1):
                c = sum(t % l == 0 for l in factores)
                previstos += 2**(4-c)*sum(comb(c, j) for j in range(h, c+1))
                for i in indices:
                    if sum(gcd(i, t) % l == 0 for l in factores) >= h:
                        beta = p*t*pow(i, -1, q) % q
                        entradas[beta][i].add(p)
        sumas = Counter()
        tamanos = Counter()
        frecuentes = simultaneos = 0
        for beta, grupos in entradas.items():
            tamanos[beta] = len(set().union(*grupos.values()))
            total = sum(map(len, grupos.values()))
            frecuentes += total - tamanos[beta]
            for i, grupo in grupos.items():
                n = len(grupo)
                exigir((n-1)*100*q <= m, "cota por índice")
                simultaneos += n*(n-1)
                # Cota inferior por sitio de origen admisible. Otra etiqueta
                # puede prohibir un sitio en origen y otro en destino.
                prob = F(buenos*(k-1-2*(n-1)), k*(k-1))
                exigir(prob >= F(1, 5), "pérdida de posiciones")
                sumas[beta] += prob*n
        exigir(previstos == frecuentes + sum(tamanos.values()), "media de visitantes")
        exigir(frecuentes > 0, "ningún visitante compartido")
        media = sum(sumas.values())/(q-1)
        precio = media*(q-1)/(2*sum(tamanos.values()))
        elegibles = [b for b in entradas if sumas[b]-precio*tamanos[b] >= media/4]
        exigir(0 < media <= 8*k*len(indices)*F(len(elegibles), q-1),
               "selección simultánea de tamaño y retención")
        resultados.append((previstos, frecuentes, simultaneos, len(elegibles)))
    return resultados


def principal():
    analizador = ArgumentParser(description=__doc__)
    analizador.add_argument("--self-test", action="store_true",
                            help="suprimir solo divisores primos")
    opciones = analizador.parse_args()
    try:
        datos = (margenes(), filtro(opciones.self_test), reloj(), mayorante(),
                 mascaras(), visitantes())
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", *datos)
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
