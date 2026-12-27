"""B-58. Controles exactos y deterministas, sin dependencias externas."""
import sys
from itertools import product, combinations
from math import gcd
from collections import Counter
from fractions import Fraction as F


def check(ok, case):
    if not ok:
        print("VIOLATION:", case)
        raise SystemExit(10)


def budgets():
    # Milésimas de exponente. Pérdidas relativas a n salvo las indicadas.
    u,v,m,t,e,g = 369,370,250,3,1,1
    w = 2*(v-m)
    d,l,b = 255,134,20
    ds,ls,c = 135,16,14
    T = 1000-2*v-t
    margins = dict(
        sample_collision=1000-3*v+u-m,
        full_degree=1000-2*v-t-d,
        full_pair=1000-3*v-t-l+d-e,
        full_triple=1000-4*v-t-b+2*d-e,
        sample_degree=1000-w-v-m-t-ds,
        sample_pair=1000-w-v-2*m-t-ls+ds-e,
        sample_qs=1000-w-2*v-t-c,
        grid2=1000+T-3*v-t-l-6*g,
        grid3=1000+2*T-4*v-t-b-8*g,
        inject=T-3*g,
        rank=2*u-(v+g+1000-t-2*u),
        scaled= u-(1000-t-2*u),
        tripleCRT=3*u-1000)
    for name,value in margins.items():
        check(value > 0, (name,value))
    check(w+2*v+20 == 1000, "global qs, ahorro logarítmico")
    print("márgenes", " ".join(f"{k}={a/1000:.3f}" for k,a in margins.items()))


def array(k):
    return [(i,j,(i+j)%k,(i+2*j)%k) for i,j in product(range(k),repeat=2)]


def projections(k):
    rows = array(k)
    for i,j in combinations(range(4),2):
        pairs = {(r[i],r[j]) for r in rows}
        check(len(pairs)==k*k, f"orden {k}, columnas {i},{j}, parejas {len(pairs)}/{k*k}")


def alignment():
    # Se enumeran todas las clases, 2 primos por cada una de las dos familias.
    ps = 2,3,5,7
    a,b = (sum((F(1,p) for p in side),F()) for side in (ps[:2],ps[2:]))
    lam = a/b
    for res in product(*(range(p) for p in ps)):
        loss = err = 0
        for x in range(1,212):
            hits = [x%p == r for p,r in zip(ps,res)]
            A,B = sum(hits[:2]),sum(hits[2:])
            loss += max(A+B-1,0)
            err += (max(A-1,0)-lam*max(B-1,0))**2
            if x in (11,29,100,211):
                check(err <= (1+lam)**2*len(ps)**2 + 2*lam*loss, (res,x))


def prune(edges, degree, L, K):
    # Una sola arista por paso. Grafo sobre dos partes de tamaño tres.
    es=set(edges)
    charges=Counter()
    while es:
        for i,j in sorted(es):
            for side in (0,1):
                pairs = es if side==0 else {(b,a) for a,b in es}
                p,r = (i,j) if side==0 else (j,i)
                N = {b for a,b in pairs if a==p}
                if len(N)<degree:
                    charges[side,p,0]+=1
                    break
                bad = []
                for size,cut in ((2,L),(3,K)):
                    bad = [tuple(sorted((r,)+extra)) for extra in combinations(N-{r},size-1)
                           if sum(all((a,y) in pairs for y in (r,)+extra)
                                  for a in range(3)) < cut]
                    if bad:
                        for ys in bad:
                            charges[side,ys,size]+=1
                        break
                if bad:
                    break
            else:
                continue
            es.remove((i,j))
            break
        else:
            break
    for key,count in charges.items():
        check(count < (degree,None,L,K)[key[-1]], (edges,key,count))
    for side in (0,1):
        pairs = es if side==0 else {(b,a) for a,b in es}
        neigh=[{b for a,b in pairs if a==p} for p in range(3)]
        for N in neigh:
            check(not N or len(N)>=degree, ("degree",N))
            for size,cut in ((2,L),(3,K)):
                for ys in combinations(N,size):
                    check(sum(set(ys)<=M for M in neigh)>=cut, (es,ys))


def grids():
    # Preimágenes de dos y tres posiciones bajo (origen,h,k).
    for T,N in ((24,2),(49,3),(81,3)):
        indices=list(product(range(N), repeat=2))
        H=T//(4*N)
        pars=[(a,h,k) for a in range(T//2) for h,k in product(range(1,H+1),repeat=2)
              if gcd(h,k)==1 and min(h,k)>=N]
        check(pars, (T,N))
        for a,h,k in pars:
            check(len({a+i*h+j*k for i,j in indices})==N*N,(a,h,k))
        for count in (2,3):
            for pts in combinations(indices,count):
                if count==3:
                    (x,y),(i,j),(u,v)=pts
                    if (i-x)*(v-y)==(u-x)*(j-y):
                        continue
                hist=Counter(tuple(a+i*h+j*k for i,j in pts) for a,h,k in pars)
                check(max(hist.values()) <= (H if count==2 else 1), (pts,T))


def directions():
    # Soluciones pequeñas de las dos congruencias, para pasos coprimos.
    tested=rich=0
    for r0,r1,r2 in ((11,13,17),(17,19,23),(23,29,31)):
        for h,k in product(range(1,10),repeat=2):
            if h==k or gcd(h,k)!=1:
                continue
            sols=[(a,D) for a in range(-5,6) if a for D in range(-20,21) if D
                  if (r0*a+D*h)%r1==0 and (r0*a+D*k)%r2==0]
            tested+=1
            if sols:
                rich+=len(sols)>=4
                a,D=sols[0]
                z=gcd(a,D)
                A,B=a//z,D//z
                check((r0*A+B*h)%r1==(r0*A+B*k)%r2==0,("primitive",sols))
                for c,d in sols:
                    check(c*B==A*d,(sols,c,d))
                check(len(sols)*abs(A)<=10 and len(sols)*abs(B)<=40,("compression",sols))
    check(rich>0, "ninguna familia de cuatro soluciones")
    print("direcciones", tested, "con al menos cuatro soluciones", rich)



def crossings():
    p,q,A,B,x0=19,23,1,2,100000
    C=B*x0-p*q*11*A
    for U,V in product(product((-3,-1,1,3),repeat=2),repeat=2):
        for r,i in zip((11,13,17),(0,1,3)):
            x=x0+p*q*i
            f=11*A+B*i
            seen=set()
            for (P,H),(Q,J) in product(zip((29,31),U),zip((37,41),V)):
                t,u=(P*H-p)//B,(Q*J-q)//B
                y=x+q*t*f
                w=x+p*u*f
                z=x+(q*t+p*u+B*t*u)*f
                check((z-y)%P==(z-w)%Q==(z-x)%r==0,("cruce",z,P,Q,r))
                check(B*z-C==P*H*Q*J*f and z not in seen,("centro",z))
                seen.add(z)

if __name__=="__main__":
    if sys.argv[1:]==["--self-test"]:
        projections(4)
        raise SystemExit(3)
    if sys.argv[1:]:
        raise SystemExit(2)
    for k in range(1,52,2):
        projections(k)
    budgets()
    alignment()
    for mask in range(512):
        edges={(i//3,i%3) for i in range(9) if mask>>i&1}
        for pars in ((2,2,2),(1,3,2),(2,2,3)):
            prune(edges,*pars)
    grids()
    directions()
    crossings()
    print("CONTROL_OK")
