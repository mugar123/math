"""Controles enteros de B-103. Sin dependencias externas."""
import sys
from itertools import combinations
from math import isqrt, comb, prod

N = 10**10
P0 = 4897
K = 416


def check(ok, case):
    if not ok:
        print("VIOLATION:", case)
        raise SystemExit(10)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def band(p):
    return prime(p) and N**369 < p**1000 <= (2**1000) * N**369


def shared(required):
    rs = [4903, 4909, 4919]
    labels = [4931,5923,4957,7919,5107,6323,5261,8819,5563,6089,5573,
              8291,5737,8431,6091,6619]
    pairs = list(zip(labels[::2], labels[1::2]))
    classes = {p: 1 for p in labels}
    classes.update({r: 2 for r in rs})
    check(len(classes) == 19 and all(map(band, classes)), "etiquetas")
    rows = {}
    for r in rs:
        rows[r] = {(p,q): 1+j*p*q for p,q in pairs
                   for j in range(1, K+1) if 1+j*p*q <= N and j*p*q % r == 1}
    common = set.intersection(*(set(row) for row in rows.values()))
    check(len(common) >= required, f"parejas comunes {len(common)} < {required}")
    ys = {y for row in rows.values() for y in row.values()}
    check(len(ys) == len(rs)*len(pairs), "destinos repetidos")
    unused = iter(p for p in range(P0+1, 2*P0+1) if p not in classes and band(p))
    for y in sorted(ys):
        for _ in range(len(labels)-3):
            p = next(unused)
            classes[p] = y % p
    for p in range(P0+1, 2*P0+3):
        if p not in classes and band(p):
            classes[p] = 0
    def degree(y):
        return sum(y % p == a for p,a in classes.items())
    check(degree(1) == len(labels) and min(map(degree,ys)) >= len(labels), "grados")
    ms = [sum(any(j*p*q % r == 1 for j in range(1, K+1) if j*p*q < N)
              for p,q in combinations(labels,2)) for r in rs]
    print("comunes", len(common), "destinos", len(ys), "grados", degree(1),
          min(map(degree,ys)), max(map(degree,ys)), "m positivos", ms)


def near():
    # Dos productos en la misma banda, con multiplicadores primos distintos.
    a,c = 6091*6763, 5711*7213
    data = [(2,3,5051,5437),(3,2,7069,8741),(3,2,7789,7933)]
    check(all(map(band,[6091,6763,5711,7213])), "anclas")
    values = []
    for d,f,r,s in data:
        check(prime(d) and prime(f) and d != f and band(r) and band(s), "factores")
        hs = [d*u-f*r*s for u in (a,c)]
        j,k = hs[::-1]
        b = prod(hs)*pow(d,-1,r) % r
        check(0 < min(hs) <= max(hs) <= K and j*a % r == k*c % r == b != 0
              and max(j*a,k*c) < N, "identidad con dos productos")
        values += [j*a, k*c]
    check(len(set(values)) == 2*len(data), "colisión entre módulos")
    print("diferencias", [v//(a if i%2==0 else c) for i,v in enumerate(values)])


def pruning():
    # Para cada grafo y cada vértice, comprobar el coste de borrar aristas.
    edges = list(combinations(range(5), 2))
    for mask in range(1 << len(edges)):
        graph = [e for i,e in enumerate(edges) if mask >> i & 1]
        degrees = [sum(v in e for e in graph) for v in range(5)]
        for cutoff in range(1,6):
            lost = sum(max(degrees[v] for v in e) >= cutoff for e in graph)
            check(lost <= sum(d for d in degrees if d >= cutoff), "poda de estrellas")
        for e in graph:
            left = sum(set(e).isdisjoint(f) for f in graph)
            check(left >= len(graph)-2*max(degrees), "prolongación")
    # Colisiones de sumas de cinco inversos.
    qs = [11,13,17,19,23,29,31,37,41,43]
    den = prod(qs)
    nums = [sum(den//q for q in t) for t in combinations(qs,5)]
    check(len(set(nums)) == comb(len(qs),5), "denominadores")
    for r in (47,53,59,61):
        for b in range(1,r):
            for k in (3,7,12,20):
                ds = [q for q in qs if min(b*pow(q,-1,r)%r, -b*pow(q,-1,r)%r) <= k]
                sums = [sum(den//q for q in t) for t in combinations(ds,5)]
                counts = [0]*r
                for z in sums:
                    counts[z%r] += 1
                check(sum(c*c for c in counts)*(10*k+1) >= len(sums)**2,
                      "Cauchy modular")
    print("grafos", 1 << len(edges), "sumas", len(nums))


def margins():
    check(P0**1000 <= N**369 < (P0+1)**1000 and K**1000 <= N**262 < (K+1)**1000,
          "potencias y partes enteras")
    # Millonésimas de exponente. Extremos de desigualdades afines en eta.
    u,k,h,d = 369000,262000,52400,52450
    for eta in (0,250):
        t = 53500-eta
        mass = k+3*t
        forced = 6*mass-5*u-12*t
        tests = dict(stars=5*d-k, loss=mass-(k+11*t-9*d),
                     matching=mass-u-d, separation=1000000-2*u-150000-2*t,
                     pool=2*h-104000, planted=t-49000-3000,
                     random=104000-2*eta-103000, bad=3000-2*eta,
                     seven=103000-(forced+mass-u), six=49000-forced,
                     auxiliary=u-k-2*t, auxiliary2=u-104000-3*t,
                     repeat=u-2*104000-2*t, fourier=k*2-u)
        for key,value in tests.items():
            if key == "auxiliary" and eta == 0:
                check(value == 0, "extremo abierto")
            else:
                check(value > 0, (key, value))
        check(5*h == k and forced == 48000-6*eta, "normalización")
        print("eta",eta/1e6,"seis",forced/1e6,"márgenes",
              {key:value/1e6 for key,value in tests.items()})


if __name__ == "__main__":
    shared(9 if "--self-test" in sys.argv else 8)
    near()
    pruning()
    margins()
    print("CONTROL_OK")
