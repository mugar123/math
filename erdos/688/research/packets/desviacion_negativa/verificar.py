#!/usr/bin/env python3
"""B-375. Contrastes exactos de las visitas, el grado y el recorte por sitio."""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod


class Discrepancia(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Discrepancia(" ".join(map(str, datos)))


def primos(inicio, fin):
    criba = bytearray([1]) * (fin + 1)
    for p in range(2, isqrt(fin) + 1):
        if criba[p]:
            criba[p*p::p] = bytes((fin-p*p)//p + 1)
    return [p for p in range(inicio, fin+1) if criba[p]]


def filas():
    n = 364
    bajos = primos(11, 31)
    altos = primos(37, 101)
    pares = comunes = filas_cero = cortes = 0
    exigir(min(bajos)**3 > n and min(bajos)*min(altos) > n, "tamaño fila")
    for semilla in (0, 1, n, n+1, -3, -11):
        clases = [semilla % p if semilla >= 0 else
                  (semilla*(i+1)**2 + 5*i) % p for i, p in enumerate(bajos)]
        for q in altos:
            marcas = [0]*q
            total = [0]*q
            for i, (p, a) in enumerate(zip(bajos, clases)):
                for x in range(a or p, n+1, p):
                    z = x % q
                    exigir(not (marcas[z] >> i) & 1, "doble visita", p, q, z)
                    marcas[z] |= 1 << i
                    total[z] += 1
            for z in range(q):
                por_indices = sum((z or q) + q*(((a-(z or q))*pow(q, -1, p)) % p) <= n
                                  for p, a in zip(bajos, clases))
                exigir(por_indices == total[z], "índice", z, q, por_indices, total[z])
                filas_cero += int(z == 0)
            divisores = {}
            for salto in range(1, q):
                posibles = 0
                for h in range(-(n//q)-1, n//q+2):
                    diferencia = h*q-salto
                    if 0 < abs(diferencia) < n:
                        mascara = sum(1 << i for i, p in enumerate(bajos)
                                      if diferencia % p == 0)
                        exigir(mascara.bit_count() <= 2, "divisores", diferencia)
                        posibles |= mascara
                divisores[salto] = posibles
            for x, y in combinations(range(q), 2):
                pares += 1
                ambos = marcas[x] & marcas[y]
                comunes += ambos.bit_count()
                exigir(ambos & ~divisores[y-x] == 0 and ambos.bit_count()*q <= 6*n,
                       "visitas comunes", q, x, y)
            orden = sorted(range(q), key=total.__getitem__, reverse=True)
            for m in range(1, q+1):
                cuenta = [sum((marcas[z] >> i) & 1 for z in orden[:m])
                          for i in range(len(bajos))]
                visitas = sum(total[z] for z in orden[:m])
                dobles = sum(c*(c-1) for c in cuenta)
                exigir(sum(cuenta) == visitas and
                       visitas**2 <= len(bajos)*(visitas+dobles) and
                       dobles*q <= 6*n*m*(m-1), "segundo momento", q, m)
                cortes += 1
    return pares, comunes, filas_cero, cortes


def pesos(nodos):
    exigir(len(set(nodos)) == len(nodos), "nodos repetidos", nodos)
    return [prod(F(y, y-x) for y in nodos if y != x) for x in nodos]


def interpolacion():
    coeficientes = identidades = 0
    for m in (2, 3, 5, 9, 18, 30, 45):
        for modo in range(4):
            nodos = [F(j*j) + F(0 if modo == 0 else j*((modo*j+1) % 4), 1200)
                     for j in range(1, m+1)]
            lista = pesos(nodos)
            for j, peso in enumerate(lista, 1):
                exacto = (-1)**(j-1)*F(2*factorial(m)**2,
                                         factorial(m-j)*factorial(m+j))
                if modo == 0:
                    exigir(exacto == peso, "fórmula", m, j, exacto, peso)
                exigir(abs(peso) <= 3 and abs(peso) <= F(3, 2)*abs(exacto),
                       "perturbación", m, j, peso)
                coeficientes += 1
            for r in range(m):
                exigir(sum(c*x**r for c, x in zip(lista, nodos)) == int(r == 0),
                       "interpolación en cero", m, r)
                identidades += 1
    return coeficientes, identidades


def grupos(mutante):
    n, y, amplitud, replicas, grado = 160000, 40000, 8, 5, 2
    bajos = primos(2000, 38000)
    altos = [primos(t, t+100)[0] for t in (40001, 50001, 60001, 70001, 79001)]
    sitios = [1+(1559*i*i+3971*i+134) % y for i in range(replicas*(grado+1))]
    exigir(len(sitios) == len(set(sitios)) and max(sitios) < min(altos),
           "separación de centros")
    clases = []
    tamanos = []
    for i, x in enumerate(sitios):
        m = n//y*amplitud*(i % (grado+1)+1)**2
        tamanos.append(m)
        clases.extend([x]*m)
    exigir(len(clases) < len(bajos), "primos disponibles", len(clases), len(bajos))
    clases.extend([17]*(len(bajos)-len(clases)))
    d = [0]*(n+1)
    for p, a in zip(bajos, clases):
        for x in range(a % p or p, n+1, p):
            d[x] += 1
    grandes = [x for x in range(1, n+1) if d[x]**2 > 4*len(bajos)]
    exigir(0 < sum(d[x] for x in grandes) <= 2*len(bajos), "masa retirada")
    contrastes = resueltos = concentrados = 0
    for q in altos:
        exigir(len({x % q for x in grandes}) == len(grandes), "dos centros", q)
        datos = []
        for i, z in enumerate(sitios):
            sitios_fila = list(range(z, n+1, q))
            crudo = sum(d[x] for x in sitios_fila)
            ocupados = sum(d[x] > 0 for x in sitios_fila)
            recortado = sum(d[x] if d[x]**2 <= 4*len(bajos) else 1
                            for x in sitios_fila)
            por_primo = sum(z + q*(((a-z)*pow(q, -1, p)) % p) <= n
                            for p, a in zip(bajos, clases))
            exigir(crudo == por_primo and ocupados <= recortado <= crudo,
                   "recuento por primo", q, z)
            exigir(crudo-recortado == sum(d[x]-1 for x in grandes if x % q == z),
                   "corrección", q, z)
            observado = ocupados if mutante else crudo
            exigir(observado >= tamanos[i], "nodo por sitios", "q", q, "z", z,
                   "observado", observado, "prometido", tamanos[i])
            datos.append(observado)
            concentrados += int(crudo > recortado)
            contrastes += 1
        bloques = [datos[i:i+grado+1] for i in range(0, len(datos), grado+1)]
        for bloque in bloques:
            lista = pesos(bloque)
            exigir(max(map(abs, lista)) <= 3, "peso real", q, bloque, lista)
            for h in range(grado+1):
                exigir(sum(c*x**h for x, c in zip(bloque, lista)) == int(h == 0),
                       "interpolación real", q, bloque)
        for omitido in range(len(datos)):
            for a, b in ((F(-1, 21), F(1, 42**2)), (F(-1, 40), F(0)), (F(0), F(0))):
                valores = [1 + a*t + b*t*t for j, t in enumerate(datos) if j != omitido]
                coste = sum(abs(v) for v in valores)
                deuda = sum(max(-v, 0) for v in valores)
                exigir(coste == sum(valores)+2*deuda and 3*coste >= replicas-1,
                       "coste tras borrar", q, omitido, a, b)
                resueltos += 1
    return len(bajos), sum(tamanos), len(grandes), contrastes, concentrados, resueltos


def chebyshev(x, grado):
    a, b = F(1), x
    for _ in range(grado):
        a, b = b, 2*x*b-a
    return a


def aproximacion():
    tope, cerca, lejos, m, r = 64, 1, 4, 4, 35
    raices = (80, 128)
    def base(x):
        return chebyshev(F(tope+lejos-2*x, tope-lejos), m)
    def paso(x):
        return (base(x)/base(0))**2
    a, b = 1/base(0)**2, paso(cerca)
    exigir(0 < a < b < 1, "separación", a, b)
    def amplificar(u):
        return sum(comb(r, j)*u**j*(1-u)**(r-j) for j in range(r+1)
                   if 2*j >= r*(a+b))
    norma = amplificar(b)
    bajos = altos = ceros = 0
    for x in [F(i, 4) for i in range(4*tope+1)] + list(raices):
        resultado = (amplificar(paso(x))/norma)**2
        resultado *= prod(F(t-x, t-cerca)**2 for t in raices)
        exigir(0 <= resultado <= 2, "rango", x)
        if x <= cerca:
            exigir(resultado >= 1, "déficit", x)
            bajos += 1
        if x >= lejos:
            exigir(resultado <= F(1, 100), "cola", x)
            altos += 1
        if x in raices:
            exigir(resultado == 0, "raíz", x)
            ceros += 1
    return bajos, altos, ceros


def anclas():
    bloques = copias = negativos = entero = modular = regular = 0
    for k in range(2, 13):
        for inicio in (-3*k, -k, 0, 5):
            indices = set(range(inicio-2*k+1, inicio+1)) | {inicio+3, inicio+7}
            comun = set.intersection(*(set(i+j for i in indices) for j in range(k)))
            posibles = [{i for i in indices if i % k == t} for t in range(k)]
            elegidos = min(posibles, key=len)
            exigir(k*len(elegidos) <= len(indices), "grado del producto", k)
            for b in comun:
                c = b - next(j for j in range(k) if b-j in elegidos)
                exigir(c in elegidos and 0 <= b-c < k and
                       all(b-j in indices for j in range(k)), "factor", k, b, c)
                bloques += 1
        q, z = 101, 19
        # Dos bloques de copias consecutivas. G contiene Y-z+iX para -2k<i<=0.
        indices = set(range(-2*k+1, 1))
        comun = set.intersection(*(set(i+j for i in indices) for j in range(k)))
        for h in range(k):
            exigir(-h in comun and all(-(h+j) in indices for j in range(k)),
                   "ancla en el mcd", h)
            for j in range(k):
                y = z+(h+j)*q
                for t in range(k):
                    tau = t-h-j
                    exigir(y + tau*q == z+t*q and -2*k < tau < k,
                           "traslado de la marca", k, h, j, t)
                    copias += 1
                    negativos += int(tau < 0)
                    for p in primos(k+1, k+10):
                        a = (z+t*q) % p
                        for c in (-h-j, p-h-j):
                            centro = y+c*q
                            principal = c-tau
                            if principal == 0:
                                entero += 1
                            elif principal % p == 0:
                                modular += 1
                            else:
                                raiz = (centro-a)*pow(principal, -1, p) % p
                                exigir(raiz == q % p, "raíz regular", q, p, a, tau)
                                regular += 1
        # 2k horizontales aisladas cubren las copias sin factor común.
        horizontales = {(z+i*q, 0) for i in range(2*k)}
        trasladados = [set((d, c+j) for d, c in horizontales) for j in range(k)]
        exigir(not set.intersection(*trasladados) and
               all((z+(h+j)*q, 0) in horizontales for h in range(k) for j in range(k)),
               "anclas excepcionales", k)
    exigir(min(entero, modular, regular) > 0, "tipos de dirección")
    return bloques, copias, negativos, entero, modular, regular


def listas_residuos():
    # F = producto de las rectas Y+cX-b y de (Y-9)^2-11(X-1).
    k, s, z = 6, 2, 7
    rectas = ((-2, 7), (1, 50), (-4, 5))
    bajos = primos(7, 37)
    a = {p: (p+9)//3 for p in bajos}
    a.update({7: 5, 11: 9})
    direcciones = range(1-2*k, k)

    def reducido(tau, x, t):
        lineal = prod(t+(c-tau)*x-b for c, b in rectas if c != tau)
        return lineal*((t-tau*x-9)**2-11*(x-1))

    listas = {p: set() for p in bajos}
    omitir = set()
    for p in bajos:
        for tau in direcciones:
            ceros = {x for x in range(p) if reducido(tau, x, a[p]) % p == 0}
            if len(ceros) == p:
                omitir.add((tau, p))
            else:
                exigir(len(ceros) <= len(rectas)+2, "raíces de una dirección", p, tau)
                listas[p] |= ceros
    exigir((0, 11) in omitir and (3, 7) in omitir, "reducciones nulas")
    un_sitio = excluidos = ordinarias = singulares = cubiertas = 0
    media = sum(F(len(listas[p]), p) for p in bajos)
    energia = F(0)
    for q in range(41, 301):
        y = z+s*q
        pendientes = [t for t in direcciones if reducido(t, q, y+t*q) != 0]
        exigir(pendientes == [-s], "dirección de pago", q, pendientes)
        energia += (sum(q % p in listas[p] for p in bajos)-media)**2
        for p in bajos:
            if q % p == 0:
                excluidos += 1
                continue
            visitas = [i for i in range(k) if (z+i*q-a[p]) % p == 0]
            exigir(len(visitas) <= 1, "dos marcas con p coprimo", q, p)
            for i in visitas:
                tau = i-s
                if tau in pendientes:
                    un_sitio += 1
                elif (tau, p) in omitir:
                    if tau in (0, -2, 1, -4):
                        singulares += 1
                    else:
                        ordinarias += 1
                else:
                    exigir(q % p in listas[p], "marca sin residuo", q, p, i)
                    cubiertas += 1
    exigir(min(un_sitio, excluidos, ordinarias, singulares, cubiertas) > 0,
           "faltan ramas de la criba")
    exigir(energia <= (max(bajos)**2 + 13*300)*media, "criba de listas")
    return len(omitir), un_sitio, excluidos, ordinarias, singulares, cubiertas


def frecuencias():
    bajos = (5, 7, 11)
    altos = (23, 29, 31, 53, 97, 103)
    elegidas = aisladas = repetidas = 0
    for q in altos:
        for f in range(1, q):
            cerca = 0
            fracciones = []
            for p in bajos:
                h = (f*p+q//2) % q-q//2
                j = (f*p-h)//q
                exigir(f*p == j*q+h and h != 0 and
                       abs(h) == min(abs(f*p-r*q) for r in range(p+1)),
                       "representante centrado", q, f, p)
                if h % p:
                    exigir(gcd(j, p) == 1, "fracción reducible", q, f, p)
                    fracciones.append(F(j, p))
                if 4*max(bajos)*abs(h) < q:
                    cerca += 1
            exigir(cerca <= 1, "dos aproximantes", q, f)
            aisladas += cerca
            for x, y in combinations(fracciones, 2):
                exigir(abs(x-y)*max(bajos)**2 >= 1, "separación", x, y)
            elegidas += 1
            repetidas += int(len(fracciones) < len(bajos))

    etiquetas = [(p, h) for p in bajos for h in range(-3, 4) if h]
    comun = prod(bajos)
    parejas = [(p, r, h, k, h*(comun//p)+k*(comun//r))
               for p, h in etiquetas for r, k in etiquetas]
    potencias = diagonales = dividen = 0
    for p, r, h, k, x in parejas:
        for u, v, j, l, y in parejas:
            z = h*r*u*v+k*p*u*v+j*p*r*v+l*p*r*u
            exigir((x+y)*p*r*u*v == comun*z, "denominadores", p, r, u, v)
            potencias += 1
            if z == 0:
                lista = ((p, h), (r, k), (u, j), (v, l))
                for primo in set((p, r, u, v)):
                    indices = [h0 for p0, h0 in lista if p0 == primo]
                    exigir(len(indices) >= 2 and sum(indices) % primo == 0,
                           "cancelación entera", lista)
                diagonales += 1
            else:
                dividen += sum(z % q == 0 for q in altos)
    for q in altos:
        for p, r, h, k, x in parejas:
            frec = h*pow(p, -1, q)+k*pow(r, -1, q)
            exigir((frec*comun-x) % q == 0, "frecuencia de la pareja", q, x)
    return elegidas, aisladas, repetidas, potencias, diagonales, dividen


def main():
    opciones = ArgumentParser()
    opciones.add_argument("--self-test", action="store_true")
    args = opciones.parse_args()
    try:
        g = grupos(args.self_test)
        f = filas()
        p = interpolacion()
        a = aproximacion()
        c = anclas()
        l = listas_residuos()
        h = frecuencias()
        if args.self_test:
            print("Mutación sin detectar")
            return 2
    except Discrepancia as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK grupos", g, "filas", f, "pesos", p, "aproximación", a, "anclas", c, "listas", l, "frecuencias", h)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
