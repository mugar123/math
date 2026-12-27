"""B-147. Reconstrucción exacta de dos cribas centradas."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, gcd
import sys


def exigir(cond, *mensaje):
    if not cond:
        print("VIOLATION:", *mensaje)
        raise SystemExit(10)


def criba(n):
    a = bytearray([1]) * (n + 1)
    a[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p*p::p] = bytes(1 + (n - p*p)//p)
    return a


def ensayo(n, y, trampa):
    a = criba(n)
    D = n//2
    m = sum(a[D+1:])
    R = [p for p in range(250010, 491000) if a[p]]
    pares = set(R) | {-q for q in R}
    ciclos = [((-495109, -494737), (7522, 7894)),
              ((-497689, -496549), (4174, 5314))]
    aristas = [(x, v, v-x) for X, Y in ciclos for x, v in product(X, Y)]
    activos = {v for e in aristas for v in e[:2]}
    exigir(len(activos) == 8 and not activos & pares, "activos")
    for col in zip(*aristas):
        exigir(max(col.count(x) for x in col) <= 2, "semipesos", col)
    nu = max(k for k in range(5) for J in combinations(aristas, k)
             if all(len(set(c)) == k for c in zip(*J)))
    exigir(nu == 3, "óptimo entero", nu)
    clases = {}

    def aplicar(vivo, p, d):
        inicio = 1 + (D + d - 1) % p
        vivo[inicio::p] = bytes((n-inicio)//p + 1)

    def lista(vivo):
        return {i-D for i, b in enumerate(vivo) if i and b}

    vivo = bytearray([1]) * (n+1)
    for p in range(y+1, D+1):
        if a[p] and p not in pares:
            d = next(k for k in range(17) if all((v-k) % p for v in activos))
            clases[p] = d
            aplicar(vivo, p, d)
    inicial = lista(vivo)
    retirar = sorted(inicial - pares - activos)
    exigir(0 not in inicial and activos <= inicial, "ordinarios")
    libres = [q for q in R if {q, -q} <= inicial]
    # Se reservan dos primos concretos para el ajuste de paridad.
    r = next(q for q in libres if 280000 < q < 290000)
    s = next(q for q in libres if 400000 < q < 410000)
    candidatos = [q for q in libres if q not in (r, s)]
    especiales = set()
    for u in retirar:
        for i in range(len(candidatos)-1, -1, -1):
            q = candidatos[i]
            if any(u+j*q in pares or u+j*q in activos for j in range(-3,4)):
                continue
            clases[q] = u % q
            especiales.add(q)
            candidatos[i] = candidatos[-1]
            candidatos.pop()
            break
        else:
            exigir(False, "agotamiento", u)
    falta = m+4-8-2*len(especiales)
    impar = falta % 2
    k = (falta-3*impar)//2
    exigir(0 <= k <= len(candidatos), "ajuste", falta)
    liberar = set(candidatos[:k])
    if impar:
        liberar.update((r, s))
    clases.update({q: 1 if q in liberar else 0 for q in R if q not in especiales})
    if impar:
        clases[r] = s % r
    previsto = activos | especiales | liberar | {-q for q in especiales | liberar}
    if impar:
        previsto.remove(s)
    exigir(len(previsto) == m+4, "cardinal")
    exigir(all(gcd(u, p) == 1 for p in range(3,y+1) if a[p] for u in previsto),
           "coprimalidad")
    if trampa:
        clases[min(especiales)] = 0
    nuevo = bytearray([1]) * (n+1)
    for q in range(y+1,D+1):
        if a[q]:
            aplicar(nuevo, q, clases[q])
    for p in [None] + [q for q in range(y,2,-1) if a[q]]:
        if p:
            aplicar(nuevo, p, 0)
        H = lista(nuevo)
        exigir(H == previsto, "lista exacta", n, p, sorted(H ^ previsto)[:6])
    # Por paridad una diferencia prima alta tiene un único extremo par.
    reales = {(min(x,v), max(x,v), abs(v-x)) for v in H if v%2 == 0
              for x in H if abs(v-x) > D and a[abs(v-x)]}
    exigir(reales == set(aristas), "grafo", sorted(reales ^ set(aristas))[:5])
    print(f"n={n} y={y} R={len(R)} completos={len(libres)} especiales={len(especiales)} "
          f"impar={impar} F={len(H)} I={m+nu} aristas={len(reales)}")
    return impar


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    # Coeficientes de 1 y log(2) en el segundo término del TNP.
    pesos = [(0,-1), (1,3), (2,-2)]
    c0, c1 = (sum(Fraction(a * j**k, 2**j) for j,a in pesos) for k in (0,1))
    exigir(c0 == 0 and c1 == Fraction(1,2), "margen TNP", c0, c1)
    paridades = {ensayo(n, y, len(sys.argv)>1) for n,y in [(1000000,13),(1000003,17)]}
    exigir(paridades == {0,1}, "paridades")
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
