#!/usr/bin/env python3
"""B-377. Controles finitos independientes de las estimaciones asintóticas."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod


class Infraccion(Exception):
    pass


def exigir(condicion, nombre, *datos):
    if not condicion:
        raise Infraccion(nombre, *datos)


def exponentes(fallo=False):
    a, b = F(291, 500), F(5821, 10000)
    g = F(3, 2) - 2 * a
    d = F(1, 10000)
    exigir(sum(F(1, factorial(i)) for i in range(8)) > (1 + a) / a,
           "transferencia")
    exigir(g == F(336, 1000) and (b + g) / 2 == F(45905, 100000),
           "exponentes")
    exigir(g + b < 1 and 2 * g + 4 * a == 3, "raices")
    exigir(g + 10 * d < 1 - b, "fejer")
    escala = (b + g) / 2 + (0 if fallo else 100 * d)
    exigir(g + 10 * d + b - 2 * escala <= -190 * d, "celdas")
    exigir(b - a - F(15, 100) < -F(14, 100) and g > F(3, 10),
           "permutacion")
    exigir(-180 + 4 + 80 < 0 and -1 + b + 4 * d < 0, "muestreo")
    ganancia = 2 * (1 - b) - F(1, 2)
    exigir(ganancia / 2 == F(1679, 10000), "dos_nodos")
    exigir(3 * (1 - b) / 2 - F(1, 2) > F(5, 2) / 20, "seno")
    exigir(33 * (b - F(1, 2)) > 1, "malla_fina")
    return "a=0.582,b=0.5821,g=0.336"


def maximos(fallo=False):
    # Todas las partes no vacías. La clase más larga puede ser subóptima.
    n, primos = 9, (3, 5, 7)
    clases = {p: [set(range(c, n + 1, p)) for c in range(1, p + 1)]
              for p in primos}
    redondeos = 0
    for mascara in range(1, 1 << n):
        u = {j + 1 for j in range(n) if (mascara >> j) & 1}
        delta = F(len(u), n)
        a, carga = 0, 0
        for p in primos:
            densidad = max(F(len(x & u), len(x)) for x in clases[p])
            exigir(delta <= densidad <= 1, "densidad")
            a += densidad / p
            carga += max(len(x & u) for x in clases[p])
        diferencia = abs(a - F(carga, n))
        redondeos += bool(diferencia)
        exigir(diferencia <= (0 if fallo else F(len(primos), n)), "bordes")
    exigir(redondeos > 0, "sin_redondeos")
    # D log D es grande solo en el centro común para esta elección.
    grados = Counter(x for p in primos for x in clases[p][0])
    exigir([x for x in grados if grados[x] > 1] == [1], "centro")
    return redondeos


def parametros():
    m = 65537
    y = 9 * m // 10
    l0 = isqrt(2 * y * y) - y
    objetivos = (y - l0, l0)
    primos = [p for p in range(601, 812)
              if all(p % j for j in range(2, isqrt(p) + 1))]
    if len(primos) % 2:
        primos.pop()
    exigir(primos[0] ** 2 > 2 * m, "separacion")
    filas = []
    prefijos = [0, 0]
    for i, p in enumerate(primos):
        prev = prod(filas[-1]) if i % 2 else 1
        longitudes = []
        for j, t in enumerate(objetivos):
            signo = 1 if prefijos[j] <= 0 else -1
            r = t // p + signo
            while signo * (p * r - t) < p or gcd(prev, r) > 1:
                r += signo
            prefijos[j] += p * r - t
            exigir(0 < r < primos[0] and abs(prefijos[j]) <= 10 * primos[-1],
                   "prefijo", p, r)
            longitudes.append(r)
        r, l = longitudes
        exigir(r + l <= m // p and gcd(prev, p * r * l) == 1, "pareja", p)
        filas.append((p, r, l))
    return m, filas


def proyecciones(fallo=False):
    _, filas = parametros()
    total = 0
    for p, r, l in filas:
        pesos = Counter(i + j for i in range(r) for j in range(l))
        if fallo:
            del pesos[0]
        ady = [set() for _ in range(r + l)]
        for t in pesos:
            x, y = t % r, r + t % l
            ady[x].add(y)
            ady[y].add(x)
        for k in (r, l):
            masas = [0] * k
            for t, w in pesos.items():
                masas[t % k] += w
            exigir(masas == [r * l // k] * k, "marginal", p, k)
        usados = set()
        cuenta = 0
        for inicio in range(r + l):
            if inicio in usados:
                continue
            cuenta += 1
            pendientes = [inicio]
            comp = set()
            while pendientes:
                x = pendientes.pop()
                if x not in comp:
                    comp.add(x)
                    pendientes.extend(ady[x] - comp)
            i = sum(x < r for x in comp)
            exigir(i * l == (len(comp) - i) * r, "componente")
            usados.update(comp)
        exigir(len(pesos) >= r + l - cuenta, "aristas")
        total += len(pesos)
    return total


def reemplazos(fallo=False):
    # Por linealidad basta probar todos los vectores coordenados.
    cuenta = 0
    for r in range(1, 18):
        t = set(range(r))
        for i in range(r + 1):
            valor = sum(i in ((t - {q}) | {r}) for q in t)
            if not fallo:
                valor -= (r - 1) * (i in t)
            exigir(valor == r * (i == r), "reemplazo")
            cuenta += 1
    return cuenta


def multiplicar(a, b):
    c = Counter()
    for i, u in a.items():
        for j, v in b.items():
            c[i + j] += u * v
    return {i: u for i, u in c.items() if u}


def espectro(fallo=False):
    m, filas = parametros()
    usados = set()
    for p, r, l in filas:
        h = abs(r - l) + 1 if fallo else 3
        exigir(fallo or h < min(r, l, abs(r - l)), "soporte")
        # Coeficientes de Laurent de 16 h^2 W_p.
        f = {j: h - abs(j) for j in range(1 - h, h)}
        for k in (r, l):
            f = multiplicar(f, {-k: -1, 0: 2, k: -1})
        exigir(f.get(0) == 4 * h, "constante")
        exigir(sum(map(abs, f.values())) <= 16 * h * h, "norma")
        exigir(sum(v * v for v in f.values()) <= 64 * h ** 3, "varianza")
        soporte = {p * j for j in f if j}
        exigir(max(soporte) <= 2 * m and soporte.isdisjoint(usados),
               "frecuencias")
        usados.update(soporte)
    return len(usados)


def sin_reposicion(fallo=False):
    # La desigualdad (17) se aplica a v_i ya exponenciados.
    cuenta = 0
    for valores in ((1, 1, 1, 1), (2, 1, 4, 3, 5), (1, 3, 9, 4, 1, 6)):
        n = len(valores)
        media = F(sum(valores), n)
        for k in range(1, n + 1):
            suma = sum(prod(t) for t in combinations(valores, k))
            exigir(F(suma, 1 if fallo else comb(n, k)) <= media ** k,
                   "extracciones")
            cuenta += 1
    return cuenta


def correcciones(fallo=False):
    # P es la proyección sobre las frecuencias 0, m/3, 2m/3.
    m = 240
    longitud = m // 3

    def proyectar(f):
        medias = [sum(f[c::3]) / longitud for c in range(3)]
        return [medias[i % 3] for i in range(m)]

    rho = F(1, 2)
    r = [F(0)] * m
    w = [F(0)] * m
    u = set()
    for j, peso in enumerate((F(64, 73), F(8, 73), F(1, 73))):
        e = {i for i in range(m)
             if (i // 3 + j * 7) % longitud < longitud // 2 + i % 3 - 1}
        u.update(e)
        v = [peso + (0 if fallo else valor) for valor in r]
        exigir(min(v) > 0, "positividad")
        etapa = [x / rho if i in e else F(0) for i, x in enumerate(v)]
        r = proyectar([a - b for a, b in zip(v, etapa)])
        exigir(proyectar(r) == r and max(map(abs, r)) <= peso / 25,
               "contraccion")
        w = [a + b for a, b in zip(w, etapa)]
    exigir({i for i, x in enumerate(w) if x} == u, "soporte_escaso")
    exigir(proyectar([1 - x for x in w]) == r, "telescopica")
    exigir(max(map(abs, r)) > 0, "residuo_nulo")
    return len(u)


def interpolacion(fallo=False):
    # Reproducción de monomios y separación en los dos factores.
    cuenta = 0
    for k in (2, 3, 4, 5, 6, 16):
        nodos = tuple(range(-k, k + 1))
        for t in (F(-1, 3), F(0), F(2, 5)):
            coefs = [prod((t - j) / (i - j) for j in nodos if i != j)
                     for i in nodos]
            if fallo:
                coefs[0] = 0
            for grado in range(2 * k + 1):
                valor = sum(c * i ** grado for i, c in zip(nodos, coefs))
                exigir(valor == t ** grado, "lagrange")
                cuenta += 1
            exigir(sum(map(abs, coefs)) <= 2 * k + 1, "lebesgue")
    return cuenta



def seno(x, m):
    # 333/106 < pi < 355/113. Se evalúa en el punto inferior,
    # con dos sumas alternadas y la cota 1 para la derivada.
    z = F(min(x, m - x), m)
    t = z * F(333, 106)
    superior = sum((-1) ** i * t ** (2*i+1) / factorial(2*i+1)
                   for i in range(7))
    inferior = superior - t ** 15 / factorial(15)
    return inferior, superior + z * (F(355, 113) - F(333, 106))


def signo_huecos(fallo=False):
    """Los dos pesos y los dos sentidos en (30), incluidas clases largas."""
    # Machin y series alternadas para certificar el intervalo de pi.
    def arco(n, longitud):
        return sum(F((-1) ** i, (2*i+1) * n ** (2*i+1))
                   for i in range(longitud))

    minimo = 16 * arco(5, 8) - 4 * arco(239, 7)
    maximo = 16 * arco(5, 7) - 4 * arco(239, 8)
    exigir(F(333, 106) < minimo < maximo < F(355, 113), "intervalo_pi")
    cuenta = 0
    bordes = 0
    eta = F(1, 16)
    for m in (23, 31, 37, 43, 59):
        w = [seno(x, m) for x in range(m + 1)]
        for p in (5, 7, 11, 13):
            k = m // p
            for c in range(1, p + 1):
                clase = list(range(c, m + 1, p))
                exigir(len(clase) in (k, k+1), "longitud")
                for signo in (-1, 1):
                    masas = Counter(clase)
                    masas.subtract(x + signo*p for x in clase)
                    soporte = [x for x in masas if masas[x]]
                    exigir(len(soporte) == 2 and
                           all(min(abs(x), abs(m-x)) <= p for x in soporte),
                           "extremos")
                    bordes += len(clase) == k+1
                    for x in clase:
                        for y in clase:
                            j = signo * (y - x) // p
                            if j <= 0 or y < 2 * eta*m or m-y < 2 * eta*m:
                                continue
                            exigir(1 <= j <= k, "indice")
                            for resta in (0, F(1, 2)):
                                anterior = j if fallo else j-1
                                a = 1 / (eta + F(anterior*p, m)) - resta
                                b = 1 / (eta + F(j*p, m)) - resta
                                cota = w[x+signo*p][0] * a - w[x][1] * b
                                exigir(cota >= F(p, 8*m), "corchete")
                                cuenta += 1
    exigir(bordes > 0, "clases_largas")
    return cuenta


def emparejamiento(fallo=False):
    """Identidad de coeficientes sin aproximar las raíces de la unidad."""
    cuenta = 0
    m, eta = 83, F(1, 16)
    u = {x for x in range(1, m+1) if x % 4 in (0, 1)}
    huecos = {y for y in range(1, m+1)
              if y not in u and 2*eta*m <= y <= (1-2*eta)*m}
    for p in (11, 13, 17, 19, 23):
        k = m // p
        a = [1 / (eta + F(j*p, m)) - F(1, 2) for j in range(k+1)]
        for signo in (-1, 1):
            # La identidad vale para cualquier función w, aquí un polinomio.
            def peso(x):
                return F(x*(m-x), m*m)
            for x in sorted(u):
                directo = 0
                for y in huecos:
                    j, resto = divmod(signo*(y-x), p)
                    if j > 0 and not resto:
                        directo += peso(x+signo*p) * a[j-1] - peso(x) * a[j]
                ciclico = 0
                for z, valor in ((x, 1), (x+signo*p, -1)):
                    for j, coef in enumerate(a):
                        destino = z + (-signo if fallo else signo) * j*p
                        if destino % (4*m) in huecos:
                            ciclico += valor*peso(z)*coef
                exigir(ciclico == -directo, "orientacion")
                cuenta += 1
    return cuenta


CONTROLES = (
    (exponentes, "celdas"),
    (maximos, "bordes"),
    (proyecciones, "marginal"),
    (reemplazos, "reemplazo"),
    (espectro, "constante"),
    (sin_reposicion, "extracciones"),
    (correcciones, "telescopica"),
    (signo_huecos, "corchete"),
    (emparejamiento, "orientacion"),
    (interpolacion, "lagrange"),
)


def principal():
    opciones = ArgumentParser(description=__doc__)
    opciones.add_argument("--self-test", action="store_true")
    args = opciones.parse_args()
    resultados = []
    for control, esperado in CONTROLES:
        resultado = control()
        if args.self_test:
            try:
                control(True)
            except Infraccion as error:
                exigir(error.args[0] == esperado, "motivo", esperado, error)
            else:
                raise Infraccion("mutacion_no_detectada", esperado)
            resultados.append(esperado)
        else:
            resultados.append(f"{control.__name__}={resultado}")
    if args.self_test:
        print("VIOLATION:", *resultados)
        return 10
    print("CONTROL_OK", *resultados)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Infraccion as error:
        print("ERROR:", *error.args)
        raise SystemExit(1) from error
