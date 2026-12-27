"""B-224. Contraste racional independiente de tablas, perfiles y márgenes."""
import argparse
import ast
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
import json
import lzma
from math import ceil, factorial, gcd, lcm
from pathlib import Path

PACKETS = Path(__file__).resolve().parents[2] / "packets"
W, S = 10**14, 10**24
MID = F(1, 2)
A0, A1, A2 = F(709, 960), F(74071, 100000), F(1423, 1920)
# Nombre, N, l, corte, inverso de la perturbación, cota, filas y segundas filas.
CASES = (
    ("plan", 7680, 2, F(1), 0, F(".03781"), 56288, 291),
    ("trescuartos", 1920, 1, F(3, 4), 0, F(".00417"), 1356, 8),
    ("libre", 1920, 1, A0, 0, F("-.00014"), 21970, 0),
    ("masa", 1920, 1, A2, 0, F("-.04855"), 22240, 0),
    ("mas", 1920, 1, A2, 4, F("-.0063"), 20619, 0),
    ("menos", 1920, 1, A2, -22, F(".00233"), 20501, 0),
)
SHA = {
    "plan": "89e18d2caf1ee1c475a1a496d2dfb1f52a091c281e9781f246fa6535b0cf06c4",
    "trescuartos": "7f4431dfc4ab65273717a5e9110840afcfd1557cdda39b2eb4debac7c4f48c18",
    "libre": "3d23a234979e6fc390e31d5a613a58b06bf0ba24dcdbe3235a031699acad940f",
    "masa": "01c9b96d492428d5fff4f9e7d5bc127133ff95036f0209568757a4a0f3838a2d",
    "mas": "0b97568984beaceb7366512357b2b19cfd1001c0c2a1aec68bc2ffb473cffd91",
    "menos": "6a0fdea9c7f4176ddba860880a149c11f24c7dd474059fdad9992828cd898c7b",
    "certificado": "b69ee666d966f5cd7b2f6736f6090718fbb83002d4c6ff71499fa4ed32c4d720",
    "perfiles": "984e342ee701631f6b95a902bf29706e1a423a716f34dc300a427a97ed77d677",
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def table(name):
    folder = "fraccional" if name == "certificado" else "defecto_mitad"
    encoded = (PACKETS / folder / (name + ".json.xz")).read_bytes()
    require(sha256(encoded).hexdigest() == SHA[name], "huella " + name)
    return json.loads(lzma.decompress(encoded))


@cache
def reduced(p, q):
    """log(p/q) para q <= p <= 2q, con z=1-q/p. Cota de la cola por 2^-140."""
    require(0 < q <= p <= 2*q, "dominio del logaritmo")
    if p == q:
        return F(0), F(0)
    # Se redondean hacia abajo las potencias y los términos por separado.
    # El error de una potencia es menor que dos unidades por z <= 1/2.
    scale = 1 << 132
    term, total = scale, 0
    for i in range(1, 141):
        term = term * (p-q) // p
        total += term // i
    return F(total, scale), F(total + 3*140 + 1, scale)


@cache
def logs(p, q=1):
    k = (p // q).bit_length() - 1
    return tuple(k*u + v for u, v in zip(reduced(2, 1), reduced(p, q << k)))


@cache
def fixed_log(p, q):
    """Intervalo prescrito en (18). Se contrasta con otra serie en logs()."""
    def partial(a, b):
        z = F(a-b, a+b)
        power, step, total = z, z*z, 0
        for d in range(1, 49, 2):
            total += power * (2*10**20) // d
            power *= step
        return total

    m, k = q, 0
    while 2*m <= p:
        m *= 2
        k += 1
    v = k*partial(2, 1) + partial(p, m)
    low, high = F(v, 10**20), F(v + 25*(k+1), 10**20)
    x, y = logs(p, q)
    require(low <= x <= y <= high, "intervalo logarítmico")
    return low, high


def parameters(n, start, end, j):
    half = n // 2
    limits = [W if start <= i < half or i >= end else 0 for i in range(n)]
    if not j:
        # Se comprueba también el redondeo exacto prescrito en §5.1.
        def upper(p, q):
            z = F(p-q, p+q)
            return 2*(sum(z**i/i for i in range(1, 48, 2)) + z**49/(49*(1-z*z)))
        den, extra = start, F(0)
        while n > 2*den:
            den *= 2
            extra += upper(2, 1)
        r = F(ceil(S*(extra + upper(n, den))), S)
        require(r >= logs(n, start)[1], "r insuficiente")
        return limits, r, MID

    require(end == 1423 and j in (4, -22), "perturbación")
    # Integrales en la banda tarifada, con h_j exacta. Cada primitiva
    # es creciente en el logaritmo o decreciente en todo el intervalo.
    alpha = F(end, n)
    bounds = [(u, v) for u in fixed_log(2, 1) for v in fixed_log(n, end)]
    # Primero se separan los dos sumandos, tal como en el redondeo del autor.
    upper_r = (max(u-v for u, v in bounds)
               + max((u*u-v*v)/(2*j) for u, v in bounds))
    require(upper_r >= max((u-v)*(1 + (u+v)/(2*j)) for u, v in bounds), "R_j")
    lower_c = min(alpha*(1+(1+v)/j) - MID*(1+(1+u)/j) for u, v in bounds)
    for i, b in enumerate(limits):
        if not b:
            continue
        endpoint = i+1 if j > 0 else i
        floor_h = min(1 + x/j for x in fixed_log(n, endpoint))
        limits[i] = w = (W*floor_h) // 1
        require(0 < F(w, W) <= min(1 + x/j for x in logs(n, endpoint)), "peso")
        upper_r += F(w, W)*fixed_log(i+1, i)[1]
        if i >= end:
            lower_c += F(w, W*n)
    return limits, F(ceil(S*upper_r), S), lower_c


def measure(n, rows, limits, need_pairs=True, precision=S):
    """Suma positiva en nodos diádicos. Se refleja tras integrar todas las filas."""
    require(precision % (2*W) == 0, "escala espacial")
    size = 1 << (n - 1).bit_length()
    tree, paid = [0]*(2*size), [0]*n
    count = clipped = backwards = moment = 0
    for k, d, a, b, z in rows:
        require(all(type(v) is int for v in (k, d, a, b, z)), "entero")
        require(0 < k < k+d <= n and z > 0, "paso")
        require(0 <= a <= k and 0 <= a+b <= k+d, "fase")
        for i in range(k, k+d):
            paid[i] += z
            require(paid[i] <= limits[i], f"presupuesto de la celda {i}")
        x, y = a, a+b
        per_row = 0
        top = need_pairs and 2*k >= n
        numerator = (precision // (2*W))*d*z
        while x < n:
            if x == y or y < 0 or (top and y > n):
                raise ValueError("velocidad nula, salida inferior o pareja truncada")
            height = numerator // abs(y-x)
            clipped += y > n
            backwards += y < x
            if y < x:
                left, right = y, x
            else:
                left, right = x, min(y, n)
            moment += (right-left)*height
            lo, hi = size+left, size+right
            while lo < hi:
                if lo & 1:
                    tree[lo] += height
                    lo += 1
                if hi & 1:
                    hi -= 1
                    tree[hi] += height
                lo >>= 1
                hi >>= 1
            per_row += 1
            x += k
            y += k+d
        require(not top or per_row == 2, "falta un testigo")
        count += per_row
    for i in range(1, size):
        tree[2*i] += tree[i]
        tree[2*i+1] += tree[i]
    leaves = tree[size:size+n]
    require(sum(leaves) == moment and not any(tree[size+n:]), "masa espacial")
    folded = [u+v for u, v in zip(leaves, reversed(leaves))]
    return paid, folded, (count, clipped, backwards)


def check_table(case, alter=False):
    name, n, start, alpha, j, cap, first, second = case
    N, cut, one, two = table(name)
    end = int(n*alpha)
    require(N == n and cut == start and n*alpha == end, "malla " + name)
    require(len(one) == first and len(two) == second, "filas " + name)
    limits, r, c = parameters(n, start, end, j)
    if alter:
        # Desplazar una compra exterior a la celda prohibida contigua.
        row = next(row for row in one if row[0] >= end)
        row[0], row[1], row[2], row[3] = end-1, 1, 0, 1
    paid, p, stats = measure(n, one, limits)
    tariff = [W if n//2 <= i < end and 500*(i+1) <= 269*n else 0 for i in range(n)]
    extra, q, stats2 = measure(n, two, tariff)
    require(stats2[:2] == (2*second, 0), "parejas de pago")
    outside = F(sum(paid[end:]), n*W)
    charge = F(sum(extra), n*W)
    target = r - (F(3, 50) if name == "masa" else 0)
    require((S*target).denominator == 1, "escala")
    level = int(S*target)
    d1 = F(sum(max(0, level-u) for u in p), S*n)
    d2 = F(sum(max(0, level-u-v) for u, v in zip(p, q)), S*n)
    upper = d1+outside-c
    require(upper < cap, "margen inicial " + name)
    print(name, "términos/recortes/descensos", *stats, "techo a 10^9", ceil(10**9*upper))
    if second:
        slack = MID-d2-outside-charge
        require(0 < charge < cap and slack > F(1, 10**6), "precio o cierre")
        print("  precio ≤", ceil(charge*10**12), "/10^12, holgura =", slack)
    return upper


def check_b107():
    n, start, rows, reserve = table("certificado")
    require((n, start, len(rows), len(reserve)) == (3840, 2, 24684, 1920), "B-107 malla")
    require(all(type(z) is int and z >= 0 for z in reserve), "B-107 reserva")
    limits = [0]*start + [W]*(n-start)
    unit = 10**26
    used, density, stats = measure(n, rows, limits, False, unit)
    require(sum(used) + sum(reserve) == sum(limits), "B-107 saldo")
    floor_b = min(F(y, unit)+F(v, 2*W) for y, v in zip(density, reserve+reserve[::-1]))
    margin = floor_b - logs(n, start)[1]
    require(margin > F(".148821703710") > F(".14"), "B-107 holgura")
    print("B-107", *stats, "margen a 10^15 por defecto", margin*10**15 // 1)


def profiles():
    """Datos literales de B-222. No se carga ni se ejecuta ningún verificador."""
    source = (PACKETS / "paresfinales" / "verificar.py").read_bytes()
    require(sha256(source).hexdigest() == SHA["perfiles"], "huella de los nudos")
    data = {}
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
            if key in ("PROF", "PROQ"):
                require(key not in data, "nudos duplicados")
                data[key] = ast.literal_eval(node.value)
    return data["PROF"], data["PROQ"]


def profile_bound(knots, cutoff, stop, target, expected):
    """Mayoración convexa por cuerdas, sin calcular los cruces de la envolvente."""
    width, norm = 100000, 10**7
    half = width // 2
    require(knots[0][0] == 0 and knots[-1][0] == half, "extremos del perfil")
    points = knots + [(width-x, y) for x, y in knots[-2::-1]]
    xs, ys = zip(*points)
    widths = [v-u for u, v in zip(xs, xs[1:])]
    require(min(widths) > 0 and min(ys) > 0 and max(ys) == norm, "perfil")
    area = F(sum(dx*(u+v) for dx, u, v in zip(widths, ys, ys[1:])), 2*width*norm)
    scale = lcm(*widths)
    ys = [y*scale for y in ys]
    norm *= scale
    slopes = [0] + [(y-x)//d for x, y, d in zip(ys, ys[1:], widths)] + [0]
    variation = sum(abs(v-u) for u, v in zip(slopes, slopes[1:]))
    tail = F(ys[0], 2*(cutoff-1)*norm) + F(width*variation, 32*cutoff**2*norm)
    # Para cada ancla se recorren los dos lados de fuera hacia dentro.
    # Se reemplaza la recta del intervalo anterior por la del nuevo.
    transitions = {}
    n = len(knots)
    for i in range(n):
        for side in (-1, 1):
            previous_a = previous_b = 0
            far = 0 if side < 0 else len(xs)-1
            for j in range(far, i, -side):
                distance = abs(xs[j]-xs[i])
                b = (ys[j]-ys[j-side]) // abs(xs[j]-xs[j-side])
                a = ys[j] - b*distance
                change = (i, a-previous_a, b-previous_b)
                transitions.setdefault(distance, []).append(change)
                previous_a, previous_b = a, b

    events = {(stop, 1): [], (half, 1): []}
    for d, group in transitions.items():
        for k in range(1, d*cutoff//width+1):
            g = gcd(k, d)
            events.setdefault((d//g, k//g), []).append((k, group))
    keys = sorted(events, key=lambda a: (a[0] << 36)//a[1], reverse=True)
    require(keys[0] == (width, 1) and len(keys)-1 == expected, "eventos del perfil")
    require(keys[-1][0]*cutoff == width*keys[-1][1], "fin del barrido")
    intercept, slope = ys[:n], [0]*n
    unit = 10**20

    def peak(x, y):
        top = intercept[0]*y+slope[0]*x
        index = 0
        for i in range(1, n):
            value = intercept[i]*y+slope[i]*x
            if value > top:
                top, index = value, i
        return top, index

    def chord(a, b, u, i, c, d, v, j, depth):
        # a/b > c/d. Los valores extremos de la envolvente son u/b y v/d.
        if i == j or depth == 0:
            den = 2*width*norm*(b*d)**2
            return -(-(a*d-b*c)*(u*d+v*b)*unit // den)
        x, y = a*d+b*c, 2*b*d
        g = gcd(x, y)
        x, y = x//g, y//g
        w, k = peak(x, y)
        return (chord(a, b, u, i, x, y, w, k, depth-1)
                + chord(x, y, w, k, c, d, v, j, depth-1))

    amount = 0
    for (a, b), (c, d) in zip(keys, keys[1:]):
        require(a*d > b*c, "orden de eventos")
        for multiplier, changes in events[a, b]:
            for i, da, db in changes:
                intercept[i] += da
                slope[i] += multiplier*db
        if a <= b*stop and c >= d*half:
            continue
        amount += chord(a, b, *peak(a, b), c, d, *peak(c, d), 16)
    margin = area*logs(cutoff)[0] - F(amount, unit) - F(stop-half, width) - tail
    print("B-222", len(knots), "nudos izquierdos, margen a 10^13 por defecto",
          margin*10**13 // 1)
    require(margin > target, "cota inferior de B-222")
    return margin


def margins(knots):
    require(len(knots) == 21 and len(dict(knots)) == 21, "nudos de B")
    values = dict(knots)
    slope = F(values[17000]-values[3500], 13500)
    intercept = values[3500]+1 - 3500*slope
    require(all(intercept+slope*x >= y for x, y in knots), "recta de (13)")
    excess = (2*intercept+25000*slope)/10**7-1
    require(excess > 0 and slope > 0, "peso de un solo punto")
    require(F(".73854") < A0 < A1 < A2 < F(3, 4), "orden de cortes")

    def lower(alpha):
        width = F(3, 4)-alpha
        return F(".0035738426") - excess*width - slope*width**2/200

    require(lower(A0) > F("-.0009") and lower(A1) > F(".0000039"), "(13)")
    require(A0-MID > F(".0063") > F(".0009"), "norma y perfil cero")
    mass = (F(".04855") - F(".0009"))/F(".06")
    root_mass = F(".04855")/F(".06")
    require(mass > F(".79") and (F(".79")-A1)/(1-A1) > F(".19"), "(16)")
    require((root_mass-A1)/(1-A1) > F(".263"), "(17)")
    require(logs(1920)[1] < 22, "posición del cambio de signo")
    require(sum(F(11**i, factorial(i)) for i in range(36)) > 59800, "exp(11)")
    tail = 8*F("6.64")*F(23, 22)/59800
    require(F("6.64")**2 > 44 and tail < F(".00094"), "Tonelli")
    upper = 22*F(".00233")+F(".00094")
    require(upper == F(".0522") < F(".199")*F(".263"), "(20)")
    require(4*F(".0063") > F(".025"), "desplazamiento inferior")
    print("Cotas de (13)", lower(A0), lower(A1))
    print("Márgenes de desplazamiento", 4*F(".0063")-F(".025"), F(".199")*F(".263")-upper)
    return lower


def compression(results, lower, knots):
    """Solo para la propuesta del revisor en compresion.md."""
    eta, mu = F(".000153951"), F(".048556397")
    u, v = F(".006336910"), F(".002321455")
    for name, top in (("libre", -eta), ("masa", -mu), ("mas", -u), ("menos", v)):
        require(results[name] <= top, "redondeo de " + name)
    b = F(".740701")
    d = A2-b
    require(A0 < b < A1 < A2 and lower(b) > 0, "extremo derecho")
    lam, area = F(".06"), F(".81125")
    s0, s1 = F(".2708"), F(".272")
    den = lam*(1-A2)-d
    require(den > 0, "despeje de la masa")
    min_area = A2+(1-A2)*(mu-lam*A2)/den
    require(min_area > area, "área límite")
    require((area-A2)/(1-A2) > s0 and (area-b)/(1-b) > s1, "pendientes")
    left = A0 + eta*A0/(F("1.5") - area*A0/b)
    require(left > F(".738706"), "extremo izquierdo")
    require(logs(2)[1] < F(".7"), "logaritmo en el tramo alto")
    k = (F("1.5")-area)/A0
    pos = 4*(u+d*s0)
    neg = 22*v+F(".00094")-(22-F(".7"))*d*s0
    lo = pos-F(".02769")*k
    hi = F(".1818")*s1-neg
    require(lo > 0 and hi > 0, "márgenes de compresión")
    print("Compresión, propuesta separada del revisor")
    print("Z_b >", lower(b), "área ≥", min_area, "a* >", left)
    print("Extremos para los límites", pos/k, neg/s1)
    print("Márgenes", lo, hi)

    # Último barrido con los mismos nudos. No entra en la prueba de (A).
    improved = F(".0035877544")
    profile_bound(knots, 1400, 75000, improved, 123673)
    for t, goal in ((".740666", "0"), (".74068", ".00000572"), (".74071", ".00001784")):
        margin = lower(F(t)) + improved - F(".0035738426")
        require(margin > F(goal), "cuota adicional")
        print("Z en", t, ">", margin)


def short_rows():
    """Contraste directo por centros de celda, incluidas las velocidades negativas."""
    examples = reversed_terms = cut_terms = omitted = 0
    z = 37
    for n in range(4, 9):
        for k in range(1, n):
            for d in range(1, n-k+1):
                for a in range(k+1):
                    for last in range(k+d+1):
                        row = k, d, a, last-a, z
                        ends = [(a+j*k, last+j*(k+d)) for j in range(n+1)]
                        if any(x == y and x < n for x, y in ends):
                            continue
                        expected = [0]*n
                        for x, y in ends:
                            if x >= n:
                                omitted += y < n
                                continue
                            reversed_terms += y < x
                            cut_terms += y > n
                            units = F(z*d*S, 2*W*abs(x-y)) // 1
                            for i in range(n):
                                if (2*x-2*i-1)*(2*y-2*i-1) < 0:
                                    expected[i] += units
                                    expected[n-1-i] += units
                        paid, actual, _ = measure(n, [row], [W]*n, False)
                        require(expected == actual and sum(paid) == d*z, "fila corta")
                        examples += 1
    require(min(reversed_terms, cut_terms, omitted) > 0, "casos frontera")
    print("Filas cortas, descensos, recortes y entradas omitidas",
          examples, reversed_terms, cut_terms, omitted)


def six():
    """Con n=6, la clase del 5 nunca tapa los dos huecos de los primos 2 y 3."""
    sites = set(range(1, 7))
    for a in range(2):
        for b in range(3):
            missing = {x for x in sites if x % 2 != a and x % 3 != b}
            require(len(missing) == 2, "huecos inferiores")
            for c in range(5):
                require(any(x % 5 != c for x in missing), "cobertura entera")
    require(F(1, 2)+F(1, 3)+F(1, 6) == 1, "reparto de un testigo")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="alterar el plan libre")
    parser.add_argument("--ampliado", action="store_true", help="recalcular también A de B-222")
    parser.add_argument("--compresion", action="store_true", help="añadir propuesta del revisor")
    args = parser.parse_args()
    if args.self_test:
        check_table(CASES[2], alter=True)
        raise SystemExit("ERROR de prueba negativa no detectada")
    six()
    short_rows()
    results = {case[0]: check_table(case) for case in CASES}
    check_b107()
    a, b = profiles()
    profile_bound(b, 365, 75000, F(".0035738426"), 32242)
    if args.ampliado:
        profile_bound(a, 430, 100000, F(".0372820244"), 80364)
    lower = margins(b)
    if args.compresion:
        compression(results, lower, b)
    print("CONTROL_OK B-224 lectura independiente")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, lzma.LZMAError) as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
