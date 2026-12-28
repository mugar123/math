#!/usr/bin/env python3
"""B-356. Cotejo de firmas, recuentos en enteros y encierros racionales."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import product
from math import factorial, isqrt, prod
from pathlib import Path
import re
import tomllib

RAIZ = Path(__file__).resolve().parents[3]
LECTURA = RAIZ / "research/statement_checks/lectura31"
AUTOR = RAIZ / "research/packets/umbral_general_lean"
AMBITO = "Erdos688.RowFraction"
ARCHIVOS = {
    LECTURA / "lectura.md": "e2e311ea3dd18c3c3bc987ca5e0b05366c65db6a7b0940b44852a773fa4550cf",
    LECTURA / "tipos.txt": "667f0ef868100075462d600171fd8e384481be67df0081948db4a641098d2587",
    LECTURA / "premisas.txt": "97f7625c6557c1c9001fa5b8ff518b28073039ccc572805a687d818c646c0035",
    LECTURA / "fuentes.sha256": "d3ee42450f2287fdc91de25c156ba3e83973a76db28d302255cdc6f9bedc0501",
    LECTURA / "premisas.sha256": "6e695da2bbe0c1157e2b670d4064188b3ea20780b16839e11d90a1802006877b",
    LECTURA / "lectura.sha256": "bc56e19e11f6f39646a453712cd7dc830b275935806e6c42792df0651c552453",
    LECTURA / "extraer.py": "38937b7fe224f2fc35690b99ec8bd3de7f17e3be952ae62942f4182188215d77",
    AUTOR / "informe.md": "b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30",
    AUTOR / "verificar.py": "2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221",
}


class Fallo(Exception):
    """Una discrepancia con el dato de control."""


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def huella(fichero):
    return sha256(fichero.read_bytes()).hexdigest()


def cierre(raices):
    """Solo las importaciones locales. No se leen compilados ni herramientas de Lean."""
    pendientes = list(raices)
    ficheros = set()
    while pendientes:
        nombre = pendientes.pop()
        if nombre.split(".")[0] in ("Mathlib", "Std", "Init", "Lean"):
            continue
        ruta = nombre.replace(".", "/") + ".lean"
        if ruta not in ficheros:
            ficheros.add(ruta)
            texto = (RAIZ / ruta).read_text()
            pendientes.extend(re.findall(r"^import ([\w.]+)$", texto, re.M))
    lista = "".join(f"{huella(RAIZ / p)}  {p}\n" for p in sorted(ficheros))
    return len(ficheros), sha256(lista.encode()).hexdigest()


def fuentes():
    for fichero, h in ARCHIVOS.items():
        exigir(huella(fichero) == h, str(fichero.relative_to(RAIZ)))
    for nombre in ("fuentes", "premisas", "lectura"):
        for linea in (LECTURA / (nombre + ".sha256")).read_text().splitlines():
            h, ruta = linea.split("  ")
            base = LECTURA if ruta in ("tipos.txt", "premisas.txt") else RAIZ
            exigir(huella(base / ruta) == h, ruta)
    lista = re.findall(r"^([0-9a-f]{64})  (\S+)$", (AUTOR / "informe.md").read_text(), re.M)
    exigir(len(lista) == len({p for h, p in lista}) == 43, "fuentes del apartado 7")
    for h, p in lista:
        exigir(huella(RAIZ / p) == h, p)
    exigir(cierre(["RowFractionNumbers"]) ==
           (157, "707a5f1c08f34e99425587d33a1568748001685514bdb79a4d44a073a8a320c4"),
           "cierre de la prueba")
    exigir(cierre(["RowFractionNumbers", "SeventhResult"]) ==
           (169, "967c3dd849e4e90f43353c46bfbdb78c307e46a65966edc2cb774a3587b13449"),
           "cierre con el antecedente")


def cotejar(texto, ambito, nombre, trozo):
    """Comprueba el final del tipo o del cuerpo, sin usar el extractor de las firmas."""
    cabecera = r"^(?:noncomputable )?(def|theorem) " + re.escape(nombre) + r"\b"
    apariciones = list(re.finditer(cabecera, texto, re.M))
    exigir(len(apariciones) == 1, "identificador " + nombre)
    inicio = apariciones[0].start()
    espacios = re.findall(r"^(?:namespace|end) [\w.]+$", texto[:inicio], re.M)
    exigir(espacios and espacios[-1] == "namespace " + ambito, "ámbito " + nombre)
    exigir(texto.startswith(trozo, inicio), "firma " + nombre)
    resto = texto[inicio + len(trozo):]
    tipo = apariciones[0][1]
    if tipo == "theorem":
        exigir(resto.startswith(" :="), "tipo truncado " + nombre)
    else:
        exigir(re.match(r"\n(?:\S|\n|\Z)", resto), "cuerpo truncado " + nombre)
    return tipo


def firmas():
    recuento = Counter()
    publicos = []
    modulos = []
    for nombre in ("tipos", "premisas"):
        indice, *trozos = (LECTURA / (nombre + ".txt")).read_text().rstrip().split("\n\n")
        posicion = 0
        for renglon in indice.splitlines()[1:]:
            ruta, ambito, nombres = renglon.split(" · ")
            fuente = (RAIZ / ruta).read_text()
            actuales = []
            for decl in nombres.split():
                tipo = cotejar(fuente, ambito, decl, trozos[posicion])
                recuento[nombre, tipo] += 1
                posicion += 1
                if ambito == AMBITO and tipo == "theorem":
                    actuales.append(decl)
            if ambito == AMBITO:
                modulos.append(Path(ruta).stem)
                publicos.extend(actuales)
                exigir(actuales == re.findall(r"^theorem (\w+)\b", fuente, re.M), ruta)
                exigir(actuales == re.findall(r"^#print axioms (\w+)$", fuente, re.M), ruta)
                exigir(not re.search(r"\b(?:sorry|admit|axiom|unsafe|native_decide)\b", fuente),
                       "declaración inesperada " + ruta)
        exigir(posicion == len(trozos), "índice incompleto")
    exigir(recuento == {("tipos", "def"): 35, ("tipos", "theorem"): 48,
                         ("premisas", "theorem"): 23}, "cantidad de declaraciones")
    exigir(len(set(publicos)) == len(publicos) == 43 and len(set(modulos)) == 9, "inventario")
    for ruta in ("auditar.py", "research/lean/compuerta.sh"):
        nombres = re.findall(r"Erdos688\.RowFraction\.(\w+)", (RAIZ / ruta).read_text())
        exigir(all(nombres.count(t) == 1 for t in publicos), "registro en " + ruta)
    config = tomllib.loads((RAIZ / "lakefile.toml").read_text())
    for registro in [config["defaultTargets"], [d["name"] for d in config["lean_lib"]]]:
        exigir(all(registro.count(m) == 1 for m in modulos), "registro de módulos")
    return sum(recuento.values())


@cache
def primos(n):
    tabla = [True] * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if tabla[p]:
            for i in range(p*p, n + 1, p):
                tabla[i] = False
    return tuple(i for i in range(2, n+1) if tabla[i])


def banda(n, a, b=Q(1), fallo=""):
    """Comparaciones enteras para 0 ≤ a ≤ b ≤ 1."""
    exigir(0 <= a <= b <= 1, "exponentes de ensayo")
    return tuple(p for p in primos(n)
                 if p**a.denominator > n**a.numerator - int(fallo == "izquierdo")
                 and p**b.denominator <= n**b.numerator - int(fallo == "derecho"))


@cache
def clases(m, p):
    valores = [0] * p
    for i in range(1, m + 1):
        valores[i % p] |= 1 << (i-1)
    return tuple(valores)


@cache
def extremos(m, modulos):
    """Distribución exacta por unión de clases, conservando el número de elecciones."""
    tabla = {0: 1}
    for q in modulos:
        sucesora = Counter()
        for u, veces in tabla.items():
            for clase in clases(m, q):
                sucesora[u | clase] += veces
        tabla = sucesora
    vectores = prod(modulos)
    exigir(sum(tabla.values()) == vectores, "cantidad de vectores")
    omitidos = sum((m - u.bit_count()) * veces for u, veces in tabla.items())
    exigir(omitidos == m * prod(q - 1 for q in modulos), "primer momento de huecos")
    return min(u.bit_count() for u in tabla), max(u.bit_count() for u in tabla)


def bordes(fallo=""):
    # En n=8 el mismo 2 es el extremo superior de la primera banda e inferior de la segunda.
    exigir(2 in banda(8, Q(1, 4), Q(1, 3), fallo), "derecho")
    exigir(2 not in banda(8, Q(1, 3), Q(1, 2), fallo), "izquierdo")
    exigir(extremos(2, (2,))[1] < 2, "supremo vacío")
    exigir(extremos(3, (2, 3))[1] == 3 > extremos(3, (3,))[1], "supremo abierto")
    exigir(extremos(8, (5, 7)) == (1, 4), "mínimo frente a una sola elección")
    # El coste por encima de 9/25 no se puede tomar de la familia más grande.
    for c, esperado in ((Q(9, 25), 2), (Q(11, 30), 0)):
        ps = banda(21, Q(9, 25) if fallo == "corte" else c)
        w = sum(max(0, sum(x % p == 0 for p in ps)-1) for x in range(1, 22))
        exigir(w == esperado, "corte")
    for j in range(6):
        exigir(banda(8**j, Q(2, 3)) == tuple(p for p in primos(8**j) if p > 4**j),
               "frontera de cubos")


def cobro(n, ps, filas, fallo=""):
    # Dos cuentas independientes. Se suman vectores de indicadores por sitio y,
    # aparte, las intersecciones de cada fila con la unión de las filas mayores.
    union = 0
    por_fila = 0
    for i, fila in enumerate(filas):
        union |= fila
        if fallo == "parejas":
            por_fila += sum((fila & otra).bit_count() for otra in filas[i+1:])
        else:
            mayores = 0
            for otra in filas[i + int(fallo != "propia"):]:
                mayores |= otra
            por_fila += (fila & mayores).bit_count()
    grados = [sum((f >> j) & 1 for f in filas) for j in range(n)]
    w = sum(max(d - 1, 0) for d in grados)
    exigir(w == por_fila, fallo or "pérdida")
    h = grados.count(0)
    exigir(h == n - union.bit_count(), "soporte")
    exigir(n + w == h + sum(grados) <= h + sum(-(-n//p) for p in ps), "capacidad")
    return w, h


def globales():
    n = 13
    ps = banda(n, Q(1, 4))
    exigir(ps == (2, 3, 5, 7, 11, 13), "familia completa")
    histograma = Counter(cobro(n, ps, f) for f in product(*(clases(n, p) for p in ps)))
    exigir(sum(histograma.values()) == prod(ps), "recuento global")
    exigir(min(h for w, h in histograma) == 0, "caso con cobertura")
    return sum(histograma.values()), len(histograma)


@cache
def indice(p, q, r, t):
    # Se busca directamente en los q índices positivos. No se calcula la inversa.
    soluciones = [i for i in range(1, q+1) if (r + (i-1)*p) % q == t]
    exigir(len(soluciones) == 1, "permutación de índices")
    return soluciones[0] % q


def fila(n, p, r, socios, restos, fallo=""):
    m = n//p + 1
    locales = reales = 0
    for q, t in zip(socios, restos, strict=True):
        exigir(q > p and q in primos(q), "dominio de los socios")
        y = indice(p, q, r, t)
        if fallo != "socio" or q != m:
            locales |= clases(m, q)[y]
        reales |= clases(n, q)[t]
    pagados = reales & clases(n, p)[r % p]
    imagen = sum(1 << (r-1 + p*j) for j in range(m) if locales >> j & 1)
    # La fila real tiene m o m−1 sitios. Los socios pueden exceder incluso m.
    exigir((imagen & ((1 << n)-1)) == pagados, "socio")
    coste = locales.bit_count() - pagados.bit_count()
    exigir(0 <= coste <= int(fallo != "último"), "último")
    return coste


def filas():
    numero = descartes = 0
    for n in range(25):
        for p in range(1, 7):
            socios = tuple(q for q in primos(13) if q > p)[:2]
            for r, t, u in product(range(1, p+1), range(socios[0]), range(socios[1])):
                descartes += fila(n, p, r, socios, (t, u))
                numero += 1
    exigir(0 < descartes < numero, "los dos tamaños de la fila")
    return numero, descartes


def completar(m, k, p, fallo=""):
    base = tuple(q for q in primos(m) if q > k)
    resto = tuple(q for q in primos(m) if q > p)
    cargos = tuple(q for q in primos(p - int(fallo == "precio")) if q > k)
    huecos_k = m - extremos(m, base)[0]
    huecos_p = m - extremos(m, resto)[0]
    exigir(huecos_p * prod(q-1 for q in cargos) <= huecos_k * prod(cargos), "precio")


def completar_todo():
    casos = 0
    for m in range(15):
        for k, p in product(range(m+4), repeat=2):
            completar(m, k, p)
            casos += 1
    return casos


def escalas(fallo=""):
    cortas = largas = igualdades = 0
    for a in map(Q, ("1/2", "7/12", "2/3", "3/4")):
        v = a/(1+a)
        for n in range(2, 1025):
            for p in primos(isqrt(n)):
                real = p**v.denominator - n**v.numerator
                m = n//p + int(fallo != "longitud")
                exigir(m*p > n >= (m-1)*p and m <= n, "longitud")
                if real <= 0:
                    exigir(p**a.denominator < m**a.numerator, "extremo local")
                    exigir(all(p < q <= n for q in banda(m, a)), "socios admisibles")
                    cortas += 1
                    igualdades += int(real == 0)
                else:
                    # Si d está por debajo de δ el coeficiente puede ser negativo.
                    # Para d=0 y p>n^v su signo es estrictamente negativo.
                    exigir(p**a.denominator * p**a.numerator > n**a.numerator,
                           "signo en el segundo tramo")
                    largas += 1
    exigir(min(cortas, largas, igualdades) > 0, "extremos de las escalas")
    return cortas, largas, igualdades


def cadena_fila(n, p, a, b, fallo=""):
    """Ensayo conjunto de recorte, producto, longitud real y último índice."""
    m = n//p + 1
    inicial = banda(m, a, b)
    disponibles = tuple(q for q in inicial if q > p)
    factor = prod(Q(q, q-1) for q in inicial if q <= p)
    # Aquí se preserva el extremo superior b, incluso por debajo de 1.
    minimo = extremos(m, inicial)[0]
    cota = 1 - Q(m-minimo, m)*factor
    entero = extremos(m, disponibles)[0]
    anterior = extremos(m-1, disponibles)[0]
    exigir(cota*m <= entero <= anterior+1, "mínimo tras recortar")
    coeficiente = cota if fallo == "signo" else max(0, cota)
    exigir(coeficiente*Q(n, p) <= coeficiente*m <= entero, "signo")
    return factor > 1, cota*Q(n, p) > 1, cota < 0


def cadenas():
    casos = positivos = negativos = 0
    for p in primos(13):
        for n in range(p*p, 16*p):
            for a, b in ((Q(1, 3), Q(1)), (Q(1, 2), Q(1)), (Q(2, 3), Q(1)),
                         (Q(3, 4), Q(99, 100)), (Q(1, 2), Q(4, 5))):
                gasto, positivo, negativo = cadena_fila(n, p, a, b)
                casos += 1
                positivos += gasto and positivo
                negativos += negativo
    exigir(min(positivos, negativos) > 0, "los dos signos tras completar")
    return casos, positivos, negativos


def tramos(base, j, L, M, b, fallo=""):
    m = base**j
    a, t = Q(1, 3), Q(2, 3)
    w = M//m
    exigir(L*m <= M < L*m*base and M <= m*m, "bloque elegido")
    descartados = banda(m, a, t)
    comunes = banda(m, t, b)
    grande = banda(M, a, b)
    exigir(banda(m, a, b) == descartados + comunes, "partición")
    exigir(comunes and set(comunes) <= set(grande), "inclusión de bandas")
    limite = sum(-(-m//q) for q in descartados)
    for partes in product(*(clases(m, q) for q in descartados)):
        borrado = 0
        for parte in partes:
            borrado |= parte
        exigir(borrado.bit_count() <= limite, "coste del recorte")
    minimo = extremos(m, comunes)[0]
    exigir(minimo > 0 and w >= L > 1, "bloques no triviales")
    d = Q(minimo, m)*Q(L-1, L)
    exigir(w*minimo >= d*M, "fragmento final")
    comprobados = 0
    for restos in product(*(range(q) for q in comunes)):
        elegidos = tuple(zip(comunes, restos))
        union = 0
        for q, z in elegidos:
            union |= clases(M, q)[z]
        acumulado = 0
        for x in range(0, w*m, m):
            local = 0
            for q, z in elegidos:
                r = z if fallo == "traslado" else (z + q - x%q) % q
                local |= clases(m, q)[r]
            exigir((union >> x) & ((1 << m) - 1) == local, "traslado")
            exigir(local.bit_count() >= minimo and acumulado & (local << x) == 0,
                   "bloques disjuntos")
            acumulado |= local << x
            comprobados += 1
        exigir(union.bit_count() >= acumulado.bit_count() >= w*minimo, "unión por bloques")
    return comprobados


def potencias():
    return sum(tramos(*datos) for datos in (
        (2, 3, 2, 17, Q(1)), (2, 3, 2, 31, Q(1)), (3, 2, 2, 53, Q(1)),
        (2, 4, 2, 63, Q(1)), (5, 2, 2, 231, Q(4, 5))))


@cache
def logaritmo(x):
    """Encierra log(x) para x≤1 integrando la serie de 1/(1−t) hasta 1−x."""
    exigir(0 < x <= 1, "dominio del logaritmo")
    u = 1 - x
    # Evaluación por Horner. El denominador de cada término omitido es al menos 97.
    valor = Q(0)
    for i in range(96, 0, -1):
        valor = u * (Q(1, i) + valor)
    return -valor-u**97/(97*x), -valor


def margen(a, d, c, fallo=""):
    v = a/(1+a)
    s = v if fallo == "cola" else a/(1+a-d)
    exigir(0 < c < v <= s <= Q(1, 2) and 0 < d < 1, "rango numérico")
    # Se usan tres logaritmos con coeficientes positivos en la forma reducida de R.
    return tuple(1 + logaritmo(s)[i] + (1-d)*logaritmo(c/v)[i]
                 + (1-d)/a*logaritmo((1-s)/(1-v))[i] for i in (0, 1))


def redondeos(a, d, c, valores, terminos, certificado):
    v, s = a/(1+a), a/(1+a-d)
    x, y, z, h = (Q(t, 10**9) for t in valores)
    for punto, cota in ((v/c, x), (s/v, y)):
        r = (punto-1)/(punto+1)
        exigir(cota < 2*r*(1+r*r*(Q(1, 3)+r*r*(Q(1, 5)+r*r/7))), "serie inferior")
    for punto, cota, n in (((1-v)/(1-s), z, 6), (1/c, h, terminos)):
        exigir(punto < sum(cota**i/factorial(i) for i in range(n)), "serie superior")
    exigir(1 + d*x + y - (1-d)/a*z - h == certificado > 0, "margen publicado")


CORTES = (
    ("3/4", "0.10504", "0.36", "0.10503", "0.36", 359999796660106, 13,
     (174353387, 61899720, 49076535, 1021651248), "6301071/12500000000000"),
    ("3/4", "1/8", "0.35798", "1/8", "0.3579799", 357979989499153, 14,
     (179980299, 74107972, 59423421, 1027278161), "191/8000000000"),
    ("2/3", "1/7", "0.359986", "1/7", "0.359985", 359985588077067, 14,
     (105399405, 89612158, 64538522, 1021690138), "6847/7000000000"),
)


def numeros(fallo=""):
    salida = []
    for a, d, c, dn, cn, k, n, cotas, r in CORTES:
        a, d, c, dn, cn, r = map(Q, (a, d, c, dn, cn, r))
        redondeos(a, d, c, cotas, n, r)
        inferior, superior = margen(a, d, c, fallo)
        exigir(r < inferior <= superior, "cola")
        exigir(margen(a, dn, cn)[1] < 0, "vecino")
        exigir(margen(a, d, Q(k, 10**15))[1] < 0 < margen(a, d, Q(k+1, 10**15))[0],
               "raíz")
        exigir(int(inferior*10**12) == int(superior*10**12), "precisión")
        salida.append(int(inferior*10**12))
    exigir(margen(Q(2, 3), Q(1, 7), Q("0.35999"))[0] > Q("0.00001050493"),
           "margen anterior de los cubos")
    exigir(margen(Q(3, 4), Q(1, 8), Q("0.36"))[0] > Q("0.00492357"),
           "margen anterior del octavo")
    e5 = sum(Q(1, factorial(i)) for i in range(6))
    exigir(Q(19, 7) < e5 < e5+Q(7, 6*factorial(6)) < Q(68, 25), "banda del relevo")
    # Con a ≥ 1/(e−1) y b ≤ 2/3, la media de la unión limita δ a 1−a/b.
    # El segundo tramo termina en s ≤ b/(1+b) y su integrando es ≤ δ/t.
    a0, b0, c0 = 1/(Q(68, 25)-1), Q(2, 3), Q(9, 25)
    d0, s0 = 1-a0/b0, b0/(1+b0)
    exigir(d0*(s0/c0-1) == Q(11, 774) < Q(13, 625) == 1-c0*Q(68, 25),
           "alcance de las bandas cortas")
    return salida


def negativas():
    ejemplo = (2, 3, 5)
    todas = tuple(clases(8, q)[1] for q in ejemplo)
    firma = (LECTURA / "tipos.txt").read_text().split("\n\n")
    tipo = next(t for t in firma if t.startswith("theorem improved "))
    casos = [
        ("firma improved", lambda: cotejar((RAIZ / "RowFraction.lean").read_text(), AMBITO,
                                           "improved", tipo.replace("≤ a", "< a", 1))),
        ("izquierdo", lambda: bordes("izquierdo")),
        ("derecho", lambda: bordes("derecho")),
        ("corte", lambda: bordes("corte")),
        ("propia", lambda: cobro(8, ejemplo, todas, "propia")),
        ("parejas", lambda: cobro(8, ejemplo, todas, "parejas")),
        ("socio", lambda: fila(12, 3, 1, (5,), (1,), "socio")),
        ("último", lambda: fila(12, 3, 3, (5,), (0,), "último")),
        ("precio", lambda: completar(6, 2, 3, "precio")),
        ("longitud", lambda: escalas("longitud")),
        ("signo", lambda: cadena_fila(12, 3, Q(1, 2), Q(1), "signo")),
        ("traslado", lambda: tramos(2, 3, 2, 17, Q(1), "traslado")),
        ("cola", lambda: numeros("cola")),
    ]
    for motivo, prueba in casos:
        try:
            prueba()
        except Fallo as error:
            exigir(str(error) == motivo, "motivo imprevisto en " + motivo)
        else:
            raise Fallo("mutación inadvertida en " + motivo)
    print("VIOLATION:", ", ".join(nombre for nombre, _ in casos))
    return 10


def principal():
    opciones = ArgumentParser(description=__doc__)
    opciones.add_argument("--self-test", action="store_true")
    prueba = opciones.parse_args().self_test
    fuentes()
    cantidad = firmas()
    if prueba:
        return negativas()
    bordes()
    print("CONTROL_OK", cantidad, *globales(), *filas(), completar_todo(), *escalas(),
          *cadenas(), potencias(), *numeros())
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
