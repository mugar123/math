"""B-229. Contraste de las tablas, las cotas y las fronteras con aritmética exacta."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import ceil, factorial
from pathlib import Path
import json
import lzma
import sys


SOURCE = Path(__file__).resolve().parents[2] / "packets" / "brecha_parejas"
W, SCALE = 10**14, 10**24
# Malla, filas, términos, parámetro a, techo, SHA-256 del archivo del autor.
DATA = {
    19: (960, 12161, 108731, F(".37075"), 370748838,
         "1186f37d3908528fd5cf0e2baef9a3fef8f148e96741f5f17956746a878a52f1"),
    48: (960, 12828, 110250, F(".124461"), 124460052,
         "d6cd27800089e8435dc12a4bdd7e2f3acca5f5f639ff382890643d8f3874361e"),
    50: (1920, 67462, 581283, F(".10847"), 108460631,
         "2aec0eff8439dd1283b33266ed5a82545b7e165bc0524710311b424078b4d24b"),
}


def require(test, *where):
    if not test:
        print("VIOLATION:", *where)
        raise SystemExit(10)


def log_bounds(q):
    """Intervalo racional para -log(1-1/q)."""
    lower = sum(F(1, k*q**k) for k in range(1, 151))
    return lower, lower + F(1, 151*(q-1)*q**150)


def threshold(n, b):
    # N = (15/16) 2^m. También encerramos el exceso del mayorante del autor
    # sobre el logaritmo exacto, para decidir su redondeo sin usar su serie.
    m = n.bit_length()
    require(16*n == 15*2**m, "malla", n)
    u, v = log_bounds(2)
    x, y = log_bounds(16)
    extra = 4*m*F(1, 3**51*49*51) / F(8, 9)**2
    lo = ceil(SCALE*(m*u-y-b))
    hi = ceil(SCALE*(m*v-x+extra-b))
    require(lo == hi, "redondeo de r", n, lo, hi)
    return hi


class Grid:
    """Descompone [i,j) en bloques diádicos y suma de la raíz a las hojas."""
    def __init__(self, n):
        self.n = n
        self.base = 1 << (n-1).bit_length()
        self.node = [0]*(2*self.base)

    def put(self, i, j, weight):
        require(0 <= i < j <= self.n, "intervalo", i, j)
        i += self.base
        j += self.base
        while i < j:
            if i % 2:
                self.node[i] += weight
                i += 1
            if j % 2:
                j -= 1
                self.node[j] += weight
            i //= 2
            j //= 2

    def cells(self):
        for i in range(1, self.base):
            self.node[2*i] += self.node[i]
            self.node[2*i+1] += self.node[i]
        require(not any(self.node[self.base+self.n:]), "fuera de malla")
        return self.node[self.base:self.base+self.n]


def table(tag, mutate):
    size, count, terms, a, cap, digest = DATA[tag]
    raw = (SOURCE / f"reserva{tag}.json.xz").read_bytes()
    require(sha256(raw).hexdigest() == digest, "fuente", tag)
    n, low, rows = json.loads(lzma.decompress(raw))
    require((n, low, len(rows)) == (size, 1, count), "cabecera", tag)
    budget = Grid(n//2)
    direct = Grid(n)
    num = negative = clipped = area = 0
    for row in rows:
        require(len(row) == 5 and all(type(z) is int for z in row), "fila")
        k, width, left, change, w = row
        last = k+width
        right = left+change
        require(0 < k < last <= n//2 and 0 < w <= W, "paso o peso", row)
        require(0 <= left <= k and 0 <= right <= last, "origen", row)
        budget.put(k, last, w)
        # Avanzar las dos progresiones de extremos por separado. El denominador
        # usa la distancia antes del recorte, incluso si se rebasa n.
        while left < n:
            negative += right < left
            clipped += right > n
            num += 1
            distance = abs(right-left)
            require(distance > 0, "trayectoria estacionaria", row)
            bottom, top = min(left, right), min(n, max(left, right))
            amount = (width*w*(SCALE//(2*W))) // distance
            direct.put(bottom, top, amount)
            area += (top-bottom)*amount
            left += k
            right += last
    spent = budget.cells()
    require(num == terms and negative and clipped, "términos", tag, num)
    require(spent[0] == 0 and max(spent) <= W, "presupuesto", tag)
    cells = direct.cells()
    require(sum(cells) == area, "área", tag)
    r = threshold(n, F(tag, 100))
    if mutate:
        # Una orientación sin el reflejo deja intactos filas y presupuestos.
        cells_to_add = [0]*n
    else:
        cells_to_add = cells[::-1]
    shortfall = sum(max(0, r-i-j) for i, j in zip(cells, cells_to_add))
    cost = F(shortfall, n*SCALE)
    require(cost < a, "integral (15)", tag, ceil(10**9*cost), cap)
    require(ceil(10**9*cost) == cap, "techo (15)", tag)
    print("plan", tag, "filas", count, "términos", num, "decrecientes", negative,
          "recortes", clipped, "máximo", max(spent), "numerador", shortfall,
          "techo", cap)


def constants():
    # 1/e por la serie alternada. C^2=3(1-log 2)^2/(8u).
    upper = sum(F((-1)**i, factorial(i)) for i in range(23))
    lower = upper - F(1, factorial(23))
    l2, h2 = log_bounds(2)
    c = F("0.30980826")
    require(h2 < F("0.69314718056"), "log 2")
    require(c**2 < 3*(1-h2)**2/(8*upper)
            and 3*(1-l2)**2/(8*lower) < (c+F(1, 10**8))**2, "C")
    require(F(1, 3) < lower < upper < F(".37") < F(10, 27), "exponente")
    require(F(".86") < F(".88") < 2-3*upper
            and 2-3*lower < F(".90") < 3*(1-upper)/2
            and 3*(1-lower)/2 < F(".97") < F(".99"), "escalas")
    require(F(17, 30)+F(1, 10) < 2-3*upper, "primos cortos")
    # El error de log 2 es mucho menor que las holguras.
    plans = {i: (data[3], F(i, 100)) for i, data in DATA.items()}
    plans[0] = (F(0), F("0.69314718056"))
    base = F(".537282")
    references = ((0, ".645", 0, ".161206"), (0, ".346", -1, ".0465"),
                  (48, "1", 0, ".1896"), (50, ".97", 0, ".18996"),
                  (19, "2.86", 0, ".13137"), (19, "2.86", 1, ".238"))
    stronger = ((0, ".417", -1, ".07475"), (48, ".857", 0, ".21439"),
                (50, ".822", 0, ".21467"), (19, "2.29", 0, ".16884"),
                (19, "2.29", 1, ".25421"))
    for j, cases in enumerate((references, stronger)):
        margins = []
        for tag, t, mode, target in cases:
            a, b = plans[tag]
            t = F(t)
            p = {0: F(1, 2), 1: base, -1: base/2}[mode]
            # d = x en la primera familia, d=x^2 en la segunda.
            def gain(x):
                return t*(p-a-b*x**(j+1)) + c*x**(j+2)
            center = F(j+1, j+2)*t*b/c
            gap = gain(center)-F(target)
            require(gap > 0 and gain(center) <= min(gain(0), gain(1)),
                    "punto crítico", tag, t, mode)
            margins.append(gap*10**10//1)
        print("márgenes por 10^10", ("base", "condicional")[j], margins)
    for k, t, price, gap in ((".13137", "2.86", ".037282", ".23799"),
                             (".18996", ".97", ".0035738", ".19342"),
                             (".16884", "2.29", ".037282", ".25421"),
                             (".21467", ".822", ".0035738", ".21760")):
        require(F(k)+F(t)*F(price) > F(gap), "tabla de precios", t)
    for k, width, count in ((".18996", ".1899", ".00005"),
                             (".21467", ".2146", ".00006")):
        require(F(k)-F(width) > F(count), "anticipación", width)


def frontier():
    # 2 < 19^(1/e) < 3 porque 27/10 < e < 3 y 3^27 > 19^10.
    require(2**3 < 19 and 3**27 > 19**10, "corte")
    n = 19
    low = (3, 5, 7)
    high = (11, 13, 17, 19)
    sites = range(1, n+1)
    singles = [(i,) for i in sites]
    classes = {p: [tuple(range(a, n+1, p)) for a in range(1, p+1)]
               for p in low+high}
    options = dict(classes)
    for p in high:
        options[p] = singles+[s for s in classes[p] if len(s) == 2]

    def weight(s, dual):
        return sum(dual[i-1] for i in s)

    def verify(tariff, degree, below, above, dual, expected):
        # Certificado de cobertura en unidades 1/degree.
        # Fase positiva = pareja, negativa = un sitio.
        cost, hits = 0, [0]*(n+1)
        for p, counts in zip(low, below, strict=True):
            require(sum(counts) == degree and min(counts) >= 0, "peso inferior")
            for s, m in zip(classes[p], counts, strict=True):
                for i in s:
                    hits[i] += m
        for p, entries in zip(high, above, strict=True):
            require(sum(v for _, v in entries) == degree, "peso superior")
            for start, v in entries:
                s = (-start,) if start < 0 else (start, start+p)
                require(v > 0 and s in options[p], "opción superior", p, s)
                cost += v*(p in tariff and len(s) == 2)
                for i in s:
                    hits[i] += v
        require(F(cost, degree) == expected and min(hits[1:]) >= degree,
                "primal de precio", tariff)
        # Pesos de sitio en tercios, sin restricción de máximo uno.
        require(len(dual) == n and min(dual) >= 0, "signo dual")
        bound = sum(dual)
        for p in low+high:
            bound -= max(weight(s, dual)-3*(p in tariff and len(s) == 2)
                         for s in options[p])
        require(F(bound, 3) == expected, "dual de precio", tariff)

    w11 = [min(i, 20-i, 6) for i in sites]
    verify({11}, 21,
           [(11, 5, 5), (5, 7, 9, 0, 0), (0, 3, 5, 0, 9, 1, 3)],
           [[(4, 10), (6, 4), (-8, 7)], [(1, 5), (2, 6), (3, 2), (5, 7), (6, 1)],
            [(-9, 5), (-10, 5), (-11, 11)], [(-6, 5), (-9, 8), (-14, 8)]],
           w11, F(2, 3))
    w13 = [2, 3, 3, 3, 5, 5, 5, 4, 5, 5, 5, 4, 5, 5, 5, 3, 3, 3, 2]
    for tariff, expected in (({13}, F(1, 3)), ({11, 13}, F(4, 3))):
        verify(tariff, 9,
               [(5, 2, 2), (1, 4, 4, 0, 0), (3, 2, 1, 0, 3, 0, 0)],
               [[(3, 2), (4, 4), (5, 1), (6, 2)], [(5, 3), (-9, 3), (-10, 3)],
                [(2, 1), (-9, 2), (-11, 6)], [(-6, 4), (-14, 5)]],
               w13, expected)
    # Defecto mínimo sin y con la banda superior. Para el dual del
    # defecto sí hay un tope uno, aquí nueve novenos.
    weights = [8, 9, 9, 8, 9, 9, 7, 9, 9, 8, 9, 9, 7, 9, 9, 8, 9, 9, 8]
    require(min(weights) >= 0 and max(weights) <= 9, "caja del defecto")
    val = sum(weights)-sum(max(weight(s, weights) for s in classes[p]) for p in low)
    require(F(val, 9) == F(16, 3), "dual de defecto")
    deficit = [3]*(n+1)
    for p, row in zip(low, [(2, 0, 1), (0, 1, 1, 1, 0), (1, 1, 1, 0, 0, 0, 0)],
                      strict=True):
        require(min(row) >= 0 and sum(row) == 3, "masa primal")
        for hits, num in zip(classes[p], row, strict=True):
            for i in hits:
                deficit[i] -= num
    require(sum(max(0, d) for d in deficit[1:]) == 16, "primal de defecto")
    unions = {0}
    for p in low+high:
        choices = [sum(1 << (i-1) for i in s) for s in classes[p]]
        unions = {s | t for s in unions for t in choices}
        if p in (7, 19):
            require(n-max(s.bit_count() for s in unions) == (7 if p == 7 else 1),
                    "huecos enteros", p)
    # Dos clases enteras con sendas parejas de huecos y un sitio común.
    taken = set().union(classes[3][1], classes[5][3], classes[7][1])
    one = set(classes[11][0])
    two = set(classes[17][0])
    require(not taken.intersection(one | two) and one & two == {1}
            and len(one | two) == 3, "sitio compartido")
    # Con n=5, H*=H=0. Si se borrase la rama nula, una cota por el
    # máximo con cero podría dar una separación falsa.
    require(set().union(*(range(a, 6, p) for a, p in ((1, 2), (1, 3), (2, 5))))
            == set(range(1, 6)), "ejemplo n=5")
    print("n=19 H,H* sin superiores 7,16/3 y con todos 1,0",
          "precios 11,13,ambos 2/3,1/3,4/3")


def translated_witnesses():
    n = 12
    low, high = (3, 5), (7, 11)
    domain = range(1, n+1)
    count = doubles = cuts = partial = exhausted = 0
    for a, b, r, s in product(*(range(1, p+1) for p in low+high)):
        deg = [0]*(n+1)
        for p, start in zip(low, (a, b)):
            for i in range(start, n+1, p):
                deg[i] += 1
        left = set(range(r, n+1, 7))
        right = set(range(s, n+1, 11))
        empty = {i for i in domain if not deg[i]}
        left &= empty
        right &= empty
        both = left & right
        uncovered = empty-(left | right)
        # Repartir solo la intersección, después de excluir los bajos.
        for flags in product((False, True), repeat=len(both)):
            first = (left-both) | {i for i, flag in zip(both, flags) if flag}
            fibers = (sorted(first), sorted(right-first))
            require(set().union(*fibers) == empty-uncovered, "reparto")
            count += 1
            g = [max(0, v-1) for v in deg]
            doubles += sum(len(f) == 2 for f in fibers)
            for masses in ((0, 0), (15, 15), (5, 5), (6, 9)):
                target = 15*len(uncovered)
                for f, m in zip(fibers, masses):
                    if len(f) == 2:
                        target += 15-m
                actual, needed = [0]*(n+1), [0]*(n+1)
                pair_mass = [0, 0]
                for j in range(n):
                    for i in domain:
                        actual[i] += 15*(int((i-a-j) % 3 == 0)+int((i-b-j) % 5 == 0))
                        needed[i] += 15*(1+(g[i-j] if i > j else 0))
                    for z, (p, f, m) in enumerate(zip(high, fibers, masses)):
                        if not f or f[0]+j > n:
                            actual[n] += 15  # opción libre
                            exhausted += bool(f)
                        else:
                            actual[f[0]+j] += 15
                            if len(f) == 2 and f[1]+j <= n:
                                require(f[1]-f[0] == p, "diferencia")
                                actual[f[1]+j] += m
                                pair_mass[z] += m
                            elif len(f) == 2 and j < 4 and masses == (5, 5):
                                cuts += 1
                    h = j+1
                    require(all(v <= h*m for v, m in zip(pair_mass, masses)), "tope")
                    # Error mínimo compatible punto por punto con (9).
                    delta = sum(max(0, y-x) for x, y in zip(actual, needed))
                    require(delta <= h*target+15*h*(h-1)//2, "carencias", masses, h)
                    partial += 1
    require((count, doubles, cuts) == (1251, 186, 261) and exhausted > 0, "casos")
    print("traslados", count, "fibras", doubles, "recortes", cuts, "pruebas", partial)


def local_counts():
    # Aritmética de los pasos finitos, sin imponer los tamaños asintóticos.
    n = 119
    primes = (7, 11, 13, 17, 19, 23)
    s = len(primes)-1
    den = 1
    for p in primes:
        den *= p
    weights = [6*den//p for p in primes[:s]]
    reciprocal = [den//p for p in primes]
    m, m0 = sum(reciprocal), sum(reciprocal[:s])
    require(6**3 > n, "unicidad de la terna")
    # Multiplicar por m0 para centrar X, Y, D sin denominadores.
    coefficients = []
    for vec in [[1, 1, 0, 0, 0, 0], weights+[0], [1]*6]:
        mean = sum(t*r for t, r in zip(vec, reciprocal))
        c = [m0*t-mean*int(i < s) for i, t in enumerate(vec)]
        require(sum(t*r for t, r in zip(c, reciprocal)) == 0, "centrado")
        coefficients.append(c)
    totals = trials = removed = positive = 0
    for seed in range(2*n+1):
        origins = [seed if seed < n else seed*(i+1)**2+5*i for i in range(6)]
        if seed == 2*n:
            origins = [60, 60, 60, 60, 61, 62]
        rows = [tuple(z for z, p in enumerate(primes) if (x-origins[z]) % p == 0)
                for x in range(1, n+1)]
        g, sq = [], [[], [], []]
        marked = set()
        lower = marked_sum = tail = 0
        for row in rows:
            d = len(row)
            g.append(max(d-1, 0))
            for z, c in enumerate(coefficients):
                sq[z].append(sum(c[r] for r in row)**2 if d >= 2 else 0)
            hit = [r for r in row if r < s]
            if len(hit)**2 > 4*s:
                tail += len(hit)**2
                removed += 1
            elif 0 in hit and 1 in hit:
                y = sum(weights[r] for r in hit)
                lower += 2*max(0, y-2*den)
                positive += y > 2*den
                for r in hit:
                    if r >= 2:
                        require(r not in marked, "tercero repetido")
                        marked.add(r)
                        marked_sum += 2*weights[r]
                        totals += 1
        require(tail <= 2*s*s and lower <= marked_sum, "recorte o tercera marca")
        for z, c in enumerate(coefficients):
            largest = max(abs(t) for t in c)
            error = sum(abs(t) for t in c)**2
            diff = [u-2*largest**2*v for u, v in zip(sq[z], g)]
            if z == 2:
                require(sum(diff) <= error and c[-1] == m0 and c[0] == m0-m,
                        "paso de banda sin peso")
            else:
                # Para E={y}, h*f es el indicador de la ventana que acaba
                # en y. Sumar en y da (4) para todo E, incluidos los vacíos.
                for h in (1, 37, n):
                    for y in range(1, n+1):
                        require(sum(diff[max(0, y-h):y]) <= error, "ventana", y, h)
                        trials += 1
    # E={1}, h=n, residuo cero módulo dos. Sustituir tau por d falla.
    require(F(1, 2*n) <= F(1, n) < F(1, 2), "borde")
    require(removed and totals and positive, "esfuerzo")
    print("ventanas", trials, "marcas", totals, "sitios retirados", removed,
          "con Y mayor que dos y marcas", positive)


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    for tag in DATA:
        table(tag, len(sys.argv) > 1)
    constants()
    frontier()
    translated_witnesses()
    local_counts()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
