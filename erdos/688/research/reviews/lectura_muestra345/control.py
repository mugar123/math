#!/usr/bin/env python3
"""B-345. Saturación en una palabra de longitud real y listas hasta el corte recortado."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, factorial, isqrt, lcm, prod


class Fallo(Exception):
    """Una igualdad o desigualdad no se ha verificado."""


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def primo(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def muestras(mutar):
    # u = 3/8, v = 199/400. Primera ronda de j = 2, sin recortar Q aquí.
    n, m, k, q = 10_000, 10, 4, 97
    pset = tuple(p for p in range(2, isqrt(n) + 1) if primo(p)
                 and p**8 > n**3 and p**400 <= n**199)
    exigir((m - 1)**800 < n**197 <= m**800, "techo de la muestra")
    den = prod(pset)
    pesos = {p: den // p for p in pset}
    t = sum(pesos.values())
    s = F(t, den)
    exigir(s < 1 and len(pset) == 14 and pset[-1] == q, "banda inicial")
    centros = {p: 1 if p >= pset[-6] else 98 for p in pset}
    filas = {p: set(range(centros[p] % p or p, n + 1, p)) for p in pset}
    grado = Counter(x for p in pset for x in filas[p])
    grandes = {x: d for x, d in grado.items() if d >= k + 2}
    exigir(grandes == {1: 6, 98: 9}, "centros en la misma clase de q")
    j = lcm(*(d - 2 for d in grandes.values()))
    bruto, pago = {}, {}
    for p, r in product(pset, repeat=2):
        sitios = filas[p] & filas[r] & filas[q] if len({q, p, r}) == 3 else set()
        exigir(len(sitios) <= 1, "unicidad de la terna")
        bruto[p, r] = p * r * len(sitios)
        pago[p, r] = p * r * sum(j // (grado[x] - 2) for x in sitios & grandes.keys())
        exigir(k * pago[p, r] <= j * bruto[p, r], "comparación al truncar")
    # pago representa B después de quitar fac. Pesos enteros de masa total t.
    fac = q * s**2 / (n * j)
    medias = {p: sum(pesos[r] * pago[p, r] for r in pset) for p in pset}
    for p, valor in medias.items():
        sitios = filas[q] & filas[p] & grandes.keys() if p != q else set()
        exigir(fac * valor / t == s * p * q * len(sitios) / n <= 2,
               "media condicionada con dos grados distintos")
    alpha = fac * sum(pesos[p] * medias[p] for p in pset) / t**2
    exigir(alpha == F(q * sum(d - 1 for d in grandes.values()), n), "factorial por fila")
    base2 = fac**2 * sum(pesos[p] * pesos[r] * pago[p, r]**2
                         for p, r in product(pset, repeat=2)) / t**2
    comun = fac**2 * sum(pesos[p] * medias[p]**2 for p in pset) / t**3
    # Fijar la primera celda y sumar las otras m² según las coincidencias de índices.
    total = sum(pesos[p] * pesos[r] * pesos[a] * pesos[b] * pago[p, r] *
                (pago[p, r] + (m - 1) * (pago[p, b] + pago[a, r])
                 + (m - 1)**2 * pago[a, b]) for p, r, a, b in product(pset, repeat=4))
    segundo = fac**2 * total / (m**2 * t**4)
    exigir(segundo == (base2 + 2*(m - 1)*comun + (m - 1)**2*alpha**2) / m**2,
           "identidad del segundo momento")
    exigir(alpha**2 < comun <= 2 * alpha and base2 <= m**2 * alpha / k,
           "dependencia entre celdas y tope puntual")
    exigir(segundo <= alpha**2 + 4*alpha/m + alpha/k <= 7*alpha, "cota (4)")

    # Solo se podan multiconjuntos incapaces de alcanzar el tope aun
    # permitiendo el mejor compañero por cada entrada. Los dos lados son simétricos.
    escala = s**2 * q / (n * k * m**2)
    maximo = {p: max(bruto[p, r] for r in pset) for p in pset}
    candidatos = [p for p in pset if escala*m*(maximo[p] + (m-1)*max(maximo.values())) > 1]
    lados = []
    for lado in combinations_with_replacement(candidatos, m):
        if escala*m*sum(maximo[p] for p in lado) > 1:
            veces = factorial(m) // prod(factorial(h) for h in Counter(lado).values())
            lados.append((lado, veces, veces * prod(pesos[p] for p in lado)))
    saturadas, prob, exceso, suma = 0, F(0), F(0), F(0)
    for (izq, ci, wi), (der, cd, wd) in product(lados, repeat=2):
        valor = escala * sum(bruto[ij] for ij in product(izq, der))
        if valor > 1:
            pr = F(wi * wd, t**(2*m))
            saturadas += ci * cd
            prob += pr
            exceso += pr * (valor - 1)
            suma += pr * valor
    medio = escala * m**2 * sum(pesos[p] * pesos[r] * bruto[p, r]
                                for p, r in product(pset, repeat=2)) / t**2
    por_fila = F(q * sum((grado[x]-1)*(grado[x]-2) for x in filas[q]), n*k)
    exigir(medio == por_fila == F(3783, 20000), "también se pagan las ternas de grado tres")
    real = medio - suma + prob
    exigir(saturadas == 22 and 0 < prob < 1 and alpha / 8 <= real < medio < 1,
           "el tope debe actuar en la muestra, aunque la media quede por debajo")
    exigir(fac * max(pago.values()) > 1, "la cota puntual necesita el mínimo")
    esperado = 2 * (1/(s*89))**m * (
        (1/(s*83))**m + m*(1/(s*83))**(m-1)/(s*79))
    exigir(prob == esperado, "ley de las palabras que saturan el pago")
    supuesto = min(1, medio) if mutar else medio - exceso
    exigir(real == supuesto,
           f"truncar después de promediar ignora {saturadas} palabras saturadas de {len(pset)**(2*m)}")
    historial = trayectoria(n, filas, grado, s)
    return saturadas, str(alpha), len(pset)**(2*m), historial


def trayectoria(n, filas, grado, s):
    # Palabra coherente fija. Cada pareja de bloques consta de 10 copias de
    # la misma pareja de primos. Sus dos sitios actualizan con el mismo peso.
    p, r = 83, 89
    sitios = filas[p] & filas[r]
    etiquetas = set(filas) - {p, r}
    marcados = {q: {x % q for x in sitios} for q in etiquetas}
    exigir(sitios == {1, 7388} and all(len(a) == 2 for a in marcados.values()),
           "residuos de los dos cruces")
    peso = dict.fromkeys(etiquetas, F(1))
    base, aumento = F(0), dict.fromkeys(etiquetas, F(0))
    rondas = 2*(n-1).bit_length()
    activas = 0
    for _ in range(rondas):
        total = {q: q - 2 + 2*peso[q] for q in etiquetas}
        y = F(1, p) + F(1, r) + sum(peso[q]/total[q] for q in etiquetas)
        activas += int(y < 2)
        base += F(1, p) + F(1, r)
        for q in etiquetas:
            base += 1/total[q]
            aumento[q] += (peso[q] - 1)/total[q]
            g = min(F(1), s*s*p*r*q/(4*n)) if y < 2 else F(0)
            factor = 1 + 2*peso[q]*g/total[q]
            peso[q] *= 1 + g
            exigir(q-2 + 2*peso[q] == total[q]*factor, "normalización de la actualización")
    exigir(activas == 6 < rondas, "el umbral ha de apagar los dos pagos")
    den = lcm(base.denominator, *(v.denominator for v in aumento.values()))
    resto = (rondas - base)*den
    extras = {q: int(v*den) for q, v in aumento.items()}
    h = {x for x in range(1, n+1)
         if sum(extras[q] for q in etiquetas if x % q in marcados[q]) >= resto}
    exigir(sitios <= h and len(h) < n, "cálculo de H a partir de las medias anteriores")
    # El resultado de validar con las etiquetas de esta palabra es cero.
    fuera = sum(d*(d-1) for x, d in grado.items() if x not in h)
    fresco = sum(len((filas[a] & filas[b]) - h)
                 for a, b in product(filas, repeat=2) if a != b)
    exigir(fresco == fuera == 544 and len(h) == 2 and not sitios-h,
           "validación sobre las etiquetas reutilizadas")
    # Todas las candidatas, incluidas las falsas. Tras cancelar la ley 1/p
    # se comparan las sumas por pares y por grado menos la etiqueta propia.
    activos = set(range(1, n+1)) - h
    distintas = 0
    for q in filas:
        por_pares, por_grado = Counter(), Counter()
        for a, b in product(filas, repeat=2):
            if len({a, b, q}) == 3:
                por_pares.update(x % q for x in filas[a] & filas[b] & activos)
        for x in activos:
            d = grado[x] - (x in filas[q])
            por_grado[x % q] += d*(d-1)
            distintas += int(grado[x] >= 2 and x not in filas[q])
        exigir(por_pares == por_grado, "retirada de la propia etiqueta en (6)")
    exigir(distintas > 0, "faltan consultas en clases falsas")
    return activas, len(h), fuera


def contar(n, clases):
    """Tamaño de la intersección en [1,n], incluido el residuo cero."""
    x, paso = 0, 1
    for p, b in clases:
        x += paso * (((b - x) * pow(paso, -1, p)) % p)
        paso *= p
    return (n - x) // paso + int(x != 0)


def histograma(n, listas):
    # Trabajar con los complementos cortos y recuperar los momentos binomiales.
    primos = tuple(listas)
    d = len(primos)
    densas = {i for i, p in enumerate(primos) if 2*len(listas[p]) > p}
    cortas = [set(range(p)) - listas[p] if i in densas else listas[p]
              for i, p in enumerate(primos)]
    tabla = []
    for mascara in range(1 << d):
        indices = [i for i in range(d) if mascara & (1 << i)]
        tabla.append(sum(contar(n, zip((primos[i] for i in indices), vector))
                         for vector in product(*(cortas[i] for i in indices))))
    for i in densas:
        for mascara in range(1 << d):
            if mascara & (1 << i):
                tabla[mascara] = tabla[mascara ^ (1 << i)] - tabla[mascara]
    h = [0] * (d + 1)
    for i in range(d, -1, -1):
        momento = sum(a for m, a in enumerate(tabla) if m.bit_count() == i)
        h[i] = momento - sum(comb(k, i)*h[k] for k in range(i+1, d+1))
    exigir(sum(h) == n and min(h) >= 0, "inversión de momentos del grado")
    media = F(sum(i*a for i, a in enumerate(h)), n)
    dos = F(sum(i*(i-1)*a for i, a in enumerate(h)), n)
    return media, dos, media - 1 + F(h[0], n)


def contraste_previo(n, qs, z, familias):
    # Desigualdad del contraste con B-190. Mezcla de dos vértices en un
    # prefijo. No se presupone que los haya elegido el ascenso del potencial.
    p, r = qs[:2]
    sigma = sum(F(1, a) for a in qs)
    razon = sigma / (F(1, p) + F(1, r))
    esc = razon/3
    mezcla = Counter()
    for giro, veces in [(0, 1), (1, 2)]:
        primero = (z[p] + giro + p*((z[r]-z[p])*pow(p, -1, r) % r)) % (p*r)
        for x in range(primero or p*r, n+1, p*r):
            mezcla[x] += veces
    columnas = {a: Counter() for a in qs}
    for x, v in mezcla.items():
        for a in qs:
            columnas[a][x % a] += v
    media = esc*sum(mezcla.values())/n
    norma2 = esc**2 * sum(v*v for v in mezcla.values())/n
    margen = F(max(qs)**2, n)
    exigir(norma2 <= sigma**2 * (1+margen), "norma del exceso medio de B-190")
    costes = [sigma/a - esc*columnas[a][z[a]]/n for a in qs]
    maximo = max(sum(c*i for c, i in zip(costes, bits)) for bits in product((0, 1), repeat=len(qs)))
    exigir(maximo == sum(max(c, 0) for c in costes), "los déficits eligen una subfamilia")
    for familia, (masa, perdida, d0, _) in familias:
        ahorro = sum(min(sigma/a, esc*j/n) for a in qs
                     for b, j in columnas[a].items() if b in familia[a])
        deficit = sigma*masa - ahorro
        exigir(0 <= deficit and perdida + d0 <= 2*margen*masa**2 + 2*masa*(deficit+media)/sigma,
               "comparación simultánea con varias alternativas en B-190")


def listas():
    # u = 3/8, v = 4502/12005. El corte en raíz/L conserva 4 primos.
    n = (44*85400)**2
    l = (n - 1).bit_length()
    cota = isqrt(n) // l
    bajo = 85184
    exigir(bajo**8 < n**3 and l == 44, "corte inferior real")
    qs = tuple(p for p in range(bajo + 1, cota + 1) if primo(p) and p**8 > n**3)
    limite = n**4502
    ps = tuple(p for p in qs if p**12005 <= limite)
    exigir(qs == (85361, 85363, 85369, 85381) and ps == qs[:-1]
           and cota**12005 >= limite, "bandas anidadas")
    p, r, t, u = qs
    den = prod(qs)
    s = sum(F(1, a) for a in ps)
    tam = l**4
    veces = {p: tam//3, r: tam//3, t: tam - 2*(tam//3)}
    z = {a: (n - j*p) % a for a, j in zip(qs, (0, 100, 200, 500))}
    marca = range(n, n - u*p, -p)
    exigir(min(marca) >= 1 and len(marca) == u, "marca que incluye n")
    # Medias reales y empíricas en todos los residuos, con la diagonal omitida.
    unidad = s / (n*tam)
    base = n*tam
    empirica = {a: [0]*a for a in qs}
    exacta = {a: [0]*a for a in qs}
    grado = []
    for x in marca:
        aciertos = [a for a in ps if x % a == z[a]]
        grado.append(len(aciertos))
        for a in qs:
            b = x % a
            exacta[a][b] += a*(len(aciertos) - (a in aciertos))
            empirica[a][b] += a*sum(c*veces[c] for c in aciertos if c != a)
    exigir(Counter(grado) == {1: u-2, 2: 2}, "cruces en la marca")
    escala = tam * s.denominator
    error = F(max(abs(s.numerator*e - escala*f)
                  for a in qs for e, f in zip(empirica[a], exacta[a])), n*escala)
    propios = {a: {z[a]} for a in qs}
    w = histograma(n, propios)[2]
    mu = histograma(n, {a: propios[a] for a in ps})[1]
    ell = mu - F(sum(d*(d-1) for d in grado), n)
    delta = F(len(marca), n)
    xi = F(1, p) + F(u*len(ps), n)
    sigma = sum(F(1, a) for a in qs)

    # Relajación del anexo C. Si la marca contiene las filas completas de
    # los tres primos de la muestra, la validación da cero y los índices de
    # las cuatro clases b = 0 bastan para un déficit pequeño. Es incompatible
    # con ser un supernivel a j=L del grado fraccionario de las rondas.
    artificial = {a: {0} for a in ps}
    media, _, redundancia = histograma(n, artificial)
    densidad = media - redundancia
    exigir(densidad < F(1, l) and densidad <= s+F(len(ps), n), "marca artificial pequeña")
    deuda = F(0)
    for a in qs:
        puntuacion = unidad * a * sum(c*veces[c]*contar(n, [(c, 0), (a, 0)]) for c in ps if c != a)
        deuda += max(s-puntuacion, 0)/a
    exigir(0 < deuda <= s*(1/F(p)+sigma*F(t*u, n)), "la marca artificial capta las puntuaciones")
    for a in ps:
        cubierta = F(a*contar(n, [(a, 0)]), n)
        exigir(cubierta > 2*(1+s+F((len(ps)+1)*a, n))/l, "separación por una fila en j=L")

    def coste(familia):
        return unidad*sum(F(sum(max(0, base-empirica[a][b]) for b in familia[a]), a)
                          for a in qs)

    perdida = coste(propios)
    resto = F(sum(contar(n, [(a, z[a]), (u, z[u])]) for a in ps)
              - sum(d for x, d in zip(marca, grado) if x % u == z[u]), n)
    razon = (sigma-s)/s
    cuadrado = 2*max(1, razon**2)*w + (len(ps)*razon + 1)**2/n
    exigir(max(0, resto - w - 2*razon*ell)**2 <= 2*ell*cuadrado
           and perdida <= sigma*(xi + error) + ell + resto, "coste de la parte alta")
    exigir(ell > 0 and max(0, perdida - sigma*(xi + error) - ell - w)**2 <= 4*ell,
           "déficit (9) con el error de redondeo finito")
    preferidas = {a: {max(range(a), key=empirica[a].__getitem__)} for a in qs}
    exigir(coste(preferidas) <= perdida, "prioridad de la mejor opción por primo")
    # Cuenta directa de la unión en cada fila fuera de la marca. Se evita
    # invocar la propiedad de supernivel para esta marca finita arbitraria.
    exterior = F(0)
    for a in ps:
        otras = [c for c in qs if c != a]
        cantidad = 0
        for mask in range(1, 1 << len(otras)):
            parte = [(c, next(iter(preferidas[c]))) for i,c in enumerate(otras) if mask & (1 << i)]
            cantidad += (-1)**(len(parte)+1)*contar(n, [(a, z[a]), *parte])
        dentro = sum(x % a == z[a] and any(x % c in preferidas[c] for c in otras) for x in marca)
        exigir(cantidad >= dentro, "unión del resto chino restringida a la marca")
        exterior += F(veces[a]*a*(cantidad-dentro), tam*n)
    exigir(0 < exterior <= coste(preferidas)/s + F(len(qs)*t, n), "uniones simultáneas fuera de H")
    completas = {a: set(preferidas[a]) for a in qs}
    saldo = den - sum(den//a for a in qs)
    orden = sorted((-v, a, b) for a in qs for b, v in enumerate(empirica[a])
                   if b not in preferidas[a])
    for neg, a, b in orden:
        if saldo < den//a:
            break
        saldo -= den//a
        completas[a].add(b)
    exigir(0 <= saldo < den//a and b not in completas[a], "primera clase que rompe el presupuesto")
    umbral = min(empirica[a][z[a]] for a in qs)
    tau = s - unidad*umbral
    union = {a: completas[a] | propios[a] for a in qs}
    faltan = sum(F(1, a) for a in qs if z[a] not in completas[a])
    exigir(0 < umbral <= -neg and faltan > F(saldo, den), "omisión alta y masa superior a uno")
    exigir(coste(union) <= perdida + 2*tau, "presupuesto de las omisiones altas")
    corte = -neg + 1
    cortas = {a: preferidas[a] | {b for b in completas[a] if empirica[a][b] >= corte}
              for a in qs}
    exigir(coste(cortas) <= perdida + s - unidad*corte, "recorte de no preferentes")

    def comparar(familia):
        b0 = sum(F(len(familia[a]), a) for a in qs)
        d0 = sum(F(len(familia[a]), a)**2 for a in qs)
        media, factorial2, exceso = histograma(n, familia)
        gasto = coste(familia)
        exigir(0 < b0 <= 2 and abs(media-b0) <= b0/(isqrt(n)*l)
               and abs(factorial2-b0**2+d0) <= b0**2/l**2, "recuento (10)")
        h = Counter((d, sum(x % a in familia[a] for a in qs)) for x, d in zip(marca, grado))
        ex = F(sum(d*j for (d, v), j in h.items()), n)
        ex2 = F(sum(d*d*j for (d, v), j in h.items()), n)
        exv = F(sum(d*v*j for (d, v), j in h.items()), n)
        evh = F(sum(v*j for (d, v), j in h.items()), n)
        f = F(len(ps)**2, n) + delta + w
        exigir(ex <= delta + w and ex2 <= s*s + f and exv >= s*b0 - gasto - b0*error,
               "tres desigualdades (11)")
        var = factorial2 + media - media**2
        if b0 >= 1:
            eps = b0/(isqrt(n)*l)
            ajuste = b0*b0/l**2 + eps*(1+2*b0+eps)
            limite = gasto + b0*error + (delta+w)*media + (f*b0 + (s*s+f)*ajuste)/(2*s)
            exigir(var <= b0 + ajuste and s*(b0-1)/2 <= limite, "presupuesto (12)")
        exigir(max(exv - ex*media, 0)**2 <= ex2*var, "covarianza centrada")
        c = b0/s
        residual = sum(j*(v-c*d)**2 for (d, v), j in h.items()) / n
        fuera = factorial2 - F(sum(j*v*(v-1) for (d, v), j in h.items()), n)
        exigir(residual + fuera == factorial2 + evh - 2*c*exv + c*c*ex2, "cuadrado (13)")
        tope = b0**2/l**2 + 2*c*(gasto + b0*error) + c*c*f
        suplemento = c*(delta + w) + delta/2
        exigir(exceso + d0 + residual <= 3*tope + 4*suplemento, "absorción en (14)")
        return b0, exceso, d0, factorial2

    familias = (preferidas, completas, cortas, union)
    cuentas = tuple(map(comparar, familias))
    contraste_previo(n, qs, z, zip(familias, cuentas))
    inicial, llena, final, ampliada = cuentas
    exigir(llena[0] == 1-F(saldo, den) < ampliada[0] == llena[0] + faltan,
           "masa tras completar con las clases omitidas")
    exigir(llena[2] > F(99, 100) and abs(llena[3]-llena[0]**2) > llena[0]**2/l**2,
           "el término cuadrático por primo tiene que distinguirse")
    exigir(inicial[1] <= final[1] < llena[1] <= ampliada[1],
           "monotonía y pérdida estricta del relleno")
    largos = tuple(map(len, completas.values())), tuple(map(len, cortas.values()))
    exigir(largos == ((1, 19, 13, 85347), (1, 19, 13, 2)), "orden y desempates de las listas")
    return (*largos, str(faltan))


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        doble = muestras(args.self_test)
        alternativas = listas()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", doble, alternativas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
