"""Control propio del revisor RC28: presupuesto de niveles de C-28 §2 con todas las franjas, aritmética exacta.
Comprueba para una malla de A en (1,12/7) y s en (0,S(A)) las condiciones del apartado 2 franja por franja,
incluidos los extremos de cada franja, y la forma exacta de S(A) y del salto en 5/3. Modo --plantado: usa c=1/2 en A>=5/3."""
from fractions import Fraction as F
import sys
def ok(t,*m):
    if not t: print("VIOLATION:",*m); raise SystemExit(10)
plant = "--plantado" in sys.argv
def run():
    tot=0
    As=[1+F(i,50) for i in range(1,36)]+[F(5,3)-F(1,1000),F(5,3),F(12,7)-F(1,1000)]
    for A in As:
        ok(1<A<F(12,7),"A",A)
        first = A<F(5,3) or plant
        c,ds=(F(1,2),F(2,5)) if first else (F(9,20),F(5,12))
        T=1-(1-c)*A
        S=F(1,2)-A/4 if A<F(5,3) else F(1,2)-11*A/40
        ok(T==2*S or plant,"T=2S",A)
        for fr in (F(1,10),F(1,2),F(99,100)):
            s=S*fr; H=(T+2*s)/2; H0=(2*s+H)/2
            d0=min((ds-1+1/A)/2,(T-H)/6)*F(99,100); xi=min(s,d0/2)*F(99,100)
            ok(d0>0 and 0<xi<s and 2*s<H0<H<T,"presupuesto",A,s)
            ok(H+A/2<=1-(T-H) and 1-(T-H)<1-xi,"potencias",A,s)
            B=A
            while B>1:
                lo=max(B-d0,F(1))
                delta=1-1/B+d0; theta=c-delta-d0
                cap=F(1,2) if delta<F(2,5) else F(9,20)   # Timofeev según Thorner
                ok(0<delta<F(5,12) and 0<theta<cap-delta,"Timofeev",A,B,delta,theta)
                for al in (lo,B):                          # extremos de la franja
                    ok(al*theta>H,"modulo",A,B,al)
                    ok(al*(1-delta)<=1-B*d0+0 and 1-B*d0<=1-xi,"intervalo",A,B,al)
                B-=d0; tot+=1
    # salto en 5/3: límites laterales
    ok(F(1,2)-F(5,3)/4==F(1,12) and F(1,2)-11*F(5,3)/40==F(1,24) and F(1,2)-11*F(12,7)/40==F(1,35),"salto")
    return tot
print("franjas",run()); print("CONTROL_REVISOR_OK")
