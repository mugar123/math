"""Revisión independiente B-315. Solo --completo comprueba la exhaustividad."""
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import cache
from hashlib import sha256
from io import BytesIO
from itertools import accumulate, product
from math import comb, factorial, gcd, prod
from pathlib import Path
from struct import Struct, error as StructError
import json
import lzma
import sys


DIR = Path(__file__).resolve().parents[2] / "packets" / "intermedio_siete"
N = 734
EJE = N // 2 + 1
SITIOS = tuple(range(1, N + 1))
HUELLAS = {
    "734.json": "4fec26d71f062353307df892016dc87f653c942fcedd63622f6de412542f4dd0",
    "cinco.json": "03aaf40130ff820a81d6dd9db7ee5621568f50c15fb431c97619bcb645b45a55",
    "precios.xz": "835a6008f2507648c1186a1599c73c291407cc1a4a4215e00d562277585a483d",
}
FLUJO = "f071166ae7c699a6d531085394bf89e2687fead538b2a0fa90cb935331ed89c4"


def exigir(ok, motivo, *datos):
    if not ok:
        raise ValueError(motivo, *datos)


def leer(nombre):
    bruto = (DIR / nombre).read_bytes()
    exigir(sha256(bruto).hexdigest() == HUELLAS[nombre], "huella", nombre)
    return bruto


def criba():
    bolsa = set(range(2, 740))
    for p in range(2, 28):
        bolsa.difference_update(range(p*p, 740, p))
    return sorted(bolsa)


PRIMOS = criba()
P = PRIMOS[3:-1]
FIJOS, LIBRES = P[:100], P[100:]
M = prod(P)


def reflejo(v):
    return tuple((N + 1 - a) % p for p, a in zip(P, v))


def datos(obj, n, q):
    exigir(type(obj) is dict and set(obj) == {"n", "q", "residuos"}, "objeto")
    exigir(type(obj["n"]) is type(obj["q"]) is int and (obj["n"], obj["q"]) == (n, q),
           "intervalo")
    mod = [p for p in PRIMOS if q <= p <= n]
    v = obj["residuos"]
    exigir(type(v) is list and len(v) == len(mod), "longitud")
    exigir(all(type(a) is int and 0 <= a < p for p, a in zip(mod, v)), "representante")
    return tuple(v)


def cinco(lista):
    bordes = [p for p in PRIMOS if p >= 683]
    exigir(bordes == [683, 691, 701, 709, 719, 727, 733, 739], "tramos")
    exigir(type(lista) is list and len(lista) == len(bordes)-1, "listas")
    total = 0
    for obj, b, d in zip(lista, bordes, bordes[1:]):
        v = datos(obj, d-1, 5)
        for n in range(b, d):
            mod = [p for p in PRIMOS if 5 <= p <= n]
            exigir(len(mod) == len(v) and mod[-1] == b, "primo ausente", n)
            clases = tuple(zip(mod, v))
            for x in range(1, n+1):
                exigir(any(x % p == r for p, r in clases), "hueco", n, x)
            total += n
    exigir(total == 39788, "sitios del 5")
    return total


def cargas(w, p):
    s = [0]*p
    for x, peso in enumerate(w, 1):
        s[x % p] += peso
    return s


def once():
    w = [min(x, 735-x, 244) for x in SITIOS]
    u = sum(max(cargas(w, p)) for p in P[1:])
    d = sum(min(cargas(w, 11*p)) for p in P[2:])
    exigir((sum(w), u, d, sum(w)-u+d) == (119804, 120431, 4343, 3716), "descuento")
    # Segundo cálculo, conservando el mismo residuo de 11 en todas las intersecciones.
    limites = []
    for r in range(11):
        resto = [v if x % 11 != r else 0 for x, v in enumerate(w, 1)]
        limites.append(sum(w)-sum(resto) + sum(max(cargas(resto, p)) for p in P[2:]))
    exigir(max(limites) == 116062 and max(limites) <= u-d < sum(w), "condición del 11")


def inicio(v):
    """El sitio 1 corresponde al entero s. El parámetro t de la nota es s-1."""
    exigir(len(v) == len(P), "vector")
    s = sum((1-r)*pow(M//p, -1, p)*(M//p) for p, r in zip(P, v)) % M
    exigir(all((s+r-1) % p == 0 for p, r in zip(P, v)), "restos del inicio")
    exigir(gcd(s-1, M) == gcd(s+N, M) == 1, "prolongación")
    return s


def perfil(v, centro):
    s = inicio(v)
    grados = []
    pares = 0
    for x in SITIOS:
        primos = [p for p, r in zip(P, v) if x % p == r]
        exigir(primos and prod(primos) == gcd(s+x-1, M), "divisores", x)
        grados.append(len(primos))
        pares += comb(len(primos), 2)
        if x == centro:
            exigir(primos == P[:17] + [79, 83, 103, 109], "centro")
    exigir(Counter(grados) == {1: 649, 2: 78, 3: 5, 4: 1, 21: 1}, "grados")
    exigir((sum(grados), sum(grados)-N, pares) == (845, 111, 309), "incidencias")
    return s


def terminaciones(v):
    """Enumerar todas las clases, también las que no tocan ningún hueco."""
    libres = {x for x in SITIOS if all(x % p != r for p, r in zip(FIJOS, v))}
    esperados = {17, 116, 154, 260, 306, 311, 331, 336, 341, 346, 351, 353, 354, 355,
                 358, 366, 380, 381, 401, 404, 406, 416, 420, 436, 453, 463, 464, 630, 687, 731}
    parejas = {571: {116, 687}, 577: {154, 731}, 613: {17, 630}}
    if v[0] == 1:
        esperados = {735-x for x in esperados}
        parejas = {p: {735-x for x in par} for p, par in parejas.items()}
    exigir(libres == esperados, "huecos del prefijo")
    unidos = set().union(*parejas.values())
    pendientes = sorted(libres-unidos, reverse=v[0] == 1)
    exigir((len(unidos), len(pendientes)) == (6, 24), "disjunción")
    simples = [p for p in LIBRES if p not in parejas]
    capacidad = 0
    for p, a in zip(LIBRES, v[100:]):
        clases = [set() for _ in range(p)]
        for x in SITIOS:
            clases[x % p].add(x)
        alcanzan = [c & libres for c in clases]
        k = max(map(len, alcanzan))
        capacidad += k
        if p in parejas:
            exigir(k == 2 and [c for c in alcanzan if len(c) == k] == [parejas[p]], "doble", p)
            exigir(clases[a] == parejas[p], "elección obligada", p)
        else:
            exigir(k == 1 and len({x % p for x in pendientes}) == 24, "unidad", p)
            exigir(all(clases[x % p] == {x} for x in pendientes), "sitio adicional", p)
            exigir(clases[a] <= set(pendientes), "destino del testigo", p)
    exigir(capacidad == len(libres) == 30 and len(simples) == 24, "capacidad final")
    # Una factorización cíclica de las 576 aristas verifica sus comienzos por CRT.
    inicios = set()
    for i in range(24):
        final = dict(zip(simples, pendientes[i:] + pendientes[:i]))
        final.update({p: min(par) % p for p, par in parejas.items()})
        eleccion = v[:100] + tuple(final[p] for p in LIBRES)
        s = inicio(eleccion)
        exigir(all(gcd(s+x-1, M) > 1 for x in SITIOS), "bloque CRT")
        inicios.add(s)
    exigir(len(inicios) == 24, "comienzos")
    return factorial(len(simples)), inicios


def pares_desde_433(v):
    """Otra prueba para la cola. Usar solo los primeros 81 residuos al formar el grafo."""
    exigir(P[80] == 433, "índice del 433")
    libres = {x for x in SITIOS if all(x % p != r for p, r in zip(P[:81], v))}
    aristas = sorted((x, x+p, p) for p in P[81:] for x in libres if x+p in libres)
    vertices = {z for x, y, _ in aristas for z in (x, y)}
    solos = libres-vertices
    exigir((len(libres), len(P[81:]), len(aristas), len(vertices), len(solos)) ==
           (68, 46, 77, 44, 24), "grafo del 433")
    usados = {}
    while vertices:
        grados = Counter(z for x, y, _ in aristas for z in (x, y))
        paso = next(((x, y, p) for x, y, p in aristas if grados[x] == 1 or grados[y] == 1), None)
        exigir(paso is not None, "sin hoja")
        x, y, p = paso
        usados[p] = x % p
        vertices.difference_update((x, y))
        aristas = [(a, b, q) for a, b, q in aristas if a in vertices and b in vertices and q != p]
    exigir(set(usados) == set(P[81:100]) | {571, 577, 613}, "primos emparejados")
    exigir(all(usados.get(p, a) == a for p, a in zip(P, v)), "residuos emparejados")
    exigir(all(1 <= x <= N and x-569 < 1 and x+569 > N for x in solos), "sitios aislados")


def posicion(v):
    # Dígitos desplazados en base mixta. La reflexión complementa todos los dígitos.
    k = 0
    for a, p in zip(v, P):
        k = k*p + (a-EJE) % p
    return k


def recuperar(k, mod):
    v = []
    for p in reversed(mod):
        k, d = divmod(k, p)
        v.append((EJE+d) % p)
    exigir(k == 0, "índice fuera de rango")
    return tuple(reversed(v))


def levantar(vivos, S, p):
    # Para un padre fijo por reflexión solo se requieren (p+1)/2 hijos.
    return {k*p+d for k in vivos for d in range(p if k != S//2 else (p+1)//2)}


def orientados(vivos, S):
    return vivos | {S-1-k for k in vivos}


@cache
def formato(n, ancho):
    return Struct(f"<{n}" + {1: "B", 2: "H", 4: "I", 8: "Q"}[ancho])


def enteros(f, n, ancho):
    exigir(ancho in (1, 2, 4), "ancho")
    return formato(n, ancho).unpack(f.read(n*ancho))


def fila(f, fijos, S, p, cola):
    a, n, dw, dc = map(int, f.readline().split())
    exigir(n == N and 0 <= a < S*p, "ancla")
    soporte = S*p if p < 47 else S
    exigir(soporte == prod(fijos), "soporte")
    indices = [x-1 for x in SITIOS if gcd(x-a, soporte) == 1]
    w = [0]*N
    for i, t in zip(indices, enteros(f, len(indices), dw)):
        w[i] = t
    precios = enteros(f, len(cola), dc)
    return a, w, precios


def comprobar_precios(w, cola, precios):
    """Bloques consecutivos de q cifras. Sin bit de guarda. Máximos explícitos."""
    exigir(len(precios) == len(cola) and min(w) >= 0, "datos de pesos")
    t = sum(w)
    exigir(t > sum(precios), "margen")
    ancho = 2 if t < 2**16 else 4 if t < 2**32 else 8
    exigir(t < 1 << (8*ancho), "desbordamiento")
    bruto = formato(len(w), ancho).pack(*w)
    for q, c in zip(cola, precios):
        paso = q*ancho
        s = 0
        for i in range(0, len(bruto), paso):
            s += int.from_bytes(bruto[i:i+paso], "little")
        sumas = formato(q, ancho).unpack(s.to_bytes(paso, "little"))
        exigir(max(sumas) == c, "máximo", q)
    return t-sum(precios)


def recortes(w, c):
    pref = list(accumulate(w, initial=0))
    n = len(w)
    # h<0 pierde el comienzo y h>0 el final. El caso de igualdad queda fuera.
    lo = 1-bisect_left(pref, pref[n]-c)
    hi = n-bisect_right(pref, c)
    for h in range(lo, hi+1):
        margen = pref[min(n, n-h)]-pref[max(0, -h)]-c
        if margen > 0:
            yield h, margen


def excluir(vivos, padres, mod, M_nuevo, p, a, w, c):
    # No se necesitan los hijos por fase. Se recorren los residuos del nuevo primo.
    opciones = [(a % p, 0)] if p < 47 else list(enumerate(cargas(w, p)))
    for h, margen in recortes(w, c):
        k = 0
        for f in mod:
            k = k*f + (a+h-EJE) % f
        if k not in padres:
            continue
        base = k*p
        for r, precio in opciones:
            if precio < margen:
                y = base + (r+h-EJE) % p
                vivos.discard(min(y, M_nuevo-1-y))


def frontera(vivos, S, n):
    return {recuperar(k, FIJOS[:n]) for k in orientados(vivos, S)}


def arbol(bruto, v, detalle):
    datos = lzma.decompress(bruto)
    exigir(sha256(datos).hexdigest() == FLUJO, "flujo")
    f = BytesIO(datos)
    exigir(f.readline().split() == b"734 738 96 47 1".split(), "cabecera")
    S = prod(FIJOS[:4])
    vivos = set(range(S//2+1))
    padres = hijos = filas = precios = clases = 0
    opadres = ohijos = oborrados = 0
    primeros = []
    cuenta = []
    for j in range(4, len(FIJOS)):
        p, nfilas = map(int, f.readline().split())
        exigir(p == FIJOS[j] and nfilas > 0, "nivel")
        mod, cola = P[:j], P[j+1:]
        fijos = mod + [p] if p < 47 else mod
        antes = orientados(vivos, S)
        padres += len(antes)
        hijos += p*len(antes)
        opadres += len(vivos)
        vivos = levantar(vivos, S, p)
        inicial = len(vivos)
        ohijos += inicial
        exigir(2*inicial - (S*p//2 in vivos) == len(antes)*p, "extensiones", p)
        for _ in range(nfilas):
            a, w, caps = fila(f, fijos, S, p, cola)
            comprobar_precios(w, cola, caps)
            excluir(vivos, antes, mod, S*p, p, a, w, sum(caps))
        oborrados += inicial-len(vivos)
        S *= p
        prefijos = frontera(vivos, S, j+1)
        exigir(v[:j+1] in prefijos and reflejo(v[:j+1]) in prefijos, "testigo perdido", p)
        exigir(len(prefijos) == 2*len(vivos), "punto fijo inesperado", p)
        residuos = {u[0] for u in prefijos}
        if residuos == {1, 6}:
            primeros.append(p)
        if p == 173:
            exigir(residuos == {1, 6}, "ventanas en 173")
        filas += nfilas
        precios += len(cola)*nfilas
        clases += sum(cola)*nfilas
        cuenta.append(f"{p} {nfilas} {len(prefijos)}")
        if detalle:
            print("NIVEL", cuenta[-1], flush=True)
    exigir(not f.read(1) and len(cuenta) == 96, "fin")
    exigir((padres, hijos, filas, precios) == (48055, 3535165, 81793, 8376892), "totales")
    registro = ("\n".join(cuenta) + "\n").encode()
    exigir(sha256(registro).hexdigest() ==
           "b477cecabf198060c8f5a1c27c1014d71890c5ac9100d274dab97d54ff398071",
           "comparación de los 96 niveles")
    exigir(clases == 3364966026, "clases de la cola")
    exigir((opadres, ohijos, oborrados) == (24028, 1767583, 1752063), "órbitas")
    exigir(prefijos == {v[:100], reflejo(v[:100])}, "prefijos finales")
    print("ÁRBOL", filas, precios, clases, "clases revisadas, órbitas eliminadas", oborrados,
          "primera proyección {1,6}", primeros[0])
    return prefijos


def control_47():
    # Traslaciones y precio del primo nuevo contra el criterio sitio a sitio.
    a, mod, p = 12345, P[:11], 47
    S = prod(mod)
    w = [(x % 3)+1 if gcd(x-a, S) == 1 else 0 for x in SITIOS]
    d = [sum(t for x, t in enumerate(w, 1) if x % p == r) for r in range(p)]
    c = sum(w)-max(d)
    padres, borrados, empate = set(), set(), set()
    for h in range(1-N, N):
        v = tuple((a+h) % q for q in mod)
        padres.add(posicion(v))
        padres.add(posicion(reflejo(v)))
        util = sum(t for x, t in enumerate(w, 1) if 1 <= x+h <= N)
        if util < c:
            continue
        for r in range(p):
            y = v + ((r+h) % p,)
            k = min(posicion(y), posicion(reflejo(y)))
            if util > c+d[r]:
                borrados.add(k)
            elif util == c+d[r]:
                empate.add(k)
    inicial = levantar({k for k in padres if k <= S//2}, S, p)
    final = inicial.copy()
    excluir(final, padres, mod, S*p, p, a, w, c)
    exigir(borrados and empate and inicial-final == borrados and empate <= final,
           "igualdades y borrados del 47")


def basicos(bruto):
    S = prod(P[:4])
    exigir(S == 17017, "módulo inicial")
    exigir(set(P) == set(p for p in PRIMOS if 7 <= p <= 738), "primos sin cambio")
    exigir((PRIMOS[:3], len(P), P[99:101], P[-1], PRIMOS[-1]) ==
           ([2, 3, 5], 127, [563, 569], 733, 739), "lista de primos")
    exigir(M == prod(PRIMOS[:-1])//30 and M > N+1, "periodo")
    for k, v in enumerate(product(*(range(p) for p in P[:4]))):
        y = posicion(v)
        exigir(recuperar(y, P[:4]) == v and posicion(reflejo(v)) == S-1-y, "base mixta", k)
    exigir(levantar({S//2}, S, 19) == set(range(19*(S//2), (S*19)//2+1)), "padre fijo")
    # Casos de igualdad en ambos bordes, incluidos ceros interiores y exteriores.
    for w in product(range(3), repeat=4):
        for c in range(sum(w)+1):
            directos = {}
            for h in range(-3, 4):
                t = sum(v for i, v in enumerate(w) if 0 <= i+h < 4)
                if t > c:
                    directos[h] = t-c
            exigir(directos == dict(recortes(w, c)), "recorte", w, c)
    with lzma.LZMAFile(BytesIO(bruto)) as f:
        exigir(list(map(int, f.readline().split())) == [734, 738, 96, 47, 1], "cabecera")
        exigir(list(map(int, f.readline().split())) == [19, 8577], "primera etapa")
        a, w, caps = fila(f, P[:5], S, 19, P[5:])
    exigir(all(not t or all((x-a) % q for q in P[:5]) for x, t in enumerate(w, 1)), "ceros")
    exigir(tuple(max(cargas(w, q)) for q in P[5:]) == caps, "precio escalar")
    comprobar_precios(w, P[5:], caps)
    exigir((2*a-735, sum(w), sum(caps)) == (19*S, 9942, 9821), "primera fila")
    exigir(set(dict(recortes(w, sum(caps)))) == set(range(-33, 34)), "frontera del 19")
    exigir(sum(w[33:])-sum(caps) == sum(w[:-33])-sum(caps) == 2 and
           sum(w[34:])-sum(caps) == sum(w[:-34])-sum(caps) == -4, "signos")
    control_47()
    return w, caps


def ventanas(prefijos):
    exigir(len(prefijos) == 2, "número de prefijos")
    a, b = prefijos
    exigir(len(a) == len(b) == 100 and reflejo(a) == b and a != b, "reflejo")
    semillas = {a[0], b[0]}
    exigir(semillas == {1, 6}, "semillas")
    exigir(not semillas & {(r-1) % 7 for r in semillas}, "ventanas")


def negativo(obj, v, lista, w, caps):
    casos = [
        ("longitud", lambda: datos(dict(obj, residuos=list(v[:-1])), 734, 7)),
        ("representante", lambda: datos(dict(obj, residuos=[7]+list(v[1:])), 734, 7)),
        ("representante", lambda: datos(dict(obj, residuos=[True]+list(v[1:])), 734, 7)),
        ("listas", lambda: cinco(lista[1:])),
        ("número de prefijos", lambda: ventanas([v[:100]])),
        ("reflejo", lambda: ventanas([v[:100]]*2)),
        ("semillas", lambda: ventanas([(0,)*100, reflejo((0,)*100)])),
        ("prolongación", lambda: inicio((0,)*127)),
        ("elección obligada", lambda: terminaciones(v[:101]+(0,)+v[102:])),
        ("huecos del prefijo", lambda: terminaciones((0,)+v[1:])),
        ("máximo", lambda: comprobar_precios(w, P[5:], (caps[0]-1,)+caps[1:])),
        ("margen", lambda: comprobar_precios([1, 0, 0], [3], [1])),
        ("datos de pesos", lambda: comprobar_precios([15, -1], [3], [5])),
        ("índice fuera de rango", lambda: recuperar(prod(FIJOS), FIJOS)),
    ]
    for motivo, prueba in casos:
        try:
            prueba()
        except ValueError as err:
            if err.args[0] == motivo:
                continue
            raise RuntimeError("causa inesperada", motivo, str(err)) from err
        raise RuntimeError("no se rechazó", motivo)
    print("VIOLATION:", len(casos), "alteraciones detectadas")
    return 10


def main():
    args = set(sys.argv[1:])
    exigir(args <= {"--completo", "--detalle", "--self-test"}, "opciones")
    obj = json.loads(leer("734.json"))
    v = datos(obj, N, 7)
    exigir(v[0] == 6 and reflejo(reflejo(v)) == v, "orientación")
    lista = json.loads(leer("cinco.json"))
    bruto = leer("precios.xz")
    w, caps = basicos(bruto)
    if "--self-test" in args:
        return negativo(obj, v, lista, w, caps)
    total = cinco(lista)
    once()
    a, b = perfil(v, 356), perfil(reflejo(v), 379)
    exigir(a != b and (a+b+N-1) % M == 0, "inicio reflejado")
    pares_desde_433(v)
    pares_desde_433(reflejo(v))
    n1, inicios1 = terminaciones(v)
    n2, inicios2 = terminaciones(reflejo(v))
    exigir(a in inicios1 and b in inicios2 and inicios2 == {(1-N-s) % M for s in inicios1},
           "comienzos por reflexión")
    exigir(not inicios1 & inicios2 and n1+n2 == 1240896803466478878720000, "cuenta")
    if "--completo" in args:
        prefijos = arbol(bruto, v, "--detalle" in args)
        alcance = "árbol completo"
    else:
        prefijos = {v[:100], reflejo(v[:100])}
        alcance = "solo prefijos dados, para exhaustividad usar --completo"
    ventanas(prefijos)
    print("CONTROL_OK", alcance, "sitios del 5", total, "comienzos en esas familias", n1+n2)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, EOFError,
            lzma.LZMAError, StructError, OverflowError) as error:
        print("VIOLATION:", str(error)[:200])
        sys.exit(10)
