"""Control finito C-12. Las decisiones solo usan enteros y fracciones."""
from fractions import Fraction as F
from math import gcd, prod
from argparse import ArgumentParser


def exigir(ok, caso):
    if not ok:
        print("VIOLATION:", caso)
        raise SystemExit(10)


def niveles(perdida):
    z = F(1, 4)
    for u in (8, 10, 20, 40, 100, 1000, 10000, 10**6):
        r = F(1, u)
        H = F(1, 2) - perdida*r
        s = (H+r)/z
        exigir(2 < s <= 3, f"umbral u={u} perdida={perdida} s={s}")
        ahorro = 1 - (H+F(1, 2)+r/2)
        exigir(ahorro == r/4 and s-2 == r, (u, ahorro, s))
        # log(1+x) >= x/(1+x), con f >= f_0.
        cota = r/z*(s-2)/(s-1)/s
        exigir(cota >= r*r, (u, cota))
        print(f"u={u} ahorro={ahorro} ({float(ahorro):.8g}) cota*u²={cota*u*u}")
    a = F(1, 1000)
    exigir(1-3*a > F(99, 100) and (1-3*a)*F(2, 5) > z, a)
    exigir(18*a < F(1, 50) and 3*a < F(1, 50), a)


def liso(m, primos):
    for p in primos:
        while m % p == 0:
            m //= p
    return m == 1


def cruces():
    # X=10^4, X^.9 entre 3981 y 3982, y=5.
    X, y = 10000, 5
    exigir(3981**10 < X**9 < 3982**10, X)
    ps = (7, 11, 13)
    for e in (1, 7, 11, 77):
        P = [p for p in ps if gcd(e, p) == 1]
        esperado = sorted(p*m for p in P for m in range(1, X//p+1)
                          if p*m > 3981 and liso(m, (2, 3, 5)))
        obtenido = []
        for j in (2, 3, y):
            for p in P:
                for h in range(p, 100, p):
                    if h*j < 100 or not liso(h//p, [q for q in (2, 3, 5) if q <= j]):
                        continue
                    for k in range(3981//(h*j)+1, X//(h*j)+1):
                        if liso(k, [q for q in (2, 3, 5) if q >= j]):
                            obtenido.append(h*j*k)
        exigir(esperado and sorted(obtenido) == esperado, (e, len(obtenido)))
        print(f"e={e} cruces={len(obtenido)}")


def pesos(v, H, z, r, superior):
    if v and not superior and H+r <= 2*z:
        return {}
    pol = {0: 1}
    for i, a in enumerate(v):
        if superior and a > H:
            break
        exigir(a <= H, (v, H, a))
        for m, c in pesos(v[:i], H-a, a, r, not superior).items():
            mask = m | (1 << i)
            exigir(mask not in pol, (v, mask))
            pol[mask] = -c
    return pol


def truncamientos():
    # Exponentes en unidades de 1/400. Cada bit es un acierto.
    for r in (4, 20, 40):
        v = (r+1, r+2, 44, 50, 60, 70, 90, 100)
        for H in (0, 44, 100, 200-r, 200-3*r//4, 200):
            for superior in (False, True):
                pol = pesos(v, H, 100, r, superior)
                for m, c in pol.items():
                    nivel = sum(a for i, a in enumerate(v) if m >> i & 1)
                    exigir(nivel <= H and abs(c) == 1, (m, c, H, nivel))
                for x in range(1 << len(v)):
                    valor = sum(c for m, c in pol.items() if m & x == m)
                    dif = valor-int(x == 0)
                    exigir(dif >= 0 if superior else dif <= 0, (v, H, x, valor))
    print("truncamientos=9216")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    niveles(F(1) if args.self_test else F(3, 4))
    cruces()
    truncamientos()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
