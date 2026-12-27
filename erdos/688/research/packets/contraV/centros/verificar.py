"""Contrastes finitos de la exclusión de gráficas polinómicas."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import gcd,prod
from pathlib import Path
import hashlib,json,sys

def require(test,caso,**data):
    if not test:
        print("VIOLATION:",json.dumps({"caso":caso,**data},sort_keys=True,default=str))
        raise SystemExit(10)

def exponentes():
    u=Q(369,1000)
    v=Q(370,1000)
    mínimo=Q(36,100)
    z=(3*v-1)/2
    curva=v+(v-u)+2*(z-mínimo)
    centro=v/2+z-mínimo
    require(curva<0 and centro<0 and 6*z<v,"ahorro")
    for d in [1,2,3,4,10,100,1000,10**6]:
        H=(d+1)*(d+2)//2
        B=4*H*(d+1)
        h=30*B*H
        require(2*B*H+h*curva<0 and 2*B+h*centro<0 and h>d,"escala",d=d)
        require(2*H*(1+d*v)+1<B,"altura",d=d)
    eta=Q(3692,10000)
    rho=Q(1,10000)
    for a,b in product([Q(3694,10000),Q(3696,10000)],[Q(3698,10000),Q(3700,10000)]):
        largo=a+b+eta-1
        require(largo>0 and largo+rho<a<=b and 3*largo<eta,"subventana")
        deriva=1+b+largo+rho-2*(a+b)
        require(deriva<=-rho,"deriva")
        for d in [1,2,3,4,10,100,1000,10**6]:
            H=(d+1)*(d+2)//2
            B=4*H*(d+1)
            h=10**6*B*H
            require(2*B*H-h*rho/2<0 and 2*B-h*rho/4<0,"muestreo_local")
    print("exponentes",curva,float(curva),centro,float(centro))
    return {"curva":str(curva),"centro":str(centro)}

def polinomios():
    casos=0
    for s in (3,5,7):
        # Exponentes hasta grado total dos. Se recorre toda F_s[x,y]_{<=2} en s=3,5.
        d=1 if s==7 else 2
        mons=[(i,j) for i in range(d+1) for j in range(d+1-i)]
        grid=[[pow(x,i,s)*pow(y,j,s) for i,j in mons] for x,y in product(range(s),repeat=2)]
        for cs in product(range(s),repeat=len(mons)):
            if not any(cs):
                continue
            zeros=sum(sum(c*v for c,v in zip(cs,P))%s==0 for P in grid)
            require(zeros<=d*s,"curva",s=s,coefs=cs)
            casos+=1
    print("polinomios no nulos",casos)

def muestreo():
    # 3 aristas, soporte completo en ambos lados del emparejamiento.
    casos=0
    for a,b in product(range(4,11),repeat=2):
        for m in range(3,min(a,b)+1):
            probs=[]
            for n in [a,b]:
                bloques=list(combinations(range(n),m))
                probs.append(Q(sum({0,1,2}<=set(B) for B in bloques),len(bloques)))
            require(prod(probs)<=Q(m*m,a*b)**3,"muestreo",a=a,b=b,m=m)
            casos+=1
    print("muestreos",casos)

def centros():
    # Soportes de centros reducidos sobre todos los residuos de cinco primos.
    primos=(2,3,5,7,11)
    etiquetas={p:(p*p+3*p+5)%p for p in primos}
    familia=[]
    for a,d in product(range(-30,31),range(1,9)):
        if gcd(a,d)!=1:
            continue
        S={p for p in primos if (d*etiquetas[p]-a)%p==0}
        familia.append((a,d,S))
    for (a,d,S),(b,e,T) in combinations(familia,2):
        D=a*e-b*d
        require(D!=0 and D%prod(S&T)==0,"determinante")
    print("centros",len(familia))

def prueba_ejes(mutacion):
    # El cálculo por ejes debe excluir cualquier ecuación no constante.
    # G(0,Y)=Y, a_p=1. Se ensayan los representantes impares en ambas bandas.
    p=5
    R=(31,37,41,43)
    G=lambda y:y
    grado=1
    multiplicidad=max(sum(r%p==v for r in R) for v in range(p))
    limite=grado*(1 if mutacion else multiplicidad)
    reales=sum((G(r)-1)%p==0 for r in R)
    require(reales<=limite,"fibras_modulares",modulo=p,representantes=R,reales=reales,limite=limite)
    print("fibras",reales,limite)

def resultantes():
    casos=0
    for a,b,c,d in product(range(-4,5),repeat=4):
        res=a*d-b*c
        if not c or not res:
            continue
        indices=[]
        for t in range(-20,21):
            y=c*t+d
            if y and (a*t+b)%y==0:
                require(res%y==0,"resultante_lineal")
                indices.append(t)
        require(len(indices)<=2*sum(abs(res)%i==0 for i in range(1,abs(res)+1)),"divisores")
        casos+=1
    print("resultantes lineales",casos)

def nube():
    q=31
    pares=list(product([17,19],[23,29]))
    require(len({p*r%q for p,r in pares})==len(pares),"productos_distintos")
    X=set.union(*(set(range(1,5001,p*r)) for p,r in pares))
    compartidos=[x for x in X if x%q==1]
    require(compartidos==[1] and {392,1973}<={x for x in X if x%q==20},"maximo_fuera_centro")
    print("centro",len(compartidos),"máximo",max(sum(x%q==a for x in X) for a in range(q)))

def main():
    constantes=exponentes()
    polinomios()
    muestreo()
    centros()
    resultantes()
    nube()
    prueba_ejes("--self-test" in sys.argv)
    if "--emitir" in sys.argv:
        Path(__file__).with_name("constants.json").write_text(json.dumps({
        "script":"verificar.py","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "constants":constantes},indent=2)+"\n")
    print("CONTROL_OK")
if __name__=="__main__":
    main()
