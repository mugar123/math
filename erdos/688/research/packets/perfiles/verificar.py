"""Cotas de B-158 por intervalos de enteros. Cada comparación es exacta."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
from sys import argv

SCALE = 10**23
D = 240


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def log_bound(r):
    z = (r - 1) / (r + 1)
    check(F(0) <= z < 1, "dominio de log")
    return 2 * (sum(z**j/j for j in range(1, 41, 2)) + z**41/(41*(1-z*z)))


def even(t, k, ratio):
    step = t*t/((k+1)*(k+2))
    check(0 <= step < 1 and k % 2 == 0, "serie par")
    return ratio * t**k / factorial(k) / (1-step)


def layers(a, b, depth, upwards):
    # Recurrencia en índices enteros. Cada fila empieza en j*a.
    prev = [SCALE]
    for j in range(1, depth+1):
        curr = []
        w = b-a+1
        total = 0
        for offset in range(j*(w-1)+1):
            if offset < len(prev):
                total += prev[offset]
            if offset >= w:
                total -= prev[offset-w]
            m = j*a+offset
            curr.append((total + (m-1 if upwards else 0)) // m)
        yield curr
        prev = curr


def check_layers():
    checked = 0
    for a, b in ((2, 4), (5, 6), (7, 7)):
        down = list(layers(a, b, 5, False))
        up = list(layers(a, b, 5, True))
        for j in range(1, 6):
            exact = [F(0)]*len(up[j-1])
            for seq in product(range(a, b+1), repeat=j):
                exact[sum(seq)-j*a] += F(SCALE, factorial(j) * prod(seq))
            for d, e, u in zip(down[j-1], exact, up[j-1]):
                check(d <= e <= u, "recurrencia", a, b, j)
                checked += 1
    return checked


def grid_sums(u, upwards):
    a, b = u*D+int(not upwards), 360*D-int(upwards)
    data = []
    for j, layer in enumerate(layers(a, b, 5, upwards), 1):
        acc = [0]
        for x in layer:
            acc.append(acc[-1]+x)
        data.append((j*a, acc))
    return data


def partial(row, bound):
    first, acc = row
    return acc[min(max(0, bound-first), len(acc)-1)]


def bounds(lower, upper, left, right):
    # D_F(t) está entre estas cotas en toda la celda [left/D,right/D].
    l = h = SCALE
    for j, (lo, hi) in enumerate(zip(lower, upper), 1):
        small = partial(lo, left+1)
        big = partial(hi, right)
        if j % 2:
            l -= big
            h -= small
        else:
            l += small
            h += big
    return SCALE-2*h, SCALE-2*l


def table(bad):
    lower, upper = grid_sums(180, False), grid_sums(180, True)
    low, high = bounds(lower, upper, 1000*D, 1000*D)
    check(low * 10**5 > 905*SCALE, "ganancia completa", low)
    check(high * 100 < SCALE, "ganancia máxima")
    print("G(1000)", low, high, "escala", SCALE)
    edge, _ = bounds(lower, upper, 880*D, 880*D)
    check(edge * 4000 > SCALE, "valor en 880")
    intervals = [(280, 700, -1001, 390), (520, 700, -1001, 150),
                 (640, 820, -1001, -18), (640, 880, -1001, 0 if bad else 1),
                 (640, 700, -1001, -50), (820, 880, -25, 1000)]
    for a, b, l, h in intervals:
        lo, hi = SCALE, -SCALE
        for i in range(a*D, b*D):
            x, y = bounds(lower, upper, i, i+1)
            lo, hi = min(lo, x), max(hi, y)
        check(l*SCALE < 1000*lo <= 1000*hi < h*SCALE, "intervalo", a, b, lo, hi)
        print("G", a, b, lo, hi)
    # Aproximación por la izquierda para el nivel 4 en la cola.
    def tail4(u, threshold):
        first, acc = (upper if u == 180 else grid_sums(u, True))[3]
        # El borde derecho de cada caja de nivel 4 está cuatro pasos más allá.
        return F(acc[-1]-partial((first, acc), threshold*D-3), SCALE)

    t81, t201, t493, t614, t694 = (F(j,1000) for j in (81,201,493,614,694))
    for rat, lim in ((F(195,180), t81), (F(220,180), t201), (F(360,220), t493),
                     (F(360,195), t614), (F(2), t694)):
        check(log_bound(rat) < lim, "logaritmo", rat)
    small = even(t493, 4, F(360,220))*t694/t493
    medium = (F(360,195)*tail4(195, 1000) + even(t614, 6, F(360,195))
              + even(t201, 4, F(220,180)))
    tiny = even(t81, 4, F(195,180))
    large = 2*tail4(180,1060) + even(t694, 6, F(2)) + tiny
    check(max(small, medium, large) < F(9,1000), "casos exteriores")
    check(tiny/t81 < F(1,40000), "peso restante")
    print("cotas por exceso en 10^-8", *(-((-s*10**8)//1) for s in (small, medium, large)))
    # Dos desplazamientos correlacionados con el promedio de los dos sencillos.
    both = F(1,1000) + t81*F(150,2000)
    one = F(1-18,2000) + t81*F(390,2000)
    rest = F(195,180) * t81**2 / 6
    check(max(both, one)+rest < F(85,10000), "dos desplazamientos")
    check(F(180,195)*F(5,10000)-F(1,40000) > F(1,2500), "pérdida en masa")
    check(F(180,195)*F(25,1000) > F(1,50), "pérdida en altura")


if __name__ == "__main__":
    if argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    count = check_layers()
    table(len(argv) == 2)
    print(f"CONTROL_OK recurrencia={count} malla=1/{D}")
