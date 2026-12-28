#!/usr/bin/env python3
"""B-363. Contraste de firmas, divisor fijo, mínimos y cortes con enteros."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from json import loads
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
import re
import tomllib

RAIZ = Path(__file__).resolve().parents[3]
LECTURA = RAIZ / "research/statement_checks/lectura32"
AUTOR = RAIZ / "research/packets/divisor_fijo_lean"
REGISTRO = RAIZ / "research/lean/9-divisor.log"
CLAVE = "Erdos688.Fixed"
MODULOS = "Divisor Lift Cost Log Criterion Factorial Head Total Slice".split()
ARCHIVOS = {
    LECTURA / "lectura.md": "53ccee24d3bf45dfbce44eb228a45d917820d30e09233c7b420ce8cab17255ac",
    LECTURA / "fuentes.sha256": "2fc426eb286be009f390e2f095b84a6bdfdc9307c7cd520979029bb11803e53e",
    LECTURA / "premisas.sha256": "938dfccb440df6d48dd85d72d927ac2f538bc37cc85dde488e99e44108eeec53",
    AUTOR / "informe.md": "809c523d4fc1d625ec18751ce2a3acc56bcf665c56022f2f695dd278268022b4",
    AUTOR / "verificar.py": "a98de3e5d7b79cfd9d51d3fc816e521fb41922180d872c02d28a1fcfc1bff4fa",
    AUTOR / "gate0_receipt.json": "74c82687705192aabee1bf5527bbb63d44db617dc58cea453745bceb56195f0b",
    REGISTRO: "0e54e544afe34190bcde0af222609b9648c190c0f8cd00fd34bc91b5d034a992",
}


class Fallo(Exception):
    """Una discrepancia en un contraste."""


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def huella(fichero):
    return sha256(fichero.read_bytes()).hexdigest()


def fuentes():
    for ruta, h in ARCHIVOS.items():
        exigir(huella(ruta) == h, ruta.name)
    for nombre in ("fuentes.sha256", "premisas.sha256"):
        for linea in (LECTURA / nombre).read_text().splitlines():
            h, ruta = linea.split("  ")
            base = RAIZ if ruta.endswith(".lean") else LECTURA
            exigir(huella(base / ruta) == h, ruta)
    # Huella del conjunto de fuentes alcanzadas por las importaciones locales.
    pendientes = ["FixedSlice"]
    vistos = set()
    while pendientes:
        nombre = pendientes.pop()
        if nombre.split(".")[0] in ("Mathlib", "Lean", "Std", "Init"):
            continue
        ruta = nombre.replace(".", "/") + ".lean"
        if ruta not in vistos:
            vistos.add(ruta)
            texto = (RAIZ / ruta).read_text()
            pendientes.extend(re.findall(r"^import ([\w.]+)$", texto, re.M))
    lista = "".join(f"{huella(RAIZ / p)}  {p}\n" for p in sorted(vistos))
    exigir(len(vistos) == 166 and sha256(lista.encode()).hexdigest() ==
           "c86c5f7b6268ed39d05d1f5220fdc633eacf513ca4acf7ebc82054647817604c",
           "importaciones")
    registro = REGISTRO.read_text()
    lake = tomllib.loads((RAIZ / "lakefile.toml").read_text())
    bibliotecas = {lib["name"] for lib in lake["lean_lib"]}
    todos = set()
    for sufijo in MODULOS:
        nombre = "Fixed" + sufijo
        ruta = RAIZ / (nombre + ".lean")
        texto = ruta.read_text()
        teoremas = re.findall(r"^theorem (\w+)\b", texto, re.M)
        impresos = re.findall(r"^#print axioms (\w+)$", texto, re.M)
        exigir(sorted(teoremas) == sorted(impresos), "impresión")
        exigir(nombre in bibliotecas and nombre in lake["defaultTargets"], "registro Lake")
        exigir(f"{huella(ruta)}  {ruta.name}\n" in registro and
               f"replaying {nombre}\n" in registro, "registro de reproducción")
        todos.update(teoremas)
    salidas = re.findall(r"^'Erdos688\.Fixed\.(\w+)' depends on axioms: \[(.*)\]$",
                         registro, re.M)
    exigir(len(salidas) == len(todos) == 51 and set(dict(salidas)) == todos, "registro")
    for nombre, salida in salidas:
        esperado = "propext, Quot.sound" if nombre == "dvd_difference" else (
            "propext, Classical.choice, Quot.sound")
        exigir(salida == esperado, "axiomas impresos")
    for archivo in ("auditar.py", "research/lean/compuerta.sh"):
        texto = (RAIZ / archivo).read_text()
        for nombre in todos:
            exigir(re.search(r"\bErdos688\.Fixed\." + nombre + r"\b", texto), archivo)


def firmas(error=""):
    """Cada fragmento incluye el tipo entero o el cuerpo completo de la definición."""
    cuenta = []
    for archivo in ("tipos.txt", "premisas.txt"):
        texto = (LECTURA / archivo).read_text().rstrip()
        if error == "firma":
            texto = texto.replace("t^2 / (Real.exp 1 - 1)", "t / (Real.exp 1 - 1)")
        cabecera, *trozos = texto.split("\n\n")
        trozos = iter(trozos)
        ndef = nteo = 0
        for linea in cabecera.splitlines()[1:]:
            fichero, ambito, nombres = linea.split(" · ")
            fuente = (RAIZ / fichero).read_text()
            if ambito == CLAVE:
                reales = re.findall(r"^(?:noncomputable )?(?:def|theorem) (\w+)\b",
                                    fuente, re.M)
                exigir(nombres.split() == reales, "lista de declaraciones")
            for nombre in nombres.split():
                trozo = next(trozos)
                patron = r"^(?:noncomputable )?(def|theorem) " + nombre + r"\b"
                encontro, = re.finditer(patron, fuente, re.M)
                i = encontro.start()
                espacios = re.findall(r"^(?:namespace|end) [\w.]+$", fuente[:i], re.M)
                exigir(espacios[-1] == "namespace " + ambito, "ámbito")
                exigir(fuente.startswith(trozo, i), "firma")
                resto = fuente[i+len(trozo):]
                if encontro.group(1) == "theorem":
                    nteo += 1
                    exigir(resto.startswith(" :="), "tipo truncado")
                else:
                    ndef += 1
                    exigir(re.match(r"\n(?:\n|/--|(?:noncomputable )?def |theorem )", resto),
                           "definición truncada")
        exigir(not list(trozos), "fragmentos sobrantes")
        cuenta.extend((ndef, nteo))
    exigir(cuenta == [30, 51, 0, 15], "recuento")
    return sum(cuenta)


@cache
def primos(m):
    return tuple(p for p in range(2, m+1) if all(p % j for j in range(2, isqrt(p)+1)))


def puntos(bits):
    return tuple(j+1 for j in range(bits.bit_length()) if (bits >> j) & 1)


@cache
def base_binomial(t):
    # Multiplicar por X-x en la base de binomiales sin evaluar en raíces.
    if not t:
        return (1,)
    x = t[-1]
    anterior = base_binomial(t[:-1]) + (0,)
    return tuple((j-x)*u + j*anterior[j-1] for j, u in enumerate(anterior))


@cache
def orden_local(t, p):
    # Cada rama corresponde a todos los z enteros de una clase módulo p.
    if len(t) < p:
        return 0
    ramas = [[] for _ in range(p)]
    for x in t:
        ramas[x % p].append(x // p)
    if not all(ramas):
        return 0
    return min(len(r) + orden_local(tuple(r), p) for r in ramas)


def orden(g, p):
    exigir(g > 0 and p >= 2, "cero")
    u = 0
    while g % p == 0:
        g //= p
        u += 1
    return u


def comparar(t, p, g, error=""):
    u = orden_local(t, p)
    exigir(u == orden(g, p), "recursión por clases")
    clases = [[] for _ in range(p)]
    for x in t:
        clases[x % p].append(x // p)
    k = min(map(len, clases))
    libre = any(len(r) == k and len({j % p for j in r}) < p for r in clases)
    exigir(u >= k and (u == 0) == (k == 0), "clase libre")
    exigir((u == k) == libre, "levantamientos")
    if len(t) < p*p or error == "cuadrado":
        exigir(u == k, "cuadrado")
    return u > k


def divisores():
    datos = []
    aristas = 0
    for bits in range(1 << 12):
        t = puntos(bits)
        d = len(t)
        coef = base_binomial(t)
        g = gcd(*coef)
        exigir(coef[-1] == factorial(d) and factorial(d) % g == 0, "factorial")
        for z in (-d-1, -1, 0, d, d+3):
            y = sum(u * (comb(z, j) if z >= 0 else (-1)**j * comb(-z+j-1, j))
                    for j, u in enumerate(coef))
            exigir(y == prod(z-x for x in t) and y % g == 0, "signo")
        for j in t:
            anterior = datos[bits ^ (1 << (j-1))][0]
            exigir(g % anterior == 0 and lcm(*range(1, d+1)) % (g//anterior) == 0,
                   "una raíz adicional")
            aristas += 1
        datos.append((g, {p: orden(g, p) for p in primos(14)}))
    conteo = [0]*4
    for m in range(13):
        for bits in range(1 << m):
            t = puntos(bits)
            for p in primos(m+2):
                estricto = comparar(t, p, datos[bits][0])
                conteo[0] += 1
                conteo[1] += estricto
                conteo[2] += m < p*p
                conteo[3] += (m >= p*p > len(t))
    exigir(conteo[:3] == [46549, 4294, 30693], "recuento de valuaciones")
    return datos, [aristas, *conteo]


@cache
def clases(m, p):
    return tuple(sum(1 << (x-1) for x in range(1, m+1) if x % p == r)
                 for r in range(p))


@cache
def uniones(m, familia):
    if not familia:
        return Counter({0: 1})
    c = Counter()
    for sitio, peso in uniones(m, familia[:-1]).items():
        for resto in clases(m, familia[-1]):
            c[sitio | resto] += peso
    exigir(sum(c.values()) == prod(familia), "asignaciones")
    return c


def coste(m, familia, s, datos, error=""):
    t = ((1 << m)-1) ^ s
    if error == "complemento":
        t = s
    ordenes = datos[t][1]
    return s.bit_count() + sum(ordenes[p] for p in familia)


def extremo(m, familia, datos, error=""):
    valor = coste(m, familia, (1 << m)-1 if error == "vacío" else 0, datos)
    exigir(valor == sum(orden(factorial(m), p) for p in familia), "vacío")
    return valor


def cotejar_correccion(vector, primera):
    """Tras calcular los costes propios, cotejar el recibo y la perturbación ajena."""
    exigir(vector == [138, 10579, 48, 48, 44], "franjas del autor")
    exigir(primera == (4, (2,), 4, 3), "primera inversión")
    recibo = loads((AUTOR / "gate0_receipt.json").read_text())
    salida = recibo["stdout_tail"]
    exigir(recibo["script"] == "verificar.py" and
           recibo["script_sha256"] == huella(AUTOR / "verificar.py") and
           recibo["status"] == "pass" and recibo["exit_code"] == 0 and
           not recibo["stdout_truncated"] and recibo["stdout_bytes"] == len(salida.encode()) and
           recibo["stdout_sha256"] == sha256(salida.encode()).hexdigest(), "recibo")
    negativa = "VIOLATION: igualdad, corte, extremo, vacío, margen, grado\n"
    exigir(str(vector) in salida and salida+negativa in (AUTOR / "informe.md").read_text(),
           "salidas del autor")
    # La sola etiqueta «vacío» en el texto de salida no identifica la causa ni el caso.
    autor = run_path(str(AUTOR / "verificar.py"))
    try:
        autor["minimization"]("vacío")
    except autor["Violation"] as fallo:
        exigir(str(fallo) == "coste de S vacío", "motivo de la inversión")
        traza = fallo.__traceback__
        while traza and traza.tb_frame.f_code is not autor["minimization"].__code__:
            traza = traza.tb_next
        exigir(traza is not None, "origen de la inversión")
        v = traza.tb_frame.f_locals
        exigir((v["m"], tuple(v["band"]), v["empty"], v["zero"]) == primera and
               v["empty"] == v["costs"][0] and v["zero"] == v["costs"][-1],
               "caso de la inversión")
    else:
        raise Fallo("inversión del autor no detectada")


def minimos(datos):
    casos = elecciones = marcas = pequenas = revisadas = 0
    bandas = asignaciones = estrictas = 0
    primera = None
    for m in range(13):
        todos = (1 << m)-1
        ps = primos(m)
        for k in range(len(ps)+1):
            for familia in combinations(ps, k):
                un = uniones(m, familia)
                mu = min(u.bit_count() for u in un)
                exigir(mu == min(coste(m, familia, s, datos) for s in range(todos+1)),
                       "dos mínimos")
                for u in un:
                    exigir(coste(m, familia, u, datos) == u.bit_count(), "coste de la unión")
                casos += 1
                elecciones += sum(un.values())
                marcas += len(un)
        if not m:
            continue
        for i in range(len(ps)+1):
            for j in range(i, len(ps)+1):
                familia = ps[i:j]
                bandas += 1
                asignaciones += sum(uniones(m, familia).values())
                if not any(p*p <= m for p in familia):
                    continue
                vacio = extremo(m, familia, datos)
                lleno = coste(m, familia, todos, datos)
                mu = min(u.bit_count() for u in uniones(m, familia))
                exigir(mu <= sum(m//p for p in familia) < vacio, "primo pequeño")
                pequenas += 1
                estrictas += mu < vacio
                revisadas += vacio != lleno
                if primera is None and vacio != lleno:
                    primera = m, familia, lleno, vacio
    cotejar_correccion([bandas, asignaciones, pequenas, estrictas, revisadas], primera)
    return [casos, elecciones, marcas, pequenas, revisadas]


def banda(m, a, b, error=""):
    """Exponentes racionales entre cero y uno. Se calculan primero ambos pisos."""
    def piso(u):
        return max(j for j in range(m+1) if j**u.denominator <= m**u.numerator)

    l, h = piso(a), piso(b)
    seleccion = tuple(p for p in primos(m) if l - (error == "izquierdo") < p
                      <= h - (error == "derecho"))
    q = lcm(a.denominator, b.denominator)
    exacta = tuple(p for p in primos(m) if m**int(a*q) < p**q <= m**int(b*q))
    exigir(seleccion == exacta, "banda")
    return seleccion


def tamano(m, t, error=""):
    d = int(t*m) + (error == "piso")
    exigir(d <= t*m < d+1, "piso")
    return d


def cortes(datos):
    casos = pruebas = libres = septima = 0
    ejemplos = ((Q(0), Q(1, 7)), (Q(1, 2), Q(1, 2)),
                (Q(2, 3), Q(6, 7)), (Q(3, 5), Q(5, 6)), (Q(1), Q(3, 4)))
    for m in range(1, 13):
        i = (1 << m)-1
        for a, b in ((Q(0), Q(1, 2)), (Q(1, 2), Q(1)), (Q(3, 4), Q(99, 100)),
                     (Q(2, 3), Q(1)), (Q(1), Q(1)), (Q(2, 3), Q(1, 3))):
            familia = banda(m, a, b)
            mu = min(u.bit_count() for u in uniones(m, familia))
            for s in range(i+1):
                g, vp = datos[i ^ s]
                parte = prod(p**vp[p] for p in familia)
                n = sum(vp[p] for p in familia)
                exigir(g % parte == 0 and
                       m**(a.numerator*n) <= parte**a.denominator and
                       parte**b.denominator <= m**(b.numerator*n), "logaritmos")
                exigir(m**(a.numerator*max(0, mu-s.bit_count())) <= parte**a.denominator,
                       "presupuesto")
                casos += 1
        for a, t in ejemplos:
            familia = banda(m, a, Q(1))
            d = tamano(m, t)
            cabeza = prod(p**orden(factorial(d), p) for p in primos(m) if p not in familia)
            for u, multiplicidad in uniones(m, familia).items():
                if u.bit_count() >= (1-t)*m:
                    continue
                huecos = puntos(i ^ u)
                exigir(len(huecos) > t*m >= d, "huecos")
                libres += multiplicidad
                for raices in combinations(huecos, d):
                    bits = sum(1 << (x-1) for x in raices)
                    exigir(bits.bit_count() == d and not (bits & u), "testigo")
                    g = datos[bits][0]
                    exigir(gcd(g, prod(familia)) == 1 and cabeza % g == 0, "parte grande")
                    pruebas += 1
                    septima += t == Q(6, 7) and d > 0 and bool(familia)
    exigir(septima > 0, "sección de seis séptimos")
    return [casos, libres, pruebas, septima]


def pago(n, familia, restos, error=""):
    grados = [sum(x % p == z for p, z in zip(familia, restos)) for x in range(1, n+1)]
    w = sum(max(0, d-1) for d in grados)
    h = grados.count(0)
    ganados = suma = 0
    for p, z in reversed(list(zip(familia, restos))):
        fila = clases(n, p)[z]
        if error == "propio":
            ganados |= fila
        suma += (fila & ganados).bit_count()
        ganados |= fila
    exigir(w == suma, "propio")
    exigir(n + w == h + sum(grados) <= h + sum((n+p-1)//p for p in familia), "incidencias")
    return w, h


def traslado(n, p, familia, restos, error=""):
    m = n//p+1
    r = (restos[0]-1) % p+1
    socios = list(zip(familia, restos[1:]))
    indices = set()
    for q, z in socios:
        y = 1 + (z-r)*pow(p, -1, q)
        indices.update(i for i in range(1, m+1) if (i-y) % q == 0)
    reales = {x for x in range(1, n+1) if x % p == restos[0]
              and any(x % q == z for q, z in socios)}
    vuelta = {r+p*(i-1) for i in indices}
    exigir({x for x in vuelta if x <= n} == reales, "traslado")
    exigir(len(indices) <= len(reales) + int(error != "último"), "último")
    return len(indices) - len(reales)


def filas():
    exigir((1 << 2)-1 not in uniones(2, (2,)), "sin cobertura")
    exigir(7 in uniones(3, (2, 3)) and 7 not in uniones(3, (3,)), "supremo")
    for c, esperado in ((Q(11, 30), 0), (Q(9, 25), 2)):
        ps = banda(21, c, Q(1))
        exigir(pago(21, ps, (0,)*len(ps))[0] == esperado, "corte efectivo")
    pagos = casos = fuera = 0
    for n, p in ((12, 3), (27, 3), (43, 5), (75, 5)):
        socios = tuple(q for q in primos(n//p+1) if q > p)
        familia = (p,) + socios
        for z in product(*(range(q) for q in familia)):
            pagos += pago(n, familia, z)[0]
            fuera += traslado(n, p, socios, z)
            casos += 1
    exigir(fuera > 0, "extremo perdido")
    return [casos, fuera, pagos]


def intervalo_log(x):
    # Para u = x^(1/2^64), 1-1/u <= log u <= u-1. Raíces por enteros.
    exigir(x > 0, "logaritmo")
    b = 1 << 160
    izq = x.numerator*b // x.denominator
    der = izq+1
    for _ in range(64):
        izq = isqrt(b*izq)
        der = isqrt(b*der)+1
    exigir(izq > 0, "precisión")
    return (1 << 64)*(1-Q(b, izq)), (1 << 64)*(Q(der, b)-1)


def margen(a, delta, c, error=""):
    v = a/(1+a)
    s = a/(1+a-delta)
    exigir(0 < delta <= 1-a and 0 < c < v < s < 1 and Q(60, 103) < a, "parámetros")
    l1 = intervalo_log(c)
    l2 = intervalo_log(v/c)
    l3 = intervalo_log(s/v)
    l4 = intervalo_log((1-v)/(1-s))
    r = []
    for j in (0, 1):
        extra = l3[j] - (1-delta)/a * l4[1-j]
        r.append(1+l1[j]+delta*l2[j] + (0 if error == "cola" else extra))
    exigir(0 < r[0] <= r[1], "cola")
    parte = [int(x*10**12) for x in r]
    exigir(parte[0] == parte[1], "precisión del corte")
    return parte[0]


def umbral(error=""):
    t, a, gamma = Q(3, 4), Q(11, 25), Q(1, 3)
    menor = sum((Q(1, factorial(j)) for j in range(6)), Q())
    mayor = sum((Q(1, factorial(j)) for j in range(4)), Q()) + Q(5, 96)
    exigir(menor == Q(163, 60) and mayor < Q(11, 4), "e")
    exigir((1 if error == "desplazado" else t)/(menor-1) < a < 1/(mayor-1),
           "desplazado")
    if error == "holgura":
        gamma = a*t
    exigir(t*t/(menor-1) < a*t < gamma < t/(mayor-1), "holgura")


def cifras():
    umbral()
    d, c = Q(10504, 100000), Q(9, 25)
    f, k = Q(1, 7), Q(359986, 1000000)
    a = Q(33333, 50000)
    exigir(a*(1-f) == Q(99999, 175000) < Q(4, 7), "umbral del anexo")
    return [margen(Q(3, 4), d, c), margen(Q(2, 3), f, k),
            margen(a, f, k), margen(Q(749999, 1000000), d, c)]


def levantamiento(error=""):
    t, p = (1, 4), 2
    z = 0 if error == "resto" else 2
    exigir(z not in t and z < p*p and all((z-x) % (p*p) != 0 for x in t), "resto")
    exigir(orden(abs(prod(z-x for x in t)), p) == orden_local(t, p), "valor exacto")


def mutaciones():
    # M = 2, T vacío, {1}, {2}, {1,2}. N(T) vale 1,1,1,2.
    tabla = [(1, {2: 0})]*3 + [(2, {2: 1})]

    def unir():
        exigir(coste(2, (2,), 0, tabla, "complemento") == 1, "complemento")

    ensayos = (
        ("firma", lambda: firmas("firma")),
        ("cero", lambda: orden(0, 2)),
        ("cuadrado", lambda: comparar((1, 2, 3, 4), 2, 24, "cuadrado")),
        ("resto", lambda: levantamiento("resto")),
        ("complemento", unir),
        ("vacío", lambda: extremo(2, (2,), tabla, "vacío")),
        ("izquierdo", lambda: banda(4, Q(1, 2), Q(1), "izquierdo")),
        ("derecho", lambda: banda(4, Q(0), Q(1, 2), "derecho")),
        ("piso", lambda: tamano(8, Q(6, 7), "piso")),
        ("propio", lambda: pago(5, (2, 3), (1, 1), "propio")),
        ("último", lambda: traslado(12, 3, (5,), (0, 0), "último")),
        ("desplazado", lambda: umbral("desplazado")),
        ("holgura", lambda: umbral("holgura")),
        ("cola", lambda: margen(Q(2, 3), Q(1, 7), Q(359986, 1000000), "cola")),
    )
    detectados = []
    for nombre, ejecutar in ensayos:
        try:
            ejecutar()
        except Fallo as error:
            causa = "banda" if nombre in ("izquierdo", "derecho") else nombre
            exigir(str(error) == causa, "fallo ajeno a la mutación")
            detectados.append(nombre)
        else:
            raise Fallo("alteración no detectada en " + nombre)
    return ", ".join(detectados)


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true")
    opciones = cli.parse_args()
    fuentes()
    if opciones.self_test:
        print("VIOLATION:", mutaciones())
        return 10
    total = firmas()
    levantamiento()
    datos, cuenta = divisores()
    print("CONTROL_OK", total, cuenta, minimos(datos), cortes(datos), filas(), cifras())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
