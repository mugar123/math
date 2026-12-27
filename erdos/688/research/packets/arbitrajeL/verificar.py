"""Arbitraje de CRIBA. Solo enteros y racionales en las decisiones."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import hashlib,json,sys

def require(test,caso,**data):
    if not test:
        print("VIOLATION:",json.dumps({"caso":caso,**data},sort_keys=True,default=str))
        raise SystemExit(10)

def log_pos(x,N=24):
    """Cotas por ambos lados para x racional >= 1."""
    require(x>=1 and type(x)==Q,"dominio_log")
    t=(x-1)/(x+1)
    s=sum(2*t**(2*i+1)/(2*i+1) for i in range(N))
    return s,s+2*t**(2*N+1)/((2*N+1)*(1-t*t))

def umbrales():
    r=Q(13,100)
    z=Q(999,1000)
    a=1-Q(18,25)/z
    # Dos términos de atanh y seis de 1/(1-v).
    I=sum(2*a**(2*i+j+2)/((2*i+1)*(2*i+j+2)) for i in range(2) for j in range(6))
    require(I>Q("0.0977"),"triangulo")
    # Integración de los términos (1-z+(2/3)zy)^k contra z(1-y).
    # Mediante binomio en 1-z(1-2y/3) y momentos del factor en y.
    from math import comb
    S=Q()
    for k in range(18):
        term=Q()
        for j in range(k+1):
            Y=sum(comb(j,h)*Q(-2,3)**h/((h+1)*(h+2)) for h in range(j+1))
            term+=(-1)**j*comb(k,j)*Y/(j+2)
        otro=sum(Q(2,3)**j/(j+2) for j in range(k+1))/((k+1)*(k+2))
        require(term==otro,"coeficiente",k=k)
        S+=(4*r)**k*term
    T=Q(128,27)*r*r*(S+(4*r)**18/(4*(1-4*r)))
    require(T<Q("0.027348"),"integral_C")
    L=log_pos(Q(33,25))[0]
    A=log_pos(Q(25,9))[1]-1
    print("I inferior",I,float(I),"T superior",T,float(T))
    numeros={"I":str(I),"T":str(T)}
    def mostrar(nombre,cota,limite):
        # Redondeo hacia abajo a ocho decimales antes de la comparación.
        bajo=int(cota*10**8//1)
        inferior=Q(bajo,10**8)
        require(inferior>Q(limite),nombre,inferior=inferior,objetivo=limite)
        numeros[nombre]=f"{bajo//10**8},{bajo%10**8:08d}"
        print(nombre,inferior,float(inferior),"margen",float(inferior-Q(limite)))
    mostrar("C",(L-Q(1,20000)-T)/2,"0.1251")
    mostrar("D",L*(1-2*log_pos(Q(25,19))[1]),"0.12524")
    for nombre,beta,k,meta in [
            ("ciclo8",Q(8,25),1,"0.0006"),("ciclo6",Q(6,25),1,"0.022"),
            ("nucleo3",Q(6,25),2,"0.0007"),("nucleo4",Q(1,8),3,"0.0066"),
            ("nucleo5",Q(1,20),4,"0.001")]:
        factor=1-2*log_pos(1/(1-beta))[1]
        require(factor>0,"signo")
        mostrar(nombre,I*factor-k*A,meta)
    return numeros

def grafos():
    total=0
    for d in range(1,7):
        pares=list(combinations(range(d),2))
        for mask in range(1<<len(pares)):
            grafo=[0]*d
            for j,(a,b) in enumerate(pares):
                if mask>>j&1:
                    grafo[a]|=1<<b
                    grafo[b]|=1<<a
            E=mask.bit_count()
            # Rango por una base de la imagen de la incidencia en F2.
            base={}
            for j,(a,b) in enumerate(pares):
                if mask>>j&1:
                    v=(1<<a)|(1<<b)
                    while v and v.bit_length() in base:
                        v^=base[v.bit_length()]
                    if v:
                        base[v.bit_length()]=v
            require(E-len(base)>=E-(d-1),"rango",d=d,mask=mask)
            for k in (1,2,3,4):
                vivos=(1<<d)-1
                while vivos:
                    nuevos=sum(1<<j for j in range(d) if vivos>>j&1 and
                               (vivos&grafo[j]).bit_count()>k)
                    if nuevos==vivos:
                        break
                    vivos=nuevos
                resto=sum((vivos&grafo[j]).bit_count() for j in range(d) if vivos>>j&1)//2
                require(resto>=E-k*(d-1),"poda",d=d,mask=mask,k=k)
            total+=1
    print("grafos no vacíos de vértices",total)

def pesos(L,C,qs,m,truncar):
    # x=1, d=1, a=1−m·producto. Todas las clases son las de a.
    R=prod(qs)
    a=1-m*R
    require(len(set(qs))==3 and all(q>=2 and all(q%d for d in range(2,isqrt(q)+1))
                                 for q in qs),"primos")
    require(all(q**4>L**3 and q**100<=L**99 for q in qs),"franja")
    require((L-a)**50<=C**50*L**119,"altura")
    require(m==1 and all((1-a)%q==0 for q in qs),"triple")
    factor=min(Q(C,m),Q(1)) if truncar else Q(C,m)
    # Cuando t=−log(factor)/log L todos los pesos son positivos si
    # q^300 < L^251 factor^200. La suma es ≥1 sii R^50 ≤ L^119 factor^50.
    require(factor**100*L**13>1 and all(q**300<L**251*factor**200 for q in qs),
            "pesos_positivos")
    require(R**50<=L**119*factor**50,"suma_pesos_menor_que_uno",L=L,C=C,a=a,qs=qs,m=m,factor=factor)
    print("triple",qs,"a",a,"factor",factor)

def main():
    numeros=umbrales()
    grafos()
    pesos(10**6,2,[60013,60017,60029],1,"--self-test" in sys.argv)
    if "--emitir" in sys.argv:
        Path(__file__).with_name("constants.json").write_text(json.dumps({
            "script":"verificar.py","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "constants":numeros},indent=2)+"\n")
    print("CONTROL_OK")

if __name__=="__main__":
    main()
