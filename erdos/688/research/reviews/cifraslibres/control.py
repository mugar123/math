"""Regresiones exactas para el dictamen de B-149. No estima el ahorro asintótico."""
from fractions import Fraction as F
from itertools import combinations, product
from math import floor, isqrt
import sys


def require(ok, label):
    if not ok:
        print("VIOLATION:", label)
        raise SystemExit(10)


def boundary(omit_tangencies):
    # b=4,6. La variación en [1,29] es menor que 1/6 en ambos casos.
    cells = [(1, 8), (9, 9), (10, 11), (12, 12), (13, 29)]
    seen = set()
    for lo, hi in cells:
        for a in range(12):
            for t in range(lo, hi+1):
                if t % 12 != a:
                    continue
                require(t not in seen, "pieza repetida")
                seen.add(t)
                for b, shift, root in ((4, 0, 12), (6, 3, 9)):
                    alpha = F((a+shift) % b, b)
                    hit = not omit_tangencies and lo == hi == root
                    offset = -int(alpha == 0 and not hit)
                    lifted = F(t+shift, b) - alpha + offset + F(1, 2)
                    true = F(t+shift, b) - F((t-root)**2, 4096)
                    require(lifted % 1 == F(1, 2), "frontera sin separar")
                    require(floor(lifted) == floor(true), f"tangencia t={t} b={b}")
    require(seen == set(range(1, 30)), "partición incompleta")
    return 2*len(seen)


def metric():
    # w=1/2, B(z)=Lz, u=1/(2L), sin cambio de piso ni de los cortes.
    exponents = range(3, 104)
    for j in exponents:
        L = 2**j
        u = F(1, 2*L)
        w = F(1, 2)
        require(floor(w+u) == floor(w) == 0, "cambio de piso")
        left = -L*floor(w+u)
        right = L*(u-floor(w+u))
        require((right-left) % 1 == F(1, 2), "orden de traslación")
    return len(exponents)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def adaptive():
    # Una sola clase cero por primo. El cambio de carta por pareja NO se permite.
    count = mass = 0
    for q in (11, 17, 23, 29, 37, 43):
        H = q**3
        A = [p for p in range(2, q) if p**4 <= H < p**5 and prime(p)]
        B = [ell for ell in range(q+1, q*q) if ell**5 <= H**2 and prime(ell)]
        require(A and B, "franja vacía")
        for p, ell in product(A, B):
            d = p*ell
            a = pow(d, -1, H)
            chart = {t for t in range(1, H+1) if (a*t//(q*q)) % q == 0}
            require(len(chart) == q*q, "tamaño del hiperplano")
            hits = set(range(d, H+1, d))
            require(hits <= chart, "cruce perdido en la carta por pareja")
            require(len(hits)*d > len(chart), "discrepancia positiva")
            count += 1
            mass += len(hits)
    return count, mass


def rows():
    N = 359
    B = (7, 11, 13)
    s = sum(F(1, ell) for ell in B)
    count = repeated = 0
    for p, q in ((3, 5), (5, 3)):
        for a in range(1, p+1):
            xs = range(a, N+1, p)
            for rs in product(*(range(ell) for ell in B)):
                # Una carta por fila elegida tras conocer todos los residuos.
                b = a-sum(rs)
                classes = [(1+(r-a)*pow(p, -1, ell)) % ell for r, ell in zip(rs, B)]
                total = selected = size = missed = support = 0
                for t, x in enumerate(xs, 1):
                    degree = sum(x % ell == r for r, ell in zip(rs, B))
                    require(degree == sum(t % ell == c for c, ell in zip(classes, B)),
                            "índice de fila")
                    y = -p*t+b
                    total += degree
                    if (y//(q*q)-y*(y//q)) % q == 0:
                        selected += degree
                        size += 1
                    else:
                        missed += degree
                        support += int(degree > 0)
                correction = (selected-s*size) - (total-s*len(xs))
                require(s*(len(xs)-size) == missed+correction, "error firmado")
                repeated += int(missed > support)
                count += 1
    require(repeated > 0, "no se distinguieron soporte y multiplicidad")
    return count, repeated


def alternating(x, w, q):
    return sum(x[i]*w[i+1]-x[i+1]*w[i] for i in (0, 2, 4)) % q


def field():
    points = 0
    for q in (3, 5):
        N = q**19
        inverse = pow(-2, -1, N)
        for t, r in combinations(range(1, q), 2):
            u = (0, 1, -1, 2, -2, t*t)
            v = (r, 1, -2, 2, 3, 0)
            d = pow(r-t, -1, q)
            diff = tuple((y-x)*d % q for x, y in zip(u, v))
            w6 = (t*diff[5]-u[5])*pow(t*r, -1, q) % q
            positions = set()
            for free in product(range(q), repeat=5):
                W = free+(w6,)
                V = tuple((a-(r+t)*b) % q for a, b in zip(diff, W))
                U = tuple((a-t*b-t*t*c) % q for a, b, c in zip(u, V, W))
                require(U[5] == 0, "U6")
                h = alternating(u, W, q)
                Z = (alternating(v, W, q)-h)*d % q
                Y = (h-t*Z) % q
                require((Y, Z) == (alternating(U, W, q), alternating(V, W, q)),
                        "soporte cuadrático")
                for s in range(1, q):
                    label = tuple((a+s*b+s*s*c) % q for a, b, c in zip(U, V, W))
                    if s in (t, r):
                        require(label == tuple(a % q for a in (u if s == t else v)),
                                "etiqueta prescrita")
                    require((Y+s*Z) % q == alternating(label, W, q), "grado del punto")
                vector = U[:5]+V+W+(Y, Z)
                value = sum(a*q**i for i, a in enumerate(vector))
                x = (inverse*(value+1)) % N or N
                decoded = tuple(((-2*x-1)//q**i) % q for i in range(19))
                require(decoded == vector, "carta afín de 19 cifras")
                positions.add(x)
            require(len(positions) == q**5, "tamaño de la intersección")
            points += len(positions)
    return points


if __name__ == "__main__":
    floors = boundary("--self-test" in sys.argv)
    sides = metric()
    pairs, mass = adaptive()
    profiles, repeated = rows()
    print(f"CONTROL_OK pisos={floors} lados={sides} cartas={pairs} masa={mass}"
          f" filas={profiles} con_repeticiones={repeated} puntos19={field()}")
