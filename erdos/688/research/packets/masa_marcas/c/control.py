"""B-385 C. Controles de los márgenes y de la reparación de filas."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import factorial
import sys


def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)


def margenes():
    # Unidades de diezmilésima en el exponente.
    p, pmax, q, r, h, eta = 3680, 3690, 4930, 4975, 560, 20
    cola = h - (3*pmax-10000)//2
    grado = 2*h + (10000-2*p)
    vecino = r - h - grado
    datos = (cola-eta, 10000-2*r-2*eta, 10000-r-q-2*eta,
             vecino, vecino-eta-h, 60*vecino-10000-r,
             10000-r-h-2*eta)
    exigir(datos == (5,10,55,655,75,24325,4425), "márgenes")
    return datos


def grafo():
    # Suma exacta de las probabilidades de emparejamientos de dos aristas.
    pesos = [Fraction(j, 40) for j in range(1,8)]
    aristas = [(a,b) for a,b in combinations(range(7),2)
               if (a+2*b)%3 != 0]
    media = sum(pesos[a]*pesos[b] for a,b in aristas)
    coste = sum(pesos[a]*pesos[b]*pesos[c]*pesos[d]
                for (a,b),(c,d) in combinations(aristas,2)
                if len({a,b,c,d}) == 4)
    probabilidad = Fraction(0)
    for mascara in range(1 << 7):
        activos = {i for i in range(7) if mascara >> i & 1}
        masa = Fraction(1)
        for i,peso in enumerate(pesos):
            masa *= peso if i in activos else 1-peso
        vivas = [(a,b) for a,b in aristas if {a,b} <= activos]
        if any(len({a,b,c,d}) == 4 for (a,b),(c,d) in combinations(vivas,2)):
            probabilidad += masa
    exigir(0 < probabilidad <= coste <= media**2/factorial(2),
           "colas por emparejamientos")
    return probabilidad


def ocupacion():
    probabilidades = [Fraction(1, j) for j in (3, 5, 6, 8, 11)]
    for i in range(13):
        z = Fraction(i, 12)
        def g(k):
            return k*z**(k-1) if k else Fraction(0)
        exacto = suma = Fraction(0)
        for mascara in range(1 << len(probabilidades)):
            masa = Fraction(1)
            for j, p in enumerate(probabilidades):
                masa *= p if mascara >> j & 1 else 1-p
            exacto += masa*g(mascara.bit_count())
        for j, p in enumerate(probabilidades):
            termino = p
            for k, q in enumerate(probabilidades):
                if k != j:
                    termino *= 1-(1-z)*q
            suma += termino
        exigir(exacto == suma, "cuenta de visitas en la activación")
        exigir(all(abs(g(k+1)-g(k)) <= 1 for k in range(100)), "retiro en (C6)")


def prueba(colision, alterar):
    n, centro = 21000, 10500
    P, T, S = (101,103,107,109), (113,127), (131,137,139,149)
    V = P+T
    todos = V+S
    I = range(1,n+1)
    X = {v: {x for x in I if (x-centro)%v == 0} for v in todos}
    d = Counter(x for p in P for x in X[p])
    D = Counter(x for v in V for x in X[v])
    a = sum(Fraction(1,p) for p in P)
    c = sum(Fraction(1,v) for v in V)
    F = {x: Fraction(D[x]-1,1)/c for x in I if D[x] >= 2}
    for v in V:
        suma = sum(F.get(x, 0) for x in X[v])
        exigir(c*suma == sum(len(X[v]&X[w]) for w in V if w!=v),
               "proyección en la distinguida")
    for q in T:
        precios, bajos = Counter(), Counter()
        for x in I:
            precios[x%q] += int(d[x] > 0)
            bajos[x%q] += d[x] if d[x] <= 3 else 0
        lista = [z for z in range(q) if 20*q*bajos[z] <= a*n]
        exigir(lista == [centro%q] and precios[centro%q] == min(precios.values()),
               "listas o mínimos auténticos")

    # Con conflicto se comprueba la cancelación antes de reparar.
    Y = {r: {centro} for r in S}
    if colision:
        Y[S[-1]].add(centro+P[0]*P[1])
    pares = list(combinations(todos,2))
    def celdas(v):
        return X[v] if v in V else Y[v]
    borrar = {r: set() for r in S}
    for u,v,w in combinations(todos,3):
        comunes = celdas(u) & celdas(v) & celdas(w)
        if len(comunes) >= 2:
            for r in {u,v,w} & set(S):
                borrar[r].update(comunes)
    exigir(sum(map(len,borrar.values())) == 2*int(colision), "ternas a cancelar")
    for r in S:
        Y[r] -= borrar[r]

    libres = iter(x for x in I if D[x] == 0)
    exclusivos = {v: iter(sorted(x for x in X[v] if D[x] == 1)) for v in V}
    for v in V:
        for r in S:
            faltan = n//(v*r) - len(X[v]&Y[r])
            exigir(faltan >= 0, "exceso de pareja")
            for _ in range(faltan):
                Y[r].add(next(exclusivos[v]))
    for r,s in combinations(S,2):
        faltan = n//(r*s) - len(Y[r]&Y[s])
        exigir(faltan >= 0, "exceso entre filas")
        for _ in range(faltan):
            if alterar and colision and r == S[0] and s == S[-1]:
                continue
            x = next(libres)
            Y[r].add(x)
            Y[s].add(x)
    for r in S:
        while len(Y[r]) < len(X[r]):
            Y[r].add(next(libres))
        entrada = sorted(Y[r]-X[r])
        salida = sorted(X[r]-Y[r])
        exigir(len(entrada) == len(salida), "longitud de fila")
        nombres = [x%r for x in I]
        previas = Counter(nombres)
        for i,j in zip(entrada,salida):
            nombres[i-1], nombres[j-1] = nombres[j-1], nombres[i-1]
        exigir(Counter(nombres)==previas and
               {x for x in I if nombres[x-1] == centro%r}==Y[r],
               "tamaños y biyección")
    for v,w in pares:
        if w in S:
            exigir(len(celdas(v)&celdas(w)) == n//(v*w), "pareja sin reparar")
    for u,v,w in combinations(todos,3):
        exigir(len(celdas(u)&celdas(v)&celdas(w)) <= 1, "terna repetida")
    for r in S:
        exigir(sum(d[x] for x in Y[r]) == 4, "masa de visitas")
    return sum(d[x] for r in S for x in Y[r] if d[x]<=3)


if __name__ == "__main__":
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    ocupacion()
    cifras = margenes()
    probabilidad = grafo()
    visitas = [prueba(c, "--self-test" in sys.argv) for c in (False,True)]
    exigir(visitas == [0,4], "visitas de grado bajo")
    print("CONTROL_OK", cifras, "emparejamientos", probabilidad, "visitas", visitas)
