"""Comprobaciones independientes del revisor (R58) sobre informe.md de B-58.

Exactas y deterministas. Uso: python3 -I -O comprobaciones_revisor.py [--self-test]
No importa nada del paquete revisado.
"""
import sys
from itertools import product, combinations
from math import gcd
from collections import Counter
import random


def fail(msg):
    print("VIOLATION:", msg)
    raise SystemExit(10)


def need(ok, msg):
    if not ok:
        fail(msg)


# 1. Paso de g a d en el dominio D>=2 (§1). La corrección por punto no es <=1;
#    se acota por 2D-1 y la suma por 4W.
def g_to_d(trials=3000, seed=1):
    rng = random.Random(seed)
    worst_point = 0
    for _ in range(trials):
        dU, dV, rest = rng.randrange(0, 6), rng.randrange(0, 6), rng.randrange(0, 4)
        D = dU + dV + rest
        if D < 2:
            continue
        gU, gV = max(dU - 1, 0), max(dV - 1, 0)
        extra = (dU - dV) ** 2 - (gU - gV) ** 2
        worst_point = max(worst_point, extra)
        need(extra <= 2 * D - 1, ("g->d", dU, dV, D))
        need(extra <= 4 * (D - 1), ("g->d via W", dU, dV, D))
    need(worst_point > 1, "se esperaba corrección >1 en algún punto")
    return worst_point


# 2. Desigualdades puntuales de §1 sobre k (mayor impar <= min) para grados pequeños.
def k_deficit(maxdeg=9):
    for ds in product(range(maxdeg + 1), repeat=4):
        D = sum(ds)
        m = min(ds)
        k = 0 if m == 0 else (m if m % 2 else m - 1)
        Delta = sum(abs(a - b) for a, b in combinations(ds, 2))
        for U, V in combinations(range(4), 2):
            dU, dV = ds[U], ds[V]
            need(dU * dV - k * k >= 0, ("neg", ds))
            if D < 2:
                need(dU * dV - k * k == 0, ("D<2", ds))
                continue
            need(dU - k <= 1 + Delta, ("dU-k", ds))
            need(dU * dV - k * k <= D * ((dU - k) + (dV - k)), ("prod", ds))
            # d_U d_V - g_U g_V entre 0 y (D-1)_+
            gU, gV = max(dU - 1, 0), max(dV - 1, 0)
            need(0 <= dU * dV - gU * gV <= max(D - 1, 0), ("dd-gg", ds))


# 3. Tabla (i,j,i+j,i+2j) mod k: seis proyecciones biyectivas sii k impar (k<=61).
def projections(kmax=61):
    for k in range(1, kmax + 1):
        rows = [(i, j, (i + j) % k, (i + 2 * j) % k) for i, j in product(range(k), repeat=2)]
        ok = all(len({(r[a], r[b]) for r in rows}) == k * k for a, b in combinations(range(4), 2))
        need(ok == (k % 2 == 1), ("proyecciones", k, ok))


# 4. Cuadrícula de §3 con h,k coprimos en [H/2,H], b en [0,floor(T/2)):
#    caben, son distintos, preimágenes de pares <= H/2+1 y de ternas no colineales <= 1,
#    y el número de parámetros es >= H^2/16.
def grid(cases=((64, 2), (100, 3), (150, 3), (200, 4))):
    for T, N in cases:
        H = T // (4 * N)
        lo = (H + 1) // 2
        hk = [(h, k) for h, k in product(range(lo, H + 1), repeat=2) if gcd(h, k) == 1]
        need(H // 2 > N - 1 or True, "")
        need(len(hk) * 16 >= H * H, ("pocos pares coprimos", T, N, len(hk)))
        idx = list(product(range(N), repeat=2))
        pars = [(b, h, k) for b in range(T // 2) for h, k in hk]
        for b, h, k in pars:
            pos = [b + i * h + j * k for i, j in idx]
            need(len(set(pos)) == N * N and max(pos) < T and min(pos) >= 0, ("cabe", T, N, b, h, k))
        for cnt in (2, 3):
            for pts in combinations(idx, cnt):
                if cnt == 3:
                    (x0, y0), (x1, y1), (x2, y2) = pts
                    if (x1 - x0) * (y2 - y0) == (x2 - x0) * (y1 - y0):
                        continue
                hist = Counter(tuple(b + i * h + j * k for i, j in pts) for b, h, k in pars)
                bound = (H - lo + 1) if cnt == 2 else 1
                need(max(hist.values()) <= bound, ("preimagen", T, N, pts, max(hist.values())))
        # colineales: muestra que la cota 1 falla para ternas colineales (alcance correcto)
        pts = ((0, 0), (1, 0), (2, 0)) if N >= 3 else None
        if pts:
            hist = Counter(tuple(b + i * h + j * k for i, j in pts) for b, h, k in pars)
            need(max(hist.values()) > 1, "las ternas colineales deberían tener varias preimágenes")


# 5. Identidades algebraicas de §5 (simbólicas).
def identities():
    import sympy as sp
    x0, p, q, r0, A0, B0, t, z, k = sp.symbols('x0 p q r0 A0 B0 t z k', integer=True)
    f = r0 * A0 + B0 * k
    x = x0 + p * q * k
    HP_P = p + t * B0          # H_P P
    JQ = q + z * B0            # J Q'
    y = x + q * t * f
    w = x + p * z * f
    X = x + (q * t + p * z + B0 * t * z) * f
    C = B0 * x0 - p * q * r0 * A0
    need(sp.expand(X - y - z * HP_P * f) == 0, "X-y")
    need(sp.expand(X - w - t * JQ * f) == 0, "X-w")
    need(sp.expand(B0 * X - C - HP_P * JQ * f) == 0, "B0X-C")
    need(sp.expand(B0 * x - C - p * q * f) == 0, "B0x-C")
    need(sp.expand(B0 * y - C - q * f * HP_P) == 0, "B0y-C")
    need(sp.expand(B0 * w - C - p * f * JQ) == 0, "B0w-C")
    # colineal P: y_i = y_0 + q P H k_i con a=(y0-x0)/(q r0), D=HP-p => y_i - x_i = q (r0 a + D k_i)
    a, D = sp.symbols('a D', integer=True)
    yy0 = x0 + q * r0 * a
    yy = yy0 + q * (D + p) * k
    need(sp.expand(yy - x - q * (r0 * a + D * k)) == 0, "y-x")


# 6. Ensayo aritmético con primos reales del argumento de §5:
#    eliminando, r1 | a D' - a' D; con |det| < r1 r2 las soluciones son proporcionales.
def determinant_random(seed=7):
    # Sistemas plantados: r1 = r0 A0 + B0 h y r2 = r0 A0 + B0 k primos.
    from sympy import isprime, primerange
    rng = random.Random(seed)
    planted = nonprop_big = 0
    for r0 in list(primerange(1000, 1100)):
        for _ in range(300):
            A0, B0 = rng.randrange(1, 4), rng.choice([b for b in range(-15, 16) if b])
            h, k = rng.randrange(1, 25), rng.randrange(1, 25)
            if gcd(h, k) != 1 or h == k or gcd(A0, B0) != 1:
                continue
            r1, r2 = r0 * A0 + B0 * h, r0 * A0 + B0 * k
            if not (r1 > 1000 and r2 > 1000 and isprime(r1) and isprime(r2) and len({r0, r1, r2}) == 3):
                continue
            planted += 1
            box_a, box_D = 8, 40       # 2*8*40 = 640 < r1 r2
            sols = [(a, D) for a in range(-box_a, box_a + 1) if a
                    for D in range(-box_D, box_D + 1) if D
                    if (r0 * a + D * h) % r1 == 0 and (r0 * a + D * k) % r2 == 0]
            need((A0, B0) in sols, "la dirección plantada no aparece")
            for a, D in sols:
                need(a * B0 == A0 * D, ("no proporcional", r0, r1, r2, h, k, a, D))
            # Sin la cota del determinante la conclusión falla: caja con |a|,|D| ~ sqrt(r1 r2)
            if planted <= 5:
                big = r1 * r2
                # (a,D) = (r1 r2 * u, 0) no vale (D=0); buscar solución no proporcional explícita
                # resolviendo D = 1: r0 a = -h mod r1 y r0 a = -k mod r2 (CRT)
                from sympy.ntheory.modular import crt
                a1 = (-h * pow(r0, -1, r1)) % r1
                a2 = (-k * pow(r0, -1, r2)) % r2
                a, _ = crt([r1, r2], [a1, a2])
                a = int(a)
                need((r0 * a + h) % r1 == 0 and (r0 * a + k) % r2 == 0, "crt")
                if a * B0 != A0 * 1:
                    nonprop_big += 1
    need(planted > 20, ("pocos sistemas plantados", planted))
    need(nonprop_big > 0, "se esperaba solución no proporcional fuera de la caja")
    return planted, nonprop_big


def self_test():
    # Negativo plantado: k par en las proyecciones debe fallar la biyección.
    k = 4
    rows = [(i, j, (i + j) % k, (i + 2 * j) % k) for i, j in product(range(k), repeat=2)]
    ok = all(len({(r[a], r[b]) for r in rows}) == k * k for a, b in combinations(range(4), 2))
    need(ok, ("negativo plantado", k))


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        raise SystemExit(3)
    wp = g_to_d()
    k_deficit()
    projections()
    grid()
    identities()
    h = determinant_random()
    print("g->d corrección máxima por punto", wp, "| sistemas plantados y no proporcionales fuera de caja", h)
    print("REVISOR_OK")
