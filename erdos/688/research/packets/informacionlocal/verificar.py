"""Controles finitos de B-127. La construcción asintótica es probabilística."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def exigir(ok, texto):
    if not ok:
        print("VIOLATION:", texto)
        raise SystemExit(10)


def filas(negativo):
    # Un color mixto en las filas de una cuadrícula y un color en las columnas.
    g = set(range(16))
    h = set(range(16, 20))
    a = [set(range(4*i, 4*i+4)) | {16+i} for i in range(4)]
    b = [set(range(i, 16, 4)) for i in range(4)]
    exigir(all(len(x & y) <= 1 for x in a for y in b), "intersección")
    exitos = set()
    for x, y in product(a, b):
        mascara = sum(1 << i for i in x | y)
        s = mascara
        while s:
            exitos.add(s)
            s = (s-1) & mascara
        exitos.add(0)
    rho = F(1, 32)
    prob = sum(rho**s.bit_count()*(1-rho)**(20-s.bit_count()) for s in exitos)
    exigir(prob >= F(1, 2), "probabilidad de cobertura")
    # Todas las leyes conjuntas con cuatro átomos equiprobables, con repetición.
    # Se reduce a histogramas marginales para el coste, salvo para el conjunto caliente.
    from itertools import combinations_with_replacement
    cuenta = 0
    for ley in combinations_with_replacement(list(product(range(4), repeat=2)), 4):
        calientes = {z for z in g | h if sum(z in a[i] | b[j] for i,j in ley) >= 3}
        pesos = [F(sum(i == l for i,j in ley), 4) for l in range(4)]
        m = [len(x - calientes) for x in a]
        excepciones = [l for l,x in enumerate(a) if len(x & g & calientes) >= 2]
        for l, x in enumerate(a):
            if l not in excepciones:
                exigir(m[l] >= (5 if negativo else 3),
                       f"longitud libre de fila {l}, m={m[l]}, ley={ley}")
        # Versión discreta con tope 2^(-m/2), comparado al cuadrado.
        if all(w*w*2**z <= 1 for w,z in zip(pesos,m)):
            cuenta += 1
            media = sum(w*len((x & h)-calientes) for w,x in zip(pesos,a))
            exigir(media <= 2*len(excepciones)+sum(F(1, 2) for l in range(4)
                   if l not in excepciones), "masa útil")
    exigir(cuenta > 0, "leyes admisibles")
    return len(exitos), float(prob), cuenta


def extracciones():
    total = 0
    for n in range(4, 13):
        for k in range(1, n//2+1):
            # Dos extracciones disjuntas sin reposición, ambas en un conjunto fijo.
            for c in range(n+1):
                pares = 0
                for x in combinations(range(c), k):
                    pares += comb(c-len(x), k)
                p = F(pares, comb(n,k)*comb(n-k,k))
                exigir(p <= F(c,n)**(2*k), f"sin reposición {n,k,c}")
                total += 1
    return total


def etapas():
    total = 0
    for j in range(64):
        for d in (j+1, j+2, 2*j+1, 129, 1024, 10**6):
            h = (d+j)//(j+1)
            exigir((j+1)*h >= d and (28+j)*h <= 56*d, f"etapa {j,d}")
            total += 1
    exigir(sum(F(j+1, 2**j) for j in range(64)) < 4, "consumo geométrico")
    return total


def relleno():
    # Pares prohibidos de particiones anteriores. Se agrupa hasta quedar bloqueado.
    n = 120
    vecinos = [set() for _ in range(n)]
    for p in (59, 61, 67, 71):
        t = (2*n+p-1)//p
        delta = max(map(len, vecinos))
        libres = set(range(n))
        grupos = []
        while libres:
            candidatos = libres.copy()
            fila = []
            while candidatos and len(fila) < t:
                z = min(candidatos)
                fila.append(z)
                candidatos.difference_update(vecinos[z] | {z})
                libres.remove(z)
            if len(fila) < t:
                exigir(len(libres)+len(fila) <= (t-1)*(delta+1), "resto")
                grupos.extend([[z] for z in fila + sorted(libres)])
                break
            grupos.append(fila)
        exigir(len(grupos) <= p, "número de clases")
        for fila in grupos:
            for x,y in combinations(fila, 2):
                exigir(y not in vecinos[x], "pareja repetida")
                vecinos[x].add(y)
                vecinos[y].add(x)
    return max(map(len, vecinos))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    print("muestras, probabilidad, leyes", filas(args.self_test))
    print("extracciones", extracciones(), "etapas", etapas(), "grado final", relleno())
    print("CONTROL_OK")
