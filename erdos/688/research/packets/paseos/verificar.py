"""B-99. Pruebas enteras de discrepancias y recuentos de los dos órdenes."""
from itertools import product
from fractions import Fraction as F
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def discrepancy(f, r):
    # Máximo absoluto de las sumas sobre un intervalo, en cada clase.
    out = []
    for c in range(r):
        total = low = high = 0
        for i, v in enumerate(f):
            total += (r * (i % r == c) - 1) * v
            low, high = min(low, total), max(high, total)
        out.append(high - low)
    return out


def test(n, primes, residues, planted=False):
    Q = max(primes)
    check(Q*Q*2 <= n < min(primes)**3, "rango", n, primes)
    rows = {p: list(range(a, n+1, p)) for p, a in zip(primes, residues)}
    labels = [set() for _ in range(n+1)]
    for p, row in rows.items():
        for x in row:
            labels[x].add(p)
    g = [max(0, len(s)-1) for s in labels]
    W = sum(g)
    count = base = tilted = blocked = 0
    worst = F(0)
    for p, row in rows.items():
        L = len(row)
        d = (L-1).bit_length()+1
        rest = [r for r in primes if r != p]
        positions = {r: [i for i, x in enumerate(row) if r in labels[x]] for r in rest}
        G = [g[x] for x in row]
        blocked += sum(v > 0 for v in G)
        check(sum(v*v for v in G) <= sum(G)+len(rest)*(len(rest)-1), "momento", p)
        check(sum(G) == sum(map(len, positions.values())), "masa", p)
        data = []
        seen = set()
        for q in rest:
            for i in positions[q]:
                for j in positions[q]:
                    if i == j:
                        continue
                    for r in labels[row[i]] - {p, q}:
                        check((r, j-i) not in seen, "inyección", r, j-i)
                        seen.add((r, j-i))
                        data.append((i,j,q,r))
                        for k in positions[r]:
                            if k == i:
                                continue
                            u = j+k-i
                            x, y, z = row[i], row[j], row[k]
                            check((y-x)%(p*q)==0 and (z-x)%(p*r)==0, "pasos", x,y,z)
                            check(labels[x]&labels[y]=={p,q} and labels[x]&labels[z]=={p,r}, "supervivientes")
                            if 0 <= u < L:
                                count += 1
                                check(row[u] == y+z-x and not {q,r}&labels[row[u]], "orden", x,y,z)
                                check(not planted or G[u]>0, "cuarto choque obligatorio", n,p,q,r,x,y,z,row[u])
                                base += G[u] > 0
                                tilted += G[u]
        for f in (G, [int(v>0) for v in G], [v*((i%3)-1) for i,v in enumerate(G)]):
            squares = sum(v*v for v in f)
            disc = {r: discrepancy(f,r) for r in rest}
            sieve = sum(F(sum(v*v for v in disc[r]),r) for r in rest)
            check(sieve <= 2*d*d*(Q*Q+13*L)*squares, "criba", n,p)
            lhs = F()
            for i,j,q,r in data:
                m = len(positions[q])-1
                delta = disc[r][j%r]
                lhs += F(delta*delta, L**3*m)
                h = j-i
                J = range(max(0,h), min(L,L+h))
                complete = sum(f[u] for u in J if u%r==j%r)
                actual = sum(f[k+h] for k in positions[r] if k!=i and 0<=k+h<L)
                check(actual+f[j]==complete, "diagonal", i,j,q,r)
                check(abs(r*complete-sum(f[u] for u in J))<=delta, "intervalo")
                err = abs(F(actual,len(positions[r])-1)-F(sum(f[u] for u in J),L))
                check(err <= F(3*delta+3*r*abs(f[j]),L)+F(6*sum(map(abs,f))*r,L*L), "normalización")
            rhs = F(18*d*d*Q*(Q*Q+13*L)*squares,L**3)
            check(lhs<=rhs, "desigualdad", p,lhs,rhs)
            if rhs:
                worst = max(worst,lhs/rhs)
    check(blocked<=2*W, "pérdida", n)
    return count, base, tilted, worst


def main():
    if sys.argv[1:] == ["--self-test"]:
        test(339,(7,11,13),(1,1,1), True)
        raise SystemExit("no se detectó la mutación")
    check(len(sys.argv)==1,"uso")
    cases = count = base = tilted = 0
    worst = F()
    for n, ps, profiles in [
        (339,(7,11,13),product(range(1,8),range(1,12),range(1,14))),
        (1000,(11,13,17,19),product((1,2,11),(1,7,13),(1,6,17),(1,4,19))),
        (6000,(19,23,29,31,37,41,43,47,53),[(1,)*9, (2,1,4,2,6,7,1,8,2)])]:
        for a in profiles:
            c,b,t,w=test(n,ps,a)
            cases+=1
            count+=c
            base+=b
            tilted+=t
            worst=max(worst,w)
    check(0<base<count and tilted>=base,"muestra",count,base,tilted)
    for left,right,valid in [(369,370,True),(333,370,False),(369,375,False)]:
        check((3*left>1000 and 8*right<3000 and 5*right<2000)==valid,"exponentes",left,right)
    b = F(370,1000)
    check((3-8*b)/2 == F(20,1000) and (2-5*b)/2 == F(75,1000), "potencias",b)
    print("CONTROL_OK casos",cases,"válidos",count,"choques",base,"masa",tilted,
          "cociente máximo",worst,float(worst))


if __name__ == "__main__":
    main()
