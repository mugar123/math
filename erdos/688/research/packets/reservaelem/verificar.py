"""B-142. Certificado racional para intervalos completos y controles finitos."""
from fractions import Fraction as F
from itertools import product
from math import comb
import argparse


def check(ok, reason):
    if not ok:
        print("VIOLATION:", reason)
        raise SystemExit(10)


def log_unit(x):
    # 1 <= x <= 2. Serie de 2 atanh(t) con resto geométrico.
    check(1 <= x <= 2, "dominio de log_unit")
    t = (x - 1) / (x + 1)
    y = sum(2 * t**j / j for j in range(1, 29, 2))
    return y, y + 2 * t**29 / (29 * (1 - t*t))


def log_upper(x):
    n = 0
    while x < 1:
        x *= 2
        n += 1
    return log_unit(x)[1] - n * log_unit(F(2))[0]


def beta_bounds():
    def poly(t):
        return 1 - t + t*t/2 - t**3/6
    l, h = log_unit(F(4, 3))
    low, high = F(749730273494, 10**12), F(749730273495, 10**12)
    check(low < poly(h) < poly(l) < high, "intervalo de beta")
    check(high * 4/3 < F(99965, 100000), "cota de D")
    check(log_unit(F(2))[1]*7 < 5 and 2**7 > 100, "log(100) < 5")
    check(F(2, 9)/(1-F(4, 300))**2 < F(1, 4), "Taylor de un punto")
    check((1-high*4/3)*F(94, 100)-F(5, 40000) > F(1, 100000),
          "margen de un punto")
    return low, high


def finite():
    # Todas las configuraciones binarias para k<=9 y todas las ternas
    # de nodos consecutivos al comienzo y extremo k como último nodo.
    count = 0
    for k in range(2, 10):
        for m in range(k-1):
            nodes = (m, m+1, k)
            for x in (F(0), F(1, 7), F(4, 5), F(99, 100), F(1)):
                for j in range(k+1):
                    y = sum(x**a * F((j-b)*(j-c), (a-b)*(a-c))
                            for a,b,c in (nodes[i:]+nodes[:i] for i in range(3)))
                    check(y <= x**j, f"interpolación {k=} {m=} {j=} {x=}")
                    count += 1
        for b in (F(1, 5), F(1, 2), F(3, 4), F(99, 100)):
            m = int((k-1)*b)
            p = k*(1-b)*(m+1-(k-1)*b)/(k-m)
            q = k*(1-b)*((k-1)*b-m)/(k-m-1)
            for d in range(3):
                lhs = sum(comb(k,j)*b**j*(1-b)**(k-j)*j**d for j in range(k+1))
                rhs = p*m**d + q*(m+1)**d + (1-p-q)*k**d
                check(lhs == rhs, f"momento {d=} {k=} {b=}")
        for bits in product(range(2), repeat=k):
            j = sum(bits)
            check(j*(j-1) == 2*sum(bits[i]*bits[h] for i in range(k)
                                    for h in range(i)), "pares")
    return count


def lower_coeffs(lo, hi, K, scale):
    weights = [0]*(K+1)
    for k in range(2, K+1):
        m = int((k-1)*lo)
        check(m == int((k-1)*hi) and m <= k-2, f"nodos {k=}")
        def p(b, c):
            return k*(1-b)*(m+1-(k-1)*c)/(k-m)
        def q(b, c):
            return k*(1-b)*((k-1)*c-m)/(k-m-1)
        for j, mass in ((m,p(hi,hi)), (m+1,q(hi,lo)), (k,1-p(lo,lo)-q(lo,hi))):
            check(mass >= 0, f"masa {k=} {j=}")
            weights[j] += (mass*scale)//(k*(k-1))
    return weights


def certify(gain):
    lo, hi = beta_bounds()
    K, scale = 200, 10**18
    weights = lower_coeffs(lo, hi, K, scale)
    # x=1-4r/3. En el centro x=A/B y en los extremos (A+-1)/B.
    B = 1500
    den = scale*B**K
    target = {}
    for i in range(10,151):
        r = F(i,1000)
        target[i] = hi*F(4,3)*(1-r+r*log_upper(r)+gain)
    gaps = []
    for i in range(10,150):
        A = B-(2*i+1)
        value = slope = 0
        for j, w in enumerate(weights):
            term = w*A**j*B**(K-j)
            value += term
            if j:
                slope += j*(term//A)
        for end, sign in ((i,1),(i+1,-1)):
            gap = F(value+sign*slope,den) - target[end]
            check(gap > 0, f"ganancia={gain} tramo={i} extremo={end} margen={float(gap):.12g}")
            gaps.append((gap,i,end))
    gap, i, end = min(gaps)
    print(f"CONTROL_OK tramos={len(gaps)//2} K={K} margen_min={float(gap):.12g} tramo={i} extremo={end} interpolaciones={finite()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    certify(F(1, 1000 if args.self_test else 100000))
