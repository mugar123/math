"""B-202. Pruebas exactas del recorte, los sufijos y la frontera de B-195."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial, isqrt, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


LENGTH = 961
OFFERED = (37, 41, 67, 131, 257)
FREE = tuple(q for q in range(500, LENGTH) if all(q % j for j in range(2, isqrt(q)+1)))
LEVEL = {p: next(i for i in range(4) if p <= 64 << i) for p in OFFERED}
RATES = tuple(F(2**i, 2048) for i in range(4))
ETA = F(1, 40)
ONE = (F(1),)*4


def row(p, x):
    return set(range(x % p or p, LENGTH+1, p))


def geom(d, rate):
    return (1-(1-rate)**d)/rate


def b(d, rate):
    return (1-rate)**d*max(d-1, 0)


def curve(mass, k, cap, count):
    # Mínimo exacto de la norma cuadrática. Verificamos las raíces del
    # óptimo por cambios de signo en el soporte, sin aproximarlas.
    nodes = sorted(d for d in mass if mass[d] > 0)
    if not nodes:
        return lambda d: F(1)
    if k == 1:
        t = sum(mass[d]*d for d in nodes)/sum(mass[d]*d*d for d in nodes)
        count["topes"] += int(t > cap)
        return lambda d: 1-min(t, cap)*d
    if len(nodes) <= k:
        count["interpolaciones"] += 1
        return lambda d: prod(1-F(d, u) for u in nodes)
    moment = [sum(mass[d]*d**j for d in nodes) for j in range(2*k+1)]
    mat = [moment[l+1:l+k+1]+[-moment[l]] for l in range(1, k+1)]
    for i in range(k):
        diag = mat[i][i]
        check(diag > 0, "pivote de momentos", i)
        mat[i] = [x/diag for x in mat[i]]
        for j in range(k):
            if j != i:
                mat[j] = [x-mat[j][i]*y for x, y in zip(mat[j], mat[i])]

    def poly(d):
        return 1+sum(line[-1]*d**j for j, line in enumerate(mat, 1))

    for j in range(1, k+1):
        check(sum(mass[d]*poly(d)*d**j for d in nodes) == 0, "ortogonalidad")
    values = [poly(d) for d in nodes if poly(d)]
    check(sum(v*w < 0 for v, w in zip(values, values[1:])) == k, "raíces", nodes)
    count["óptimos_interiores"] += 1
    return poly


class Profile:
    # Medias multiplicadas por n. Las masas de primos se conservan exactas.
    def __init__(self, primes, centers, lower=None):
        self.C = primes
        allowed = set(range(1, LENGTH+1)) - (row(7, lower) if lower is not None else set())
        self.degree = Counter(x for q, c in zip(FREE, centers) for x in row(q, c))
        self.hits = {p: row(p, 1) & allowed & self.degree.keys() for p in primes}
        self.first = {}
        self.u = [len(allowed & self.degree.keys())]
        self.s = []
        self.w = [F(1)]
        for i in range(4):
            part = [p for p in primes if LEVEL[p] == i]
            self.s.append(sum((F(1, p) for p in part), F()))
            self.w.append(self.w[-1]*(1+self.s[-1]))
            for p in part:
                for x in self.hits[p]:
                    self.first.setdefault(x, p)
            self.u.append(self.u[0]-len(self.first))
        self.q = [sum(self.degree[x]-1 for x, p in self.first.items() if LEVEL[p] == i)
                  for i in range(4)]
        self.debt = [(1+self.s[i])*self.u[i+1]-self.u[i] for i in range(4)]
        self.M = sum((F(1, p) for r in self.first.values() for p in primes if p < r), F())
        self.price = (self.w[-1]-1-sum(self.s))*self.u[-1]

    def accounting(self, count):
        cross = sum(si*(u-self.u[-1]) for si, u in zip(self.s, self.u[1:]))
        within = sum((F(1, p) for r in self.first.values() for p in self.C
                      if p < r and LEVEL[p] == LEVEL[r]), F())
        count["mismo_bloque"] += int(within > 0)
        check(cross+within == self.M and 0 <= within <= LENGTH*max(self.s), "M directo")
        check(cross == self.price-sum((w-1)*e for w, e in zip(self.w, self.debt)),
              "identidad de M por pesos")
        total = sum(self.s)
        low = sum(total**j/factorial(j) for j in range(13))
        high = low+total**13/factorial(13)/(1-total/14)
        check(total < 1 and self.w[-1] <= low
              and high-self.w[-1] <= high*sum(s*s for s in self.s)/2,
              "error del producto")

    def fit(self, start, key, z, k, cap, count):
        mu = defaultdict(Counter)
        data = []
        for x, p in self.first.items():
            i, d = LEVEL[p], self.degree[x]
            if i < start or d < 2:
                continue
            cell = key(i, x)
            mu[cell][d] += z[i]*b(d, RATES[i])
            data.append((i, d, cell))
        pol = {cell: curve(m, k, cap, count) for cell, m in mu.items()}
        gain = sum((z[i]*(d-geom(d, RATES[i])+b(d, RATES[i])*(1-pol[cell](d)**2))
                    for i, d, cell in data), F())
        check(0 <= gain <= sum(z[i]*self.q[i] for i in range(start, 4)), "máximo por celda")
        return gain, pol

    def charges(self, start, head, key, pol, forget, count):
        # Consultar por primo y recorrer su fila, sin usar self.first.
        payment = [F()]*4
        for p in self.C:
            i = LEVEL[p]
            if i < start:
                continue
            left = max(head[i], start)
            for x in self.hits[p]:
                previous = [LEVEL[q] for q in self.C if q < p and x in self.hits[q]]
                if not forget and any(h < left for h in previous):
                    count["excluidos"] += 1
                    continue
                rank = sum(h >= left for h in previous)
                count["posteriores"] += int(rank > 0)
                kernel = int(rank == 0)+ETA/2**(rank+1)
                d = self.degree[x]
                rem = pol[key(i, x)](d)**2 if d >= 2 else F(1)
                y = geom(d, RATES[i])-(1-ETA)*b(d, RATES[i])*(1-rem)
                check(y >= 1, "media de la consulta", p, x)
                payment[i] += kernel*y
        return payment


def prefix_trial(forget, count):
    a = Profile(OFFERED, (1,)*16+(68,)*2)
    check(a.first == {1: 37, 68: 67}, "incidencias de prueba")
    key = lambda i, x: 0
    gain, pol = a.fit(1, key, ONE, 1, F(1, 2), count)
    check(pol[0](2) == 0, "raíz del sufijo")
    paid = sum(a.charges(1, (0,)*4, key, pol, forget, count))
    budget = 2-gain+3*ETA*2
    check(paid <= budget, "se perdió el prefijo del 67", "grado", a.degree[1],
          "pago_entero", int(paid), "presupuesto", budget)
    # Sin cortar, el término cuadrático del grado 16 sigue activo en j=2.
    num = 2*b(2, RATES[1])
    den = 4*b(2, RATES[1])+256*b(16, RATES[0])
    raw = 2-geom(2, RATES[1])+num*num/den
    weighted = a.fit(0, key, tuple(w-1 for w in a.w[:4]), 1, F(1, 2), count)[0]
    check((a.w[1]-1)*raw < weighted == (a.w[1]-1)*gain, "cortar es esencial")
    count["mutante_entero"] = int(sum(a.charges(1, (0,)*4, key, pol, True, count)))
    check(count["mutante_entero"] > budget, "el mutante no discrimina")


def compare(a, head, modulus, k, cap, count):
    key = lambda i, x: (head[i], x % modulus)
    z = tuple(w-1 for w in a.w[:4])
    pooled, _ = a.fit(0, key, z, k, cap, count)
    agg = error = F()
    for j in range(1, 4):
        gain, pol = a.fit(j, key, ONE, k, cap, count)
        payments = a.charges(j, head, key, pol, False, count)
        first = sum(a.degree[x] for x, p in a.first.items() if LEVEL[p] >= j)
        check(sum(payments) <= first-gain+3*ETA*first, "cargos posteriores", j)
        # Ensayo con el bloque inicial de cada grupo y los dos primeros
        # globales omitidos solo al medir el defecto de concentración.
        defect = F()
        for i in range(j, 4):
            due = a.s[i]*a.u[i+1]
            if i < 2 or i == max(j, head[i]):
                defect += due
                count["pagos_omitidos"] += int(payments[i] > 0)
            else:
                defect += max(0, due-payments[i])
                count["defectos"] += int(due > payments[i])
        err = defect+3*ETA*first
        check(sum(a.debt[j:])+gain <= sum(a.q[j:])+err, "deuda del sufijo", j)
        agg += (a.w[j]-a.w[j-1])*gain
        error += (a.w[j]-a.w[j-1])*err
        count["cortes"] += 1
    excess = sum(w*q for w, q in zip(z, a.q))
    check(0 <= pooled <= agg <= excess, "sentido del máximo", k, head, modulus)
    check(a.M+error >= a.price-excess+agg >= a.price-excess+pooled, "R1 y R2")
    count["estrictos"] += int(pooled < agg)
    count["comparaciones"] += 1


def suffixes(count):
    mixed = (1,)*12+(42,)*2+(68,)*2+(132,)*3+(258,)*4
    for ps, free, low in [(OFFERED, mixed, None), (OFFERED, mixed, 1),
                          (OFFERED[2:], mixed, None), (OFFERED, (1,)*20, None),
                          (OFFERED, (), None), ((), mixed, 2)]:
        a = Profile(ps, free, low)
        a.accounting(count)
        for flags in product((False, True), repeat=3):
            head = [0]
            for i, flag in enumerate(flags, 1):
                head.append(i if flag else head[-1])
            for mod, (k, cap) in product((1, 2, 3), ((1, F(1, 2)), (1, F(1, 7)),
                                                     (2, F(1)), (3, F(1)))):
                compare(a, head, mod, k, cap, count)


def centers(count):
    B = tuple(q for q in range(258, 370) if all(q % j for j in range(2, isqrt(q)+1)))
    Y = set(range(1, LENGTH+1)) - set().union(*(row(p, 1) for p in OFFERED))
    values = []
    for c in range(1, LENGTH+1):
        degrees = Counter(x for q in B for x in row(q, c))
        check({x for x in degrees if degrees[x] > 1} == {c}, "centro", c)
        values.append(len(Y & degrees.keys()))
    target = len(Y)*sum(F(1, q) for q in B)
    check(max(values) >= F(sum(values), LENGTH) >= target-2*len(B) > 0, "media sobre centros")
    count["centros"] = len(values)


def boundary(count):
    # En exponentes de base dos. n=2^m, ell=t^8, V=2^v.
    # log 2 entre 2/3 y 1, C=2^(64(m+1)/t^4) como constante de ensayo.
    for k in range(1, 5):
        R = max(2*k+1, 4*k-3)
        check(max(2*k+1+max(0, 2*k-4), 2*k+max(0, 2*k-3), 4*k-3) == R,
              "ramas del segundo momento")
        for t in (128, 256, 512):
            m = 5*R*(R-1)*t**10
            base = F(3*m, 5)
            edge = base+(m-base)/R
            v = F(m+1, t*t)
            log_c = F(64*(m+1), t**4)
            check(3*t**8 < m+1 and R*edge == m+(R-1)*base, "normalización", R)
            for excess in (0, m//t):
                log_nseg = edge+excess
                skip = ceil(v+F(R*excess, R-1))
                check(base+skip < edge <= log_nseg <= m-2*v, "primer bloque", k)
                # log_2 L se mayora por el número de bits de m+1.
                top = 1+2*R*(m+1).bit_length()+log_c
                bound = top+R*log_nseg+(1-R)*(base+skip)-m
                check(bound <= top+(1-R)*v <= -v, "R3", R, excess)
                check(F(skip, m) < F(2, t), "coste de las omisiones")
                if excess:
                    wrong = ceil(v+excess)
                    check(R*excess-(R-1)*wrong > 0, "exceso sin compensar", R)
                    count["excesos"] += 1
                count["fronteras"] += 1


def scales(count):
    # Comprobación separada del promedio de topes.
    for d, j in product((2, 3, 5, 16, 29, 64, 129, 513), range(1, 8)):
        total = F()
        for l in range(14):
            rate = F(1, 2**(j+l))
            x = rate*d
            loss = (geom(d, rate)-1-b(d, rate))/(d-1)
            check(0 <= loss <= min(x/2, 2/x), "residuo relativo", d, j, l)
            total += loss
            count["escalas"] += 1
        check(total <= 4, "suma diádica", d, j)
    for k, nodes in product((1, 2, 3), ((16,), (4, 16), (2, 4, 16, 29))):
        # La masa ya incluye el factor d-1. Se compara cada óptimo con
        # el mismo polinomio, ajustado una sola vez sin amortiguación.
        masses = {d: F(d-1, d) for d in nodes}
        base = curve(masses, k, F(1, 2), count)
        floor = sum(masses[d]*base(d)**2 for d in nodes)
        check((floor == 0) == (len(nodes) <= k), "número de grados")
        costs = []
        for l in range(12):
            rate = F(1, 16 << l)
            reduced = {d: masses[d]*(1-rate)**d for d in nodes}
            best = curve(reduced, k, F(1, 2), count)
            A = sum(masses[d]*(geom(d, rate)-1-b(d, rate))/(d-1) for d in nodes)
            cost = A+sum(reduced[d]*best(d)**2 for d in nodes)
            check(cost <= A+sum(reduced[d]*base(d)**2 for d in nodes) <= A+floor,
                  "mínimo al cambiar de tope")
            costs.append(cost)
        check(sum(costs) <= len(costs)*floor+4*sum(masses.values()), "promedio por celda")
        if floor == 0:
            check(sum(costs) < len(costs)*costs[0], "escala exacta")
        count["promedios"] += 1


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    count = Counter()
    prefix_trial(parser.parse_args().self_test, count)
    suffixes(count)
    centers(count)
    boundary(count)
    scales(count)
    for name in ("estrictos", "mismo_bloque", "excluidos", "posteriores", "topes",
                 "pagos_omitidos", "defectos", "óptimos_interiores", "interpolaciones"):
        check(count[name] > 0, "falta contraste", name)
    print("CONTROL_OK", *(f"{name}={value}" for name, value in sorted(count.items())))


if __name__ == "__main__":
    main()
