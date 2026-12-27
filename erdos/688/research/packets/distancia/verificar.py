"""B-102. Controles racionales sobre perfiles, muestras y menús."""
import sys
from fractions import Fraction as F
from itertools import product
from collections import Counter


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def mass(P):
    return sum((F(1, p) for p in P), F(0))


def degree(n, P, A):
    return [sum(x % p == r for p, r in zip(P, A)) for x in range(1, n + 1)]


def excess(d):
    return [max(x - 1, 0) for x in d]


def gap(d, e):
    return F(sum((x-y)**2 for x, y in zip(d, e)), len(d))


def error(n, P):
    return F(len(P)**2, n) + sum(F(1, p*p) for p in P)


def chord(j, m):
    return 1 - F(1, j) + F(m-j, j*(j+1))


def menu_check(P, family, planted=False):
    k = len(family)
    d = F(0)
    cost = F(0)
    for p, col in zip(P, zip(*family)):
        counts = Counter(col)
        d += F(k*k - sum(z*z for z in counts.values()), p*k*k)
        cost += F(len(counts), p)
    t = mass(P)
    j = int(cost/t)
    bound = t*chord(j, cost/t)
    limit = bound/2 if planted else bound
    check(d <= limit, 'distancia media', P, family, d, limit)
    check(bound <= t - t*t/cost, 'cuerda', t, cost)
    return cost


def sample(n, S, A, left, right):
    t = mass(S)
    d = degree(n, S, A)
    g = excess(d)
    terms = []
    for i, j in product(left, right):
        if i == j:
            continue
        p, r = S[i], S[j]
        coeff = t*t*p*r/(len(left)*len(right))
        for x in range(1, n+1):
            if x % p == A[i] and x % r == A[j]:
                terms.append((x, p, r, coeff))
    total = sum((v for x, p, r, v in terms), F(0))/n
    loss = sum((v/d[x-1] for x, p, r, v in terms), F(0))/n
    slack = F(0)
    for q in S:
        for b in range(q):
            a = sum((v/d[x-1] for x, p, r, v in terms
                     if q not in (p, r) and x % q == b), F(0))
            slack = max(slack, F(q, n)*(a-sum(g[x-1] for x in range(1,n+1) if x % q == b)))
    return d, g, total, loss, slack


def compare(n, P, family, left, right):
    S = P[:3]
    s, t = mass(P), mass(S)
    R = error(n, P)
    samples = [sample(n, S, A, left, right) for A in family]
    G = [excess(degree(n, P, A)) for A in family]
    W = [F(sum(g), n) for g in G]
    union = [len({(p, r) for A in family for p, r in zip(P, A) if x % p == r})
             for x in range(1, n+1)]
    cost = menu_check(P, family)
    bound = sum(W)
    for i, (d, g, total, loss, slack) in enumerate(samples):
        transfer = gap([s*x/t for x in g], G[i])
        check(transfer <= R*(1+s/t)**2 + 2*s*W[i]/t, 'transferencia', n, family[i])
        for j in range(i):
            e, h, total2, loss2, slack2 = samples[j]
            check(total == total2, 'palabra', family)
            inner = F(sum(x*y for x,y in zip(g,h)), n)
            check(inner >= total-loss-loss2-t*(slack+slack2)/2-(W[i]+W[j])/2,
                  'comparacion', n, family[i], family[j])
            bound += 2*R + gap(G[i], G[j])/2 + W[i]+W[j]
    w = F(sum(excess(union)), n)
    check(w <= bound, 'union', family, w, bound)
    check(cost <= 1+w+F(sum(len(set(col)) for col in zip(*family)), n), 'capacidad', family)


def main():
    menu_check((5, 7), [(0, 0), (1, 1)], '--self-test' in sys.argv)
    count = 0
    for k in range(2, 5):
        for flat in product(range(3), repeat=2*k):
            menu_check((5, 7), list(zip(flat[::2], flat[1::2])))
            count += 1
    groups = 0
    for P, sizes in [((3,5,7), (51, 79, 104)), ((5,7,11,13), (170, 241, 384))]:
        for n in sizes:
            for a, b in product(range(P[0]), (0, 1, P[1]-1)):
                family = [(a,b,c) if len(P)==3 else (a,b,c,(a*c+b)%13)
                          for c in range(P[2])]
                for left, right in [([0],[1]), ([0,1],[0,1,1])]:
                    compare(n, P, family, left, right)
                    groups += 1
    # Límites de la función L_s en los cambios de pendiente.
    for s in [F(1,10), F(7,25), F(3,10)]:
        for j in range(4, 101):
            t = (1-s)/(j-1)
            check(chord(j,j) == chord(j-1,j), 'empalme', j)
            check(t*chord(j,j) == F(j-1,j+1)*t + (1-s)/(j*(j+1)), 'pendiente', j)
    print('CONTROL_OK', count, 'familias de menus,', groups, 'grupos modulares')
    # Serie de log(49/37) con resto geométrico.
    z = F(6,43)
    lo = 2*sum(z**i/i for i in range(1,16,2))
    hi = lo + 2*z**17/(17*(1-z*z))
    margin = F(201,1000)-(5*hi+1)/12
    check(F(1,4)<lo<hi<F(1,3) and margin>0 and lo*(1-hi)>F(201,1000), 'ejemplo', lo, hi)
    print('s entre', float(lo), float(hi), 'margen inferior', float(margin))


if __name__ == '__main__':
    main()
