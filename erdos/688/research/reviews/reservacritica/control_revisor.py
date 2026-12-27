"""R147. Caso finito con una pareja auxiliar y otra arista de su mismo color."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(n):
    tabla = bytearray([1]) * (n + 1)
    tabla[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if tabla[p]:
            tabla[p*p::p] = bytes((n - p*p)//p + 1)
    return {i for i, b in enumerate(tabla) if b}


def clase(t, q, lo, hi):
    return range(lo + (t-lo) % q, hi+1, q)


X = (-349241, -349211, -349187, -349121, -349529)
Y = (2018, 2048, 2036, 2102, 1814)
ACTIVOS = set(X + Y)


def optimos(n, H, P):
    # Un color alto separa paridades. Se enumeran todas las diferencias posibles.
    aristas = {(min(u, v), max(u, v), abs(v-u))
               for u in H if u % 2 == 0 for v in H if abs(v-u) in P}
    ciclos = {(x, y, y-x) for i in [0, 2]
              for x, y in product(X[i:i+2], Y[i:i+2])}
    propia = (X[4], Y[4], 351343)
    extra = (X[0], Y[3], 351343)
    exigir(aristas == ciclos | {propia, extra}, "grafo", n)
    # Enumerar sin asumir una fórmula para el número de parejas.
    mejor = ()
    for k in range(1, len(aristas)+1):
        for lote in combinations(sorted(aristas), k):
            if (len({v for x, y, p in lote for v in (x, y)}) == 2*k
                    and len({p for x, y, p in lote}) == k):
                mejor = lote
    exigir(len(mejor) == 4, "máximo entero", n)

    # Construir las clases altas y sumar créditos en [1,n] desde cero.
    D = n//2

    def comprobar_asignacion(pesos, escala):
        usados = Counter()
        credito = Counter()

        def colocar(p, t, peso):
            usados[p] += peso
            for i in clase(t+D, p, 1, n):
                if i-D in H:
                    credito[i-D] += peso

        for (x, y, p), peso in pesos:
            exigir(y-x == p, "color", x, y, p)
            colocar(p, x, peso)
        faltas = iter([t for t in sorted(H) for _ in range(escala-credito[t])])
        for p in sorted(P):
            for _ in range(escala-usados[p]):
                colocar(p, next(faltas), 1)
        exigir(set(usados) == P and set(usados.values()) == {escala}, "presupuesto")
        return sum(min(escala, credito[t]) for t in H)

    F2 = comprobar_asignacion([(e, 1) for e in ciclos]+[(propia, 2)], 2)
    I = comprobar_asignacion([(e, 1) for e in mejor], 1)
    exigir(F2 == 2*len(H) and I == len(H)-1 == len(P)+len(mejor), "óptimos", F2, I)
    return F2//2, I


def ensayo(n, y, trampa):
    D = n//2
    lo, hi = 1-D, n-D
    w = 160  # Parámetro de ensayo. No se usa la fórmula asintótica.
    prim = primos(n)
    P = {q for q in prim if 2*q > n}
    R = {q for q in prim if n+4*w < 4*q and 2*q < n-60*w}
    C = R | {-q for q in R}
    exigir(all(10*w <= 2*x+n <= 30*w and x%2 for x in X), "X")
    exigir(all(5*w <= t <= 15*w and t%2 == 0 for t in Y), "Y")
    bajos = prim - P - {2}
    clases = {}
    vivos = set(range(lo, hi+1))
    for p in bajos - R:
        if p > y:
            clases[p] = next(j for j in range(17) if all((t-j)%p for t in ACTIVOS))
            vivos.difference_update(clase(clases[p], p, lo, hi))
    B = vivos - C - ACTIVOS
    completos = {q for q in R if q in vivos and -q in vivos}
    exigir(0 not in vivos and ACTIVOS <= vivos, "ordinarios")
    exigir((hi in B) == (n == 700701) and (lo in B) == (n != 700701), "fronteras", n)
    r = min(q for q in completos if 28*n < 100*q < 29*n)
    s = min(q for q in completos if 40*n < 100*q < 41*n)
    libres = sorted(completos-{r, s}, reverse=True)
    especiales = set()
    borrados = set()
    repetidos = 0
    testigo = None
    for t in sorted(B):
        repetidos += int(t in borrados)
        for i in range(len(libres)-1, -1, -1):
            q = libres[i]
            toca = set(clase(t, q, lo, hi))
            vedados = (toca & C) | (toca & ACTIVOS)
            if vedados:
                # En el negativo se tolera una única colisión en el tercer salto.
                u = min(vedados)
                if testigo or len(vedados) != 1 or abs(u) not in completos or abs(t-u) != 3*q:
                    continue
                testigo = (t, q, u)
                if not trampa:
                    continue
            clases[q] = t % q
            borrados.update(toca)
            especiales.add(libres.pop(i))
            break
        else:
            exigir(False, "reserva agotada", n, t)
    exigir(len(especiales) == len(B) and B <= borrados, "limpieza")
    exigir(repetidos and testigo, "faltan casos adversos")
    h = len(P)+5
    f = h-len(ACTIVOS)-2*len(especiales)
    impar = f%2
    k = (f-3*impar)//2
    exigir(0 <= k <= len(libres), "ajuste", f)
    soltar = set(libres[:k])
    if impar:
        soltar.update((r, s))
    for q in R-especiales:
        clases[q] = int(q in soltar)
    if impar:
        clases[r] = s % r
    previsto = ACTIVOS | especiales | soltar | {-q for q in especiales | soltar}
    if impar:
        previsto.remove(s)
    exigir(len(previsto) == h, "cardinal")
    # Rehacer las clases en posiciones originales. Cada cambio al descender en
    # el corte real equivale a añadir un primo que estaba excluido por igualdad.
    exigir(set(clases) == {p for p in bajos if p > y}, "dominio")
    cubierto = bytearray(n+1)
    for p, d in clases.items():
        primer = (D+d) % p or p
        cubierto[primer::p] = bytes([1]) * (1+(n-primer)//p)
    H = {i for i in range(1, n+1) if not cubierto[i]}
    original = {D+t for t in previsto}
    exigir(H == original, "lista con tercer salto", n, testigo, sorted(i-D for i in H^original)[:5])
    for p in sorted(bajos - clases.keys(), reverse=True):
        exigir(all(gcd(i-D, p) == 1 for i in H), "coprimalidad", p)
        H.difference_update(clase(D, p, 1, n))
        exigir(H == original, "corte", p)
    exigir(sum((i-D)%2 == 0 for i in H) == 5, "efecto del dos")
    F, I = optimos(n, {i-D for i in H}, P)
    print(f"n={n} y={y} completos={len(completos)} B={len(B)} repetidos={repetidos} "
          f"salto={testigo} f={f} F={F} I={I}")
    return impar


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    casos = [(700701, 19), (700702, Fraction(33, 2)), (700703, 17)]
    ajustes = {ensayo(n, y, len(sys.argv)>1) for n, y in casos}
    exigir(ajustes == {0, 1}, "paridades")
    print("CONTROL_REVISOR_OK")
