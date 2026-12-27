"""B-95. Controles exactos del argumento, sin dependencias externas."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, lcm, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def valuation(x, p):
    if not x:
        raise ValueError("valoración de cero")
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def local(p, centers, v):
    # La densidad exacta se mide en un período completo.
    powers = [p**a for a in v]
    m = max(powers)
    count = sum(all((y-c) % b == 0 and (y-c) % (p*b) != 0
                    for c, b in zip(centers, powers)) for y in range(m*p))
    return F(count * prod(powers), m*p) * F(p, p-1)**len(v)


def major(p, centers, v, actual, plant=False):
    bad = any((a-b) % p == 0 for a,b in combinations(centers, 2))
    if bad and not plant:
        return actual
    return F(p, p-1)**(len(v)*sum(a > 0 for a in v))


def check_prime(p, centers, plant=False):
    k = len(centers)
    top = 1 + max((valuation(a-b,p) for a,b in combinations(centers,2)), default=0)
    vals = {}
    mean = F(0)
    for v in product(range(top+1), repeat=k):
        f = local(p, centers, v)
        bound = major(p, centers, v, f, plant)
        check(f <= bound, "factor local", p, centers, v, f, bound)
        vals[v] = f
        prob = prod(F(p-1, p**(a+1)) if a < top else F(1,p**a) for a in v)
        mean += f*prob
        for i,a in enumerate(v):
            if a == top:
                check(local(p, centers, v[:i]+(a+1,)+v[i+1:]) == f,
                      "cola geométrica", p, centers, v)
    check(mean == 1, "media local", p, centers, mean)
    diff = {}
    for v,f in vals.items():
        h = sum((-1)**sum(b)*vals[tuple(a-t for a,t in zip(v,b))]
                for b in product(*[range(min(1,a)+1) for a in v]))
        diff[v] = h
        check(abs(h) <= 4**k * p**(sum(v)-max(v)), "diferencia", p, centers, v)
        check(sum(diff[u] for u in product(*[range(a+1) for a in v])) == f,
              "inversión", p, centers, v)
    check(sum(h / p**sum(v) for v,h in diff.items()) == 1,
          "media invertida", p, centers)
    return len(vals)


def density_test(centers, ds):
    # Compara la densidad para cocientes coprimos a 30 y la cuenta por progresión.
    L = lcm(*ds)
    def div(y):
        return all((y-c) % d == 0 for c,d in zip(centers,ds))
    def good(y):
        return div(y) and all(gcd((y-c)//d,30)==1 for c,d in zip(centers,ds))
    brute = F(sum(good(y) for y in range(30*L)),30*L)
    target = F(1,prod(ds))
    for p in (2,3,5):
        v = tuple(valuation(d,p) for d in ds)
        target *= local(p,centers,v) * F(p-1,p)**len(ds)
    check(brute == target, "densidad CRT", centers, ds, brute, target)
    roots = [y for y in range(L) if div(y)]
    check(len(roots) <= 1, "unicidad CRT", centers, ds)
    if not roots:
        check(not brute, "incompatible")
        return
    y0 = roots[0]
    sieve = F(1,L)
    for p in (2,3,5):
        r = sum(any(((y0-c)//d+u*(L//d))%p == 0
                    for c,d in zip(centers,ds)) for u in range(p))
        sieve *= F(p-r,p)
    check(brute == sieve, "densidad por formas", centers, ds, brute, sieve)


def sieve_test(z, centers, length):
    primes = [p for p in (2,3,5,7,11,13) if p<=z]
    nu = {p:len({c%p for c in centers}) for p in primes}
    S = [x for x in range(length) if all((x-c)%p for c in centers for p in primes)]
    if not S:
        return 0
    energy = 0
    cases = 0
    for flags in product((0,1), repeat=len(primes)):
        ps = [p for p,b in zip(primes,flags) if b]
        r = prod(ps)
        if r>z:
            continue
        # Suma sobre frecuencias primitivas, mediante sumas de Ramanujan.
        E = sum(prod(p-1 if (x-y)%p==0 else -1 for p in ps) for x in S for y in S)
        bound = len(S)**2 * prod(F(nu[p],p-nu[p]) for p in ps)
        check(E >= bound, "criba", z, centers, r, E, bound)
        energy += E
        cases += 1
    check(energy <= (z*z+13*length)*len(S), "gran criba", z, centers)
    return cases


def low_test(ps, residues, c, ds, start, size):
    P = [p for p in ps if (residues[p]-c)%p]
    t = sum((F(1,p) for p in P),F(0))
    def degree(x):
        return sum((x-residues[p])%p == 0 for p in P)
    norm = F(0)
    for p in P:
        # Distintos d llevan la clase a distintos residuos.
        values = [F(sum((c+d*z-residues[p])%p==0 for d in ds),len(ds))
                  for z in range(p)]
        check(sum(values)==1, "media", p)
        norm += sum((v-F(1,p))**2 for v in values)/p
    check(norm == t/len(ds)-sum(F(1,p*p) for p in P), "Parseval", c)
    E = sum((F(sum(degree(c+d*z) for d in ds),len(ds))-t)**2
            for z in range(start,start+size))
    check(E <= (max(ps)**2+13*size)*norm, "varianza", residues, c, ds)
    return E


def rows(n, qs, cs, ps, residues):
    # Segmento de cada fila. Conservamos solo las posiciones a distancia [n/6,2n/5].
    D = [sum((x-residues[p])%p==0 for p in ps) for x in range(n+1)]
    H = [0]*(n+1)
    pairs = 0
    for q,c in zip(qs,cs):
        seen = set()
        for d in range(1,n//q+1):
            x = c+d*q
            if n<=6*d*q and 5*d*q<=2*n and x<=n:
                H[x] += 1
                seen.add(x)
                pairs += D[x]
        check(seen == {x for x in range(1,n+1)
                       if (x-c)%q==0 and 6*(x-c)>=n and 5*(x-c)<=2*n},
              "posición original", q,c)
    W = sum(max(0,d+h-1) for d,h in zip(D[1:],H[1:]))
    B = sum(h**3 for h in H)
    check(pairs == sum(d*h for d,h in zip(D,H)), "pares")
    for K in (1,2,4,10):
        check(max(0,pairs-K*W)**2*K <= B*sum(d*d for d in D[1:]),
              "transferencia", n, K)
    for k in (1,2,3):
        left = sum(prod(h-i for i in range(k)) for h in H)
        right = 0
        for x in range(1,n+1):
            counts = [c for q,c in zip(qs,cs)
                      if (x-c)%q==0 and 6*(x-c)>=n and 5*(x-c)<=2*n]
            check(len(counts)==len(set(counts)), "centros repetidos", x)
            right += prod(len(counts)-i for i in range(k))
        check(left==right, "factorial", k)
    return pairs, max(H)


def interval_test():
    # I_i = [a,b] inside (0,T_i], length <= T_i/M.
    # Check the sharper estimate before replacing max(e) by lcm(e).
    cases = 0
    for M in (1,2,7):
        for Ts in ((17,), (19,29), (18,23,31)):
            k = len(Ts)
            for intervals in ([(T//3,T//3+T//M//2) for T in Ts],
                              [(T//2,T//2) for T in Ts]):
                for es in product((1,2,3,5,11,17,19,29,37,97), repeat=k):
                    counts = prod(b//e-(a-1)//e for (a,b),e in zip(intervals,es))
                    approx = prod(F(b-a,e) for (a,b),e in zip(intervals,es))
                    norm = prod(F(T,M) for T in Ts)
                    rhs = F((2*M)**k,prod(es))*min(1,F(max(es),min(Ts)))
                    check(abs(counts-approx) <= norm*rhs, "intervalo", M,Ts,intervals,es)
                    cases += 1
    return cases


def main():
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    total = check_prime(2,(0,2),bool(sys.argv[1:]))
    for p in (2,3,5,7):
        for k in (1,2,3):
            for cs in combinations(range(6),k):
                total += check_prime(p,cs)
    crt = 0
    for cs in ((0,), (0,1), (0,2), (0,2,4), (0,3,5), (1,5,7)):
        for ds in product((1,2,3,4,5,6),repeat=len(cs)):
            density_test(cs,ds)
            crt += 1
    s = sum(sieve_test(z,cs,l) for z in (5,9,13) for cs in ((0,),(1,3),(0,6,12))
            for l in (33,121,257))
    low = 0
    for a,b in product(range(5),range(7)):
        for c in (0,2,6):
            for ds in ((1,2),(1,2,3,4)):
                low_test((5,7),{5:a,7:b},c,ds,31,53)
                low += 1
    intervals = interval_test()
    tests = [rows(n,(37,41,43,47),cs,(5,7,11),{5:2,7:4,11:1})
             for n in (257,601,1201) for cs in ((0,0,1,1),(60,44,36,20),(71,63,59,51))]
    check(max(h for _,h in tests)>=3, "falta un cruce triple", tests)
    a,b,d,theta = F(7,10),F(17,20),F(1,25),F(9,10)
    margins = (3*a-2-d, theta*(1-b)-3*d, 1-b-d, F(1,5)-d)
    check(min(margins)>0, "márgenes", margins)
    print("márgenes", *(str(x) for x in margins), "decimales", *(float(x) for x in margins))
    print("CONTROL_OK locales",total,"CRT",crt,"criba",s,"varianza",low,"intervalos",intervals,"filas",tests)


if __name__ == "__main__":
    main()
