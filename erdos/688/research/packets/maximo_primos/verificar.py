"""Contrastes finitos con enteros y fracciones, sin simulación de los límites."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def sign(q, r, l):
    if not r % q:
        return -1 if l % q else 0
    return 1 if l * pow(r, -1, q) % q < (q + 1) // 2 else -1


def plane(broken):
    cases = 0
    for q in (3, 5, 7, 11, 13, 17, 19):
        pts = list(product(range(q), repeat=2))
        f = {(i, j): sign(q, -j, i) for i, j in pts}
        require(sum(f.values()) == 0 and sum(v*v for v in f.values()) == q*q - 1,
                "balances", q)
        # Comparamos los dos lados de la transformada en Z[X]/(1+...+X^(q-1)).
        # El mutante no divide la segunda coordenada por la primera no nula.
        for r, l in pts:
            coeff = [0] * q
            for (i, j), y in f.items():
                coeff[(-i*r - j*l) % q] += y
            expected = q * sign(q, 1 if broken and r else r, l)
            require(coeff[0] - coeff[1] == expected and len(set(coeff[1:])) == 1,
                    "dirección de Fourier", q, (r, l), coeff[0] - coeff[1], expected)
            cases += 1
        # En la inversa se quita la constante de Y y se conservan todos
        # los modos de signo positivo, incluida aquí la dirección vertical si lo es.
        positive = [(r, l) for r, l in pts if sign(q, r, l) == 1]
        for i, j in pts:
            coeff = [0] * q
            for r, l in positive:
                coeff[(i*r + j*l) % q] += q
            rhs = q*q * (f[i, j] + q * int(i == j == 0)) - q
            require(2 * (coeff[0] - coeff[1]) == rhs and len(set(coeff[1:])) == 1,
                    "inversa y constante", q, i, j)
    return cases


def forms():
    total = largest = 0
    for mask in range(32):
        anchors = [-4, -3, 3]
        selected = anchors + [i-2 for i in range(5) if mask >> i & 1]
        supports = set()
        for j in selected:
            others = [i for i in selected if i != j]
            for w in product((0, 1), repeat=len(others)):
                supp = frozenset((i, bit) for i, bit in zip(others, w) if i-j)
                require(len(supp) == len(others) and supp not in supports,
                        "formas proporcionales", selected, j, w)
                supports.add(supp)
        require(len(supports) == len(selected) * 2**(len(selected)-1),
                "recuento de formas", selected)
        largest = max(largest, len(supports))
        total += len(supports)
    # Con dependencia de tres formas, los términos del factor de Euler
    # en dos o más índices usan la probabilidad conjunta, no independencia.
    cases = 0
    for p in (7, 11, 13, 17):
        for shift in range(3):
            rows = [tuple((1 + 6*(a+j*d) + (shift if j == 2 else 0)) % p == 0
                          for j in range(3)) for a, d in product(range(p), repeat=2)]
            for mask in range(1, 8):
                idx = [j for j in range(3) if mask >> j & 1]
                count = sum(all(row[j] for j in idx) for row in rows)
                target = p if len(idx) == 1 else int(len(idx) == 2 or not shift)
                require(count == target, "factor local", p, shift, idx, count)
                cases += 1
    return total, largest, cases


def progressions():
    bases = [100000159223, 100000265483, 100000342213]
    factors = [29, 31, 37, 41, 43, 47, 53, 59]
    modes = list(product((-2, -1, 1, 2), range(-2, 3)))
    jumps = sorted({-12*l // r for r, l in modes})
    require(jumps == [-24, -12, -6, 0, 6, 12, 24], "pasos", jumps)
    tests = {b+t: prime(b+t) for b in bases for t in jumps}
    D = max(tests)
    N = 200 * D**2
    require(all(prime(f) for f in factors), "numeradores")
    freqs, hits = [], []
    for k, f in enumerate(factors):
        b = bases[k % len(bases)]
        for r, l in modes:
            t = -12*l // r
            p = b+t
            require(r*t == -12*l and gcd(r*f, p) == 1, "reducción", r, l, f, p)
            require(tests[p] == (sign(3, r, l) == 1), "patrón", b, r, l, p)
            if k < len(bases) and tests[p]:
                hits.append(p)
            theta = Q(f*(r*b + 12*l), b*b)
            diff = Q(r*f, p) - theta
            require(diff == Q(r*f*t*t, b*b*p), "linealización", b, r, l)
            require(abs(diff) * D*D < Q(1, 2), "centro próximo", p)
            require((7*N*diff)**2/2 + Q(8*D**4, N*N) < Q(1, 1000),
                    "error del símbolo", p, r, l)
        for r, l in product(range(-6, 7), repeat=2):
            if r or l:
                theta = Q(f*(r*b + 12*l), b*b)
                require(0 < abs(theta) < Q(1, 4), "modo nulo", b, r, l)
                if r == 0:
                    require(abs(theta)*D < Q(1, 2), "sin portadora", l)
                freqs.append(theta % 1)
    freqs.sort()
    gaps = [y-x for x, y in zip(freqs, freqs[1:] + [1+freqs[0]])]
    require(min(gaps)*D*D >= 1, "colisión entre bloques", min(gaps))
    # Contraste del orden de elección con pesos iguales en los modos retenidos.
    donors = sorted(set(hits))
    require(len(donors) == 12, "primos de las tres progresiones")
    mass = sum(1/Q(p) for p in donors)
    scores = []
    for choice in combinations(donors, 6):
        cost = sum(1/Q(p) for p in choice)
        require(abs(cost - mass/2) < 1/Q(min(donors)), "mitad del ensayo", choice)
        scores.append(tuple(sum(p in choice for p in hits if abs(p-b) <= 24)
                            for b in bases))
    require(all(min(row[i] for row in scores) == 0 for i in range(3))
            and min(map(sum, scores)) > 0, "una progresión o una mezcla")
    return len(tests), len(freqs), len(scores), min(map(sum, scores)), len(hits)


def edge():
    count = 0
    for n in range(41, 98):
        for N in range(3, n//3 + 1):
            m = (N-1)//2
            for shift in (0, m, -m):
                # Coeficientes de P_m trasladados en la malla, multiplicados por m.
                tri = [0]*n
                for a, b in product(range(m), repeat=2):
                    tri[(a - b + shift) % n] += 1
                require(sum(tri) == m*m and not any(tri[N:n+2-N]),
                        "triángulo en el borde", n, N, shift)
                count += 1
    lo_pi = 16*(Q(1, 5)-Q(1, 375)) - Q(4, 239)
    root = Q(1414, 1000)
    require(root*root < 2 and (1+root)/(1+4/lo_pi) > Q(106, 100),
            "margen del borde")
    require((1-Q(1, 3))/16 > Q(1, 6)**2, "mitades y ventanas")
    return count


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    print("CONTROL_OK plano", plane(bool(sys.argv[1:])), "formas", *forms(),
          "progresiones", *progressions(), "borde", edge())


if __name__ == "__main__":
    main()
