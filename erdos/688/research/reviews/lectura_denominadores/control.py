"""B-278. Contrastes aritméticos independientes, sin aproximaciones numéricas."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt, prod
import sys


def require(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def times(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(a, w):
    return a[0]*w, a[1]*w


def bar(a):
    return a[0], -a[1]


def norm(a):
    return a[0]**2+a[1]**2


def total(seq):
    u = (0, 0)
    for v in seq:
        u = plus(u, v)
    return u


def multiply(seq):
    u = (1, 0)
    for v in seq:
        u = times(u, v)
    return u


def subsets(seq):
    for j in range(len(seq)+1):
        yield from combinations(seq, j)


def tensor(mutate):
    # En (6) pruebo directamente todos los cambios de coordenadas físicos
    # sobre (Z/Q)^2. La otra cuenta usa solo las medias por divisibilidad.
    cases = changes = imaginary = 0
    for r, factors in ((1, (2, 3)), (3, (2,)), (2, (3,)), (1, (3,))):
        q = r*prod(factors)
        grid = list(product(range(q), repeat=2))
        mats = {p: [(a, b, c, d) for a, b, c, d in product(range(p), repeat=4)
                    if (a*d-b*c) % p] for p in factors}
        transforms = list(product(*(mats[p] for p in factors)))
        changes += len(transforms)
        for u, v in (((3, 0), (1, 1)), ((2, 2), (-1, 2))):
            def value(x, y):
                if x % r or y % r:
                    return 0, 0
                return multiply(u if 2*((x % p)+p*(y % p)) < p*p else v
                                for p in factors)
            a = {xy: value(*xy) for xy in grid}
            dual = {xy: scale(bar(z), norm(z)) for xy, z in a.items()}
            corr = {(i, j): total(times(a[(x-i) % q, (y-j) % q], dual[x, y])
                                  for x, y in grid) for i, j in grid}
            z = {}
            for p in factors:
                hi, lo = (p*p+1)//2, p*p//2
                w = plus(scale(u, hi), scale(v, lo))
                t = plus(scale(u, hi*norm(u)), scale(v, lo*norm(v)))
                den = p*p*(hi*norm(u)**2+lo*norm(v)**2)
                z[p] = plus((1, 0), scale(times(w, bar(t)), F(-1, den)))
                require(z[p][1] != 0, "peso real", p)
            for kernel in ({-5: (1, -2), -2: (1, 0), 3: (-2, 1), 6: (1, 2)},
                           {-7: (2, 2), 1: (1, -2), 2: (3, -1), 11: (-1, 3)}):
                def pair(h, k):
                    # El segundo retardo es -k. El mutante omite conjugar K(k).
                    offset = (0, 0)
                    for matrices in transforms:
                        x, y = h*(q//r)*pow(q//r, -1, r), -k*(q//r)*pow(q//r, -1, r)
                        for p, (aa, b, c, d) in zip(factors, matrices):
                            e = (q//p)*pow(q//p, -1, p)
                            x += e*(aa*h-b*k)
                            y += e*(c*h-d*k)
                        offset = plus(offset, corr[x % q, y % q])
                    return times(offset, times(kernel[h], kernel[k] if mutate else bar(kernel[k])))
                direct = scale(total(pair(h, k) for h, k in product(kernel, repeat=2)),
                               F(1, len(transforms)*corr[0, 0][0]))
                spectral = (0, 0)
                for active in subsets(factors):
                    def square(rest):
                        den = r*prod(rest)
                        return norm(total(a for h, a in kernel.items() if h % den == 0))
                    num = sum((-1)**(len(active)-len(rest))*prod(rest)**2*square(rest)
                              for rest in subsets(active))
                    mean = F(num, prod(p*p-1 for p in active))
                    weight = multiply(z[p] if p in active else plus((1, 0), scale(z[p], -1))
                                      for p in factors)
                    spectral = plus(spectral, scale(weight, mean))
                require(direct == spectral, "adjunto", q, direct, spectral)
                imaginary += int(direct[1] != 0)
                cases += 1
    require(imaginary > 0, "contracción siempre real")
    return cases, changes, imaginary


def restore():
    # (8) -> (9). Muestreo con reposición, z=(17-6i)/34, r=4.
    # Multiplico todo por 34^k (210 H)^k log(n).
    n, primes = 84, (2, 3, 5, 7)
    weights = {p: 210//p for p in primes}
    w = sum(weights.values())
    k = 3
    z = (17, -6)
    exact = shortened = (0, 0)
    kernel = {1: -2, 6: 3, 12: 7, 30: -2, 36: 5, 49: -3, 60: 1, 84: 4}
    b = {q: sum(a for h, a in kernel.items() if h % q == 0)**2 for q in range(1, n+1)}
    for j in range(k+1):
        full = good = 0
        for trial in product(primes, repeat=k):
            m = prod(weights[p] for p in trial)
            for idx in combinations(range(k), j):
                group = [trial[i] for i in idx]
                if len(set(group)) != j:
                    continue
                d = prod(group)
                for r in range(1, n//d+1):
                    term = F(m*b[r*d], r)
                    full += term
                    if len(set(trial)) == k and gcd(prod(trial), r) == 1:
                        good += term
        rhs = 0
        for q in b:
            count = sum(q % p == 0 for p in primes)
            ordered = prod(range(count-j+1, count+1)) if count >= j else 0
            rhs += F(ordered*b[q], q)
        rhs *= comb(k, j)*210**j*w**(k-j)
        require(rhs == full and full > good, "reposición", j, full, rhs, good)
        factor = multiply([z]*j+[bar(z)]*(k-j))
        exact = plus(exact, scale(factor, full))
        shortened = plus(shortened, scale(factor, good))
    require(exact != shortened, "omite reposición")
    return k+1


def dilation_dual():
    # Transpuesta de las columnas de orden alto en (15), r=3, sin dividir por T.
    cases = hits = power = 0
    for q, length in product(range(5, 65), (4, 9, 15, 24)):
        for cutoff in (2, 4):
            seq = range(1, length+1)
            cols = [[a*t % q for t in seq] for a in range(q) if q//gcd(q, a) > cutoff]
            row = Counter(i for col in cols for i in col)
            height = max(row.values())
            bound = (length+cutoff)//(cutoff+1)
            require(height <= sum(gcd(q, t) for t in seq), "fila", q, length)
            require(all(max(Counter(c).values()) <= bound for c in cols), "columna")
            hits += int(row[0] != 0)
            for v in ([int(t == 0) for t in range(q)],
                      [((3+t)**3 % 9)-4 for t in range(q)],
                      [gcd(q, t) for t in range(q)]):
                out = [sum(v[t] for t in col) for col in cols]
                lhs = sum(abs(a)**3 for a in out)**2
                base = length**3*sum(a*a for a in v)**3
                require(lhs <= bound*height**2*base, "dual", q, length, cutoff)
                power += int(sum(a*a for a in out) > length**2*sum(a*a for a in v))
                cases += 1
    require(min(hits, power) > 0, "ninguna colisión en la transpuesta")
    return cases, hits, power


def sieve():
    # La caja completa se contrasta con la criba por primo, solapada con
    # las listas. Se limpian los denominadores H y U en los dos lados.
    primes, sift = (2, 3, 5), (3, 5)
    m = prod(primes)
    cases = repeated = overlap = excess = changed = 0
    for pinned in (None, 0, 1, 6, 11, -7):
        def grid(t):
            origins = range(t) if pinned is None else (pinned,)
            for h, x, y in product(origins, range(t), range(t)):
                yield h, h+7*x, h+7*y, h+7*x+7*y
        indices = tuple(range(int(pinned is not None), 4))
        zeros = {}
        for p in primes:
            rows = list(grid(p))
            for i, j in combinations(indices, 2):
                counts = Counter((row[i] % p, row[j] % p) for row in rows)
                require(len(counts) == p*p and len(set(counts.values())) == 1,
                        "pareja", pinned, p, i, j)
            zeros[p] = Counter(frozenset(i for i in indices if row[i] % p == 0)
                               for row in rows)
        for num_a in (0, 1, 2):
            a, b = indices[:num_a], indices[num_a:]
            direct = [0, 0]
            for row in grid(m):
                if any(row[i] % p == 0 for i in a for p in sift):
                    continue
                counts = [sum(row[i] % p == 0 for p in primes) for i in b]
                direct[0] += prod(counts)
                direct[1] += prod(x*(x-1) for x in counts)
            for j in (1, 2):
                local = {}
                for p in primes:
                    size = sum(zeros[p].values())
                    forbidden = set(a) if p in sift else set()
                    for d in subsets(b):
                        free = sum(n for s, n in zeros[p].items() if set(d) <= s)
                        ok = sum(n for s, n in zeros[p].items()
                                 if set(d) <= s and not forbidden.intersection(s))
                        local[p, d] = ok
                        require(free*p**min(2, len(d)) <= size, "colisión", p, d)
                        if len(d) == 1:
                            require(free*p == size and (free-ok)*p <= free*len(forbidden),
                                    "condición simple", p, d)
                        excess += int(free*p**len(d) > size)
                modular = 0
                for lists in product(permutations(primes, j), repeat=len(b)):
                    demand = {p: tuple(i for i, seq in zip(b, lists) if p in seq)
                              for p in primes}
                    term = prod(local[p, demand[p]] for p in primes)
                    modular += term
                    repeated += int(term > 0 and any(len(d) >= 2 for d in demand.values()))
                    overlap += int(term > 0 and bool(a) and any(demand[p] for p in sift))
                    if term > 0 and a:
                        for p in sift:
                            d = demand[p]
                            if len(d) == 1 and p*local[p, d] != local[p, ()]:
                                changed += 1
                require(modular == direct[j-1], "recuento CRT", pinned, num_a, j,
                        modular, direct[j-1])
                cases += 1
    require(min(repeated, overlap, excess, changed) > 0, "criba sin casos críticos")
    return cases, repeated, overlap, excess, changed


def duplication():
    # Dos direcciones. Todos los pesos tienen denominador 10.
    def weights(q):
        nu = 15*int(q % 3 != 0)
        v = 12*(int(q % 2 == 0)+int(q % 3 == 0))
        return {"f": nu*int(q % 5 in (1, 2, 3)), "n": nu, "v": v,
                "N": nu-10, "V": v-10}
    binary = list(product(range(2), repeat=2))
    ternary = list(product(range(3), repeat=2))
    base = range(1, 13)
    points = list(product(range(2), repeat=6))
    rows = [{a: weights(h+7*(x[a[0]]+x[a[1]+3])) for a in ternary}
            for h in base for x in points]

    def average(table):
        terms = tuple(table.items())
        return F(sum(prod(row[a][g] for a, g in terms) for row in rows),
                 len(rows)*10**len(table))

    one = average({(0, 0): "f"})
    require(average(dict.fromkeys(binary, "f")) >= one**4 > 0, "Jensen")
    steps = expansions = 0
    for marked, others in product(("N", "V"), product(("f", "v"), repeat=3)):
        table = dict(zip(binary, (marked, *others)))
        previous = average(table)
        for i in range(2):
            outer = {a: g for a, g in table.items() if a[i] == 1}
            updated = {a: ("n" if g == "f" else g) for a, g in outer.items()}
            for a, g in table.items():
                if a[i] == 0:
                    for j in (0, 2):
                        b = a[:i]+(j,)+a[i+1:]
                        require(b not in updated, "índice repetido", b)
                        updated[b] = g
            value = average(updated)
            require(value >= 0 and previous**2 <= average(outer)*value,
                    "Cauchy ponderada", marked, others, i)
            table, previous = updated, value
            steps += 1
        centres = [a for a, g in table.items() if g == marked]
        require(len(table) == 9 and len(centres) == 4 and "f" not in table.values(),
                "formas finales", table)
        fixed = {a: g for a, g in table.items() if a not in centres}
        expanded = delta = 0
        for keep in subsets(centres):
            value = average(fixed | dict.fromkeys(keep, marked.lower()))
            expanded += (-1)**len(keep)*value
            delta = max(delta, abs(value-1))
            expansions += 1
        require(expanded == previous and abs(expanded) <= 16*delta,
                "expansión de los cuatro centrados")

    # (24) se contrasta antes de invocar (16). Al eliminar h se comparan
    # las sumas sobre todos los x sin presuponer la validez de ese h.
    before = after = biased = 0
    labels = dict(zip(binary, ("f", "f", "f", "v")))
    for corner in binary:
        mass = Counter()
        histogram = Counter()
        offsets = [{a: 7*(x[a[0]]+x[a[1]+2]) for a in binary}
                   for x in product(range(2), repeat=4)]
        for h, row in product(base, offsets):
            q = h+row[corner]
            mass[q] += prod(weights(h+row[a])[g] for a, g in labels.items())
            histogram[q] += 1
        for q, count in histogram.items():
            upper = weights(q)[labels[corner]]*sum(
                prod(weights(q+row[a]-row[corner])["n" if g == "f" else g]
                     for a, g in labels.items() if a != corner) for row in offsets)
            require(mass[q] <= upper, "esquina fija", corner, q)
            before += int(mass[q] > 0)
            after += int(upper > mass[q])
            biased += int(count*sum(mass.values()) < mass[q]*sum(histogram.values()))
    require(min(before, after, biased) > 0, "marginal sin tensión")
    return steps, expansions, before, after, biased


def waves():
    # Enumero la pareja de (29) en todo el grupo y en el espectro,
    # multiplicada por Q*s*sqrt(2). Los coeficientes representan potencias
    # de una raíz primitiva de orden Q, con Q=ell^2.
    ell, w, q = 11, 30, 7963
    size = ell**2
    cube = list(product((0, 1), repeat=3))
    signs = [(-1)**(x*y+y*z) for x, y, z in cube]
    steps = [x+2*y+4*z for x, y, z in cube]
    labels = [q+ell*w*b for b in steps]
    require([all(p % a for a in range(2, isqrt(p)+1)) for p in labels]
            == [s > 0 for s in signs], "patrón primo")
    inv = pow(q, -1, size)
    phases = reduced = pairs = 0
    delays = {-9: 2, 1: -4, 11: 5, 14: 3}
    for t in range(1, ell):
        waveset = [(-t*inv+t*ell*inv**2*w*b) % size for b in steps]
        for p, r in zip(labels, waveset):
            # Obtener el numerador desde la frecuencia afín, no al revés.
            a, rem = divmod(r*p+t, size)
            require(rem == 0 and a % p == t*pow(size, -1, p) % p, "fase", t, p)
            require(F(a, p)-F(r, size) == F(t, size*p), "error angular", t, p)
            reduced += int(gcd(a, p) > 1)
            phases += 1
        require(len(set(waveset)) == len(cube), "colisión", t)
        for kernel, coefs in ((delays, signs), ({0: 1}, [1]*len(cube))):
            diff = [0]*size
            for h, a in kernel.items():
                for r, sign in zip(waveset, coefs):
                    diff[(-r*h) % size] -= sign*a*size
                    for x, b in product(range(size), waveset):
                        diff[(r*(x-h)-b*x) % size] += sign*a
            # Múltiplo de 1+X^ell+...+X^((ell-1)ell).
            require(all(len(set(diff[i::ell])) == 1 for i in range(ell)),
                    "pareja cíclica", t)
            pairs += 1
    repeated = Counter((x+2*y+3*z) % ell for x, y, z in cube)
    bad_energy = sum(a*a for a in repeated.values())
    require(bad_energy > len(cube) and reduced > 0, "colisión no detectada")
    return phases, reduced, pairs, bad_energy


def cyclic():
    # Una tabla de medias finita y el cálculo de las contracciones de (33).
    # Se toma a/log(n)=b entero, luego el valor en orden d es 1/d^b.
    div = {q: [d for d in range(1, q+1) if q % d == 0] for q in range(1, 81)}
    mu, phi, means, table = {}, {}, {}, {}
    for q, ds in div.items():
        mu[q] = int(q == 1)-sum(mu[d] for d in ds[:-1])
        phi[q] = sum(gcd(q, h) == 1 for h in range(q))
        means[q] = max(0, min(q-2, 19-q, 4))
        table[q] = F(sum(mu[q//d]*d*means[d] for d in ds), phi[q])
    leakage = compatible = entries = 0
    for q, ds in div.items():
        orders = [q//gcd(q, t) for t in range(q)]
        require(sum(table[d] for d in orders) == q*means[q], "media", q)
        leakage += int(q >= 19 and any(means[d] for d in orders))
        for d in ds:
            require(all(table[orders[t*(q//d)]] == table[d//gcd(t, d)]
                        for t in range(d)), "compatibilidad", q, d)
            compatible += 1
        factors = {p: [d for d in ds if all(a % p == 0 for a in div[d][1:])]
                   for p in ds if len(div[p]) == 2}
        require(prod(max(powers) for powers in factors.values()) == q, "factores", q)
        for b in (0, 1, 2):
            mass = 0
            for t in range(q):
                by_order = sum(F(sum(j*mu[d//j] for j in div[gcd(d, t)]), q*d**b)
                               for d in ds)
                by_average = F(1)
                for p, powers in factors.items():
                    e = max(powers)
                    by_average *= F(int(t % e == 0), e**b)+sum(
                        (F(1, d**b)-F(1, (p*d)**b))*F(d, e)
                        for d in powers[:-1] if t % d == 0)
                require(by_order == by_average >= 0, "núcleo positivo", q, t, b)
                mass += by_average
                entries += 1
            require(mass == 1, "masa", q, b)
    require(leakage > 0, "sin fugas del perfil directo")
    return compatible, leakage, entries


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    result = tensor(sys.argv[1:] == ["--self-test"])
    print("CONTROL_OK tensor", *result, "reposición", restore(),
          "dual", *dilation_dual(), "criba", *sieve(),
          "copias", *duplication(), "ondas", *waves(), "grupos", *cyclic())


if __name__ == "__main__":
    main()
