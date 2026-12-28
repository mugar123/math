"""Independent of external solvers. Run with Python 3.10+ and assertions.

Floating-point diagnostics for the variational bound, followed by exact
rational checks on the numerical constants. The optimizer is computed from
the stationarity equations. This is not a test of the actual tower size.
"""
from collections import Counter, defaultdict
from fractions import Fraction as R
from math import sqrt
from random import Random

rng = Random(810281130)
counts = Counter()
tol = 1e-10


def table(n, p):
    """First-fit partial Latin table. Reusing z is allowed only on a matching
    without any two opposite marks of z in a full rectangle of the mask.
    """
    cells = {(x, y) for x in range(n) for y in range(n) if rng.random() < p}
    order = sorted(cells)
    rng.shuffle(order)
    marks = []
    rows = [dict() for _ in range(n)]
    for x, y in order:
        for z, edges in enumerate(marks):
            if all(x != u and y != v and
                   ((x, v) not in cells or (u, y) not in cells) for u, v in edges):
                break
        else:
            z = len(marks)
            marks.append([])
        marks[z].append((x, y))
        rows[x][y] = z
    for z, edges in enumerate(marks):
        assert len(edges) == len({x for x, y in edges}) == len({y for x, y in edges})
        for x, y in edges:
            for u, v in edges:
                assert x == u or (x, v) not in cells or (u, y) not in cells
    return rows


def block(A, I):
    cols = defaultdict(list)
    colors = defaultdict(list)
    for x in I:
        for y, z in A[x].items():
            cols[y].append(z)
            colors[z].append((x, y))
    p = {y: len(cols[y]) / len(I) for y in range(len(A))}
    return p, cols, colors


def weighted(p, colors, q, size, a):
    B = {z: sum(q[y] ** 4 for x, y in edges) / size for z, edges in colors.items()}
    v = 2 * sum(q[y] * max(0, p[y] - .5 - a) ** 2 for y in p) - sum(map(sqrt, B.values()))
    return v, B


def optimize(A, I, a):
    p, cols, colors = block(A, I)
    t = {y: max(p[y] - .5 - a, 0) for y in p}
    q = {y: t[y] ** 2 for y in p}
    # Updating log q by (5) is a contraction with factor 2/3 on the
    # positive coordinates. All inactive coordinates stay zero.
    for _ in range(150):
        _, B = weighted(p, colors, q, len(I), a)
        u = {y: (t[y] ** 2 * len(I) / sum(1 / sqrt(B[z]) for z in cols[y])) ** (1 / 3)
             if t[y] > 0 else 0 for y in p}
        gap = max(abs(q[y] / u[y] - 1) if u[y] else abs(q[y]) for y in p)
        q = u
        if gap < 2e-13:
            break
    else:
        raise ArithmeticError("iteration limit")
    f, B = weighted(p, colors, q, len(I), a)
    m = {y: q[y] * t[y] ** 2 for y in p}
    assert max(q.values()) <= 1
    assert abs(sum(m.values()) - f) < tol and abs(sum(map(sqrt, B.values())) - f) < tol
    for y in p:
        assert abs(m[y] - sum(q[y] ** 4 / (len(I) * sqrt(B[z])) for z in cols[y] if B[z])) < tol
    counts['optimized blocks'] += 1
    return f, q, B, m


def cut(I):
    I = list(I)
    rng.shuffle(I)
    size = rng.randint(1, max(1, len(I)))
    return [I[i:i+size] for i in range(0, len(I), size)]


def check(A, P):
    scales = [1/2**j for j in range(1, 8)]
    F = {a: sum(len(I) * optimize(A, I, a)[0] for I in P) for a in scales}
    a = max(scales, key=lambda a: a * F[a])
    f = F[a]
    if f <= tol:
        counts['zero objective'] += 1
        return
    assert F[2*a] <= f/2 + tol
    high = loss = drift = inc = delta = 0
    by_y = defaultdict(float)
    eligible_mass = projected = 0
    for I in P:
        p, cols, colors = block(A, I)
        old, q, B, m = optimize(A, I, a)
        high += len(I) * sum(m[y] for y in p if p[y] - .5 >= 16*a)
        Jlist = cut(I) if rng.randrange(3) else [I]
        deleted = set()
        allowed = {y for y in p if a < p[y] - .5 < 16*a}
        eligible_mass += len(I) * sum(m[y] for y in allowed)
        delta -= len(I) * old
        for J in Jlist:
            pj, _, colorsj = block(A, J)
            now = optimize(A, J, a)[0]
            trial, Bj = weighted(pj, colorsj, q, len(J), a)
            assert trial <= now + tol
            delta += len(J)*now
            for y, py in p.items():
                t = max(py - .5 - a, 0)
                d = pj[y]-py
                D = max(pj[y] - .5 - a, 0)**2 - t**2 - 2*t*d
                assert D > -tol
                if t:
                    assert D + tol >= min(t, abs(d)) * abs(d)
                inc += 2 * len(J)*q[y]*D
                if y in allowed:
                    drift += len(J)*m[y]*abs(d)
            for z, bz in B.items():
                if bz == 0:
                    continue
                bj = Bj.get(z, 0)
                inc += len(J)*(sqrt(bj) - sqrt(bz))**2/(2*sqrt(bz))
                if bj > 4*bz:
                    deleted.update(colorsj[z])
                    loss += len(J)*bj/sqrt(bz)
                    counts['clipped child colours'] += 1
        # Ignore the tiny-weight filter in this check. It can only remove
        # entire parent-colour blocks.
        for z, edges in colors.items():
            if not B[z]:
                continue
            w = {(x,y): q[y]**4/sqrt(B[z]) for x,y in edges
                 if (x,y) not in deleted and y in allowed}
            M = sum(w.values())
            if M == 0 or M < len(I)*sqrt(B[z])/64:
                continue
            occupied = sum(wx*wu/M for (x,y),wx in w.items()
                           for (u,v),wu in w.items() if v in A[x])
            exact = M/2 + sum(x*x for x in w.values())/(2*M)
            assert occupied <= exact + tol
            assert sum(p[y]*wx for (x,y), wx in w.items()) + tol >= (.5+a)*M
            r = {x: wx for (x,y),wx in w.items()}
            for J in Jlist:
                mean = sum(r.get(x, 0) for x in J) / len(J)
                assert mean <= 4*sqrt(B[z]) + tol
                for (u,y), wu in w.items():
                    key = (tuple(J), y)
                    by_y[key] += mean * wu/M
                    assert by_y[key] <= 256*m[y] + tol
            counts['weighted colour blocks'] += 1
            # Sweep all distinct heights of the indicator. Average the
            # covered weight by intervals and compare with the full term.
            levels = sorted({0, *r.values()})
            rebuilt = sum((h-l)*sum(wu/M for x,wx in r.items() if wx >= h
                                     for (u,v),wu in w.items() if v in A[x])
                          for l,h in zip(levels, levels[1:]))
            assert abs(rebuilt-occupied) < tol
            counts['layer intervals'] += len(levels)-1
            projected += M
    assert high <= 7*f/8 + tol
    assert eligible_mass >= f/8 - tol
    assert inc >= -tol and delta + tol >= inc
    assert loss <= 8*delta + tol
    assert drift <= 16*a*(sqrt(max(0,f*delta/2))+delta/2) + tol
    assert projected >= eligible_mass-loss-f/64-tol
    counts['positive objective'] += 1


def constants():
    assert R(3,4)*R(15,14)**2 < R(7,8)
    assert 8*R(1,2**42) < R(1,64)
    assert R(1,8)-3*R(1,64) >= R(1,16)
    assert 4096*(R(1,2**21) + R(1,2**43)) < R(1,64)
    for C in (1, 3, 10**6):
        for K in (1, 2, 7, 100000):
            b = R(1,32*C*K**5)
            eta = b/(64*C)
            H = 2**17*C**2*b**-2*eta**-4
            assert H.denominator == 1
            assert 2*H >= 32*C/(eta*b)
            assert R(2,H) == b*b*eta**4/(2**16*C*C)
            assert 32*(16*C*K**4)*(K**2)**5 == 512*C*K**14
            counts['rational parameter checks'] += 1


constants()
for n in (4, 6, 9, 15, 20):
    for p0 in (.30, .51, .67, .85, 1.0):
        for _ in range(6):
            A = table(n, p0)
            for P in ([list(range(n))], cut(range(n))):
                check(A, P)
print('Seed 810281130')
for k in sorted(counts):
    print(f'{k}: {counts[k]}')
print('Floating-point diagnostics and rational constant checks passed.')

