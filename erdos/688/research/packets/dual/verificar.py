"""Certificado dual para el centro hasta n/6. Solo biblioteca estándar."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import hashlib, json, sys

def exigir(ok, caso, **datos):
    if not ok:
        print("VIOLATION:",json.dumps(dict(caso=caso,**datos),sort_keys=True,default=str))
        raise SystemExit(10)

def media(pares):
    """Integral en [0,1] de la envolvente de las rectas dadas por extremos."""
    pila=[]
    for a,b in sorted(pares,key=lambda p:(p[1]-p[0],p[0])):
        m=b-a
        inicio=F(0)
        while pila:
            c,d,z=pila[-1]
            if m>d:
                inicio=F(c-a,m-d)
                if inicio>z:
                    break
            pila.pop()
        pila.append((a,m,inicio if pila else F(0)))
    total=F()
    fin=F(1)
    anterior=max(y for x,y in pares)
    nudos=[[str(fin),str(anterior)]]
    for a,m,z in reversed(pila):
        if z<fin:
            # Test directo contra TODAS las rectas en cada extremo del tramo.
            h,q=z.as_integer_ratio()
            valor=F(max((q-h)*x+h*y for x,y in pares),q)
            exigir(valor==a+m*z and anterior==a+m*fin,"envolvente",z=z,fin=fin)
            nudos.append([str(z),str(valor)])
            total+=(fin-z)*(valor+anterior)/2
            anterior=valor
            fin=z
    exigir(fin==0,"inicio")
    return total,nudos

def tramos(N):
    for K in range(6,1,-1):
        izq,der=60*N//K,60*N//(K-1)
        puntos=sorted({izq,der}|{x for h in range(1,K)
                      for x in range(izq+(-izq)%(60//h),der,60//h)})
        for a,b in zip(puntos,puntos[1:]):
            yield a,b,K

def rectas(N,W,a,b,K):
    n=N//2
    t=a+b
    pares=set()
    # Semieje positivo, incluida la posición cero. El reflejo permuta las fases.
    for j in range(n+1):
        l=((n+j)*120)//t
        h=((n-j)*120)//t
        exigir(l+h+1<=K,"longitud",j=j,a=a,b=b)
        A=[0]*6
        B=[0]*6
        for i in range(-l,h+1):
            x,r=divmod(abs(j*60+i*a),60)
            y,s=divmod(abs(j*60+i*b),60)
            exigir(x+(r>0)<=n and y+(s>0)<=n,"borde",j=j,i=i,a=a,b=b)
            for u in range(6):
                v=W[(u+i)%6]
                A[u]+=(60-r)*v[x]+r*v[x+1]
                B[u]+=(60-s)*v[y]+s*v[y+1]
        pares.update(zip(A,B))
    return pares

def verificar(pesos,objetivo):
    N=2*(len(pesos["1"])-1)
    exigir(N>0 and N%60==0 and set(pesos)=={"1","2","3","6"} and
            all(len(w)==N//2+1 and all(type(z)==int and z>=0 for z in w)
                for w in pesos.values()),"formato")
    W=[pesos[str(gcd(i,6))]+[0] for i in range(6)]
    def integral(r,j):
        v=W[r]
        return F(v[j]+2*sum(v[j+1:-2])+v[-2],2*N)
    A=sum(integral(r,0) for r in range(6))/3
    B=2*integral(1,N//6)+integral(2,N//3)
    exigir(A>0,"normalizador")
    suma=F()
    testigos=[]
    for a,b,K in tramos(N):
        pares=rectas(N,W,a,b,K)
        val,nudos=media(pares)
        exigir(val<=(max(z[0] for z in pares)+max(z[1] for z in pares))*F(1,2),"trapecio")
        suma+=(b-a)*val
        testigos.append([a,b,K,nudos])
    integral_M=suma/(3600*N)
    # Redondeo por exceso en unidades de una millonésima del peso entero.
    techo=-((-integral_M*10**6)//1)
    M=F(techo,10**6)
    exigir(M>=integral_M,"redondeo")
    cota=(M-B)/A
    print("tramos",len(testigos),"A",A,"B",B,"techo_M",M,"cota",cota,float(cota))
    print("margen",objetivo-cota,float(objetivo-cota))
    exigir(cota<objetivo,"objetivo_estricto",cota=cota,objetivo=objetivo)
    return cota,testigos,A,B,M

def sondas():
    """Contraste con exploración directa en una malla y con aritmética modular."""
    N=60
    saltos=[601,601+35,719,721,899,901,1199,1201,1799,1801,2700,3599]
    W=[[((gcd(r,6)*17+j**2+3*j)%29)**2 for j in range(31)]+[0] for r in range(6)]
    for t in saltos:
        a,b,K=next((x,y,k) for x,y,k in tramos(N) if x<=t<y)
        pares=rectas(N,W,a,b,K)
        estimado=max((b-t)*x+(t-a)*y for x,y in pares)
        real=0
        # Todos los orígenes en pasos de 1/60, sin reflejos ni extensiones.
        for x in range(-1800,1801):
            alturas=[0]*6
            for i,z in enumerate(range(x,1801,t)):
                j,r=divmod(abs(z),60)
                for v in range(6):
                    w=W[(v+i)%6]
                    alturas[v]+=(60-r)*w[j]+r*w[j+1]
            real=max(real,*alturas)
        exigir(estimado==real*(b-a),"sonda_malla",t=t)
    for K in range(2,7):
        exigir(media({(0,K),(K,0),(1,1),(0,0)})[0]==F(3*K,4),"cruce",K=K)
    print("sondas de malla",saltos,"cruces",5)

def residuos():
    from collections import Counter
    from itertools import combinations
    U=[a for a in range(60) if gcd(a,60)==1]
    casos=0
    for r in range(60):
        c=[1 if (r+j)%2 else 2 for j in range(6)]
        for h in range(6):
            J=[j for j in range(6) if c[h]>=c[j]]
            formas=[(1,0)]
            for j in J:
                x,y=j-h,c[h]
                exigir(x%c[j]==y%c[j]==0 and gcd(x,y)==c[j],"primitividad",r=r,j=j,h=h)
                formas.append((x//c[j],y//c[j]))
                d=gcd(r+j,60)
                R={v for v in range(30) if gcd(v,30)==d//c[j]}
                exigir(sum(gcd(v,60)==d for v in range(60))*c[j]==2*len(R),"masa",d=d)
                for s in [-1,1]:
                    for sh in [-1,1]:
                        cuenta=Counter()
                        for a in U:
                            u=sh*((r+h)*a//c[h])%30
                            f=s*((x//c[j])*(a%30)+sh*(y//c[j])*u)%30
                            exigir(gcd(c[j]*f,60)==d and f==s*((r+j)*a//c[j])%30,"residuo",a=a,r=r,j=j,h=h)
                            cuenta[f]+=1
                        exigir(set(cuenta)==R and len(set(cuenta.values()))==1,"uniformidad",d=d)
                        casos+=1
            for (x,y),(z,w) in combinations(formas,2):
                det=abs(x*w-y*z)
                exigir(det>0 and 30**3%det==0,"determinante",det=det)
    print("sondas de residuos y signos",casos)

def main():
    sondas()
    residuos()
    origen=Path(__file__).resolve().parent
    datos=(origen/"dual-6-300-6.json").read_bytes()
    exigir(hashlib.sha256(datos).hexdigest()=="4336f7fbd134d7e86a2ae1c71be04fffc277be63775733f3a7fdc085ce6e4c7b","sha256")
    objetivo=F("1.139124624")
    if "--self-test" in sys.argv:
        objetivo=F("1.139124623")
    cota,testigos,A,B,M=verificar(json.loads(datos),objetivo)
    serial=json.dumps(testigos,separators=(',',':'))+"\n"
    print("sha256 de tramos",hashlib.sha256(serial.encode()).hexdigest())
    if "--emitir" in sys.argv:
        (origen/"tramos.json").write_text(serial)
        (origen/"constants.json").write_text(json.dumps({
            "script":"verificar.py","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "constants":{"cota":str(cota),"objetivo":str(objetivo),"tramos":str(len(testigos)),"A":str(A),"B":str(B),"M":str(M)}
        },indent=2)+"\n")
    print("CONTROL_OK")
if __name__=="__main__":
    main()
