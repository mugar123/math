#!/usr/bin/env python3
"""Lectura B-349. Controles independientes en el intervalo, con aritmética exacta."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as R
from itertools import combinations, product
from math import isqrt, lcm, prod


class Fallo(Exception):
    """Caso de prueba que contradice una desigualdad o una identidad."""


def exigir(condicion, detalle):
    if not condicion:
        raise Fallo(detalle)


def banda(n):
    """Extremos 37/100 y 1/2 sin aproximaciones."""
    p = tuple(q for q in range(2, isqrt(n)+1)
              if q**100 > n**37 and all(q % j for j in range(2, isqrt(q)+1)))
    s = sum(R(1, q) for q in p)
    exigir(len(p) > 2 and s < R(1, 2), "banda insuficiente")
    return p, s


def k(d):
    if d < 2:
        return R(0)
    if d <= 3:
        return R(1, 2*d)
    return R((d-1)**2-2, 2*(d-1)**3)


def tarifa(y):
    d = 2+int(y)
    return k(d) - max(0, 2*(y-d)+3)*(k(d)-k(d+1))


def h(b):
    if b == 3:
        return R(67, 100)
    return R(max(0, b-1), max(1, b))


def cargo(d, b, c):
    return (d-1)*k(d)*(d*(d-2-b)+2*c)


def testigo(negativo):
    p, _ = banda(169)
    x = 77
    verdaderas = {q for q in p if x % q == 0}
    otras = {q for q, j in zip(p, (1, 1, 12)) if x % q == j}
    d, b, c = len(verdaderas), len(otras), len(verdaderas & otras)
    j, meta = cargo(d, b, c), -R(d*b-c, 8)
    if negativo:
        exigir(j >= meta, f"paso local de (18) en x={x}, {(d,b,c)}, J={j} < {meta}")
    exigir(j < meta and j >= -R(d*b-c, 4), "contraste local de (18)")
    return x, str(j), str(meta)


def certificados():
    visitas, fallos, igualdades = 0, 0, 0
    for d in range(41):
        f = d*(d-1)*k(d)
        exigir(0 <= f-(d-1)*(d-2)*k(d-1) <= 1, "incremento de F")
        for a in range(min(1, d)+1):
            exigir((d-1)*k(d)*(d-2*a) <= (d-a)*(d-a-1)*k(d-a), "ancla propia")
        for b in range(61):
            for c in sorted({0, min(d, b)}):
                j = cargo(d, b, c)
                precio = (b-c)*h(b)-(d-c)*h(b+1)
                dif = R(d*b-c-d*(d-1), 2)
                margen = j+precio+dif-max(0, b-1)+R(39, 25)*max(0, d-1)
                exigir(margen >= 0, f"(10) en {(d,b,c)}")
                exigir(j+R(d*b-c, 4)+R(b*(b-1), 12) >= 0, "cota corregida")
                visitas += 1
                igualdades += margen == 0
                fallos += j < -R(d*b-c, 8)
    for i in range(241):
        y = R(i, 6)
        a = tarifa(y)
        exigir(2*(y+2)*a >= 1 and min(y, R(1, 2)) <= 4*y*a <= 2, "(2) y (19b)")
        for d in range(2, 42):
            exigir(min(R(1, 2), (d-2-y)*a) >= (d-2-y)*k(d), "(7)")
    return visitas, igualdades, fallos


def consulta():
    # W_{q,0} para todos los perfiles fuera de q, acumulada en unidades enteras.
    n = 529
    p, s = banda(n)
    q = p[-1]
    resto = p[:-1]
    unidad = lcm(*(k(i).denominator for i in range(len(p))))
    tabla = [int(i*(i-1)*k(i)*unidad) for i in range(len(p))]
    grupos = Counter()
    for x in range(q, n+1, q):
        grupos[tuple(x % r for r in resto)] += 1
    valores = dict.fromkeys(product(*(range(r) for r in resto)), 0)
    # Solo aportan los sitios con dos o más aciertos ajenos.
    for clases, cantidad in grupos.items():
        for i in range(2, len(p)):
            for aciertos in combinations(range(len(resto)), i):
                opciones = [[a] if t in aciertos else [b for b in range(r) if b != a]
                            for t, (a, r) in enumerate(zip(clases, resto))]
                for clave in product(*opciones):
                    valores[clave] += cantidad*tabla[i]
    escala = R(q, n*unidad)
    media = sum(valores.values())*escala/len(valores)
    exigir(media <= (1+R(q, n))*s*s/4, "media de la consulta")
    recorridos = []
    for i, r in enumerate(resto):
        limites = {}
        for perfil, valor in valores.items():
            clave = perfil[:i]+perfil[i+1:]
            a, b = limites.get(clave, (valor, valor))
            limites[clave] = min(a, valor), max(b, valor)
        tramo = max(b-a for a, b in limites.values())*escala
        exigir(0 < tramo <= R(4, r), f"recorrido al variar {r}")
        recorridos.append(tramo)
    return len(valores), str(media), str(max(recorridos))


def ley(pesos):
    """Coeficientes de la generatriz del número de aciertos, sin normalizar."""
    pol = [1]
    for num, den in pesos:
        pol = [(den-num)*a+num*b for a, b in zip(pol+[0], [0]+pol)]
    return pol


def proyeccion():
    n = 961
    p, _ = banda(n)
    npr = len(p)
    izq, der = (19, 29, 31, 19), (19, 29, 29, 31)
    densidad = Counter()
    for a, b in product(izq, der):
        if a != b:
            for x in range(1, n+1, a*b):
                densidad[x] += a*b
    total = sum(densidad.values())
    proy = []
    for q in p:
        cuenta = Counter()
        for x, masa in densidad.items():
            cuenta[x % q] += masa
        proy.append(cuenta)
    visitas = sum(max(Counter(x % q for x in densidad).values()) for q in p)
    exigir(visitas <= npr+len(densidad)*(len(densidad)-1), "(13)")
    # Vértices del soporte. Calcular la pérdida por unión de clases.
    sitios = {(q, r): sum(1 << x for x in range(r or q, n+1, q))
              for q, fila in zip(p, proy) for r in fila}
    tabla = {}
    for perfil in product(*(sorted(fila) for fila in proy)):
        peso = prod(fila[j] for j, fila in zip(perfil, proy))
        union, incidencias = 0, 0
        for q, r in zip(p, perfil):
            union |= sitios[q, r]
            incidencias += sitios[q, r].bit_count()
        tabla[perfil] = (peso, incidencias-union.bit_count())
    exigir(sum(w for w, _ in tabla.values()) == total**npr, "normalización")
    media = R(sum(w*c for w, c in tabla.values()), total**npr)

    def extremo(signo):
        inicio = ()
        for fila in proy:
            def coste(r):
                prefijo = inicio+(r,)
                datos = [v for a, v in tabla.items() if a[:len(prefijo)] == prefijo]
                return signo*R(sum(w*c for w, c in datos), sum(w for w, _ in datos)), r
            inicio += (min(fila, key=coste),)
        return inicio

    bajo, alto = extremo(1), extremo(-1)
    camino = [tabla[alto[:i]+bajo[i:]][1] for i in range(npr+1)]
    exigir(camino[0] <= media <= camino[-1], "dos recorridos")
    for q, a, b in zip(p, camino, camino[1:]):
        exigir(abs(a-b) <= (n+q-1)//q, "paso de redondeo")
    salida = next((a for a, b in zip(camino, camino[1:]) if a <= media < b), camino[-1])
    exigir(0 <= media-salida <= (n+min(p)-1)//min(p), "(5)")

    # Precio de (4) en dirección al perfil cero por dos vías. La esperanza
    # de H es un polinomio de grado <= npr en la longitud del paso.
    escala = lcm(*(h(i).denominator for i in range(npr+1)))
    hp = [int(escala*h(i)) for i in range(npr+1)]
    H = [sum(hp[:i+1]) for i in range(npr+1)]
    valores = [0]*(npr+1)
    coste, exceso = 0, 0
    for x in range(1, n+1):
        m = [fila[x % q] for fila, q in zip(proy, p)]
        v = [total*int(x % q == 0) for q in p]
        for j in range(npr+1):
            pol = ley([((npr-j)*a+j*b, npr*total) for a, b in zip(m, v)])
            valores[j] += sum(a*b for a, b in zip(pol, H))
            if j == 0:
                exceso += sum(max(0, i-1)*w for i, w in enumerate(pol))
        for i in range(npr):
            pol = ley([(u, total) for r, u in enumerate(m) if i != r])
            coste += (m[i]-v[i])*sum(a*b for a, b in zip(pol, hp[1:]))
    exigir(exceso == media*(npr*total)**npr, "exceso por sitio y por vértice")
    derivada = R(0)
    for i in range(1, npr+1):
        valores = [b-a for a, b in zip(valores, valores[1:])]
        derivada += R((-1)**i*npr*valores[0], i)
    exigir(derivada == coste*npr**npr and coste != 0, "derivada por diferencias")
    return len(tabla), tuple(camino), salida, int(10**6*media/n)


def presupuestos():
    # Una lista constante y la otra con repeticiones, diagonales y dos
    # productos por encima de su cuota. Se usan las longitudes literales.
    n = 499**2
    p, s = banda(n)
    num, ultimo = len(p), p[-1]
    M = (1+isqrt((ultimo**3-1)//n))*(n-1).bit_length()**3
    cantidades = {ultimo: M//100, 101: M//200, 487: M//2}
    cantidades[491] = M-sum(cantidades.values())
    pares = {(q, ultimo): R(r, M) for q, r in cantidades.items() if q != ultimo}
    delta = R(cantidades[ultimo], M)
    largos = {e: n//prod(e) for e in pares}
    B = sum(min(a, (4+s)*n/(prod(e)*(num-2))) for e, a in pares.items())
    familia = {e for e, a in pares.items() if a > s*largos[e]/(num-2)}

    def saldo(sub):
        return delta+sum(pares[e]-s*largos[e]/(num-2) for e in sub)

    maximo = max(saldo(f) for i in range(len(pares)+1) for f in combinations(pares, i))
    exigir(saldo(familia) == maximo and 0 < len(familia) < len(pares), "mínimos (19a)")
    exigir(B <= R(1, 4), "presupuesto no discriminante")
    sitios = [(a, b, x) for a, b in combinations(p, 2) for x in range(a*b, n+1, a*b)]
    exigir(len(sitios) == len({x for _, _, x in sitios}), "dos productos en un sitio")
    proyecciones = {}
    for e in pares:
        for x in range(prod(e), n+1, prod(e)):
            proyecciones[x] = int(pares[e]*M)*prod(e)
    S = {x: 1 for a, b, x in sitios if (a, b) in familia}
    k0 = len(S)
    lam = min(s, R(1, 2)-s)
    tau = lam*k0/(num-2)
    exigir(0 < tau <= 1, "peso de la mezcla")

    # Valores exactos sobre los dobles. V se evalúa sin desechar las coincidencias.
    def evaluar(masa, peso):
        total = sum(masa.values())
        proy = {}
        for q in p:
            fila = Counter()
            for x, w in masa.items():
                fila[x % q] += w
            proy[q] = fila
        suma = 0
        # Cada q aparece como ancla en tantos dobles como múltiplos de qr.
        anclas = Counter()
        pago = R(0)
        for a, b, x in sitios:
            anclas[a] += 1
            anclas[b] += 1
            visitas = sum(fila[x % q] for q, fila in proy.items() if q != a and q != b)
            suma += visitas
            if (a, b) in pares:
                y = (1-peso)*(s-R(1, a)-R(1, b))+peso*R(visitas, total)
                pago += pares[a, b]*a*b*(R(1, 2)-y*tarifa(y))
        media = sum(R(len(sitios)-anclas[q], q) for q in p)
        V = (len(sitios)-((1-peso)*media+peso*R(suma, total))/2)/n
        return V, s*s*pago/n

    v, h0 = evaluar(proyecciones, R(1))
    s2 = s*s-sum(R(1, q*q) for q in p)
    exigir(v >= (s2-3*R(num*num, n))/4, "precio del perfil cero")
    exigir(h0 <= s*s*B/2 and v-h0 > s*s/32, "(17) con el estado inicial")
    v2, h2 = evaluar(S, tau)
    err = v2-s*s*(R(1, 2)-s/4)
    cortes = sum((1-tau)*peso*(R(1, a)+R(1, b))/4 for (a, b), peso in pares.items())
    exigir(v2-h2 >= s*s*(lam*maximo/4-cortes)+err, "mezcla de (19b)")
    return num, len(sitios), k0, tuple(int(x*10**6) for x in (B, maximo, v-h0, v2-h2))


def grupos():
    # Acoplamiento no simétrico. Las dos coordenadas tienen la misma marginal.
    n = 169
    p, s = banda(n)
    mu = {q: 1/(q*s) for q in p}
    base = 2*lcm(*(v.denominator for v in mu.values()))
    resto = {(q,): int(mu[q]*base) for q in p}
    giro = min(resto.values())//2
    bloque = {(q, q): resto[q,]-giro for q in p}
    bloque.update({(a, b): giro for a, b in zip(p, p[1:]+p[:1])})
    for i, q in product(range(2), p):
        exigir(sum(w for par, w in bloque.items() if par[i] == q) == resto[q,], "marginal")
    leyes = (bloque, {t[::-1]: w for t, w in bloque.items()}, resto)
    lados = {t: prod(j[g] for j, g in zip(leyes, t)) for t in product(*leyes)}
    cuentas = {t: Counter(sum(t, ())) for t in lados}
    # Tres etiquetas. Cada pareja efectiva deja una única etiqueta consultable.
    datos = []
    for a, b in combinations(p, 2):
        q, = set(p)-{a, b}
        lineal = R(0)
        pagos = [R(0)]*4
        consulta = [R(0)]*q
        for x in range(1, n+1, a*b):
            d = sum(x % r == 1 for r in p)
            w = s*s*a*b/n
            lineal += w*(R(1, 2)+(d-2)*k(d))
            consulta[x % q] += w*k(d)
            for i, y in enumerate((R(1, q), R(x % q == 0), R(x % q == 1), R(1, 3))):
                pagos[i] += w*(R(1, 2)+min(R(1, 2), (d-2-y)*tarifa(y)))
        # La cuarta prueba usa masa 1/3 en cada resto de la progresión.
        exigir(len(range(1, n+1, a*b)) <= 3 and min(consulta) == 0, "soporte")
        descuentos = [sum(consulta)/q, consulta[0], consulta[1], sum(consulta)/3]
        datos.append((a, b, lineal, max(consulta), pagos, descuentos))
    referencia = [sum(2*mu[a]*mu[b]*(f-v[i]) for a, b, f, _, _, v in datos)
                  for i in range(4)]
    escala = lcm(*(x.denominator for x in referencia),
                 *(x.denominator for _, _, f, g, pagos, _ in datos for x in (f, g, *pagos)),
                 (s*s/(2*n)).denominator)
    precios = [int(x*escala)*25 for x in referencia]
    coste = int(s*s*escala/(2*n))
    lineas = [(a, b, int(f*escala), int(g*escala), [int(x*escala) for x in pagos])
              for a, b, f, g, pagos, _ in datos]
    medidas, sumas = {}, [0]*len(datos)
    for iz, de in product(lados, repeat=2):
        l, r = cuentas[iz], cuentas[de]
        saldo = R(0)
        dif = precios.copy()
        for i, (a, b, f, g, pagos) in enumerate(lineas):
            cuenta = l[a]*r[b]+l[b]*r[a]
            sumas[i] += lados[iz]*lados[de]*cuenta
            desvio = cuenta-50*mu[a]*mu[b]
            saldo += -desvio*f+max(desvio, 0)*g
            dif = [x-cuenta*y for x, y in zip(dif, pagos)]
        exigir(max(dif) <= saldo, "control simultáneo por consultas")
        medidas[iz+de] = max(0, *dif)+coste*sum(sum(iz, ()))*sum(sum(de, ()))
    for i, (a, b, *_) in enumerate(lineas):
        exigir(sumas[i] == base**6*50*mu[a]*mu[b], "media de parejas con restos")
    recorrido = 0
    for i in range(6):
        ramas = {}
        for muestra, valor in medidas.items():
            ramas.setdefault(muestra[:i]+muestra[i+1:], []).append(valor)
        recorrido = max(recorrido, max(max(v)-min(v) for v in ramas.values()))
    exigir(0 < recorrido <= 25*escala*s*s, "recorrido al cambiar un grupo")
    return len(medidas), str(R(recorrido, 25*escala))


def marcas():
    n = 529
    p, s = banda(n)
    u = p[-1]
    c, t = s-R(1, u), R(1, u)
    exigir(4*s/5 <= c <= 9*s/10, "masa marcada")
    v, h0, factual, doble = R(0), R(0), 0, 0
    a, b = p[-3:-1]
    y = s-R(1, a)-R(1, b)
    for x in range(1, n+1):
        grupo = [q for q in p[:-1] if x % q == 0]
        j = len(grupo)
        doble += j*(j-1)
        for resto in range(u):
            aciertos = grupo+([u] if x % u == resto else [])
            d = len(aciertos)
            factual += d*(d-1)
            comun = sum(R(1, q) for q in aciertos)
            v += R(d*(d-1), 2)+cargo(d, s, comun)
            if x % (a*b) == 0:
                h0 += s*s*a*b*(R(1, 2)+min(R(1, 2), (d-2-y)*tarifa(y)))
    v /= n*u
    h0 /= n*u
    piso = (R(1, 2)-s/4)*factual/(n*u)+t*doble/(2*n)
    techo = s*s*a*b*(n//(a*b))*(R(1, 2)+(t-y)/4)/n
    exigir(v >= piso and techo >= h0 and v > h0, "marcas en (21) y (22)")
    return u, int((v-h0)*10**6)


def trayectoria(precio):
    # Prefijo determinista de la regla original. Las dos listas de cada ronda
    # son constantes, de modo que no hay factor m al agrupar las parejas.
    n, L = 841, 10
    p, s = banda(n)
    num = len(p)
    desp = 7 if precio else 0
    e = p[-2:]
    sitios = [(a, b, x) for a, b in combinations(p, 2)
              for x in range(a*b-desp, n+1, a*b)]
    exigir(len(sitios) == len({x for _, _, x in sitios}), "grado superior a dos")
    C = R(2*len(sitios), n)
    kap = R(1, 2) if precio else R(1)
    techo = kap*C-C/(2+2*(s+R(num, n))/C)**2
    mult = lcm(*(h(i).denominator for i in range(1, num+1)))
    incrementos = [int(h(i)*mult) for i in range(1, num+1)]
    pesos = {q: [1]*q for q in p}
    activos, diferencia, niveles = 0, 0, set()
    for _ in range(48):
        total = {q: sum(fila) for q, fila in pesos.items()}
        cargos = {q: [0]*q for q in p}
        if precio:
            for q in p:
                divisor = prod(total[r] for r in p if r != q)
                otros = [r for r in p if r != q]
                por_ley = {}
                for x in range(1, n+1):
                    nums = tuple(pesos[r][x % r] for r in otros)
                    if nums not in por_ley:
                        pol = ley((w, total[r]) for r, w in zip(otros, nums))
                        por_ley[nums] = sum(a*b for a, b in zip(pol, incrementos))
                    cargos[q][x % q] += por_ley[nums]
                cargos[q] = [L*q*w//(n*mult*divisor) for w in cargos[q]]
                exigir(all(0 <= j <= 3*L for j in cargos[q]), "precio recortado")
                activos += sum(j > 0 for j in cargos[q])
        pagos = {q: [R(0)]*q for q in p}
        real, fresco = R(0), R(0)
        for a, b, x in sitios:
            ajenos = [q for q in p if q != a and q != b]
            y = sum(R(pesos[q][x % q], total[q]) for q in ajenos)
            pendiente = k(2+int(y)) if precio else R(1, 2+int(y))
            exigir(y*pendiente <= kap-1/(2+y)**2, "pendiente antigua")
            fresco += 2*y*pendiente/n
            if (a, b) == e:
                niveles.add(int(y))
                factor = s*s*a*b*pendiente/n
                real += factor*y
                for q in ajenos:
                    pagos[q][x % q] += q*factor
        exigir(fresco <= techo, "predicción con el estado alcanzado en (26)")
        variacion = R(0)
        for q in p:
            factores = [1+a/L-R(c, L*L) for a, c in zip(pagos[q], cargos[q])]
            den = lcm(*(f.denominator for f in factores))
            actual = [w*int(f*den) for w, f in zip(pesos[q], factores)]
            cobro = R(sum(w*c for w, c in zip(pesos[q], cargos[q])), L*total[q])
            variacion += (L*(R(sum(actual), total[q]*den)-1)+cobro)/q
            exigir(min(actual) > 0, "peso no positivo")
            pesos[q] = actual
        exigir(real == variacion, "aumento agregado, con los precios restituidos")
        diferencia += (real-fresco)*10**6//1
    exigir(diferencia > 0 and bool(activos) == precio, "contraste A y B")
    return activos, sorted(niveles), diferencia


def modelo():
    """Tabla abstracta del anexo. Las marcas no representan progresiones."""
    n = 10**7
    p = tuple(q for q in banda(n)[0] if q**100 <= n**43)
    N = len(p)
    s = sum(R(1, q) for q in p)
    s2 = s*s-sum(R(1, q*q) for q in p)
    U = R(N*N, n)
    # Las marcas 0,...,N-1 pertenecen a D. Las restantes pertenecen a B.
    objetivo = {(i, j): n//(p[i % N]*p[j % N]) for i, j in combinations(range(2*N), 2)
                if i % N != j % N}
    libres = objetivo.copy()
    triples = set()
    for i, j in combinations(range(N), 2):
        for r in range(N):
            if not libres[i, j]:
                break
            k0 = N+(i+j+r) % N
            if libres.get((i, k0), 0) and libres.get((j, k0), 0):
                triples.add((i, j, k0))
                libres[i, j] -= 1
                libres[i, k0] -= 1
                libres[j, k0] -= 1
    # Recontar las parejas de las ternas únicas y completar a los pisos.
    pares = Counter(par for terna in triples for par in combinations(terna, 2))
    pares.update(libres)
    exigir(pares == objetivo and min(libres.values()) >= 0, "parejas del modelo")
    marcas = Counter(i for terna in triples for i in terna)
    for (i, j), cantidad in libres.items():
        marcas[i] += cantidad
        marcas[j] += cantidad
    individuales = [n//p[i % N]-marcas[i] for i in range(2*N)]
    vacios = n-len(triples)-sum(libres.values())-sum(individuales)
    exigir(min(individuales) >= 0 and vacios >= 0, "sitios del modelo")
    dobles = sum(cantidad for (_, j), cantidad in pares.items() if j < N)
    valor = (dobles+len(triples)*cargo(2, 1, 0))/n
    meta = (3*s2-5*U)/8
    exigir((s2-5*U)/6 <= valor < meta, "separación abstracta de (18)")
    return N, dobles, len(triples), vacios, int(10**9*valor), int(10**9*meta)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    ejemplo = testigo(args.self_test)
    if args.self_test:
        return 2
    print("CONTROL_OK", ejemplo, certificados(), consulta(), proyeccion(),
          presupuestos(), grupos(), marcas(), trayectoria(False), trayectoria(True), modelo())
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Fallo as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
