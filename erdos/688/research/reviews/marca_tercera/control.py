"""Revisión B-157. Contrastes enteros de las dos leyes y del modelo."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import lcm, prod
from pathlib import Path


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def fuentes():
    carpeta = Path(__file__).resolve().parents[2] / "packets" / "marca_tercera"
    huellas = {
        "informe.md": "700b887eebbe497b6aa5711ff44c96d4c62774f61aa9f11472fb714992796107",
        "verificar.py": "dde96d494b4e78dbf9cbef7e32d032c216faffb64bd5803436c838e291e0a404",
    }
    for nombre, esperada in huellas.items():
        exigir(sha256((carpeta / nombre).read_bytes()).hexdigest() == esperada, nombre)


def modelo(alterar):
    # Sin clases aritméticas. Mismos tamaños de filas y parejas que en clase cero.
    n, primos = 520, (11, 13, 17, 19, 23)
    inicial = [{11, 13, 17}, {11, 13, 19}, {11, 13, 19}, {11, 17, 23}]
    metas = {(p, q): n // (p * q) for p, q in combinations(primos, 2)}
    for par, meta in metas.items():
        exigir(sum(set(par) <= s for s in inicial) <= meta, "exceso inicial", par)
    posiciones = [s for i, s in enumerate(inicial)
                  if all(i == j or len(s & t) < 3 for j, t in enumerate(inicial))]
    exigir(posiciones == [inicial[0], inicial[3]], "poda de ternas")
    for par, meta in metas.items():
        faltan = meta - sum(set(par) <= s for s in posiciones)
        posiciones.extend(set(par) for _ in range(faltan))
    for p in primos:
        faltan = n // p - sum(p in s for s in posiciones)
        exigir(faltan >= 0, "capacidad", p)
        posiciones.extend({p} for _ in range(faltan))
    exigir(len(posiciones) <= n, "espacio")
    filas = {p: {j for j, s in enumerate(posiciones) if p in s} for p in primos}
    for p, q in metas:
        exigir(len(filas[p]) == n // p and len(filas[q]) == n // q, "tamaño")
        exigir(len(filas[p] & filas[q]) == metas[p, q], "pareja")
    for p, q, r in combinations(primos, 3):
        exigir(len(filas[p] & filas[q] & filas[r]) <= 1, "terna")

    # En X_11,17 y X_13,17 se fija 0 en la terna y p en el otro destino.
    # El segundo punto libre de X_11,13 tiene la misma ley marginal que el primero.
    p, q, r = primos[:3]
    exigir(filas[p] & filas[q] & filas[r] == {0}, "terna fija")
    exigir(metas[p, q] == 3 and metas[p, r] == metas[q, r] == 2, "escenario")
    libres = {a: set(range(len(filas[a]))) - {0, a} for a in (p, q)}
    total = izq = der = ambos = suma = 0
    for i, j in product(libres[p], libres[q]):
        u, v = int(i % p == 0), int(j % q == 0)
        if alterar and u != v:
            continue
        total += 1
        izq += u
        der += v
        ambos += u * v
        suma += (p * u - 1) * (q * v - 1)
    exigir(ambos * total == izq * der, "independencia", f"casos={total}",
           f"izquierda={izq}", f"derecha={der}", f"ambos={ambos}")
    exigir((total, izq, der, ambos) == (1710, 114, 90, 6), "índices libres")
    exigir(suma == (p * 3 - 45) * (q * 2 - 38), "esperanza de dos factores")
    # Media del producto centrado, dividida por 4/(pq), sobre los tres puntos.
    con_terna = total * (p - 1) * (q - 1) + 2 * suma
    exigir(con_terna != 3 * suma and con_terna != 0, "sesgo de la terna")
    return total


def cajas():
    # Para cada k, (h,j) está determinado. Los prefijos del histograma 2D
    # cuentan todas las longitudes a la vez. Los orígenes pasan a c,c'.
    casos = 0
    for r in (2, 3, 5, 7, 11):
        escala = lcm(*(2 * t for t in range(1, r // 2 + 1)))
        v = [r * escala] + [r * escala // (2 * min(t, r - t)) for t in range(1, r)]
        simple = doble = 0
        for z in range(1, r):
            inv = pow(z, -1, r)
            e1 = sum(v[a] * v[a * z % r] for a in range(1, r))
            e2 = sum(v[(a + b) % r] * v[a * z % r] * v[b * inv % r]
                     for a, b in product(range(r), repeat=2) if a or b)
            simple += e1
            doble += e2
            peor1 = peor2 = 0
            for c, d in product(range(r), repeat=2):
                tabla = [[0] * r for _ in range(r)]
                for k in range(r):
                    tabla[(c - k) * inv % r][(d - k) * z % r] += 1
                    columnas = [0] * r
                    for h, fila in enumerate(tabla, 1):
                        cuenta = 0
                        for j, dato in enumerate(fila, 1):
                            columnas[j - 1] += dato
                            cuenta += columnas[j - 1]
                            peor2 = max(peor2, abs(r**2 * cuenta - (k + 1) * h * j))
                        peor1 = max(peor1, abs(r * cuenta - (k + 1) * h))
            exigir(peor1 * escala**2 <= e1 and peor2 * escala**3 <= e2, "cajas", r, z)
            casos += r**5
        exigir(simple == sum(v[1:])**2 and doble <= 2 * sum(v)**3, "suma de errores", r)
    return casos


def concordancia():
    # Se emplean c_p enteros divisibles por cada primo.
    primos = (3, 5, 7, 11)
    m = prod(primos)
    casos = unicas = repetidas = 0
    for n in (104, 105, 106):
        for origen in product(*(range(1, p + 1) for p in primos)):
            filas = {p: set(range(b, n + 1, p)) for p, b in zip(primos, origen)}
            h = set().union(*(filas[p] & filas[q] for p, q in combinations(primos, 2)))
            w = sum(sum(x in f for f in filas.values()) - 1 for x in h)
            triple = len(filas[3] & filas[5] & filas[7])
            exigir(triple <= 1 or n > 105, "límite de terna")
            unicas += triple == 1
            repetidas += triple == 2
            for a, b, c in (((3, 5), (7,), (11,)), ((3,), (5,), (7, 11))):
                grados = {x: tuple(sum(x in filas[p] for p in grupo) for grupo in (a, b, c))
                          for x in h}
                escala = sum(m**2 // p for p in c)
                energias = []
                for grupo in (a, b):
                    coef = sum(m**2 // p for p in grupo)
                    peso = {p: escala if p in grupo else -coef for p in grupo + c}
                    exigir(sum(t // p for p, t in peso.items()) == 0, "centrado")
                    energia = sum(sum(t for p, t in peso.items() if x in filas[p])**2 for x in h)
                    diag = sum(t*t * len(h & filas[p]) for p, t in peso.items())
                    principal = -n * sum((t // p)**2 for p, t in peso.items())
                    resto = sum(2 * (peso[p] // p) * (peso[q] // q) *
                                (p * q * len(filas[p] & filas[q]) - n)
                                for p, q in combinations(peso, 2))
                    exigir(energia == diag + principal + resto, "energía (11)")
                    exigir(diag <= 2*w*max(coef, escala)**2, "diagonal (11)")
                    exigir(abs(resto) <= sum(map(abs, peso.values()))**2, "redondeo (11)")
                    energias.append((energia, coef))
                for t in (1, 2, 3):
                    bajo = sum(i*j for i, j, k in grados.values() if k < t)
                    cota = sum(e + 2*t*w*d*d for e, d in energias)
                    exigir(escala**2 * bajo <= cota, "cuantil (11)")
                    exigir(sum(i*k for i, j, k in grados.values() if k < t) <= t*w,
                           "retirada de destinos bajos")
                casos += 1
    exigir(unicas and repetidas, "frontera del producto")
    return casos, repetidas


def fase(p, r, bp, br, x, ys, hist):
    # Dos veces las partes reales se representan por z^a + z^(-a).
    # Multiplicar por el conjugado de la suma de fases evita calcular arg.
    inv = pow(r, -1, p)
    exp = [inv * ((y - bp) // p) % p for y in ys]
    raiz = inv * ((x - bp) // p) % p
    exigir(all((b - a) % p == 1 for a, b in zip(exp, exp[1:])), "progresión")
    izq, der = Counter(), Counter()
    for i, multiplicidad in hist.items():
        for j in exp:
            izq[(inv * i - j) % p] += multiplicidad
            izq[(j - inv * i) % p] += multiplicidad
    for a, b in product(exp, repeat=2):
        der[(a - b + raiz) % p] += 1
        der[(a - b - raiz) % p] += 1
    exigir(izq == der, "contraste por pareja")
    for y in ys:
        error = (inv * r - 1) * (y - x) + (br - x) * pow(p*p, -1, r) * p*p
        exigir(error % (p*p*r) == 0, "identidad (15)")


def filas_reales():
    a, b, c = (17, 19), (23, 29), (31, 37)
    primos = a + b + c
    perfiles = fases = pruebas = multiples = vacios = 0
    frontera = False
    for n in (1053, 1054, 1055, 1258):
        origenes = list(product(*((1, p) for p in primos)))
        origenes.append((1, 1, 1, 1, 1 + 323 % 31, 1 + 323 % 37))
        for origen in origenes:
            rep = dict(zip(primos, origen))
            filas = {p: set(range(rep[p], n + 1, p)) for p in primos}
            raices = set.union(*(filas[p] for p in a)) & set.union(*(filas[q] for q in b))
            da = {x: sum(x in filas[p] for p in a) for x in raices}
            db = {x: sum(x in filas[q] for q in b) for x in raices}
            perfiles += 1
            for r in c:
                destinos = {p: sorted(filas[p] & filas[r]) for p in a}
                alta = filas[c[0]] & filas[c[1]]
                for p in a:
                    ys = destinos[p]
                    k = len(ys)
                    exigir(0 < k < p, "longitud")
                    marca = {x: (1 if x in filas[r] else -1) * db[x]
                             for x in raices & filas[p]}
                    bruto = [0] * p
                    for x, peso in marca.items():
                        hist = Counter(((y - x) // p) % p for y in ys)
                        exigir(len(hist) == k, "duplicado real")
                        fase(p, r, rep[p], rep[r], x, ys, hist)
                        fases += 1
                        for i in range(p):
                            bruto[i] += peso * (p * hist[i] - k)
                    # Normalización de la convolución de §7.2, sin redondear.
                    f = [sum(w for x, w in marca.items() if (x-rep[p]) // p % p == i)
                         for i in range(p)]
                    g = [p * sum((y-rep[p]) // p % p == i for y in ys) - k for i in range(p)]
                    conv = [sum(f[t] * g[(t+i) % p] for t in range(p)) for i in range(p)]
                    exigir(conv == bruto and sum(conv) == 0, "variación (1)")

                for h, modo in product((4, 7, 23), range(3)):
                    arcos = {}
                    for p in a:
                        k = len(destinos[p])
                        largo = p // (h * k)
                        mult = (1, pow(31, -1, p), -1)[modo]
                        inicio = (323 // p, 0, p-1)[modo]
                        arco = {i for i in range(p) if (mult*i - inicio) % p < largo}
                        exigir(len(arco) == largo, "arco")
                        arcos[p] = arco
                        vacios += not arco
                    suma = total = descarte = malas = 0
                    for x in raices:
                        cobros = []
                        todos = bajos = colisiones = 0
                        for p in a:
                            if x not in filas[p]:
                                continue
                            dentro = [y for y in destinos[p] if (y-x)//p % p in arcos[p]]
                            u = len(dentro)
                            todos += u
                            bajos += sum(y not in alta for y in dentro)
                            colisiones += u*(u-1)
                            multiples += u > 1
                            if u == 1 and dentro[0] in alta:
                                cobros.append(dentro[0])
                        g = len(cobros)
                        if x not in filas[r]:
                            exigir(x not in cobros and g <= 2 * len(set(cobros)), "destinos")
                            if g == 2 and cobros == [324, 324] and x == 1:
                                frontera = True
                        masa = da[x] * db[x]
                        suma += masa * abs(h * g - da[x]) // da[x]
                        total += db[x] * abs(h * todos - da[x])
                        descarte += db[x] * (todos - g)
                        malas += db[x] * (bajos + colisiones)
                    exigir(suma <= total + h * descarte and descarte <= malas, "coste (13)")
                    pruebas += 1
    exigir(frontera and multiples and vacios, "casos frontera")
    return perfiles, fases, pruebas, multiples, vacios


def momentos():
    # Promedio factorial exacto de una muestra SIN reemplazo, antes del truncamiento.
    casos = 0
    for p, tam, k, largo in ((11, 47, 2, 1), (29, 34, 3, 2), (37, 42, 3, 3)):
        posibles = []
        for y in range(tam):
            posibles.append({t for t in range(p) if (5 * (y - t) + 1) % p < largo})
        completo = Counter(t for arco in posibles for t in arco)
        factorial = sum(a*(a-1) for a in completo.values())
        suma = muestras = 0
        for indices in combinations(range(tam), k):
            u = Counter(t for i in indices for t in posibles[i])
            exigir(sum(u.values()) == k * largo, "media de arco")
            suma += sum(a*(a-1) for a in u.values())
            muestras += 1
        exigir(suma * tam * (tam - 1) == muestras * k * (k - 1) * factorial,
               "muestreo factorial")
        exigir(suma * p <= 4 * (k * largo)**2 * muestras, "cota en esperanza (14)")
        casos += muestras
    return casos


if __name__ == "__main__":
    cli = ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    fuentes()
    libres = modelo(cli.parse_args().self_test)
    num_cajas = cajas()
    casos, ternas = concordancia()
    datos, frecuencias, pruebas, varios, cero = filas_reales()
    muestras = momentos()
    print(f"CONTROL_OK libres={libres} cajas={num_cajas} concordancias={casos} "
          f"ternas_repetidas={ternas} perfiles={datos} fases={frecuencias} "
          f"recortes={pruebas} múltiples={varios} vacíos={cero} muestras={muestras}")
