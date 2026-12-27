"""B-146. Comprobaciones finitas exactas de traslaciones y medidas."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from argparse import ArgumentParser


def check(ok, detail):
    if not ok:
        print("VIOLATION:", detail)
        raise SystemExit(10)


def dist(x):
    return abs(x - round(x))


def difference(values, j):
    return sum((-1)**(j-i)*comb(j, i)*values[i] for i in range(j+1))


def shifted(d, q, a, L, j, scale=True):
    # p(x) = ((x-a)/d)^3 + (x/N + (x/N)^2 + (x/N)^3)/101
    h = d*q
    N = a+h*L
    coeff = [F(comb(3, i)*(-a)**(3-i), d**3)
             + (F(1, 101*N**i) if i else 0) for i in range(4)]
    values = [sum(t*(a+h*m)**i for i, t in enumerate(coeff))
              for m in range(1, 5)]
    B = d**3 if j < 3 and scale else 1
    lhs = dist(B*factorial(j)*h**j*coeff[j])
    rhs = B*dist(difference(values, j))
    for i in range(j+1, 4):
        # Cota válida al retirar los coeficientes racionales superiores.
        rhs += F(B, 101*N**i)*abs(difference([(a+h*m)**i for m in range(1, 5)], j))
    check(lhs <= rhs, f"traslacion d={d} q={q} a={a} L={L} j={j} B={B} lhs={lhs} rhs={rhs}")
    return rhs-lhs


def measures(n, residues):
    p, q, r = 5, 7, 11
    primes = (p, q, r)
    hits = [[int(x % t == a) for t, a in zip(primes, residues)] for x in range(1, n+1)]
    deg = [sum(z) for z in hits]
    waste = sum(max(0, d-1) for d in deg)
    pair = [u*(v+w) for u, v, w in hits]
    check(sum(deg)-sum(d > 0 for d in deg) == waste, "identidad de unión")
    check(sum(y > 0 for y in pair) <= waste, "soporte doble")
    check(sum(d for d in deg if d >= 2) <= 2*waste, "filas repetidas")
    row = [x for x in range(1, n+1) if x % p == residues[0]]
    for t, b in zip(primes[1:], residues[1:]):
        s = ((b-row[0])*pow(p, -1, t)) % t
        check(row[s::t] == [x for x in row if x % t == b], "residuo de fila")
    for step in (1, 2, 3, 4):
        for start in range(step):
            part = pair[start::step]
            err = abs(sum(part) - len(part)*(F(1, p*q)+F(1, p*r)))
            check(err < 2, f"error de pares {err} {residues}")
    return sum(pair)-sum(y > 0 for y in pair)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    shifted(5, 1, 1, 100, 2, not args.self_test)
    margins = [shifted(d, q, a, L, j)
               for d in (5, 7, 11) for q in (1, 2, 4) for a in range(d)
               for L in (20, 100, 10000) for j in (1, 2, 3)]
    excess = [measures(n, z) for n in (101, 385, 771)
              for z in product(range(5), range(7), range(11))]
    check(max(excess) > 0, "no se distinguieron parejas y posiciones")
    print(f"CONTROL_OK traslaciones={len(margins)} margen_min={min(margins)} "
          f"margen_max={float(max(margins)):.8g} perfiles={len(excess)} "
          f"max_diferencia={max(excess)}")


if __name__ == "__main__":
    main()
