"""Arbitraje de modos. Ejecutar python3 -B review/modes-check.py desde la raíz.

Sólo biblioteca estándar. Todos los ensayos usan enteros o fracciones exactas.
No se importa ningún programa de los autores.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, lcm, prod


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cut(a, n):
    """Norma de corte sin normalizar, optimizando la segunda lista de signos."""
    return max(sum(abs(dot(b, a[j::n])) for j in range(n))
               for b in product((-1, 1), repeat=n))


def rectangle(a, n, x, y, u, v):
    return a[n*x+y] * a[n*x+v] * a[n*u+y] * a[n*u+v]


def recurrence():
    n = 3
    r = range(n)
    v = range(n*n)
    # Inyecciones con gráficas repetidas en algunas celdas y marcas parciales.
    law = [(6, (0, 1, 2), (0, 1, 2)), (1, (0, 2, None), (0, 1)),
           (2, (1, None, 0), (0, 2)), (1, (2, 0, 1), (0, 2)),
           (1, (None, 1, 0), (1, 2))]
    mass = sum(w for w, _, _ in law)
    single = [Counter() for _ in v]
    double = [Counter() for _ in range(n**4)]
    marks = Counter()
    for w, p, d in law:
        turns = {}
        for x in d:
            marks[n*x+p[x]] += w
        for x, u in product(r, repeat=2):
            if None not in (p[x], p[u]):
                i, j = n*x+p[u], n*u+p[x]
                turns[i] = j
                if x in d and u in d:
                    single[i][j] += w
        for i, j in product(turns, repeat=2):
            double[n*n*i+j][n*n*turns[i]+turns[j]] += w

    def apply(t, f):
        return [sum(c*f[j] for j, c in row.items()) for row in t]

    for table in (single, double):
        assert all(table[j][i] == c and sum(row.values()) <= mass
                   for i, row in enumerate(table) for j, c in row.items())
    # Marginal de Psi para cada partición, antes de usar positividad.
    partitions = [(r,), *(([x], [u for u in r if u != x]) for x in r),
                  ([0], [1], [2])]
    delta = F(sum(marks.values()), mass*n)
    cap = F(n*max(marks.values()), mass)
    for parts in partitions:
        marg = Counter()
        for w, p, d in law:
            for part in parts:
                for x, u in product(set(part).intersection(d), repeat=2):
                    marg[n*x+p[u]] += F(w, mass*n*len(part))
        assert sum(marg.values()) >= delta**2
        assert max(marg.values()) * n**2 <= cap

    points = tuple(product(r, repeat=4))
    # Potencia cuarta completa para obtener los enlaces. Las pruebas sobre
    # funciones calculan las potencias pares vía normas de vectores.
    links = defaultdict(lambda: [0]*n**2)
    for end in range(n**4):
        col = [int(i == end) for i in range(n**4)]
        for _ in range(4):
            col = apply(double, col)
        for (x, y, u, z), c in zip(points, col, strict=True):
            links[u, z, end][n*x+y] = c*n**4
    cap0 = 4
    d = cap0*mass**4
    loss = F(sum(max(t-d, 0) for row in links.values() for t in row),
             n**8*mass**4)
    freq = Counter(tuple(min(d, t) for t in row) for row in links.values())
    assert sum(freq.values()) == n**6 and 0 < loss < 1

    def filtered(k):
        # U_2/C0, con denominador común d*(n*d)^4.
        a = k
        for _ in range(2):
            aux = [dot(a[i*n:(i+1)*n], k[j*n:(j+1)*n])
                   for i, j in product(r, repeat=2)]
            a = [(n*d)**2*a[i*n+j] - dot(aux[n*i:n*(i+1)], k[j::n])
                 for i, j in product(r, repeat=2)]
        return tuple(a)

    fam = [(filtered(k), count) for k, count in freq.items() if any(k)]
    den = d*(n*d)**4
    schatten = avg = 0
    for (a, c), (b, h) in product(fam, repeat=2):
        t = [x*y for x, y in zip(a, b, strict=True)]
        avg += c*h*cut(t, n)
        schatten += c*h*sum(dot(t[i*n:i*n+n], t[j*n:j*n+n])**2
                            for i, j in product(r, repeat=2))
    box = sum(sum(c*rectangle(a, n, *p) for a, c in fam)**2 for p in points)
    assert schatten == box > 0
    avg = F(avg*cap0**2, den**2*n**14)
    # Matriz filtrada completa, con sus signos y multiplicadores exactos.
    rows = {k: filtered(k) for k in freq}
    filt = [[] for _ in points]
    for (u, z, end), row in links.items():
        tab = rows[tuple(min(d, t) for t in row)]
        for idx, t in enumerate(tab):
            if t:
                filt[n*n*idx+n*u+z].append((end, t))
    neg = 0
    lo = 1
    for b in product((-1, 1), repeat=n*n):
        a = [rectangle(b, n, *p) for p in points]
        first = apply(single, b)
        step = apply(double, a)
        lam = F(dot(b, first), mass*n*n)
        assert lam**4 <= F(dot(a, step), mass*n**4)
        neg += lam < 0
        lo = min(lo, lam)
        for j in range(1, 4):
            assert lam**(2*j) <= F(dot(first, first), mass**(2*j)*n*n)
            corr = F(dot(step, step), mass**(2*j)*n**4)
            assert lam**(8*j) <= corr
            if j == 2:
                value = F(cap0*sum(a[i]*sum(t*a[e] for e, t in row)
                                   for i, row in enumerate(filt)), den*n**8)
                assert abs(corr-value) <= loss + cap0*3*F(cut(b, n), n*n)
                assert value**2 <= avg
            first, step = apply(single, first), apply(double, step)
    assert neg
    print("Intercambios. Particiones", len(partitions), "máscaras", 2**(n*n),
          "negativas", neg, "mínimo", lo)
    print("Longitud 4, filtro m=2. Enlaces distintos truncados", len(freq),
          "pérdida", loss, "Schatten y caja coinciden. Corte medio", avg)


def alternation():
    q, s = 7, 3
    target = {0, 1, 3}
    assert all((t+d) % q not in target or (t-d) % q not in target
               for t in target for d in range(1, q))

    def survive(x, y, d, n):
        """Media en i de (x/d)^(i-1) (y/d)^(n-i)."""
        if x == y:
            return F(x, d)**(n-1)
        return F(x**n - y**n, n*(x-y)*d**(n-1))

    def exact(n):
        d = s*n*(n-q)
        # r cruces permitidos que además quedan vacíos. Diagonales distintas.
        def keep(r):
            x = d-(2+r)*(n-q)+q*(1+(r == 2))
            y = d-r*(n-q)+q*(r == 2)
            return survive(x, y, d, n)
        k0, k1, k2 = map(keep, range(3))
        alpha = 1-F(s*n-1, s*n)**n
        z = F(n//q**2-1, n//q-1)
        w = F(n//q**2, n//q-1)
        t0 = t1 = t2 = F(n+(n-1)*s*n//q, n**3)*alpha
        for weight, one, two in ((F((n-1)*(n-q), q**2*n**2), z+(s-1)*w, z),
                                 (F(q*(n-1), q*s*n**2), 1, 1)):
            t0 += weight*k0
            t1 += weight*one*(k0-k1)
            t2 += weight*two*(k0-2*k1+k2)
        return t0, t1, t2

    # Segundo cálculo por enumeración de TODA la ley de una solicitud de orden 49.
    # Cada entero no negativo representa un conjunto de índices por sus bits.
    n = q*q
    vec = list(product(range(q), repeat=2))
    hits = defaultdict(int)
    maps = []
    for a, (c, e), t in product(range(1, q), vec, sorted(target)):
        p = {}
        for x, (i, j) in enumerate(vec):
            if (i*c+j*e) % q == t:
                y = q*((a*j+c) % q) + ((e-a*i) % q)
                p[x] = y
                hits[x, y] |= 1 << len(maps)
        assert len(set(p.values())) == len(p)
        maps.append(p)
    total = len(maps)
    for x, y in product(range(n), repeat=2):
        ok = dot(vec[x], vec[y]) % q in target
        assert hits[x, y].bit_count()*s*n == int(ok)*total
    stats = Counter()
    for p in maps:
        for x, u in product(p, repeat=2):
            diag = hits[x, p[x]] | hits[u, p[u]]
            a, b = hits[x, p[u]], hits[u, p[x]]
            stats[diag.bit_count(), a.bit_count(), b.bit_count(),
                  (a | b).bit_count(), x == u] += 1
            if x != u:
                assert diag & (a | b) == 0
    z0 = z1 = z2 = 0
    for (count, a, b, union, same), mult in stats.items():
        def avoid(extra):
            return mult*survive(total-count-extra, total-extra, total, n)
        z0 += avoid(0)
        z1 += avoid(0) if same else avoid(0)-avoid(a)
        z2 += avoid(0) if same else avoid(0)-avoid(a)-avoid(b)+avoid(union)
    assert tuple(z/(total*n*n) for z in (z0, z1, z2)) == exact(n)
    print("Alternancia. Ley de orden 49", total, "mapas con umbral,",
          sum(stats.values()), "pares. Fórmula y enumeración coinciden.")
    # El centrado usa p, independiente de n. La serie alternada acota e^(-1/s).
    def prob(m):
        return F(s, q)*(1-sum(F(-1, s)**j/factorial(j) for j in range(m+1)))
    pl, ph = prob(14), prob(15)
    for n in (q**2, q**4):
        t0, t1, t2 = exact(n)
        low = t2 - 2*ph*t1 + pl**2*t0
        high = t2 - 2*pl*t1 + ph**2*t0
        assert (n == 49 and 0 < low < high) or (n == 2401 and low < high < 0)
        scale = 10**12
        assert low*scale//1 == high*scale//1
        print("n", n, "suelos de 10^12 E[Lambda] sin centrar y centrada",
              t2*scale//1, low*scale//1)


def moment():
    # Promedio empírico de tres dobles intercambios en orden tres. Se calcula
    # E tr(Delta^10) de dos formas, sin formar Delta como matriz densa.
    n = 3
    r = range(n)
    v = range(n*n)
    perms = ((0, 1, 2), (1, 0, 2), (0, 2, 1))
    steps = [tuple(n*p.index(y)+p[x] for x, y in product(r, repeat=2))
             for p in perms]
    hist = Counter()
    for word in product(r, repeat=10):
        end = tuple(v)
        for i in word:
            end = tuple(steps[i][x] for x in end)
        fixed = sum(y == x for x, y in enumerate(end))
        hist[tuple(word.count(i) for i in r)] += fixed**2
    trace = 0
    for sample in product(r, repeat=n):
        coeff = [sample.count(i)-1 for i in r]  # 3 Delta
        left = sum(tr*prod(coeff[i]**powers[i] for i in r)
                   for powers, tr in hist.items())
        right = 0
        for source in product(v, repeat=2):
            col = {source: 1}
            for _ in range(5):
                nxt = Counter()
                for (a, b), w in col.items():
                    for i, t in enumerate(steps):
                        nxt[t[a], t[b]] += w*coeff[i]
                col = nxt
            right += sum(w*w for w in col.values())
        assert left == right
        trace += left
    print("Momento 10. Traza y Hilbert-Schmidt coinciden, esperanza",
          F(trace, n**(10+n)))


def rank_check():
    # Matrices reales 2 por 2. Representar F(Z) por numeradores y denominador.
    matrices = tuple(product(range(-2, 3), repeat=4))

    def transform(z):
        a, b, c, d = z
        p, q, r = 2+a*a+c*c, a*b+c*d, 2+b*b+d*d
        return (2*(a*r-b*q), 2*(b*p-a*q), 2*(c*r-d*q), 2*(d*p-c*q)), p*r-q*q

    images = [transform(z) for z in matrices]
    mixed = pairs = 0
    for i, (z, (x, dx)) in enumerate(zip(matrices, images, strict=True)):
        for j in range(i+1):
            y, dy = images[j]
            num = sum((a*dy-b*dx)**2 for a, b in zip(x, y, strict=True))
            den = (dx*dy)**2
            a, b, c, d = (u-v for u, v in zip(z, matrices[j], strict=True))
            tr = a*a+b*b+c*c+d*d
            disc = tr**2-4*(a*d-b*c)**2
            # K = min(tr, 4, 2+(tr-sqrt(disc))/2).
            assert num <= min(tr, 4)*den
            rem = (4+tr)*den - 2*num
            assert rem >= 0 and rem**2 >= den**2*disc
            pairs += 1
            mixed += disc > (tr-4)**2
    print("Rango. Pares no ordenados con repetición", pairs,
          "con valores cuadrados a ambos lados de 2", mixed)


def entropy_ratio(histo):
    # exp(N H) para una ley de frecuencias enteras de suma N.
    n = sum(histo.values())
    return F(n**n, prod(x**x for x in histo.values()))


def hidden_index():
    # Palabras no conmutativas, ley uniforme. Probar el cambio de variable V
    # y el coste exacto de información de revelar una fila y una columna.
    n = 3
    r = range(n)
    perms = ((0, 1, 2), (1, 0, 2), (0, 2, 1))
    steps = tuple(tuple(n*p.index(y)+p[x] for x, y in product(r, repeat=2))
                  for p in perms)
    dim = n*n
    length = 4
    words = tuple(product(r, repeat=length))
    seed = tuple(range(dim))

    def act(word):
        u = seed
        for i in word:
            u = tuple(steps[i][v] for v in u)
        return u

    # Valores de f en unidades de 1/2. En la desigualdad cuadrática
    # se cancelan los factores de escala.
    f = (1, -2, 0, 1, 2, -2, 0, -1, 1)
    s2 = F(sum((f[z]+f[m[z]])**2 for m in steps for z in seed), n*dim)
    exposure = 0
    for t in range(length+1):
        err = sum(sum((f[q]-(-1)**t*f[z])**2 for z, q in enumerate(act(word)))
                  for word in product(r, repeat=t))
        assert F(err, n**t*dim) <= t*s2
    for a, b in product(r, repeat=2):
        sample = n*a+b
        hist = [defaultdict(Counter) for _ in range(length+1)]
        for word in words:
            u = act(word)
            for x, y in product(r, repeat=2):
                assert u[n*x+y] == n*(u[n*x]//n)+u[y] % n
            for j in range(length+1):
                hist[j][word[:j]][u[sample]] += 1
                if j == length:
                    continue
                q = act(word[:j])
                suffix = act(word[j+1:])
                marked = [n*x+perms[word[j]][x] for x in r]
                inv = [q.index(e) for e in marked]
                assert len({i//n for i in inv}) == len({i % n for i in inv}) == n
                assert [u[i] for i in inv] == [suffix[i] for i in marked]
                exposure += 1
        hh = [prod(entropy_ratio(sub) for sub in h.values()) for h in hist]
        increments = [hh[j]/hh[j+1] for j in range(length)]
        assert all(x >= 1 for x in increments)
        assert hh[-1] == 1 and prod(increments) == hh[0]
        assert hh[0] <= (n*n)**len(words)
    print("Índice oculto. Pruebas sobre prefijos, palabras y muestras", exposure)


def entropy():
    # Una clase con una ley no uniforme sobre subconjuntos de tamaño s.
    # Las frecuencias de conjuntos de prefijos se transforman en las de
    # prefijos ordenados usando el factor j!
    n = 3
    cases = marginals = colors = 0
    for code in range(1, 1 << (n*n)):
        a = [x for x in range(n*n) if code >> x & 1]
        crosses = {(x, y) for x, y in product(a, repeat=2)
                   if x//n*n+y % n in a and y//n*n+x % n in a}
        for s in range(1, min(3, len(a))+1):
            law = {p: 1+sum(p) % 2 for p in combinations(a, s)}
            total = sum(law.values())
            b = F(sum(w*sum(pair in crosses for pair in combinations(p, 2))
                      for p, w in law.items()), total)
            lam = b/comb(s, 2) if s > 1 else F()
            hist = [Counter() for _ in range(s+1)]
            for p, count in law.items():
                for j in range(s+1):
                    for small in combinations(p, j):
                        hist[j][small] += count
            h = []
            for j, counts in enumerate(hist):
                size = sum(counts.values())
                h.append((size, entropy_ratio(counts)*factorial(j)**size))
            for j in range(s):
                m, z = h[j]
                u, y = h[j+1]
                mult = lcm(m, u)
                exp2h = y**(2*mult//u) / z**(2*mult//m)
                assert exp2h <= (n**4*(1+2*lam*(j+1))/(j+1))**mult
                for small in hist[j]:
                    q = {x: hist[j+1][tuple(sorted(small+(x,)))]
                         for x in a if x not in small}
                    c = Counter()
                    for x, w in q.items():
                        c[x % n] += w
                    v = sum(q.values())
                    prob = F(sum(q[x]*q[y] for x, y in product(q, repeat=2)
                                 if (x, y) in crosses), v*v)
                    bound = (entropy_ratio(q)/entropy_ratio(c))**2
                    assert (prob*n*n)**v >= bound
                    assert n**(2*v)*bound >= entropy_ratio(q)**2
                    marginals += 1
            # Versión factorial, previa a Stirling, de la cota de H(P).
            assert entropy_ratio(law)**2 * factorial(s)**(3*total) <= (
                n**4*(1+2*s*lam))**(s*total)
            cases += 1
        # Dos colores con ley uniforme condicionada a como máximo dos conflictos.
        distribution = Counter()
        for bits in range(1 << len(a)):
            num = sum((x, y) in crosses and ((bits >> i) ^ (bits >> j)) & 1 == 0
                      for (i, x), (j, y) in combinations(enumerate(a), 2))
            if num <= 2:
                distribution[num] += 1
        num = sum(distribution.values())
        if num:
            v = F(sum(w*t for t, w in distribution.items()), num)
            m = len(a)
            # Tomamos la exponencial del doble de ambos miembros de (1).
            # Para una comprobación racional inferior usamos e>8/3.
            base = n**4 * F(8, 3)**3 * F(2, m)**3 * (1+8*v/m)
            assert num**2 <= (m+1)**2 * base**m
            colors += 1
    # En el tablero completo de lado 5, lambda=1 y W1=(25/24)^2.
    # Usar e<3 para refutar W1 >= 1+e^(-2).
    assert F(25, 24)**2 < 1+F(1, 9)
    print("Entropía. Leyes de una clase", cases, "marginales", marginals,
          "leyes bicolores", colors)
    print("Contraejemplo de orden 5. W1=625/576 < 10/9 < 1+exp(-2)")


def tiles():
    # 12P y una malla unisolvente para polinomios de grado <=2 en cada variable.
    def p(x, y, z):
        return (2*z-x-y)**2 - 3*(x-y)**2

    values = (-1, 0, 1)
    for a, b, c, d in product(values, repeat=4):
        assert p(a, b, c-d)+p(a, c, b-d)+p(b, c, a-d) == 12*d*d
        assert p(a, b, c) >= -12

    t = {(0, 1): 2, (0, 2): 1, (1, 0): 2, (1, 3): 0,
         (2, 0): 1, (2, 2): 2, (3, 1): 0, (3, 3): 2}
    assert all(len({(e[k], i) for e, i in t.items()}) == len(t) for k in (0, 1))
    assert not any((x, y) in t and (u, v) in t
                   for (x, v), (u, y) in permutations(t, 2) if x != u and y != v)
    turns = [(e, f, (e[0], f[1]), (f[0], e[1])) for e, f in permutations(t, 2)
             if t[e] == t[f] and (e[0], f[1]) in t]
    assert len(turns) == 6 and all(o[3] not in t for o in turns)
    assert all(len(set(role)) == len(turns) for role in zip(*turns))
    for k in range(4):
        assert len({(o[k], t[o[2 if k < 2 else 0]]) for o in turns}) == len(turns)
    sharp = []
    for z in product(values, repeat=11):
        sums = {e: z[e[0]]+z[4+e[1]]+z[8+i] for e, i in t.items()}
        costs = [(z[8+t[e]]-z[8+t[h]])**2 for e, f, h, hole in turns
                 if sums[e] == sums[f] == sums[h]]
        bound = 3*(len(t)-len(costs))
        assert sum(costs) <= bound
        if sum(costs) == bound > 0:
            sharp.append(z)
    chosen = (1, -1, 0, 0, 1, -1, 0, 0, 1, -1, 0)
    assert sharp == [tuple(-x for x in chosen), chosen]
    assert all(chosen[x]+chosen[y+4]+chosen[i+8] == 0 for (x, y), i in t.items())
    print("Giros. Identidad de grado 2 verificada, giros", len(turns),
          "etiquetados", 3**11, "igualdades positivas", len(sharp))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Se requieren las aserciones de Python.")
    recurrence()
    alternation()
    moment()
    rank_check()
    hidden_index()
    entropy()
    tiles()
