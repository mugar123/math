"""Comprobaciones finitas de B-61. Todas las decisiones son exactas."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod
import sys


def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def prime(k):
    return k > 1 and all(k % i for i in range(2, isqrt(k)+1))


def model(cap):
    n = 10**6
    U, V, R = (101,107,113), (103,109,127), (139,151,157,163,181,193,199)
    labels = U+V+R
    check(all(map(prime,labels)) and min(labels)**3 > n, "dominio de primos")
    rows = defaultdict(dict)
    seen = set()
    for p,q,r in product(U,V,R):
        x, rem = divmod(1+p*q*r,3)
        check(rem == 0 and 1 <= x <= n, f"cruce {p,q,r}")
        check([t for t in labels if (3*x-1)%t == 0] == [p,q,r], f"clases {x}")
        check(x not in seen, f"repeticion de entero {x}")
        seen.add(x)
        rows[p,q][r] = x
    triples = 0
    uses = defaultdict(int)
    for (p,q),row in rows.items():
        support = defaultdict(set)
        charges = {}
        for rs in combinations(R,3):
            xs = [row[r] for r in rs]
            steps = [(x-xs[0])//(p*q) for x in xs]
            g = gcd(*steps)
            centers = set()
            for P in U:
                if P == p:
                    continue
                ys = [rows[P,q][r] for r in rs]
                H = (ys[1]-ys[0])*g//(q*P*steps[1])
                D = H*P-g*p
                check(D and gcd(D,p*q*prod(rs)) == 1, f"denominador {D}")
                for r,x,y,h in zip(rs,xs,ys,steps):
                    check((y-ys[0])*g == q*P*H*h, f"pendiente {rs}")
                    c = Fraction(H*P*x-g*p*y,D)
                    centers.add(c)
                    key = (x,P,Fraction(H,g))
                    check(charges.setdefault(key,c)==c, f"cargo {key}")
                    support[c].add(x)
                    for Q in V:
                        if Q == q:
                            continue
                        w = rows[p,Q][r]
                        X = rows[P,Q][r]
                        check((w-c)*q == (x-c)*Q and
                              (X-c)*p*q == (x-c)*P*Q, f"producto {X}")
                        uses[P,Q,r,X] += 1
            check(centers == {Fraction(1,3)}, f"centro {rs}")
            triples += 1
        check((len(U)-1)*sum(map(len,support.values())) <= len(charges), "cargos")
        check(sum(len(s)**3 for s in support.values()) >= 6*len(list(combinations(R,3))),
              "soportes")
    k = max(uses.values())
    check(k <= cap, f"reutilizacion observada={k} cota={cap}")
    return triples,k


def subsets():
    # Todas las familias de subconjuntos no vacíos de cuatro posiciones.
    sets = [set(j for j in range(4) if mask >> j & 1) for mask in range(1,16)]
    for mask in range(1<<len(sets)):
        family = [s for j,s in enumerate(sets) if mask >> j & 1]
        l = len(family)
        mass = sum(map(len,family))
        overlap = max((len(a & b) for a,b in combinations(family,2)),default=0)
        check(mass**2 <= 4*(mass+overlap*l*(l-1)), f"interseccion {mask}")
        if l and min(map(len,family))**2 >= 8*overlap:
            check(mass <= 8, f"soportes grandes {mask}")


def sieve():
    # Forma cuadrática y mayoración de criba para intervalos cortos.
    for b in range(1,41):
        for z in range(2,17):
            ds = [d for d in range(1,z+1) if gcd(b,d)==1 and
                  all(d%(j*j) for j in range(2,isqrt(d)+1))]
            mu = {d:(-1)**sum(d%j==0 and prime(j) for j in range(2,d+1)) for d in ds}
            phi = {d:sum(gcd(d,i)==1 for i in range(1,d+1)) for d in ds}
            G = sum(Fraction(1,phi[d]) for d in ds)
            lam = {d:d*sum(mu[k//d]*Fraction(mu[k],phi[k])/G for k in ds if k%d==0)
                   for d in ds}
            check(lam[1]==1 and all(abs(lam[d])<=d for d in ds), f"pesos {b,z}")
            check(sum(lam[d]*lam[e]*gcd(d,e)/(d*e) for d,e in product(ds,repeat=2))
                  == 1/G, f"forma {b,z}")
            for a in range(1,b+1):
                if gcd(a,b)>1:
                    continue
                vals = range(a,a+31*b,b)
                count = sum(x>z and prime(x) for x in vals)
                major = sum(sum(lam[d] for d in ds if x%d==0)**2 for x in vals)
                check(count<=major<=31/G+sum(map(abs,lam.values()))**2, f"criba {a,b,z}")


def main():
    triples,k = model(1 if "--self-test" in sys.argv else 60)
    subsets()
    sieve()
    # Milésimas de exponente. H usa dos pérdidas de media milésima.
    u,v,T,m,L = 369,370,256,132,20
    D = v+2
    checks = dict(small=2*T-(2*m+1000-2*u+4-L),
                  large=2*m-(1000-2*u), unique=5*u-(1000+2*D),
                  sieve=1000-2*v-(1000+D-L-3*u),
                  rich=2*T-v, overlap=u-2*(v-T),
                  height=u-(D-L))
    check(min(checks.values())>0, str(checks))
    print("CONTROL_OK", "ternas",triples,"reuso",k,"margenes",
          {name:value/1000 for name,value in checks.items()})


if __name__ == "__main__":
    main()
