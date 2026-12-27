"""B-140. Comprobaciones finitas exactas, independientes de Lean."""
import argparse
from itertools import combinations
from math import prod
from fractions import Fraction


def require(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def check_progression(d, a, q, length):
    count = sum(x % d == 0 for x in range(a, a + length*q, q))
    error = abs(d*count - length)
    require(error < d, f"d={d} a={a} q={q} L={length} count={count} error_scaled={error}")
    return Fraction(d-error, d)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    # En el ensayo adversario se sustituye un divisor impar por uno par.
    check_progression(2 if args.self_test else 7, 2, 2, 40)
    primes = (7, 11, 13, 17)
    n = 4**7
    coeff = {prod(sub): (-1)**j for j in range(4)
             for sub in combinations(primes, j)}
    require(prod(primes) > n and max(coeff) <= n//4, "soporte")
    values = [0]*(n+1)
    for d, c in coeff.items():
        for m in range(d, n+1, d):
            values[m] += c
    for m in range(1, n+1):
        require(values[m] == int(all(m % p for p in primes)), f"m={m}")
    center = sum(Fraction(c, d) for d, c in coeff.items())
    trials, margin = 0, Fraction(1)
    for q in range(1, 5):
        for a in range(1, 33):
            limit = (n-a)//q + 1
            for length in sorted({1, 2, 3, 7, 31, 99, 511, limit-1, limit}):
                for d in coeff:
                    margin = min(margin, check_progression(d, a, q, length))
                    trials += 1
                total = sum(values[a:a+q*length:q])
                require(abs(total-center*length) < len(coeff), f"suma {a} {q} {length}")
    print(f"CONTROL_OK n={n} divisores={len(coeff)} recuentos={trials} "
          f"margen_min={margin} aprox={float(margin):.9f}")


if __name__ == "__main__":
    main()
