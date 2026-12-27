"""Revisión B-222. Lee solo los nudos de la fuente y reconstruye los dos cálculos."""

import ast
import sys
from bisect import bisect_right
from fractions import Fraction as F
from hashlib import sha256
from itertools import pairwise, product
from math import gcd, lcm
from pathlib import Path

R, Y = 100_000, 10_000_000
U = 10**19
PACKET = Path(__file__).resolve().parents[2] / "packets" / "paresfinales"
HASH = "984e342ee701631f6b95a902bf29706e1a423a716f34dc300a427a97ed77d677"


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def read_tables():
    source = (PACKET / "verificar.py").read_bytes()
    check(sha256(source).hexdigest() == HASH, "versión del certificado")
    values = {}
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
            if key in {"PROF", "PROQ"}:
                values[key] = ast.literal_eval(node.value)
    return [Profile(values[name]) for name in ("PROF", "PROQ")]


class Profile:
    def __init__(self, data):
        values = {u: y for x, y in data for u in (x, R-x)}
        self.x = sorted(values)
        self.y = [values[t] for t in self.x]
        self.size = len(data)
        check(self.x[:self.size] == [x for x, y in data]
              and len(self.x) == 2*self.size-1 and self.x[0] == 0
              and min(self.y) >= 0 and max(self.y) == Y, "perfil")
        self.slopes = [F(values[b]-values[a], b-a) for a, b in pairwise(self.x)]
        self.D = lcm(*(s.denominator for s in self.slopes))
        self.mass = sum(F((b-a)*(values[a]+values[b]), R*Y)
                        for a, b in pairwise(self.x[:self.size]))
        self.minimum = F(min(self.y), Y)

    def evaluate(self, u, v):
        """v*D*Y*f(u/(v*R)), por interpolación sin redondeo."""
        check(0 <= u <= R*v, "punto exterior")
        j = min(len(self.x)-2, bisect_right(self.x, u//v)-1)
        a, b = self.x[j:j+2]
        return self.D*((b*v-u)*self.y[j]+(u-a*v)*self.y[j+1])//(b-a)

    def tail(self, M):
        # Solo saltos positivos. Las pendientes se miden en las unidades x,y de la tabla.
        s = [0, *self.slopes, 0]
        jumps = sum(max(0, b-a) for a, b in pairwise(s))
        return F(self.y[0], 2*Y*(M-1)) + F(R*jumps, 16*Y*M*M)


def boundaries(f):
    check(all(s >= 0 for x, s in zip(f.x, f.slopes) if x < 8000), "monotonía")
    points = {u for x in f.x if x <= 8000 for u in (x, 8000-x)}
    high = max(f.evaluate(x, 1)+f.evaluate(8000-x, 1) for x in points)
    check(high == 9_944_996*f.D and high < Y*f.D, "límite 23/25")
    # Dos clases reales. El mismo razonamiento fallaría si 23/25 se bajara a 919/1000.
    for n, prime, first, score in ((25, 23, 1, 99_449_960), (1000, 919, 40, 100_085_288)):
        check(all(prime % d for d in range(2, prime) if d*d <= prime), "paso primo")
        a = f.evaluate(first*R, n)+f.evaluate((first+prime)*R, n)
        check(10*a == score*n*f.D and (a > n*f.D*Y) == (n == 1000), "frontera", n)
    # Si p/n <= 3/4, una de las distancias a los bordes es >= 1/8.
    low = min(f.evaluate(x, 1) for x in [12500, *f.x] if 12500 <= x <= 50000)
    check(low == 9_016_248*f.D and low+min(f.y)*f.D > Y*f.D, "anidamiento")


def finite(profiles, mutation):
    # n=13 da las tres subbandas {7}, {11}, {13}. Se admiten todos los testigos.
    n = 13
    universe = set(range(1, n+1))
    primes = (3, 5, 7, 11, 13)
    rows = {p: [set(range(i, n+1, p)) for i in range(1, p+1)] for p in primes}
    budget = []
    for f, end in zip(profiles, (11, 7)):
        paid = {p for p in primes if n < 2*p and p <= end}
        values = [f.evaluate(i*R, n) for i in range(n+1)]
        unit = n*f.D*Y
        prices = sum(max(sum(values[x] for x in row) for row in rows[p])
                     for p in set(primes)-paid)
        budget.append((paid, values, unit, sum(values[1:])-prices))
    choices = witnesses = cut_pairs = discarded = 0
    for selection in product(*(rows[p] for p in primes)):
        choices += 1
        chosen = dict(zip(primes, selection))
        H = universe - chosen[3] - chosen[5]
        covered = sorted(H & (chosen[7] | chosen[11] | chosen[13]))
        V = len(H)-len(covered)
        constraints = []
        for paid, values, unit, bound in budget:
            outside = [chosen[p] for p in primes if p not in paid]
            HT = universe - set.union(*outside)
            W = sum(map(len, outside))-(n-len(HT))
            total = sum(values[x] for x in HT)
            check(len(HT)*unit >= total >= bound+W*min(values), "peso de huecos")
            constraints.append((paid, values, unit, total, HT))
        for labels in product(*([p for p in primes[2:] if x in chosen[p]] for x in covered)):
            witnesses += 1
            by_prime = {p: {x for x, q in zip(covered, labels) if p == q} for p in primes[2:]}
            check(all(len(a) <= 2 and (len(a) < 2 or max(a)-min(a) == p)
                      for p, a in by_prime.items()), "diferencia")
            previous = set()
            for paid, values, unit, total, HT in constraints:
                E = {p: by_prime[p] if mutation else by_prime[p] & HT for p in paid}
                assigned = set.union(*E.values())
                check(assigned == HT & set(covered) and len(HT-assigned) == V,
                      "restricción", sorted(HT), E)
                pairs = {p for p in paid if len(E[p]) == 2}
                check(all(E[p] == by_prime[p] for p in pairs), "pareja nueva")
                cut_pairs += len(pairs)
                discarded += sum(len(by_prime[p]) == 2 and p not in pairs for p in paid)
                heavy = {p: sum(values[x] for x in E[p])-unit for p in pairs}
                bonus = sum(max(0, a) for a in heavy.values())
                count = sum(bool(a) for a in E.values())
                check(total <= (V+count)*unit+bonus, "testigos")
                if len(paid) == 2:
                    previous = {p for p in heavy if heavy[p] > 0}
                else:
                    check(pairs <= previous, "anidamiento de parejas")
    check(choices == 15_015 and witnesses > choices and discarded and cut_pairs, "cobertura del test")
    print("n=13", choices, witnesses, cut_pairs, discarded)


def log_bounds(M):
    # log M = suma_{j=2}^M -log(1-1/j). Cota geométrica del resto en cada j.
    scale = 10**27
    low = high = 0
    for j in range(2, M+1):
        power = 1
        for k in range(1, 90):
            power *= j
            low += scale//(k*power)
        high += 89 + scale//(90*(j-1)*power)+1
    return F(low, scale), F(low+high, scale)


def partition(f, M, beta):
    """Cada término de cada fase se suma solo en el intervalo donde pertenece a un segmento."""
    def reduced(z, d):
        g = gcd(z, d)
        return z//g, d//g

    start = reduced(R, M)
    upper_band = reduced(R*beta.numerator, beta.denominator)
    events = {q: [] for q in (start, (R, 1), (R//2, 1), upper_band)}
    cache = {}

    def boundary(z):
        if z not in cache:
            count = z*M//R
            cache[z] = ([None]+[events.setdefault(reduced(z, d), []) for d in range(1, count+1)]
                        + [events[start]]*(M-count))
        return cache[z]

    heights = [y*f.D for y in f.y]
    for i, x in enumerate(f.x[:f.size]):
        for path in (range(i, -1, -1), range(i, len(f.x))):
            for j, k in pairwise(path):
                a, b = abs(f.x[j]-x), abs(f.x[k]-x)
                slope = (heights[k]-heights[j])//(b-a)
                intercept = heights[j]-slope*a
                lower, upper = boundary(a), boundary(b)
                for d in range(1, (b*M-1)//R+1):
                    lower[d].extend((i, intercept, d*slope))
                    upper[d].extend((i, -intercept, -d*slope))
    return events


def sandwich(left, right, span, den):
    """Cotas por el punto medio y el trapecio para el máximo de rectas, en unidades de 1/U."""
    if len(left) == 2:
        # La envolvente añade a la primera recta un triángulo en el extremo derecho.
        u, v = left[0]-left[1], right[1]-right[0]
        check(u >= 0 and v > 0, "extremos de las dos rectas")
        num = span*((left[0]+right[0])*(u+v)+v*v)
        den *= u+v
        return num//den, -(-num//den)
    middle = [a+b for a, b in zip(left, right)]
    below = span*max(middle)
    above = span*(max(left)+max(right))
    if above-below <= 4*den:
        return below//den, -(-above//den)
    a, b = sandwich([2*x for x in left], middle, span, 4*den)
    c, d = sandwich(middle, [2*x for x in right], span, 4*den)
    return a+c, b+d


def crossings():
    # Recta adicional ganadora en el centro y un cruce en el borde izquierdo.
    for left, right, area in (([6, 0, 4], [0, 6, 4], F(14, 3)),
                              ([1, 1], [0, 2], F(3, 2))):
        low, high = sandwich(left, right, U, 2)
        check(low <= U*area <= high and high-low < 1000, "test de cruces")


def integrate(f, M, beta):
    events = partition(f, M, beta)
    denominator = lcm(*range(1, M+1), beta.denominator)
    knots = sorted(events, key=lambda x: denominator*x[0]//x[1])
    check(F(*knots[0]) == F(R, M) and knots[-1] == (R, 1), "dominio")
    baseline = [f.D*y for y in f.y[:f.size]]
    A, B = baseline.copy(), [0]*f.size
    low = high = direct = traps = 0

    def apply(point):
        it = iter(events.pop(point))
        for i, s, t in zip(it, it, it, strict=True):
            A[i] += s
            B[i] += t

    for index, (l, r) in enumerate(pairwise(knots)):
        apply(l)
        (a, b), (c, d) = l, r
        if index % 1997 == 0 or index == len(knots)-2:
            p, q = a+c, b+d
            for i, x in enumerate(f.x[:f.size]):
                actual = sum(f.evaluate(x*q+h*p, q)
                             for h in range(-(x*q//p), (R-x)*q//p+1))
                check(actual == A[i]*q+B[i]*p, "suma directa", i, p, q)
                direct += 1
        if a*2 >= b*R and c*beta.denominator <= d*R*beta.numerator:
            continue
        left = [b*v+a*w for v, w in zip(A, B)]
        right = [d*v+c*w for v, w in zip(A, B)]
        m, n = max(left), max(right)
        span, den = U*(c*b-a*d), 2*R*f.D*Y*(b*d)**2
        i = left.index(m)
        if right[i] == n:
            traps += 2  # Permite otro ganador empatado en el extremo derecho.
            num = span*(m*d+n*b)
            low += num//den
            high += -(-num//den)
        else:
            # Toda otra recta con extremo izquierdo <= al de j está dominada
            # por j en ambos extremos. Lo mismo por i para el extremo derecho.
            j = right.index(n)
            keep = [i, j] + [k for k in range(f.size)
                             if left[k] > left[j] and right[k] > right[i]]
            traps += 2*(len(keep)-1)
            u, v = sandwich([left[k]*d for k in keep], [right[k]*b for k in keep], span, den)
            low += u
            high += v
    apply((R, 1))
    check(A == baseline and not any(B), "cierre de las fases")
    return F(low, U), F(high, U), len(knots)-1, direct, traps


def certify(name, f, M, beta, target, expected):
    low, high, intervals, direct, traps = integrate(f, M, beta)
    log_low, log_high = log_bounds(M)
    tail = f.tail(M)
    fixed = beta-F(1, 2)+tail
    lower = f.mass*log_low-fixed-high
    upper = f.mass*log_high-fixed-low
    check(0 <= upper-lower < F(1, 10**12), "precisión de la integral")
    # Presupuesto de errores del certificado publicado, aparte de los nuestros.
    log_error = F(2*M.bit_length()*9, 43*3**43*8)
    published_low = lower-log_error-F(traps, 10**16)
    check(published_low > target, "cota", name)
    check(published_low*10**10//1 == upper*10**10//1, "dígitos del margen")
    digits = tuple(x*10**10//1 for x in (lower, f.mass, f.minimum, tail))+(intervals,)
    check(digits == expected, "contraste", name, digits)
    if name == "A":
        check(published_low > F(417, 10000)*f.mass, "desplazamiento")
        check(target > F(887, 10000)*F(42, 100) and target > F(745, 10000)*F(1, 2), "porcentajes A")
    else:
        check(target > F(142, 10000)*F(1, 4), "porcentaje B")
    print(name, "masa", f.mass, "cola", tail, "intervalos", intervals, "sumas directas", direct)
    print("margen x 10^14 en", lower*10**14//1, -(-upper*10**14//1), "trapecios a lo sumo", traps)


if __name__ == "__main__":
    A, B = read_tables()
    boundaries(A)
    crossings()
    finite([A, B], "--self-test" in sys.argv)
    certify("A", A, 430, F(1), F(3728, 100000), (372820244, 8927312679, 1297514000, 1701984, 80364))
    certify("B", B, 365, F(3, 4), F(357, 100000), (35738426, 8286745897, 873109000, 1342233, 32242))
    print("CONTROL_OK B-222 revisión")
