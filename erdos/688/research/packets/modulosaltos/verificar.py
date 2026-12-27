"""C-29. Cotas de soporte, separación de dos grupos, clases reales y costes."""
from fractions import Fraction as F
from itertools import product,combinations
from math import prod, comb
import sys

def need(ok,*parts):
    if not ok:
        print("VIOLATION:",*parts)
        raise SystemExit(10)

def margins(bad):
    count=0
    for A in [F(12,7),F(7,4),F(9,5),F(181,100),F(20,11)-F(1,100000)]:
        T=1-11*A/20
        for frac in [F(1,10),F(7,8),F(99,100),F(999999,1000000)]:
            s=T*frac/2
            H=(2*s+T)/2
            H0=(2*s+H)/2
            eps=(T-H)/(1 if bad else 9)
            xi=min(eps,s,F(1,10000))/2
            need(0<2*s<H0<H<T,"orden",A,s)
            need(H+A*(F(11,20)+eps)<1-xi,"margen",A,s,H,eps)
            need(A*F(53,100)<1-xi,"longitud",A,s)
            need(H+A/2<1-xi,"potencias",A,s)
            count+=1
    need((1-F(11,20)*F(7,4))/2==F(3,160),"ejemplo")
    return count

def subset(ps):
    return [s for j in range(len(ps)+1) for s in combinations(ps,j)]

def conditional(bad):
    lo=(3,5,7)
    hi=(11,13)
    # Población deliberadamente no uniforme en los módulos pequeños.
    rows=[]
    for r in product(*(range(1,p) for p in lo+hi)):
        w=1+(r[0]==1)*6+2*(r[1]==2)+4*(r[2]==3)
        rows.append((dict(zip(lo+hi,r)),w))
    def moment(js):
        return sum(w for r,w in rows if all(r[j]==1 for j in js))
    m={J:moment(J) for J in subset(lo+hi)}
    def avg(J):return F(1,prod(j-1 for j in J))
    seen=set()
    for I,J in product(subset(lo),subset(hi)):
        need(prod(I+J) not in seen,"módulo duplicado",I,J)
        seen.add(prod(I+J))
        main=m[()]*avg(I) if bad else m[I]
        need(m[I+J]==main*avg(J),"población de referencia",I,J)
    need(m[(3,)]!=m[()]*avg((3,)),"sesgo ausente")
    # U = Bonferroni de orden dos, F = Bonferroni de orden uno.
    c=lambda I:(-1)**len(I) if len(I)<=2 else 0
    d=lambda J:(-1)**len(J) if len(J)<=1 else 0
    left=sum(m[I+J]*c(I)*d(J) for I,J in product(subset(lo),subset(hi)))
    main=sum(m[I]*c(I) for I in subset(lo))*sum(avg(J)*d(J) for J in subset(hi))
    need(left==main,"suma condicionada",left,main)
    return len(rows),len(seen),left

def cost(bad):
    count=0
    for u,v in product(range(16),repeat=2):
        U=1-u+comb(u,2)
        F1=1-v
        I0,I1=int(u==0),int(v==0)
        price=U-I0
        need(U>=I0 and F1<=I1 and 0<=price<=comb(u,3),"truncación",u,v)
        need(U*F1-(0 if bad else price)<=I0*I1,"coste del mayorante",u,v)
        count+=1
    return count

if __name__=="__main__":
    opt=sys.argv[1:]
    need(opt in ([],["--self-test"],["--poblacion"],["--coste"]),"argumentos")
    print("niveles",margins("--self-test" in opt))
    print("separación",conditional("--poblacion" in opt))
    print("costes",cost("--coste" in opt))
    print("CONTROL_OK")

