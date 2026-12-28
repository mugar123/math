"""Comprobaciones independientes de los intercambios afines y proyectivos.

Ejecutar con python3 -B review/projective-swaps-check.py, sin -O.
Solo biblioteca estándar. Todos los cálculos son enteros o racionales.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, prod


def points(p):
    return product(range(p), repeat=2)


def subsets(seq):
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


def eprod(u, v, point, p):
    return (u * point[0] + v * point[1]) % p


def affine_blocks(p):
    """Reconstruir la frecuencia a partir de las imágenes de tres puntos."""
    origin, e1, e2 = (0, 0), (1, 0), (0, 1)
    slopes = range(1, p)
    maps = list(product(slopes, range(p)))

    def swap(g, s):
        a, b = g
        x, y = s
        return ((y - b) * pow(a, -1, p) % p, (a*x + b) % p)

    probes = {g: [swap(g, s) for s in (origin, e1, e2)] for g in maps}
    checks = Counter()
    for u, v in points(p):
        if not (u or v):
            continue
        for g in maps:
            a, b = g
            k, t1, t2 = (eprod(u, v, s, p) for s in probes[g])
            i, j = (t1 - k) % p, (t2 - k) % p
            if u and v:
                h = u * v % p
                assert i*j % p == h and h * pow(j*v, -1, p) % p == a
                assert k == (v-j)*b % p
                checks["hipérbola"] += 1
            elif u:
                assert i == 0 and a*j % p == u and k == -j*b % p
                checks["ejes"] += 1
            else:
                assert j == 0 and i == a*v % p and k == v*b % p
                checks["ejes"] += 1

    # Dos pasos. El operador sobre las diferencias debe depender sólo
    # de los extremos de frecuencia, incluso cambiando ambos interceptos.
    for f, g in product(maps, repeat=2):
        a, b = f
        c, d = g
        t, x, y = (swap(f, s) for s in probes[g])
        m, n = (x[0]-t[0]) % p, (y[1]-t[1]) % p
        assert x[1] == t[1] and y[0] == t[0] and m*n % p == 1
        for u, v in points(p):
            if not (u or v):
                continue
            k = eprod(u, v, t, p)
            i = (eprod(u, v, x, p)-k) % p
            j = (eprod(u, v, y, p)-k) % p
            mid = (a*v % p, u*pow(a, -1, p) % p)
            assert (i, j, k) == (c*mid[1] % p, mid[0]*pow(c, -1, p) % p,
                                 ((v-mid[1])*b+(mid[1]-j)*d) % p)
            ratio = i*pow(u, -1, p) if u else v*pow(j, -1, p)
            assert m == ratio % p and n*ratio % p == 1
            checks["dos pasos"] += 1

    # En una hipérbola las sumas no nulas tienen multiplicidad a lo sumo dos.
    sums = Counter(((x+y) % p, (pow(x, -1, p)+pow(y, -1, p)) % p)
                   for x, y in product(slopes, repeat=2))
    energy = sum(z*z for z in sums.values())
    assert sums.pop(origin) == p-1 and max(sums.values()) <= 2
    assert energy <= 3*p*p
    print(f"Bloques p={p}  {dict(checks)}  energía={energy}")


def convolution(a, b):
    p = len(a)
    return [sum(ai*b[(k-i) % p] for i, ai in enumerate(a)) for k in range(p)]


def check_value(poly, at_root):
    # El polinomio mínimo de una raíz primitiva de orden primo p es
    # 1+X+...+X^(p-1). Los vectores ya están reducidos módulo X^p-1.
    assert len(set(poly[1:])) == 1 and poly[0] - poly[1] == at_root


def correlations(p, B):
    # Calcular p² H por rectángulos y p³ c por cuadrados de Fourier.
    H, K = {}, {}
    for d, s in points(p):
        H[d, s] = sum(B[x, y]*B[(x+d) % p, y]*B[x, (y+s) % p] *
                      B[(x+d) % p, (y+s) % p] for x, y in points(p))
    for d, k in points(p):
        c = [0]*p
        for x in range(p):
            a = [0]*p
            for y in range(p):
                a[-k*y % p] += B[x, y] * B[(x+d) % p, y]
            prod = convolution(a, [a[-i] for i in range(p)])
            for i, v in enumerate(prod):
                c[i] += v
        # La inversión puede contrastarse coeficiente a coeficiente.
        temp = [0]*p
        for s in range(p):
            temp[k*s % p] += H[d, s]
        assert c == temp
        K[d, k] = c
    return H, K


def invariants(p):
    # El signo de k no distingue las convenciones para matrices reales.
    # En cambio, multiplicar o dividir por a sí distingue los dos índices.
    count = wrong = 0
    tests = product((0, 1), repeat=9) if p == 3 else range(1, 5)
    for j, data in enumerate(tests):
        B = (dict(zip(points(p), data)) if p == 3 else
             {(x, y): ((2*x*x + y*y*y + 3*x*y + data*x + 1) % p) % 3 - 1
              for x, y in points(p)})
        C = {(x, y): ((x+y*y+2*x*y+j) % p) % 3 - 1 for x, y in points(p)}
        H, kB = correlations(p, B)
        J, kCt = correlations(p, {(x, y): C[y, x] for x, y in points(p)})
        for a in range(1, p):
            inv = pow(a, -1, p)
            lhs = p*sum(H[d, s]*J[a*d % p, inv*s % p] for d, s in points(p))
            rhs, alt = [0]*p, [0]*p
            for d, k in points(p):
                for vec, m in ((rhs, a), (alt, inv)):
                    term = convolution(kB[d, k], kCt[a*d % p, m*k % p])
                    for i, v in enumerate(term):
                        vec[i] += v
            check_value(rhs, lhs)
            wrong += alt[0]-alt[1] != lhs or len(set(alt[1:])) > 1
            count += 1
    # En F_3 y F_5 siempre se cumple a^{-1} = ±a.
    assert p <= 5 or wrong > 0
    print(f"Invariantes p={p}  identidades={count}  fallos usando k/a={wrong}")


def scalar_checks():
    pivots = choices = longest = 0
    for p in (5, 7, 11, 13):
        for X in subsets(range(p)):
            if not X:
                continue
            D = set()
            used = 0
            for a in range(p):
                counts = Counter((x+a*y) % p for x, y in product(X, repeat=2))
                energy = sum(k*k for k in counts.values())
                used += energy-len(X)**2
                if len(counts) <= 2*len(X):
                    D.add(a)
                    assert 2*energy >= len(X)**3
            assert used == len(X)**3*(len(X)-1)
            delta = {(x-y) % p for x, y in product(D, repeat=2)}
            ratios = {x*pow(y, -1, p) % p for x, y in product(delta, repeat=2) if y}
            for s in ratios:
                if (s+1) % p not in ratios:
                    assert len({(x+(s+1)*y) % p for x, y in product(D, repeat=2)}) == len(D)**2
                    pivots += 1
    # Tomar I trasladado, con extremos 0, M. Para el argumento basta
    # B >= (M+1)/|I|, incluso si el intervalo inicial era más largo.
    for M in range(1, 16):
        for interior in subsets(range(1, M)):
            I = (0, *interior, M)
            B = (M + len(I)) // len(I)
            b = gcd(*I)
            steps = {x-y for x, y in product(I, repeat=2)}
            assert b <= 2*B and len({t % M for t in steps})*2*B >= M
            queue = deque([0])
            lift = {0: (0, 0)}
            while queue:
                i = queue.popleft()
                length, value = lift[i]
                for h in steps:
                    k = (i+h) % M
                    if k not in lift:
                        lift[k] = length+1, value+h
                        queue.append(k)
            for t in range(0, M+1, b):
                length, value = lift[t % M]
                assert (t-value) % M == 0
                cost = length + abs(t-value)//M
                assert cost <= 12*B+1
                longest = max(longest, cost)
            choices += 1
    # P es propia en F_17² pero 2P no lo es. Las coordenadas de 2nv
    # en esta P para n=0,1,2 dejan de ser una progresión aritmética.
    box = {(i+5*j, k): (i, j, k)
           for i, j, k in product(range(-2, 3), range(-1, 2), range(-1, 2))}
    assert len({(x % 17, y % 17) for x, y in box}) == 45
    coords = tuple(box[2*n, 0] for n in range(3))
    assert coords == ((0, 0, 0), (2, 0, 0), (-1, 1, 0))
    print(f"Escalares  pivotes={pivots}  conjuntos I={choices}  coste máximo={longest}")
    print(f"Ejemplo de coordenadas sin dilatación propia  {coords}")


def signs_logs(p):
    a = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p-1)}) == p-1)
    log = {pow(a, k, p): k for k in range(p-1)}
    return {x: 1 - 2*(k % 2) for x, k in log.items()}, log


def mobius(p, a, b, c, d):
    vals = [(a*x+b, c*x+d) for x in range(p)] + [(a, c)]
    return tuple(num * pow(den, -1, p) % p if den % p else p for num, den in vals)


def involutions(p):
    """Se usa p como punto del infinito."""
    data = [(1, b, 0) for b in range(p)]
    data.extend((a, b, 1) for a, b in points(p) if (a*a+b) % p)
    result = {}
    for a, b, c in data:
        g = mobius(p, a, b, c, -a)
        q = tuple((c*x*x-2*a*x-b) % p for x in range(p))
        assert all(g[g[x]] == x for x in range(p+1))
        assert all((g[x] == x) == (q[x] == 0) for x in range(p))
        result[g] = (q, 1+c)
    assert len(result) == p*p
    return result


def compose(f, g):
    return tuple(f[x] for x in g)


def group_checks(p):
    n = p+1
    identity = tuple(range(n))
    # Generar PSL por las dos transformaciones elementales.
    generators = [mobius(p, 1, 1, 0, 1), mobius(p, 0, -1, 1, 0)]
    group = {identity}
    frontier = [identity]
    while frontier:
        h = frontier.pop()
        for g in generators:
            gh = compose(g, h)
            if gh not in group:
                frontier.append(gh)
                group.add(gh)
    assert len(group) == p*(p*p-1)//2
    inv = {g: tuple(g.index(i) for i in identity) for g in group}
    invol = involutions(p)
    assert {g for g in group if compose(g, g) == identity} == (set(invol) & group) | {identity}
    pairs = 0
    for w in invol:
        for h in group:
            # Toda solución h^{-1}=w h w^{-1} se convierte en una involución
            # o en la identidad. Se prueban las dos clases de determinante.
            f = compose(w, h)
            assert (compose(f, w) == inv[h]) == (f == identity or f in invol)
            pairs += 1
    print(f"Grupos p={p}  |PSL|={len(group)}  normalizaciones={pairs}")
    if p == 5:
        # La ley diagonal tiene márgenes uniformes pero deja fija 1_{x=y}.
        assert all((g[x] == g[y]) == (x == y)
                   for g in group for x, y in product(identity, repeat=2))
        # Cosets derechos JX e izquierdos YH de estabilizadores. Comprobar
        # la igualdad de los dos conjugados y el conteo del normalizador.
        stabilizer = [{g for g in group if g[i] == i} for i in identity]
        assert len({frozenset(s) for s in stabilizer}) == n
        for i in identity:
            for h in group:
                conjugate = {compose(h, compose(g, inv[h])) for g in stabilizer[i]}
                assert conjugate == stabilizer[h[i]]
            assert all(len(stabilizer[i] & stabilizer[j]) == (p-1)//2 for j in identity if i != j)
        triples = 0
        for x, y in product(group, repeat=2):
            targets = Counter()
            for g in group:
                h = compose(x, compose(g, y))
                # H estabiliza infinito y J estabiliza h(infinito).
                assert inv[x][h[p]] == g[y[p]]
                targets[h[p]] += 1
                triples += 1
            assert len(targets) == n and set(targets.values()) == {len(stabilizer[p])}
        print(f"Estabilizadores p={p}  productos XgY={triples}")

    def det(x, y):
        return (1 if x == p else -1 if y == p else x-y) % p

    sign, log = signs_logs(p)
    def label(t):
        x, y, a, b = t
        ratio = det(x, y)*det(a, b)*pow(det(x, b)*det(a, y), -1, p) % p
        eps = sign[det(x, a)*det(x, y)*det(a, y) % p]
        return ratio, eps

    classes = defaultdict(set)
    for t in permutations(identity, 4):
        classes[label(t)].add(t)
    assert len(classes) == 2*(p-2)
    for lab, part in classes.items():
        t = min(part)
        assert lab[0] != 1 and part == {tuple(g[x] for x in t) for g in group}

    # Los exponentes son logaritmos respecto de un generador, módulo p-1.
    # Se comparan coeficientes sin evaluar raíces de la unidad.
    m = p-1
    B = {(x, y): ((x*x-y*y+2*x*y+y+1) % p) % 3-1 for x, y in points(p)}
    for twist in (0, 1):
        direct, via_kernel = [0]*m, [0]*m
        for x, y, a, b in product(range(p), repeat=4):
            if x in (y, b) or a in (y, b):
                continue
            ratio = (x-y)*(a-b)*pow((x-b)*(a-y), -1, p) % p
            eps = sign.get((x-a)*(x-y)*(a-y) % p, 0) if twist else 1
            direct[log[ratio]] += eps*B[x, y]*B[x, b]*B[a, y]*B[a, b]
        for x, a in points(p):
            u, v = [0]*m, [0]*m
            for y in range(p):
                if y in (x, a):
                    continue
                k = log[(x-y)*pow(a-y, -1, p) % p]
                u[k] += B[x, y]*B[a, y] * ((-1)**k if twist else 1)
                v[-k] += B[x, y]*B[a, y]
            coef = sign.get((x-a) % p, 0) if twist else 1
            for k, c in enumerate(convolution(u, v)):
                via_kernel[k] += coef*c
        assert direct == via_kernel
        if not twist:
            assert 0 <= m*direct[0] <= 2*p**4
    print(f"Órbitas p={p}  clases={len(classes)}  cuádruplas={sum(map(len, classes.values()))}")


def weil_checks(p):
    """Órdenes 4, 6 o 12. Se calcula |suma|² en Z[√3] sin redondear."""
    m = p-1
    assert 12 % m == 0
    _, log = signs_logs(p)
    # 2 cos(2 pi k/12) = c + d sqrt(3).
    cos = [(2, 0), (0, 1), (1, 0), (0, 0), (-1, 0), (0, -1), (-2, 0)]
    cos += cos[-2:0:-1]
    checks = Counter()
    for (q, d), (r, e) in combinations(involutions(p).values(), 2):
        # Dos cuadráticas distintas sin raíces dobles sólo pueden
        # compartir una raíz finita racional.
        roots = d + e - sum(x == y == 0 for x, y in zip(q, r))
        logs = [(log[x]-log[y]) % m for x, y in zip(q, r) if x and y]
        counts = Counter((x-y) % m for x, y in combinations(logs, 2))
        for j in range(1, m):
            a, b = len(logs), 0
            for k, count in counts.items():
                c, f = cos[(j*k*(12//m)) % 12]
                a += count*c
                b += count*f
            margin = p*(roots-1)**2-a
            assert ((margin >= 0 and (b <= 0 or 3*b*b <= margin**2)) or
                    (margin < 0 and b < 0 and 3*b*b >= margin**2))
            checks[roots] += 1
    print(f"Weil p={p}  por número de raíces={dict(sorted(checks.items()))}")


def triangle(m, frequencies):
    """P/A tiene media 1. D/A² guarda las frecuencias emparejadas."""
    def bump(t):
        return max(0, m - 4*min(t % m, -t % m))
    t = [prod(bump(k*x) for k in frequencies) for x in range(m)]
    A = sum(t)
    P = [m*v for v in t]
    D = [m*sum(t[i]*t[i-s] for i in range(m)) for s in range(m)]
    assert sum(P) == m*A and sum(D) == m*A*A
    assert P[0] == max(P) and D[0] == max(D)
    return A, P, D


def samples(rows, exhaustive):
    rows = tuple(sorted(rows))
    if exhaustive:
        yield from subsets(rows)
    else:
        yield rows
        yield from (rows[i::k] for k in (2, 3, 5) for i in range(k))
        yield from (rows[:k] for k in (0, 1, 2, len(rows)//2))


def weights(p, projective, frequencies):
    """Probar (2) y (3) con cotas de error explícitas antes de tomar límites."""
    n = p+int(projective)
    m = p-int(projective)
    A, P, D = triangle(m, frequencies)
    r = p-1  # El denominador de (4) en ambas familias, distinto de n.
    _, log = signs_logs(p)
    if projective:
        data = involutions(p)
        lst = list(data)
        maps = lst[:2] + [lst[p+i*(p-1)] for i in range(p-3)]
    else:
        # Se repiten las pendientes de dos en dos.
        slopes = [z//2+1 for z in range(r)]
        maps = [mobius(p, a, z*z+z, 0, 1)[:p] for z, a in enumerate(slopes)]
    assert len(set(maps)) == len(maps) == r
    valid, marked, owned = [], [], set()
    for g in maps:
        rows = {x for x in range(p) if not projective or g[x] not in (p, x)}
        valid.append(rows)
        marked.append({x for x in rows if (x, g[x]) not in owned})
        owned.update((x, g[x]) for x in rows)
    assert sum(map(len, marked)) == len(owned)

    def arg(x, u, y):
        if projective:
            return (log[(u-y) % p] - log[(x-y) % p]) % m
        return (u-x)*y % m

    pairs = []
    lower_tests = 0
    for z, g in enumerate(maps):
        rows = valid[z]
        w, diag, err, zeros = {}, {}, {}, {}
        for x, u in product(rows, repeat=2):
            y, v = g[x], g[u]
            zero = projective and y == u
            if projective:
                q = data[g][0]
                h = (log[q[u]] - log[q[x]]) % m
                assert zero == (x == v)
            else:
                h = (u-x)*(y+v) % p
            if zero:
                w[x, u] = 0
            else:
                i, j = arg(x, u, y), arg(u, x, v)
                assert (i-j) % m == h
                w[x, u] = P[i]*P[j]
            diag[x, u] = D[h]
            zeros[x, u] = D[h] if zero else 0
            err[x, u] = w[x, u]-diag[x, u]+zeros[x, u]
        assert all(w[x, u] == w[u, x] for x, u in w)
        pairs.append(w)
        for S in samples(rows, p <= 11):
            size = len(S)
            # Las frecuencias emparejadas suman al menos el término constante.
            main = sum(diag[x, u] for x, u in product(S, repeat=2))
            lost = sum(zeros[x, u] for x, u in product(S, repeat=2))
            rest = sum(err[x, u] for x, u in product(S, repeat=2))
            assert main >= A*A*size*size and lost <= D[0]*size*int(projective)
            assert rest*rest <= p*size*size*(P[0]**2-D[0])**2
            lower_tests += 1

    upper_tests = 0
    excess = Fraction(0)
    for I in samples(range(n), p <= 7):
        # Maximizar sobre todo U sumando sólo las celdas con exceso positivo.
        lhs = baseline = residual = vsq = 0
        by_column = [[] for _ in range(p)]
        for z, M in enumerate(marked):
            for x in I:
                if x in M:
                    by_column[maps[z][x]].append((x, z))
        for y, L in enumerate(by_column):
            assert len(L) == len({x for x, _ in L}) == len({z for _, z in L})
            rsq = 0
            for u in range(p):
                if projective and u == y:
                    continue
                V = sum(P[arg(x, u, y)]-A for x in I
                        if not projective or x not in (p, y))
                R = sum(pairs[z][x, u] - A*P[arg(x, u, y)] for x, z in L if u in valid[z])
                vsq += V*V
                rsq += R*R
                if u in I:
                    actual = sum(pairs[z][x, u] for x, z in L if u in marked[z])
                    error = actual - len(I)*A*A
                    assert error <= A*V+R
                    lhs += max(0, error)
                    baseline += A*max(0, V)
                    residual += max(0, R)
            same = (len(L) if projective else
                    sum(v*v for v in Counter(slopes[z] for _, z in L).values()))
            diff = len(L)**2 - same
            scale = (P[0]*(P[0]-A))**2
            # Gauss da √p. Weil da 3√p y se excluyen y y dos polos.
            gap = rsq - scale*(p*same + (3*diff if projective else 0))
            assert gap <= 0 or gap**2 <= p*(scale*diff*(3 if projective else 1))**2
        assert vsq <= p*p*len(I)*(P[0]-A)**2
        assert lhs <= baseline+residual
        excess = max(excess, Fraction(lhs, r*n*n*A*A))
        upper_tests += 1
    if not frequencies:
        assert excess == 0
    return lower_tests, upper_tests, excess


def main():
    if not __debug__:
        raise RuntimeError("Es necesario activar las comprobaciones assert")
    for p in (3, 5, 7, 11, 13):
        affine_blocks(p)
        invariants(p)
    scalar_checks()
    for p in (5, 7, 11, 13, 17):
        group_checks(p)
        if 12 % (p-1) == 0:
            weil_checks(p)
    for projective in (False, True):
        name = "proyectivos" if projective else "afines"
        for p in (5, 7, 11, 13, 17, 31, 61):
            tests = [weights(p, projective, fs) for fs in ((), (1,), (1, 2, 1))]
            l, u, e = zip(*tests)
            print(f"Pesos {name} p={p}  (2)={sum(l)}  (3)={sum(u)}  "
                  f"exceso máximo con una fase={e[1]}")
    print("Comprobaciones exactas superadas.")


if __name__ == "__main__":
    main()
