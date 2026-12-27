"""B-136. Controles exactos con todos los primos y las clases inferiores."""
import sys
from itertools import product, combinations
from math import isqrt

CASOS = {
    1000000: [(518123, 356591, 972, 361451, 2772),
              (518299, 356287, 660, 361663, 2760)],
    2000000: [(1036039, 714943, 1620, 722023, 5820),
              (1036067, 714971, 1200, 725639, 5304),
              (1038211, 714487, 1380, 725587, 5604)]
}


def comprobar(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def criba(n):
    a = bytearray([1]) * (n + 1)
    a[0:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p*p::p] = bytes((n-p*p)//p + 1)
    return a


def puntos(p, x, h, z, k):
    return (x, x+h, z, z+k), (x+p-h, x+p, z+p-k, z+p)


def etiquetas():
    # Un bloque, una pareja adicional y dos copias por grupo.
    n, M, p = 2000000, 2310, 1014749
    a = criba(n)
    colores = {p-i*M for i in (0, 1, 2, 3, 6)}
    q = p-5*M
    comprobar({u for u in range(n//2+1, 1020001) if a[u] and (u-p) % M == 0}
              == colores | {q}, "colores en la ventana")
    primos = (3, 5, 7, 11)
    grupos = [[], [], []]
    for i, U in enumerate(combinations(primos, 2)):
        x = next(v for v in range(720001, 725252, 2)
                 if all((v-int(j in U)*p) % j == 0 for j in primos))
        h = (M, 3*M, 0)[i//2]
        X, Y = ((x, x+h), (x+p-h, x+p)) if h else ((x,), (x+q,))
        grupos[i//2].append((X, Y))
    for (X, Y), (V, W) in combinations(sum(grupos, []), 2):
        for A, B in ((X, W), (V, Y)):
            comprobar(all(any((v-u) % j == 0 for j in primos)
                          for u, v in product(A, B)), "cruce de etiquetas")
    for eleccion in product(*grupos):
        E = [(x, y, y-x) for X, Y in eleccion for x, y in product(X, Y)]
        comprobar(len(E) == 9 and {e[2] for e in E} == colores | {q}, "selección")
        opt = max(len(J) for r in range(6) for J in combinations(E, r)
                  if all(len(set(col)) == r for col in zip(*J)))
        comprobar(opt == 4, "emparejamiento con pareja adicional")
    # Soportes que determinan la supervivencia para un corte de prueba.
    factores = [j for j in range(5001, n//2+1) if a[j] and not 800000 < j < 820000]
    for grupo in grupos:
        usados = set()
        for X, Y in grupo:
            soporte = {j for j in factores if any(v % j <= 16 for v in X+Y)}
            comprobar(not usados & soporte, "dependencia entre copias", usados & soporte)
            usados.update(soporte)
            for j in soporte:
                permitidos = set(range(1, 17)) - {v % j for v in X+Y}
                comprobar(len(permitidos) >= 12, "residuos", j)
    print("etiquetas=6 elecciones=8 aristas=9 óptimo_entero_pares=4")


def ensayo(n, D, bloques, negativo):
    a = criba(n)
    P = [p for p in range(n//2+1, n+1) if a[p]]
    m, g = len(P), len(bloques)
    altos = {p for p in P if p <= n-D}
    base, aristas, colores = set(), set(), set()
    for t in bloques:
        p, x, h, z, k = t
        X, Y = puntos(*t)
        base.update(X)
        base.update(b//2 for b in Y)
        E = [(u, v, v-u) for i in (0, 2) for u, v in product(X[i:i+2], Y[i:i+2])]
        aristas.update(E)
        C = {q for _, _, q in E}
        comprobar(len(C) == 5 and not C & colores and all(a[q] and 2*q > n for q in C),
                  "colores", t)
        colores.update(C)
        for i in range(3):
            grados = [e[i] for e in E]
            comprobar(max(grados.count(v) for v in grados) == 2, "masa", i)
        opt = max(len(J) for r in range(5) for J in combinations(E, r)
                  if all(len(set(col)) == r for col in zip(*J)))
        comprobar(opt == 3, "óptimo", opt)
    comprobar(len(base) == 8*g and all(a[q] for q in base), "primos de los ciclos")
    protegidos = {v for e in aristas for v in e[:2]}
    secundarios = (base | {2*q for q in base}) - protegidos
    reserva = [q for q in range(400*n//1000+1, 410*n//1000) if a[q]]
    lisos = [s*2**k for s in (-1, 1) for k in range(n.bit_length())
             if 1-D <= s*2**k <= n-D]
    especiales, impactos = {}, set()
    for u in lisos + sorted(secundarios):
        for q in reserva:
            if q in especiales or any((v-u) % q == 0 for v in protegidos):
                continue
            especiales[q] = u % q
            impactos.update(range(1-D + (u+D-1) % q, n-D+1, q))
            break
        else:
            comprobar(False, "reserva", u)
    previos = (altos | protegidos | set(especiales) | {2*q for q in especiales}) - impactos
    libres = [q for q in reserva if q not in especiales and not {q, 2*q} & impactos]
    faltan = m + 4*g - len(previos)
    impar = faltan % 2
    extras, correccion = set(), {}
    if impar:
        r, s = libres[0], libres[-1]
        comprobar(1000*r < 401*n and 1000*s > 409*n, "extremos")
        extras.update((r, s))
        correccion[r] = (2*s) % r
        faltan -= 3
    interior = [q for q in libres if 401*n < 1000*q < 409*n]
    comprobar(0 <= faltan <= 2*len(interior), "ajuste", faltan)
    extras.update(interior[:faltan//2])
    esperado = previos | extras | {2*q for q in extras}
    if impar:
        esperado.remove(2*s)
    clases = {q: next(d for d in (1, 3, 5) if (2*q+d) % 3 == 0) for q in base | extras}
    clases.update(especiales)
    clases.update(correccion)
    # Criba independiente por posiciones originales i=1,...,n.
    vivo = bytearray([1]) * (n+1)
    vivo[0] = 0
    for q in range(3, n//2+1, 2):
        if a[q]:
            inicio = 1 + (D + clases.get(q, 0) - 1) % q
            vivo[inicio::q] = bytes((n-inicio)//q + 1)
    H = {i-D for i, b in enumerate(vivo) if b}
    if negativo:
        esperado.remove(min(protegidos))
    comprobar(H == esperado, "lista exacta, diferencia", sorted(H ^ esperado)[:5])
    comprobar(len(H) == m+4*g, "tamaño", len(H))
    bajos = [u for u in H if 2*u <= n]
    pares = [v for v in H if 2*v > n and v % 2 == 0]
    comprobar(all(u > 0 and u % 2 for u in bajos), "paridad y signo")
    reales = {(u, v, v-u) for u in bajos for v in pares if 2*(v-u) > n and a[v-u]}
    comprobar(reales == aristas, "grafo", sorted(reales ^ aristas)[:5])
    print(f"n={n} D={D} g={g} m={m} F={len(H)} I={m+3*g} "
          f"aristas={len(reales)} impar={impar} especiales={len(especiales)}")
    return impar


def main():
    negativo = sys.argv[1:] == ["--self-test"]
    if sys.argv[1:] and not negativo:
        raise SystemExit(2)
    etiquetas()
    paridades = {ensayo(n, n//200 + j, b, negativo) for n, b in CASOS.items()
                 for j in (0, 20, 50)}
    comprobar(paridades == {0, 1}, "ambas paridades", paridades)
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
