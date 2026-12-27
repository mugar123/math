"""B-97. Control entero de las filas y de la intervención simultánea."""
from itertools import combinations
from math import isqrt
from fractions import Fraction
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def main(negative):
    n = 100000
    primes = [p for p in range(101, isqrt(n)+1)
              if all(p % i for i in range(2, isqrt(p)+1))
              and p**1000 <= n**499]
    roots = (191, 193, 197)
    check(set(roots) <= set(primes) and min(primes)**3 > n, "banda")
    original = {p: (p**2//7 + 11) % p for p in primes}
    rows = {p: set(range(1+(r-1) % p, n+1, p)) for p,r in original.items()}
    old = [0]*(n+1)
    for row in rows.values():
        for z in row:
            old[z] += 1
    cases = 0
    worst = Fraction()
    for x in (42000, 50001):
        marks = {x: set(roots)}
        for p,q in combinations(roots,2):
            for j in range((1-x)//(p*q), (n-x)//(p*q)+1):
                y = x+j*p*q
                if j and 1 <= y <= n:
                    check(y not in marks, "doble", y)
                    marks[y] = {p,q}
        check(len(marks)==7, "destinos", x)
        for p in roots:
            for z in range(1+(x-1)%p,n+1,p):
                common = {q for q in roots if (z-x)%q==0}
                check(common == marks.get(z,{p}), "fila", p,z)
        # Comprobar la media sobre todos los traslados del conjunto ampliado.
        enlarged = {j*p*q for p,q in combinations(roots,2)
                    for j in range(-(n//(p*q)),n//(p*q)+1)}
        for p in primes:
            count = sum(1+(n-1-(original[p]-d-1)%p)//p for d in enlarged)
            direct = sum(1 for d in enlarged for z in
                         range(1+(original[p]-d-1)%p,n+1,p))
            check(count==direct and count*p<=len(enlarged)*(n+p),"media",p)
        targets = sorted(set(marks)-{x})
        for mask in range(1<<len(targets)):
            desired = {y: 2+((mask>>i)&1) for i,y in enumerate(targets)}
            desired[x] = len(roots)
            chosen = {p:x%p for p in roots}
            for y in targets:
                if desired[y]>2:
                    r = next((p for p in primes if p>200 and p not in chosen
                              and all((z-y)%p for z in marks if z!=y)),None)
                    check(r is not None, "reserva", y)
                    chosen[r] = y%r
            dirty = set(roots)|{p for p in primes if rows[p].intersection(marks)}
            allowed = dirty|set(chosen)
            for p in primes:
                if p not in chosen:
                    bad = {z%p for z in marks}
                    chosen[p] = next((original[p]+j)%p for j in range(p)
                                     if (original[p]+j)%p not in bad)
            deg = old.copy()
            changed = {p for p in primes if original[p]!=chosen[p]}
            check(changed<=allowed, "cambios")
            touched = set()
            for p in changed:
                for z in rows[p]:
                    touched.add(z)
                    deg[z] -= 1
                for z in range(1+(chosen[p]-1)%p,n+1,p):
                    touched.add(z)
                    deg[z] += 1
            for z,v in desired.items():
                direct = sum(z%p==r for p,r in chosen.items())
                check(deg[z]==direct==v,"grado",z,v,direct)
            if negative and mask==63:
                check(any(deg[z]<deg[x] for z in targets),
                      "se exige descenso en algún retorno",x,targets,deg[x])
            mass = sum((Fraction(1,p) for p in changed),Fraction())
            worst = max(worst,mass)
            for p in roots:
                for h in (0,p,-2*p,191*193):
                    total = 0
                    for z in range(1+(x-1)%p,n+1,p):
                        y = z+h
                        if 1 <= y <= n:
                            total += abs((deg[y]-(y%p==chosen[p]))
                                         -(old[y]-(y%p==original[p])))
                    check(p*total<=2*(n*mass+p*len(changed)), "fila L1",p,h)
            diff = sum((d-e)**2 for d,e in ((deg[z],old[z]) for z in touched))
            check(diff<=4*n*(mass+mass**2)+4*len(changed)**2,"L2",diff)
            delta = sum(max(0,d-1)-max(0,e-1) for d,e in ((deg[z],old[z]) for z in touched))
            check(abs(delta)<=2*(n*mass+len(changed)), "exceso",delta)
            cases += 1
    print("CONTROL_OK casos",cases,"primos",len(primes),
          "máxima masa cambiada",worst, float(worst))


if __name__ == "__main__":
    main("--self-test" in sys.argv)
