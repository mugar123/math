"""Comprobaciones enteras para torneos_equilibrados.md, sin dependencias.

Ejecutar con python3 -B verifica_torneos_equilibrados.py.
"""
from collections import Counter
from itertools import permutations, product


def cyclic_example(prime, generator, slope, length):
    """Una clase de color por cada centro. La operación da el desplazamiento."""
    offsets = [pow(generator, j, prime) for j in range(length)]
    assert len(set(offsets)) == length and pow(generator, length, prime) == 1
    assert length % 2 == 1
    positions = {}
    for c in range(prime):
        for j, a in enumerate(offsets):
            e = ((c + a) % prime, (c + slope * a) % prime)
            assert e not in positions
            positions[e] = (c, j)
    by_index = {v: k for k, v in positions.items()}
    active = set(positions)
    for c in range(prime):
        cells = [by_index[c, j] for j in range(length)]
        for a, b in permutations(cells, 2):
            assert a[0] != b[0] and a[1] != b[1]
            assert ((a[0], b[1]) in active) != ((b[0], a[1]) in active)
    images = []
    output = []
    for j in range(length):
        p = {e: by_index[c, (a + j) % length]
             for e, (c, a) in positions.items()}
        assert len(set(p.values())) == len(p)
        r = {e: (e[0], p[e][1]) for e in active}
        c = {r[e]: p[e] for e in active}
        assert len(c) == len(active)
        for e, v in r.items():
            assert v[0] == e[0] and c[v][1] == v[1] and c[v] == p[e]
        occupied = len(set(c) & active)
        assert occupied == (len(active) if 2*j <= length else 0)
        images.append(set(c))
        output.append(occupied)
    for j in range(1, length//2):
        assert images[length-j] == images[length-j-1]
    print('cíclico', prime, generator, slope, 'longitud', length,
          'marcas', len(active), 'imágenes activas', output)


def codegrees(n, size):
    """Usa una tabla latina completa, con más candidatos que cualquier soporte
    en el interior de las mismas clases. Ignora la restricción del torneo."""
    slots = list(product(range(size), repeat=2))
    inc = Counter()
    witness = Counter()
    for c in range(n):
        for rows in permutations(range(n), size):
            h = {(a,b): (rows[a], (c-rows[b]) % n) for a,b in slots}
            assert len(set(h.values())) == size*size
            for z, w in permutations(slots, 2):
                count = len(set(z+w))
                inc[(z,w,h[z],h[w])] += 1
                witness[count] += 1
    top = {}
    for (z,w,_,_), v in inc.items():
        labels = len(set(z+w))
        assert labels >= 2
        upper = n**(size-2) if labels == 2 else n**(size-labels+1)
        assert v <= upper
        top[labels] = max(v, top.get(labels,0))
    print('codegrados', n, size, 'pares de incidencias', sorted(witness.items()),
          'máximo por número de índices', sorted(top.items()))


def check_moment():
    """Prueba de las ponderaciones de la partición de casillas en t=2.
    Dos copias de un mismo papel comparten una o dos casillas, respectivamente."""
    for overlap in (1, 2, 3):
        slots1 = [0, 1, 2, 3]
        slots2 = slots1[:overlap] + list(range(4, 8-overlap))
        expected_first = expected_both = 0
        # Condicionar a que el índice de la primera casilla sea cero.
        target = (0, 0, 1, 1)
        length = 7-overlap
        for word in product((0,1), repeat=length):
            bits = (0,) + word
            first = tuple(bits[j] for j in slots1) == target
            second = tuple(bits[j] for j in slots2) == target
            expected_first += 8*first
            expected_both += 64*first*second
        assert expected_first == 2**length
        assert expected_both == 2**length * 2**(overlap-1)
        print('partición, casillas comunes', overlap, 'media condicional', 1,
              'momento conjunto', expected_both // 2**length)


if __name__ == '__main__':
    cyclic_example(7, 2, 5, 3)
    cyclic_example(11, 9, 6, 5)
    codegrees(7, 3)
    codegrees(6, 4)
    check_moment()
