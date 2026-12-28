"""Control finito de B-384 C. Las figuras pequeñas solo prueban las operaciones."""
import itertools
from math import isqrt
import sys


def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)


def margenes():
    """Unidades de 1/10000 de exponente. Se recalculan a partir de las franjas."""
    p0, p1, q0, q1, r = 3680, 3690, 4900, 4930, 4975
    j, muestra, grado = 1200, 290, 540
    lote, fila, grupo, reutiliza = 690, 4995, 1100, 20
    reserva, usos = j - 4*muestra, j - 3*muestra
    rec = 10000 + reserva
    pares = 2*(q1-muestra)
    cortes = j + p1 + r - 2*q0
    sitio = max(grado + reserva, grado - muestra + usos)
    anotado = 10000 - r - p0 - muestra + usos
    par = 10000 - r - q0
    columna = par + usos
    global_z, par_z = grado + sitio, grado + par
    coste = max(sitio, anotado, columna)
    f1 = grupo + coste + par
    f2 = grupo + max(2*f1, coste+lote+f1, global_z+par+f1)
    valores = (reserva, usos, sitio, anotado, columna, par, global_z, par_z, f1, f2)
    exigir(valores == (40, 330, 580, 1385, 455, 125, 1120, 665, 2610, 6320),
           "multiplicidades de los registros")
    holguras = (
        rec-cortes-pares-lote, rec-cortes-r-fila, fila-coste,
        lote-par_z-reutiliza, 2*(fila+lote)-r-f2, q0-j-p1, r-j-p1,
        2*r-j-p1-r, p0-j, 3*q0-10000,
    )
    exigir(min(holguras) > 0, "una separación de exponentes no es estricta")
    return holguras


def primos(inicio):
    for candidato in itertools.count(inicio):
        if all(candidato % d for d in range(2, isqrt(candidato)+1)):
            yield candidato


def juntar(a, p, b, q):
    """Solución mínima no negativa del par de congruencias."""
    b %= q
    return ((a-b)*pow(q, -1, p) % p)*q + b


def recuperar(u, v, par):
    x, r = u[:2]
    y, s = v[:2]
    a, b = par
    e = juntar(y-x, a, (y-x)*pow(2, -1, b), b)
    if 2*e > a*b:
        e -= a*b
    exigir(4*abs(e) < a*b, "diferencia fuera del intervalo")
    m = e*pow(r, -1, s) % s
    h = -e*pow(s, -1, r) % r
    exigir(m*r-h*s == e, "la diferencia no levanta a enteros")
    exigir(m == u[2]*u[3] and h == v[2]*v[3],
           "dos columnas comunes no recuperan los dos pasos")
    exigir(juntar(0, r, e, s) == m*r, "incompatibilidad con la primera fila")
    return m, h


def ejemplo(alterar):
    """Dos grupos de dos caminos, cuatro pares de columnas compartidas entre grupos."""
    bajos, altos, medios = primos(13), primos(2000), primos(1700)
    pares = [(next(medios), next(medios)) for _ in range(4)]
    por_par = {par: [] for par in pares}
    soportes, filas = set(), set()
    etiquetas = {}
    for grupo in range(2):
        a, b, c, d = (next(altos) for _ in range(4))
        exigir(filas.isdisjoint([a,b,c,d]), "fila entre grupos")
        filas.update([a,b,c,d])
        for indice, (r1, r2) in enumerate(((a,b), (b,d), (a,c), (c,d))):
            par = pares[indice]
            for r in (r1, r2):
                p = next(bajos)
                k = 1 + (indice + r + grupo) % 3
                delta = k*p*r
                q, t = par
                exigir(k < p and k*p < q < t < r and 4*delta < 1700**2,
                       "escalas del ejemplo")
                if not por_par[par]:
                    x = (100 + 1000*indice + grupo)*r
                    etiquetas[q] = (x + delta) % q
                    etiquetas[t] = (x + 2*delta) % t
                else:
                    base = juntar(etiquetas[q]-delta, q, etiquetas[t]-2*delta, t)
                    x = juntar(base, q*t, 0, r)
                puntos = [x + i*delta for i in range(5)]
                exigir(x > 0 and x % r == 0 and soportes.isdisjoint(puntos),
                       "centro o destinos incompatibles")
                soportes.update(puntos)
                for i, etiqueta in enumerate((*par, next(medios), next(medios)), 1):
                    residuo = puntos[i] % etiqueta
                    exigir(etiquetas.setdefault(etiqueta, residuo) == residuo,
                           "cambio de representante")
                    exigir(puntos[i] % p == x % p and puntos[i] % r == 0,
                           "se ha dejado una de las clases")
                por_par[par].append((x,r,p,k))
    if alterar:
        x,r,p,k = por_par[pares[0]][-1]
        por_par[pares[0]][-1] = (x,r,p,k+1)
    cantidad = 0
    for par, registros in por_par.items():
        exigir(len({v[1] for v in registros}) == 4, "filas del mismo par")
        for u,v in itertools.permutations(registros, 2):
            recuperar(u, v, par)
            cantidad += 1
    return len(soportes), cantidad


if __name__ == "__main__":
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos del control")
    margen = margenes()
    puntos, cuentas = ejemplo("--self-test" in sys.argv)
    print("CONTROL_OK", "márgenes", margen, "sitios", puntos, "recuperaciones", cuentas)
