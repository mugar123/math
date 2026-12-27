"""Contrastes independientes de B-273 con enteros y fracciones."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
import sys


def require(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def prime(x):
    return x > 1 and all(x % d for d in range(2, isqrt(x)+1))


def corners():
    # k=2, tau=1/2, q=1 mod 6. Se recorren también S vacío y S completo.
    Q, h, k = 8192, 6, 30
    require(k*k <= Q and h*h <= Q, "pasos", h, k)
    radius = 0
    while (radius+1)**12 <= Q:
        radius += 1
    require(radius**12 <= Q < (radius+1)**12, "radio", radius)
    require(all(i*h+j*k for i, j in product(range(-radius, radius+1), repeat=2)
                if i or j), "pasos dependientes")
    counts = [0]*16
    for q in range(Q+(1-Q) % 6, 2*Q-h-k+1, 6):
        mask = sum(int(prime(q+t)) << i for i, t in enumerate((0, h, k, h+k)))
        counts[mask] += 1
    require(all(counts), "patrones de primos", counts)
    return sum(counts), min(counts), max(counts)


def sieve():
    # Se absorben x_0 e y_0 en j para recorrer todas las formas módulo p.
    # Cada máscara registra las formas NO anuladas entre las nueve de (14).
    checked = 0
    for p in (5, 7, 11):
        freq = [0]*512
        for j, a, b, c, d in product(range(p), repeat=5):
            mask = 0
            for i, x in enumerate((0, a, b)):
                for l, y in enumerate((0, c, d)):
                    if (1+6*(j+x+y)) % p:
                        mask |= 1 << (3*i+l)
            freq[mask] += 1
        # Transformación por superconjuntos, para probar todos los subconjuntos.
        for bit in range(9):
            for mask in range(512):
                if not (mask >> bit & 1):
                    freq[mask] += freq[mask | (1 << bit)]
        for mask, passed in enumerate(freq):
            m = mask.bit_count()
            beta = F(p**5-passed, p**5)
            upper = F(m, p)
            lower = upper - F(m*(m-1), 2*p*p)
            require(lower <= beta <= upper, "Bonferroni", p, mask, beta)
            if m <= 2:
                require(beta == lower, "ley de parejas", p, mask, beta)
            checked += 1
    return checked


def moments():
    # Valor numérico de las dos desigualdades de Cauchy, no solo las etiquetas.
    # J uniforme. Cada x_i, y_i tiene cuatro opciones. W=6, U=24/35.
    shifts = range(11, 28)
    values = range(1, 5)
    scale = 24
    f = {t: 35*int(prime(1+6*t)) for t in range(13, 36)}
    nu = {t: 35*int(gcd(1+6*t, 35) == 1) for t in f}
    require(all(f[t] <= nu[t] for t in f) and f != nu, "mayorante")
    # Probabilidades simultáneas de pasar la criba en la caja de enteros.
    freq = [0]*512
    for j in shifts:
        for x0, x1, x2 in product(values, repeat=3):
            col = [sum(int(bool(nu[j+x+y])) << (3*i)
                       for i, x in enumerate((x0, x1, x2))) for y in values]
            for a, b, c in product(col, repeat=3):
                freq[a+2*b+4*c] += 1
    moments_nu = [F(sum(c for r, c in enumerate(freq) if r & mask == mask),
                    sum(freq))*F(35, scale)**mask.bit_count()
                  for mask in range(512)]
    eps = max(abs(m-1) for m in moments_nu)
    special = (0, 2, 6, 8)
    steps = strict = 0
    for i, k, l in product((0, 1), repeat=3):
        # Exponentes en las esquinas 01,10,11. El factor centrado ocupa 00.
        res = a1 = a2 = first = second = 0
        for j, x1, y0, y1 in product(shifts, values, values, values):
            b1 = sum((nu[j+x+y0]-scale)*f[j+x+y1]**i for x in values)
            weight = f[j+x1+y0]**k * f[j+x1+y1]**l
            a1 += weight
            res += weight*b1
            first += nu[j+x1+y0]**k * nu[j+x1+y1]**l * b1*b1
        for j, x0, x1, x2, y1 in product(shifts, values, values, values, values):
            b2 = sum((nu[j+x0+y]-scale)*(nu[j+x2+y]-scale)*nu[j+x1+y]**k
                     for y in values)
            a2 += (f[j+x0+y1]*f[j+x2+y1])**i * nu[j+x1+y1]**l
            second += (nu[j+x0+y1]*nu[j+x2+y1])**i * nu[j+x1+y1]**l * b2*b2
        # En cada comparación se cancelan los denominadores comunes.
        require(res*res <= a1*first, "primer Cauchy", i, k, l)
        require(first*first <= a2*second, "segundo Cauchy", i, k, l)
        strict += int(res*res < a1*first) + int(first*first < a2*second)
        base = (2+128)*i + (8+32)*k + 16*l
        exact = F(second, sum(freq)*scale**(4+base.bit_count()))
        expand = 0
        for bits in product((0, 1), repeat=4):
            part = sum(1 << bit for bit, keep in zip(special, bits) if keep)
            expand += (-1)**sum(bits)*moments_nu[base+part]
        require(exact == expand and 0 <= exact <= 16*eps,
                "cancelación tras duplicar", exact, expand)
        steps += 1
    require(strict == 2*steps, "Cauchy sin diferencia")
    return steps, strict


def positive_projection():
    # Modelo ortogonal: z_0 recorre las cuatro raíces y z_i los signos.
    # Indicamos por t la parte real de z_0. Se conservan las dos frecuencias ±1.
    cases = 0
    for k in (2, 4, 6, 8):
        d = 1 << k
        root = isqrt(d)
        # R por recurrencia sobre los puntos. S por paridad de parejas de bits.
        keep = [w for w in range(d) if (w & (w >> 1)).bit_count() % 2 == 0]
        real = (1, 0, -1, 0)
        norm = norm_z = norm_cut = pair = dual = mass = 0
        for x in range(d):
            r = v = 1
            for i in range(k):
                z = -1 if (x >> i) & 1 else 1
                r, v = r+z*v, r-z*v
            require(r*r <= 2*d, "entrada", k, x)
            # P de la masa g en (z_0,z)=(1,1) por transformada de la masa.
            proj = sum((-1)**((w & x).bit_count()) for w in keep)
            # P de la entrada se contrasta con (20) por coeficientes reales.
            require(2*proj == r + d*(x == 0), "suma recortada", k, x)
            for t in real:
                z = t*root*(x == 0)
                g = 2*z*(z >= 1)
                # Re(f) e imagen por P multiplicadas por sqrt(2d).
                # Pg multiplicada por sqrt(d).
                norm += g*g
                norm_z += z*z
                norm_cut += z*z*(z >= 1)
                pair += g*t*proj
                dual += t*proj*t*r
                mass += abs(t*proj)
        require(norm == 4*d and norm_z == 2*d and norm_cut == d,
                "cuarta parte", k, norm, norm_z, norm_cut)
        require(dual == root*pair and pair > 0, "adjunto", k)
        # 1/(4 sqrt(2)) <= <g,Pf> <= E|Pg|, magnitudes al cuadrado.
        lower = F(pair**2, (4*d)**2*2*d)
        upper = F(mass**2, (4*d)**2*d)
        require(F(1, 32) <= lower <= upper, "proyección", k, lower, upper)
        cases += 4*d
    return cases, str(lower), str(upper)


def sliding_energy(sites, n, length, q):
    # Suma de las energías en a/q por ortogonalidad aditiva.
    # Devuelve numeradores sin dividir por el número de sitios ni por n o N².
    counts = [0]*q
    for x in sites:
        counts[x % q] += 1
    exact = q*sum(c*c for c in counts)-len(sites)**2
    # Por cada extremo derecho y, el intervalo [y-N+1,y].
    counts = [0]*q
    size = sliding = squares = 0
    for y in range(1, n+length):
        if y in sites:
            squares += 2*counts[y % q]+1
            counts[y % q] += 1
            size += 1
        x = y-length
        if x in sites:
            counts[x % q] -= 1
            squares -= 2*counts[x % q]+1
            size -= 1
        sliding += q*squares-size*size
    require(size == squares == 0, "borde derecho", q)
    require((n+length-1)*sliding >= length*length*exact, "Cauchy por tramos", q)
    return sliding


def two_orders(broken):
    # n=2^13, u=5/13, d=11/26, alpha=23/26 y h=1/100.
    n, N = 1 << 13, isqrt(1 << 23)
    primes = tuple(p for p in range(33, isqrt(1 << 11)+1) if prime(p))
    mass = sum(F(1, p) for p in primes)
    halves = []
    for bits in product((0, 1), repeat=len(primes)):
        a = tuple(p for p, bit in zip(primes, bits) if bit)
        if abs(sum(F(1, p) for p in a)-mass/2) <= F(1, 32):
            halves.append(a)
    require(len(halves) == 6 and all(halves), "mitades", halves)
    # g_p es la indicadora normalizada de los múltiplos de p en J.
    # Convolución entera con el núcleo N^2 K por adición desde cada punto.
    scores = []
    sizes = []
    for p in primes:
        sites = range(N+(-N) % p, n+2-N, p)
        sizes.append(len(sites))
        require(0 < 100*len(sites) <= n, "soporte", p)
        common = [0]*(n+1)
        columns = {q: [0]*(n+1) for q in primes}
        for y in sites:
            for j in range(1-N, N):
                common[y+j] += N-abs(j)
            for q in primes:
                for j in range(-((N-1)//q)*q, N, q):
                    columns[q][y+j] += q*(N-abs(j))
        for q in primes:
            pair = sum(columns[q][x]-common[x] for x in sites)
            require(pair == sliding_energy(sites, n, N, q), "energía móvil", p, q)
        row = []
        for a in halves:
            total = sum(abs(sum(columns[q][x] for q in a)-len(a)*common[x])
                        for x in range(1, n+1))
            row.append(F(total**2, n*len(sites)*N**4))
        scores.append(row)
    before = min(max(col) for col in zip(*scores))
    # Mutación: hacer depender la señal de una selección que debía ir al final.
    after = before if broken else max(min(row) for row in scores)
    require(after < F(29, 1000)**2 < F(4, 25)**2 < before,
            "orden de elección, cuadrados", after, before)
    return tuple(sizes), len(halves), str(before), str(after)


def border():
    # Autocorrelación en Z/n de un intervalo de M=N-1 sitios.
    # La suma de la transformada normalizada del triángulo es uno.
    cases = 0
    for n in range(32, 96):
        for N in range(2, n//2+1):
            m = N-1
            shape = [0]*n
            for x, y in product(range(m), repeat=2):
                shape[(x-y) % n] += 1
            require(shape[0] == m and sum(shape) == m*m, "modo cero", n, m)
            require(all(shape[j] == max(0, m-min(j, n-j)) for j in range(n)),
                    "triángulo cíclico", n, m)
            require(not any(shape[N:n+2-N]), "triángulo en J", n, m)
            cases += 1
    # El redondeo de N no recupera la igualdad delta=1-alpha.
    for exponent in range(1, 21):
        n = 1 << (10*exponent)
        m = (1 << (9*exponent))-1
        require(F(m, n-m) > F(1, 1 << exponent), "frontera", n)
    return cases


def windows():
    # Matriz mayorante de las colas de la DFT. Se redondea hacia arriba.
    primes = (5, 7, 11, 13)
    Q, radius, unit = max(primes)**2, 4, 1 << 29
    centers = [(a, p) for p in primes for a in range(1, p)]
    total = aligned = tails = 0
    for n in (3960, 4099):
        occupied = set()
        rows = [0]*n
        for a, p in centers:
            near = col = 0
            for j in range(n):
                t = abs(a*n-j*p)
                dist = min(t, n*p-t)
                total += 1
                aligned += (dist == 0)
                if 3*Q*dist <= n*p:
                    require(j not in occupied, "celdas solapadas", n, j)
                    occupied.add(j)
                    if dist > radius*p:
                        near += ((p*unit+2*dist-1)//(2*dist))**2
                        tails += 1
                else:
                    val = (p*unit+2*dist-1)//(2*dist)
                    col += val
                    rows[j] += val
            # 1/R para el cuadrado de la cola, más el redondeo al alza.
            require(F(near, unit**2) <= F(1, radius)+F(3*n, unit),
                    "cola en celda propia", n, a, p)
            require(col <= (2+n.bit_length())*unit+n,
                    "suma en columna", n, a, p)
        harmonic = sum(F(1, j) for j in range(1, len(centers)))
        require(F(max(rows)-len(centers), unit) <= F(Q, n)*(F(3, 2)+harmonic),
                "suma en fila lejana", n)
    require(min(aligned, tails) > 0, "test degenerado")
    return total, aligned, tails


def cyclic_blocks():
    # En (2^8, 2^(17/2)] se agrupan los primos en K grupos equilibrados.
    # La suma exacta en a/p se calcula por ortogonalidad aditiva.
    n = 1 << 21
    primes = [p for p in range(257, isqrt(1 << 17)+1) if prime(p)]
    mass = sum(F(1, p) for p in primes)
    energies = []
    tests = 0
    for k in (2, 3, 4, 5):
        sets = [[] for _ in range(k)]
        prefix = F(0)
        for p in primes:
            sets[int(k*prefix/mass)].append(p)
            prefix += F(1, p)
        for group in sets:
            s = sum(F(1, p) for p in group)
            require(group and abs(s-mass/k) <= F(1, min(primes)), "reparto", group)
        for start, stop in ((0, n), (n//7, 6*n//7), (0, 3*n//5), (n//4, n)):
            m = stop-start
            hits = {}
            active = dict.fromkeys(primes, 0)
            pairs = F(0)
            rounding = 0
            for i in range(k*k):
                a, b = max(start, i*n//(k*k)), min(stop, (i+1)*n//(k*k))
                if b <= a:
                    continue
                group = sets[i % k]
                for p in group:
                    active[p] += b-a
                    for x in range(a+1+(-a) % p, b+1, p):
                        hits[x] = hits.get(x, 0)+1
                pairs += sum(F(b-a, p*q) for p, q in product(group, repeat=2)
                             if p != q)
                rounding += len(group)*(len(group)-1)
            count = sum(hits.values())
            predicted = sum(F(active[p], p) for p in primes)
            require(abs(count-predicted) <= k*len(primes), "media", k, start)
            require(abs(sum(d*(d-1) for d in hits.values())-pairs) <= rounding,
                    "factorial", k, start)
            exact = 0
            ideal = diagonal = F(0)
            for p in primes:
                length = active[p]
                require(abs(length-F(m, k)) <= F(2*n, k*k)+2*k,
                        "bloques incompletos", k, p)
                # Masa antes de tirar las colas de la columna propia.
                norm = F((p-1)*length, p*p*count)
                require(norm >= F(1, p), "energía propia", k, p)
                ideal += norm
                diagonal += norm*F(length, m)
                rows = [0]*p
                for x, d in hits.items():
                    rows[x % p] += d
                exact += p*sum(v*v for v in rows)-count*count
            exact = F(exact, m*count)
            require(abs(exact-diagonal) < F(1, 100) and F(3, 4) < ideal < 1,
                    "centros exactos", k, start, exact, diagonal, ideal)
            if m == n:
                energies.append(exact)
            tests += 1
    require(all(x > y for x, y in zip(energies, energies[1:])),
            "separación de escalas", energies)
    return len(primes), tests, tuple(int(10000*e) for e in energies)


def three_periods():
    # Variante de A.5 con periodos n/4, n/8, n/16 y dos grupos por capa.
    # En la pieza i de las 32 iguales, la capa j activa el bit 2-j de i.
    n = 1 << 21
    primes = [p for p in range(257, isqrt(1 << 17)+1) if prime(p)]
    s = sum(F(1, p) for p in primes)
    labels = {}
    prefix = F(0)
    for p in primes:
        labels[p] = int(8*prefix/s)
        prefix += F(1, p)
    require(len(set(labels.values())) == 8, "etiquetas incompletas")
    bounds = []
    for layer, t in product(range(3), (2, 3, 4)):
        m = t*n//(1 << (layer+2))
        start = (n-m)//3
        active = dict.fromkeys(primes, 0)
        diagonal = own = pair = lower = F(0)
        count = 0
        for i in range(32):
            a, b = max(i*n//32, start), min((i+1)*n//32, start+m)
            if b <= a:
                continue
            weights = {}
            group = set()
            for p in primes:
                mask = [((labels[p] >> j) ^ (i >> (2-j))) & 1 == 0 for j in range(3)]
                weights[p] = sum(mask)
                if mask[layer]:
                    group.add(p)
                    active[p] += b-a
            first = sum(F(1, p) for p in group)
            all_layers = sum(F(w, p) for p, w in weights.items())
            diagonal += (b-a)*sum(F(weights[p]*(p-1), p*p) for p in group)
            own += (b-a)*sum(F(p-1, p*p) for p in group)
            hits = {}
            for p, w in weights.items():
                if w:
                    for x in range(a+1+(-a) % p, b+1, p):
                        d, e = hits.get(x, (0, 0))
                        hits[x] = d+w, e+(p in group)
            hist = {(0, 0): b-a-len(hits)}
            for key in hits.values():
                hist[key] = hist.get(key, 0)+1
            for (d, e), freq in hist.items():
                count += d*freq
                pair += (d-all_layers)*(e-first)*freq
                # Cota inferior de sqrt(d)*(e-first) según el signo.
                root = isqrt(d << 40)+int(e < first)
                lower += F(root, 1 << 20)*(e-first)*freq
        require(all(2*v == m for v in active.values()), "ocupación", layer, m)
        require(abs(pair-diagonal)*1000 < count and diagonal > own,
                "diagonal compartida", layer, m)
        require(lower > F(44, 100)*count, "correlación con la raíz", layer, m)
        bounds.append(int(10000*lower/count))
    return len(bounds), min(bounds), max(bounds)


def complete_grid():
    # Lectura exhaustiva de la malla del autor en (26). Por cada j y p
    # basta el entero más cercano a jp/n. El numerador cero queda fuera.
    n = 19231
    primes = tuple(p for p in range(17, 61) if prime(p))
    scale = 3*max(primes)**2
    table = {}
    restricted = {}
    for j in range(n):
        for p in primes:
            a = (2*j*p+n)//(2*n)
            if 0 < a < p and scale*abs(p*j-n*a) <= n*p:
                require(j not in table, "dos centros", j, p)
                table[j] = p
                if j in (n*a//p, n*a//p+1):
                    restricted[j] = p
    mass = sum(F(1, p) for p in primes)
    omitted = trials = found = limited = 0
    first = None
    for j in range(0, n, 3):
        trials += 1
        found += (j in table)
        limited += (j in restricted)
        for selection in (table, restricted):
            retained = []
            running = F(0)
            for p in primes:
                if p != selection.get(j):
                    retained.append(p)
                    running += F(1, p)
                    if 2*running >= mass:
                        break
            require(0 <= running-mass/2 <= F(1, min(primes)), "masa", j)
            if table.get(j) in retained:
                require(selection is restricted, "centro no retirado", j, retained)
                omitted += 1
                if first is None:
                    first = (j, table[j])
    require(limited < found and omitted > 0, "malla insuficiente")
    return len(table), len(restricted), trials, found, limited, omitted, first


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    order = two_orders(bool(sys.argv[1:]))
    print("CONTROL_OK orden", *order, "esquinas", *corners(),
          "criba", sieve(), "Cauchy", *moments(),
          "positivo", *positive_projection(), "borde", border(),
          "malla", *complete_grid(), "ventanas", *windows(),
          "bloques", *cyclic_blocks(), "periodos", *three_periods())


if __name__ == "__main__":
    main()
