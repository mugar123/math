"""Contrastes exactos para la lectura de B-274. No se importa el programa de autor."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def sign(mask):
    return (-1) ** ((mask & (mask >> 1)).bit_count())


def cube(q, ell, jumps, menu, only_primes=False, squares=False):
    """Recuperar los numeradores desde las fases exactas, sin calcular la pendiente."""
    masks = range(1 << len(jumps))
    den = [q + ell * sum(b for i, b in enumerate(jumps) if m >> i & 1)
           for m in masks]
    require(max(den) < 2 * min(den) and prime(ell), "bloque", den)
    require([prime(d) for d in den] == [sign(m) > 0 for m in masks],
            "patrón de primos", den)
    require(len(set(den)) == len(den), "repetición", den)
    mod = ell ** 2
    roots = {p: {j * j % p for j in range(1, p)}
             for p in den if squares and prime(p)}
    tests = 0
    table = []
    for t in menu:
        # El mutante solo retira divisores en las esquinas de signo positivo.
        if any(d % t == 0 for d in den if not only_primes or prime(d)):
            continue
        ph = [(-t * pow(d, -1, mod)) % mod for d in den]
        row = []
        for m, d in enumerate(den):
            base = ph[0] + sum(ph[1 << i] - ph[0]
                               for i in range(len(jumps)) if m >> i & 1)
            require((ph[m] - base) % mod == 0, "fase no afín", t, d)
            a, rest = divmod(ph[m] * d + t, mod)
            require(rest == 0 and 0 < a < d, "identidad (12)", t, d)
            require(gcd(a, d) == 1, "t", t, "fracción", a, "/", d,
                    "denominador reducido", d // gcd(a, d))
            if d in roots:
                require(len(roots[d]) * 2 == d - 1, "media de cuadrados", d)
                row.append(int(a in roots[d]))
            tests += 1
        table.append(row)
    return tests, table


def square_cost():
    # Comparar directamente las dos medias de cuadrados, con normalización.
    tests = excess = 0
    peak = Fraction()
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        units = range(1, p)
        menus = ([a for a in units if prime(a)][:3], [1, 2], [1])
        for h in units:
            chosen = {a for a in units if a < h or (a+h) % 4 == 0}
            mean = Fraction(len(chosen), p-1)
            for menu in menus:
                def error(y):
                    count = sum((t * pow(y, -1, p)) % p in chosen for t in menu)
                    return (Fraction(count, len(menu)) - mean)**2

                full = sum(error(y) for y in units) / (p-1)
                sampled = sum(error(y*y) for y in units) / (p-1)
                require(sampled <= 2*full <= 2*mean*(1-mean), "varianzas", p, h)
                if p == 5 and h == 2 and menu == [1, 2]:
                    require((full, sampled) == (Fraction(1, 8), Fraction(1, 4)),
                            "igualdad en el coste", full, sampled)
                tests += 1
                excess += int(sampled > full)
                peak = max(peak, sampled)
    return tests, excess, str(peak)


def local_sieve():
    # Dos formas con una variable común. El caso p | ell pierde rango.
    tests = 0
    for p in (5, 7, 11, 13):
        for ell in (p, 17, 1000000007):
            counts = [[0] * p for _ in range(p)]
            for j, x, y in product(range(p), repeat=3):
                a, b = ((1 + 6 * (j + ell * v)) % p for v in (x, y))
                counts[a][b] += 1
            for i, row in enumerate(counts):
                for h, n in enumerate(row):
                    goal = p if ell % p else p * p * int(i == h)
                    require(n == goal, "rango local", p, ell, i, h)
                    tests += 1
    return tests


def exclusions():
    # Caja pequeña, con W=30, ell=7, M=3, k=2 y P=5000.
    # Se retiran solo los compuestos de la cuarta esquina.
    forbidden = {6973, 7543, 8143}
    require(all(not prime(d) for d in forbidden), "exclusión prima")
    primes = {p for p in range(5000, 10001) if prime(p)}
    kept = {p for p in primes if 6260 <= p <= 8740}
    out = {}
    for c in (13, 19):
        rows = [v for v in range(5000, 8741) if v % 30 == c]
        per_class = sum(d % 30 == c for d in forbidden)
        good = left = 0
        for a, b, d, e in product((1, 2, 3), repeat=4):
            shifts = [210 * (x + y) for x in (a, b) for y in (d, e)]
            for h in shifts:
                hits = sum(v + h in forbidden for v in rows)
                require(hits <= per_class, "coste sobre j", c, h)
                require(sum(v + h in kept for v in rows) ==
                        sum(p % 30 == c for p in kept), "borde", c, h)
            if len(set(shifts)) < 4:
                continue
            for v in rows:
                u, w, y, z = [v + h for h in shifts]
                if u in kept and w in kept and y in kept and z not in primes:
                    good += 1
                    left += int(z not in forbidden)
        out[c] = (good, left)
    require(out == {13: (16, 0), 19: (80, 80)}, "clases y compuestos", out)
    return out


def rotate(x, y, k):
    return ((x, y), (-y, x), (-x, -y), (y, -x))[k % 4]


def wave(weights):
    """Cuatro raíces de la unidad por coordenada. Escala entera de (16), (17), (21)."""
    size = len(weights)
    k = size.bit_length() - 1
    masks = range(size)
    total = imag = positive = removed = 0
    for grid in product(range(4), repeat=k):
        a = b = c = d = r = s = v = w = 0
        for m in masks:
            phase = sum(z for i, z in enumerate(grid) if m >> i & 1)
            x, y = rotate(1, 0, phase)
            a += x
            b += y
            x *= sign(m)
            y *= sign(m)
            r += x
            s += y
            c += x * weights[m]
            d += y * weights[m]
            last = 1 if m < size // 2 else -1
            v += last * x
            w += last * y
        require(r*r + s*s + v*v + w*w == 2*size, "paralelogramo", grid)
        real = other = norm = 0
        for j in range(4):
            z = max(0, rotate(a, b, j)[0])
            x, y = rotate(c, d, j)
            real += z * x
            other += z * y
            norm += z*z
            positive += int(z*z >= size)
            removed += z*z if z*z < size else 0
        require((real, other, norm) == (a*c + b*d, a*d - b*c, a*a + b*b),
                "portadora y conjugación", grid)
        total += real
        imag += other
    signed = sum(sign(m) * weights[m] for m in masks)
    require((total, imag) == (4**k * signed, 0), "correlación", weights)
    # La media de |1+z|/sqrt(2) en esta malla es (2+sqrt(2))/4 < 7/8.
    require(positive * 8**k <= 4**(k+1) * 7**k and
            removed * 8**k <= size * 4**(k+1) * 7**k, "recorte", k)
    return signed


def boundary():
    # Núcleo asimétrico real. Las dos cuentas coinciden en J_2N.
    n, radius = 29, 4
    kernel = {-3: -2, -1: 1, 0: 2, 1: 3, 3: -1}
    f = {j: (j*j + 2*j) % 5 - 2 for j in range(1, n+1)}
    adj = {-j: a for j, a in kernel.items()}

    def apply(k, g, x):
        return sum(a * g.get(x-j, 0) for j, a in k.items())

    def interior(x, r):
        return r < x <= n-r

    reflected = {n+1-j: a for j, a in f.items()}
    y = {j: apply(kernel, f, j) for j in f if interior(j, radius)}
    misses = 0
    for j in f:
        require(apply(adj, f, j) == apply(kernel, reflected, n+1-j),
                "adjunto", j)
        if not interior(j, radius):
            continue
        full = sum(a * apply(kernel, f, j+h) for h, a in kernel.items())
        if full != apply(adj, y, j):
            require(not interior(j, 2*radius), "producto truncado", j)
            misses += 1
    require(misses > 0, "sin diferencia al ensanchar el interior")
    return misses


def divisors(q):
    return [d for d in range(1, q+1) if q % d == 0]


def mobius(q):
    factors = [p for p in divisors(q) if prime(p)]
    return 0 if any(q % (p*p) == 0 for p in factors) else (-1)**len(factors)


def projections():
    # Anexo de lectura. Retirar los caracteres inducidos por inclusión y exclusión.
    tests = 0
    for q in range(2, 91):
        units = [a for a in range(q) if gcd(a, q) == 1]
        for j in range(4):
            coeff = [(j*a + a*a + 3*j*j) % 11 - 5 for a in range(q)]
            mul = add = 0
            for d in divisors(q):
                mu = mobius(q // d)
                phi = sum(gcd(i, d) == 1 for i in range(d))
                a = [0] * d
                b = [0] * d
                for i in units:
                    a[i % d] += coeff[i]
                for i, value in enumerate(coeff):
                    b[i % d] += value
                mul += mu * phi * sum(x*x for x in a)
                add += mu * d * sum(x*x for x in b)
            require(0 <= q * mul <= len(units) * add, "proyecciones", q, j)
            tests += 1
    return tests


def induced():
    # Anexo de lectura. Caracteres cuadráticos y la reducción al conductor.
    cases = changed = largest = 0
    for q in range(3, 91):
        divs = divisors(q)
        roots = sum((x*x - 1) % q == 0 for x in range(q))
        bound = 2 ** (1 + sum(prime(x) for x in divs))
        require(roots <= bound, "raíces cuadradas", q, roots)
        largest = max(largest, roots)
        for p in divs:
            if p < 3 or not prime(p):
                continue

            def chi(t):
                if t % p == 0:
                    return 0
                return 1 if pow(t, (p-1)//2, p) == 1 else -1

            for size in (8, 39, 101):
                window = range(size+1, 2*size+1)
                count = sum(chi(t) for t in window if gcd(t, q) == 1)
                induced_sum = 0
                for d in divs:
                    sub = range(size//d + 1, 2*size//d + 1)
                    induced_sum += mobius(d) * chi(d) * sum(chi(t) for t in sub)
                require(count == induced_sum, "Möbius", q, p, size)
                cases += 1
                changed += int(count != sum(chi(t) for t in window))
    require(changed > 0 and largest > 2, "caracteres compuestos", changed, largest)
    return cases, changed, largest


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    a, table = cube(20963, 307, (2, -6, 18), (5, 11, 13),
                    only_primes=bool(sys.argv[1:]), squares=True)
    require(all(sum(col) == 1 for col in zip(*table)) and
            [sum(row) for row in table] == [5, 1], "una media, no seis", table)
    a2, aligned = cube(19121, 307, (6, 24, 20), (11, 13), squares=True)
    require(aligned == [[1]*6, [0]*6], "cubo tras fijar t", aligned)
    b, _ = cube(2000464759, 15000017, (6, 24, 96), (2, 3, 5))
    require(a == a2 == 16 and b == 24, "cuenta de vértices")
    scores = []
    for row in table:
        for composite in (0, 1):
            it = iter(row)
            weights = [2 * next(it) if sign(m) == 1 else composite
                       for m in range(8)]
            scores.append(wave(weights))
    require(scores == [10, 8, 2, 0], "signos", scores)
    wave([(7*m + 5) % 13 - 6 for m in range(32)])
    print("CONTROL_OK vértices", a, a2, b, "varianzas", square_cost(),
          "pares", local_sieve(), "clases", exclusions(),
          "correlaciones", scores, "bordes", boundary(), "proyecciones", projections(),
          "inducidos", induced())


if __name__ == "__main__":
    main()
