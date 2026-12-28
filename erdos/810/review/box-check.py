"""Comprobaciones independientes de review/box.md. Solo biblioteca estándar.

Desde la raíz de erdos ejecutar python3 -B review/box-check.py.
Los programas de los autores se reproducen por separado.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def latin(n):
    """Un representante por renombrado de los símbolos Y."""
    cells = {}
    rows = [set() for _ in range(n)]
    cols = [set() for _ in range(n)]

    def generate(k, used):
        if k == n*n:
            yield cells.copy()
            return
        x, i = divmod(k, n)
        yield from generate(k+1, used)
        for y in range(min(used+1, n)):
            if y not in rows[x] and y not in cols[i]:
                cells[x, i] = y
                rows[x].add(y)
                cols[i].add(y)
                yield from generate(k+1, max(used, y+1))
                rows[x].remove(y)
                cols[i].remove(y)
                del cells[x, i]
    yield from generate(0, 0)


def cut4(mat):
    """Cuarta potencia del corte sin dividir entre n^8."""
    # Para cada subconjunto de filas, maximizar en las columnas por signos.
    best = 0
    for selected in product((False, True), repeat=len(mat)):
        sums = [sum(a for a, yes in zip(col, selected) if yes) for col in zip(*mat)]
        best = max(best, sum(x for x in sums if x > 0),
                   -sum(x for x in sums if x < 0))
    return best**4


def trace4(A, B, C, D):
    """tr(A B^t C D^t) usando dos productos escalares por pareja de filas."""
    return sum(sum(x*y for x, y in zip(a, b))*sum(x*y for x, y in zip(c, d))
               for a, d in zip(A, D) for b, c in zip(B, C))


def rank_test(n, table, rect):
    # Q sin normalizar. (2J - nI)/n es ortogonal. El peso H varía por celda.
    ns = range(n)
    W = [[2 - n*(x == y) for y in ns] for x in ns]
    h = [[1-2*((u+i*i+u*i) % 3 == 0) for i in ns] for u in ns]
    Q = [[[W[x][table[u, i]]*h[u][i] if (u, i) in table else 0
           for i in ns] for u in ns] for x in ns]
    signed = Counter()
    for (u, v, i, j), p in rect.items():
        signed[p] += h[u][i]*h[v][i]*h[v][j]*h[u][j]
    omega = sum(a*a for a in Counter(rect.values()).values())
    # Se expanden las trazas de las Q, sin construir el producto de Kronecker.
    total = sum(trace4(*quad)**2 for quad in product(Q, repeat=4))
    assert sum(trace4(a, a, a, a)**2 for a in Q) <= total
    assert total == n**8*sum(a*a for a in signed.values()) <= n**8*omega
    # Prueba directa de la dualidad con W/n y f,g elegidas para cada x.
    value = 0
    for mat in Q:
        # Para g de signos optimizar f por signos de las sumas por fila.
        value += max(sum(abs(sum(a*b for a, b in zip(row, f))) for row in mat)
                     for f in product((-1, 1), repeat=n))
    assert value**8 <= n**23*omega  # |<W/n,C>|=value/n^2.
    return omega


def box_test(n, table, rect, omega, B):
    ns = range(n)
    F = [[[B[x][table[u, i]] if (u, i) in table else 0 for u in ns]
          for x in ns] for i in ns]
    # D = d/n^4. Las tres cuentas de J valen J n^6.
    d = sum(sum(a*b for a, b in zip(row, col))**4 for row in B for col in B)
    j1 = sum(sum(row[a]*row[b]*row[c]*row[d0] for row in B)**2
             for a, b, c, d0 in rect.values())
    j2 = sum(sum(G[x][u]*G[x][v]*G[z][u]*G[z][v] for G in F)**2
             for x, z, u, v in product(ns, repeat=4))
    j3 = 0
    for x, z in product(ns, repeat=2):
        mat = [[G[x][u]*G[z][u] for G in F] for u in ns]
        j3 += trace4(mat, mat, mat, mat)
    assert j1 == j2 == j3
    assert j1*j1 <= omega*d*n*n
    assert j1 <= n**4*sum(x*x for row in B for x in row)
    cut1 = sum(cut4(G) for G in F)
    cut2 = sum(cut4([[G[x][u]*H[u][x] for u in ns] for x in ns])
               for G, H in product(F, repeat=2))
    rows = sum(cut4([G[x] for G in F]) for x in ns)
    assert cut1**4 <= omega*d*n**26
    assert cut2**2 <= omega*d*n**10
    assert rows**2 <= omega*d*n**8


def small():
    for n in (1, 2, 3):
        ns = range(n)
        count = tests = 0
        for table in latin(n):
            rect = {(u, v, i, j): (table[u, i], table[v, i], table[v, j], table[u, j])
                    for u, v, i, j in product(ns, repeat=4)
                    if all((x, k) in table for x in (u, v) for k in (i, j))}
            omega = rank_test(n, table, rect)
            count += 1
            if n < 3:
                options = product((-1, 0, 1), repeat=n*n)
            else:
                # La máscara de X por Y centrada en 1/2 y duplicada.
                active = {(u, y) for (u, i), y in table.items()}
                options = [[2*((u, y) in active)-1 for u, y in product(ns, repeat=2)]]
            for entries in options:
                B = [entries[u*n:(u+1)*n] for u in ns]
                box_test(n, table, rect, omega, B)
                tests += 1
        print("n", n, "tablas y pruebas de rango", count, "pruebas de caja y corte", tests)


def bands():
    # D no está acotada por uno. Se dividen las h por su máximo en la prueba
    # de la nota. Ese denominador común desaparece por homogeneidad.
    count = 0
    for n in (7, 9):
        ns = range(n)
        D = [[(2, 1, -1, 1)[(x-y) % n] if (x-y) % n < 4 else 0
              for y in ns] for x in ns]
        assert all(sum(a*a for a in v) <= n for v in [*D, *zip(*D)])
        h = [1, -3, 5, -63, 513, -7, 2, 803, -62][:n]
        level = [1 << (abs(x).bit_length()-1) for x in h]
        mass = Counter()
        for a, weight in zip(level, h):
            mass[a] += weight*weight
        totals = Counter()
        for row in D:
            parts = {a: [[row[y]*h[y] if level[y] == a else 0
                          for y in ((u+i) % n for i in ns)] for u in ns] for a in mass}
            for order in product(mass, repeat=4):
                totals[order] += abs(trace4(*(parts[a] for a in order)))
        for order, value in totals.items():
            a, b, c, d = sorted(order)
            assert value*c*d <= 4*a*b*mass[c]*mass[d]*n**3
            count += 1
    print("trazas mixtas por bandas con entradas mayores que uno", count)


def counterexample():
    """Cuadrados completos con pocas copias de cada patrón no degenerado."""
    subsets = 0
    for p in (11, 17, 23, 29, 41, 59, 83, 89):
        assert p % 3 == 2 and all((x*x+3) % p for x in range(p))
        r = p//4
        ns = range(1, r+1)
        grid = {(x, y): (x*x+x*y+y*y) % p for x, y in product(ns, repeat=2)}
        assert all(len({grid[x, y] for x in ns}) == r for y in ns)
        assert all(len({grid[x, y] for y in ns}) == r for x in ns)
        pairs = sum(a*(a-1) for a in Counter(grid.values()).values())
        assert pairs > 0  # Todos los cruces existen.
        # Se enumeran todas las restricciones para r<=10. Después solo la entera.
        masks = range(1, 1 << r) if r <= 10 else [(1 << r)-1]
        for mask in masks:
            cols = [y for y in ns if (1 << (y-1)) & mask]
            s = len(cols)
            cnt = Counter((grid[x, y], grid[x, v], grid[u, y], grid[u, v])
                          for x, u, y, v in product(ns, ns, cols, cols))
            largest = max((t for (a, b, c, _), t in cnt.items() if a != b and a != c),
                          default=0)
            omega = sum(t*t for t in cnt.values())
            assert largest <= 4 and omega <= 6*p*p*s*s
            subsets += 1
        print("primo", p, "lado activo", r, "pares ordenados con dos cruces", pairs,
              "máximo no degenerado", largest, "octaedros", omega)
    print("restricciones no vacías en la prueba polinómica", subsets)


def outer():
    # Factorización por el punto medio módulo m-1. El punto m-1 es infinito.
    cases = 0
    for m in (2, 4, 6, 8, 10, 12):
        def index(x, u):
            return min(x, u) if m-1 in (x, u) else ((x+u)*(m//2)) % (m-1)
        K = 1 << m
        for x in range(m):
            free = [u for u in range(m) if x != u]
            assert sorted(index(x, u) for u in free) == list(range(m-1))
            values = set()
            for v in range(K//2):
                bits = []
                for u in free:
                    c = (x > u) ^ ((v >> index(x, u)) & 1)
                    d = (u > x) ^ ((v >> index(u, x)) & 1)
                    assert c ^ d == 1
                    bits.append(c)
                    cases += 1
                values.add(tuple(bits))
            assert len(values) == K//2
    print("pares ordenados y vectores de la factorización exterior", cases)


def block():
    # Enumeración de la ley completa del bloque de lado 2, en orden por filas.
    # Todos los sucesos de etiquetas prescritas en todos los subconjuntos.
    counts = Counter()
    full = 0
    for t in product(range(6), repeat=4):
        a, b, c, d = t
        if a in (b, c) or d in (b, c):
            continue
        prob = Fraction(1, 6*5*5*(6-len({b, c})))
        full += 1
        for mask in range(16):
            pattern = tuple(z for i, z in enumerate(t) if mask & (1 << i))
            counts[mask, pattern] += prob
    assert counts[0, ()] == 1
    for (mask, pattern), prob in counts.items():
        assert prob*(2**mask.bit_count()) <= 1
    print("bloque de lado 2, tablas propias", full, "sucesos de probabilidad positiva",
          len(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Se necesitan las aserciones de Python")
    small()
    bands()
    counterexample()
    outer()
    block()
