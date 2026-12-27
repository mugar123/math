"""Control racional independiente de la comparación de B-210."""
from fractions import Fraction as F
from itertools import product
import sys


def require(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def log_bounds(q, depth=26):
    t = (q-1)/(q+1)
    require(0 < t < 1, "dominio de atanh")
    lo = 2*sum(t**(2*j+1)/(2*j+1) for j in range(depth))
    return lo, lo + 2*t**(2*depth+1)/((2*depth+1)*(1-t*t))


def numbers():
    u = F(21651248, 10**9)
    require(1+u-log_bounds(F(25, 9))[1] > F(4, 10**10), "huecos")
    require(1+u > log_bounds(F(10**10, 3599999999))[1], "cota")
    small = log_bounds(F(390, 368))[1]*log_bounds(F(499, 390))[1]
    require(small < u, "producto insuficiente")
    lo, hi = log_bounds(F(425, 360))
    l2, h2 = log_bounds(F(500, 425))
    require(F(26975, 10**6) < lo*l2 <= hi*h2 < F(26976, 10**6),
            "escala de la segunda pareja")
    require(F(24855, 10**6) < (1-F(360, 425))*l2 < (1-F(360, 425))*h2 < F(24856, 10**6),
            "techo por esperanza")
    require(F(2473694, 10**8) < (lo-hi*hi/2)*l2 < (hi-lo*lo/2)*h2 < F(2473695, 10**8),
            "techo del centro")
    require(F(875, 1000)*(hi-lo*lo/2)*h2 < u, "proporción del techo")
    # Máximo de (s-s²/2)(S-s), S = log(25/18).
    slo, shi = log_bounds(F(25, 18))
    r, t = F(15694747, 10**8), F(15694748, 10**8)
    require(slo-(slo+2)*r+3*r*r/2 > 0 and shi-(shi+2)*t+3*t*t/2 < 0,
            "raíz de la derivada")
    require((t-r*r/2)*(shi-r) < F(2481245, 10**8), "techo máximo")


def price(t, h):
    # r = t/h. Se devuelven h² veces beta y C.
    return (min(h*h, t*t), t*t+t*h+h*h if t <= h else
            (3*h*h if t <= 2*h else h*(t+h)))


def points(mutate):
    total = 0
    for t, h in [(t, 10) for t in range(41)]+[(s, 101) for s in (1, 100, 102, 201, 203, 501)]:
        beta, c = price(t, h)
        if mutate and t == h:
            c -= 1
        for da, dt in product(range(81), repeat=2):
            f = dt if da else max(0, dt-1)
            g = max(0, da-1)
            m = dt if da else 0
            remainder = h*h*dt*(dt-1)+t*t*da*(da-1)-2*t*h*da*dt
            left = (h*f-t*g)**2+h*h*f+t*t*g
            require(left == 2*(t+h)*h*m + remainder, "identidad", t, h, da, dt)
            require(2*beta*(g+f) <= 2*c*m + remainder,
                    "fallo en el coeficiente local", t, h, da, dt)
            if t >= 2*h:
                require(2*beta*(g+f)+t*(t-2*h)*g <= 2*c*m + remainder,
                        "resto positivo", t, h, da, dt)
            total += 1
    return total


def degrees(n, primes):
    # Enumeración directa, una etiqueta por primo y ningún supuesto de independencia.
    return [tuple(sum(x % p == z for p, z in zip(primes, a)) for x in range(1, n+1))
            for a in product(*(range(p) for p in primes))]


def instances():
    count = 0
    special = [False, False, False]
    for n, low, high in [(0, (), ()), (2, (), (3, 5)), (3, (5, 7), ()),
                         (13, (2, 3), (5, 7)), (24, (3, 7), (5, 11)),
                         (123, (2, 3), (5, 7, 11)), (76, (2, 3, 5), (7, 11))]:
        a, b = [sum((F(1, p) for p in part), F(0)) for part in (low, high)]
        ratios = [F(1, 2), F(1), F(13, 10), F(2), F(3)]
        if a*b:
            ratios.append(b/a)
        test = []
        for r in ratios:
            t, h = r.numerator, r.denominator
            error = n*(h*b-t*a)**2 + (h*len(high)+t*len(low))**2
            test.append((*price(t, h), error))
        upper = degrees(n, high)
        for cls, d in zip(product(*(range(p) for p in low)), degrees(n, low)):
            wa = sum(max(x-1, 0) for x in d)
            best = sum(min(sum(d[x-1] > 0 for x in range(z or p, n+1, p))
                           for z in range(p)) for p in high)
            answers = [(sum(y for x, y in zip(d, e) if x),
                        sum(max(x+y-1, 0) for x, y in zip(d, e))) for e in upper]
            require(best == min(m for m, _ in answers), "elección separada")
            low_w = min(w for _, w in answers)
            selected = [w for m, w in answers if m == best]
            if n == 123 and cls == (1, 2):
                direct = dict(zip(product(*(range(p) for p in high)), answers))
                require((best, min(selected), low_w) == (34, 56, 55),
                        "separación de mínimos")
                require(direct[0, 6, 6] == (34, 56) and direct[2, 6, 7] == (35, 55),
                        "elecciones explícitas")
            special[0] |= low_w > best+wa
            special[1] |= max(selected) > low_w
            special[2] |= min(selected) > low_w
            require(best+wa <= low_w, "desigualdad de mínimos")
            for beta, c, error in test:
                require(2*beta*low_w <= 2*c*best+error, "recíproca finita")
                require(max(2*beta*w-2*c*m for m, w in answers) <= error, "elecciones")
            count += len(answers)
    require(all(special), "ejemplos no degenerados")
    return count, tuple(special)


if __name__ == "__main__":
    numbers()
    cells = points("--self-test" in sys.argv)
    triples = instances()
    print("CONTROL_OK", cells, "puntos", *triples)
