"""B-211. Contrastes enteros de traslaciones, fases y perfiles artificiales."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt
import sys


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def count(first, last, residue, period):
    return (last - residue) // period - (first - 1 - residue) // period


def shifted_pairs(n, rows, h, dot, omit_wrap=False):
    """Conteo independiente por CRT en los dos trozos, incluidos los divisores."""
    off = diag = 0
    for start, end, step in [(1, n-h, h), (n-h+1, n, h-n)]:
        for p, a in rows:
            if step % p == 0 and not (omit_wrap and step < 0):
                diag += count(start, end, a, p)
            for q, b in rows:
                if p != q:
                    r = a + p*((b-step-a)*pow(p, -1, q) % q)
                    off += count(start, end, r, p*q)
    require(dot == off + diag, 'diagonal cíclica', n, rows, h, dot, off+diag)
    return diag


def correlate(a, b, h):
    n = len(a)
    return sum(x*b[(j+h) % n] for j, x in enumerate(a))


def profile(n, rows):
    d = [sum(x % p == a for p, a in rows) for x in range(1, n+1)]
    u = [int(x > 0) for x in d]
    return d, u, [x-y for x, y in zip(d, u)]


def arithmetic(mutate):
    cases = shifts = crossed = subsets = 0
    samples = [(17, [(3, 0), (5, 0)])]
    for n in (71, 77, 80):
        for a, b, c in product(range(3), range(5), (0, 1, 6)):
            samples.append((n, [(3, a), (5, b), (7, c)]))
    samples.extend((n, [(11, a), (13, b), (17, c)]) for n in (313, 323)
                   for a, b, c in [(0, 0, 0), (6, 8, 15), (10, 12, 16)])
    for n, rows in samples:
        d, u, g = profile(n, rows)
        z = len(rows)
        s = sum(Q(1, p) for p, _ in rows)
        m = Q(sum(u), n)
        w = Q(sum(g), n)
        e = Q(2*z*z+z, n) + (4+s)/rows[0][0] + Q(4, n)
        eps = e + 2*s*(w+Q(z, n))
        r = [Q(correlate(g, g, h), n) for h in range(n)]
        require(sum(r) == n*w*w, 'masa total', n, rows)
        require(abs(r[0]+w-s*s) <= Q(z*z, n) + sum(Q(1, p*p) for p, _ in rows),
                'segundo momento', n, rows)
        order = [5]+[h for h in range(n) if h != 5]
        for h in order:
            dd = correlate(d, d, h)
            diagonal = shifted_pairs(n, rows, h, dd, mutate)
            crossed += int(bool(diagonal) and h > 0)
            require(abs(Q(dd, n) - s*s - s*(h == 0)) <= e, 'error CRT', n, rows, h)
            uu = Q(correlate(u, u, h), n)
            require(0 <= Q(dd, n) - uu - r[h] <= 2*w, 'productos mixtos', n, h)
            shifts += 1
        for support in ([0], [0, 1, 2, n-1], [0, 3, 3, 3, n-3]):
            k = len(support)
            values = [sum(u[(x+i) % n] for i in support) for x in range(n)]
            var = Q(sum(x*x for x in values), n) - (k*m)**2
            frac = (k*m) % 1
            lhs = sum(r[(j-i) % n] for i in support for j in support)
            rhs = s*sum(b*b for b in Counter(support).values()) + k*k*eps
            require(var >= frac*(1-frac) and lhs+var <= rhs,
                    'presupuesto con enteros', n, rows, support)
        for mask in product((False, True), repeat=z):
            sub = [row for flag, row in zip(mask, rows) if flag]
            t = sum((Q(1, p) for p, _ in sub), Q(0))
            _, _, gt = profile(n, sub)
            lhs = sum((a-t*b/s)**2 for a, b in zip(gt, g))/n
            rhs = (len(sub)+t*z/s)**2/n + 2*t*(w+t/rows[0][0])/s
            require(lhs <= rhs, 'aproximación por subfamilia', n, rows, sub)
            subsets += 1
        cases += 1
    return cases, shifts, crossed, subsets


def affine():
    tests = roots = 0
    n = 509
    rows = [(11, 0), (13, 0), (17, 0), (19, 17)]
    d, _, g = profile(n, rows)
    m = len(rows)
    s = sum(Q(1, p) for p, _ in rows)
    for a, c, b in product((-3, -2, -1, 1, 2, 3), (1, 2, 3), (0, 2, 222, n-1)):
        if gcd(a, c) > 1 or (a == c and b == 0):
            continue
        chunks = Counter()
        for x in range(1, n+1):
            y = ((a*x+b)*pow(c, -1, n)-1) % n+1
            k = (c*y-a*x-b)//n
            chunks[k] += d[x-1]*d[y-1]
        for k, actual in chunks.items():
            first = (b+k*n)*pow(-a, -1, c) % c
            domain = [(x, (a*x+b+k*n)//c) for x in range(first or c, n+1, c)
                      if c <= a*x+b+k*n <= c*n]
            tab = [(p, r) for p, r in rows if ((a-c)*r+b+k*n) % p == 0]
            t = sum((Q(1, p) for p, _ in tab), Q(0))
            require(abs(actual-len(domain)*(s*s-sum(Q(1, p*p) for p, _ in rows)+t))
                    <= m*m, 'trozo afín', a, b, c, k)
            f = [(a-c)*x+b+k*n for x in range(1, n+1)]
            roots += f.count(0)
            dt = profile(n, tab)[0]
            bound = max((x for x, y in zip(dt, f) if y), default=0)
            require(f.count(0) <= 1 and
                    t*s <= Q(bound*sum(g)+2*m*m, n)+t/rows[0][0], 'centro lineal', tab)
            tests += 1
    return tests, roots


def compose(n, t, u):
    return (t[0]*u[0] % n, (t[0]*u[1]+t[1]) % n)


def wave(length):
    return [(i+1)*(length-i) for i in range(length)]


def defect(v):
    return 1-Q(sum(i*j for i, j in zip(v, v[1:])), sum(i*i for i in v))


def boxes():
    tests = merged = 0
    for n, length in product((11, 13, 17, 25), (3, 4)):
        h = 2**(length-1)
        w, v = wave(length), wave(length*h)
        maps = [(2, 1), (-1, 3)]
        prob = Counter()
        weights = {}
        for sign, k, i, j in product((-1, 1), range(length), range(len(v)), range(len(v))):
            slope = sign*2**k
            g = (slope % n, (i+3*j) % n)
            value = w[k]*v[i]*v[j]
            weights[sign, k, i, j] = g, value
            prob[g] += value*value
        mass = sum(prob.values())
        merged += len(weights)-len(prob)
        for index, transform in enumerate(maps):
            parts = Counter()
            for (sign, k, i, j), (g, value) in weights.items():
                step = sign*2**k
                target = (sign, k+1, i+step, j) if index == 0 else (-sign, k, i, j+step)
                if target in weights:
                    u, new = weights[target]
                    require(compose(n, g, transform) == u, 'composición', n, target)
                    parts[g] += value*new
            require(all(z*z <= prob[g]*prob[compose(n, g, transform)]
                        for g, z in parts.items()), 'Cauchy en fibras', n, index)
            require(sum(parts.values()) >= (1-defect(w)-h*h*defect(v))*mass,
                    'traslación en caja', n, index)
            tests += 1
    require(merged > 0, 'cajas sin colisiones')
    return tests, merged


def radical(a, b):
    """Decidir a+b√5 ≥ 0 con enteros."""
    if a >= 0:
        return b >= 0 or a*a >= 5*b*b
    return b > 0 and 5*b*b >= a*a


def cycles():
    cases = 0
    for m in range(5, 10):
        for v in product(range(3), repeat=m):
            r = [correlate(v, v, j) for j in range(4)]
            for h in (sum(v)**2, r[0]+2*sum(r[1:])):
                require(radical(5*h-5*r[0]-20*r[1], 5*r[0]-h), 'ciclo', v, h)
            cases += 1
    return cases


def phases():
    L, p = 1649, 506
    require(gcd(L, p) == 1, 'malla')
    lo, hi = Q('0.30685281'), Q('0.30685282')
    x = Q(1, 3)
    log2 = 2*sum(x**i/i for i in range(1, 30, 2))
    require(lo < 1-log2-2*x**31/(31*(1-x*x)) < 1-log2 < hi, 'logaritmo')
    require(0 < lo-Q(p, L) < hi-Q(p, L) < Q('0.0000002'), 'deriva')
    kap0 = Q(5*10**12-isqrt(5*10**24)-1, 20*10**12)
    kap1 = Q(5*10**12-isqrt(5*10**24), 20*10**12)
    lam1 = 1-5*kap0
    require(lam1+kap1/lo < Q('0.7594') and 1-5*kap1+kap0/hi > Q('0.75938'),
            'contraste con el tope de cinco')
    require(1 < 4*lo < 4*hi < 2 and
            hi-(4*lo-1)*(2-4*hi)/4 < 4*lo*lo*Q('0.70'), 'ciclo de cuatro')
    require(lo < 1-log2-2*x**31/(31*(1-x*x))-Q(2, 10**9), 'banda fija')
    threshold = Q('0.75935')
    rmin, vmax, delta = Q('0.071499'), Q('0.212695'), Q('0.000024')
    require(kap0 > 0 and threshold > lam1 and threshold*lo**2 > rmin and
            hi*(1-hi) < vmax and hi-(threshold-lam1)*lo**2/kap1 < delta,
            'resto local', kap0)
    r3 = (hi/4-(1-Q(1, L))*rmin)/(1-Q(3, L))
    require(r3 < Q('0.005268'), 'fase alternada', r3)
    up = vmax-rmin+r3+delta*L/6+L**2*Q('0.0000002')**2/12
    require(up < Q('0.1531'), 'varianza superior', up)
    # b_j(t) centrado recorre rotaciones de la misma lista entera dividida por L.
    b = [2*((-p*j) % L)+1-L for j in range(L)]
    prefix = [0]
    for item in b:
        prefix.append(prefix[-1]+item)
    require(prefix[-1] == 0 and max(prefix)-min(prefix) < 5*L,
            'primitivas de la fase', max(prefix), min(prefix))
    moments = [Q(0)]
    bounds = [Q('0.334'), Q('0.484'), Q('0.352')]
    for j in range(1, 4):
        moments.append(Q(sum(sum(b[(i+r) % L] for r in range(j))**2 for i in range(L)), L**3))
        q = ((L-j+1)*moments[j]+2*sum(moments[1:j]))/L
        require(q < bounds[j-1], 'bloques de fase', j, q)
    # La media en x de la parte aleatoria es cero. Se suma el cuadrado de la deriva.
    B1, B2, B3 = bounds
    var = (B1*rmin+B2*(vmax/2-rmin)+50*delta)/L+25*Q('0.0000002')**2
    require(B1 < B2 and B3 < B2 and var < Q('0.00002544'), 'prueba de fase', var)
    a = Q(3, 25)
    require(3/(5*a)-1 == 4, 'peso parabólico', a)
    margin = Q(1, 6)-Q(1, 6*L*L)-a/L-a*a/5-Q('0.1536')
    require(margin > 0 and margin**2 > 4*var, 'varianza inferior', margin)
    return str(threshold), L, str(Q(max(prefix)-min(prefix), L))


def phase_identities():
    tested = 0
    for L, p in ((5, 2), (7, 2), (11, 3)):
        for mask in product((0, 1), repeat=L-1):
            y = [Q(0)]
            for b in mask:
                y.append(y[-1]+b-Q(p, L))
            avg = sum(y)/L
            var = sum((v-avg)**2 for v in y)/L
            for diff in (-Q(3, 25), Q(1, 10)):
                t = avg-diff
                f = [(-Q(j*p, L)-t) % 1 for j in range(L)]
                c = [2*a-1 for a in f]
                z = sum(b*(v-avg) for v, b in zip(y, c))/L
                floor = sum(a*(1-a) for a in f)/L
                require(abs(sum(c)) <= 1 and floor >= Q(1, 6)-Q(1, 6*L*L),
                        'fracciones de malla', f)
                require(var >= floor+z+diff*sum(c)/L-diff**2, 'identidad entera', mask)
                tested += 1
    return tested


def artificial():
    """Miniaturas con espacio de dimensión dos y tamaños n=q^7, P=q^3."""
    checks = []
    for q, m in ((3, 2), (5, 3)):
        n, P = q**7, q**3
        labels = list(product(range(1, m+1), range(q), range(q)))
        ranks, pairs, triples, hist = Counter(), Counter(), Counter(), Counter()
        for u, v, z, w, a, y, b in product(range(q), repeat=7):
            active = []
            for t in range(1, m+1):
                c, d = (u+t*v+t*t*w) % q, (t*z+t*t*a) % q
                if (y+t*b-c*a+d*w) % q == 0:
                    active.append((t, c, d))
            hist[len(active)] += 1
            ranks.update((e, len(active)) for e in active)
            pairs.update(combinations(active, 2))
            triples.update(combinations(active, 3))
        J = 0
        for x, y in combinations(labels, 2):
            if x[0] == y[0]:
                require(pairs[x, y] == 0, 'mismo parámetro', x, y)
                for e in (x, y):
                    ranks[e, 2] += q
                    ranks[e, 1] -= q
                pairs[x, y] += q
                J += q
            require(pairs[x, y] == n//(P*P), 'pareja del modelo', q, x, y)
        require(J <= hist[0] and hist[m] == n//(q*q), 'cuotas', q, J, hist)
        hist[0] += J
        hist[1] -= 2*J
        hist[2] += J
        for e in labels:
            require(sum(ranks[e, i] for i in range(1, m+1)) == n//P and
                    all(ranks[e, i]*len(labels) == i*hist[i] for i in range(1, m+1)),
                    'regularidad por grado', q, e)
        require(max(triples.values(), default=0) <= 1 and min(ranks.values()) >= 0,
                'ternas o reserva', q)
        checks.append((q, len(labels), J, len(triples)))
    return checks


def spikes():
    n, k = 997, 4
    steps, starts = (1, 9, 53), (2, 80, 320)
    clusters = [{(start+j*h) % n for j in range(k)} for h, start in zip(steps, starts)]
    union = set().union(*clusters)
    require(len(union) == k*len(steps), 'sitios de la miniatura')
    same = Counter((x-y) % n for block in clusters for x in block for y in block)
    target = Counter({0: len(union)})
    for h in steps:
        for i in range(1, k):
            for sign in (-1, 1):
                target[(sign*i*h) % n] += k-i
    require(same == target and sum(target.values()) == k*len(union), 'desplazamientos', same)
    return len(same)


def covariance():
    # Comprobar (25) por los dos árboles de decisiones en un par de sitios.
    # Se da la ley bivariante de B. No se presupone que tales leyes se extiendan.
    n, steps, k, m = 59, (1, 7), 3, 4
    p, nu, beta = Q(1, 100000), Q(1, 10), Q(1, 3)
    b = (1-p)**(len(steps)*k)
    mu = 2*nu+(1-nu)*beta
    s, w = m*(1-b)+mu*b, (m-1)*(1-b)+nu*b
    def sources(x):
        return {((x-j*t) % n, t) for t in steps for j in range(k)}
    origin = sources(0)
    cases = positive = 0
    for h in range(1, n):
        target = sources(h)
        overlap = sum(k-abs(j) for step in steps for j in range(1-k, k) if j*step % n == h)
        require(len(origin & target) == overlap, 'decisiones compartidas', h)
        neither = (1-p)**len(origin | target)
        omega = b*b*((1-p)**(-overlap)-1)
        require(neither == b*b+omega, 'ausencia simultánea', h)
        pairs = {(0, 0): neither, (1, 0): b-neither,
                 (0, 1): b-neither, (1, 1): 1-2*b+neither}
        psi = -(m-mu)**2*omega/((1-nu)**2*(b*b+omega))
        a = beta*beta+psi
        joint = {(1, 1): a, (1, 0): beta-a, (0, 1): beta-a, (0, 0): 1-2*beta+a}
        require(min(pairs.values()) >= 0 and min(joint.values()) >= 0, 'probabilidad', h)
        dd = gg = mass = Q(0)
        for i, j, l, r, u, v in product((0, 1), repeat=6):
            prob = pairs[i, j]*nu**(l+r)*(1-nu)**(2-l-r)*joint[u, v]
            x = m*i+(1-i)*(2*l+(1-l)*u)
            y = m*j+(1-j)*(2*r+(1-r)*v)
            dd += prob*x*y
            gg += prob*max(x-1, 0)*max(y-1, 0)
            mass += prob
        require(mass == 1 and dd == s*s and gg == w*w+(m-1-nu)**2*omega,
                'compensación bivariante', h, dd-s*s, gg-w*w)
        cases += 1
        positive += int(omega > 0)
    return cases, positive


def matched_labels():
    # Una sola clase de grado. Las etiquetas pueden ser iguales en ambos lados.
    sites = list(combinations(range(4), 2))
    checks = 0
    for f in (0, 1):
        counts, joint = Counter(), Counter()
        for order in permutations(sites):
            a = {i for i in range(3) if 0 in order[i]}
            b = {i for i in range(3) if f in order[i+3]}
            u, v = len(a), len(b)
            counts[u, v] += 1
            joint[u, v, len(a & b)] += 1
        for (u, v), num in counts.items():
            for i in range(min(u, v)+1):
                require(joint[u, v, i]*comb(3, v) == num*comb(u, i)*comb(3-u, v-i),
                        'condicionamiento del emparejamiento', f, u, v, i)
                checks += 1
    return checks


def main():
    require(sys.argv[1:] in ([], ['--self-test']), 'argumentos')
    data = arithmetic(bool(sys.argv[1:]))
    print('CONTROL_OK perfiles', data, 'afines', affine(), 'cajas', boxes(), 'ciclos', cycles(),
          'margen', phases(), 'enteros', phase_identities(), 'modelos', artificial(), 'puntas', spikes(),
          'covarianzas', covariance(), 'emparejamientos', matched_labels())


if __name__ == '__main__':
    main()
