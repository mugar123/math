"""C-17. Compara los recuentos en posiciones y en distancias con parámetros finitos."""
from functools import lru_cache
from math import isqrt, factorial
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from random import Random
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


@lru_cache(None)
def parts(m):
    for q in range(2, isqrt(m)+1):
        if m % q == 0:
            return (q,) + parts(m//q)
    return (m,) if m > 1 else ()


def prod(v):
    a = 1
    for p in v:
        a *= p
    return a


def prime(q):
    return parts(q) == (q,)


def tests(inject):
    rng = Random(17209)
    instances = positions = original = rescued = new = survivors = repeated = 0
    for n in list(range(20, 42)) + [43, 62, 89, 107, 151, 185]:
        for y in [2,3,5]:
            if 4*(y+1)>n:
                continue
            y0 = min(n//4-1, 13)
            small = [q for q in range(y+1,y0+1) if prime(q)]
            if not small:
                continue
            fixed = [q for q in range(y0+1,n//4+1) if prime(q)]
            large = [q for q in range(n//4+1,n+1) if prime(q)]
            C = len(large) + sum(2*q<=n for q in large)
            bound = min(32,n//4)
            smooth = [m for m in range(1,n+1,2) if all(q<=y for q in parts(m))]
            domain = set(range(1,n+1))
            for b in range(n+1):
                for mode in range(3):
                    a = {q:b % q for q in small+fixed}
                    if mode:
                        a.update({q:rng.randrange(q) for q in small})
                    S = [q for q in small if a[q]!=b%q]
                    D = [d for d in range(2,bound+1) if set(parts(d)).issubset(S)]
                    repeated += sum(len(parts(d))>len(set(parts(d))) for d in D)
                    old = {b+s*m for s in (-1,1) for m in smooth+large} & domain
                    moved = [b+s*d*m for s in (-1,1) for d in D for m in smooth
                             if 1<=b+s*d*m<=n]
                    added = set(moved)
                    check(len(added)==len(moved) and not added & old,"listas",n,y,b,a)
                    scan0, scan1 = set(), set()
                    for x in range(1,n+1):
                        z = abs(x-b)
                        if z%2 == 0:
                            continue
                        ds = prod(q for q in parts(z) if q>y)
                        if ds==1 or (prime(z) and 4*z>n):
                            scan0.add(x)
                        elif ds<=bound and set(parts(ds)).issubset(S):
                            scan1.add(x)
                    check((scan0,scan1)==(old,added),"distancias",n,y,b)
                    low = {x for q in small+fixed for x in range(a[q] or q,n+1,q)}
                    low_S = {x for q in S for x in range(a[q] or q,n+1,q)}
                    check((old|added)&low == (old|added)&low_S,"clases fijas",n,b)
                    R = old & low
                    T = added-low
                    count_R = 0 if inject else len(R)
                    mandatory = (old | added) - low
                    check(len(mandatory)==len(old)-count_R+len(T),
                          'rescates',n,y,b,sorted(S),len(R))
                    pending = domain-low
                    for p in large:
                        if mode==2:
                            freq = {}
                            for x in pending:
                                freq[x%p] = 1 + freq.get(x%p,0)
                            row = max(freq,key=freq.get,default=0)
                        else:
                            row = (rng.randrange(p) if mode else b%p)
                        hit = set(range(row or p,n+1,p))
                        check(len(hit & mandatory)<=1+int(2*p<=n),"fila",n,p)
                        pending -= hit
                    check(len(pending)>=len(old)-C+len(T)-count_R,
                          "capacidad",n,y,b)
                    instances += 1
                    positions += n
                    original += len(old)
                    rescued += len(R)
                    new += len(added)
                    survivors += len(T)
    check(rescued>0 and new>survivors>0 and repeated>0,"cobertura del ensayo")
    print("configuraciones",instances,"posiciones",positions,"originales",original,
          "rescatadas",rescued,"adicionales",new,"supervivientes",survivors,
          "productos con repetición",repeated)


def powers():
    count = 0
    for k in range(1,6):
        S = [3,5,7,11,13][:k]
        M = sum(F(1,p) for p in S)
        for j in range(1,6):
            prods = [prod(f) for f in combinations_with_replacement(S,j)]
            check(len(set(prods))==len(prods),"unicidad",k,j)
            ordered = list(product(S,repeat=j))
            check(sum(F(1,prod(f)) for f in ordered)==M**j,
                  "ordenaciones",k,j)
            check(factorial(j)*sum(F(1,d) for d in prods)>=M**j,
                  "inferior",k,j)
            count += 1
    print("niveles de productos",count)


if __name__=="__main__":
    tests('--self-test' in sys.argv)
    powers()
    print("CONTROL_OK")

