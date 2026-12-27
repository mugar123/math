"""B-257. Control independiente con enteros y fracciones, sin ficheros auxiliares."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
import sys


def comprobar(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def constante():
    # log(1+x) por la serie alternada, sin el cambio de variable del autor.
    x = F(131, 368)
    inf = sum((-1)**(j+1) * x**j / j for j in range(1, 25))
    sup = inf + x**25 / 25

    def defecto(z, c):
        return (1 + c)**2 * z*z - 1 - (4*z - 1)**2

    comprobar(F(3, 10) < inf < sup < F(1, 2), "masa", inf, sup)
    bajo, alto = F(23610118, 10**7), F(2361012, 10**6)
    comprobar(defecto(sup, bajo) < 0 < defecto(inf, alto), "extremos 11c")
    comprobar(alto - F(198, 100) == F(381012, 10**6), "dos clases")
    return "2.3610118..2.361012"


def grados(n, primos, b):
    vs = [[] for _ in range(n)]
    for p in primos:
        for i in range(b[p], n, p):
            vs[i].append(p)
    g = [max(0, len(fila)-1) for fila in vs]
    saldos = {}
    for p in primos:
        for z in range(p):
            saldos[p, z] = sum(g[z::p])
    return vs, g, saldos


def proyeccion(g, d, b, saldos, datos):
    # Descuento real de cada clase repetida. La masa 1/p ya cancela el p.
    n = len(g)
    m = [0]*n
    bruto = retirado = duplicados = 0
    for p, entradas in datos.items():
        vistos = set()
        for valor, entera, h in sorted(entradas, reverse=True)[:3]:
            z = (b[p]+h) % p
            bruto += valor
            if z in vistos:
                comprobar(not entera and valor <= saldos[p, z], "segunda oferta")
                retirado += valor
                duplicados += 1
            else:
                vistos.add(z)
                for i in range(z, n, p):
                    m[i] += 1
    total = sum(v*u for v, u in zip(m, g))
    comprobar(bruto - retirado <= total, "suma sin duplicados")
    l = [v+u for v, u in zip(d, m)]
    dot = sum(v*u for v, u in zip(l, g))
    cuadrado = sum(v*v for v in g)
    exterior = [v for v, u in zip(l, g) if not u]
    en_b = sum(l)-sum(exterior)
    pares = sum(v*(v-1) for v in l)
    for j in range(5):
        cota = pares + en_b - 2*j*sum(exterior) + j*(j+1)*len(exterior)
        exacto = sum(v*v for v, u in zip(l, g) if u)
        resto = sum((v-j)*(v-j-1) for v in exterior)
        comprobar(cota == exacto+resto >= exacto and dot**2 <= cuadrado*cota,
                  "proyección sobre B", j, n)
    return duplicados, int(retirado > 0)


def primos_reales():
    # Se resta uno a TODAS las posiciones, incluso al determinar los residuos.
    pruebas = Counter()
    for n in (79, 196, 665, 1051):
        ps = tuple(p for p in range(2, 34) if all(p % i for i in range(2, p))
                   and n**368 < p**1000 <= n**499)
        a = tuple(p for p in ps if p**1000 <= n**369)
        comprobar(len(a) == 1 and len(ps) >= 2 and n < 34**2, "banda", n)
        comprobar(all(prod(t) > 2*n-2 for t in combinations(ps, 3)), "tres divisores")
        den = prod(ps)
        s = sum(den//p for p in ps)
        hlista = sorted({1-n, n-1, 1, -1, 2-n, n-2, -2, 2, 0,
                         *ps, *(-p for p in ps), *(1+p for p in ps)})
        for semilla in range(12):
            b = {p: (semilla*(j**2+3*j+1) + semilla**2) % p
                 for j, p in enumerate(ps)}
            vs, g, saldos = grados(n, ps, b)
            d = list(map(len, vs))
            w = F(sum(g), n)
            sa = den//a[0]
            st = s-sa
            residual = cruces = momentos = 0
            for fila, v in zip(vs, g):
                aa = sum(p in a for p in fila)
                at = len(fila)-aa
                ga = max(0, aa-1)
                inc = v-ga
                residual += (sa*inc-st*ga)**2 + inc*sa**2 + ga*st**2
                cruces += 2*s*sa*int(aa > 0)*at
                momentos += sa**2*at*(at-1)+st**2*aa*(aa-1)-2*sa*st*aa*at
            comprobar(residual == cruces+momentos, "identidad B-196")
            ofertas = defaultdict(list)
            for p in ps:
                for h in range(-(p//2), p//2+1):
                    if h == 0:
                        continue
                    v = saldos[p, (b[p]+h) % p]
                    c = sum(min(g[i], g[i+h]) for i in range(b[p], n, p)
                            if 0 <= i+h < n)
                    comprobar(0 <= c <= v, "oferta de conservación", p, h)
                    ofertas[p].append((c, 0, h))
                    if 20*p*den*v >= 19*s*n:
                        ofertas[p].append((v, 1, h))
            cambios, pagos = proyeccion(g, d, b, saldos, ofertas)
            pruebas["duplicados"] += cambios
            pruebas["pagos"] += pagos
            zy = {(p, z) for (p, z), v in saldos.items() if 2*p*den*v >= s*n}
            y = sum(F(1, p) for p, z in zy)
            # Dos representantes del mismo giro cíclico y pesos no constantes.
            bajos = [den*int(a[0] in fila)-sa for fila in vs]
            pesos = [1+(i % 3) for i in range(len(hlista))]
            gram = sum(sum(c*bajos[(i+h) % n] for h, c in zip(hlista, pesos))**2
                       for i in range(n))
            diag = sum(x*x for x in bajos)
            error = den**2*(2+4)+2*sa*den+4*den*sa*n
            comprobar(gram <= 2*diag*sum(c*c for c in pesos)+error*sum(pesos)**2,
                      "dos representantes", n)
            for turno in range(len(hlista)):
                grupos = defaultdict(list)
                for j, p in enumerate(ps):
                    h = hlista[(turno+j+semilla*(j % 2)) % len(hlista)]
                    grupos[h].append(p)
                precios = {h: F(sum(den//p for p in grupo), den)
                           for h, grupo in grupos.items()}
                maximo = max(precios.values())
                con_eco = sin_eco = 0
                producto = F(0)
                vistos = set()
                for h, grupo in grupos.items():
                    r = int(precios[h]*den)
                    vv = {p: (s if p in grupo else 0)-r for p in ps}
                    v_h = {p for p in ps if (p, (b[p]+h) % p) in zy}
                    producto += precios[h]*sum(F(1, p) for p in v_h)
                    for q in v_h:
                        par = (q, (b[q]+h) % q)
                        pruebas["representantes"] += int(par in vistos)
                        vistos.add(par)
                    retenido = diagonal = recorte = llegada = simple = alto = 0
                    energia = contraste = variacion = 0
                    for i, fila in enumerate(vs):
                        if not fila:
                            continue
                        k = sum(p in grupo for p in fila)
                        u = g[i+h] if 0 <= i+h < n else 0
                        llegada += k*u
                        if not g[i]:
                            simple += k*u
                            continue
                        retenido += (s*k-r*len(fila))**2
                        diagonal += sum(vv[p]**2 for p in fila)
                        corte = min(u, 2*g[i])
                        energia += corte*corte
                        contraste += (s*k-r*g[i])**2
                        variacion += corte*abs(s*k-r*g[i])
                        alto += k*max(0, u-2*g[i])
                        recorte += k*corte
                        if u and w*(u+1) <= F(1, 2):
                            for p in fila:
                                if p in grupo:
                                    if any(q != p and q in v_h for q in fila):
                                        con_eco += u
                                    elif len(fila) == 2:
                                        sin_eco += u
                    comprobar(retenido <= diagonal+sum(map(abs, vv.values()))**2,
                              "contraste restringido", n, h)
                    comprobar(variacion**2 <= energia*contraste, "variación", n, h)
                    bruto = borde = 0
                    for p in grupo:
                        z = (b[p]+h) % p
                        for i in range(z, n, p):
                            otros = d[i]-int(p in vs[i])
                            bruto += otros - int(z != b[p] and otros > 0)
                            if not 0 <= i-h < n:
                                borde += g[i]
                    comprobar(bruto-borde == llegada == recorte+alto+simple,
                              "tira, salto y procedencia", n, h)
                    pruebas["bordes"] += int(borde > 0)
                    pruebas["simples"] += int(simple == llegada > 0)
                    pruebas["grupos"] += 1
                cota = maximo*y + F(2*len(grupos), min(ps))*sum(precios.values())
                comprobar(producto <= cota, "reutilización de residuos", n)
                comprobar(2*w*con_eco <= (n+max(ps)**2)*producto, "umbral 11d", n)
                pruebas["eco"] += int(con_eco > 0)
                pruebas["sin_eco"] += int(sin_eco > 0)
            pruebas["perfiles"] += 1
    # Caso de estrés fuera de la banda para forzar una entrada doble efectiva.
    b = {5: 2, 7: 6, 11: 7, 13: 12, 17: 15, 19: 7, 23: 8, 29: 24, 31: 10}
    vs, g, saldos = grados(44, tuple(b), b)
    h, p = -14, 31
    a = saldos[p, (b[p]+h) % p]
    z = sum(min(g[i], g[i+h]) for i in range(b[p], 44, p) if i+h >= 0)
    comprobar(a == z == 1 and p*a >= F(19*44, 20)*sum(F(1, r) for r in b),
              "doble cobro", b)
    dobles, pagos = proyeccion(g, list(map(len, vs)), b, saldos,
                                {p: [(a, 1, h), (z, 0, h)]})
    pruebas["duplicados"] += dobles
    pruebas["pagos"] += pagos
    comprobar(min(pruebas[k] for k in ("pagos", "bordes", "simples", "representantes",
                                       "eco", "sin_eco")) > 0, "caso degenerado", pruebas)
    return tuple(pruebas[k] for k in ("perfiles", "grupos", "bordes", "simples",
                                      "duplicados", "pagos", "representantes", "eco", "sin_eco"))


def phi(x, y):
    return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]+x[4]*y[5]-x[5]*y[4])


def psi(x, y):
    return x[6]*y[0]-x[0]*y[6]


def sumar(q, a, b, escalar=1):
    return tuple((x+escalar*y) % q for x, y in zip(a, b))


def etiqueta(q, t, u, v, w, d):
    inv = pow(t, -1, q)
    lado = sumar(q, sumar(q, u, v, t), w, t*t)
    return sumar(q, lado, (0, inv, 0, 0, 0, 0, 1), -d*(w[1]+w[2]))


def fibras(mutar):
    # Se resuelven las dos ecuaciones vectoriales, después las dos escalares.
    # El ensayo adversario borra W1=0 donde hace falta una coordenada libre.
    familias = sitios = retirados = 0
    for q in (3, 5, 7):
        pares = list(combinations(range(1, q), 2))
        if q == 7:
            pares = pares[::5]
        for t, r in pares:
            for semilla in range(2):
                datos = {}
                for l in (t, r):
                    inv = pow(l, -1, q)
                    b = tuple((semilla+i*i*l+2*l*l) % q for i in range(7))
                    d = (1+b[0]+l*l) % q
                    datos[l] = b, d, (0, inv, 0, 0, 0, 0, 1)
                b, d, a = datos[t]
                c, e, f = datos[r]
                libres = Counter()
                terna = {j: set() for j in range(1, q) if j not in (t, r)}
                for s in range(q):
                    bt = sumar(q, b, a, d*s)
                    cr = sumar(q, c, f, e*s)
                    dif = tuple((y-x)*pow(r-t, -1, q) % q for x, y in zip(bt, cr))
                    fijo = sumar(q, bt, dif, -t)
                    w = [(-j*pow(t*r, -1, q)) % q for j in fijo]
                    w[2] = (s-w[1]) % q
                    for w[3], w[4], w[5] in product(range(q), repeat=3):
                        u = sumar(q, fijo, w, t*r)
                        v = sumar(q, dif, w, -t-r)
                        comprobar(u[0] == u[1] == u[6] == 0 and
                                  etiqueta(q, t, u, v, w, d) == b and
                                  etiqueta(q, r, u, v, w, e) == c, "fibra", q, t, r)
                        lado_t = phi(b, w)+pow(t, -1, q)*psi(b, w)
                        lado_r = phi(c, w)+pow(r, -1, q)*psi(c, w)
                        z = (lado_r-lado_t)*pow(r-t, -1, q) % q
                        y = (lado_t-t*z) % q
                        comprobar((phi(u, w)+psi(v, w)-y) % q == (phi(v, w)-z) % q == 0,
                                  "núcleo", q)
                        for j, visto in terna.items():
                            dj = (1+j*j+u[0]+j*v[0]+j*j*w[0]) % q
                            tercera = etiqueta(q, j, u, v, w, dj)
                            comprobar(tercera not in visto, "terna repetida", q, j)
                            visto.add(tercera)
                        libres[w[0] if mutar else w[3]] += 1
                comprobar(libres[0] == q**3 and len(libres) == q and
                          set(libres.values()) == {q**3}, "plazas por pareja", q, t, r,
                          libres[0], "esperadas", q**3)
                familias += 1
                sitios += sum(libres.values())
                retirados += libres[0]
    return familias, sitios, retirados


def centrales():
    # Componentes que determinan las salidas del núcleo. Se fija un margen
    # interior en las dos cifras bajas, y se comprueba la suma como entero.
    q = 257
    hs = {(t, j): (j, t*j) for t in (1, 2, 6, 7) for j in (1, 3, 5)}
    codigos = [m*(a+q*b) for a, b in hs.values() for m in (1, 2)]
    comprobar(len(set(codigos)) == 2*len(hs), "representantes distintos")
    companeros = (3, 4, 5, 8, 9)
    salidas = inmunes = regresos = 0
    for (t, j), (a, b) in hs.items():
        for w1 in range(1, q):
            # Salida x desde el punto y del núcleo con x = y - h.
            # Las dos coordenadas son Y-Phi(U,W)-Psi(V,W), Z-Phi(V,W).
            l0, l1 = b*w1 % q, -a*w1 % q
            propios = [r for r in range(1, q) if (l0+r*l1) % q == 0]
            comprobar(propios == [t], "partida inicialmente simple", t, j, w1)
            salidas += 1
            for (g, k), (u, v) in hs.items():
                y = 128+q*128
                x = y-(a+q*b)
                destino = x+u+q*v
                comprobar((destino % q, destino//q) == (128-a+u, 128-b+v),
                          "acarreo de entrada", t, g)
                en_c = (l0-v*w1) % q == (l1+u*w1) % q == 0
                comprobar(en_c == ((t, j) == (g, k)), "segundo giro", t, j, g, k)
                inmunes += int(not en_c)
        for r in companeros:
            posibles = [(u, v) for u, v in hs.values() if (b+v-r*(a+u)) % q == 0]
            comprobar(len(posibles) == len({u for u, v in posibles}),
                      "más de un segundo dígito", r)
            regresos += len(posibles)
    comprobar(inmunes > 0 and regresos > 0, "ensayo sin excepciones")
    return salidas, inmunes, regresos


def desplazamientos():
    # En (14) se prueban ambas preimágenes de la alternativa, empezando
    # por ésta en el núcleo, con c y r_{t,c} variables. El segundo primo
    # se contrasta mediante su ecuación completa en vez de contar etiquetas.
    total = simples = conservados = ajenos = 0
    for q in (5, 7, 11):
        e2 = (0, 1, 0, 0, 0, 0, 0)
        for t, c, w1 in product(range(1, q), range(q), range(q)):
            inv = pow(t, -1, q)
            radical = (0, inv, 0, 0, 0, 0, 1)
            lam = 1 + c % (q-1)
            mu = 1 + (t+c) % (q-1)
            d = -t*lam*pow(mu, -1, q) % q
            w = (w1, c, t, 1, 2, 3, 4)
            u = (0, 0, 3, c, t, w1, 0)
            v = ((inv*c-t*w1) % q, 1, c, 2, 3, w1, t)
            y = (phi(u, w)+psi(v, w)) % q
            z = phi(v, w) % q
            b = etiqueta(q, t, u, v, w, d)
            for j in (1, 2):
                anterior = sumar(q, b, radical, -t*lam*j)
                v1 = sumar(q, v, radical, -lam*j)
                v2 = sumar(q, v, e2, j*t*mu)
                w2 = sumar(q, w, e2, -j*mu)
                z2 = (z-j*mu*c*inv) % q
                for vp, wp, zp in ((v1, w, z), (v2, w2, z2)):
                    comprobar(etiqueta(q, t, u, vp, wp, d) == anterior and
                              (y+t*zp-phi(anterior, wp)-inv*psi(anterior, wp)) % q == 0,
                              "preimagen", q, t, c, j)
                l0 = (y-phi(u, w)-psi(v1, w)) % q
                l1 = (z-phi(v1, w)) % q
                comprobar((l0 == l1 == 0) == (w1 == 0), "simple o múltiple")
                comprobar((y-phi(u, w2)-psi(v2, w2)) % q == (z2-phi(v2, w2)) % q == 0,
                          "conservación", q, t, c)
                for r in range(1, q):
                    if r == t:
                        continue
                    a = etiqueta(q, r, u, v1, w, d)
                    vale = (y+r*z-phi(a, w)-pow(r, -1, q)*psi(a, w)) % q == 0
                    comprobar(vale == (w1 == 0), "segundo parámetro", q, t, r, w1)
                    ajenos += 1
                simples += int(w1 != 0)
                conservados += 1
                total += 2
    return total, simples, conservados, ajenos


def miniatura():
    # U4,V4,W4 libres además de las tres coordenadas 1,2,7 de V y W.
    q = 5
    n, Q = q**11, q**5
    def numero(x):
        return sum(k*q**i for i, k in enumerate(x))
    # En cada destino la primera fila usa la alternativa y otras tres la propia.
    # Solo estas últimas cuentan en D allí.
    asignacion = {1:(1, 1), 2:(1, 2), 3:(2, 1), 4:(-1, 1)}
    saltos = {t: a+q*b for t, (a, b) in asignacion.items()}
    listas = {}
    filas = [(1, 1)]+[(r, d) for r in (2, 3, 4) for d in range(q)]
    for t, d in filas:
        a, b = asignacion[t]
        inv = pow(t, -1, q)
        for j in range(3):
            paso = j-int(t == 1)
            etiqueta = ((t+t*t) % q, (t*(2+paso*a)+t*t) % q,
                        (t*(2+paso*b)+t*t) % q, d)
            a1, a2, a7, a4 = etiqueta
            sitios = set()
            for u, w1, w2, w7, w4 in product(range(q), repeat=5):
                v1 = (inv*a1-t*w1) % q
                v2 = (inv*a2-t*w2) % q
                v7 = (inv*a7-t*w7) % q
                v4 = (inv*(a4-u)-t*w4) % q
                z0 = (v1*w2-v2*w1) % q
                prefijo = numero((v2, v7, v1, v4, w1, w2, w7, w4, u))
                for z in range(q):
                    if z == z0 and not w4:
                        continue
                    y = (a1*w2-a2*w1+inv*(a7*w1-a1*w7)-t*z) % q
                    sitios.add(prefijo+q**9*(y+q*z))
            comprobar(len(sitios) == q**6-q**4, "borrado de una sección", t, j)
            listas[(t, d), j] = sitios
    especiales = {}
    for r in (2, 3, 4):
        for v in range(q):
            w = r-1
            u = (1-v-w) % q
            e = (1, 1), 0
            f = (r, (u+r*v+r*r*w) % q), 0
            y = numero((2, 2, 1, v, 1, 1, 1, w, u, 1, 4))
            x = y-saltos[1]
            comprobar([z for z in listas if x in listas[z]] == [e], "origen", r, v)
            especiales[e, f] = x
    comprobar(len(especiales) == len(set(especiales.values())) == 15, 'destinos')
    usados = {x for clase in listas.values() for x in clase if (n-1-x) % 50 == 0}
    frescos = (x for x in range(n-1, 0, -50) if x not in usados)
    for e, f in combinations(listas, 2):
        if e[0] == f[0]:
            continue
        comprobar(len(listas[e] & listas[f]) == (q-1 if e[0][0] != f[0][0] else 0), "cuota antes", e, f)
        if (e, f) in especiales:
            listas[f].add(especiales[e, f])
        else:
            for _ in range(1 if e[0][0] != f[0][0] else q):
                x = next(frescos)
                listas[e].add(x)
                listas[f].add(x)
    for clase in listas.values():
        clase.update(next(frescos) for _ in range(q**6-len(clase)))
        comprobar(len(clase) == q**6, "tamaño de activa")
    for e, f in combinations(listas, 2):
        inter = listas[e] & listas[f]
        comprobar(len(inter) == (0 if e[0] == f[0] else q), "cuota después", e, f)
        for otra in listas:
            if otra not in (e, f):
                comprobar(len(inter & listas[otra]) <= 1, "terna", e, f, otra)
    d = Counter(x for (t, j), sitios in listas.items() if j == 0 for x in sitios)
    for (e, f), x in especiales.items():
        comprobar(d[x] == 2 and d[x+saltos[1]] == 3, "trayecto")
    h = saltos[1]
    unidad = F(Q*Q, len(filas)*n)
    g = {x: v-1 for x, v in d.items() if v > 1}
    perfiles = [unidad*sum(g.get(x+h, 0) for x in listas[t, 0] if x+h < n) for t in filas]
    prueba = unidad*sum(g[x+h] for x in especiales.values())
    comprobar(sum(g.values()) == 500 and prueba == F(3, 8), "peso de las llegadas", prueba)
    comprobar(perfiles[0] == F(1, 2) and max(perfiles[1:]) == F(3, 80),
              "eco del compañero", perfiles)
    return len(listas), len(especiales), str(prueba), str(perfiles[0]), str(max(perfiles[1:]))


def principal():
    comprobar(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    celdas = fibras(bool(sys.argv[1:]))
    print("CONTROL_OK", "primos", primos_reales(), "umbral", constante(),
          "fibras", celdas, "preimágenes", desplazamientos(), "compañeros", centrales(),
          "miniatura", miniatura())


if __name__ == "__main__":
    principal()
