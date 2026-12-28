"""B-382 D. Aritmética exacta para el recorte y la sustitución."""
from fractions import Fraction as F
from itertools import product
import sys


def require(ok, label):
    if not ok:
        print("VIOLATION", label)
        raise SystemExit(10)


def powers():
    beta, hi, gamma = F("0.369"), F("0.185"), F("0.127")
    cube = 3*beta/2 - F(1, 2)
    require(2*hi > beta and hi < 1-2*beta, "recorte")
    require(cube == F("0.0535"), "momento truncado")
    require(gamma - (hi+cube)/2 == F("0.00775"), "filas excepcionales")
    require(F("0.5025") - gamma-beta == F("0.0065"), "margen de Fourier")
    require(hi < F("0.368") and 2*hi < F("0.490"), "etiquetas repetidas")


def trim(bad):
    primes = (7, 11, 13, 17)
    h = 3
    k = 0
    for offset in range(13):
        rows = [set(range((offset+(j*j if offset else 0)) % p, 67, p)) for j, p in enumerate(primes)]
        if bad:
            rows = [set(range(50)) for _ in primes]
        degree = [sum(i in a for a in rows) for i in range(67)]
        cut = {i for i, d in enumerate(degree) if d > h}
        sizes = [len(cut & a) for a in rows]
        m = sum(sizes)
        require(offset or m > 0, "recorte no vacío")
        require(m == sum(degree[i] for i in cut), "doble cuenta")
        require(sum(x*(x-1) for x in sizes) <= len(cut)*(len(cut)-1),
                "dos índices comparten dos etiquetas")
        require(m*m <= len(rows)*(len(cut)**2+m), "Cauchy")
        require(m <= 2*len(rows), "coste de recorte")
        k += 1
    return k


def trilinear(a, b, c, params):
    u, v, w = params
    out = {}
    for i, j, k in product(range(len(a)), repeat=3):
        h = u*i+v*j+w*k
        out[h] = out.get(h, 0) + a[i]*b[j]*c[k]
    return out


def sums():
    f = (4, 1, 0, 0, 2, 1, 0, 1, 0, 3, 0, 0)
    g = (4, 0, 0, 0, 2, 1, 0, 1, 0, 0, 0, 0)
    u = (1,)*len(f)
    d = tuple(x-y for x, y in zip(f, u))
    b = tuple(x-y for x, y in zip(f, g))
    tested = 0
    for params in ((1, -2, 1), (1, 1, 1), (-2, 5, 6), (50, -9, 17)):
        def r(x, y, z):
            return trilinear(x, y, z, params)
        ref, full, cut = r(u, u, u), r(f, f, f), r(g, g, g)
        diff = (r(d, f, f), r(u, d, f), r(u, u, d))
        loss = (r(b, f, f), r(f, b, f), r(f, f, b))
        rem = (r(b, d, f), r(d, b, f), r(f, d, b))
        for h in ref:
            require(full[h]-ref[h] == sum(y[h] for y in diff), "telescopado")
            require(0 <= full[h]-cut[h] <= sum(y[h] for y in loss), "masa retirada")
            for part, err in zip(loss, rem):
                require(0 <= part[h]-err[h] <= sum(b)*sum(f), "sustitución")
            tested += 1
        if params == (1, -2, 1):
            require(ref[0] == len(f)**2//2, "progresiones de tres índices")
    return tested


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    powers()
    cases = trim(bool(sys.argv[1:]))
    print("CONTROL_OK", cases, "recortes,", sums(), "objetivos y márgenes exactos")
