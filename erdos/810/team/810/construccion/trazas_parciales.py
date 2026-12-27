"""Verifica directamente palabras de longitud corta y el levantamiento con L=2."""
from collections import Counter
from itertools import product

def ensaya(matriz, k):
    r = len(matriz)
    n = len(matriz[0])
    inversas = [{t: x for x, t in enumerate(fila) if t is not None}
                for fila in matriz]
    assert all(len(inversa) == sum(t is not None for t in fila)
               for inversa, fila in zip(inversas, matriz))
    assert all(len(set(t for t in columna if t is not None)) ==
               sum(t is not None for t in columna)
               for columna in zip(*matriz))
    # Para L=2 la acción en el complemento de constantes es un signo justo.
    # El producto promediado vale uno si todas las flechas tienen
    # multiplicidad par y cero en caso contrario.
    por_letras = Counter()
    total = distintos = 0
    for indices in product(range(r), repeat=2*k):
        letras = len(set(indices))
        for inicial in range(n):
            x = inicial
            impares = set()
            for a, i in enumerate(indices):
                j = indices[(a+1) % (2*k)]
                t = matriz[j][x]
                if t is None or t not in inversas[i]:
                    break
                y = inversas[i][t]
                impares.symmetric_difference_update([(j,x)])
                impares.symmetric_difference_update([(i,y)])
                x = y
            else:
                if x != inicial:
                    continue
                total += 1
                distintos += int(letras == 2*k)
                if not impares:
                    assert letras <= k+1
                    por_letras[letras] += 1
    print(f"r={r} N={n} longitud={2*k} trayectorias={total} "
          f"con índices distintos={distintos} "
          f"traza esperada sin constantes por nº letras={sorted(por_letras.items())}/{r**(2*k)}")

def ciclica(n, huecos=False):
    return [[(y-i) % n if not huecos or (i+y) % n else None
             for y in range(n)] for i in range(n)]

if __name__ == "__main__":
    ensaya(ciclica(3),4)
    ensaya(ciclica(4,True),3)
    ensaya(ciclica(6),3)
