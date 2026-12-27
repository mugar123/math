#!/usr/bin/env python3
"""Lectura B-332. Identidades racionales, caracteres finitos, colores y dos tramos."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path


class Fallo(ValueError):
    pass


def exigir(hecho, causa):
    if not hecho:
        raise Fallo(causa)


def fuentes():
    carpeta = Path(__file__).resolve().parents[2] / "packets" / "reciprocidad_cruces"
    huellas = {
        "informe.md": "bb857d5c19cc874a6da6b6d536047a564458b5186cb3d0da6911f028ddfc6d36",
        "verificar.py": "1d20c0414a475c8eda3c2c50f6603a31894b4509123ff1a0022551daa3239552",
    }
    for ruta, h in huellas.items():
        exigir(sha256((carpeta / ruta).read_bytes()).hexdigest() == h, ruta)


def logaritmo(x):
    y = 1 - 1/x
    exigir(0 < y < 1, "dominio")
    s = sum(y**i / i for i in range(1, 101))
    return s, s + y**101 / (101*(1-y))


def integral(fallo):
    # t=c+(1/2-c)x. Se integran dos polinomios multiplicados, sin dilogaritmo.
    c, xi, rho = F(9, 25), F(7, 18), F(7, 32)
    a, b = logaritmo((1-c)/c)
    potencias = [xi*(-xi)**i for i in range(41)]
    coef = [a] + [-rho**i/i for i in range(1, 29)]
    if fallo == "integral":
        coef[1] *= -1
    j = sum(u*v/(i+h+1) for i, u in enumerate(potencias) for h, v in enumerate(coef))
    # El polinomio de la serie geométrica es positivo y <= xi.
    error = xi*(b-a+rho**29/(29*(1-rho))) + b*xi**42
    lo, hi = j-error, j+error
    h, k = (u-1 for u in logaritmo(1/c))
    l, m = logaritmo(1/(2*c))
    exigir(F(".15233433071") < lo <= hi < F(".15233433073"), "integral")
    exigir(F(".02165124753") < h <= k < F(".02165124754"), "capacidad")
    exigir(F(".00077559799") < lo-7*k < hi-7*h < F(".00077559801"), "margen")
    exigir(F(".14212979") < h/hi <= k/lo < F(".14212980"), "completo")
    exigir(F(".20063256") < h/m**2 <= k/l**2 < F(".20063257"), "bajas")
    return int(10**14*lo), int(10**14*(lo-7*k))


def potencias(fallo):
    n, u, v, b = 100000, 36790, 36795, 36800
    t, h, k, d = 29600, 99900, 10500, 26000
    beta = (b-n)//2
    s, cola = b+beta, 3*b-n
    if fallo == "ventana":
        t -= 1000
    triple = max(4*b-t-h, 3*b-2*h)
    cuadruple = max(b+triple, 2*(b-v)+2*(b-t)+4*b-h)
    exigir(triple <= 17700 and cuadruple < 61800, "ventana")
    exigir(max(v-b, cuadruple-n+v, 2*b-h) < 0, "varianza")
    exigir(3*u > n and beta+max(n-u-v, triple) <= -5180, "conflictos")
    exigir(max(2*s-t, 3*s-b, beta+b-t, h-n) < 0, "selección")
    exigir(max(2*b+3*s+2*k-h, b+k+d+2*beta) < 10350 < b-n+2*v, "filtros")
    exigir(k+t < d+v and 2*s+199*(cola-k) <= -9500, "fase")
    exigir(4*s+2*k-(u+2*v-n) < b, "modos")
    raros = b-t+cola
    union = v+b+6*(s+raros-b)
    bajos = 2*s+d+max(0,k+t-v)-t
    exigir(union < 0 and max(bajos, 3*s+2*k-t) < 10350, "anexo")
    exigir(s-5180 > b-u and 2*s == cola and 4*9*10 < 512, "lista")
    return triple, cuadruple, raros, union, bajos


def centrado(z, p):
    return (z+p//2) % p - p//2


def dispersion(fallo):
    # Un cuerpo auxiliar que contiene todas las raíces necesarias.
    q, l, resto = 5, 17, (7, 11, 13, 19)
    primos = (q, l) + resto
    total, modulo, raiz = prod(primos), 808307501, 91602778
    exigir(all(modulo % j for j in range(2, isqrt(modulo)+1)), "cuerpo")
    exigir(pow(raiz, total, modulo) == 1 and
           all(pow(raiz, total//r, modulo) != 1 for r in primos), "orden")
    b, h = 2, 37
    base = dict(zip(primos, (2, 11, 6, 8, 3, 5)))
    tri = Counter(i+j-1 for i in range(1,b+1) for j in range(1,b+1))
    coef = {}
    for r in primos:
        paso = total//r
        for a in range(-(r//2), r//2+1):
            coef[r, a] = sum(v*pow(raiz, paso*((base[r]-i)*a % r), modulo)
                             for i, v in tri.items()) % modulo
    diccionario = {}
    casos = Counter()
    for ancho in (1, 2):
        for f in combinations(resto, ancho):
            grupo = (q, l) + f
            m = prod(grupo)
            exigir(m*b**len(grupo)*h*h < modulo, "altura")
            directo = sum((h-abs(t))*m*prod(tri[(base[r]+t) % r] for r in grupo)
                          for t in range(1-h, h))
            ciclos = [1]
            paso = pow(raiz, total//m, modulo)
            for _ in range(m-1):
                ciclos.append(ciclos[-1]*paso % modulo)
            visto, suma = set(), 0
            for modos in product(*(range(-(r//2), r//2+1) for r in grupo)):
                j = centrado(sum(a*(m//r) for r, a in zip(grupo, modos)), m)
                exigir(j not in visto, "biyección")
                visto.add(j)
                if j == 0:
                    exigir(not any(modos), "constante")
                    factor = h if fallo == "traslado" else h*h
                else:
                    # |sum exp|^2 como producto de dos series geométricas.
                    factor = ((2-ciclos[h*j % m]-ciclos[-h*j % m]) *
                              pow(2-ciclos[j]-ciclos[-j], -1, modulo)) % modulo
                suma += factor*prod(coef[r, a] for r, a in zip(grupo, modos))
                if not j:
                    continue
                a, c = modos[:2]
                if ancho == 1:
                    delta = modos[2]*q*l-j
                    exigir(delta % f[0] == 0 and (delta == 0) == (a == c == 0),
                           "división")
                    casos["excepción" if not delta else "tres"] += 1
                elif a*c == 0:
                    r0 = q if a == 0 else l
                    menor = m//r0
                    reducir = sum(x*(menor//r) for r, x in zip(grupo, modos) if r != r0)
                    exigir(j == r0*centrado(reducir, menor), "supresión")
                    casos["cero"] += 1
                else:
                    clave = (a, c, j)
                    antes = diccionario.setdefault(clave, prod(f))
                    delta = prod(f)-antes
                    exigir(delta == 0 if fallo == "producto exacto" else delta % (q*l) == 0,
                           "producto exacto")
                    if delta:
                        casos["distintos"] += 1
                    casos["cuatro"] += 1
            exigir(suma % modulo == directo, "traslado")
            exigir(len(visto) == m, "ciclo")
    nombres = ("tres", "excepción", "cuatro", "cero", "distintos")
    exigir(all(casos[j] for j in nombres), "ramas")
    return tuple(casos[j] for j in nombres)


N = 2050
R = {5:4, 7:1, 11:0}
Q = {19:9, 23:1, 29:8, 31:3, 37:2, 41:12, 43:15}
TRAMOS = ((3, 5), (11, 13), (0, 16))


def dentro(x, j):
    i, k = TRAMOS[j]
    return i*N <= 16*x <= k*N


def reparto(fallo):
    lam = sum(F(1, q) for q in Q)/sum(F(1, p) for p in R)
    k, datos, pesos = 2, [], Counter()
    for x in range(1, N+1):
        ps = tuple(p for p in R if x % p == R[p])
        qs = tuple(q for q in Q if x % q == Q[q])
        if len(ps) < k or len(qs) > 2*lam*len(ps):
            continue
        for e in combinations(qs, 2):
            exigir(prod(e)*min(R) > N, "unicidad")
            datos.append((x, e, ps))
            for p in ps:
                pesos[p, e] += F(1, len(ps))
    exigir([x for x, _, _ in datos] == [484, 1149, 1429, 1529], "sitios")
    caras = [e for _, e, _ in datos]
    exigir(len(set(caras)) == len(caras), "aristas del ensayo")
    b, h, escala = 8, 9, 640
    tri = Counter(i+j-1 for i in range(1,b+1) for j in range(1,b+1))
    masa, conflictos, mixto = 0, 0, 0
    for t in range(1-h, h):
        prob = {q:q*tri[(Q[q]+t) % q] for q in Q}
        exigir(max(prob.values()) <= escala, "moneda")
        esperanza, seg, total = Counter(), Counter(), 0
        for mascara in range(1 << len(Q)):
            s = {q for i, q in enumerate(Q) if mascara >> i & 1}
            w = prod(prob[q] if q in s else escala-prob[q] for q in Q)
            if not w:
                continue
            total += w
            activos = [(x, e, ps) for x, e, ps in datos if set(e) <= s]
            opciones = [tuple(combinations(ps, k)) for _, _, ps in activos]
            cuenta = prod(map(len, opciones))
            vistos, daño = Counter(), 0
            for colores in product(*opciones):
                borrados = set()
                for i, (x, e, _) in enumerate(activos):
                    for j in range(len(TRAMOS)):
                        if dentro(x, j):
                            for p in colores[i]:
                                vistos[p, j] += 1
                    for a in range(i):
                        if set(e).intersection(activos[a][1]):
                            comun = set(colores[i]).intersection(colores[a])
                            daño += 2*len(comun)
                            if comun:
                                borrados.update((a,i))
                usados = set()
                for i, (_, e, _) in enumerate(activos):
                    if i not in borrados:
                        exigir(len(set(colores[i])) == k, "colores")
                        for marca in product(colores[i], e):
                            exigir(marca not in usados, "emparejamiento")
                            usados.add(marca)
            coste = sum(pesos[p,e]*pesos[p,f] for _, e, _ in activos
                        for _, f, _ in activos if e != f and set(e) & set(f) for p in R)
            exigir(daño == cuenta*coste*k*k, "borrado")
            conflictos += F(w*(h-abs(t))*daño, cuenta)
            for p in R:
                for j in range(len(TRAMOS)):
                    v = sum(pesos[p,e] for x,e,_ in activos if dentro(x, j))
                    exigir(vistos[p,j] == cuenta*v*k, "reparto")
                    if j == 2:
                        esperanza[p] += w*v
                        seg[p] += w*v*v
        exigir(total == escala**len(Q), "masa")
        masa += (h-abs(t))*total
        for p in R:
            ref = sum(pesos[p,e]*prod(F(prob[q],escala) for q in e) for e in caras)
            ref2 = F(0)
            for e, f in product(caras, repeat=2):
                unidos = e+f if fallo == "independencia" else set(e+f)
                ref2 += pesos[p,e]*pesos[p,f]*prod(F(prob[q],escala) for q in unidos)
            exigir(esperanza[p] == total*ref, "media")
            exigir(seg[p] == total*ref2, "independencia")
            mixto += (h-abs(t))*seg[p]
    exigir(masa == h*h*escala**len(Q) and conflictos > 0, "conflictos")
    return len(datos), str(conflictos/masa), str(mixto/masa)


def fases(fallo):
    aristas = ((19,23), (29,31), (19,37))
    indices = (-2, -1, 1, 2)
    vecinos = {q:set() for q in Q}
    numeros = {}
    for e, h in product(aristas, indices):
        for q, l in (e, e[::-1]):
            c = (h*(Q[q]-Q[l])*pow(l, -1, q)) % q
            exigir(2 <= c <= q-2 and c not in vecinos[q], "separación")
            vecinos[q].add(c)
            w = c*l + h*Q[l]
            exigir(0 <= w < q*l and numeros.setdefault((e,h),w) == w, "representante")
    recuento = Counter()
    for p in (5, 7, 11, 13, 17, 47):
        fibras = Counter(h*pow(prod(e), -1, p) % p for e,h in numeros)
        for e, h in numeros:
            q, l = e
            m = q*l
            frecuencia = h*pow(m, -1, p) % p
            exigir(fibras[-frecuencia % p] == fibras[frecuencia], "conjugación")
            repetida = fibras[frecuencia] > 1
            recuento[repetida] += 1
            if repetida and fallo == "filtrado previo":
                # Dentro del emparejamiento unitario todas estas frecuencias serían únicas.
                exigir(sum(hh*pow(m,-1,p) % p == frecuencia for hh in indices) > 1,
                       "filtrado previo")
            for z in range(p):
                y = next(x for x in range(z, p*m, p) if x % q == Q[q] and x % l == Q[l])
                c = (h*(Q[q]-Q[l])*pow(l,-1,q)) % q
                w = numeros[e,h]
                fase = w + m*(h*z-w)*pow(m,-1,p)
                alternativa = c*p*l*pow(p,-1,q)+h*(z-Q[l])*m*pow(m,-1,p)+h*Q[l]
                if fallo == "signo":
                    alternativa -= 2*h*Q[l]
                exigir((fase-h*y) % (p*m) == 0, "levantamiento")
                exigir((fase-alternativa) % (p*m) == 0, "signo")
                recuento["fases"] += 1
    exigir(recuento[True] and recuento[False], "fibras")
    return recuento[True], recuento[False], recuento["fases"]


def simultaneo(fallo):
    def maximo(p, e, f, suelto=False):
        opciones = [(), (e,), (f,)]
        if not set(e) & set(f) or suelto:
            opciones.append((e, f))
        valores = {(i,z,g):sum(all(x % q == Q[q] for q in a) for a in g
                               for x in range(z or p, N+1, p) if dentro(x,i))
                   for z in range(p) for g in opciones for i in range(2)}
        común = max(min(valores[i,z,g] for i in range(2))
                    for z in range(p) for g in opciones)
        libre = min(max(valores[i,z,g] for z in range(p) for g in opciones)
                    for i in range(2))
        return común, libre

    e, f, g = (19,23), (29,31), (19,41)
    uno = maximo(5, e, f)
    dos = maximo(11, e, f)
    tres = maximo(5, e, g, fallo == "vértice")
    exigir(uno == (1,1) and dos == (0,1), "misma clase")
    exigir(tres == (0,1), "vértice")
    return uno, dos, tres


def anexo(fallo):
    # Peso condicionado en una etiqueta y representación por una progresión de paso pq.
    ancho, ensayos, positivos = 15, 0, 0
    for q, l in ((19,23), (31,29), (37,19), (41,43)):
        for t in range(1,l):
            exigir(len({t*q*p % l for p in R}) == len(R), "inyección")
        for p in R:
            for j in range(2):
                total = 0
                for z in range(p):
                    registros = [(x % q, x % l) for x in range(z or p, N+1,p)
                                 if dentro(x,j) and 1 <= x % q <= ancho and 1 <= x % l <= ancho]
                    exigir(len(set(registros)) == len(registros), "sitio por pareja")
                    for a in range(1,ancho+1):
                        inicio = next(x for x in range(z or p, p*q+1,p) if x % q == a)
                        paso = p if fallo == "paso" else p*q
                        candidatos = {x % l for x in range(inicio,N+1,paso)
                                      if dentro(x,j) and 1 <= x % l <= ancho}
                        exigir(candidatos == {v for u,v in registros if u == a}, "paso")
                        ensayos += 1
                    total += len(registros)
                    positivos += bool(registros)
                exigir(total == sum(dentro(x,j) and 1 <= x % q <= ancho and
                                    1 <= x % l <= ancho for x in range(1,N+1)), "promedio en z")
    return ensayos, positivos


def lista(fallo):
    # Dos consultas simultáneas. Mismos restos en los dos tramos de cada una.
    n, u = 500000, 27
    datos = ((101,28,107,109,93756), (101,28,113,127,345448),
             (103,91,131,137,95778), (103,91,139,149,343905))
    b = {r:x % r for _, _, q, l, x in datos for r in (q,l)}
    exigir(len(b) == len(set(b.values())) == 8 and 1 <= min(b.values()) <= max(b.values()) <= u,
           "ocho restos")
    marcas = {}
    destinos = set()
    for i, (p,z,q,l,x) in enumerate(datos):
        exigir(p*q*l > n and z == x % p and dentro(F(x*N,n),i%2), "tramo")
        exigir([r for r in b if x % r == b[r]] == [q,l], "dos etiquetas")
        if fallo == "lista común" and i == 1:
            z += 1
        exigir(marcas.setdefault(p,z) == z, "lista común")
        destinos.add(tuple(sorted((q,l))))
    def modos(q,l):
        return {h*(b[q]-b[l])*pow(l,-1,q) % q for h in (-2,-1,1,2)}
    usados = {q:set() for q in b}
    retenidas = set()
    orden = sorted(combinations(b,2), key=lambda e:e not in destinos)
    for q,l in orden:
        if all(len(modos(r,s)) == 4 and 2 <= min(modos(r,s)) and max(modos(r,s)) <= r-2
               and not (modos(r,s) & usados[r]) for r,s in ((q,l),(l,q))):
            retenidas.add((q,l))
            usados[q].update(modos(q,l))
            usados[l].update(modos(l,q))
    exigir(destinos <= retenidas, "preferencia")
    return len(marcas), len(destinos), len(retenidas)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    fuentes()
    grupos = ((integral, ("integral",)), (potencias, ("ventana",)),
              (dispersion, ("producto exacto", "traslado")), (reparto, ("independencia",)),
              (fases, ("filtrado previo", "signo")), (simultaneo, ("vértice",)),
              (anexo, ("paso",)), (lista, ("lista común",)))
    if args.self_test:
        rechazadas = []
        for funcion, mutaciones in grupos:
            for error in mutaciones:
                try:
                    funcion(error)
                except Fallo as exc:
                    exigir(str(exc) == error, "mutación mal identificada")
                    rechazadas.append(error)
                else:
                    raise Fallo("mutación aceptada")
        print("VIOLATION:", ", ".join(rechazadas))
        return 10
    print("CONTROL_OK", *(funcion("") for funcion, _ in grupos))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
