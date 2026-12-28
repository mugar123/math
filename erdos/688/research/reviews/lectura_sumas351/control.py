"""B-351. Revisión independiente con enteros y fracciones, sin ficheros auxiliares."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, isqrt, prod
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def exponentes():
    # Serie alternada de exp(-1). Todas las diferencias en v son afines.
    izq = sum(F((-1)**i, factorial(i)) for i in range(14))
    der = izq + F(1, factorial(14))
    exigir(der < F(".36795") < F(".368") < F(7, 19), "orden de franjas")
    exigir(F(".37302475") < (7-17*der)/2 < (7-17*izq)/2 < F(".37302476"),
           "extremo del primo comunicado")
    for v in (izq, F(".37"), F(3, 8)):
        m, t = 1-2*v, (3*v-1)/2
        exigir(2*t > F(".04") and F(".39") < 3*v/2 and v < 2*m,
               "uniformidad del recorte", v)
        exigir(F(".005")+t < 2*t and 5*t < izq and 0 < m < izq, "colas", v)
        exigir(-m+v/2+t == (8*v-3)/2 <= 0, "producto", v)
        exigir(2*(m-2*t) == 4-10*v, "rango", v)
        for b in (v, F(".37")):
            exigir(2*(m-b/2-3*t/2) == (7-17*v-2*b)/2, "cambio de franja", v)
    log_delta, log_u, log_maximo = 1, -F(5, 2), -F(1, 2)
    exigir(log_delta+log_maximo+log_u == -2, "error del producto")
    exigir(-2*(log_delta+2*log_u) == 8, "rango sin primo")
    exigir(-2*(log_delta-F(1, 2)+3*log_u/2) == F(13, 2), "rango con primo")
    v0, b = F(".368"), F(".37")
    tasas = (4-10*v0, (7-17*v0-2*b)/2, v0-3*(3*b-1)/2)
    exigir(tasas == (F(8, 25), F(1, 500), F(203, 1000)), "tasas")
    return tuple(map(str, tasas))


def recorte():
    # Dos escalas. El último bloque contiene cuatro primos de prolongación.
    base = 137
    n = 24*base**2+1
    grupos = [[p for p in range(r+1, 2*r+1)
               if all(p % j for j in range(2, isqrt(p)+1))]
              for r in (base, 2*base)]
    origen = {p: 1 if i < 11 else n for grupo in grupos for i, p in enumerate(grupo)}
    activos = defaultdict(list)
    for p, a in origen.items():
        for x in range(a % p or p, n+1, p):
            activos[x].append(p)
    cortes = [isqrt(4*len(g)) for g in grupos]
    largos = [(n+r*r-1)//(r*r) for r in (base, 2*base)]
    for i, g in enumerate(grupos):
        k = largos[i]
        exigir(len(g) <= k*k and k <= len(g) and max(g)**2 < n < min(g)**3,
               "tamaños del bloque", i)
    ternas, colas, cubos = [0, 0], [0, 0], [0, 0]
    frecuencias = [Counter(), Counter()]
    excluidos, rescatados = [], []
    perdida = retenido = 0
    for x, etiquetas in activos.items():
        d = sum(p <= grupos[1][-5] for p in etiquetas)
        bajo = alto = 0
        for i in (0, 1):
            fila = [p for p in etiquetas if (p > 2*base) == i]
            a = len(fila)
            if a > cortes[i]:
                alto += a
                colas[i] += a*a
                continue
            bajo += a
            cubos[i] += a**3
            ternas[i] += a*(a-1)*(a-2)
            for p, q in combinations(fila, 2):
                paso = p*q
                t, resto = divmod(x-1, paso)
                exigir(t < largos[i], "largo de fila", x, p, q)
                for r in fila:
                    if r not in (p, q):
                        indice = ((origen[r]-resto-1)*pow(paso, -1, r)) % r
                        exigir(indice == t, "índice del tercer primo", x, p, q, r)
                        frecuencias[i][r, indice] += 1
        if d <= 2*bajo:
            retenido += d**3
            if alto:
                rescatados.append(x)
        else:
            exigir(d <= 2*alto, "complemento del recorte", x)
            excluidos.append(x)
            perdida += d**2
    exigir(excluidos == [n] and rescatados == [1], "decisión global", excluidos, rescatados)
    exigir(perdida <= 8*sum(colas) and retenido <= 32*sum(cubos), "dos bloques")
    for i, g in enumerate(grupos):
        s, k = len(g), largos[i]
        f = frecuencias[i]
        exigir(2*sum(f.values()) == ternas[i] and len(f) <= s*k, "marcas", i)
        exigir(colas[i] <= 2*s*s and ternas[i]**2 <= 24**2*s**5*k, "momentos", i)
    return n, perdida, tuple(ternas)


def espectro(h):
    # Máximo del cuadrado del módulo de la transformada sin normalizar.
    coseno_doble = (2, 1, -1, -2, -1, 1)
    valores = [sum(a*b*coseno_doble[(r*(x-y)) % 6]
                   for x, a in enumerate(h) for y, b in enumerate(h))
               for r in range(6)]
    exigir(all(c >= 0 and c % 2 == 0 for c in valores), "espectro", h)
    exigir(sum(valores) == 12*sum(a*a for a in h), "Parseval", h)
    return max(valores)//2


def centrar(w):
    return [len(w)*a-sum(w) for a in w]


def cruces(filas):
    return [len(f)*(len(f)-1) for f in filas]


def matrices(filas):
    # Modelo de seis sitios. Una marca por pareja, con dos órdenes.
    n = 6
    v = cruces(filas)
    h = centrar(v)
    e = espectro(h)
    masa = sum(v)
    ps = sorted(set().union(*filas))
    b = [[(len(f)-1)*int(p in f) for f in filas] for p in ps]
    exigir(list(map(sum, zip(*b))) == v, "primeras etiquetas")
    energia = sum(a*a for fila in b for a in fila)
    exigir(energia <= sum(len(f)**3 for f in filas), "energía (5)")
    pequeno = [a if len(f) <= 3 else 0 for a, f in zip(v, filas)]
    cola = [a-c for a, c in zip(v, pequeno)]
    marcas = []
    for p in ps:
        w = [sum(1 if (p+i*j+2*i+j) % 5 < 2 else -1
                 for i in f for j in f if i != j) for f in filas]
        marcas.append(centrar(w))
    emax = max(map(espectro, marcas))
    sigma = (2, 3, 0, 5, 1, 4)
    vistas = 0
    for pi in permutations(range(n)):
        producto = cola_marcada = igualdad = suma = 0
        for j, p in enumerate(ps):
            interior = exterior = 0
            for x, y in product(range(n), repeat=2):
                z = (pi[x]+sigma[y]) % n
                zp = (pi[(x+p) % n]+sigma[(y+2*p) % n]) % n
                # Dos filas posibles para cada p, y coste uno para la igualdad.
                signo = 2*int((y % 2) if (x+p) % 2 else y < 3)-1
                interior += b[j][x]*pequeno[y]*signo*marcas[j][zp]
                exterior += b[j][x]*cola[y]*signo*marcas[j][z]
                if j == 0:
                    producto += v[x]*cola[y]*(n*v[z]+masa)
                    igualdad += v[x]*v[y]*int(x % 3 == y % 3)*h[z]
            cola_marcada += abs(exterior)
            suma += abs(interior)
        norma = sum(a*a for a in v)
        exigir(igualdad**2 <= e*norma**2, "igualdad (7)")
        exigir(suma**2 <= 2*emax*len(ps)*energia*sum(a*a for a in pequeno), "suma (10)")
        exigir(cola_marcada <= producto, "dominación antes de sumar (11)")
        error = producto-2*masa**2*sum(cola)
        exigir(error**2 <= e*norma*sum(a*a for a in cola), "cola común (9)")
        vistas += 1
    return vistas, energia, e, emax


def marginales(filas, otras):
    n = 6
    v, w = cruces(filas), cruces(otras)
    a = [z*sum(w) for z in v]
    c = [z*sum(v) for z in w]
    minimo = list(map(min, a, c))
    exigir(sum(a) == sum(c) > 0, "normalización")
    pruebas = repeticiones = 0
    for alfa, beta, t in product((1, 5), (1, 5), range(n)):
        triples = [(x, y, (alfa*x+beta*y+t) % n) for x, y in product(range(n), repeat=2)]
        repeticiones += sum(len(set(f)) < 3 for f in triples)
        for u in (a, c):
            p0z = [0]*n
            p1 = [[0]*n for _ in range(3)]
            masa = sum(u)
            for x, y, z in triples:
                peso = u[x]*u[y]*u[z]
                p0z[z] += u[x]*u[y]
                for i, s in enumerate((x, y, z)):
                    p1[i][s] += peso
                diferencia = peso-minimo[x]*minimo[y]*minimo[z]
                cota = sum((u[i]-minimo[i])*u[j]*u[k]
                           for i, j, k in ((x, y, z), (y, z, x), (z, x, y)))
                exigir(0 <= diferencia <= cota, "producto (20)", x, y, z)
            e = espectro(centrar(u))
            norma = sum(s*s for s in u)
            exigir(sum(p0z) == masa**2 and sum(p1[0]) > 0, "masas")
            error = sum(abs(n*d-masa**2) for d in p0z)
            exigir(error**2 <= e*norma*n, "tercer sitio sin sesgo")
            for i, marginal in enumerate(p1):
                error = sum(abs(n*d-masa**2*s) for d, s in zip(marginal, u))
                exigir(error**2 <= e*norma**2, "marginal (14)", i)
            pruebas += 1
    # El primo se sigue comunicando desde la primera familia.
    gasto = F(0)
    for f, g, peso in zip(filas, otras, w):
        if 2*len(f) >= len(g) >= 2:
            gasto += sum(F(peso, len(f))**2 for _ in f)
    cota = sum(F(peso**2, len(f)) for f, g, peso in zip(filas, otras, w)
               if 2*len(f) >= len(g) >= 2)
    exigir(0 < gasto == cota <= 2*sum(len(g)**3 for g in otras), "etiquetas (21)")
    return pruebas, repeticiones, str(gasto)


def limites_abstractos():
    # Las permutaciones por etiqueta pueden alinear todas las colas.
    n = 30
    v = [12]+[2]*(n-1)
    masa = sum(v)
    h = centrar(v)
    # Cada etiqueta vive en un único sitio z. Se usa la permutación x -> x-z.
    etiquetas = [(z, d-1) for z, d in enumerate([4]+[2]*(n-1)) for _ in range(d)]
    total = sum(peso*12*h[(x-z) % n] for z, peso in etiquetas for x in range(n) if x == z)
    resto = total-2*masa**2*12
    # h = 10(n 1_{0}-1), luego el máximo de su espectro sin dividir es 10n.
    exigir(resto > 0 and resto**2 > (10*n)**2*sum(a*a for a in v)*12**2,
           "la permutación dependiente debe romper la cota reunida")
    for m in (5, 8, 17, 31):
        n = m*m
        s = list(range(1, n, m))
        leyes = []
        for punto in (2, m+2):
            u = {x: m-1 for x in s}
            u[punto] = m
            exigir(sum(u.values()) == n, "masa de entrada")
            ley = {(x, y): u[x]*u[y]*u[(x+y) % n]
                   for x, y in product(u, repeat=2) if (x+y) % n in u}
            exigir(sum(ley.values()) == n*(m-1)**2, "masa triple")
            exigir({(x+y) % n for x, y in ley} == {punto}, "concentración de z")
            for i in (0, 1):
                exigir(Counter(par[i] for par in ley) == Counter(s), "proyección uniforme")
            leyes.append(ley)
        exigir(leyes[0].keys().isdisjoint(leyes[1]), "soportes incompatibles")
    return total, resto


def submedida(filas):
    # Se retiran etiquetas y se cambian simultáneamente los dos recortes.
    a = [f if x != 4 else () for x, f in enumerate(filas)]
    b = [tuple(p for p in f if p <= 5) if x != 2 else ()
         for x, f in enumerate(filas)]
    inter = [tuple(p for p in f if p in g) for f, g in zip(a, b)]
    ps = sorted(set().union(*filas))
    pruebas = estrictas = 0
    for t, sesgo in product(range(6), (0, 1)):
        medidas = []
        for sistema in (a, b, inter):
            v = cruces(sistema)
            medidas.append([int(p in f)*(len(f)-1)*v[y]*(v[(x+y+t) % 6] if sesgo else 1)
                            for x, f in enumerate(sistema) for y in range(6) for p in ps])
        m, l, comun = map(sum, medidas)
        exigir(min(m, l) > 0, "normalizadores")
        exigir(all(h <= min(u, v) for u, v, h in zip(*medidas)), "submedida etiquetada")
        distancia = sum(abs(u*l-v*m) for u, v in zip(*medidas[:2]))
        cota = 2*min(m, l)*(max(m, l)-comun)
        exigir(distancia <= cota, "variación total etiquetada")
        estrictas += int(distancia < cota)
        pruebas += 1
    return pruebas, estrictas


def contrastes(n, ps, activos, sitios):
    # Coste ponderado de los contrastes por primo en el anexo B.
    # Cada sitio de la muestra tiene dos etiquetas, por lo que T = 2.
    den = prod(ps)
    cota = 2*den + 3*sum(den//q for q in ps)
    grados = [len(activos[x]) for x in range(1, n+1)]
    for signo, h in product((1, -1), range(n)):
        totales = Counter()
        for x, grado in enumerate(grados, 1):
            z = (signo*x+h-1) % n+1
            for q in activos[z]:
                totales[q] += grado
        exigir(all(den*q*totales[q] <= cota*n for q in ps), "fila con signo", signo, h)
    u = {x: {q: (x+q) % 3-1 for q in ps} for x in sitios}
    v = {y: {q: (2*y+q+1) % 5-2 for q in ps} for y in sitios}
    a2, b2 = [max(sum((den//q)*fila[q]**2 for q in ps) for fila in tabla.values())
              for tabla in (u, v)]
    # Las funciones se ponen a cero en el resto del intervalo.
    masa = 2*len(sitios)
    pruebas = 0
    mayores = [0, 0]
    for alfa, beta, t in product((1, -1), (1, -1), range(n)):
        suma0 = suma1 = 0
        for x, y in product(sitios, repeat=2):
            z = (alfa*x+beta*y+t-1) % n+1
            bruto = abs(sum(u[x][q]*v[y][q] for q in activos[z]))
            exigir(bruto <= 4, "salida acotada tras dividir por 4")
            suma0 += 4*bruto
            suma1 += 8*bruto*int(len(activos[z]) == 2)
        for i, suma in enumerate((suma0, suma1)):
            mayores[i] = max(mayores[i], suma)
            exigir((den**2*suma)**2 <= (cota*masa*n*2**(1+2*i))**2*a2*b2,
                   "coste ponderado", alfa, beta, t, i)
        pruebas += 1
    return pruebas, tuple(mayores)


def listas(sin_reducir):
    n, ps = 337, (7, 11, 13, 17, 19)
    activos = {x: {p for p in ps if (2*x-1) % p == 0} for x in range(1, n+1)}
    sitios = [x for x in activos if len(activos[x]) >= 2]
    exigir(all(len(activos[x]) == 2 for x in sitios), "pesos de los cruces")
    xs = [x for x in sitios if 7 in activos[x]]
    residuos = set()
    for x, y, z in product(xs, sitios, xs):
        if (x+y+101-z) % n:
            continue
        bruto = y+101
        residuos.add(bruto % 7)
        h = bruto if sin_reducir else bruto % n
        exigir(h % 7 in (0, n % 7), "diagonal p=7", (x, y, z), "desplazamiento", h)
    exigir(residuos == {0, 1, 2}, "tres clases sin reducir")
    # Con p=7, y=39, t=5 un bit elige entre listas de una etiqueta.
    grupos = {q: set() for q in ps}
    for x in xs:
        z = (x+39+5-1) % n+1
        if z in sitios:
            for q in activos[z]:
                grupos[q].add(x)
    fijas = max(map(len, grupos.values()))
    elegidas = len(grupos[11] | grupos[13])
    exigir(fijas == 1 and elegidas == 2, "pago del mensaje", grupos)
    cuentas = 0
    for p, q, h in product(ps, ps, range(n)):
        conteo = Counter(((x+h-1) % n+1) % q for x in activos if p in activos[x])
        if q == p:
            if (p+1)//2 in conteo:
                exigir(h % p in (0, n % p), "diagonal", p, h)
        else:
            exigir(max(conteo.values())*p*q <= n+2*p*q, "dos tramos", p, q, h)
            cuentas += q
    return (len(sitios), cuentas, fijas, elegidas), contrastes(n, ps, activos, sitios)


def principal():
    if sys.argv[1:] not in ([], ["--self-test"]):
        return 2
    recuento = listas(bool(sys.argv[1:]))
    if sys.argv[1:]:
        return 1
    a = [(1, 2, 3), (1,), (2, 4), (3, 4, 5, 6), (1, 4), ()]
    c = [(4, 5), (1, 2), (1, 3, 6), (1, 2, 4), (), (4,)]
    print("CONTROL_OK", exponentes(), recorte(), matrices(a), marginales(a, c),
          limites_abstractos(), recuento, submedida(a))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
