"""B-114. Controles exactos con la biblioteca estándar."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import ceil, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def lp(c, rows):
    """Símplex de Bland para Ax<=b, x>=0, b>=0. Devuelve también el dual."""
    n, m = len(c), len(rows)
    base = list(range(n, n+m))
    tab = [[Q(a.get(j, 0)) for j in range(n)] +
           [Q(i == j) for j in range(m)] + [Q(b)]
           for i, (a, b) in enumerate(rows)]
    tab.append([-Q(x) for x in c]+[Q(0)]*(m+1))
    while True:
        j = next((j for j, v in enumerate(tab[-1][:-1]) if v < 0), None)
        if j is None:
            break
        _, _, i = min((r[-1]/r[j], base[i], i)
                      for i, r in enumerate(tab[:-1]) if r[j] > 0)
        base[i] = j
        row = tab[i] = [v/tab[i][j] for v in tab[i]]
        nz = [(k, v) for k, v in enumerate(row) if v]
        for h, r in enumerate(tab):
            if h != i and r[j]:
                f = r[j]
                for k, v in nz:
                    r[k] -= f*v
    x = [Q(0)]*(n+m)
    for i, j in enumerate(base):
        x[j] = tab[i][-1]
    y = tab[-1][n:-1]
    val = tab[-1][-1]
    check(min(x+y+[0]) >= 0 and sum(a*b for a,b in zip(x,c)) == val ==
          sum(z*b for z,(_,b) in zip(y, rows)), "objetivos", val)
    for a,b in rows:
        check(sum(x[j]*v for j,v in a.items()) <= b, "primal", a)
    for j,v in enumerate(c):
        check(sum(z*a.get(j,0) for z,(a,b) in zip(y,rows)) >= v, "dual", j)
    return val, x[:n], y


def cover(H, P):
    # Se omiten clases vacías y se permite dejar presupuesto sin gastar.
    sets = {frozenset()}
    cols, rows = [], []
    for p in P:
        groups = [frozenset(x for x in H if x%p == r) for r in sorted({x%p for x in H})]
        sets = {s | t for s in sets for t in groups} if groups else sets
        rows.append(({len(H)+len(cols)+i:1 for i in range(len(groups))}, 1))
        cols.extend(groups)
    for i,x in enumerate(H):
        rows.append(({i:1},1))
        rows.append(({i:1, **{len(H)+j:-1 for j,t in enumerate(cols) if x in t}},0))
    return max(map(len,sets)), lp([1]*len(H)+[0]*len(cols),rows)[0]


def instance(H,P,mutation=False):
    E = [(x,-p,x+p) for x in H for p in P if x+p in H]
    V = list(H)+[-p for p in P]
    rows = [({j:1 for j,e in enumerate(E) if v in e},1) for v in V]
    nu = max(len(M) for M in subsets(E) if len(set().union(*M)) == 3*len(M))
    W,w,_ = lp([1]*len(E),rows)
    I,F = cover(H,P)
    check(I == min(len(H),len(P)+nu), "I",H,P,I,nu)
    target = min(len(H),len(P)+(nu if mutation else W))
    check(F == target, "F con nu entera" if mutation else "F", F,target,H,P)
    check(0 <= F-I <= W-nu, "brecha",I,F,W,nu)
    cap = Q(1,4)
    T,_,dual = lp([1]*len(E), rows+[({i:1},cap) for i in range(len(E))])
    if T < W:
        prices = dict(zip(V,dual))
        cost = {e:sum(prices[v] for v in e) for e in E}
        d = (W-T)/W
        K = ceil(4/d)
        cheap = [e for e in E if cost[e] < 1-d/2]
        check(sum(w[i] for i,e in enumerate(E) if e in cheap) >= d*W/2, "masa")
        boxes = {}
        for e in cheap:
            key = tuple(int(prices[v]*K) for v in e[:2])
            M = boxes.setdefault(key,[])
            if all(set(e).isdisjoint(f) for f in M):
                M.append(e)
        M = max(boxes.values(),key=len)
        check(len(M) >= d*W/(6*K*K), "caja")
        U = set().union(*M)
        inside = [e for e in E if set(e)<=U]
        check(all(cost[e]<1 for e in inside) and len(inside)*cap <= len(M), "inducido")
        check(all(cap*sum(v in e for e in inside) <= 1 for v in U),"grado")
    return I,F,nu,W


def rounds():
    # Una ronda completa, incluso activaciones auxiliares y recorte.
    E = [(0,3,6),(0,4,7),(1,3,7)]
    a = Q(1,9)
    s = 1-a
    for w in [(Q(1,2),)*3, (Q(1,4),Q(1,2),Q(1,3))]:
        V = sorted(set().union(*E))
        d = {v:sum(t for t,e in zip(w,E) if v in e) for v in V}
        pr = [a*t for t in w]+[1-s/prod(1-a*t for t,e in zip(w,E) if v in e) for v in V]
        events = E+[(v,) for v in V]
        mass = kept = wins = loss = Q(0)
        errors = dict.fromkeys(V,Q(0))
        for bits in product((0,1), repeat=len(pr)):
            p = prod(t if b else 1-t for t,b in zip(pr,bits))
            active = [e for e,b in zip(events,bits) if b]
            hit = set().union(*active)
            wins += p*sum(e in active and all(f == e or set(e).isdisjoint(f) for f in active) for e in E)
            b = [t/s**2 if hit.isdisjoint(e) else Q(0) for t,e in zip(w,E)]
            mass += p*sum(b)
            for v in V:
                y = sum(t/s**2 for e,t in zip(E,w) if v in e and hit.isdisjoint(set(e)-{v}))
                errors[v] += p*(y-d[v])**2
                excess = max(0,sum(t for t,e in zip(b,E) if v in e)-1)
                loss += p*excess
                for i,e in enumerate(E):
                    if v in e:
                        cut = min(excess,b[i])
                        b[i] -= cut
                        excess -= cut
            kept += p*sum(b)
        check(mass >= s*sum(w) and wins >= a*(1-3*a)*sum(w), "ronda")
        check(mass-kept == loss and loss**2 <= 24**2*a*max(w)*sum(w)**2, "recorte")
        for v in V:
            check(errors[v] <= 14*a*max(w)*d[v], "momento",v)


def extraction():
    # Una solución cruzada entre tres diagonales para pasos primos altos.
    M = [(1,17,18),(3,19,22),(7,13,20)]
    cross = [(i,j,k) for i,j,k in product(range(3),repeat=3)
             if M[i][0]+M[j][1]==M[k][2] and not i==j==k]
    check(cross and all(len(set(e))==3 for e in cross), "cruces",cross)
    # Tope 1/3, probabilidad 1/3, denominador común 27.
    total = 0
    for S in subsets(range(3)):
        R = set(S)
        for e in cross:
            if R.issuperset(e):
                R.remove(e[0])
        check(all(not R.issuperset(e) for e in cross), "borrado")
        total += 2**(3-len(S))*len(R)
    check(total >= 27*Q(2,3)*Q(1,3)*len(M), "esperanza")


def main():
    H = (20,2,81,63,7,1,80,74,23,24,25,26,29,30)
    P = (41,43,47,53,59,61,67,71,73,79)
    witness = instance(H,P,"--self-test" in sys.argv)
    check(witness == (13,14,3,4), "B-109",witness)
    count = 0
    for n in range(1,7):
        for H in subsets(range(1,n+1)):
            for P in subsets(range(n//2+1,n+1)):
                instance(H,P)
                count += 1
    rounds()
    extraction()
    for t in [Q(1),Q(1,3),Q(1,10),Q(1,1000),Q(1,10**6)]:
        a = t/9
        cap = (t/3)**2*a*(t/72)**2
        check(24**2*a*cap <= (a*t/3)**2*(t/3)**2, "tope",t)
        check((1-3*a)*(1-t/3)/(1+t/3) >= 1-t, "tolerancia",t)
    print("CONTROL_OK",count,"instancias, B-109",*(str(x) for x in witness),"margen",float(witness[1]-witness[0]))


if __name__ == "__main__":
    main()
