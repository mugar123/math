"""B-237. Controles exactos del flujo y de los pasos de la prueba escrita."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def banda(n):
    """Primos del intervalo de exponentes (3/8, 7/16]."""
    return [p for p in range(2, isqrt(n) + 1)
            if p**8 > n**3 and p**16 <= n**7
            and all(p % d for d in range(2, isqrt(p) + 1))]


@lru_cache(maxsize=None)
def escala(n):
    """Suelo de n^(1-1/8000) por búsqueda binaria."""
    lo, hi, valor = 0, n, n**7999
    while lo + 1 < hi:
        medio = (lo + hi) // 2
        if medio**8000 > valor:
            hi = medio
        else:
            lo = medio
    exigir(lo**8000 <= valor < (lo+1)**8000, "redondeo", n)
    return lo


def perfil(n, modo):
    primos = banda(n)
    if modo == "tres":
        centros = [1]*12 + [1 + primos[0]**2]*13 + [1 + primos[1]**2]*15
        exigir(len(primos) == len(centros), "tres centros", len(primos))
    elif modo == "uno":
        centros = [1]*len(primos)
    else:
        centros = [p if j % 3 == 0 else j**3 + 7*j + 2
                   for j, p in enumerate(primos)]
    inc = defaultdict(list)
    celdas = {}
    for p, centro in zip(primos, centros):
        k = escala(n) // (p*p)
        a = (centro-1) % p + 1
        giro = p//3 if modo == "giro" else 0
        longitudes = Counter((j*k)//p for j in range(p))
        exigir(k == len(longitudes) and max(longitudes.values())
               - min(longitudes.values()) <= 1, "malla", n, p, k)
        for celda, ancho in longitudes.items():
            celdas[p, celda] = ancho
        for t, x in enumerate(range(a, n + 1, p)):
            inc[x].append((p, ((t-giro) % p)*k//p))
    perdida = Q(sum(len(ids)-1 for ids in inc.values()), n)
    if modo == "tres":
        # log(7/6) < 1/6. Esto basta para certificar T=12.
        exigir(24*perdida > Q(1, 36), "umbral verdadero", n, perdida)
        alto = [x for x in inc if len(inc[x]) >= 12]
        exigir(set(alto) == set(centros), "sitios del recorte", alto)
    else:
        alto = [x for x in inc if len(inc[x]) >= 2]
    return {x: inc[x] for x in sorted(alto)}, celdas, perdida, inc


def ley(inc, celdas, mutar):
    sitios = list(inc)
    d = {x: len(inc[x]) for x in sitios}
    z = sum(v*v for v in d.values())
    mu = {x: Q(d[x]**2, z) for x in sitios}
    filas = defaultdict(list)
    for x, ids in inc.items():
        for i in ids:
            filas[i].append(x)
    m = {i: Q(sum(d[x] for x in fila), z) for i, fila in filas.items()}
    rutas = Counter()
    repeticiones = 0
    signos = set()
    for i, fila in filas.items():
        p = i[0]
        for x, y in product(fila, repeat=2):
            # Al mutar se vuelve uniformemente por sitio, olvidando el grado.
            retorno = Q(1, len(fila)) if mutar else Q(d[y], z) / m[i]
            rutas[x, y] += Q(d[x], z)*retorno
            exigir((x-y) % p == 0, "salto sin factor", i, x, y)
            h, r = divmod((x-y)//p, p)
            if 2*r > p:
                r -= p
                h += 1
            exigir(x-y == p*(p*h+r) and abs(r) < celdas[i],
                   "salto fuera de tira", i, x, y)
            if r:
                signos.add(1 if r > 0 else -1)
            repeticiones += x == y
    exigir(sum(m.values()) == sum(rutas.values()) == 1, "masas globales")
    for x in sitios:
        izq = sum(rutas[x, y] for y in sitios)
        der = sum(rutas[y, x] for y in sitios)
        exigir(izq == mu[x] == der, "marginal de regreso", x, mu[x], der)
        for y in sitios:
            exigir(rutas[x, y] == rutas[y, x], "reversibilidad", x, y)
    return mu, rutas, m, filas, repeticiones, len(signos)


def flujo(inc, mu, rutas, m, filas):
    sitios = list(inc)
    cortes = [set(sitios[:j]) for j in range(len(sitios)+1)]
    if len(sitios) <= 10:
        cortes.extend({x for j, x in enumerate(sitios) if (b >> j) & 1}
                      for b in range(1 << len(sitios)))
    centrales = []
    for u in cortes:
        z = sum(mu[x] for x in u)
        f = sum(v for (x, y), v in rutas.items() if x in u and y not in u)
        a = {i: Q(sum(len(inc[x]) for x in fila if x in u),
                  sum(len(inc[x]) for x in fila))
             for i, fila in filas.items()}
        var = sum(m[i]*(ai-z)**2 for i, ai in a.items())
        cov = sum(mu[x]*(int(x in u)-z)*sum(a[i] for i in inc[x])/len(inc[x])
                  for x in sitios)
        exigir(f == sum(m[i]*ai*(1-ai) for i, ai in a.items())
               == z*(1-z)-var and cov == var, "flujo conjunto", z, f, var, cov)
        if Q(1, 4) <= z <= Q(3, 4):
            centrales.append((f, z, f/z))
            exigir(f > Q(1, 16) or var >= Q(1, 8), "corte central", f, z)
    return len(cortes), min(centrales) if centrales else ()


def ventaja_lineal(valores, b):
    """Máximo de una suma sobre a lo sumo b intervalos consecutivos."""
    mejor = [Q(0)]*(b+1)
    final = [Q(0)]*(b+1)
    for v in valores:
        for j in range(b, 0, -1):
            final[j] = v + max(final[j], mejor[j-1])
            mejor[j] = max(mejor[j], final[j])
    return mejor[b]


def ventaja(valores, b):
    optimo = max(ventaja_lineal(valores, b),
                 ventaja_lineal([-v for v in valores], b))
    if len(valores) <= 10:
        directo = Q(0)
        for mascara in range(1 << len(valores)):
            if (mascara & ~(mascara << 1)).bit_count() <= b:
                directo = max(directo, abs(sum(v for j, v in enumerate(valores)
                                               if (mascara >> j) & 1)))
        exigir(directo == optimo, "uniones adaptativas", b, directo, optimo)
    return optimo


def cuantiles(mu, k):
    grupos = []
    bloque = []
    masa = Q(0)
    for x, v in mu.items():
        if bloque and (masa+v)*k > 1:
            grupos.append(bloque)
            bloque = []
            masa = Q(0)
        if k*v > 1:
            grupos.append([x])
        else:
            bloque.append(x)
            masa += v
    if bloque:
        grupos.append(bloque)
    exigir(len(grupos) <= 4*k+1 and all(len(g) == 1
           or k*sum(mu[x] for x in g) <= 1 for g in grupos),
           "átomos de la partición", k, len(grupos))
    return grupos


def medir(inc, mu, rutas, m, filas):
    sitios = list(inc)
    dif = {(x, y): rutas[x, y] - mu[x]*mu[y] for x, y in product(sitios, repeat=2)}
    exacta = sum(abs(v) for v in dif.values())/2
    ventajas = {}
    for b in [1, 2, 3, len(sitios)]:
        ventajas[b] = sum(ventaja([dif[x, y] for x in sitios], b) for y in sitios)
    exigir(ventajas[1] <= ventajas[2] <= ventajas[3] <= exacta
           == ventajas[len(sitios)], "ventajas", ventajas, exacta)
    pruebas = aislados = 0
    for k in (3, 7, 23, 41):
        grupos = cuantiles(mu, k)
        aislados += sum(k*v > 1 for v in mu.values())
        masses = [sum(mu[x] for x in g) for g in grupos]
        tv = sum(abs(sum(dif[x, y] for x in g)) for g in grupos for y in sitios)/2
        for b in (1, 2, 3):
            exigir(ventajas[b] <= tv + Q(2*b, k), "encaje", b, k)
        if len(grupos) <= 10:
            bruto = sum(ventaja([dif[x, y] for x in sitios], len(grupos)) for y in sitios)
            exigir(tv <= bruto, "prueba por partes", k)
        # Contraste del coste de retirar masa en (16), con techos artificiales.
        for h in (Q(1, 5), Q(4, 5)):
            f = {}
            for i, fila in filas.items():
                total = sum(len(inc[x]) for x in fila)
                for j, g in enumerate(grupos):
                    t = Q(sum(len(inc[x]) for x in g if x in fila), total)
                    f[i, j] = min(t, h*(masses[j]+Q(1, len(grupos))))
            media = [sum(m[i]*f[i, j] for i in filas) for j in range(len(grupos))]
            retiro = 1-sum(media)
            delta = {(y, j): sum(f[i, j] for i in inc[y])/len(inc[y])-media[j]
                     for y in sitios for j in range(len(grupos))}
            tv2 = sum(mu[y]*abs(t) for (y, j), t in delta.items())/2
            norma2 = sum(mu[y]*t*t/(masses[j]+Q(1, len(grupos)))
                         for (y, j), t in delta.items())
            exigir(0 <= retiro <= 1 and tv <= tv2+retiro
                   and 2*tv2*tv2 <= norma2, "recorte vectorial", k, retiro)
            pruebas += 1
    return pruebas, aislados, int(ventajas[1] < exacta), ventajas[2]


def longitudes(n, inc, todos, mu, rutas, dos):
    """Versión finita de (24) y encaje en ventanas elegidas según la llegada."""
    ps = banda(n)
    sub = ps[:max(2, len(ps)//2)]
    s = sum(Q(1, p) for p in ps)
    t = sum(Q(1, p) for p in sub)
    razon2 = (s/t)**2
    z = sum(len(ids)**2 for ids in inc.values())
    d = {x: sum(p in sub for p, _ in ids) for x, ids in todos.items() if len(ids) >= 2}
    coste = sum(abs(len(todos[x])**2-razon2*v*v)+razon2*v for x, v in d.items())
    media = t*t - sum(Q(1, p*p) for p in sub)
    acum = espacio = Q(0)
    for y in inc:
        centro = max(inc, key=lambda x: rutas[x, y]-mu[y]*mu[x])
        ancho = n//13
        cortes = sorted((max(1, c-ancho), min(n, c+ancho)) for c in (y, centro))
        (a, b), (c, e) = cortes
        if b+1 >= c:
            cortes = [(a, max(b, e))]
        largo = sum(v-u+1 for u, v in cortes)
        dentro = {x for x in d if any(u <= x <= v for u, v in cortes)}
        parejas = sum(d[x]*(d[x]-1) for x in dentro)
        err = len(cortes)*len(sub)*(len(sub)-1)
        exigir(abs(parejas-media*largo) <= err, "parejas por intervalo", y, cortes)
        masa = sum(mu[x] for x in dentro if x in inc)
        exigir(z*masa <= s*s*largo+coste+razon2*err, "ley de longitud", y, cortes)
        acum += sum(rutas[x, y] for x in dentro if x in inc)
        espacio += mu[y]*largo
    cota = (s*s*espacio+coste+2*razon2*len(sub)*(len(sub)-1))/z
    exigir(acum <= dos+cota, "ventanas en la llegada", acum, dos, cota)
    return len(inc)


def controles_flujo(mutar):
    resumen = Counter()
    especial = ()
    for n, modo in [(2**20, "tres"), (4096, "uno"), (4096, "giro"),
                    (8192, "uno"), (8192, "giro")]:
        inc, celdas, perdida, todos = perfil(n, modo)
        mu, rutas, m, filas, rep, signos = ley(inc, celdas, mutar)
        cortes, centro = flujo(inc, mu, rutas, m, filas)
        pruebas, aislados, estricta, dos = medir(inc, mu, rutas, m, filas)
        bordes = longitudes(n, inc, todos, mu, rutas, dos)
        resumen.update(sitios=len(inc), cortes=cortes, ensayos=pruebas,
                       atomos=aislados, saltos=len(rutas)-len(inc),
                       retornos=rep, signos=signos, mejora=estricta, bordes=bordes)
        if modo == "tres":
            grados = tuple(len(v) for v in inc.values())
            y1 = 1+191**2
            f1 = sum(rutas[y1, y] for y in inc if y != y1)
            exigir(tuple(inc) == (1, y1, 1+193**2) and grados == (12, 14, 16)
                   and perdida == Q(591, 65536) and f1 == Q(21, 1937)
                   and centro == (f1, mu[y1], Q(3, 91)), "tres centros", centro)
            especial = (str(perdida), grados, tuple(map(str, centro)))
    exigir(resumen["signos"] > 0 and resumen["mejora"] > 0, "diversidad", resumen)
    return tuple(resumen.values()), especial


def frecuencias():
    """Cambios de variable de (11)-(13), calculando exponentes módulo uno."""
    candidatos = expansiones = reducciones = negativos = divisores = 0
    for p in (13, 17, 23):
        for a in range(1, p):
            inv = pow(p, -1, a)
            restos = set()
            for t in range(p):
                z = (a*t+p//2) % p-p//2
                r = (a*t-z)//p
                restos.add(z)
                exigir((0 <= r < a if z >= 0 else 0 < r <= a)
                       and (r+inv*z) % a == 0, "rama del residuo", p, a, t)
                negativos += z < 0
                for b, h in product((0, 1, 2), (-4, -1, 1, 4)):
                    q = b*p+t
                    centro, frac = divmod(h*q, p)
                    # Coeficientes de los caracteres módulo p² con peso triangular.
                    original = Counter()
                    finita = Counter()
                    for j in range(-4, 5):
                        original[(a*h*q*q-a*(centro+j)*q*p) % (p*p)] += 5-abs(j)
                        finita[(a*q*frac-a*j*q*p) % (p*p)] += 5-abs(j)
                    exigir(original == finita, "centro entero de (12)", p, q, a, h)
                    expansiones += 1
                    fase = h*r*r*p*p + h*z*(a*b+r)*p + z*frac*a
                    exigir((fase-a*a*q*frac) % (a*p*p) == 0
                           and (h*r*r-h*inv*inv*z*z) % a == 0,
                           "reducción de fase de (13)", p, q, a, h)
                    reducciones += 1
            exigir(len(restos) == p, "permutación", p, a)
            for d, h in product(range(1, 7), (-5, -2, 1, 4)):
                j = (2*d*h*inv*inv + a//2) % a - a//2
                num = 2*d*h - p*p*j
                exigir(num != 0 and num % a == 0, "divisor no nulo", p, a, d, h)
                divisores += 1
        for q, h in product(range(p//2+1, 2*p), (-3, -1, 1, 3)):
            usados = set()
            for k in range(-4, 5):
                paso = Q(h*q, p)-Q(k*p, q)
                m = (paso+Q(1, 2))//1
                if abs(paso-m) > Q(1, 16):
                    continue
                exigir(m not in usados and abs(Q(h*q*q, p*p)-Q(m*q, p)-k)
                       <= Q(q, 16*p), "único k", p, q, h, k)
                usados.add(m)
                candidatos += 1
    exigir(candidatos and negativos and divisores, "casos de frecuencia vacíos")
    return candidatos, expansiones, reducciones, negativos, divisores


def ventanas():
    """Cotas por envolventes para funciones con saltos y restos de períodos."""
    perfiles = varianzas = largos = signos = 0
    for n in (4096, 8192):
        ps = banda(n)
        for p in ps:
            indices = list(range(0, (n-1)//p+1))
            for d in (1, 3, 11, 33, 54):
                rangos = range(1-d, len(indices))
                a = {t: sum((t*p+1-q//2) % q == 0 for q in ps if q != p)
                     for t in range(1-d, len(indices)+d)}
                suavizada = {t: sum(a[t+j] for j in range(d)) for t in rangos}
                for salto in (3, 11, p):
                    g = Counter({t: ((t//salto + t//p) % 3)-1 for t in indices})
                    var = sum(abs(g[t+1]-g[t]) for t in range(-1, len(indices)))
                    centro = d*sum(g[t]*a[t] for t in indices)
                    for sig in (-1, 1):
                        mayor = {t: max(sig*g[t+j] for j in range(d)) for t in rangos}
                        cota = sum(mayor[t]*suavizada[t] for t in rangos)
                        exigir(sig*centro <= cota and
                               sum(abs(mayor[t]-sig*g[t]) for t in rangos) <= d*var,
                               "envolvente", p, d, salto, sig)
                        signos += int(sig*centro < 0)
                    perfiles += 1
                for q in ps:
                    if p == q:
                        continue
                    cuenta = [sum((t+j) % q == 0 for j in range(d)) for t in range(q)]
                    r = d % q
                    v = sum((q*c-d)**2 for c in cuenta)
                    exigir(v == q*r*(q-r) and r*(q-r) <= q*d,
                           "restos de la ventana", d, q, v)
                    varianzas += 1
                    largos += d > q
    exigir(largos and signos, "ventanas sin prueba de borde")
    return perfiles, varianzas, largos, signos


def marca(x):
    return x if x >= 12 else 0


def pares(q, salto, independiente):
    """Frecuencias exactas de los dos aciertos, con denominador q²."""
    if independiente:
        return {(0, 0): (q-1)**2, (0, 1): q-1, (1, 0): q-1, (1, 1): 1}
    return Counter({k: q*v for k, v in Counter(
        (int(a == 0), int(a == salto % q)) for a in range(q)).items()})


def distribuir(ps, salto, corte, omitir):
    ley_par = Counter({(0, 0): 1})
    for j, q in enumerate(ps):
        if j == omitir:
            continue
        siguiente = Counter()
        for (x, y), v in ley_par.items():
            for (u, w), cant in pares(q, salto, j < corte).items():
                siguiente[x+u, y+w] += v*cant
        ley_par = siguiente
    return ley_par


def covarianzas():
    ps = (11, 13, 17, 19)
    total = prod(ps)
    comparaciones = altos = positivos = negativos = 0
    for salto in (1, 11, 13, 17*19, 11*13):
        directa = Counter()
        for clases in product(*(range(p) for p in ps)):
            x = clases.count(0)
            y = sum(a == salto % p for a, p in zip(clases, ps))
            directa[x, y] += 1
        for base in (9, 10, 11, 12):
            def promedio(datos, tam):
                return Q(sum(v*marca(base+x)*marca(base+y)
                             for (x, y), v in datos.items()), tam)

            ini = promedio(directa, total)
            prev = promedio(distribuir(ps, salto, 0, -1), total**2)
            exigir(prev == ini, "promedio no desacoplado", base, salto)
            for j, q in enumerate(ps):
                act = promedio(distribuir(ps, salto, j+1, -1), total**2)
                resto = distribuir(ps, salto, j, j)
                dx = sum(v*(marca(base+x+1)-marca(base+x))
                         *(marca(base+y+1)-marca(base+y)) for (x, y), v in resto.items())
                coef = Q(q*(salto % q == 0)-1, q*q)
                exigir(prev-act == coef*Q(dx, (total//q)**2)
                       and abs(prev-act) <= 144*abs(coef),
                       "incrementos de la marca", salto, q, base)
                comparaciones += 1
                altos += abs(prev-act) > abs(coef)
                prev = act
            media = Q(sum(v*marca(base+x) for (x, _), v in directa.items()), total)
            exigir(prev == media**2, "independencia final", salto, base)
            positivos += ini > prev
            negativos += ini < prev
    exigir(altos and positivos and negativos, "no se distinguieron los signos")
    return comparaciones, altos, positivos, negativos


def modelo():
    """(23) sobre siete sitios múltiples, y muestreo sin reemplazo."""
    etiquetas = {x: {(x+i) % 7 for i in range(3)} | {7+x} for x in range(7)}
    h = len(etiquetas)
    grado = len(etiquetas[0])
    tam = Counter(i for ids in etiquetas.values() for i in ids)
    exigir(max(len(etiquetas[x] & etiquetas[y]) for x, y in combinations(etiquetas, 2))
           <= 2, "ternas en el ejemplo")
    diagonal = fuera = Q(0)
    recuentos = 0
    for y in etiquetas:
        pesos = [sum(Q(1, grado*tam[i]) for i in etiquetas[x] & etiquetas[y])
                 for x in etiquetas]
        exigir(sum(pesos) == 1, "probabilidades de retorno", y)
        diagonal += pesos[y]
        pesos[y] = 0
        fuera += sum(v*v for v in pesos)
        for l in range(1, h):
            total = [sum(selec) for selec in combinations(pesos, l)]
            t = Q(l, h)
            media = sum(total)/len(total)
            var = sum((x-media)**2 for x in total)/len(total)
            exigir(media == t*sum(pesos) and var <= t*sum(v*v for v in pesos),
                   "varianza sin reemplazo", l, y)
            recuentos += len(total)
    exigir(diagonal == Q(len(tam), grado)
           and fuera <= Q(2, grado**2)*sum(Q(v-1, v) for v in tam.values()),
           "coste de la diagonal", diagonal, fuera)
    return recuentos, str(diagonal/h), str(fuera/h)


def exponentes():
    u, v = Q(368, 1000), Q(3685, 10000)
    theta = min(3*u-1, 1-2*v)/1000
    d = (3*u-1)/2
    exigir(theta == Q(104, 10**6) and d+theta < 1-2*v
           and 1-2*v == Q(263, 1000) and 1-2*u+d == Q(316, 1000)
           and 1-2*u+d < Q(32, 100) < Q(7, 19)+theta,
           "perfil de la banda corta")
    perfiles = 0
    for i, j in combinations(range(34, 50), 2):
        a, b = Q(i, 100), Q(j, 100)
        om = min(3*a-1, 1-2*b)
        t = om/1000
        k = min((3*a-1)/24, Q(1, 200))
        for z in (a, (a+b)/2, b):
            r = (1-z)/2 + k
            exigir(Q(16, 100) < r < z and 1-2*z+3*k < (1-z)/2
                   and 18*t-om/3 < -4*t
                   and 2*b-1+5*t/2 < -t/2, "holguras", a, b, z)
            perfiles += 1
    return perfiles, str(theta), str(d)


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: verificar.py [--self-test]")
    medidas = controles_flujo(sys.argv[1:] == ["--self-test"])
    print("CONTROL_OK flujo", medidas, "frecuencias", frecuencias(),
          "ventanas", ventanas(), "covarianzas", covarianzas(),
          "modelo", modelo(), "exponentes", exponentes())


if __name__ == "__main__":
    main()
