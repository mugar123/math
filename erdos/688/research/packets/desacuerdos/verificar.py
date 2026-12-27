"""Prueba finita de B-83. Todas las desigualdades usan racionales."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import sys

def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)

def profile(n, primes, residues):
    rows = {p: set(range(a or p, n+1, p)) for p,a in zip(primes,residues)}
    hits = [[] for _ in range(n)]
    for p,row in rows.items():
        for x in row:
            hits[x-1].append(p)
    return rows, hits, Q(sum(abs(len(u)-1) for u in hits),n)

def trial(n, L, B, f, g, plant=False):
    P = L+B
    F,G = [profile(n,P,v) for v in (f,g)]
    R = Q(len(L)**2,n)+sum(Q(1,p*p) for p in L)
    t = sum(Q(1,p) for p in L)
    d = Q(len(L),n)
    delta = max(Q(n//(p*q)+1,n//p) for p in L for q in B)
    b = Q(sum(len(G[0][q]) for q in B),n)
    arcs = []
    direct = []
    stars = {p:[] for p in L}
    for u,v in zip(F[1],G[1]):
        if len(u)==len(v)==1 and u!=v:
            p,q = u[0],v[0]
            arcs.append((p,q))
            if q in B:
                if p in B:
                    direct.append((q,p))
                else:
                    stars[p].append(q)
    edges = [(q,p,Q(1,n)) for q,p in direct]
    diag = Q(0)
    for p,qs in stars.items():
        m = len(F[0][p])
        for q in qs:
            for r in qs:
                if r==q:
                    diag += Q(1,n*m)
                else:
                    edges.append((q,r,Q(1,n*m)))
            edges.append((q,None,Q(m-len(qs),n*m)))
    W = sum((w for q,r,w in edges),Q(0))
    check(diag<=delta*b and W>=b-F[2]-2*G[2]-delta*b, "masa",n,W,diag)
    choices = list(product(*[range(p) for p in L]))
    cube = {}
    cuts = {}
    total = Q(0)
    count = 0
    for bits in product(range(2),repeat=len(B)):
        S = {q for q,i in zip(B,bits) if i}
        hi = tuple((g if q in S else f)[P.index(q)] for q in B)
        s = Q(sum(len(G[0][q]) for q in S),n)
        C = sum((w for q,r,w in edges if q in S and r not in S),Q(0))
        total += C
        cuts[bits] = min(Q(sum((p in T)!=(q in T) for p,q in arcs),n)
                         for mask in product(range(2),repeat=len(L))
                         for T in [S|{p for p,i in zip(L,mask) if i}])
        best = None
        for lo in choices:
            H = profile(n,P,lo+hi)
            e = 2*F[2]+G[2]+H[2]
            check(C<=t*s+2*e+R+d, "corte",n,f,g,lo,bits,C)
            A0 = [p for p in L if F[0][p]!=H[0][p]]
            a0 = sum((Q(1,p) for p in A0),Q(0))
            unused = sum(len(F[0][p])-sum(q in S for q in stars[p]) for p in A0)
            X0 = len(set().union(*(F[0][p] for p in A0)) &
                     set().union(*(H[0][p] for p in A0)))
            check(Q(unused-X0,n)<=e,"filas",n,lo,bits)
            check((1-t)*a0<=s+e+R+d,"masa baja",n,lo,bits)
            for J in (F,G):
                A = [p for p in L if J[0][p]!=H[0][p]]
                a = sum((Q(1,p) for p in A),Q(0))
                X = Q(len(set().union(*(J[0][p] for p in A)) &
                          set().union(*(H[0][p] for p in A))),n)
                check(X<=a*a+R,"CRT",n,A,X)
                if a<t:
                    z = a/(t-a)
                    check(X<=2*R+(J[2]+H[2])/2+2*((1+z)**2*R+2*z*(J[2]+H[2])),
                          "ancla",n,A,X)
            if best is None or H[2]<best[2]:
                best = H
            count += 1
        cube[bits] = best
    for bits,H in cube.items():
        K = cube[tuple(1-i for i in bits)]
        E = F[2]+G[2]+H[2]+K[2]
        cross = 0
        for J in (F,G):
            for I in (H,K):
                A = [p for p in L if J[0][p]!=I[0][p]]
                cross += len(set().union(*(J[0][p] for p in A)) &
                             set().union(*(I[0][p] for p in A)))
        # Opciones ausentes con multiplicidad.
        missing = 0
        for p in L:
            for row in (F[0][p],G[0][p]):
                c = sum(J[0][p]==row for J in (F,G))
                h = sum(J[0][p]==row for J in (H,K))
                missing += Q(max(c-h,0)*len(row),c)
        check(missing/n<=3*E+Q(cross,n),"ausencias",n,bits,missing)
        check(cuts[bits]<=H[2]+3*missing/n,"proyección",n,bits)
        check(H[2]+K[2]<=2*cuts[bits]+5*(F[2]+G[2]),"extensión",n,bits)
    avg = total/len(cube)
    rhs = W/4
    if plant:
        rhs = W
    check(avg>=rhs,"media del corte",n,avg,rhs)
    return count, W, avg

def main():
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    plant = bool(sys.argv[1:])
    count = 0
    for n in (47,49,61,97,121,127,241,509):
        L = (5,7) if n>=49 else (3,5)
        B = (23,29,31)
        for k in range(3):
            f = tuple((k*k+3*i)%p for i,p in enumerate(L+B))
            g = tuple((x+1+k*i)%p for i,(p,x) in enumerate(zip(L+B,f)))
            m,W,avg = trial(n,L,B,f,g,plant)
            count += m
    # Serie de log 2, términos positivos de 2 atanh(1/3).
    lower = sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(3))
    check(lower>Q(69,100),"log 2",lower)
    print("CONTROL_OK",count,"extensiones, último peso",W,"corte medio",avg,
          "margen de la media",float(avg-W/4))
if __name__=="__main__":
    main()
