"""Contrastes independientes de B-325. Las pruebas asintóticas están en informe.md."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod
import sys


class Fallo(Exception):
    """Diferencia entre dos cálculos o violación de una cota."""


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(*datos)


def partes(universo, tope):
    for j in range(tope + 1):
        for s in combinations(sorted(universo), j):
            yield frozenset(s)


def logaritmo(a, b):
    # -log(1-z), serie positiva y cota geométrica del resto.
    z = F(a-b, a)
    exigir(0 <= z < 1, "dominio")
    inferior = sum(z**i/i for i in range(1, 81))
    return inferior, inferior + z**81/(81*(1-z))


def escalas(completo, cambio=""):
    m, p, k = 10**6, 367850, 2600
    l, u = logaritmo(2, 1)
    e = sum(F(1, factorial(i)) for i in range(16))
    es = e + F(1, 15*factorial(15))
    exigir(p < m/es-20/l and m/e-20/u < p+1, "primer corte")
    exigir(2**19 < m*l < m*u < 2**20 and m/es-20 > p+9, "segundo corte")
    exigir(2**15 >= 8*k, "cola")
    for techo in (m, m-15):
        a, b = logaritmo(techo, p)
        a -= 6/(p*l)
        b += 6/(p*l)
        exigir(1+F(4, 10**5) < a < b < 1+F(11, 10**5), "masa")
        exigir(b*b < 26000*(a-1), "parámetro D")
    coste = 240*k*k*(150*(26000+8*k)**2)**k
    exigir(2**4000*coste < 2**(3*p-m) and 96*k*50**k < 2**p, "escala")
    b, t = 369, 125 if cambio == "recorte" else 115
    exigir(3*b-1000 < 110 < t < min(500-b, 490-b), "recorte")
    exigir(b+1000 < 3*490 and b+499 < 1000 and 2*499 < 1000, "cuarto")
    # En el anexo A se aprovecha el coeficiente de H/L. Cotas para L >= 2^2048.
    L = 2**2048
    a = 18 if cambio == "anchura" else 20
    bajo = a*e-6*es/(1-a*es/L)
    alto = (a+6)*es/(1-a*es/L)
    ancho = (3/e-1)/(2*(2048*l-1))+F(1, L)
    exigir(bajo > 0, "extremo inferior")
    razon = (1+alto/L)**2/bajo+8*ancho
    exigir(150*(razon*es)**2 < F(4, 5), "anchura")
    return 3*p-m-coste.bit_length()


def clases(completo, cambio=""):
    # En n=7 el tamaño de (3) es insuficiente. Proyección centrada de orden tres.
    primos = (2, 3, 5, 7)
    masa = sum(F(1, p) for p in primos)
    saldo = 1
    for j in (1, 2, 3):
        saldo = factorial(j)*sum(F(1, prod(s)) for s in combinations(primos, j))-j*saldo
    exigir(saldo == -F(47, 35), "saldo independiente", saldo)
    ps = primos[:3]
    celdas = {}
    for a in product(*(range(p) for p in ps)):
        t = sum(prod((x % p == z) - (0 if cambio == "centro" and p == 5 else F(1, p))
                     for p, z in zip(ps, a)) for x in range(1, 8))
        celdas[a] = (1+t/(masa-1))/prod(ps)
    for i, p in enumerate(ps):
        caras = defaultdict(F)
        for a, valor in celdas.items():
            caras[a[:i]+a[i+1:]] += valor
        exigir(set(caras.values()) == {F(p, prod(ps))}, "centrado", p)
    exigir(celdas[1, 0, 1] == -F(61, 1110), "celda negativa")
    return sum(v < 0 for v in celdas.values())


def operadores(completo, cambio=""):
    # Cada fila es una forma lineal sobre entradas arbitrarias, incluso incompatibles.
    # Se calcula U^{-1} por proyectores simultáneos de las sustituciones idempotentes.
    k, x = 4, 1
    primos = [p for p in range(5, 114) if all(p % d for d in range(2, isqrt(p)+1))]
    masa = sum(F(1, p) for p in primos)
    pi = {p: 1/(p*masa) for p in primos}
    h = masa**2/(masa-1)+8*k
    activos = (5, 7, 11, 113)

    @cache
    def peso(a, b):
        r = {p for p, z in a} | {p for y, p in b}
        return h**len(a)/(k**(len(a)+len(b)-len(r))*prod(r))

    @cache
    def cara(a, b):
        restos = dict(a)
        for y, p in b:
            if cambio == "repetido" and p not in dict(a):
                restos[p] = y % p
            if restos.setdefault(p, y % p) != y % p:
                return None
        return frozenset(z for z in a if z[0] not in {p for y, p in b})

    @cache
    def inversa(a):
        if cambio == "inversa":
            return {a: F(1)}
        fila = defaultdict(F)
        for d in partes(a, len(a)):
            factor = 1/(1-sum((pi[p] for p, z in d), F(0)))
            for t in partes(d, len(d)):
                if all(z == x % p for p, z in a-(d-t)):
                    fila[d-t] += factor*(-1)**len(t)
        return fila

    @cache
    def extension(a, p):
        if any(q == p and z != x % p for q, z in a):
            return {}
        g = inversa(a-{(p, x % p)})
        return {s: pi[p]*v for s, v in g.items()}

    def norma(fila, b):
        return sum(abs(v)*peso(s, b) for s, v in fila.items())

    vacia = frozenset()
    exigir(cara(vacia, ((6, 5), (36, 5))) == vacia and
           cara(vacia, ((6, 5), (8, 5))) is None, "repetición")
    # La suma por clase actúa en entradas coherentes. Se expanden las formas
    # a una base común en la que se observa siempre la clase de q.
    base = frozenset(((11, 1), (113, 1)))
    for q, p in product((5, 7), activos):
        f = defaultdict(F)
        for r in range(q):
            for a, signo in ((base | {(q, r)}, 1), (base, -1 if r == 0 else 0)):
                for s, v in extension(a, p).items():
                    if q in dict(s):
                        f[s] += signo*v
                    else:
                        for z in range(q):
                            f[s | {(q, z)}] += signo*v
        exigir(not any(f.values()), "coherencia de clases", p, q)

    total = distintos = 0
    sitios = (6, 8, 36)
    asignables = (0, *activos) if completo else (0, 5, 7)
    for asignacion in product(asignables, repeat=len(sitios)):
        b = tuple((y, q) for y, q in zip(sitios, asignacion) if q)
        for indices in partes(activos, k-1-len(b)):
            opciones = (sorted({x % p, 6 % p, 8 % p}) for p in sorted(indices))
            for valores in product(*opciones):
                a = frozenset(zip(sorted(indices), valores))
                total += 1
                suma = defaultdict(F)
                for p in primos:
                    for s, v in extension(a, p).items():
                        suma[s] += v
                exigir(suma[a] == 1 and not any(v for s, v in suma.items() if s != a),
                       "inversa", a)
                for p in (*activos, 13):
                    nuevo = b+((x, p),)
                    w = peso(a, nuevo)
                    exigir(norma(extension(a, p), b) <= 2*w, "norma J")
                    resto = defaultdict(F)
                    hijo = cara(a, nuevo)
                    if hijo is not None:
                        for s, v in extension(hijo, p).items():
                            resto[s] += v
                    for s, v in extension(a, p).items():
                        padre = cara(s, b)
                        if padre is not None:
                            resto[padre] -= v
                    error = norma(resto, b)
                    exigir(error <= F(12*k, 5)*w, "conmutador")
                    distintos += error > 0
    exigir(distintos > 0, "conmutación exacta inesperada")
    return total, distintos


def sitio(completo, cambio=""):
    # Ley finita auxiliar. Se cambia la tabla de momentos y se resuelve
    # sin ensamblar la matriz AB, examinando todos los átomos finales.
    k = 3 if completo else 2
    raro = 2147483647
    ps = (2, 3, 5, 7, 11, 13, raro) + ((17,) if completo else ())
    masa = sum(F(1, p) for p in ps)
    pi = {p: 1/(masa*p) for p in ps}
    h = 2*k
    pesos = {s: prod(set(ps)-s) for s in partes(ps, h+1)}
    z = [sum(v for s, v in pesos.items() if len(s) == i) for i in range(h+2)]
    inicial = final = 0
    filas = atomos = raros = 0
    sin_responsable = defaultdict(F)
    por_responsable = defaultdict(F)
    for p in ps:
        otros = set(ps)-{p}
        ley = {c: F(pesos[c | {p}], (h+1)*(len(c)+1)*z[len(c)+1])
               for c in partes(otros, h)}
        anterior = ley.copy()
        inicial += sum(ley.values())
        meta = {}
        for s in partes(otros, k):
            j = len(s)
            factor = prod(pi[q] for q in s)
            if cambio == "raro" and raro in s:
                factor = F(1)
            ajuste = pi[p]*factor*(-k)**j/10**8 if j else F(0)
            meta[s] = sum(v for c, v in anterior.items() if s <= c)+ajuste
            delta = meta[s]-sum(v for c, v in ley.items() if s <= c)
            d = k-j
            coef = {k+i: (-1)**i*comb(k+i-1, i)*comb(k+d, d-i) for i in range(d+1)}
            for i in range(d+1):
                exigir(sum(v*comb(r, i) for r, v in coef.items()) == int(i == 0),
                       "interpolación")
            den = {r: sum(pesos[frozenset(l)] for l in combinations(otros-s, r))
                   for r in coef}
            for c in ley:
                r = len(c-s)
                if r in coef:
                    signo = 1 if cambio == "signo" else (-1)**len(s-c)
                    ley[c] += delta*signo*coef[r]*pesos[c-s]/den[r]
        for s, v in meta.items():
            exigir(sum(w for c, w in ley.items() if s <= c) == v, "proyección")
            filas += 1
        for c, v in ley.items():
            exigir(v > 0 and 100*abs(v-anterior[c]) < anterior[c], "masa rara")
            atomos += 1
            raros += anterior[c] < F(1, 10**10)
        for q in partes(ps, k):
            sin_responsable[q] += sum(w for c, w in ley.items() if q <= c | {p})
            por_responsable[q] += meta[q-{p}]
        final += sum(ley.values())
    exigir(inicial == final == 1 and raros > 0, "masa total")
    exigir(por_responsable == sin_responsable, "olvido del responsable")
    return filas, atomos, raros


def energia(completo, cambio=""):
    n = 16001
    r = {19: 1, 23: 2}
    q = {29: 1, 31: 1, 37: 1, 41: 30, 43: 30, 47: 1148, 53: 1148}
    exigir(3**200 <= n**23 < 4**200, "umbral")
    caras = {p: [0]*p for p in r}
    cortes = total = cruces = triples = gasto = 0
    activos = {}
    for x in range(1, n+1):
        b = frozenset(p for p, a in q.items() if (x-a) % p == 0)
        d = len(b)
        a = sum((x-z) % p == 0 for p, z in r.items())
        gasto += max(0, d+a-1)
        if d > 3:
            cortes += 1
            continue
        cruces += a*d
        if d >= 2:
            activos[x] = b
            f = d*(d-1)
            total += f
            triples += a*f
            for p in r:
                caras[p][x % p] += f
    v = sum(p*sum(z*z for z in fila)-total**2 for p, fila in caras.items())
    s = sum(F(1, p) for p in r)
    exigir(cruces**2 <= gasto*(cruces+triples) and (triples-s*total)**2 <= s*v, "Cauchy")
    diagonal = comunes = distintos = retenidos = 0
    for x, y in product(activos, repeat=2):
        a, b = activos[x], activos[y]
        d, e, j = len(a), len(b), len(a & b)
        todos = d*(d-1)*e*(e-1)
        peso = sum(p*((x-y) % p == 0)-int(cambio != "nucleo") for p in r)
        if x == y:
            diagonal += peso*todos
            continue
        juntos = 4*j*(d-1)*(e-1)-2*j*(j-1)
        if completo:
            recuento = sum(bool(set(i) & set(l))
                           for i, l in product(permutations(a, 2), permutations(b, 2)))
            exigir(juntos == recuento, "parejas ordenadas")
        comunes += peso*juntos
        if j:
            retenidos += peso*(todos-juntos)
        if not (cambio == "retiro" and j):
            distintos += peso*(todos-juntos)
    exigir(v == diagonal+comunes+distintos, "núcleo")
    exigir(cortes and retenidos and distintos and comunes, "contraste")
    # Ensayo de la propuesta de muestreo, beta = 1/12.
    masa = sum(F(1, p) for p in q)
    buenas = [u for u in partes(q, len(q)) if 12*len(u) <= 8*len(q)
              and 12*sum(F(1, p) for p in u) <= 8*masa]
    for b in set(activos.values()):
        num = sum(11**(len(q)-len(u)) for u in buenas if len(b & u) == 2)
        exigir(8*num >= len(b)*(len(b)-1)*12**(len(q)-2), "muestreo")
    return cortes, diagonal, comunes, distintos, retenidos, v


def main():
    args = sys.argv[1:]
    if args == ["--self-test"]:
        negativos = ((clases, "centro", "centrado"), (operadores, "inversa", "inversa"),
                     (operadores, "repetido", "repetición"), (sitio, "raro", "masa rara"),
                     (sitio, "signo", "proyección"), (energia, "nucleo", "núcleo"),
                     (energia, "retiro", "núcleo"), (escalas, "recorte", "recorte"),
                     (escalas, "anchura", "anchura"))
        detectados = []
        for prueba, cambio, causa in negativos:
            try:
                prueba(False, cambio)
            except Fallo as error:
                if error.args[0] != causa:
                    raise RuntimeError("causa inesperada", cambio, error.args) from error
                detectados.append(cambio)
            else:
                raise RuntimeError("mutación aceptada", cambio)
        raise Fallo("rechazados", *detectados)
    exigir(args in ([], ["--completo"]), "opciones", args)
    pruebas = (clases, operadores, sitio, energia, escalas)
    print("CONTROL_OK", *(prueba(bool(args)) for prueba in pruebas))


if __name__ == "__main__":
    try:
        main()
    except Fallo as error:
        print("VIOLATION:", *error.args)
        raise SystemExit(10) from error
