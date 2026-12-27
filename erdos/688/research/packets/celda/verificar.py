"""B-98. Controles exactos del transporte, del alisado y de los grupos."""
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt, gcd, lcm


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(a, b):
    return [p for p in range(a, b) if all(p % d for d in range(2, isqrt(p)+1))]


def transfer():
    cases = 0
    for n, (a, p, q) in product((39, 101, 1001), [(3, 5, 7)]):
        for ra, rp, rq in product(range(a), range(p), range(q)):
            row = list(range(1+(rp-1)%p, n+1, p))
            W = sum(max(0, (x%a == ra)+(x%p == rp)+(x%q == rq)-1)
                    for x in range(1, n+1))
            mismatch = sum(abs(q*(x%q == rq)-a*(x%a == ra)) for x in row)
            check(mismatch <= (a+q)*W, "transporte", n, ra, rp, rq)
            for J in (1, 3, 7):
                if J > len(row):
                    continue
                edges = list(range(0, len(row)-J+1, J)) + [len(row)]
                def loss(r, b):
                    return sum(abs(r*sum(x%r == b for x in row[i:k])-(k-i))
                               for i,k in zip(edges, edges[1:]))
                check(loss(q,rq) <= loss(a,ra)+mismatch, "celdas", edges)
                L = max(1, J//2)
                signal = [a*(x%a == ra)-1 for x in row]
                # La extensión periódica se calcula sobre la misma fila.
                smooth = [sum(a*((x+p*t)%a == ra)-1 for t in range(L)) for x in row]
                bound = sum(abs(y) for y in smooth)+2*L*(L-1)*len(edges[:-1])
                check(L*loss(a,ra) <= bound, "alisado", n, J)
                cases += 1
    return cases


def resonance(negative):
    n = 10**12
    Q = 2**19
    P = primes(350000, 350200)
    C = primes(Q, Q+30000)
    check(P and C and all(r**100 > n**37 and r*r < n for r in P+C), "primos")
    worst = F(0)
    count = 0
    for centered in (True, False):
        for p in P:
            first = p if centered else 1+(p//3-1)%p
            N = 1+(n-first)//p
            width = max(1, p*Q*Q//(100*n))
            groups = {}
            for q in C:
                r = 0 if centered else (q//7+11)%q
                j0 = ((r-first)*pow(p,-1,q))%q
                phase = 0 if centered else (100*j0)//Q
                key = ((q-Q)//width, phase)
                groups.setdefault(key, []).append((q,j0,r))
            for J in (Q//100, Q//250):
                for key, group in groups.items():
                    active = set()
                    for q,j0,r in group:
                        hits = list(range(j0,N,q))
                        check(abs(len(hits)*q-N) < q, "periodo", q)
                        for j in hits:
                            x = first+p*j
                            check(1 <= x <= n and x%q == r and (x-first)%p == 0,
                                  "acierto", p,q,j)
                            active.add(min(j//J,N//J-1))
                    size = len(active)*J+(N%J if N//J-1 in active else 0)
                    ratio = F(size,N)
                    check(ratio <= (0 if negative else F(1,10)),
                          "soporte", p,key,J,ratio)
                    worst = max(worst,ratio)
                    count += 1
    return count, worst


def auxiliary():
    cases = 0
    for z in (2, 5, 10, 25, 50):
        ps = primes(2,z+1)
        ds = [d for d in range(1,z+1) if all(d%(p*p) for p in ps)]
        mu = {d:(-1)**sum(d%p == 0 for p in ps) for d in ds}
        phi = {d:sum(gcd(k,d)==1 for k in range(1,d+1)) for d in ds}
        H = sum(F(1,phi[d]) for d in ds)
        y = {d:F(mu[d],phi[d])/H for d in ds}
        lam = {d:d*sum(mu[r//d]*y[r] for r in ds if r%d==0) for d in ds}
        check(lam[1]==1 and max(map(abs, lam.values()))<=z, "pesos", z)
        check(sum(lam[d]*lam[e]/lcm(d,e) for d in ds for e in ds)==1/H,
              "forma",z)
        for start in (0, 100, 10000, 10**8):
            length = 11*z+1
            total = sum(lam[d]*lam[e]*((start+length)//lcm(d,e)-start//lcm(d,e))
                        for d in ds for e in ds)
            check(len(primes(max(z+1,start+1),start+length+1)) <= total
                  and abs(total-length/H)<=z**4, "criba", z,start)
            cases += 1
    for q in primes(3,60):
        for L in (1,2,q-1,q,q+1,3*q+2,10001):
            r = L%q
            counts = [(L+q-1-j)//q for j in range(q)]
            energy = sum((q*k-L)**2 for k in counts)
            check(energy == q*r*(q-r) and energy<=q*q*L, "energia",q,L)
            cases += 1
    return cases


def main():
    count, worst = resonance("--self-test" in sys.argv)
    cases = transfer()
    print("CONTROL_OK", "grupos", count, "maximo", worst, float(worst),
          "margen", float(F(1,10)-worst), "transporte", cases, "auxiliares", auxiliary())


if __name__ == "__main__":
    main()
