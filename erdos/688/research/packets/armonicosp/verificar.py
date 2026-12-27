"""B-70. Controles exactos de incidencias, frecuencias y poda."""
import argparse
from itertools import product, combinations
from collections import Counter
from math import gcd, comb


def exigir(ok, caso):
    if not ok:
        print("VIOLATION:", caso)
        raise SystemExit(10)


def perfil(q, falso, corte):
    pares = list(product(range(q), repeat=2))
    etiquetas = list(product(range(1, q), pares))
    n, p = q**(8-corte), q**3
    filas = {a: set() for a in etiquetas}
    huecos, solos = [], {a: [] for a in etiquetas}
    grados = Counter()
    tabla = {(t,u,v,w): ((u[0]+t*v[0]+t*t*w[0]) % q, (u[1]+t*v[1]+t*t*w[1]) % q)
             for t in range(1,q) for u,v,w in product(pares,repeat=3)}
    permitidos = [u for u in pares if not corte or u[0] == 0]
    for bloque, (u, v, w, z) in enumerate(product(permitidos, pares, pares, range(q))):
        grupos = [[] for _ in range(q)]
        for t in range(1, q):
            a = tabla[t,u,v,w]
            y = (a[0]*w[1]-a[1]*w[0]-t*z) % q
            filas[t, a].add(bloque*q+y)
            grupos[y].append((t, a))
        for y, hits in enumerate(grupos):
            grados[len(hits)] += 1
            if not hits:
                huecos.append(bloque*q+y)
            if len(hits) == 1:
                solos[hits[0]].append(bloque*q+y)
    exigir(grados[q-1] == n//q**2 and len(huecos) == 2*(q-1)*n//q**2, ("grados", q, grados))
    for a, b in combinations(etiquetas, 2):
        k = n//p**2
        exigir(len(filas[a] & filas[b]) == (k if a[0] != b[0] else 0), ("antes", a, b))
        if a[0] == b[0]:
            for _ in range(k):
                x = huecos.pop()
                for e in (a, b):
                    filas[e].remove(solos[e].pop())
                    filas[e].add(x)
    for a in etiquetas:
        exigir(len(filas[a]) == n//p, ("tamaño", a))
    puntos = {}
    for a in etiquetas:
        for x in filas[a]:
            puntos.setdefault(x, []).append(a)
    dobles, triples = Counter(), Counter()
    for hits in puntos.values():
        if len(hits) >= 2:
            dobles.update(combinations(hits, 2))
            triples.update(combinations(hits, 3))
    for a, b in combinations(etiquetas, 2):
        exigir(dobles[a,b] == n//p**2 + int(falso), ("pares reparados", q, a, b, dobles[a,b]))
    exigir(max(triples.values(), default=0) <= 1, ("terna", q))
    perdida = sum(map(len, filas.values()))-len(puntos)
    esperado = (q-2)*n//q**2+(q-1)*q**2*(q**2-1)//2*(n//p**2)
    exigir(perdida == esperado, ("pérdida", perdida, esperado))
    espectro = set()
    for t, (a, b) in etiquetas:
        for i, j, l in product(range(q), range(q), range(1, q)):
            chi = (i if not corte else 0, j, t*i % q, t*j % q, (t*t*i+l*b) % q, (t*t*j-l*a) % q, l, l*t % q)
            exigir(chi not in espectro, ("carácter repetido", chi))
            espectro.add(chi)
    print("q", q, "n", n, "W", perdida, "W/n", perdida/n, "frecuencias", len(espectro))


def soporte(q, d, a):
    # La suma geométrica de q términos se anula exactamente si
    # la razón es una raíz q-ésima distinta de uno.
    n = q**d
    for k in range(n):
        for j, cifra in enumerate(a):
            r = (cifra*(n//q)-k*q**j) % n
            if r and (q*r) % n == 0:
                break
        else:
            yield k


def poda(q, d):
    n = q**d
    for a in product(range(q), repeat=d):
        if any(a):
            s = set(soporte(q, d, a))
            exigir(s and 0 not in s, ("soporte", a))
            for t in range(2, q):
                exigir(s.isdisjoint(soporte(q, d, [(t*i) % q for i in a])), ("proporcional", a, t))
    unidades = [i for i in range(n) if gcd(i, q) == 1]
    for h in range(1, n):
        residuos = [h*i % n for i in unidades]
        for radio in (1, 2, n//4, n//2):
            cuenta = sum(min(r, n-r) < radio for r in residuos)
            exigir(n*cuenta <= 4*radio*len(unidades), ("dilatación", n, h, radio))
    # Dos entradas de distinto peso por índice, más el origen reservado.
    datos = sorted(((1+(k*j+3*j) % 13, k) for k in range(1, n) for j in (1, 2)), reverse=True)
    for radio in (1, 2, n//4):
        quedan, coste, cota = [], 0, 0
        for peso, k in datos:
            if min(k, n-k) < radio:
                coste += peso*peso
                cota += peso*peso
                continue
            vecinos = [w for w, l in quedan if min(abs(k-l), n-abs(k-l)) < radio]
            if vecinos:
                coste += peso*peso
                cota += peso*sum(vecinos)
            else:
                quedan.append((peso, k))
        exigir(coste <= cota, ("poda", q, d, radio))
        for (_, k), (_, l) in combinations(quedan, 2):
            exigir(min(abs(k-l), n-abs(k-l)) >= radio, ("separación", k, l))
    print("ciclo", n, "soportes y dilataciones comprobados")


def signos():
    for d in range(2, 101):
        masas = [(2*j-d, comb(d, j)) for j in range(d+1)]
        total = 2**d
        exigir(sum((s*s-d)**2*m for s,m in masas) == 2*d*(d-1)*total, ("segundo", d))
        exigir(sum(s**8*m for s,m in masas) <= 105*d**4*total, ("octavo de signos", d))
        exigir(30*sum(abs(s*s-d)*m for s,m in masas) >= d*total, ("absoluto", d))
    print("signos d=2..100")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    signos()
    for q in (3, 5):
        perfil(q, args.self_test, 0)
        perfil(q, args.self_test, 1)
    for q, d in ((3, 2), (3, 3), (3, 4), (5, 2), (5, 3)):
        poda(q, d)
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
