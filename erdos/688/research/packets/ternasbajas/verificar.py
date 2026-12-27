"""B-100. Controles exactos, sin estimación numérica de sumas complejas."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def pruning(n, primes, centers, remove):
    degrees = []
    for x in range(1, n + 1):
        if remove and x in centers:
            continue
        d = sum((x-c) % p == 0 for p, c in zip(primes, centers))
        for c in set(centers):
            hits = [p for p, z in zip(primes, centers) if z == c and (x-c) % p == 0]
            check(prod(hits) <= n, "poda", n, primes, centers, x, hits)
        degrees.append(d)
    s = sum(F(1, p) for p in primes)
    pairs = sum(d*(d-1) for d in degrees)
    lower = n*(s*s - sum(F(1,p*p) for p in primes)) - (1+len(set(centers)))*len(primes)**2
    check(pairs >= lower, "pares", n, primes, centers)
    w = sum(max(0,d-1) for d in degrees)
    check(pairs**2 <= w*sum(d**3 for d in degrees), "momento", n, centers)


def matrix(rows):
    # Matriz real entera con columnas (q,r). Se ensayan incluso máscaras no separables.
    m, l = len(rows), len(rows[0])
    energy = sum(sum(x*y for x,y in zip(a,b))**2 for a in rows for b in rows)
    for mask in product((0,1), repeat=l):
        vals = [sum(x*y for x,y in zip(row, mask)) for row in rows]
        maximum = max(sum(max(0,v) for v in vals),sum(max(0,-v) for v in vals))
        check(maximum**4 <= (m*l)**2 * energy, "matriz", rows, mask)


def frequencies(p, s, qset, rset, a, b, H):
    seen = set()
    bad = total = 0
    for q,r in product(qset,rset):
        check(a%q and b%r and H < min(p,s) and H*(p+s)<q*r, "hipótesis")
        u = (a*r*pow(r,-1,q) + b*q*pow(q,-1,r)) % (q*r)
        for h,k in product(range(1-H,H),repeat=2):
            if h*k == 0:
                continue
            total += 1
            L = h*s - k*p
            check(L != 0, "L", p,s,h,k)
            den = q*r
            f = (h*u*pow(p,-1,den)-k*u*pow(s,-1,den)) % den
            check((f*p*s-L*u)%den == 0, "fase")
            check(gcd(f,den)==gcd(L,den), "reducción")
            if gcd(f,den)>1:
                bad += 1
                continue
            key = F(f,den)
            check(key not in seen, "colisión", p,s,q,r,h,k)
            seen.add(key)
    check(bad <= (2*H-2)**2 * max(len(qset),len(rset)), "excepciones")
    ordered = sorted(seen)
    bound = max(qset)*max(rset)
    for x,y in zip(ordered, ordered[1:]+[ordered[0]+1]):
        check((y-x)*bound**2 >= 1, "separación",x,y)
    return total,bad


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    pruning(100,(5,7,11),(1,1,1),not args.self_test)
    cases = 0
    for n in (30,60,101,251):
        for centers in product((0,1,n//2,n),repeat=4):
            pruning(n,(5,7,11,13),centers,True)
            cases += 1
    for data in product((-1,0,1), repeat=6):
        matrix([data[:3], data[3:]])
    # Ortogonalidad diagonal por conteo exacto de coincidencias de residuos.
    periods = 0
    for p,q,r in product((7,11),(13,17),(19,23)):
        for a,b in product((-3,1,5), repeat=2):
            u = (a*r*pow(r,-1,q) + b*q*pow(q,-1,r)) % (q*r)
            U = p*((u*pow(p,-1,q*r))%(q*r))
            check(U%p==0 and U%q==a%q and U%r==b%r, "origen")
            for H in range(2,7):
                weights = {}
                for h in range(1-H,H):
                    if h:
                        key = (h*(U//p))%(q*r)
                        weights[key] = weights.get(key,0)+H-abs(h)
                energy = sum(w*w for w in weights.values())
                check(energy == 2*sum(j*j for j in range(1,H)), "diagonal")
                periods += 1
    total = bad = 0
    for p,s in combinations((7,11,13,17),2):
        for a,b in product((-3,1,5), repeat=2):
            for H in range(2,7):
                t,e = frequencies(p,s,(19,23,29),(31,37,41),a,b,H)
                total += t
                bad += e
    check(0 < bad < total, "cobertura")
    # Minorante racional de cos(2 pi h x / m) en la ventana, pi^2 < 10.
    for p,q,r in combinations((19,23,29,31,37),3):
        m = p*q*r
        for n in (251,500,m//48,m//48+1):
            H = m//(24*n)
            kernel = 1 + 2*sum((1-F(h,H))*(1-20*F(3*h*n,m)**2) for h in range(1,H))
            check(kernel >= F(H,2) and F(2,H) <= F(96*n,m), "Fejér",m,n)
    a,b,t,d = map(F,("0.368","0.369","0.99","0.002"))
    h = 3*b-1
    gains = (a-3*h,2*a-4*h,2*a-2*h-max(0,4*b-t))
    margin = min(gains)/4-3*d
    check(h>0 and h<a and 2*b<t and 1-t<a and h+b<2*a and d+2*b<1 and t+2*d<1 and margin>0, "márgenes")
    print("CONTROL_OK", "diagonal",periods,"poda",cases,"matrices",3**6,"frecuencias",total,"reducidas",bad,
          "ganancias",*(str(x) for x in gains),"margen",margin,float(margin))


if __name__ == "__main__":
    main()
