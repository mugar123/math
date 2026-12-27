"""B-138. Control simultáneo con los dos bloques de ciclos de B-136."""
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



def ensayo(n, D, bloques, negativo, z0):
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
    potencias = {1}
    for l in (2, 3, 5, 7):
        if l > z0:
            continue
        for b in list(potencias):
            u = b*l
            while u <= n:
                potencias.add(u)
                u *= l
    lisos = sorted(x for v in potencias for x in (v, -v) if 1-D <= x <= n-D)
    especiales, impactos = {}, set()
    for u in lisos + sorted(secundarios):
        for q in sorted(reserva, key=lambda a:abs(200*a-81*n)):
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
    for q in range(z0+2, n//2+1, 2):
        if a[q]:
            inicio = 1 + (D + clases.get(q, 0) - 1) % q
            vivo[inicio::q] = bytes((n-inicio)//q + 1)
    H = {i-D for i, b in enumerate(vivo) if b}
    comprobar(H == esperado, "antes de bajar", sorted(H ^ esperado)[:5])
    for q in reversed([p for p in (3,5,7) if p<=z0]):
        etiqueta = (min(protegidos) if negativo else 0)
        inicio = 1 + (D + etiqueta - 1) % q
        vivo[inicio::q] = bytes((n-inicio)//q + 1)
        H = {i-D for i,b in enumerate(vivo) if b}
        comprobar(H == esperado, "al añadir",q, sorted(H ^ esperado)[:5])
        print("al añadir",q,"se conservan",len(H),"huecos")
    comprobar(H == esperado, "lista exacta, diferencia", sorted(H ^ esperado)[:5])
    comprobar(len(H) == m+4*g, "tamaño", len(H))
    bajos = [u for u in H if 2*u <= n]
    pares = [v for v in H if 2*v > n and v % 2 == 0]
    comprobar(all(u > 0 and u % 2 for u in bajos), "paridad y signo")
    reales = {(u, v, v-u) for u in bajos for v in pares if 2*(v-u) > n and a[v-u]}
    comprobar(reales == aristas, "grafo", sorted(reales ^ aristas)[:5])
    print(f"z0={z0} lisos={len(lisos)} n={n} D={D} g={g} m={m} F={len(H)} I={m+3*g} "
          f"aristas={len(reales)} impar={impar} especiales={len(especiales)}")
    return impar


def etiquetas():
    P = (5,7,11,13,17,19)
    for r in (1,23,29,31):
        L = list(combinations(P,3))
        t = {u:[(2 if p in u else 1)*r % p for p in P] for u in L}
        for u,v in product(L,repeat=2):
            for i,p in enumerate(P):
                comprobar(t[u][i] and (t[u][i]+r)%p,"cero",r,p,u)
            if u!=v:
                comprobar(any((t[v][i]+r-t[u][i])%p==0 for i,p in enumerate(P)), "cruce")
        comprobar(r%3 and (2*r)%3 and r%2==1,"primos pequeños")
    print("4 clases, 20 etiquetas por clase, 1520 cruces dirigidos")


def main():
    negativo = sys.argv[1:] == ["--self-test"]
    if sys.argv[1:] and not negativo:
        raise SystemExit(2)
    etiquetas()
    for n,z in ((1000000,3),(2000000,5)):
        ensayo(n,n//(100 if z == 3 else 78),CASOS[n],negativo,z)
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
