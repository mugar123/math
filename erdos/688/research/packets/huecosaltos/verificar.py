"""B-109. Controles finitos independientes, Python 3.10+."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
import sys


def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        sys.exit(10)


def primes(n):
    return [p for p in range(2, n+1) if all(p % d for d in range(2, p))]


def rows(n, p):
    return [set(range(i, n+1, p)) for i in range(1, p+1)]


def constants():
    # log 10 = 2 atanh(9/11). El truncamiento es inferior.
    z = F(9,11)
    lower = sum(2*z**j/j for j in range(1,101,2))
    gamma_upper = sum(F(1,j) for j in range(1,10001))-4*lower
    check(lower-F(9,10)-gamma_upper > F(825,1000), "coeficiente de rareza")
    check(lower-3*gamma_upper > F(57,100), "coeficiente de ternas")
    print("cotas inferiores de rareza y ternas", float(lower-F(9,10)-gamma_upper),
          float(lower-3*gamma_upper))


def gadget(negative):
    H = {20, 2, 81, 63, 7, 1, 80, 74, 23, 24, 25, 26, 29, 30}
    P = [p for p in primes(81) if p > 40]
    pairs = {p: [A & H for A in rows(81, p) if len(A & H) == 2] for p in P}
    check(sum(map(len, pairs.values())) == 8, "aristas inducidas")
    # Cada entrada aporta media unidad a toda la clase.
    anchors = {p: [min(A) for A in pairs[p]] for p in P}
    singles = iter(sorted(H - set.union(*(e for edges in pairs.values() for e in edges)))*2)
    for p in P:
        while len(anchors[p]) < 2:
            anchors[p].append(next(singles))
    check(all(len(z) == 2 for z in anchors.values()), "presupuesto")
    for x in H:
        check(sum((x-a) % p == 0 for p in P for a in anchors[p]) >= 2,
              f"carga en {x}")
    best = 0
    for selection in product(*([[set()] + pairs[p] for p in P])):
        if len(set.union(*selection)) == sum(map(len, selection)):
            best = max(best, sum(bool(A) for A in selection))
    check(best == 3, f"máximo {best}")
    if negative:
        check(best + len(P) >= len(H), "el reparto fraccionario obligaría a cubrir 14 con capacidad entera 13")
    print("n=81 carga mínima 1, máximo de pares disjuntos de colores distintos", best)


def finite():
    cases = 0
    for n in range(5, 12):
        P = [p for p in primes(n) if 4*p > n]
        B = [p for p in P if 2*p <= n]
        cap = {p: (n+p-1)//p for p in P}
        for chosen in product(*(rows(n,p) for p in P)):
            assigned = {}
            covered = set()
            for p, A in zip(P, chosen):
                assigned[p] = A - covered
                covered |= A
            # Todas las uniones y cada retirada individual.
            for x in [0, *sorted(covered)]:
                H = covered - {x}
                S = sum(cap.values()) - len(H)
                M = sum(cap[p] for p in B)
                W = {p: assigned[p] & H for p in B}
                check(sum(map(len, W.values())) >= M-S, "masa de testigos")
                for k in (2, 3, 4):
                    runs = [(a,p) for p in B for a in W[p]
                            if all(a+j*p in W[p] for j in range(k))]
                    check(len(runs) >= M-(k-1)*len(B)-k*S, "ventanas")
                    for q in (2, 3):
                        if q >= min(P):
                            continue
                        for r in range(q):
                            z = sum(a % q == r for a,p in runs)
                            check(z >= sum((cap[p]-k+1)//q for p in B)-k*S,
                                  "residuos")
                cases += 1
    print("uniones con retirada opcional", cases)


def rounding():
    # Una ronda con aristas de dos y tres vértices y relleno independiente.
    E = [(0,1,2), (0,3), (1,4), (2,3,4)]
    w = [F(1,3), F(1,4), F(1,5), F(1,6)]
    V = range(5)
    alpha = F(1,8)
    s = 1-alpha
    prob = [alpha*t for t in w]
    prob += [1-s/prod(1-p for p,e in zip(prob,E) if v in e) for v in V]
    events = E + [(v,) for v in V]
    survive = [F(0) for _ in V]
    y = [F(0) for _ in V]
    y2 = y.copy()
    lost = y.copy()
    for bits in product((0,1), repeat=len(events)):
        mass = prod(p if b else 1-p for p,b in zip(prob,bits))
        hits = [sum(b for b,e in zip(bits,events) if v in e) for v in V]
        for v in V:
            survive[v] += mass*(hits[v] == 0)
            z = sum(t/s**(len(e)-1) for t,e in zip(w,E)
                    if v in e and all(not hits[u] for u in e if u != v))
            y[v] += mass*z
            y2[v] += mass*z*z
            got = any(b and v in e and all(hits[u] == 1 for u in e)
                      for b,e in zip(bits,E))
            lost[v] += mass*(hits[v] > 0 and not got)
    eta = max(w)
    for v in V:
        d = sum(t for t,e in zip(w,E) if v in e)
        check(survive[v] == s, "supervivencia")
        check(abs(y[v]-d) <= 2*alpha*eta/s**2, "media")
        check(y2[v]-y[v]**2 <= (4*eta+8*alpha*eta)/s**4, "varianza")
        check(lost[v] <= alpha*(1-d)+3*alpha**2, "pérdida")
    print("redondeo, supervivencia", s, float(s), "máxima desviación media", max(
        abs(y[v]-sum(t for t,e in zip(w,E) if v in e)) for v in V))


if __name__ == "__main__":
    gadget("--self-test" in sys.argv)
    constants()
    finite()
    rounding()
    print("CONTROL_OK")
