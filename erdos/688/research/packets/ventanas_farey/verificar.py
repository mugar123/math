"""Control exacto de cubos con paso común y de la media por numerador."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd, isqrt
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def square_weights():
    cases = holes = 0
    best = Q(0)
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        ys = list(range(1, p))
        menus = [[a for a in ys if prime(a)][:3], [1, 2], [1]]
        for tlist in menus:
            # Prueba de residuos como etiquetas de una tabla z, y del
            # segundo momento para todo el grupo y para los cuadrados.
            for j in range(1, p):
                z = [int(a < j or (a+j) % 4 == 0) for a in range(p)]
                s = sum(z[1:])
                b = {a: (p-1)*sum(z[t*a % p] for t in tlist)-len(tlist)*s
                     for a in ys}
                all_sq = sum(v*v for v in b.values())
                require(sum(b.values()) == 0, "centrado multiplicativo", p)
                # Recuento de pares de etiquetas por la relación a/t=b/u.
                energy = sum(z[a]*z[(a*u*pow(t, -1, p)) % p]
                             for a in ys for t in tlist for u in tlist)
                require(all_sq == (p-1)**2*energy - (p-1)*(len(tlist)*s)**2,
                        "energía", p, j, tlist)
                sampled = sum(b[pow(y*y, -1, p)]**2 for y in ys)
                require(sampled <= 2*all_sq, "dos preimágenes", p)
                if all_sq:
                    best = max(best, Q(sampled, all_sq))
                holes += int(sampled > all_sq)
                cases += 1
    require(holes > 0, "factor de dos sin tensión")
    return cases, holes, best


def moments():
    checks = strict = 0
    # Versión discreta de la proyección usada antes de (8).
    # Las diferencias entre las dos energías son cuadrados exactos.
    for p in (3, 5, 7, 11):
        for h in range(11):
            a = [(j*j+h*j-(h % 4)) % 13 - 6 for j in range(p)]
            total = p*sum(x*x for x in a) - sum(a)**2
            units = (p-1)*sum(x*x for x in a[1:]) - sum(a[1:])**2
            require((p-1)*total-p*units == ((p-1)*a[0]-sum(a[1:]))**2,
                    "medias retiradas", p, h)
            checks += 1
            strict += int(units < total)
    require(40*Q(1, 20) == 2 and 80*Q(3, 1000) == Q(24, 100),
            "coste de excepciones")
    require(Q(999, 1000) > 1-Q(3, 1000), "pérdida en el factor común")
    require(Q(1, 20) - 1 - 2*Q(999, 1000) == -Q(2948, 1000), "frecuencia")
    return checks, strict


def cube(broken):
    q, step = 2000464759, 15000017
    jumps = (6, 24, 96)
    offsets = [sum(b for i, b in enumerate(jumps) if m >> i & 1)
               for m in range(8)]
    labels = [q + step*b for b in offsets]
    mask = [(m & (m >> 1)).bit_count() % 2 == 0 for m in range(8)]
    require(prime(step) and gcd(step, q) == 1, "paso de base")
    require([prime(p) for p in labels] == mask, "patrón")
    require(max(labels) < 2*q, "bloque")
    require(all(sum(c*v for c, v in zip(l, jumps)) for l in
                product(range(-3, 4), repeat=3) if any(l)), "relación")
    w = pow(q, -1, step**2)
    N = 50*max(labels)**2
    n = 10*N
    checks = 0
    for t in (2, 3, 5):
        for off, p, good in zip(offsets, labels, mask):
            require(gcd(t, p) == 1, "reducida", p, t)
            a = t*pow(step**2, -1, p) % p
            slope = w if broken else w*w
            angle = -Q(t*w, step**2) + Q(t*slope*off, step)
            err = Q(t, p*step*step)
            require((Q(a, p) - angle - err).denominator == 1,
                    "pendiente de (12)", "paso", step, "t", t, "b", off,
                    "a", a, "q", p)
            require(gcd(a, p) == 1, "reducción", a, p)
            # Picos de altura a lo sumo uno solo para los seis primos.
            require(err*max(labels)**2 < Q(1, 2), "cercanía")
            near = (7*N*err)**2/2 if good else Q(0)
            tail = Q(8*max(labels)**4, N*N)
            require(near+tail < Q(1, 100), "cola angular", p, near, tail)
            checks += 1
    return q, step, n, checks


def short_steps():
    # Identidad exacta tras dos diferencias mixtas. Se usan
    # perturbaciones racionales de frecuencias en cada vértice.
    def dist(x):
        return min(x % 1, (-x) % 1)

    done = 0
    for p in (31, 37, 41):
        for h in permutations((1, 2, 3)):
            i, j, k = h
            for a in (1, p//2, p-1):
                for den in (p, p+7):
                    c = Q(a, p)
                    s = [Q(t*t+3*t, den) for t in h]
                    err = {}
                    for m in range(8):
                        pm = p + sum(t for r, t in enumerate(h) if m >> r & 1)
                        xm = c + sum(t for r, t in enumerate(s) if m >> r & 1)
                        err[m] = pm*xm
                    def mixed(r, t):
                        return err[r+t]-err[r]-err[t]+err[0]
                    comb = j*mixed(1, 4)+i*mixed(2, 4)-k*mixed(1, 2)
                    require(comb == 2*i*j*s[2], "mixtas")
                    require(2*i*j*(err[4]-err[0])-(p+k)*comb == 2*i*j*k*c,
                            "cancelación de tres pasos")
                    require(dist(2*i*j*k*c) <= (4*i*j+4*(p+k)*(i+j+k))
                            * max(dist(t) for t in err.values()), "distancias")
                    done += 1
    return done


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    a = cube(bool(sys.argv[1:]))
    print("CONTROL_OK cubo", *a, "varianzas", *square_weights(),
          "proyecciones", *moments(), "pasos", short_steps())


if __name__ == "__main__":
    main()
