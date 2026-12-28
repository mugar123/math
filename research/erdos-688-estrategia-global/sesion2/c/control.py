"""Control finito de los filtros de C, sin estimar transportes asintóticos."""

import argparse
from fractions import Fraction


def require(condition, message):
    if not condition:
        print("VIOLATION:", message)
        raise SystemExit(10)


def test_kernels(mutate):
    # La transformada del núcleo en C5 cuenta pares con diferencia j.
    tests = 0
    for p in (5, 7, 11, 17):
        for h in range(1, p):
            for m in range(1, p + 1):
                s = {i*h % p for i in range(min(2*m, p))}
                phases = [(a-b) % p for a in s for b in s]
                require(len(set(phases)) <= 4*m, "presupuesto de diferencias")
                for c in range(p):
                    for j in {(c+i*h) % p for i in range(m)}:
                        k = j if mutate else (j-c) % p
                        require(2*phases.count(k) >= len(s), "núcleo desplazado C5")
                        tests += 1
    return tests


def test_fibres():
    n = 120
    primes = (5, 7, 11)
    rows = (13, 17, 19, 23)
    intercepts = (1, 1, 6, 9)
    degree = [sum((x-z) % q == 0 for q, z in zip(rows, intercepts))
              for x in range(1, n+1)]
    excess = [max(d-1, 0) for d in degree]
    require(sum(excess) > 0, "ejemplo sin exceso")
    require(sum(d*(d-1) for d in degree) <= len(rows)*(len(rows)-1),
            "parejas de progresiones")
    # C8 por ortogonalidad aditiva con vectores reales con signo.
    v = [(-1)**i*g for i, g in enumerate(excess)]
    energy = sum(p*sum(sum(v[z::p])**2 for z in range(p))-sum(v)**2
                 for p in primes)
    gram = sum(x*y*sum(p*int((i-j) % p == 0)-1 for p in primes)
               for i, x in enumerate(v) for j, y in enumerate(v))
    require(gram == energy and energy > 0, "núcleo C8")
    roots_tested = 0
    for a in range(1, n+1):
        for b in range(a+1, n+1):
            require(degree[a-1]+degree[b-1] <= len(rows)+1,
                    "coste de dos raíces C9")
            roots_tested += 1
    # F(X) = 5(X-1)(X-6) incluye un primo de contenido.
    def poly(t):
        return 5*(t-1)*(t-6)
    left = sum(sum(excess[z::p]) for p in primes for z in range(p)
               if poly(z+1) % p == 0)
    right = sum(g*sum(poly(i+1) % p == 0 for p in primes)
                for i, g in enumerate(excess))
    require(left == right, "proyección sobre raíces C11")
    return roots_tested, energy, left


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    require(Fraction(".39") + 2*(Fraction(".20")-Fraction(".395")) == 0,
            "frontera C12")
    print("CONTROL_OK", test_kernels(args.self_test), *test_fibres())
