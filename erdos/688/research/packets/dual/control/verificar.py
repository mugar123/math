"""Pruebas finitas de los pasos auxiliares de la revisión del sexto."""
from fractions import Fraction as F
from math import gcd,isqrt
from itertools import product
import json,sys

def exigir(condicion,caso,**datos):
    if not condicion:
        print("VIOLATION:",json.dumps({"caso":caso,**datos},sort_keys=True,default=str))
        raise SystemExit(10)

def ambiguedad():
    primos=[p for p in range(2,1002) if all(p%d for d in range(2,isqrt(p)+1))]
    for n in range(20,1002):
        b=(n+1)//2
        grandes=[p for p in primos if n//2<p<=n]
        exigir(len(grandes)>=2,"faltan_primos",n=n)
        vistos={m for p in primos if p<=n//2 for m in range(1+(b-1)%p,n+1,p)}
        for p,s in zip(grandes,(-1,1)):
            vistos.update(range(1+(b+s-1)%p,n+1,p))
        exigir(len(vistos)==n,"cobertura_con_pequenos",n=n)
    print("cobertura si se permiten los pequeños",n-19,"tamaños")

def engrosar(cortar):
    # Dos familias con idéntico tipo de llegada y distintos núcleos proyectados.
    delta=F(1,10000)
    ancho=F(1,500)
    C=F(sum(gcd(r,30)==1 for r in range(30)),30)
    exigir(2*delta*C/ancho<=F(1,30),"otra_forma")
    for t,v in product((F(11,60)-ancho/2,F(11,60)+ancho/2),
                       (F(1,5)-delta,F(1,5)+delta)):
        exigir(F(1,6)<t<F(1,2) and 0<v-t<v<F(1,4),"franja")
    # s es distancia al corte en unidades del semiancho del núcleo.
    for s in (F(1,2),F(1,100),F(99,100)):
        izquierda=C*(2-s)**2/8
        derecha=C*(1+s)/2
        bruto=izquierda+derecha
        exigir(bruto>C,"no_hay_exceso",s=s)
        factor=min(1,C/bruto) if cortar else 1
        carga=factor*izquierda+factor*derecha
        exigir(carga<=C,"exceso_tras_engrosar",s=s,carga=carga,capacidad=C)
        exigir(bruto-carga==max(bruto-C,0),"perdida",s=s)
    print("recorte de densidades",C,"en 3 cortes")

def reserva():
    n=0
    for K,c,p,q in product((F(1),F(113,100),F(7,6)),
                           (F(1,100),F(1,2),F(99,100),F(999999,1000000)),
                           (F(0),F(1,6),F(1,3)),(F(0),F(1,4),F(1,2))):
        for perdida in (F(0),(1-c)/4,(1-c)*F(499,1000)):
            masa=c*(p+q)
            beneficio=c*K-perdida
            restantes=c*K+c*F(5,6)-(masa+beneficio)
            disponibles=c*F(1,3)+F(1,2)-masa
            exigir(disponibles-restantes==(1-c)/2-perdida>0,"reserva",c=c,p=p,q=q)
            n+=1
    print("balances de reserva",n)

def main():
    ambiguedad()
    reserva()
    engrosar("--self-test" not in sys.argv)
    print("CONTROL_OK")

if __name__=="__main__":
    main()
