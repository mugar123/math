"""Control independiente de A5–A6 y su consecuencia para D4 en perfiles finitos."""
from fractions import Fraction as F
from itertools import product
import sys


def check(ok, where):
    if not ok:
        print("VIOLATION", where)
        raise SystemExit(10)


def main(bad):
    # d, s, conjunto de testigos. Hay sitios con una sola de las dos leyes.
    sites = ((1, 2, (0, 1, 2, 3)), (4, 3, (0, 1)), (2, 2, (2,)), (4, 1, ()),
             (0, 1, (3,)), (2, 0, (0, 3)), (6, 2, (1, 2, 3)))
    v = sum(d*s for d, s, w in sites)
    y = sum(len(w)*s for d, s, w in sites)
    mu = [F(d*s, v) for d, s, w in sites]
    ref = [F(len(w)*s, y) for d, s, w in sites]
    tv = sum(abs(x-z) for x, z in zip(mu, ref))/2
    joint = {}
    base = {}
    for i, (d, s, w) in enumerate(sites):
        for r in range(s):
            for q in w or (-1,):
                if w or not bad:
                    joint[i, r, q] = F(d, v*max(1, len(w)))
                if w:
                    base[i, r, q] = F(1, y)
    check(sum(joint.values()) == sum(base.values()) == 1, "símbolo vacío")
    check(sum(abs(joint.get(k, 0)-base.get(k, 0)) for k in joint.keys() | base.keys())
          == 2*tv, "variación total")
    for c in (F(y, v), F(4, 3), F(2, 9), F(55, 7)):
        check(tv*c*v <= sum(s*abs(len(w)-c*d) for d, s, w in sites), "razón de grados")
    cases = 0
    for sizes in product((0, 1, 2, 4), repeat=4):
        # Cero indica etiqueta omitida. No añadimos otras opciones que acierten.
        m = [sum(F(1, sizes[q]) for q in w if sizes[q]) for d, s, w in sites]
        for h in (1, 2, 5):
            def event(key):
                q = key[2]
                return q != -1 and not 1 <= sizes[q] <= h
            b0 = sum(p for key, p in base.items() if event(key))
            b1 = sum(p for key, p in joint.items() if event(key))
            check(abs(b1-b0) <= tv, "transferencia a una subfamilia")
            for k in (F(0), F(1, 4), F(1, 2), F(1)):
                low = sum(p for p, score in zip(mu, m) if score <= k)
                slow = sum(p for p, (_, _, w) in zip(mu, sites) if len(w) <= 2*h*k)
                check(low <= slow+2*b1 <= slow+2*(b0+tv), "aplicación a D4")
                cases += 1
    print("CONTROL_OK", cases, "cortes de D4 y distancia de A5", tv)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    main(bool(sys.argv[1:]))
