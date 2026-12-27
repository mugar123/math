"""B-213. Comprobación racional de los planes para las dos perturbaciones."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import sys
import lzma
import json

W, S, H = 10**14, 10**26, 10**20
C0, C1 = F(148821703710, 10**12), F(14923041, 10**8)
PLUS, MINUS = 11, 14


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def log_piece(p, q):
    # Suma 24 monomios positivos de 2 atanh(z), 0 ≤ z ≤ 1/3.
    a, b = p-q, p+q
    check(0 <= 3*a <= b, "argumento")
    lo = sum((2*H*a**i)//(i*b**i) for i in range(1, 49, 2))
    return lo, lo+25


@lru_cache(maxsize=16384)
def logs(p, q):
    check(0 < q <= p, "logaritmo", p, q)
    k = (p//q).bit_length()-1
    x, y = log_piece(p, q*2**k)
    a, b = log_piece(2, 1)
    return x+k*a, y+k*b


def table(tag):
    data = Path(__file__).with_name(tag+".json.xz").read_bytes()
    check(len(data) <= 1500000, "peso")
    decoder = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=16*1024**2)
    raw = decoder.decompress(data, max_length=4000000)
    check(decoder.eof and len(raw) < 4000000 and not decoder.unused_data, "envoltura")
    return json.loads(raw)


def verify(tag, scale, mutate=False):
    n, low, paths, single, caps, uniform = table(tag)
    check(n == 3840 and low == 2, "corte")
    check(len(caps) == n-low and len(uniform) <= n-low and len(single) == n//2,
          "tamaños")
    check(all(type(z) is int and z >= 0 for row in (single, caps, uniform) for z in row),
          "datos enteros")
    if mutate:
        caps[0] = 8*W
    mass = [0]*low + caps
    cost = 0
    for i in range(low, n):
        if scale > 0:
            floor = logs(n, i+1)[0]
            check((mass[i]-W)*scale*H <= W*floor, "exceso de marginal positiva", i)
        else:
            top = logs(n, i)[1]
            check((W-mass[i])*(-scale)*H >= W*top, "exceso de marginal negativa", i)
        if i-low < len(uniform):
            mass[i] -= uniform[i-low]
        check(mass[i] >= 0, "fase uniforme", i)
        cost += mass[i]*logs(i+1, i)[1]
    diff = [0]*(n+1)
    terms = 0
    for row in paths:
        check(len(row) == 5 and all(type(z) is int for z in row), "fila")
        k, d, a, b, weight = row
        check(low <= k < k+d <= n and weight > 0, "intervalo")
        check(0 <= a <= k and 0 <= a+b <= k+d, "origen")
        for i in range(k, k+d):
            mass[i] -= weight
        for j in range((n-1-a)//k+1):
            x = a+j*k
            v = b+j*d
            y = min(n, x+v)
            check(v != 0 and 0 <= y <= n, "trayectoria")
            q = S*weight*d//(2*W*abs(v))
            l, r = sorted((x, y))
            diff[l] += q
            diff[r] -= q
            diff[n-r] += q
            diff[n-l] -= q
            terms += 1
    check(min(mass) >= 0 and sum(mass) >= sum(single), "presupuesto")
    total = 0
    profile = []
    for i in range(n):
        total += diff[i]
        profile.append(total+single[min(i, n-1-i)]*S//(2*W))
    margin = F(min(profile), S)-F(cost, W*H)
    print(tag, "filas", len(paths), "segmentos", terms, "margen x 10^12", int(margin*10**12))
    return margin


def mesh():
    # Identidad en las celdas discretas y reducción de fase tras una media de caja.
    total = 0
    for n in range(2, 23):
        v = [(3*i*i+7*n+i) % 31 for i in range(n)]
        for p in range(2, n+1):
            sums = [sum(v[i::p]) for i in range(p)]
            for h in (1, 2, 5, 11):
                shifted = [sum(sums[(i-j) % p] for j in range(h)) for i in range(p)]
                check(max(shifted) <= h*max(sums), "fase desplazada")
                check(sum(shifted) == h*sum(v), "masa")
                total += 1
    return total


def main():
    check(2*H*9 < 49*8*3**49, "resto de atanh")
    check(F(2, 3)-F(logs(5, 3)[1], H) > C1, "norma suprema")
    m1 = verify("aumento", PLUS, "--self-test" in sys.argv)
    m2 = verify("descenso", -MINUS)
    gap = C1-C0
    ratio = F(8, 3)/gap
    z = 2*F(logs(ratio.numerator, ratio.denominator)[1], H)
    check(z >= MINUS and MINUS > F(logs(1920, 1)[1], H), "extremos")
    # Se usa z como cota superior del punto de cruce.
    tail = gap*(z-MINUS+2)
    lo = PLUS*(m1-C1)
    hi = MINUS*(C1-m2)+tail
    print("extremos x 10^9", int(lo*10**9), -((-hi*10**9)//1),
          "cola x 10^9", -((-tail*10**9)//1))
    check(m1 > F(156935076817, 10**12) and m2 > F(140340899297, 10**12),
          "márgenes declarados")
    check(tail < F(2275140, 10**9), "cola certificada")
    low, high = F(847513, 10**7), F(1267283, 10**7)
    check(lo > low and hi < high, "momento")
    from math import factorial
    e0 = sum(F(1, factorial(i)) for i in range(17))
    e1 = e0+F(2, factorial(17))
    check((low+C0*C0/2)/e1 > F(352521, 10**7), "coeficiente inferior")
    check((high+C1*C1/2)/e0 < F(507171, 10**7), "coeficiente superior")
    print("CONTROL_OK", mesh(), "medias")


if __name__ == "__main__":
    main()
