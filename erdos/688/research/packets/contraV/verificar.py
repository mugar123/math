"""Contrastes finitos de la obstrucción estadística a una violación de V'."""
from itertools import product, combinations
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import hashlib,json,sys

def require(test,caso,**data):
    if not test:
        print("VIOLATION:",json.dumps({"caso":caso,**data},sort_keys=True,default=str))
        raise SystemExit(10)

def exponentes():
    u,v=Q(369,1000),Q(370,1000)
    h=(3*v-1)/2
    gamma=1-3*u
    cota_K=Q(1,20)
    grado=32
    potencia=2*v+(grado+1)*(h+cota_K/4)+grado*gamma
    require(2*v<1<3*u and 2*u+v>1,"escala")
    require(potencia<0,"estrella")
    require(Q(8*3,64)<=Q(1,2) and 2*v-64*2*Q(1,2)<0,"emparejamiento")
    print("exponente de estrella",potencia,float(potencia))
    return {"potencia":str(potencia),"gamma":str(gamma),"grado":str(grado)}

def aristas():
    casos=0
    for m in (1,2,3,4):
        pares=list(product(range(m),repeat=2))
        for mask in range(1<<len(pares)):
            izq=[0]*m
            der=[0]*m
            S=T=matching=0
            for j,(p,r) in enumerate(pares):
                if mask>>j&1:
                    izq[p]+=1
                    der[r]+=1
                    if not (S>>p&1 or T>>r&1):
                        S|=1<<p
                        T|=1<<r
                        matching+=1
            g=max(izq+der)
            require(mask.bit_count()<=(2*g-1)*matching,"cota_emparejamiento",m=m,mask=mask)
            casos+=1
    print("grafos bipartitos",casos)

def ensayo(mutacion):
    # Ejemplo auxiliar de la consulta, sin imponer los exponentes asintóticos.
    n=920
    P,R,q=16,22,31
    I,J=(17,19),(23,29)
    vertices=I+J
    pares=list(product(I,J))
    huecos=Q((1 if mutacion else 2)*n,P*R*q)
    require(min(I)>P and min(J)>R and max(vertices)*q<n<min(I)*min(J)*q,"dominio")
    N=prod(vertices)
    for b in range(q):
        ys=list(range(b or q,n+1,q))
        eventos={}
        for p,r in pares:
            relaciones={(x%p,x%r) for x in ys}
            eventos[p,r]=relaciones
            for lado,hijo in ((0,r),(1,p)):
                for valor in range(p if lado==0 else r):
                    favorables=sum(z[lado]==valor for z in relaciones)
                    require(Q(favorables,hijo)<=huecos,"condicional_hijo",p=p,r=r,q=q,b=b,
                            padre=valor,hijo=hijo,real=Q(favorables,hijo),limite=huecos)
        # Recuento de asignaciones a todos los vértices extendiendo los extremos de una arista.
        for largo in range(1,4):
            for F in combinations(pares,largo):
                parciales=[{}]
                usados=set()
                for p,r in F:
                    usados.update((p,r))
                    parciales=[{**a,p:i,r:j} for a in parciales for i,j in eventos[p,r]
                              if a.get(p,i)==i and a.get(r,j)==j]
                buenos=len(parciales)*prod(z for z in vertices if z not in usados)
                require(Q(buenos,N)<=huecos**largo,"bosque",F=F,b=b)
    print("residuos por consulta",N,"consultas",q,"bosques",q*14)
    # Si todos comparten el centro, cuatro aristas pueden corresponder al mismo sitio.
    filas=[set(range(1,n+1,p*r)) for p,r in pares]
    clase=set(range(1,n+1,q))
    puntos=set.union(*filas)&clase
    require(len(puntos)<sum(bool(Y&clase) for Y in filas),"solapamiento")
    print("aristas centradas",len(filas),"posiciones",len(puntos))

def main():
    constantes=exponentes()
    aristas()
    ensayo("--self-test" in sys.argv)
    if "--emitir" in sys.argv:
        Path(__file__).with_name("constants.json").write_text(json.dumps({
        "script":"verificar.py","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "constants":constantes},indent=2)+"\n")
    print("CONTROL_OK")

if __name__=="__main__":
    main()
