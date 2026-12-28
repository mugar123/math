"""Control exacto de (D6) en progresiones pequeñas fuera de las franjas."""
from fractions import Fraction as Q
import sys


def check(ok, err):
    if not ok:
        print("VIOLATION:", err)
        raise SystemExit(10)


def run(n, bad):
    P = {2: 47, 3: 47, 5: 47, 7: 47, 11: 49, 13: 49, 17: 49}
    T = [q for q in (53, 59, 61, 67, 71, 73, 79, 83) if 2*q <= n]
    S = {89: 47, 97: 47, 101: 49, 103: 58}
    I = range(1, n+1)
    E = lambda f: sum(f(x) for x in I) * Q(1, n)
    a = sum(Q(1, p) for p in P)
    c = 1/a
    d = {x: sum((x-z) % p == 0 for p, z in P.items()) for x in I}
    s = {x: sum((x-z) % p == 0 for p, z in S.items()) for x in I}
    g = {x: max(0, d[x]-1) for x in I}
    ell, cost = {}, {}
    for q in T:
        ell[q] = 0
        for z in range(q):
            row = [x for x in I if x % q == z]
            if 20*q*sum(d[x] for x in row if d[x] <= 3) <= n*a:
                cost[q, z] = Q(sum(d[x] > 0 for x in row), n)
                check(cost[q, z] > 0, "columna sin cruces")
                ell[q] += 1
    check(max(ell.values()) >= 2 and min(ell.values()) == 0, "variedad de listas")
    B = sum(Q(1, (1+ell[q])*q) for q, z in cost)
    W = sum(1/((1+ell[q])*q*q*v) for (q, z), v in cost.items())
    w = {(q, z): 1/(W*(ell[q]+int(not bad))*q*v) for (q, z), v in cost.items()}
    check(sum(v/q for (q, z), v in w.items()) == 1, "normalización de los pesos")
    wt = sum(w.values())
    Y, R, F, m = {}, {}, {}, {}
    for x in I:
        hit = [(q, z) for q, z in cost if x % q == z]
        Y[x] = int(d[x] > 0)*sum(w[i] for i in hit)
        R[x] = int(d[x] > 0)*sum(ell[q]*w[q, z]**2 for q, z in hit)
        m[x] = sum((Q(1, ell[q]) for q, z in hit), Q(0))
        check(Y[x]**2 <= m[x]*R[x], "Cauchy puntual")
        F[x] = d[x]*s[x]/(1+m[x])
        check(c*c*g[x]**2/(1+m[x]) <= 2*(Y[x]-c*g[x])**2 + 2*R[x], "marca")
    check(E(Y.get) == B/W and E(R.get) <= 1/W, "coste de pesos")
    check(E(lambda x: Y[x]**2) <= 1 + 1/W + wt**2/n, "redondeos del cuadrado")
    check(abs(E(lambda x: g[x]*Y[x]) - a + B/W) <= len(P)*wt/n, "redondeos mixtos")
    eps = max(wt, len(P))**2/n
    M = max(1, B)/W
    check(E(lambda x: (Y[x]-c*g[x])**2) <= (1+2*c)*M+(1+c)**2*eps,
          "momento de la diferencia")
    for H in (1, Q(3, 2), 2, 3, 4, 5, 6):
        included = lambda x: s[x] == 1 and d[x] <= H
        rhs = lambda x: 4*g[x]**2/(1+m[x])+H*H*s[x]*(s[x]-1)
        check(all(included(x) or H*F[x] <= rhs(x) for x in I), "recorte puntual")
        check(H*(E(F.get)-E(lambda x: F[x]*included(x))) <= E(rhs), "suma recortada")
    u = E(lambda x: s[x]*(d[x] > 0))
    check(u**2 <= E(F.get)*E(lambda x: s[x]*(1+m[x])), "dirección inferior")
    check(E(lambda x: F[x]*(s[x] == 1))**2 <=
          u*(u+4*E(lambda x: g[x]**2/(1+m[x]))), "dirección superior")
    return len(cost)


if __name__ == "__main__":
    check(sys.argv[1:] in ([], ["--self-test"]), "invocación")
    print("CONTROL_OK", [run(n, len(sys.argv) > 1) for n in (134, 146, 166)],
          "columnas, siete umbrales por longitud")
