#!/usr/bin/env python3
"""Comprobaciones independientes de B-362 y de los anexos A y B."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, lcm, prod


class Fallo(ValueError):
    """Una desigualdad o una identidad comprobada ha fallado."""


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def exponentes(fallo=""):
    a, b, r, eta = map(F, ("0.582", "0.5821", "0.7905", "0.0001"))
    k, t, d = 1-a, r-b, 2*r-1
    dos = 2*(2*k+eta)-a
    fuerza = dos-4*t
    peso = 1-r-t
    var = max(2*k, k+b)-1-2*t
    corte = F("0.02")
    malos = fuerza+2*corte
    retira = F("0.08" if fallo == "retirada" else "0.07")
    cola = F("0.064" if fallo == "sexta" else "0.066")
    altura = F("1.081" if fallo == "altura" else "1.08")
    resto = 2*k+b-2*a-2*t
    e9 = sum(F(1, factorial(j)) for j in range(10))
    u, v = map(F, ("0.367880", "0.367882"))
    margenes = (
        2*a-1, a-d, a-(r-a), b-d,
        dos-(k+eta+b-a+b), -F("0.4155")-var,
        F("0.4155")-2*corte-malos-retira, d-1+2*t+retira,
        corte-2*F("0.006")-peso-eta,
        -resto-2*cola-peso-eta, F("0.012")-2*peso,
        4*cola-fuerza, F("0.1644")-(2*b-1),
        2*a*F(999, 1000)-altura-F("0.1644")/2,
        u*e9-1, v-u, a*(1-v)-v,
        2-3*b, b-2*(2*b-1), d-(2*b-1),
        a+2*(1-b)-F("1.08"), 30*(1-b-F("0.4"))+a-F("1.08"),
        F("1.163")-F("1.08")-(2*b-1)/2-4*eta, 2*a-F("1.163"),
        F("0.2")-(2*b-1), 2*(1-b)-b,
        (1-b)-F("0.163")-(2*b-1), 2*(1-b)+a-F("1.163"),
        3*a-(1-a)-F("1.163"),
    )
    exigir(min(margenes) > 0, "margen insuficiente")
    exigir(d-(2*b-1) == 2*t < 1-b, "escala del grado")
    return len(margenes), *(str(margenes[i]) for i in (6, 7, 11, 13))


def listas(fallo=""):
    M, p = 190, 29
    vecinos = (17, 19, 23, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
    R = range(1, p)
    # Primero por diferencias enteras, luego directamente por testigos m.
    testigos = {q: {z % p: z//q for z in range(1-M, M) if z and not z % q}
                for q in vecinos}
    K = (M-1)//min(vecinos)
    g = Counter(m*q % p for q in vecinos for m in range(-K, K+1) if m)
    filas = {d: {q for q in vecinos if d in testigos[q]} for d in R}
    for d in R:
        exigir(len(filas[d]) <= g[d], "mayorante del segundo momento")
        for j in range(1, K+2):
            corta = {q for q in filas[d] if abs(q*testigos[q][d])*j < M}
            exigir((len(corta)-1)*p*j <= 2*M, "longitud de una lista")
    energia = sum(z*z for z in g.values())
    directa = 0
    for q, r in product(vecinos, repeat=2):
        for m in range(-K, K+1):
            if m:
                v = (m*q*pow(r, -1, p)) % p
                directa += int(min(v, p-v) <= K)
    exigir(energia == directa, "colisiones del segundo momento")
    ramas = [0, 0]
    direcciones = {}
    for d, e in product(R, repeat=2):
        razon = d*pow(e, -1, p) % p
        if razon not in direcciones:
            direcciones[razon] = min(
                (max(abs(u), abs(v)), u, v)
                for u in range(1, p) for v in range(1-p, p)
                if (v-razon*u) % p == 0)
        h, u, v = direcciones[razon]
        exigir(gcd(u, v) == 1, "pendiente no primitiva")
        for q in filas[d] & filas[e]:
            i, j = testigos[q][d], testigos[q][e]
            det = v*j-u*i
            exigir(h <= K and det % p == 0, "cociente incompatible")
            ramas[bool(det)] += 1
            if det:
                exigir(abs(det) <= 2*h*K, "determinante transversal")
            else:
                z = q*(i//v)
                div = u if fallo == "cociente" else v
                exigir(z*div % p == d and z*u == q*j and abs(z)*h < M,
                       "división en la lista corta")
    exigir(min(ramas) > 0, "rama sin ensayar")
    # Distribución exacta por intersecciones, sin recorrer todas las sextuplas.
    masa = {frozenset(R): 1}
    W = sum(vecinos)
    for _ in range(6):
        nuevo = Counter()
        for A, c in masa.items():
            for q in vecinos:
                nuevo[A.intersection(testigos[q])] += c*q
        masa = nuevo
    mala = sum(c for A, c in masa.items() if A)
    union = sum(sum(filas[d])**6 for d in R)
    exigir(sum(masa.values()) == W**6 and 0 < mala < union < W**6//2,
           "riesgo de las seis lecturas")
    exigir(union == sum(len(A)*c for A, c in masa.items()), "sexto momento")
    total = (p+W)**6
    inicio = sum(W**i*p*(p+W)**(5-i) for i in range(6))
    prob = F(inicio, total-(0 if fallo == "reinicio" else mala))
    exigir(prob*total == inicio+mala*prob and prob <= F(12*p, W),
           "reinicio o primer suceso")
    # Parejas de vecinos con un bloque válido por repetición. Se recorren
    # también las asignaciones de sus dos clases que no admiten solución.
    candidatos = {}
    for q in vecinos:
        for i in range(q):
            candidatos[q, i] = {x % p for x in range(i or q, M+1, q)}
    ensayos = aciertos = 0
    for q, r in combinations(vecinos, 2):
        if testigos[q].keys() & testigos[r].keys():
            continue
        for i, j in product(range(q), range(r)):
            n = len(candidatos[q, i] & candidatos[r, j])
            exigir(n <= 1, "dos clases compatibles")
            ensayos += 1
            aciertos += n
    exigir(0 < aciertos < ensayos, "faltan fronteras de existencia")
    return tuple(ramas), energia, mala, union, str(prob), aciertos, ensayos


def arcos(fallo=""):
    # Una sola variable. Integración por barrido en todos los extremos.
    R, H = 180, 7
    M, p = R*H, 37
    A = (41, 43, 47, 53, 59, 61)
    exigir(all(any(z % p == 1 for z in range(q, M, q)) or
               any(-z % p == 1 for z in range(q, M, q)) for q in A),
           "J no corresponde a la diferencia uno")
    pasos = {s: q for q in (p, *A) for s in range(R, 2*R) if not s % q}
    den = lcm(100*M, *(s*H for s in pasos))
    extremos = defaultdict(list)
    for s, q in pasos.items():
        for i in range(s+1):
            centro = i*(den//s)
            for reducido, radio in ((0, den//(H*s)), (1, den//(100*M))):
                if reducido and gcd(i, s) != 1:
                    continue
                extremos[max(0, centro-radio)].append((reducido, q, 1))
                extremos[min(den, centro+radio)].append((reducido, q, -1))
    coef = {s: p*q for s, q in pasos.items() if q != p}
    media = F(2*sum(coef.values()), H)
    estados = [Counter(), Counter()]
    z1 = z2 = perdida = riesgo = masa = previo = 0
    for punto, eventos in sorted(extremos.items()):
        ancho = punto-previo
        B, activas = estados
        z = sum(p*q*B[q] for q in A)
        exigir(all(0 <= activas[q] <= min(1, B[q]) for q in (p, *A)),
               "arco reducido fuera del mayorante")
        z1 += ancho*z
        z2 += ancho*z*z
        peso = ancho*activas[p]*sum(p*q*activas[q] for q in A)
        masa += peso
        if 10*(z-media) > R*R:
            perdida += peso
            riesgo += ancho
        for j, q, signo in eventos:
            estados[j][q] += signo
        previo = punto
    # Segunda vía. Las diferencias de centros son múltiplos de g/(s*t).
    varianza = F(0)
    for s, t in product(coef, repeat=2):
        g = gcd(s, t)
        paso = H*g
        inter = sum(max(0, min(2*s, 2*t, s+t-abs(j)*paso))
                    for j in range(-(s+t)//paso, (s+t)//paso+1))
        cov = F(g*inter, H*s*t)-F(4, H*H)
        cota = 1 if fallo == "malla" else g
        exigir(abs(cov)*H*max(s, t) <= 4*cota, "covarianza de la malla")
        varianza += coef[s]*coef[t]*cov
    exigir(F(z1, den) == media and F(z2, den)-media**2 == varianza,
           "integración del arco")
    exigir(F(riesgo, den)*R**4 <= 100*varianza, "Chebyshev")
    estimada = F(masa*riesgo, den) if fallo == "independencia" else perdida
    exigir(0 < perdida < masa and perdida <= riesgo*p*sum(A) and
           estimada == perdida, "retirada sin condicionar")
    return len(pasos), str(F(varianza, R**4)), str(F(perdida, masa))


def cerrar(S, sitios, umbral=2):
    visto = set(S)
    while True:
        n = len(visto)
        for x in sitios:
            if len(x & visto) >= umbral:
                visto.update(x)
        if n == len(visto):
            return frozenset(visto)


def componentes(S, sitios, V, B, fallo):
    partes = {v: {v} for v in V-S}
    for x in sitios:
        if len(x & S) == 1 and fallo != "fusión":
            union = set().union(*(partes[v] for v in x-S))
            for v in union:
                partes[v] = union
    return {v: B if v in S else min(B, len(partes[v])) for v in V}


def propagacion(fallo=""):
    fano = {frozenset((i, j, i ^ j)) for i, j in combinations(range(1, 8), 2)}
    for x, y in combinations(fano, 2):
        exigir(len(cerrar(x | y, fano, 3)) == 5 and len(cerrar(x | y, fano)) == 7,
               "dos cierres diferentes")
    rejilla = {frozenset(range(i, i+4)) for i in (0, 4, 8)}
    rejilla.update(frozenset(range(i, 12, 4)) for i in range(4))
    total = pequenos = grandes = 0
    for sitios in (fano, rejilla):
        V = frozenset().union(*sitios)
        k = min(sum(v in x for x in sitios) for v in V)
        L = min(map(len, sitios))
        B = k*L
        cola = [frozenset()]
        vistos = set(cola)
        for S in cola:
            if S == V:
                continue
            exigir(len(V-S) >= 1+k*(L-2), "distancia entre dos columnas")
            b = componentes(S, sitios, V, B, fallo)
            mayor = max(b[v] for v in V-S)
            dobles = set()
            for q in V-S:
                T = cerrar(S | {q}, sitios)
                if T not in vistos:
                    vistos.add(T)
                    cola.append(T)
                c = componentes(T, sitios, V, B, fallo)
                exigir(all(c[v] >= b[v] for v in V), "potencial decreciente")
                exigir(len(T-S) >= b[q], "componente sin propagar")
                dobles.update((v, q) for v in V-S if c[v] >= 2*b[v])
                total += 1
            if mayor*2 >= B:
                grandes += 1
                continue
            pequenos += 1
            contados = set()
            for x in sitios:
                Y = x-S
                pares = {(v, q) for v, q in dobles if v != q and v in Y and q in Y}
                exigir(12*len(pares) >= L*len(Y), "faltan duplicaciones en un sitio")
                exigir(not (pares & contados), "pareja repetida")
                contados.update(pares)
            exigir(12*len(contados) >= B*len(V-S), "ganancia total insuficiente")
    exigir(pequenos and grandes, "falta un caso de componentes")
    return total, pequenos, grandes


def determinante(A):
    if not A:
        return 1
    return sum((-1)**i*v*determinante([r[:i]+r[i+1:] for r in A[1:]])
               for i, v in enumerate(A[0]) if v)


def prefijos(fallo=""):
    # El representante de 3 es la fila dependiente x = (4y+z)/5.
    sitios = [(1, 4, 5), (2, 4, 6), (1, 2, 3), (3, 4, 7),
              (3, 5, 6), (1, 6, 7), (2, 5, 7)]
    primos = (0, 2, 3, 5, 7, 11, 13, 17)
    P = prod(primos[1:])//5
    a = 1 if fallo == "potencia" else 5
    filas = [(1, 0, 0, 0, 0, 0), (1, 5, 0, 0, 0, 0),
             (1, 1, 0, 0, 0, 0), (1, 1, a, 0, 0, 0),
             (1, 1, 0, a, 0, 0), (0, 0, 0, 0, 1, 0),
             (0, 0, 0, 0, 0, 1)]
    A = [(1, *(P*v for v in r), P*sum((i+1)*v for i, v in enumerate(r)))
         for r in filas]
    exigir(all(5*c == 4*y+z for y, z, c in zip(*A[:3])) and
           (A[2][2]-A[0][2]) % 5, "la dependencia debe tener denominador cinco")
    # Se propaga desde 1,2,4. Las dos primeras filas representan esas semillas.
    reps = {1: 0, 2: 1, 4: 0}
    for i in (2, 0, 1, 3, 4, 5, 6):
        exigir(len(reps.keys() & set(sitios[i])) >= 2, "faltan representantes")
        for p in sitios[i]:
            reps.setdefault(p, i)
    orden = (0, 1, 3, 4, 5, 6)
    vistos = repetida = 0
    restas_validas = True
    for j in range(2, 7):
        pagos = defaultdict(list)
        for pos, i in enumerate(orden[:j]):
            if pos >= 2:
                for p in sitios[i][:2]:
                    exigir(reps[p] < i, "representante posterior a la fila")
                    pagos[p].append(pos)
        precio = prod(primos[p]**len(I) for p, I in pagos.items())
        for J in combinations(range(len(A[0])), j):
            menor = [[A[i][c] for c in J] for i in orden[:j]]
            delta = determinante(menor)
            if delta == 0:
                continue
            exigir(delta % precio == 0, "falta una potencia en el prefijo")
            for p, I in pagos.items():
                nuevo = [f[:] for f in menor]
                for pos in reversed(I):
                    nuevo[pos] = [x-A[reps[p]][c] for x, c in zip(nuevo[pos], J)]
                restas_validas &= (determinante(nuevo) == delta and
                                   all(x % primos[p] == 0 for pos in I for x in nuevo[pos]))
            vistos += 1
            repetida += int(len(pagos[3]) == 2)
    exigir(restas_validas, "restar la fila entera restringida")
    exigir(vistos > repetida > 0, "menores sin el representante dependiente")
    return vistos, repetida


def parejas(fallo=""):
    # En §8 el tercer cambio pierde la arista que tocaba a 13.
    for q, esperados in ((13, [{1}, {40}, set()]), (17, [{1}, {18}, set()])):
        for z, esperado in zip((1, 7, 6), esperados):
            X = {x for x in range(1, 101, q) if x % 11 == z}
            exigir(X == esperado, "cambio de la terna inicial")
    P, Q, J = (37, 41, 43, 47), (59, 67, 73, 97), (4, 5, 6)
    rho = sum(F(len(J), len(P)*(p-1)) for p in P)
    n, k = 5, 2
    pi = comb(n, k)*rho**k*(1-rho)**(n-k)
    razones = []
    for q, r in combinations(Q, 2):
        ley = defaultdict(F)
        for p in P:
            A = {m*q % p for m in J}
            B = {m*r % p for m in J}
            for d in range(1, p):
                ley[d in A, d in B] += F(1, len(P)*(p-1))
        beta = ley[True, True]
        exigir(beta == sum(F(1, len(P)*(p-1))
                           for p, m, l in product(P, J, J) if (m*q-l*r) % p == 0),
               "coincidencias de dos hojas")
        if fallo == "correlación":
            beta = rho**2
        conjunta = sum(prod(ley[par] for par in secuencia)
                       for secuencia in product(ley, repeat=n)
                       if tuple(map(sum, zip(*secuencia))) == (k, k))
        cuenta = sum(comb(n, k)*comb(k, h)*comb(n-k, k-h)*beta**h *
                     (rho-beta)**(2*(k-h))*(1-2*rho+beta)**(n-2*k+h)
                     for h in range(k+1))
        zeta = max(1, beta/rho**2)
        cota = (1+beta/(1-rho)**2)**n*(1+(zeta-1)*F(k, n))**k/(1-rho)**(2*k)
        exigir(cuenta == conjunta and conjunta <= pi**2*cota, "ley de dos hojas")
        razones.append(beta/rho**2)
    exigir(min(razones) == 0 and max(razones) > 2, "falta contraste")
    return len(razones), str(max(razones))


def ejemplo(fallo=""):
    M = 1200
    P, Q = (37, 41, 43, 47), (59, 67, 73, 97)
    residuos = (32, 8, 10, 15)
    vecinos = {q: [(p, m) for p, d in zip(P, residuos) for m in (4, 5, 6)
                   if q*m % p == d] for q in Q}
    exigir(all(len(V) == len({m for _, m in V}) == 2 for V in vecinos.values()),
           "marcas de las hojas")
    exigir(all(sum(p == i for V in vecinos.values() for i, _ in V) == 2 for p in P),
           "grado de los centros")
    # Una segunda coordenada constante en cada centro, compatible en cada q.
    interceptos = dict(zip(P, (0, -23 if fallo == "recta" else -24, -201, 73)))
    comunes = Counter()
    for q, V in vecinos.items():
        a, b = sorted(p for p, _ in V)
        exigir((interceptos[a]-interceptos[b]) % q == 0, "rectas incompatibles")
        comunes[a, b] += 1
    exigir(max(comunes.values()) == 1 and len(set(interceptos.values())) == len(P)
           and max(interceptos.values())-min(interceptos.values()) < Q[0]*Q[1],
           "vecinas comunes de rectas paralelas")
    posibilidades = []
    for factores in product((1, 2), repeat=len(P)):
        f = dict(zip(P, factores))
        clases = {p: (1+f[p]*d) % p for p, d in zip(P, residuos)}
        if fallo == "alternativa" and f[37] == 2:
            clases[37] = (clases[37]+1) % 37
        for q, V in vecinos.items():
            for p, m in V:
                X = [x for x in range(1, M+1, q) if x % p == clases[p]]
                exigir(X == [1+f[p]*m*q], "se pierde una arista prescrita")
        posibilidades.append(clases)
    for p in P:
        proyecciones = {tuple(C[i] for i in P if i != p) for C in posibilidades}
        exigir(len(proyecciones)*2 == len(posibilidades), "un centro deducible")
    return len(posibilidades), sum(map(len, vecinos.values()))


def polinomios(fallo=""):
    p, K = 1009, 1000
    M = p*K
    H = 31*M//10
    exigir(H**25 >= M**27, "altura de la prueba de interpolación")
    indices = [i for i in range(K) if i % 5 != 3]
    mayor = F()
    for d in range(2, 12):
        # Cualquier denominador de Lagrange del bloque sirve.
        j = min(range(len(indices)-d), key=lambda i: indices[i+d]-indices[i])
        corto = indices[j:j+d+1]
        exigir(corto[-1]-corto[0] <= 2*d, "bloque de índices breve")
        for t in corto:
            div = prod(t-v for v in corto if v != t)
            exigir(factorial(2*d) % div == 0, "denominador sin limpiar")
        paso = (len(indices)-1)//d
        amplio = indices[::paso][:d+1]
        suma = sum(F(1, abs(prod(t-v for v in amplio if v != t))) for t in amplio)
        cota = F(2**d, factorial(d)*paso**d)
        exigir(suma <= cota, "separación de nodos")
        pago = 1 if fallo == "módulo" else p
        razon = F(H*factorial(2*d), pago)*cota
        exigir(razon < 1, "falta divisibilidad por el paso primo")
        mayor = max(mayor, razon)
    ensayos = 0
    for s, m in product(range(2, 7), range(1, 6)):
        g = s*m
        # Entre los primeros i solo puede haber etiquetas de un mismo sitio.
        directa = (1+sum(F(s*comb(m, i), comb(g, i)) for i in range(1, m+1)))/(g+1)
        cuenta = F(1, g+1)+F(g, (g+1)*(g-m+1))
        exigir(directa == cuenta <= F(3, g), "muestra para una fila afín")
        ensayos += 1
    return str(mayor), ensayos


def denominadores(fallo=""):
    # Dos clases ausentes para primos distintos. En cada primo se permite
    # escoger de nuevo los d+1 nodos que acotan la valuación del denominador.
    K = 1800
    S = [t for t in range(K) if t % 5 != 3 and t % 29 != 8]
    s = len(S)
    exigir(4*s >= 3*K, "densidad insuficiente")
    primos = [l for l in range(2, K+1) if all(l % i for i in range(2, l) if i*i <= l)]
    selecciones = clases_fuera = niveles = 0
    for d in (3, 10, 17):
        for l in primos:
            clases = defaultdict(list)
            for t in S:
                clases[t % l].append(t)
            if l > 4*d:
                exigir(len(clases) > d, "primo sin suficientes clases")
                continue
            grandes = [c for c in clases.values() if 2*l*len(c) >= s]
            r = len(grandes)
            w = sum((F(len(c), s)-F(1, l))**2 for c in clases.values())
            w += F(l-len(clases), l*l)
            exigir(16*r >= 3*l and 0 <= F(1, r)-F(1, l) <= w*F(64, 3),
                   "coste de las clases pequeñas")
            clases_fuera += l-r
            H = 1
            while l**(H+1) <= K:
                H += 1
            def cifras(t):
                return tuple(t//l**i % l for i in range(H))
            T = []
            for j, C in enumerate(grandes):
                n = len(C)
                a = (d+1)//r + (j < (d+1) % r)
                exigir(a <= n and a*l <= 12*d, "cuota demasiado grande")
                C.sort(key=cifras)
                indices = [i if fallo == "reparto" else i*n//a for i in range(a)]
                elegidos = [C[i] for i in indices]
                for h in range(2, H+1):
                    todos = Counter(t % l**h for t in C)
                    sub = Counter(t % l**h for t in elegidos)
                    exigir(all((v-1)*n <= a*todos[z] for z, v in sub.items()),
                           "concentración en potencias altas")
                    niveles += 1
                T.extend(elegidos)
            exigir(len(set(T)) == d+1, "nodos repetidos")
            cota = F(d+1, r) + 32*d*(F(1, l*(l-1))+F(H, K))
            for t in T:
                z = prod(abs(t-u) for u in T if u != t)
                v = 0
                while z % l == 0:
                    z //= l
                    v += 1
                directa = sum(1 for h in range(1, H+1) for u in T
                              if u != t and (t-u) % l**h == 0)
                exigir(directa == v <= cota, "valuación del denominador")
            selecciones += 1
    exigir(clases_fuera and niveles, "faltan clases pequeñas o potencias")
    return s, selecciones, clases_fuera, niveles


def proyecciones(fallo=""):
    J = 2
    s = 9
    Z = [(t, t % 3, int(t == 3)) for t in range(s)]

    def medir(filas):
        def fuera(i, j, k):
            return any((j-i)*(c-a) != (k-i)*(b-a)
                       for a, b, c in zip(filas[i], filas[j], filas[k]))
        error = min(sum(fuera(i, j, k) for k in range(s))
                    for i, j in combinations(range(s), 2))
        rotas = {T for T in combinations(range(s), 3) if fuera(*T)}
        exigir(s*(s-1)*error <= 6*len(rotas) <= 6*comb(s-1, 2)*error,
               "desacuerdos de interpolación afín")
        return error, rotas

    e, ternas = medir(Z)
    suma = n = 0
    cuentas = Counter()
    for coef in product(range(-J, J+1), repeat=3):
        if fallo == "proyección":
            coef = (coef[0], 0, 0)
        z = [(sum(a*b for a, b in zip(coef, r)),) for r in Z]
        escalar, T = medir(z)
        exigir(T <= ternas, "terna afín perdida al proyectar")
        cuentas.update(T)
        n += 1
        suma += escalar
    exigir(all(cuentas[T]*(2*J+1) >= 2*J*n for T in ternas)
           and 3*suma*(2*J+1) >= n*2*J*e, "cancelación de una proyección")
    return e, len(ternas), str(F(suma, n))


def principal():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--self-test", action="store_true")
    opciones = args.parse_args()
    grupos = ((exponentes, ("retirada", "sexta", "altura")),
              (listas, ("cociente", "reinicio")), (arcos, ("malla", "independencia")),
              (propagacion, ("fusión",)), (prefijos, ("potencia",)),
              (parejas, ("correlación",)), (ejemplo, ("alternativa", "recta")),
              (polinomios, ("módulo",)), (denominadores, ("reparto",)),
              (proyecciones, ("proyección",)))
    if opciones.self_test:
        detectados = []
        for funcion, nombres in grupos:
            for nombre in nombres:
                try:
                    funcion(nombre)
                except Fallo:
                    detectados.append(nombre)
                else:
                    raise RuntimeError(f"No se detectó la alteración de {nombre}")
        print("VIOLATION:", ", ".join(detectados))
        return 10
    print("CONTROL_OK", *(funcion() for funcion, _ in grupos))
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
