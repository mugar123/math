"""B-200. Inversión binomial, propuestas, sustitución y etapas por aritmética exacta."""
from fractions import Fraction as R
from itertools import product
from math import comb, prod
import sys


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def weights(k, theta):
    r = 1-theta
    t = 1-r*r
    result = []
    tail = R(1)
    for j in range(k+1):
        result.append((-r/theta)**j * tail)
        tail -= comb(k, j)*t**j*(1-t)**(k-j)
    check(tail == 0 and result[0] == 1, "cola", k)
    return result


def inversion():
    cases = 0
    for theta, k in ((R(1, 3), 8), (R(1, 4), 16), (R(1, 5), 32), (R(1, 8), 60)):
        r = 1-theta
        w = weights(k, theta)
        check(max(map(abs, w)) <= 3**k, "magnitud")
        for d in range(1, 85):
            v = sum(comb(d, j)*theta**j*r**(d-j)*w[j] for j in range(min(k, d)+1))
            # Coeficiente de z^(d-1) en r^(k+1)(r-z)^k/(1-rz)^(k+1).
            c = sum((-1)**j*comb(k, j)*comb(k+d-1-j, k)*r**(2*k+d-2*j)
                    for j in range(min(k, d-1)+1))
            check(v == c and abs(v)*theta <= r**(k+1), "media", theta, k, d)
            cases += 1
    return cases


def variations(d, b, joint, alpha, mutant=False):
    # Propuestas aciertan en las últimas joint etiquetas verdaderas y b-joint nuevas.
    old = set(range(d))
    new = set(range(d-joint, d-joint+b))
    length = d+b-joint
    direct = R(0)
    for bits in product((0, 1), repeat=length):
        chosen = {j for j, s in enumerate(bits) if s}
        t = len(chosen)
        value = int(bool((old-chosen) | (new & chosen)))
        direct += (value-int(bool(old)))*alpha**t*(1-alpha)**(length-t)
    private = sum(not (old-{p}) for p in new)
    pairs = comb(d, 2)+(0 if mutant else comb(b, 2))
    bound = alpha*(private-int(d == 1))-alpha**2*pairs
    check(direct >= bound, "parejas omitidas", d, b, joint, str(direct), str(bound))
    return direct


def allocations():
    count = 0
    for d, b in product(range(5), repeat=2):
        for c in range(min(d, b)+1):
            for alpha in (R(1), R(3, 4), R(5, 9), R(1, 17)):
                variations(d, b, c, alpha)
                count += 1
    return count


def stages():
    count = 0
    for m in (1, 2, 4, 17, 100):
        a = {j: R(2*j-1, j*j) for j in range(1, m+1)}
        survival = R(1)
        for j in range(m, 0, -1):
            check(survival == R(j*j, m*m), "supervivencia", m, j)
            survival *= 1-a[j]
        check(survival == 0, "quedó una etiqueta")
        check(sum(a[j]*R(j*j, m*m) for j in a) == 1, "lineal")
        check(sum(a[j]**2*R(j*j, m*m) for j in a) <= R(4, m), "cuadrático")
        for d in range(10):
            for beta in (R(1, 2), R(1, 4), R(1, 7)):
                first = sum((d-h)**2*(h == 0)*comb(d, h)*beta**h*(1-beta)**(d-h)
                            for h in range(d+1))
                check(first == d*d*(1-beta)**d <= d/beta, "momento", d, beta)
                count += 1
    return count


def output_test():
    # Una etapa completa de (5), con 2 n^3 pasos, y luego la decisión por condicionamiento.
    n = 11
    primes = (2, 3, 5, 7)
    a = (1, 1, 1, 1)
    m = len(primes)
    points = range(1, n+1)
    tags = range(m)
    labels = (0, 1)
    all_choices = list(product(labels, repeat=m))
    f = [R(0)]+[R(0) if x == 3 else R(1) if x % 2 else R(1, 2) for x in points]
    alpha = R(3, 4)
    w = weights(5, R(1, 4))
    marked = {0, 2, 3}
    hits = {(i, z): {x for x in points if x % primes[i] == z} for i in tags for z in labels}
    costs = {}
    exact = {}
    for i, z in hits:
        costs[i, z] = sum((f[x]*w[sum(x in hits[j, a[j]] for j in marked-{i})]
                           for x in hits[i, z]), R(0))/n
        exact[i, z] = sum((f[x] for x in hits[i, z]
                           if not any(x in hits[j, a[j]] for j in tags if j != i)), R(0))/n

    def degree(u, x):
        return sum(x in hits[i, u[i]] for i in tags)

    def gain(u, table):
        return sum(table[i, u[i]] for i in tags)

    def objective(u):
        return gain(u, costs)-alpha*sum(f[x]*comb(degree(u, x), 2) for x in points)/n

    def concave(u):
        return gain(u, costs)-alpha*sum(f[x]*degree(u, x)**2 for x in points)/(2*n)

    def union(u):
        return sum(f[x]*(degree(u, x) > 0) for x in points)/n

    # Tras step pasos la distribución tiene pesos 1,...,step y suma triangular.
    counts = {(i, z): int(z == 0) for i in tags for z in labels}
    total = 1
    for step in range(2*n**3):
        F = {x: sum(counts[i, x % primes[i]] for i in tags if x % primes[i] in labels)
             for x in points}
        grad = {(i, z): costs[i, z]*total - alpha*sum(f[x]*F[x] for x in hits[i, z])/n
                for i, z in hits}
        proposal = [int(grad[i, 1] > grad[i, 0]) for i in tags]
        if step == 0:
            counts = {key: 0 for key in counts}
            total = 0
        for i in tags:
            counts[i, proposal[i]] += step+1
        total += step+1
    check(total == (2*n**3)*(2*n**3+1)//2, "masa")
    y = {key: R(v, total) for key, v in counts.items()}
    f2 = sum(f[x]*sum(y[i, z] for i, z in hits if x in hits[i, z])**2 for x in points)
    phi = sum(y[key]*costs[key] for key in hits)-alpha*f2/(2*n)
    check(phi+R(1, n) >= max(map(concave, all_choices)), "dirección, paso o diagonal")

    def expected(state):
        return sum(objective(u)*prod(state[i, u[i]] for i in tags) for u in all_choices)

    value = expected(y)
    check(value >= phi, "producto")
    result = []
    for i in tags:
        allowed = [z for z in labels if y[i, z]]
        states = {z: {key: (int(key[1] == z) if key[0] == i else y[key]) for key in hits}
                  for z in allowed}
        z = max(allowed, key=lambda zz: expected(states[zz]))
        y = states[z]
        result.append(z)
        nxt = expected(y)
        check(nxt >= value, "redondeo")
        value = nxt
    b = tuple(result)
    check(value == objective(b) and value+R(1, n) >= concave(a), "propuesta comparada")
    actual = R(0)
    for bits in all_choices:
        selected = tuple(b[i] if bits[i] else a[i] for i in tags)
        mass = alpha**sum(bits)*(1-alpha)**(m-sum(bits))
        actual += mass*(union(selected)-union(a))
    delta = max(primes[i]*abs(costs[i, z]-exact[i, z]) for i, z in hits)
    s = sum(R(1, p) for p in primes)
    bound = -2*alpha*delta*s-alpha/n-alpha**2*sum(f[x]*degree(a, x)**2 for x in points)/n
    check(actual >= bound, "cambio esperado")
    return b, str(actual), str(delta)


def threshold():
    x = R(8, 17)
    depth = 22
    lo = 2*sum(x**(2*j+1)/(2*j+1) for j in range(depth))
    hi = lo+2*x**(2*depth+1)/((2*depth+1)*(1-x*x))
    check(R(21651247531, 10**12) < lo-1 < hi-1 < R(21651247532, 10**12), "umbral")


def main():
    if "--self-test" in sys.argv:
        variations(0, 2, 0, R(3, 4), True)
        raise SystemExit(11)
    threshold()
    print("CONTROL_OK", inversion(), allocations(), stages(), output_test())


if __name__ == "__main__":
    main()
