"""B-227. Comprobaciones finitas por enteros y fracciones, sin bibliotecas externas."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
import sys


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    return 1 if n == 1 else -sum(mobius(d) for d in divisors(n)[:-1])


def trace_square(m, weights):
    """Suma de cuadrados de módulo sobre los caracteres primitivos del ciclo."""
    total = 0
    for d in divisors(m):
        c = [0] * d
        for r, w in weights.items():
            c[r % d] += w
        total += d * mobius(m // d) * sum(v * v for v in c)
    return total


def arithmetic(mutate):
    # Versión discreta de (9) con D*a valores en un período D.
    p, complete, shifts, cuts, phases = 47, 0, 0, 0, 0
    for d, a, h in product(range(1, 5), range(1, 6), (-2, 1, 3)):
        m = d * a
        delta = Counter()
        for r in range(m):
            phase = d * h * r * r - p * r
            delta[phase % m] += m * (1 + r * r)
            for j, t in product(range(m), repeat=2):
                k = (phase + j * (r - t)) % m
                delta[k] -= (d if mutate else 1) * (1 + t * t)
        err = trace_square(m, delta)
        require(err == 0, "normalización de (9)", d, a, h, "traza", err)
        complete += 1
        # En (20) el modo j=b=0 conserva el factor 1/d de la criba.
        full = Counter(d*h*r*r % m for r in range(m))
        small = Counter(d*h*r*r % m for r in range(a))
        require(all(full[j] == d*small[j] for j in range(m)), "cero de (20)", d, a, h)
        for width, j in product((Q(2, 5), Q(7, 3)), (-1, 0, 3)):
            # Exponente en (21) antes y después de separar la fase lineal.
            c, y, x, w, xi = Q(13, 5), Q(-2, 3), Q(7, 11), Q(p, d*a)/width, Q(j, d)
            gamma = h*c/width
            z, r = c*x-y/(a*width), c*xi-gamma*y
            old = (h*z/width-w)*y-xi*z
            new = -x*r-w*c*xi/gamma+w*r/gamma+r*y/(a*c*width)
            require(old == new, "cambio de (21)", d, a, h, width, j)
            phases += 1
    for m in range(2, p // 2 + 1):
        for h in (-5, -2, 1, 3):
            if gcd(m, h) != 1:
                continue
            inv = pow(h, -1, m)
            for k, j in product(range(-2, 3), repeat=2):
                offset = inv * (k * p * j - p * p * j * j)
                for r in range(m):
                    y = r + inv * p * j
                    diff = h*y*y + (k-2*p*j)*y - (h*r*r + k*r + offset)
                    require(diff % m == 0, "cambio de (10)", m, h, k, j, r)
                shifts += 1
            for r in range(1, m + 1):
                z = (2*r*p*p*inv + m//2) % m - m//2
                value = 2*r*p*p - h*z
                require(value != 0 and value % m == 0, "divisor de (11)", m, h, r)
                cuts += 1
    return complete, shifts, cuts, phases


def sieve():
    for z in range(1, 21):
        ds = range(1, z + 1)
        phi = {m: sum(gcd(j, m) == 1 for j in range(1, m+1)) for m in ds}
        g = sum(Q(mobius(m)**2, phi[m]) for m in ds)
        y = {m: Q(mobius(m), phi[m])/g for m in ds}
        b = {d: d*sum(mobius(m//d)*y[m] for m in ds if m % d == 0) for d in ds}
        require(b[1] == 1 and all(abs(b[d]) <= d for d in ds), "pesos", z)
        v = sum(b[d]*b[e]/lcm(d, e) for d, e in product(ds, repeat=2))
        require(g*v == 1, "forma de Selberg", z, v)
    return z


def frequencies():
    grids = near = lifts = 0
    primes = (5, 7, 11, 13, 17)
    for p, q in product(primes, repeat=2):
        if p == q:
            continue
        m = p*q
        for h, k in product((-2, -1, 1, 2), repeat=2):
            diff = h*q*q - k*p*p
            mesh = {((a*p+h)*q*q - (b*q+k)*p*p) % (m*m)
                    for a in range(p) for b in range(q)}
            require(mesh == set(range(diff % m, m*m, m)), "malla", p, q, h, k)
            grids += 1
            t = (diff + m//2)//m
            if 8*abs(diff-t*m) <= p*p:
                y = Q(h*q*q-t*q*p, p*p)
                require(abs(y-k) <= Q(1, 8), "resonancia", p, q, h, k)
                near += 1
    for p in primes:
        for length in range(1, (p+1)//2):
            for h in range(-length, length+1):
                # K_{L+1} en cada desplazamiento, conservando el modo constante.
                coeff = Counter(((i-j-h)*x) % p for x in range(p)
                                for i, j in product(range(length+1), repeat=2))
                coeff[0] -= p*(length+1-abs(h))
                require(trace_square(p, coeff) == 0, "fase levantada", p, h, length)
                lifts += 1
    return grids, near, lifts


def profiles():
    cases = wrapped = signs = groups = occupied = 0
    primes = (5, 7, 11)
    times = (0, 1, -5)
    s = sum(Q(1, p) for p in primes)
    for n, rows in product((34, 35, 36, 76, 78, 123), product(*[(1, p) for p in primes])):
        xs = range(1, n+1)
        a = dict(zip(primes, rows))
        d = {x: sum((x-a[p]) % p == 0 for p in primes) for x in xs}
        f = {x: max(d[x]-1, 0)/s for x in xs}
        w = sum(f.values())*s/n
        for test in (lambda x: d[x] >= 2, lambda x: x % 4 == 0, lambda x: x == n):
            mass = sum((d[x]-s)**2 for x in xs if test(x))
            pairs = sum(d[x]*(d[x]-1) for x in xs if not test(x))
            other = sum(d[x]*(d[x]-1) + ((1-2*s)*d[x]+s*s if test(x) else 0)
                        for x in xs)
            require(mass + pairs == other, "energía (5)", n, rows)
            cases += 1
        g = {t: {x: f[1+(x+t-1) % n] for x in xs} for t in times}
        c = {t: sum(f[x]*g[t][x] for x in xs)/n for t in times}
        y = {t: {x: 0 for x in xs} for t in times}
        b, left = dict.fromkeys(times, Q(0)), Q(0)
        for p in primes:
            cell = lambda x: 3*(((x-a[p])//p) % p)//p
            size = Counter(cell(a[p]+p*j) for j in range(p))
            options = []
            for t in times:
                u, v = [Q(0)]*3, [Q(0)]*3
                for x in xs:
                    if (x-a[p]) % p == 0:
                        u[cell(x)] += p*g[t][x]/n
                    pre = x-t
                    pre += n if pre < 1 else -n if pre > n else 0
                    if (pre-a[p]) % p == 0:
                        v[cell(pre)] += p*f[x]/n
                require(u == v, "bordes del traslado", p, t, n)
                wrapped += 1
                delta = [u[j]-c[t]*size[j]/p for j in range(3)]
                options.append((sum(map(abs, delta))/p, t, [1 if z >= 0 else -1 for z in delta]))
            value, t, mask = max(options)
            left += value
            b[t] += Q(sum(size[j]*mask[j] for j in range(3)), p*p)
            for x in xs:
                if (x-a[p]) % p == 0:
                    y[t][x] += mask[cell(x)]
        z = {t: {x: y[t][x]-b[t]*f[x] for x in xs} for t in times}
        right = sum(g[t][x]*z[t][x] for t in times for x in xs)/n
        require(left == right, "dualidad (19b)", n, rows)
        tail = sum(g[t][x]*z[t][x] for t in times for x in xs if d[x] < 2)
        require(abs(tail) <= len(times)*w*n/s, "coste fuera", n, rows)
        for x in xs:
            if d[x] < 2:
                continue
            sq = sum(sum(i*z[t][x] for i, t in zip(e, times))**2
                     for e in product((-1, 1), repeat=len(times)))
            require(sq == 2**len(times)*sum(z[t][x]**2 for t in times), "signos", n, x)
            signs += 1
        # §6.2. Se intercambian sitios simples de cada grupo con todos los múltiples.
        core = [x for x in xs if d[x] >= 2]
        pool = []
        for p in primes:
            pool.extend(x for x in xs if d[x] == 1 and (x-a[p]) % p == 0)
            if not core or len(pool) < n*w:
                continue
            t = {x: x for x in xs}
            for x, q in zip(pool, core):
                t[x], t[q] = q, x
            require(set(t.values()) == set(xs) and not any(f[t[x]] for x in core),
                    "permutación", n, rows)
            require(sum(f[t[x]] for x in pool) == n*w/s, "masa permutada", n, rows)
            groups += 1
            pool = []
        # §6.3. Doble centrado con pesos no uniformes en ambas mallas.
        p, q = primes[0], primes[-1]
        alpha, beta = [Q(2, 5), Q(2, 5), Q(1, 5)], [Q(4, 11), Q(4, 11), Q(3, 11)]
        hit = {(3*(((x-a[p])//p) % p)//p, 3*(((x-a[q])//q) % q)//q)
               for x in xs if (x-a[p]) % p == 0 and (x-a[q]) % q == 0}
        require(len(hit) <= n//(p*q)+1, "soporte", n, rows)
        occupied += len(hit)
        delta = sum(alpha[i]*beta[j] for i, j in hit)
        for i, j in product(range(3), repeat=2):
            dot = sum(((k == i)-alpha[k])*(((k, j) in hit) -
                      sum(beta[l] for l in range(3) if (k, l) in hit)) for k in range(3))
            cost = (((i, j) in hit) + delta - sum(beta[l] for k, l in hit if k == i)
                    - sum(alpha[k] for k, l in hit if l == j))
            require(dot == cost, "doble centrado", n, rows, i, j)
    require(groups and occupied, "casos vacíos")
    return cases, wrapped, signs, groups, occupied


def marked():
    # (23) antes de condicionar, en un sitio de grado dado.
    cases = 0
    for degree in range(2, 6):
        primes = (5, 7, 11, 13, 17)[:degree]
        for values in product(*[(1, -Q(p-1, p+1)) for p in primes]):
            pos = neg = 0
            for split in product((-2, -1, 1, 2), repeat=degree):
                side = [0, 0]
                for a, mark in zip(values, split):
                    side[abs(mark)-1] += a if mark > 0 else -a
                prod = side[0]*side[1]
                pos += max(prod, 0)
                neg += max(-prod, 0)
            mean = Q(pos, 4**degree)
            require(pos == neg and Q(degree-1, 27) <= mean <= Q(degree-1, 2),
                    "marca común (23)", degree, values, mean)
            cases += 1
    return cases


if __name__ == "__main__":
    print("CONTROL_OK aritmética", arithmetic("--self-test" in sys.argv),
          "criba", sieve(), "frecuencias", frequencies(), "perfiles", profiles(),
          "marcas", marked())
