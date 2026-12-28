"""B-381 D. Comprobaciones finitas exactas, sin inferencias asintóticas."""
from fractions import Fraction as F
from itertools import product
import sys


def require(test, name):
    if not test:
        print("VIOLATION", name)
        raise SystemExit(10)


def square():
    # Identidad exacta anterior a los errores del resto chino en (D1).
    count = 0
    for d, y, r in product(range(13), range(11), (F(0), F(1, 5), F(1), F(3, 2))):
        g, e, h = max(0, d - 1), max(0, y - 1), int(d > 0 and y > 0)
        left = (e + h - r*g)**2 + e + r*r*g + h
        right = (2*(1+r)*int(d > 0)*y + y*(y-1) + r*r*d*(d-1) - 2*r*d*y)
        require(left == right, "identidad")
        count += 1
    return count


def harmonic(altered):
    # Tres etiquetas, todas las selecciones y todos sus vecinos de un cambio.
    # Hay pesos nulos, columnas disjuntas y una opción redundante.
    w = (0, 3, 4, 17, 7, 2, 1)
    columns = ((0, 0, 1, 2, 2, 0, 1), (0, 1, 1, 1, 0, 0, 0),
               (2, 1, 0, 1, 0, 2, 1))
    admissible = [range(3), range(2), range(3)]
    choices = list(product(*admissible))
    reward = [sum((F(1, j) for j in range(1, i+1)), F(0)) for i in range(4)]
    degree = {u: [sum(z == a for z, a in zip(u, row)) for row in zip(*columns)]
              for u in choices}
    scores = {u: sum(m * reward[j] for m, j in zip(w, degree[u])) for u in choices}
    count = 0
    for u in choices:
        if any(scores[v] > scores[u] for v in choices
               if sum(a != b for a, b in zip(u, v)) == 1):
            continue
        t = degree[u]
        cap = sum(m for m, j in zip(w, t) if j)
        cost = sum(max(sum(F(m, j+1) for m, j, b in zip(w, t, col) if b == z)
                       for z in opt) for col, opt in zip(columns, admissible))
        dual = max(sum(F(m*k, j+1) for m, k, j in zip(w, degree[v], t))
                   for v in choices)
        require(cost == dual, "separación por etiqueta")
        require(cost <= (F(0) if altered else cap), "máximos armónicos")
        count += 1
    require(count > 0, "existencia de máximo local")
    return count


def weighted():
    # Pesos exactos de testigos, todos los indicadores de presencia en la lista.
    n = 0
    for sizes in product((0, 1, 2, 6), repeat=4):
        for hits in product((0, 1), repeat=4):
            t = sum(hits)
            if t == 0:
                continue
            m = sum(F(x, j) for j, x in zip(sizes, hits) if j)
            for h in (1, 2, 4):
                bad = sum(x for j, x in zip(sizes, hits) if not 1 <= j <= h)
                require(2*bad > t or 2*h*m >= t, "columna útil")
                for k in (0, 1, 2):
                    require(int(m <= k) <= int(t <= 2*h*k) + F(2*bad, t),
                            "umbral conjunto")
                n += 1
    return n


def thinning():
    # Ley exacta de las clases sorteadas con retención y sin ella.
    count = 0
    for sizes in product((1, 2, 4), repeat=4):
        for retention in (F(1), F(1, 2), F(1, 3)):
            dist = [F(1)]
            for j in sizes:
                p = retention/j
                nxt = [F(0)]*(len(dist)+1)
                for k, prob in enumerate(dist):
                    nxt[k] += prob*(1-p)
                    nxt[k+1] += prob*p
                dist = nxt
            m = sum(retention/j for j in sizes)
            require(sum(dist) == 1, "masa")
            require(sum(k*x for k, x in enumerate(dist)) == m, "media")
            require(sum((k-m)**2*x for k, x in enumerate(dist)) <= m, "varianza")
            require(sum(x for k, x in enumerate(dist) if k < m/2)*m <= 4, "cola")
            count += 1
    return count


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    s = square()
    h = harmonic(bool(sys.argv[1:]))
    v = weighted()
    z = thinning()
    print("CONTROL_OK", s, "identidades, óptimos locales", h, "y", v,
          "cortes por talla,", z, "leyes de selección y retención")


if __name__ == "__main__":
    main()
