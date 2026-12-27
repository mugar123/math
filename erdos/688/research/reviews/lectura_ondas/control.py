"""Contraste independiente de B-275. Enteros, raíces encerradas y fracciones."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, gcd, isqrt, prod
import sys


def require(ok, *detail):
    if not ok:
        print("VIOLATION:", *detail)
        raise SystemExit(10)


def boxes(L, k=2):
    # Coeficientes de x^(-k(L-1)) (1-x^L)^(2k) / (1-x)^(2k).
    rad = k*(L-1)
    kernel = {m-rad: sum((-1)**i * comb(2*k, i) * comb(m-L*i+2*k-1, 2*k-1)
                         for i in range(m//L+1)) for m in range(2*rad+1)}
    require(sum(kernel.values()) == L**(2*k) and min(kernel.values()) == 1,
            "potencia de cajas", L, k)
    return kernel


def spectral(p, q, row, col, times, kernel):
    # Reducir la suma de (7) en Z[X]/Phi_{pq} sin aproximar raíces.
    m = p*q
    z = row+p*((col-row)*pow(p, -1, q) % q)
    degree = (p-1)*(q-1)
    phi = [1, -1] + [0]*(degree-1)
    for step in (p, q):
        for j in range(step, degree+1):
            phi[j] += phi[j-step]
    require(phi[-1] == 1, "polinomio ciclotómico")
    nonzero = [(j, c) for j, c in enumerate(phi) if c]
    result = []
    for t in times:
        a = [0]*m
        for h in range(-(m//2), m//2+1):
            if h:
                for d, w in kernel.items():
                    a[(h*(t-z-d)) % m] += w
        for j in reversed(range(m-degree)):
            b = a[j+degree]
            for i, c in nonzero:
                a[j+i] -= b*c
        val = sum(w for d, w in kernel.items()
                  if (t-d) % p == row and (t-d) % q == col)
        require(not any(a[1:]) and a[0] == m*val-sum(kernel.values()),
                "serie de (7)", t, p, q)
        result.append(a[0])
    return result


def fourth(rows, a):
    # Se eliminan las raíces de los pesos. Cada ciclo tiene peso M^4/(pqrl).
    m = prod(rows)
    w = {p: m//p for p in rows}
    return sum(w[p]*w[r]*sum(w[q]*a[p, q]*a[r, q] for q in rows)**2
               for p in rows for r in rows)


def traces():
    rows = (5, 7, 11, 13)
    times = range(-11, 84)
    k = boxes(4, 3)
    written = {(p, q): spectral(p, q, 1, q//2, times, k)
               for p, q in permutations(rows, 2)}
    m = prod(rows)
    differs = 0
    for i, t in enumerate(times):
        a = {(p, q): written[p, q][i] if p != q else 0
             for p, q in product(rows, repeat=2)}
        # La matriz M*diag(1/p)*a es semejante a M*sum(K)*B.
        h = {(p, q): (m//p)*a[p, q] for p, q in a}
        sq = {(p, q): sum(h[p, r]*h[r, q] for r in rows) for p, q in h}
        raw = sum(sq[p, q]*sq[q, p] for p, q in sq)
        gram = fourth(rows, a)
        require(gram == fourth(rows, {(q, p): v for (p, q), v in a.items()}),
                "trazas de Gram", t)
        differs += raw != gram
    require(differs > 0, "la matriz rectangular requiere adjunto")
    return len(times)*len(written), differs


def sums():
    primes = (5, 7, 11, 13)
    small = (-3, -2, -1, 1, 2, 3)
    exact = 0
    for p, q, r, ell in permutations(primes):
        first = [F(i, p*q)+F(j, q*r) for i, j in product(small, repeat=2)]
        second = [F(i, r*ell)+F(j, ell*p) for i, j in product(small, repeat=2)]
        exact += sum(second.count(-x) for x in first)
    require(exact == 32, "resonancias en la caja original")
    # Progresión 11,17,23,29 con h=(1,1,1,-3).
    P, Q, R, S, n = 8, 16, 16, 16, 2**20
    harm = [F(0)]
    for j in range(1, 2049):
        harm.append(harm[-1]+F(1, j))
    tests = dropped = 0
    for h1, h2, h3, h4 in product(small, repeat=4):
        z, b = 29*h2+17*h3, 23*(29*h1+17*h4)
        scale = F(P*Q*R*S, n)
        val = sum(min(1, scale/abs(b+p*z))/F(p) if b+p*z else F(1, p)
                  for p in range(P+1, 2*P+1))
        rest = 2*scale*harm[P]/(P*abs(z))
        require(val <= F(1, P)+rest, "entero más próximo", b, z)
        if (h1, h2, h3, h4) == (1, 1, 1, -3):
            require(b+11*z == 0 and val > rest, "resonancia telescópica")
        dropped += val > rest
        tests += 1
    zero = levels = 0
    X = 6
    for Q, S in ((8, 24), (24, 8), (9, 17)):
        for i, j in product(range(-X, X+1), repeat=2):
            if not i*j:
                continue
            d = gcd(i, j)
            count = {}
            total = F(0)
            for q, ell in product(range(Q+1, 2*Q+1), range(S+1, 2*S+1)):
                z = i*ell+j*q
                if z:
                    count[z] = count.get(z, 0)+1
                    total += F(1, q*ell*abs(z))
                else:
                    zero += 1
            require(max(count.values()) <= 1+min(Q*d//abs(i), S*d//abs(j)),
                    "multiplicidad", i, j)
            require(total*max(S*abs(i), Q*abs(j)) <= 4*harm[2*X*(Q+S)//d],
                    "suma recíproca", Q, S, i, j)
            levels += len(count)
    ring = sum(F(4, max(i, j)) for i, j in product(range(1, X+1), repeat=2))
    require(ring == 8*X-4*harm[X] and zero, "coronas o ceros")
    return exact, tests, dropped, levels, zero


def borders(mutate):
    # El corte de la fila 11 pasa por un cruce de 3 y 5.
    rows = (3, 5, 7, 11)
    cuts = {3: 103, 5: 120, 7: 151, 11: 46}
    n, L = 181, 5
    k = boxes(L)
    u, m = sum(k.values()), prod(rows)
    w = {p: m//p for p in rows}
    s = sum(w.values())
    times = range(1-2*L, n+2*L+1)

    def coefs(t):
        c = {p: (1 if (t < cuts[p]) != (p == 7) else -1) if 1 <= t <= n else 0 for p in rows}
        avg = sum(w[p]*c[p] for p in rows)
        return {p: s*c[p]-avg for p in rows}

    c = {t: coefs(t) for t in range(1-4*L, n+4*L+1)}
    shifted = strict = mass = outer = 0
    for t in times:
        b = {p: int(min(abs(t-x) for x in (1, cuts[p], n)) <= 2*L+1) for p in rows}
        indirect = sum(w[p]*b[p] for p in rows)
        z = {(p, p): 0 for p in rows}
        require(sum(c[t][p]*w[p] for p in rows) == 0, "centrado", t)
        for p, q in permutations(rows, 2):
            hits = [(t-j, v) for j, v in k.items() if (t-j-1) % (p*q) == 0]
            cnt = sum(v for x, v in hits)
            val = sum(v*c[x][p]*c[x][q] for x, v in hits)
            frozen = cnt*c[t][p]*c[t][q]
            z[p, q] = p*q*cnt-u
            mass += val
            if t < 1 or t > n:
                outer += val
            local = 4*s*s*(b[p]+b[q])*cnt
            extra = 8*s*indirect*cnt
            strict += abs(val-frozen) > local
            shifted += int(abs(val-frozen) > 0)
            require(abs(val-frozen) <= local+(0 if mutate else extra),
                    "borde indirecto", t, p, q, abs(val-frozen), local)
        err = sum(w[p]*w[q]*z[p, q]*c[t][p]*c[t][q] for p, q in z)
        norm = sum(w[p]*c[t][p]**2 for p in rows)
        require(err**4 <= fourth(rows, z)*norm**4, "forma congelada", t)
    raw = sum(c[x][p]*c[x][q] for x in range(1, n+1)
              for p, q in permutations(rows, 2) if (x-1) % (p*q) == 0)
    require(mass == u*raw and strict and outer, "frontera con centrado")
    return shifted, strict, outer


def site_test():
    # Mínimo exacto del polinomio de la holgura en cada tramo de r.
    checked = 0
    for i, j in product(range(51), repeat=2):
        fee = i*int(j > 0)
        loss = max(i+j-1, 0)
        for lo, hi in ((0, 1), (1, 2), (2, None)):
            a = j*(j-1)+(2*fee-2*loss if lo == 0 else 0)
            b = -2*i*j+(0 if lo == 1 else 2*fee)
            c = i*(i-1)+(6 if lo == 1 else 2)*fee-(0 if lo == 0 else 2*loss)
            points = [F(lo)]
            if hi is not None:
                points.append(F(hi))
            else:
                require(a > 0 or a == 0 and b >= 0, "extremo infinito", i, j)
            if a > 0:
                vertex = F(-b, 2*a)
                if vertex > lo and (hi is None or vertex < hi):
                    points.append(vertex)
            require(min((a*r+b)*r+c for r in points) >= 0, "comparación", i, j, lo)
            checked += 1
    return checked


def crossing(L):
    n, rows = 75, (2, 3, 11, 13)
    # D_B=2 en 1,36,71. b=sqrt(2)/5. G=5 allí y cero en los demás sitios.
    deg = [int((x-1) % 5 == 0)+int((x-1) % 7 == 0) for x in range(n+1)]
    active = [x for x in range(1, n+1) if deg[x] == 2]
    require(active == [1, 36, 71] and 25*len(active) == n, "señal")
    times = range(1-2*L, n+2*L+1)
    w = boxes(L)
    u, ticks = sum(w.values()), len(times)
    gamma2 = {t: 25*sum(w.get(t-x, 0) for x in active) for t in times}
    outside = sum(gamma2[t] for t in times if not 1 <= t <= n)
    require(sum(gamma2.values()) == u*n and gamma2[0] and gamma2[n+1],
            "ambas colas de la convolución")
    # Medidas en unidades de 1/(n*D). Cada raíz tiene anchura <= 1/D.
    D = 2**40
    segments = [range(i, i+25) for i in (1, 26, 51)]
    gamma = [sum(isqrt(gamma2[t]*D*D//u) for t in seg) for seg in segments]
    positions = {}
    disjoint = norms = excess = left = right = pairs = 0
    for p in rows:
        scores, full, max_t = [], [], [0]*ticks
        for a in range(p):
            picked = [x for x in active if x % p == a]
            y = [5*p*sum(w.get(t-x, 0) for x in picked) for t in times]
            max_t = [max(h, v) for h, v in zip(max_t, y)]
            require(sum(y) == 5*p*len(picked)*u, "media móvil", p, a)
            # Diagonal y suma de sitios distintos, con pesos de cajas duplicadas.
            double = boxes(L, 4)
            diag = len(picked)*double[0]
            cross = sum(double.get(x-z, 0) for x, z in permutations(picked, 2))
            pairs += int(cross > 0)
            require(sum(v*v for v in y) == 25*p*p*(diag+cross), "autocorrelación")
            touched = [deg[x] for x in range(1, n+1) if x % p == a]
            fee, v, t = sum(j > 0 for j in touched), sum(touched), len(picked)
            require((2*v-fee)**2 >= 8*t*t and (v-fee)**2 <= 2*t*t,
                    "racionalización del coste", p, a)
            ah = sum(abs(u-x) for x in y)
            sq = sum((u-x)**2 for x in y)
            energy = sum(x*x for x in y)
            e1 = sum(max(0, x-u) for x in y)
            e2 = sum(max(0, x-u)**2 for x in y)
            require(ah == n*u-sum(y)+4*L*u+2*e1, "borde en (22)")
            require((ah-3*e1)*u-e2 <= ticks*u*u-energy <= 2*ah*u,
                    "coste de la segunda potencia")
            require(ah**2 <= ticks*sq and sq <= ah*u+e2, "comparación de normas")
            h = [5*p*sum(x in seg for x in picked)*D-g for seg, g in zip(segments, gamma)]
            scores.append(h)
            full.append((fee, ah, sq, -energy, -e2))
        best = [min(col) for col in zip(*full)]
        positions[p] = [{i for i, v in enumerate(col) if v == z}
                        for col, z in zip(zip(*full), best)]
        require(sum(x*x for x in max_t) > -best[3] and
                sum(max(0, x-u)**2 for x in max_t) >= -best[4],
                "máximo temporal", p)
        disjoint += int(not positions[p][0] & positions[p][3])
        norms += int(not positions[p][2] & positions[p][3])
        excess += sum(max(0, x-u)**2 for x in max_t) > -best[4]
        # Superior con una clase, inferior eligiendo por pieza. Diferencia certificada.
        fixed = max(sum(max(0, x) for x in a) for a in scores)
        moving = sum(max(0, max(col)-25) for col in zip(*scores))
        left += F(fixed, p)
        right += F(moving, p)
    require(disjoint and positions[2][0] == {0} and positions[2][3] == {1},
            "coste y energía usan tablas distintas")
    require((L == 5 and norms > 0 or L == 21 and pairs > 0) and left < right,
            "comparación de particiones", L)
    require(excess >= 2, "orden en la parte positiva de (17)")
    return outside, disjoint, norms, excess, pairs, int((right-left)*1000/(n*D))


def blocks():
    # Mismo ejemplo de (25) a escala de ensayo. Nada aquí usa (6) asintóticamente.
    n, L, D = 128, 6, 2**34
    rows, cols = (7, 11, 13, 17), (19, 23, 29, 31)
    pair = list(zip(rows, cols))
    def block(x):
        return (x-1)//32
    c2 = (1-sum(F(1, p) for p in rows))/sum(F(1, p) for p in cols)
    # 7*19 > n excluye términos cruzados en un bloque. g^2 es racional.
    support = {x: 1 if x % a == 0 else c2 if x % b == 0 else 0
               for x in range(1, n+1) for a, b in [pair[block(x)]]}
    total = sum(support.values())
    g = {x: isqrt(int(n*v*D**2/total)) for x, v in support.items() if v}
    require(sum(x*x for x in g.values()) <= n*D**2 <= sum((x+1)**2 for x in g.values()),
            "normalización por intervalos")
    w = boxes(L)
    u = sum(w.values())
    times = range(1-2*L, n+2*L+1)
    strict = 0
    for p in rows:
        profiles = []
        for a in range(p):
            y = [p*sum(v*w.get(t-x, 0) for x, v in g.items() if x % p == a)
                 for t in times]
            model = [2*u*D if a == 0 and block(t) == rows.index(p) else 0 for t in times]
            err = sum((r-m)**2 for r, m in zip(y, model))
            abs_sq = abs(sum(r*r-m*m for r, m in zip(y, model)))
            require(abs_sq**2 <= err*sum((r+m)**2 for r, m in zip(y, model)),
                    "paso a cuadrados", p, a)
            require(sum(y) == u*p*sum(v for x, v in g.items() if x % p == a),
                    "paso a primer momento", p, a)
            profiles.append((y, model))
        # Cada respuesta sobre g difiere de y/(uD) en a lo sumo p/D.
        errors = [[abs(r-m) for r, m in zip(y, model)] for y, model in profiles]
        fixed = max(sum((e+p*u)**2 for e in row) for row in errors)
        moving = sum(max(0, max(col)-p*u)**2 for col in zip(*errors))
        strict += moving > fixed
        # Parseval agregado en z, calculado también por pares de sitios.
        columns = [sum(v for x, v in g.items() if x % p == a) for a in range(p)]
        energy = p*sum(v*v for v in columns)-sum(columns)**2
        direct = sum(v*h*(p*int((x-y) % p == 0)-1)
                     for x, v in g.items() for y, h in g.items())
        require(energy == direct >= 0, "Parseval en los centros exactos", p)
    require(strict == len(rows), "orden de los máximos en (25)")
    return len(g), strict


def original():
    # Mínimos del ejemplo de autor con conjuntos representados por bits.
    def mask(p, a):
        return sum(1 << x for x in range(1, 289) if x % p == a)
    b, c, d = [mask(p, 0) for p in (7, 11, 13)]
    busy = b | c | d
    two = (b & c) | (b & d) | (c & d)
    require(not (b & c & d) and two.bit_count() == 8, "masas originales")
    options = [[mask(p, a) for a in range(p)] for p in (2, 5, 17, 19)]
    fees, losses = [], []
    for i, j, k, ell in product(*options):
        high = (i, j, k, ell)
        fees.append(sum((busy & h).bit_count() for h in high))
        losses.append(sum(h.bit_count() for h in high+(b, c, d)) -
                      (busy | i | j | k | ell).bit_count())
    w = boxes(8)
    local = [[30*sum(y for x, y in w.items()
                    if 1 <= t-x <= 288 and (1 << (t-x)) & h & two)
              for t in range(-15, 305)] for h in options[1]]
    fixed = max(sum(x*x for x in row) for row in local)
    moving = sum(max(col)**2 for col in zip(*local))
    result = len(fees), min(fees), min(losses), fixed, moving
    require(result == (3230, 62, 104, 2734192800, 7115278500), "caso de 288", result)
    return result


def mesh():
    # B-273 corregido. Todos los índices de la malla, sin escoger el más próximo.
    primes = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
    n = 19231
    scale = 3*59**2
    seen = {}
    for j in range(n):
        for p in primes:
            a, rem = divmod(j*p, n)
            if (a and scale*rem <= n*p) or (a+1 < p and scale*(n-rem) <= n*p):
                require(j not in seen, "arcos solapados", j)
                seen[j] = p
    values = len(seen), sum(j % 3 == 0 for j in seen), seen.get(1011)
    require(values == (1438, 479, 19), "radio completo", values)
    return values


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    edge = borders(bool(sys.argv[1:]))
    print("CONTROL_OK", "bordes", edge, "series", traces(), "sumas", sums(),
          "costes", crossing(5), crossing(21), "sitios", site_test(),
          "bloques", blocks(), "original", original(), "malla", mesh())


if __name__ == "__main__":
    main()
