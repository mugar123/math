"""Controles independientes del revisor R116 (aritmética exacta, sin assert)."""
import random, sys, itertools
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

def isprime(x):
    if x<2: return False
    i=2
    while i*i<=x:
        if x%i==0: return False
        i+=1
    return True

def fail(*a):
    print("FALLO",*a); sys.exit(1)

def I_brute(n,H):
    P=[p for p in range(n//2+1,n+1) if isprime(p)]
    opts=[sorted({h%p for h in H}) for p in P]
    best=0
    for ch in itertools.product(*opts):
        c=sum(1 for h in H if any(h%p==a for p,a in zip(P,ch)))
        best=max(best,c)
    return best

def nu(n,H):
    P=set(p for p in range(n//2+1,n+1) if isprime(p))
    E=[(x,y,y-x) for x,y in itertools.combinations(sorted(H),2) if y-x in P]
    best=0
    def rec(i,usedv,usedc,s):
        nonlocal best
        best=max(best,s)
        if s+(len(E)-i)<=best: return
        for j in range(i,len(E)):
            x,y,c=E[j]
            if x in usedv or y in usedv or c in usedc: continue
            rec(j+1,usedv|{x,y},usedc|{c},s+1)
    rec(0,frozenset(),frozenset(),0)
    return best

def F_lp(n,H):
    P=[p for p in range(n//2+1,n+1) if isprime(p)]
    var=[(p,a) for p in P for a in sorted({h%p for h in H})]
    nv=len(var); nh=len(H); Hl=sorted(H)
    # variables: w (nv), z (nh); max sum z, z<=1, z_x<=sum w hitting x, sum_a w_pa<=1
    c=np.r_[np.zeros(nv),-np.ones(nh)]
    A=[];b=[]
    for i,x in enumerate(Hl):
        row=np.zeros(nv+nh); row[nv+i]=1
        for j,(p,a) in enumerate(var):
            if x%p==a: row[j]=-1
        A.append(row);b.append(0)
    for p in P:
        row=np.zeros(nv+nh)
        for j,(q,a) in enumerate(var):
            if q==p: row[j]=1
        A.append(row);b.append(1)
    r=linprog(c,A_ub=np.array(A),b_ub=b,bounds=[(0,None)]*nv+[(0,1)]*nh,method="highs")
    return -r.fun

planted = "--plantado" in sys.argv
random.seed(116)
# (a) fórmula (2) en casos pequeños
cnt=0
for n in range(8,27):
    pts=list(range(1,n+1))
    for _ in range(25):
        H=set(random.sample(pts,random.randint(1,min(n,9))))
        m=sum(isprime(p) for p in range(n//2+1,n+1))
        lhs=I_brute(n,H); rhs=min(len(H),m+nu(n,H))
        if planted: rhs+=1
        if lhs!=rhs: fail("formula (2)",n,sorted(H),lhs,rhs)
        cnt+=1
print("formula (2) comprobada en",cnt,"casos")
# (b) bloque a escala pequeña: dos 4-ciclos con mismo p, sin aristas extra, más aislados; I y F exactos
found=0
for n in range(100,420,2):
    P=[p for p in range(n//2+1,n+1) if isprime(p)]; Ps=set(P); m=len(P)
    for p in P:
        hs=[h for h in range(1,n) if p-h in Ps and p-2*h in Ps]
        for h1,h2 in itertools.combinations(hs,2):
            if len({h1,2*h1,h2,2*h2})<4: continue
            for x1 in range(1,n//2):
                for x2 in range(x1+1,n//2):
                    C=[x1,x1+h1,x1+p-h1,x1+p,x2,x2+h2,x2+p-h2,x2+p]
                    if len(set(C))<8 or max(C)>n: continue
                    if any((y-x) in Ps for x,y in itertools.combinations(sorted(C),2)
                           if not ({x,y}<=set(C[:4]) or {x,y}<=set(C[4:]))): continue
                    # aislados: puntos sin diferencia en P con nadie
                    iso=[z for z in range(1,n+1) if z not in C and all(abs(z-w) not in Ps for w in C)]
                    iso2=[]
                    for z in iso:
                        if all(abs(z-w) not in Ps for w in iso2): iso2.append(z)
                    if len(iso2)<m-4: continue
                    H=set(C)|set(iso2[:m-4])
                    I=min(len(H),m+nu(n,H))  # vía (2), comprobada en (a)
                    F=F_lp(n,H)
                    if planted: F-=1
                    if not(len(H)==m+4 and I==m+3 and abs(F-(m+4))<1e-7): fail("bloque",n,p,h1,h2,I,F)
                    print("bloque n",n,"p",p,"h",h1,h2,"m",m,"|H|",len(H),"I",I,"F",round(F,9))
                    found+=1; break
                if found: break
            if found: break
        if found: break
    if found>=1: break
if not found: print("sin bloque pequeño (no concluyente)")
print("CONTROL_REVISOR_OK")
