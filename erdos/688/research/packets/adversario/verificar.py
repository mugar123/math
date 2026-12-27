"""B-87. Aritmética entera o racional, incluida la prueba negativa."""
from fractions import Fraction as Q
from itertools import product, combinations
from sys import argv

def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)

def test(n, P, residues, slopes, shifts, negative=False):
    L = len(P)
    t = sum(Q(1,p) for p in P)
    X = range(n)
    rows = [set(p for p,a in zip(P,residues) if x%p==a) for x in X]
    w = sum(max(0,len(row)-1) for row in rows)
    cuts = {0,n}
    maps = []
    for d,b in zip(slopes,shifts):
        y = [(d*x+b)%n for x in X]
        check(len(set(y))==n, 'permutacion',n,d,b)
        cuts.update(x for x in range(1,n) if y[x]-y[x-1]!=d)
        maps.append(y)
    intervals = list(zip(sorted(cuts), sorted(cuts)[1:]))
    pairs=list(combinations(range(4),2))
    groups=[{p for j,p in enumerate(P) if mask>>j&1} for mask in range(1,2**L)]
    mass=lambda A: sum((Q(1,p) for p in A),Q(0))
    V=[[len(rows[y[x]]) for x in X] for y in maps]
    G=[[max(z-1,0) for z in v] for v in V]
    for l,h in intervals:
        I=range(l,h)
        H=h-l
        R=H*t/min(P)+L*L
        for i in range(4):
            wi=sum(G[i][x] for x in I)
            for A in groups:
                s=mass(A)
                D=[len(rows[maps[i][x]]&A) for x in I]
                F=[max(z-1,0) for z in D]
                check(abs(sum(z*z for z in F)-H*s*s)<=R+wi,'segundo momento',A)
                check(sum((t*z-s*G[i][x])**2 for x,z in zip(I,F)) <=
                      4*t*t*(R+wi),'alineacion',A)
        for i,j in pairs:
            di,dj=slopes[i],slopes[j]
            bi,bj=maps[i][l]-di*l,maps[j][l]-dj*l
            S={p for p,a in zip(P,residues)
               if ((a-bi)*dj-(a-bj)*di)%p==0}
            count=0
            diag=0
            for x in I:
                A,B=rows[maps[i][x]],rows[maps[j][x]]
                check(A&B==A&S,'compatibilidad',x,i,j)
                k=len(A&S)
                diag+=k
                count+=k*(k-1)
                if maps[i][x]!=maps[j][x]:
                    check(k<=(1 if negative else 2),'divisores',n,x,i,j,k,residues)
            wi=sum(G[i][x] for x in I)
            check(count<=2*wi+L*L and abs(count-H*mass(S)**2)<=R,'centro',S)
            check(abs(diag-H*mass(S))<=L,'diagonal',S)
            for A,B in product(groups,repeat=2):
                cr=sum(len(rows[maps[i][x]]&A)*len(rows[maps[j][x]]&B) for x in I)
                off=cr-sum(len(rows[maps[i][x]]&rows[maps[j][x]]&A&B) for x in I)
                check(abs(off-H*mass(A)*mass(B))<=R,'crt',A,B)
                cost=sum(len(rows[maps[i][x]]&A)*bool(rows[maps[j][x]]&B) for x in I)
                tail=sum(max(len(rows[maps[i][x]]&A)-1,0)*max(len(rows[maps[j][x]]&B)-1,0) for x in I)
                check(0<=cr-cost-tail<=sum(G[j][x] for x in I),'coste',A,B)
    M=len(intervals)
    r=n*t/min(P)+M*L*L
    diag=sum(len(rows[maps[0][x]]&rows[maps[1][x]]) for x in X)
    check(max(diag-M*L,0)**2<=n*(r+2*w+M*L*L),'Cauchy')
    sq=lambda v:sum(z*z for z in v)
    total=sq(map(sum,zip(*G)))
    dis=[sum((G[i][x]-G[j][x])**2 for x in X) for i,j in pairs]
    check(sum(dis)==4*sum(map(sq,G))-total,'identidad')
    check(sum(dis)<=20*max(dis[k] for k in (0,3,5)),'camino')
    check(n*total+sum(sum(z>0 for z in v) for v in V)**2<=n*sq(map(sum,zip(*V))),'union')
    return M

def pencil(q,d):
    # Multiplicación por 1+sqrt(d) en F_q^2. Se comprueba el orden proyectivo.
    X=list(product(range(q),repeat=2))
    T=lambda x:((x[0]+d*x[1])%q,(x[0]+x[1])%q)
    lines=[frozenset((i,0) for i in range(q))]
    for _ in range(q):
        lines.append(frozenset(map(T,lines[-1])))
    check(len(set(lines))==q+1 and frozenset(map(T,lines[-1]))==lines[0],'orden',q,d)
    A=lines[:q//3]
    check(len(A)*4>q and set.union(*map(set,lines))==set(X),'lapiz',q)
    check(all(len(a&b)==1 for a,b in combinations(lines,2)),'pares')
    shifted=A
    for j in (1,2,3):
        for _ in range((q+1)//3):
            shifted=[frozenset(map(T,a)) for a in shifted]
        check(all(len(a&b)==(q if j==3 and i==k else 1)
                  for i,a in enumerate(A) for k,b in enumerate(shifted)),'giro',q,j)
        if j<3:
            check(sum(len(a&frozenset().union(*shifted)) for a in A)==len(A),'coste',q,j)
    return len(A)

if __name__=='__main__':
    # x=0 y x+35 comparten dos etiquetas, con 35<n<125.
    m=test(101,(5,7),(0,0),(1,1,2,3),(0,35,3,4),'--self-test' in argv)
    cases=1
    for a in product(range(5),range(7)):
        for n in (41,101,121):
            m+=test(n,(5,7),a,(1,2,3,4),(0,0,0,0))
            cases+=1
    for n in (1009,10007):
        m+=test(n,(23,29),(12,17),(1,2,3,4),(0,19,3,40))
        cases+=1
    print('CONTROL_OK casos',cases,'intervalos',m,'lapiz',pencil(11,2))
