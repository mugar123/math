"""Controles independientes de los criterios de retorno. Python 3.12, sin paquetes.

Desde la raíz del proyecto:
    python3 -B review/returns-check.py

Las cuentas son de enteros y fracciones. Los residuos de corte que no son
pequeños en estos órdenes se conservan explícitamente. Ninguna prueba de
convergencia se sustituye por extrapolación.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil, lcm


def mean(vals):
    vals = list(vals)
    return sum(vals, Q()) / len(vals)


def classes(objects, value):
    result = defaultdict(list)
    for obj in objects:
        result[value(obj)].append(obj)
    return dict(result)


def cut(rows, col_mass, entry):
    """Norma de corte real por todos los signos de fila salvo el signo global."""
    data = [[entry(u, v)*col_mass[v] for u in rows] for v in col_mass]
    denominator = lcm(*(x.denominator for col in data for x in col))
    data = [[int(x*denominator) for x in col] for col in data]
    optimum = max(sum(abs(col[0]+sum(a*b for a, b in zip(sign, col[1:])))
                      for col in data)
                  for sign in product((-1, 1), repeat=len(rows)-1))
    return Q(optimum, denominator*len(rows))


def projection_tests():
    """Primera variable con pesos 1, 2, 4. La segunda es uniforme."""
    w = (1, 2, 4)
    parts = ("000", "001", "010", "011", "012")
    nested = [(p, s, t) for p, s, t in product(parts, repeat=3) if all(
        p[i] == p[j] or (s[i] != s[j] and t[i] != t[j])
        for i, j in product(range(3), repeat=2))]
    signs = [(1, *v) for v in product((-1, 1), repeat=2)]
    # 420 es divisible por todos los pesos totales posibles de una clase.
    scale = 420
    mass = 3 * sum(w)
    transfers = gains = nested_tests = 0
    worst = Q()

    def project(f, part):
        ans = [0] * 9
        for block in classes(range(3), part.__getitem__).values():
            den = sum(w[i] for i in block)
            for j in range(3):
                val = sum(w[i] * f[3*i+j] for i in block)
                assert val % den == 0
                for i in block:
                    ans[3*i+j] = val // den
        return ans

    def l1(f):
        return sum(w[i//3] * abs(v) for i, v in enumerate(f))

    def sub(f, g):
        return [v-u for v, u in zip(f, g)]

    def energy(f):
        return sum(w[i//3] * v*v for i, v in enumerate(f))

    for f in product((0, scale), repeat=9):
        proj = {p: project(f, p) for p in parts}
        cuts = {}
        for p in parts:
            res = sub(f, proj[p])
            cut, witness = max((sum(abs(sum(w[i] * sign[i] * res[3*i+j]
                for i in range(3))) for j in range(3)), sign) for sign in signs)
            cuts[p] = cut
            gain = energy(project(f, list(zip(p, witness)))) - energy(proj[p])
            assert gain * mass >= cut**2
            gains += bool(cut)
            for q in parts:
                # Aplicar la proyección a la diferencia antes de dividir.
                # Los nuevos denominadores no tienen por qué dividir a 420.
                norm = sum(abs(sum(w[i] * res[3*i+j] for i in group))
                           for group in classes(range(3), q.__getitem__).values()
                           for j in range(3))
                assert norm <= len(set(q)) * cut
                if cut:
                    worst = max(worst, Q(norm, cut))
                transfers += 1
        for p, s, t in nested:
            assert (l1(sub(proj[t], proj[p]))
                    <= l1(sub(proj[s], proj[p])) + len(set(t)) * cuts[s])
            nested_tests += 1
    assert worst > 1
    print("Corte 3x3: máscaras=512, incrementos no triviales=%d, "
          "transferencias=%d, comparaciones anidadas=%d, máximo L1/corte=%s"
          % (gains, transfers, nested_tests, worst))


def histogram_tests():
    """Control de (3) y (4) en cuatro puntos, con todos los subconjuntos."""
    indices = range(4)
    metrics = (
        lambda i, j: abs(i-j),
        lambda i, j: 0 if i == j else 1 + (i != 0 and j != 0),
    )
    histograms = [h for h in product(range(11), repeat=4) if sum(h) == 10]
    tests = 0
    largest = Q()
    for k in (1, 2, 4, 8, 16):
        max_tv = max_tail = Q()
        for d in metrics:
            for h in histograms:
                q = [Q(count, 10) for count in h]
                kernel = [[Q(1, 2**(k*d(i, j))) for j in indices] for i in indices]
                p = [sum(q[i]*kernel[i][j] for i in indices) for j in indices]
                # Cada columna reparte exactamente su masa.
                transported = [[q[i]*q[j]*kernel[i][j]/p[j] for j in indices]
                               for i in indices]
                assert all(sum(transported[i][j] for i in indices) == q[j]
                           for j in indices)
                out = [sum(row) for row in transported]
                deficit = [out[i]-q[i] for i in indices]
                tv = max(sum(b*x for b, x in zip(bits, deficit))
                         for bits in product(range(2), repeat=4))
                assert tv == sum(abs(t) for t in deficit)/2
                movement = sum(transported[i][j] for i in indices
                               for j in indices if i != j)
                assert tv <= movement <= Q(3, 2**k)
                max_tv = max(max_tv, tv)
                for i in indices:
                    f = sum(q[j]*kernel[i][j]/p[j] for j in indices)
                    tail = sum(q[j]*kernel[i][j]*min(1, Q(d(i, j), 2))/p[j]
                               for j in indices)
                    assert f <= 1 + Q(3, 2**k) and tail <= Q(3, 2**k)
                    largest = max(largest, f)
                    max_tail = max(max_tail, tail)
                tests += 16
        print("Histogramas, k=%d: máximo TV=%s, máximo J (radio 2)=%s"
              % (k, max_tv, max_tail))
    assert largest > 1
    print("Pruebas de subconjuntos=%d, máximo F=%s" % (tests, largest))

    # En [0,1] distancias 1/n, t=1/(k log 2), n divisor de k.
    # Si k=n, las masas marginales convergen pero t no está fijo.
    def bias(n, k):
        assert k % n == 0
        cross = Q(1, 2**(k//n))
        p0, p1 = (2+cross)/3, (1+2*cross)/3
        f0 = Q(2, 3)/p0 + Q(1, 3)*cross/p1
        return Q(2, 3)*(f0-1)

    assert all(bias(n, n) == Q(1, 30) for n in range(1, 257))
    print("Escala móvil: sesgo para k=n en 256 medidas = 1/30")


def cyclic_tests():
    """Comprueba la renominación y contrasta bloques propios con la fila entera."""
    triples = cells = over = 0
    largest = Q()
    for n in range(2, 14):
        X = range(n)
        g = [[(x*y+y*y+1) % n for y in X] for x in X]
        for z, x, u in product(X, repeat=3):
            y = (u+z) % n
            j = (g[x][y] - y*y - 1 + z*u) % n
            assert j == (x*u + z*(x+u)) % n
            triples += 1
        for block in (X, range(1, n), range(0, n, 2)):
            for y in X:
                for metric in (False, True):
                    def kernel(x, u):
                        d = abs(g[x][y]-g[u][y])
                        return Q(1, 2**min(d, n-d)) if metric else Q(d == 0)

                    p = {x: mean(kernel(x, v) for v in block) for x in block}
                    incoming = [mean(kernel((y-z) % n, u)/p[(y-z) % n] for z in X
                                     if (y-z) % n in block) for u in block]
                    assert mean(incoming) == 1
                    if not metric or len(block) == n:
                        assert set(incoming) == {1}
                    largest = max(largest, max(incoming))
                    over += sum(t > 1 for t in incoming)
                    cells += len(block)
    assert over
    print("Traslaciones: ternas=%d, entradas=%d, valores > 1=%d, máximo=%s"
          % (triples, cells, over, largest))


def cube_tests(mode):
    """Cubo de tres bits, dos clases de filas y tres niveles de colores.

    Cada mapa extiende un emparejamiento parcial a una isometría involutiva.
    Los colores pueden coincidir en una misma casilla. Las masas se codifican
    con enteros para que una de las subclases tenga peso muy pequeño.
    """
    n = 8
    X = range(n)
    I = {x: x >> 2 for x in X}
    blocks = classes(X, I.get)
    fine = classes(X, lambda x: (I[x], x & 1))
    metric = mode != "igualdad"
    binary = mode == "binario"
    g = {(x, y): (int((x^y).bit_count() == 1) if binary else (x^y).bit_count())
         for x, y in product(X, repeat=2)}
    alphabet = sorted(set(g.values()))

    def kernel(v, w):
        return Q(1, 2**abs(v-w)) if metric else Q(v == w)

    def apply_swap(flip, x):
        return ((x & 4) + 2*(x & 1) + ((x >> 1) & 1)) if flip else x

    # Las dos capas pesadas tienen parámetros casi iguales. En la tercera
    # sólo aparecen traslaciones con bit alto 0, lo que fuerza el descarte.
    weights = {}
    p = {}
    marks = {}
    for swap, m, layer in product(range(2), X, range(3)):
        if apply_swap(swap, m) != m or (layer == 2 and m >= 4):
            continue
        z = (swap, m, layer)
        weights[z] = (1 if layer == 2 else
                      10**12*(1+swap)*(1+(m >> 2)) + (1+layer)*(m >> 2))
        p[z] = {x: apply_swap(swap, x)^m for x in X}
        assert all(p[z][p[z][x]] == x for x in X)
        marks[z] = {x: y for x, y in p[z].items()
                    if (x + 3*y + 2*layer + swap) % 7}
    prob = {z: Q(w, sum(weights.values())) for z, w in weights.items()}
    incidence = Counter()
    for z, domain in marks.items():
        for x, y in domain.items():
            incidence[x, y] += prob[z]
    c = max(1, n*max(incidence.values()))
    assert 1 < c < 4 and len(incidence) < sum(map(len, marks.values()))
    delta = Q(1, 2)
    assert sum(incidence.values()) >= n*delta
    # Tabular p_I, p_* y la ley de los tipos en todos los pares (x,z).
    av = {}
    star = {}
    for u, y, v in product(X, X, alphabet):
        av[u, y, v] = mean(kernel(g[x, y], v) for x in blocks[I[u]])
        star[u, y, v] = mean(kernel(g[x, y], v) for x in fine[I[u], u & 1])
    hist = {(x, y): av[x, y, g[x, y]] for x, y in product(X, repeat=2)}
    a = (Q(1, 2**max(alphabet)) if metric else delta/(256*c*len(alphabet)))
    types = {}
    for z, x in product(weights, X):
        y = p[z][x]
        types[x, z] = (z[1] >> 2, 0 if binary else g[x, y], hist[x, y] // a)
    S = sorted(set(types.values()))
    r_bound = (2 if binary else 2*len(alphabet)) * (1+ceil(1/a))
    b = delta/(128*r_bound)
    assert len(S) <= r_bound

    def conditional(key):
        q = {}
        for group in classes(weights, key).values():
            total = sum(weights[z] for z in group)
            for x in X:
                cnt = Counter()
                for z in group:
                    cnt[types[x, z]] += weights[z]
                for z, s in product(group, S):
                    q[x, z, s] = Q(cnt[s], total)
        return q

    coarse = conditional(lambda z: z[0])
    prime = conditional(lambda z: (z[0], z[2]))
    limit = conditional(lambda z: (z[0], z[2], z[1] & 1))
    retained = {}
    r = {}
    close = {}
    for z in weights:
        retained[z] = set()
        for i, s in product(blocks, S):
            r[z, i, s] = mean(coarse[u, z, s] for u in blocks[i])
            for u in blocks[i]:
                assert abs(coarse[u, z, s] - r[z, i, s]) <= b/2
                close[u, z, s] = abs(prime[u, z, s] - coarse[u, z, s]) <= b/2
                if close[u, z, s] and r[z, i, s] >= b:
                    assert prime[u, z, s] <= 2*r[z, i, s]
        assert sum(r[z, i, s] * Q(len(blocks[i]), n)
                   for i, s in product(blocks, S)) == 1
        for x, y in marks[z].items():
            s = types[x, z]
            assert hist[x, y] >= a and (metric or hist[x, y] >= 2*a)
            if close[x, z, s] and r[z, I[x], s] >= b:
                retained[z].add(x)
        assert bool(retained[z]) == (z[2] != 2)
    kept = sum(prob[z]*len(retained[z]) for z in weights)/n
    assert kept >= delta/2
    dropped = sum(incidence.values())/n - kept
    variation = sum(prob[z]*abs(prime[u, z, s]-coarse[u, z, s])
                    for z, u, s in product(weights, X, S))/n
    assert 0 < dropped <= 2*variation/b <= delta/128

    def base(z, x):
        return 1/(Q(len(blocks[I[x]]), n)*r[z, I[x], types[x, z]]*hist[x, p[z][x]])

    def directed(z, x, u):
        y = p[z][x]
        return base(z, x)*kernel(g[u, y], g[x, y])

    raw = middle = cancelled = cauchy = Q()
    pairs = unequal = 0
    largest_ratio = Q()
    max_cost = max(base(z, x) for z in weights for x in retained[z])
    for z in weights:
        groups = classes(retained[z], lambda u: (I[u], types[u, z]))
        for (i, s), group in groups.items():
            cauchy += (prob[z] * Q(len(group)**2, n*len(blocks[i]))/r[z, i, s])
            for x, u in product(group, repeat=2):
                y, v = marks[z][x], marks[z][u]
                assert g[u, y] == g[x, v]
                assert abs(abs(g[u, y]-g[x, y])-abs(g[x, v]-g[u, v])) <= int(binary)
                w, rev = directed(z, x, u), directed(z, u, x)
                assert w <= (8 if metric else 4) * rev
                if w:
                    largest_ratio = max(largest_ratio, w/rev)
                pairs += 1
                unequal += w != rev
                raw += prob[z]*w/n**2
                middle += prob[z]*base(z, x)*star[u, y, g[x, y]]/n**2
                cancelled += prob[z]*base(z, x)*hist[x, y]/n**2
    assert cancelled == cauchy >= kept**2
    if binary:
        assert unequal and largest_ratio > 1
    uniform = {y: Q(1, n) for y in X}
    first_cut = sum(cut(X, uniform,
                        lambda u, y: kernel(g[u, y], v)-star[u, y, v])
                    for v in alphabet)
    assert abs(raw-middle) <= max_cost*len(blocks)*len(S)*first_cut
    # Control del paso de mu_* a mu_I sin pagar por la clase de filas.
    worst_rp = max(base(z, x)*Q(len(blocks[I[x]]), n)
                   for z in weights for x in retained[z])
    error = mean(max(abs(star[u, y, v]-av[u, y, v]) for v in alphabet)
                 for u, y in product(X, repeat=2))
    assert abs(middle-cancelled) <= c * worst_rp * error
    # Segunda sustitución en el primer cruce. Las tres sumas intermedias
    # mantienen la condición de cercanía. Sólo cambia el indicador de tipo.
    diff = sum(prob[z]*abs(limit[u, z, s]-prime[u, z, s])
               for z, u, s in product(weights, X, S))/n
    second_cut = sum(cut(X, prob,
                         lambda u, z: (types[u, z] == s)-limit[u, z, s])
                     for s in S)
    num_prime = len({(z[0], z[2]) for z in weights})
    post_checks = 0
    for tail in (False, True):
        before = at_limit = post = Q()
        for u, y in product(X, repeat=2):
            def cost(x):
                if tail:
                    return min(1, Q(abs(g[u, y] - g[x, y]), 2))
                return int((2*u + 3*y + u*y) % 7 < 2)

            upper = mean(kernel(g[u, y], g[x, y])*cost(x)/hist[x, y]
                         for x in blocks[I[u]])
            incoming = Q()
            for z in weights:
                inv = [x for x in retained[z] if marks[z][x] == y]
                assert len(inv) <= 1
                if not inv or I[inv[0]] != I[u]:
                    continue
                x = inv[0]
                s = types[x, z]
                if not close[u, z, s]:
                    continue
                val = prob[z]*directed(z, x, u)*cost(x)
                before += val * (types[u, z] == s)/n**2
                at_limit += val * limit[u, z, s]/n**2
                incoming += val * prime[u, z, s]
            assert incoming <= 2*c*upper
            post += incoming/n**2
            post_checks += 1
        assert abs(before-at_limit) <= (max_cost*len(blocks)*len(alphabet)
                                        * num_prime*second_cut)
        assert abs(at_limit-post) <= max_cost*diff
        # Se vuelve a la suma sobre marcas, sin invertir las aplicaciones.
        original = sum(prob[z]*directed(z, x, u)
                       * (min(1, Q(abs(g[u, p[z][x]]-g[x, p[z][x]]), 2)) if tail
                          else int((2*u+3*p[z][x]+u*p[z][x]) % 7 < 2))
                       for z in weights for x, u in product(retained[z], repeat=2)
                       if I[x] == I[u] and types[x, z] == types[u, z])/n**2
        assert original <= before
    print("Cubo %s: colores=%d, C=%s, tipos=%d, masa retenida=%s, "
          "parejas=%d, asimétricas=%d, razón máxima=%s, cotas de entrada=%d"
          % (mode, len(weights), c, len(S), kept, pairs, unequal, largest_ratio,
             post_checks))
    print("  intervalos [m,m+1) para las tres masas multiplicadas por 10^6, "
          "m=%s" % ([v*10**6 // 1 for v in (raw, middle, cancelled)],))


def phase_energy():
    """Testigos en las raíces cuartas. La norma compleja completa puede ser mayor."""
    X = range(3)
    cells = tuple(product(X, repeat=2))
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    witnesses = []
    for joint in range(2):
        for b, c, e, f in product(range(4), repeat=4):
            left = (0, b, c)
            right = (0, e, f)
            atoms = tuple((left[x], right[y], (joint*x*y) % 4) for x, y in cells)
            witness = [roots[sum(item) % 4] for item in atoms]
            witnesses.append((atoms, tuple(zip(*witness))))
    failures = complex_tests = nonconstant = identities = 0
    j = 4
    for mask in product((0, 1), repeat=9):
        total = sum(mask)
        err = [9*bit-total for bit in mask]
        best = -1
        for atoms, (real, imag) in witnesses:
            a = sum(x*y for x, y in zip(err, real))
            b = sum(x*y for x, y in zip(err, imag))
            if a*a+b*b > best:
                best = a*a+b*b
                chosen = atoms
                complex_gain = b != 0
        if best*j*j <= 81**2:
            continue
        failures += 1
        complex_tests += complex_gain
        nonconstant += any(phi for _, _, phi in chosen)
        blocks = classes(range(9), chosen.__getitem__)
        projection = [mean(mask[i] for i in blocks[key]) for key in chosen]
        gain = mean(v*v for v in projection) - Q(total, 9)**2
        assert gain >= Q(best, 81**2) > Q(1, 4*j*j)

        def cross(first, second):
            # Tres permutaciones con pesos distintos. Los dominios dependen de A.
            acc = Q()
            for z, wt in enumerate((1, 2, 4)):
                p = {x: (x+z) % 3 for x in X if mask[3*x+(x+z) % 3]}
                for x, u in product(p, repeat=2):
                    acc += wt*first[3*x+p[u]]*second[3*u+p[x]]
            return acc/63

        residue = [v-w for v, w in zip(mask, projection)]
        assert (cross(mask, mask) - cross(projection, projection)
                == cross(residue, mask) + cross(residue, projection))
        identities += 1
    assert complex_tests and nonconstant
    print("Fases de orden cuatro: pruebas=%d, incrementos=%d, parte imaginaria "
          "no nula=%d, fase no constante=%d, identidades bilineales=%d"
          % (512*len(witnesses), failures, complex_tests, nonconstant, identities))


def rotations():
    """Ángulos en vueltas sobre una rejilla racional. Se cuentan todas las rotaciones."""
    n = 32
    P = n*n
    cells = list(product(range(n), repeat=2))
    grids = []
    strips = set()
    for level in range(1, 4):
        q = 64*level
        # La cuerda de un arco de 1/q vueltas es <= 2*pi/q.
        assert Q(44, 7*q) <= Q(1, 10*level)
        width = P // (16*2**level)
        angle = {}
        for x, y in cells:
            # Los primeros índices quedan concentrados deliberadamente.
            yy = 0 if y < 2*level and level > 1 else y
            angle[x, y] = (x + n*yy + P*((x//8+level*y) % q)) % (P*q)
        # En unidades de media celda la rotación es impar.
        hist = Counter(2*(v % P) for v in angle.values())

        def distance(u, v, length):
            return min((u-v) % length, (v-u) % length)

        losses = [(sum(mult for t, mult in hist.items()
                       if distance(t, h, 2*P) < 2*width), h)
                  for h in range(1, 2*P, 2)]
        loss, h = min(losses)
        assert mean(x for x, _ in losses) == Q(P, 8*2**level)
        strip = {xy for xy in cells if distance(2*angle[xy], h, 2*P) < 2*width}
        assert len(strip) == loss <= Q(P, 8*2**level)
        strips |= strip
        atom = {xy: ((2*angle[xy]-h) % (2*P*q)) // (2*P) for xy in cells}
        grids.append((angle, atom, q, width))
    assert len(strips) <= P//8
    rho = min(Q(width, 2*P*q) for _, _, q, width in grids)
    kept = near = 0
    for x, y in cells:
        if (x, y) in strips:
            continue
        kept += 1
        for u in range(n):
            if u == x or x//8 != u//8:
                continue
            if all(Q(distance(angles[x, y], angles[u, y], P*q), P*q) <= rho
                   for angles, _, q, _ in grids):
                assert all(atom[x, y] == atom[u, y] for _, atom, _, _ in grids)
                near += 1
    assert near
    print("Mallas: rotaciones=%d, descartes=%d, retenidas=%d, radio=%s, "
          "cruces próximos no diagonales=%d" % (3*P, len(strips), kept, rho, near))


def local_counterexamples():
    # La prohibición en un solo emparejamiento no controla los tipos.
    # Con un único color no hay dispersión C/n uniforme.
    n = 32
    A = [[int(x <= y) for y in range(n)] for x in range(n)]
    assert all(A[x][u] + A[u][x] == 1 for x, u in product(range(n), repeat=2)
               if x != u)
    assert all(A[x][x] == 1 for x in range(n))
    assert sum(A[x][u]*A[u][x] for x, u in product(range(n), repeat=2)) == n
    missing = sum((x % 4 == u % 4) and A[x][u] != A[u][x]
                  for x, u in product(range(n), repeat=2))
    assert missing == n*n//4 - n
    print("Triángulo con cuatro tipos: desacuerdos en el mismo tipo=%d "
          "de %d ternas, C mínimo=%d" % (missing, n*n, n))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar Python con las aserciones activas.")
    projection_tests()
    histogram_tests()
    cyclic_tests()
    for test in ("igualdad", "métrico", "binario"):
        cube_tests(test)
    phase_energy()
    rotations()
    local_counterexamples()
    print("Controles exactos superados.")
