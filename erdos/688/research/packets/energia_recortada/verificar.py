"""B-328. Controles exactos con clases reales en intervalos finitos."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
import sys


class Fallo(Exception):
    """Falla una prueba aritmética."""


def exigir(condicion, causa, *datos):
    if not condicion:
        raise Fallo(causa, *datos)


def exponentes(mutacion):
    # Unidades de una millonésima. El límite de Fourier y la longitud de
    # traslación intervienen simultáneamente en las dos cuentas de colisiones.
    uno = 10**6
    u, v, a, b = 367900, 367950, 368000, 368050
    j, t, d = 105000, 999000, 260000
    if mutacion == "ventana":
        j += 1000
    sigma = b - (uno-v)//2
    minimo, maximo = u+2*a-uno, v+2*b-uno
    exigir(u*sum(F(1, factorial(i)) for i in range(9)) > uno, "corte")
    exigir(u < v < a < b and j+sigma < u//2 and minimo > 0, "bandas")
    exigir(maximo == 2*sigma and 2*b < t < uno, "traslado")
    errores = (3*b-uno-115000, 2*v-uno+230000, 115000+max(-a, 2*v-uno),
               3*b-uno-110000, 2*110000+2*v-uno, 6*sigma-u,
               maximo-192*(j-maximo), 2*maximo+2*j-minimo-v,
               2*b+3*sigma+2*j-t-minimo, b+2*sigma+j+d-2*a-minimo,
               maximo-2*minimo, maximo-u, uno-u-a-(uno-v)//2)
    exigir(max(errores) < 0, "ventana", errores)
    return minimo, maximo, max(errores)


def energia(f, primos):
    """n² V por los histogramas de residuos, con la media espacial exacta."""
    total = sum(f.values())
    resultado = 0
    for p in primos:
        fila = [0]*p
        for x, peso in f.items():
            fila[x % p] += peso
        resultado += p*sum(v*v for v in fila) - total**2
    return resultado


def nucleo_y_muestreo(mutacion):
    n, bajos, altos = 601, (5, 7), (11, 13, 17, 19, 23)
    aristas = list(combinations(altos, 2))
    casos = ((19,)*5, (1, 1, 1, 4, 4), (7, 9, 3, 5, 11), (1, 1, 1, 1, 2))
    componentes = [0, 0, 0]
    coste_muestra = 0
    for valores in casos:
        letras = dict(zip(altos, valores))
        sitios = range(1, n+1)
        activos = {x: {q for q in altos if x % q == letras[q] % q} for x in sitios}
        dr = {x: sum(x % p == 1 for p in bajos) for x in sitios}
        grado = {x: len(a) for x, a in activos.items()}
        filas = {x: a for x, a in activos.items() if 2 <= len(a) <= 4}
        f = {x: len(a)*(len(a)-1) for x, a in filas.items()}
        cruces = sum(dr[x]*grado[x] for x in sitios if grado[x] <= 4)
        w = sum(max(0, dr[x]+grado[x]-1) for x in sitios)
        mixto = sum(dr[x]*peso for x, peso in f.items())
        masa = sum(F(1, p) for p in bajos)
        v = energia(f, bajos)
        exigir(cruces**2 <= w*(cruces+mixto), "incidencias")
        exigir((mixto-masa*sum(f.values()))**2 <= masa*v, "proyeccion")
        exactos = [1+dr[x] for x in sitios if grado[x] == 2]
        potencia = 2 if mutacion == "peso" else 1
        inverso = sum(F(1, m**potencia) for m in exactos)
        exigir(len(exactos)**2 <= sum(exactos)*inverso, "peso")
        simple = sum(energia({x: 2*(len(a)-1) for x, a in filas.items() if q in a},
                             bajos) for q in altos)
        pares = [{x: 2 for x, a in filas.items() if set(e) <= a} for e in aristas]
        doble = sum(energia(z, bajos) for z in pares)
        exigir(doble == 4*sum(p*len(z)-len(z)**2 for p in bajos for z in pares),
               "paso producto")
        partes = [0, 0, 0]
        for x, y in product(filas, repeat=2):
            k = sum(p*((x-y) % p == 0) - (mutacion != "centrado") for p in bajos)
            for e in combinations(filas[x], 2):
                for g in combinations(filas[y], 2):
                    tipo = 0 if set(e) & set(g) else 1 if x == y else 2
                    partes[tipo] += 4*k
        exigir(sum(partes) == v, "centrado", partes, v)
        exigir(partes[0] == simple-(mutacion != "compartida")*doble,
               "compartida", partes, simple, doble)
        componentes = [a+b for a, b in zip(componentes, partes)]
        media = Counter()
        observada = 0
        for mascara in product(range(2), repeat=len(altos)):
            elegidos = {q for q, bit in zip(altos, mascara) if bit}
            prob = F(2**(len(altos)-len(elegidos)), 3**len(altos))
            g = {}
            for x, a in activos.items():
                m = len(elegidos & a)
                if x in filas and m >= 2:
                    g[x] = 9*m*(m-1)
                if m == 2:
                    media[x] += (9 if mutacion == "dos" else 18)*prob
            observada += prob*energia(g, bajos)
        predicha = v+2*simple+(2 if mutacion == "ruido" else 4)*doble
        exigir(observada == predicha, "ruido", observada, predicha)
        coste_muestra += observada
        for x, m in grado.items():
            if m >= 2:
                exigir(media[x] == m*(m-1)*F(2, 3)**(m-2), "dos", x, media[x])
    exigir(all(componentes), "desglose", componentes)
    return tuple(componentes), int(coste_muestra)


def traslaciones(mutacion):
    qlista, longitud = (11, 13, 17), 2147
    oferta = {q: set(range(1, q//3+1)) for q in qlista}
    restos = {11: 9, 13: 0, 17: 7}
    visitas = Counter()
    triples = 0
    for t in range(longitud):
        b = {q: (restos[q]+t) % q for q in qlista}
        s = [q for q in qlista if b[q] in oferta[q]]
        for q, r in combinations(s, 2):
            visitas[q, r, b[q], b[r]] += 1
        if len(set(b[q] for q in s)) < 3:
            continue
        triples += 1
        for q in s:
            r, l = [p for p in s if p != q]
            for h, k in product((-2, -1, 1, 2), repeat=2):
                c = h*(b[q]-b[r])*pow(r, -1, q) % q
                d = k*(b[q]-b[l])*pow(l, -1, q) % q
                valor = h*(b[q]-b[r])*l-k*(b[q]-b[l])*r
                exigir(valor and ((c == d) == (valor % q == 0)), "divisor", b, q)
    for q, r in combinations(qlista, 2):
        piso, sobra = divmod(longitud, q*(q if mutacion == "periodo" else r))
        for i, j in product(oferta[q], oferta[r]):
            exigir(piso <= visitas[q, r, i, j] <= piso+(sobra > 0),
                   "periodo", q, r, i, j)
    exigir(triples > 0, "ternas")
    return sum(visitas.values()), triples


def fases(mutacion):
    primos, etiquetas = (5, 13, 71), (83, 89, 97, 101)
    b = dict(zip(etiquetas, (1, 3, 5, 8)))
    modos = []
    for q, r in combinations(etiquetas, 2):
        raiz = next(y for y in range(b[q], q*r, q) if y % r == b[r])
        for h in (-2, -1, 1, 2):
            i = h*(b[q]-b[r])*pow(r, -1, q) % q
            j = h*(b[r]-b[q])*pow(q, -1, r) % r
            k = i*r+(-1 if mutacion == "angulo" else 1)*h*b[r]
            exigir(k == j*q+h*b[q] and k % (q*r) == h*raiz % (q*r), "angulo")
            modos.append((q*r, raiz, h, k))
    supervivientes, controles = [], 0
    for p in primos:
        indices = [h*pow(m, -1, p) % p for m, _, h, _ in modos]
        unicos = []
        for pos, (m, raiz, h, k) in enumerate(modos):
            dueno = all((h*l-g*m) % p for l, _, g, _ in modos if m != l)
            exigir(dueno == (indices.count(indices[pos]) == 1), "alias")
            signo = 1 if mutacion == "inversa" else -1
            intercepto = signo*k*pow(m, -1, p) % p
            for y in range(raiz, p*m, m):
                exponente = indices[pos]*(y % p)+intercepto
                exigir((h*y-k-m*exponente) % (p*m) == 0, "inversa", p, m, h)
                controles += 1
            if dueno:
                unicos.append((indices[pos], intercepto, abs(h)))
        supervivientes.append(len(unicos))
        # La suma de raíces p-ésimas tiene coeficientes iguales fuera del cero.
        hist = [0]*p
        for (i, a, wi), (j, c, wj) in product(unicos, repeat=2):
            for z in range(p):
                hist[((i-j)*z+a-c) % p] += wi*wj
        factor = 1 if mutacion == "parseval" else p
        exigir(len(set(hist[1:])) == 1 and
               hist[0]-hist[1] == factor*sum(w*w for _, _, w in unicos),
               "parseval", p, hist)
    exigir(0 < max(supervivientes) <= len(modos) and min(supervivientes) == 0,
           "casos alias", supervivientes)
    return controles, tuple(supervivientes)


def recortes(mutacion):
    n, bajos, altos = 601, (5, 7), (11, 13, 17, 19, 23)
    resultados = []
    for restos in ((301,)*5, (3, 3, 3, 7, 7), (2, 5, 7, 2, 5)):
        peso = {}
        for x in range(1, n+1):
            d = sum((x-a) % q == 0 for q, a in zip(altos, restos))
            if d >= 2:
                peso[x] = (comb(d, 2), x*(n-x))
        costes = [0, 0, 0]
        escala = 53
        varianza = F(0)
        for p in bajos:
            fila = []
            maximos = [0, 0, 0]
            for z in range(p):
                puntos = [val for x, val in peso.items() if x % p == z]
                cargas = sorted((m*w for m, w in puntos), reverse=True)
                altas = [m*w for m, w in puntos if m > 1]
                exactas = sum(w for m, w in puntos if m == 1)
                total = sum(cargas)
                retiro = 0 if mutacion == "retiro" else 1
                resto = sum(cargas[retiro:])
                limite = n*n//4 + sum(altas)-max(altas, default=0)
                exigir(abs(resto-exactas) <= limite, "retiro", p, z)
                fila.append(exactas)
                maximos = list(map(max, maximos, (total, resto, exactas)))
            costes = [a+b for a, b in zip(costes, maximos)]
            media = F(sum(fila), p)
            factor = F(escala, p) if mutacion == "escala" else F(p, escala)
            varianza += factor**2*sum((m-media)**2 for m in fila)/p
        u = {x: w for x, (m, w) in peso.items() if m == 1}
        exigir(varianza == F(energia(u, bajos), escala**2), "escala")
        resultados.append(tuple(costes))
    exigir(resultados[0][0] > resultados[0][2], "centro", resultados)
    return resultados[0]


def comprobar(mutacion):
    return (exponentes(mutacion), nucleo_y_muestreo(mutacion), traslaciones(mutacion),
            fases(mutacion), recortes(mutacion))


def main():
    if not sys.argv[1:]:
        print("CONTROL_OK", *comprobar(None))
        return
    exigir(sys.argv[1:] == ["--self-test"], "opciones", sys.argv[1:])
    rechazadas = []
    for cambio in ("ventana", "centrado", "compartida", "ruido", "dos", "peso",
                   "periodo", "angulo", "inversa", "parseval", "retiro", "escala"):
        try:
            comprobar(cambio)
        except Fallo as error:
            if error.args[0] != cambio:
                raise RuntimeError("Rechazo por otra causa", cambio, error.args) from error
            rechazadas.append(cambio)
        else:
            raise RuntimeError("Mutación no detectada", cambio)
    raise Fallo("rechazadas", *rechazadas)


if __name__ == "__main__":
    try:
        main()
    except Fallo as error:
        print("VIOLATION:", *error.args)
        raise SystemExit(10) from error
