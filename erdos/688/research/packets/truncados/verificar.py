"""B-93. Controles finitos independientes de la prueba asintótica."""
import sys
from itertools import combinations, permutations
from math import factorial, isqrt, prod


def check(ok, case):
    if not ok:
        print("VIOLATION:", case)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def margins():
    # Unidades de una milésima, exponentes respecto de n.
    c, t, cap = 369, 53, 97
    k = 1000 - 2*c
    needed = k + 3*t
    threshold = 7*needed - 6*c
    typical = 2*c + 7*(2*t+k-c)
    gaps = dict(average=threshold-typical, clique=14*t-threshold,
                large=needed-(k+12*t-5*cap), absorption=3*cap-k,
                fixed=needed-c, planting=5*(c-3*t)-1000,
                gain_twice=2*(1000-t)-3*(1000-c))
    check(min(gaps.values()) > 0, gaps)
    print("márgenes /1000", gaps, "ganancia", gaps["gain_twice"]/2000)


def trees(vertices, edges):
    # Cofactor del laplaciano por eliminación entera de Bareiss.
    a = [[0]*len(vertices) for _ in vertices]
    for u,v in edges:
        i,j = vertices.index(u),vertices.index(v)
        a[i][i] += 1
        a[j][j] += 1
        a[i][j] -= 1
        a[j][i] -= 1
    d = 1
    for i in range(len(vertices)-2):
        if not a[i][i]:
            return 0
        for j in range(i+1,len(vertices)-1):
            for k in range(i+1,len(vertices)-1):
                a[j][k], rem = divmod(a[j][k]*a[i][i]-a[j][i]*a[i][k],d)
                check(rem == 0, "división del cofactor")
        d = a[i][i]
    return a[-2][-2]


def planted(bad):
    n, r, lam = 10**24, 758577571, 14
    def inside(p):
        return n**369 < p**1000 <= n**370
    check(inside(r) and prime(r), "primo exterior")
    h = isqrt((n-1)//(r*r))
    data = {}
    for j in range(1,h+1):
        p = lam*pow(j,-1,r) % r
        if p > 717000000 and inside(p) and prime(p):
            data[p] = j
    s = sorted(data)
    check(len(s)==8, ("raíz",s))
    positions = {}
    for p,q in combinations(s,2):
        y = 1 + p*q*data[p]*data[q]
        check(1 < y <= n and y%r == (1+lam**2)%r and
              [v for v in s if (y-1)%v==0]==[p,q], ("destino",p,q,y))
        positions[p,q] = y
    check(len(set(positions.values()))==28, "destinos distintos")
    # Completar hasta grado ocho en las posiciones marcadas.
    residues = {p:1 for p in s}
    residues[r] = (1+lam**2)%r
    v = r
    for y in positions.values():
        for _ in range(5):
            v -= 2
            while v in residues or not prime(v):
                v -= 2
            check(inside(v), ("auxiliar", v))
            residues[v] = y%v
    degrees = [sum(x%p==a for p,a in residues.items()) for x in [1,*positions.values()]]
    check(set(degrees)=={8}, degrees)
    count = trees(s, positions)*factorial(7)
    check(count == len(s)**6*factorial(7), "Cayley")
    check(count <= (0 if bad else prod(28-i for i in range(7))),
          f"cota falsa de cero bosques en el primo {r}, se obtienen {count}")
    print("raíz",s,"r",r,"destinos",len(positions),"grados",sorted(set(degrees)),
          "bosques ordenados",count)


def paths():
    # Test de los dos tipos de camino, con signos y todos los órdenes.
    vertices = [31,37,41,43,47,53,59,61]
    count = 0
    for r,b in [(67,1),(71,9),(73,31)]:
        for v in permutations(vertices):
            odd = even = 1
            for i,(p,q) in enumerate(zip(v,v[1:]),1):
                j = (b*pow(p*q,-1,r) + r//2)%r - r//2
                if abs(j)>=31:
                    break
                if i%2:
                    odd *= j
                    check((v[0]*q*odd-b*even)%r==0, "camino impar")
                else:
                    even *= j
                    diff = v[0]*odd-q*even
                    check(diff!=0 and diff%r==0, "camino par")
                count += 1
    print("prefijos comprobados",count)


def small():
    # Para ocho vértices los bosques de siete aristas son árboles.
    pool = [p for p in range(30,81) if prime(p)]
    total = 0
    for r in pool:
        for b in range(1,r):
            for k in (1,3,7,13):
                edges = [(p,q) for p,q in combinations(pool,2)
                         if r not in (p,q) and min((b*pow(p*q,-1,r))%r,
                                                   (-b*pow(p*q,-1,r))%r)<=k]
                for p in pool:
                    check(sum(p in edge for edge in edges)<=2*k*2, "cota por hoja")
                for s in combinations(pool[:9],8):
                    e = [(p,q) for p,q in edges if p in s and q in s]
                    m = len(e)
                    f = trees(s,e)*factorial(7)
                    lower = prod(max(0,m-j*(j+1)//2) for j in range(7))
                    check(lower<=f<=m**7, (r,b,k,s,m,f))
                    total += 1
    print("grafos comprobados",total)


if __name__ == "__main__":
    check(sys.argv[1:] in ([],["--self-test"]), "opción")
    planted(len(sys.argv)>1)
    margins()
    paths()
    small()
    print("CONTROL_OK")
