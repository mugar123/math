"""B-320. Control entero sin dependencia del generador ni de otros paquetes."""

from collections import Counter
import json
from math import isqrt
from pathlib import Path
import sys


def require(ok, texto):
    if not ok:
        raise ValueError(texto)


def objeto(pares):
    d = dict(pares)
    require(len(pares) == len(d), "clave repetida")
    return d


def datos(nombre):
    ruta = Path(__file__).with_name(nombre)
    contenido = json.loads(ruta.read_text("utf-8"), object_pairs_hook=objeto)
    require(type(contenido) is list, "se esperaba una lista")
    return contenido


PRIMOS = [p for p in range(2, 3890)
          if all(p % d for d in range(2, isqrt(p) + 1))]


def primos(q, n):
    return [p for p in PRIMOS if q <= p <= n]


def lista(reg, q, e):
    require(type(reg) is dict and set(reg) == {"n", "q", "residuos"}, "campos")
    require(type(reg["n"]) is int and reg["n"] == e, f"extremo {e}")
    require(type(reg["q"]) is int and reg["q"] == q, f"corte en {e}")
    ps, rs = primos(q, e), reg["residuos"]
    require(type(rs) is list and len(rs) == len(ps), f"longitud en {e}")
    for p, r in zip(ps, rs, strict=True):
        require(type(r) is int and 0 <= r < p, f"residuo para {p} en {e}")
    return dict(zip(ps, rs, strict=True))


def grados(n, clases):
    g = [0] * (n + 1)
    for p, r in clases.items():
        for x in range(r or p, n + 1, p):
            g[x] += 1
    return g


def cubrir(n, q, clases):
    require(list(clases) == primos(q, n), f"primos para {n}")
    g = grados(n, clases)
    if 0 in g[1:]:
        raise ValueError(f"n={n} q={q} hueco en {g.index(0, 1)}")
    return g


def perfil(n, q, clases, histograma, centro, exceso, cruces):
    g = cubrir(n, q, clases)
    require(Counter(g[1:]) == histograma, f"grados en {n}")
    require(g[centro] == max(g), f"centro en {n}")
    require(sum(g) == n + exceso, f"exceso en {n}")
    require(sum(t * (t - 1) // 2 for t in g) == cruces, f"cruces en {n}")


def bloques():
    for q, inicio, fin in [(11, 2477, 3888), (13, 3727, 3727),
                           (13, 3727, 3727), (13, 3733, 3733),
                           (13, 3733, 3739), (13, 3761, 3888)]:
        b = inicio
        for n in range(inicio, fin + 1):
            if n == fin or n + 1 in PRIMOS:
                yield q, b, n
                b = n + 1


def coberturas(registros, negativo):
    requeridos = list(bloques())
    require(len(requeridos) == len(registros) == 193, "número de listas")
    trece, vistos = [], {11: set(), 13: set()}
    total = 0
    for reg, (q, b, e) in zip(registros, requeridos, strict=True):
        clases = lista(reg, q, e)
        if q == 11:
            require(all(clases[p] == 1870 % p for p in primos(11, 409)),
                    f"prefijo de 11 en {e}")
        else:
            if negativo and not trece:
                # Alteración válida como residuo, inválida como cobertura.
                cubrir(e, q, clases)
                clases[3727] = (clases[3727] + 1) % 3727
            trece.append(clases)
        for n in range(b, e + 1):
            cubrir(n, q, clases)
            vistos[q].add(n)
        total += len(clases)
    require(not negativo, "mutación inadvertida")
    require(total == 88129, "cantidad de residuos")
    require(vistos[11] == set(range(2477, 3889)), "tramos del 11")
    require(vistos[13] == {3727} | set(range(3733, 3740)) | set(range(3761, 3889)),
            "tramos del 13")
    require(sum(vistos[11]) == 4493690 and sum(vistos[13]) == 519415, "sitios")
    require(len(trece) == 21, "listas del 13")
    primera = lista(registros[0], 11, 2502)
    perfil(2502, 11, primera, {1: 2175, 2: 317, 3: 8, 4: 1, 79: 1}, 1870, 414, 3428)
    for c in trece[:2]:
        perfil(3727, 13, c, {1: 3339, 2: 370, 3: 17, 87: 1}, 1861, 490, 4162)
        require(all(c[p] == 1861 % p for p in primos(13, 397))
                and c[401] != 1861 % 401, "alineación hasta 397")
        require(all(any(x % p == r for p, r in c.items()) for x in range(1, 3728)),
                "control por congruencias en 3727")
    require(trece[5] | {3767: 0} == trece[6], "prolongación hasta 3768")
    return trece[:3]


# B-308, descuento de las primeras clases en cada fila. Se prueba el
# máximo tras borrar la UNIÓN de clases de índices de los primos previos.
def techo(fila, anteriores, marca):
    def visitar(j, peso):
        nonlocal marca
        if peso <= marca:
            return
        if j == len(anteriores) or anteriores[j] > len(fila):
            marca = peso
            return
        t = anteriores[j]
        costes = [(sum(fila[r::t]), r) for r in range(t)]
        minimo = min(costes)[0]
        if j + 1 == len(anteriores):
            marca = max(marca, peso - minimo)
            return
        if not minimo:
            visitar(j + 1, peso)
            return
        for perdida, r in sorted(costes):
            if peso - perdida <= marca:
                break
            original = fila[r::t]
            fila[r::t] = [0] * len(original)
            visitar(j + 1, peso - perdida)
            fila[r::t] = original

    visitar(0, sum(fila))
    return marca


def cota(w, b, h, p, anteriores):
    v = b % p
    valor = 0
    for r in {1, v, v + 1, p, (h - 1) % p + 1, (b - h) % p + 1}:
        if 0 < r <= 1 + (b - r) % p:
            valor = techo(w[r::p], anteriores, valor)
    return valor


def excluir_17():
    esperados = [(2477, 67682), (3049, 51506), (3413, 31250), (3607, 15631),
                 (3691, 6040), (3727, 12638), (3803, 7320), (3851, 3645),
                 (3877, 1318), (3881, 153)]
    ps = primos(17, 3889)
    i = ps.index(2477)
    for base, esperado in esperados:
        b = ps[i]
        require(b == base, "salto sin comprobar al excluir 17")
        h, d = b // 3, b // 16
        s = 3 if b < 3700 else 5
        w = [0] + [d + min(x, b + 1 - x, h) for x in range(1, b + 1)]
        tope = sum(cota(w, b, h, p, ps[:min(j, s)])
                   for j, p in enumerate(ps[:i + 1]))
        delta = sum(w) - tope
        require(delta == esperado and delta > 0, f"margen del 17 en {b}")
        i += (delta + d + h - 1) // (d + h)
    require(ps[i] == 3889, "fin de exclusión del 17")


def saldo(u, f):
    m = len(u) - len(f)
    require(0 < m <= len(f), "número de parejas")
    return sum(u[-m:]) - sum(u[:m]) - sum(f[:m])


def terminar(n, c, tope, esperado):
    # Localiza las parejas obligadas sin importar cómo fue hecha la búsqueda.
    bajos = {p: r for p, r in c.items() if p <= tope}
    f = [p for p in c if p > tope]
    require(2 * f[0] > n, "cola con posibles ternas")
    g = grados(n, bajos)
    u = [x for x in range(1, n + 1) if not g[x]]
    m, s = len(u) - len(f), saldo(u, f)
    require(s >= 0 and m < len(f), "saldo inicial")
    filas = [u, [-x for x in reversed(u)], f]
    posibles, obligados = [], []
    for v in filas:
        posibles.append({abs(x) for x in v if x <= v[m - 1] + s})
        obligados.append({abs(x) for x in v if x < v[m] - s})
    a, b, p = posibles
    require(not a.intersection(b), "extremos solapados")
    aristas = [(x, x + t, t) for x in a for t in p if x + t in b]
    observados = (len(u), len(f), m, s, len(aristas))
    for _ in range(m):
        veces = Counter((i, x) for e in aristas for i, x in enumerate(e))
        candidatos = [(veces[i, x], i, x) for i in range(3) for x in obligados[i]]
        require(candidatos and min(candidatos)[0] == 1, f"sin pareja forzada en {n}")
        _, i, x = min(candidatos)
        e = next(t for t in aristas if t[i] == x)
        require(c[e[2]] == e[0] % e[2], f"pareja ajena a la lista en {n}")
        aristas = [t for t in aristas if all(t[j] != e[j] for j in range(3))]
        for j in range(3):
            obligados[j].discard(e[j])
        u.remove(e[0])
        u.remove(e[1])
        f.remove(e[2])
    require(len(u) == len(f) and not any(obligados), "huecos finales")
    require(u[-1] < f[0] and u[0] + f[0] > n, "clases finales no unitarias")
    require(sorted(c[p] for p in f) == u, f"biyección en {n}")
    require(observados + (len(u), u[0], u[-1], f[0]) == esperado,
            f"datos de la clasificación en {n}")
    if n in (734, 3727):
        require(all(x % p != r for p, r in c.items() if p not in f
                    for x in (0, n + 1)), "vecinos alcanzados por el prefijo o parejas")
        require(u[-1] < f[0] and u[0] + f[0] > n + 1, "vecinos de las clases finales")


def ventana(n, k, c, inicio, fin):
    # Ambos extremos incluidos. Posiciones en la numeración de la lista original.
    bajos = {p: r for p, r in c.items() if 2 * p <= n}
    f = [p for p in c if 2 * p > n and p <= k]
    require(primos(k + 1, n) == [n] and max(bajos) < k, "primo perdido")
    require(f and 2 * f[0] > k, "cola sin garantía de parejas")
    require(0 <= inicio <= fin <= n - k, "ventana")
    dueños = [[] for _ in range(k + fin + 1)]
    for p, r in bajos.items():
        for x in range(r or p, k + fin + 1, p):
            if x > inicio:
                dueños[x].append(p)
    u, privados = [], {p: [] for p in bajos}
    for x in range(1 + inicio, k + fin + 1):
        if not dueños[x]:
            u.append(x)
        elif len(dueños[x]) == 1:
            privados[dueños[x][0]].append(x)
    require(u and fin < u[0] <= u[-1] <= k + inicio, "extremos de los huecos")
    return bajos, f, u, privados


def tanteo(c):
    # El precio simétrico da una poda para S>=0. Se comprueba cada superviviente.
    casos = []
    for h in range(7):
        bajos, f, u, privados = ventana(3733, 3727, c, h, h)
        m = len(u) - len(f)
        a, b, l = u[m - 1], u[-m], f[m - 1]
        t = l - b + a
        w = [t - max(0, a - x, x - b) for x in range(3734)]
        require(min(w) > 0 and saldo(u, f) == (-332 if h < 5 else -794), "saldo bruto")
        delta = sum(w[x] for x in u) - sum(t + max(0, l - p) for p in f)
        require(delta == -saldo(u, f) > 0, "precio simétrico")
        for p, r in bajos.items():
            carga = [0] * p
            for x in u:
                carga[x % p] += w[x]
            coste = sum(w[x] for x in privados[p])
            if max(carga) < delta + coste:
                continue
            for j, v in enumerate(carga):
                if j == r or v < delta + coste:
                    continue
                resto = sorted(privados[p] + [x for x in u if x % p != j])
                if len(f) < len(resto) <= 2 * len(f):
                    s = saldo(resto, f)
                    if s >= 0:
                        casos.append((h, p, j, s))
    require(len(casos) == 18 and all(h == 0 and p == 1783 for h, p, _, _ in casos)
            and (0, 1783, 1061, 215) in casos, "candidatos del saldo bruto")


def precio(n, k, c, inicio, fin, a0, a1, d, l, esperado):
    bajos, f, u, privados = ventana(n, k, c, inicio, fin)
    t = l - d
    a = (a0, a1)
    b = (a1 + d, a0 + d)
    w = [t - max(0, a[x % 2] - x) - max(0, x - b[x % 2])
         for x in range(k + fin + 1)]
    require(0 < min(w) <= max(w) <= t and all(p % 2 for p in f), "precio por paridad")
    delta = sum(w[x] for x in u) - sum(t + max(0, l - p) for p in f)
    ps = list(bajos)
    costes = {p: sum(w[x] for x in privados[p] if fin < x <= k + inicio)
              for p in ps}
    cargas, ganancias = {}, {}
    for p, r in bajos.items():
        v = [0] * p
        for x in u:
            v[x % p] += w[x]
        v[r] = -1
        cargas[p] = v
        ganancias[p] = max(v) - costes[p]
    mayor = max(ganancias.values())
    require(delta > max(0, mayor), f"cambio individual en {n}")
    if len(esperado) == 2:
        require((delta, mayor) == esperado, "control de un cambio")
        return

    # Cambian dos primos. Cada cual podría recuperar sitios privados del otro.
    cruces = {}
    dos = -sum(w)
    for p in ps:
        v = cargas[p]
        extra = [0] * p
        for q in ps:
            if p == q:
                continue
            mejor = ganancias[p]
            for x in privados[q]:
                r = x % p
                if v[r] >= 0:
                    extra[r] += w[x]
                    mejor = max(mejor, v[r] + extra[r] - costes[p])
            for x in privados[q]:
                extra[x % p] = 0
            if p < q:
                cruces[p, q] = mejor
            else:
                dos = max(dos, mejor + cruces[q, p])
    require(delta > dos and (delta, mayor, dos) == esperado, f"dos cambios en {n}")


def estructura(trece):
    refs = datos("referencias.json")
    require(len(refs) == 2, "referencias")
    siete = lista(refs[0], 7, 734)
    once = lista(refs[1], 11, 1872)
    a, b, base = trece
    perfil(734, 7, siete, {1: 649, 2: 78, 3: 5, 4: 1, 21: 1}, 356, 111, 309)
    perfil(1871, 11, once, {1: 1666, 2: 196, 3: 8, 46: 1}, 906, 257, 1255)
    cubrir(1872, 11, once)
    terminar(734, siete, 409, (76, 50, 26, 44, 93, 24, 260, 464, 569))
    terminar(1871, once, 1181, (135, 92, 43, 0, 136, 49, 636, 1217, 1493))
    terminar(3727, a, 2477, (210, 153, 57, 0, 190, 96, 1285, 2520, 2953))
    terminar(3727, b, 2477, (208, 153, 55, 126, 201, 98, 1220, 2492, 2843))
    require(any(a[p] != b[p] for p in primos(13, 2477)), "familias iguales")
    for c in (a, b):
        require((c[13] * 2 - 3728) % 13 != 0, "reflejo indiscernible")
    cambios = [(p, base[p], b[p]) for p in primos(13, 1866) if base[p] != b[p]]
    require(cambios == [(1307, 629, 400), (1783, 162, 1061)], "cambios hasta 1866")
    tanteo(base)
    precio(3733, 3727, base, 0, 4, 1178, 1285, 1259, 2917, (502, 492))
    precio(3733, 3727, base, 5, 6, 1194, 1301, 1243, 2927, (998, 214))
    precio(3727, 3719, a, 0, 8, 1244, 1301, 1191, 2953, (1690, 114, 228))
    precio(3727, 3719, b, 0, 8, 1220, 1285, 1217, 2927, (1572, 130, 260))
    precio(1871, 1867, once, 0, 2, 626, 589, 611, 1487, (356, 74, 148))
    precio(1871, 1867, once, 3, 4, 626, 613, 593, 1489, (588, 26, 52))


def main():
    try:
        require(sys.argv[1:] in ([], ["--self-test"]), "opción desconocida")
        trece = coberturas(datos("testigos.json"), bool(sys.argv[1:]))
        estructura(trece)
        excluir_17()
        print("CONTROL_OK 193 listas 11:2477..3888 13:3727,3733..3739,3761..3888 "
              "17 excluido 2477..3888 terminaciones=24!,49!,96!,98! cambios=2")
        return 0
    except (OSError, ValueError, TypeError, IndexError, KeyError, RecursionError) as error:
        print("VIOLATION:", error)
        return 10


if __name__ == "__main__":
    sys.exit(main())
