"""Arbitraje por enumeración de posiciones, sin usar el verificador del proponente."""
from fractions import Fraction as R
from itertools import product, combinations
from math import isqrt, comb
import subprocess
import sys
import json

P=(7,11,13)
M=len(P)
V=list(product(*(range(p) for p in P)))
J=range(M)
FACES=[(i,b) for i in J for b in range(P[i])]
Z=R(0)
s=sum(R(1,p) for p in P)
mu=tuple(1/(s*p) for p in P)

def require(condition,name,**extra):
    if not condition:
        print("VIOLATION:",json.dumps({"caso":name,**extra},sort_keys=True))
        raise SystemExit(10)

def dot(row,a):
    return sum(row.get((i,b),0) for i,b in enumerate(a))

def mix(row,z):
    return sum(z.get(f,0)*v for f,v in row.items())

def vec(a):
    return {(i,b):R(1) for i,b in enumerate(a)}

def action(row,sign):
    return tuple(min(range(p),key=lambda b:sign*row.get((i,b),0)) for i,p in enumerate(P))

def check_action(row,a,sign):
    c=min(V,key=lambda v:sign*dot(row,v))
    require(a==c,"eleccion-vertice",elegido=a,real=c)

def degree(a,x):
    return sum(x%p==b for p,b in zip(P,a))

def charge(a,n):
    return R(sum(max(0,degree(a,x)-1) for x in range(1,n+1)),n)

def parameters(n):
    Q=P[-1]
    B=R(Q**3,n)
    t=(24*(n+1)**3-1).bit_length()
    m=256*t**3*(1+isqrt((Q**3-1)//n))
    d=R(1,t)
    L=4+8*B*t/m
    require(m>=16*t**3*L and m*d*d>=8*t*(2+d),"cola-1")
    h=2+8*B*t/m
    require(m*h*h>=4*t*B*(2+h) and m*d*d>=4*t*L*(2+2*d),"cola-2")
    require(12*(n+2)*n*n<2**t,"cola-union")
    return B,t,m,d

def witness(n,a):
    # Codificación coherente con multiplicidades enteras, sin simular millones de extracciones.
    B,t,m,d=parameters(n)
    c=[int(m*prob) for prob in mu]
    c[-1]+=m-sum(c)
    rev=[int(m*prob) for prob in mu]
    rev[0]+=m-sum(rev)
    if a==(0,0,0):
        c=[0,m//2,m//2]
        rev=[m//2,m//4,m//4]
    q2=R(P[-1]**2,n)
    D=[degree(a,x) for x in range(n+1)]
    wd=charge(a,n)
    terms=[]
    A={f:0 for f in FACES}
    target={f:0 for f in FACES}
    for x in range(1,n+1):
        active=set(i for i in J if x%P[i]==a[i])
        expected=0
        for i,j in product(active,repeat=2):
            if i==j:
                continue
            k=3-i-j
            weight=s*s*P[i]*P[j]
            expected+=weight*mu[i]*mu[j]
            terms.append((x,i,j,k,weight*c[i]*rev[j]/(m*m)))
        require(expected==D[x]*(D[x]-1),"esperanza-total")
        for k in J:
            f=(k,x%P[k])
            h=len(active-{k})
            A[f]+=h*(h-1)
            target[f]+=max(D[x]-1,0)
    mean=sum(rec[-1] for rec in terms)/n
    weighted=sum(rec[-1]/D[rec[0]] for rec in terms)/n
    require(mean>=s*s-q2-d and weighted<=4*wd,"palabra-masa")
    for f in FACES:
        k,b=f
        H=[[Z for j in J] for i in J]
        contribution=Z
        ct=0
        for x,i,j,h,w in terms:
            if k!=h or x%P[k]!=b:
                continue
            H[i][j]+=s*s*P[i]*P[j]*P[k]/(n*D[x])
            contribution+=P[k]*w/(n*D[x])
            ct+=1
        require(ct==A[f],"factorial-fila")
        require(all(0<=H[i][j]<=B for i,j in product(J,repeat=2)),"maximo-H")
        cond=[sum(mu[j]*H[i][j] for j in J) for i in J]
        require(max(cond)<=2,"media-condicional")
        bound=R(P[k]*target[f],n)
        require(sum(mu[i]*cond[i] for i in J)<=bound and contribution<=bound+2*d,"uniformidad")
    return terms,D,wd,A

def log_decode(n,a,plant=False):
    terms,D,wD,A=witness(n,a)
    B,t,m,d=parameters(n)
    z=vec((0,0,0))
    path=[(0,0,0)]
    eta=d/(2*M*M)
    # Con tres primos f^(ij) es una sola coordenada. Cada cara usa su propia suma.
    coeff={}
    for x,i,j,k,w in terms:
        f=(k,x%P[k])
        coeff[f]=coeff.get(f,0)+w/n
    steps=0
    while True:
        row={f:v/(1+z.get(f,0)) for f,v in coeff.items()}
        y=action(row,-1)
        gap=dot(row,y)-mix(row,z)
        if steps==0 or gap<=d:
            check_action(row,y,-1)
        if gap<=d:
            break
        if steps>800:
            raise SystemExit("caso largo fuera del ensayo")
        path.append(y)
        z={f:v*(1-eta) for f,v in z.items()}
        for f in vec(y):
            z[f]=z.get(f,0)+eta
        steps+=1
    require(dot(row,a)-mix(row,z)<=d,"comparacion-parada")
    cw=sum(w*z.get((k,x%P[k]),0)/(D[x]*n) for x,i,j,k,w in terms)
    q2=R(P[-1]**2,n)
    require(cw>=s*s-q2-2*d-20*wD,"tangente-final")
    def score(y):
        return R(sum(max(0,D[x]-1)*degree(y,x) for x in range(1,n+1)),n)
    vertices=list(dict.fromkeys(path))
    corr=sum(max(0,D[x]-1)*sum(z.get((k,x%P[k]),0) for k in J) for x in range(1,n+1))/n
    cap=max(map(score,vertices))
    require(cw<=corr+2*s*d,"gradiente-superior")
    require(corr<=(min(map(score,vertices)) if plant else cap),"log-vertices")
    result=min(vertices,key=lambda y:charge(y,n))
    require(charge(result,n)<=41*wD+4*q2+8*d,"log-salida")
    return steps,len(vertices)

def cube(n,a,plant=False):
    terms,D,wD,A=witness(n,a)
    m=(4*M**6+n*n-1)//(n*n)
    k=2*(2*sum(P)-1).bit_length()+1
    require(m==1,"muestra-pequena")
    # Se repite la pareja 7,11 en todos los bloques. La ley exacta del estimador
    # de la mediana se obtiene contando bloques Bernoulli por separado en cada cara.
    ah={}
    for f in FACES:
        i,b=f
        favorable=sum(1 for x,u,v,h,w in terms if (u,v,h,x%P[i])==(0,1,i,b))
        ah[f]=M*M*favorable
        prob=R(A[f],M*M)
        bad=Z
        for j in range(k+1):
            med=M*M if 2*j>k else 0
            if abs(med-A[f])*M>n:
                bad+=comb(k,j)*prob**j*(1-prob)**(k-j)
        require(bad<R(1,2**k) and abs(ah[f]-A[f])*M<=n,"cubica-muestreo")
    z=vec((0,0,0))
    for h in range(5):
        val=[sum(z.get((i,x%P[i]),0) for i in J) for x in range(n+1)]
        row={(i,b):(sum(val[x]**2 for x in range(1,n+1) if x%P[i]==b)-ah[i,b])/n for i,b in FACES}
        y=action(row,1)
        check_action(row,y,1)
        if mix(row,z)-dot(row,y)<=1:
            break
        eta=R(1,2*M**3)
        z={f:z.get(f,0)*(1-eta)+vec(y).get(f,0)*eta for f in FACES}
    else:
        raise SystemExit("parada no alcanzada")
    xs=range(1,n+1)
    dist=sum((val[x]-D[x])**2*(val[x]+D[x]) for x in xs)/n
    diff={f:ah[f]-sum(D[x]**2 for x in xs if x%P[f[0]]==f[1]) for f in FACES}
    rhs=mix(row,z)-dot(row,a)+(mix(diff,z)-dot(diff,a))/n
    require(dist==rhs,"cubica-identidad")
    g=[max(Z,v-1) for v in val]
    r={(i,b):sum(g[x] for x in xs if x%P[i]==b) for i,b in FACES}
    out=action(r,-1)
    check_action(r,out,-1)
    up=R(sum((n+p*q-1)//(p*q) for p,q in product(P,repeat=2) if p!=q),n)
    lo=R(sum(n//(p*q) for p,q in product(P,repeat=2) if p!=q),n)
    C=3+3*(up+R(sum((n+p-1)//p for p in P),n))
    require(dist<=(C-10 if plant else C),"cubica-cota")
    leftover=max(Z,charge(out,n)-4*(up-lo)-3*wD)
    require(leftover**2<=16*C*wD,"cubica-salida")
    return h

def alternate(plant=False):
    # Dos listas de dos etiquetas. Contrastar el cambio que supone reutilizar una lista.
    n=181
    a=(1,1,1)
    lists=list(product(J,repeat=2))
    masses=[mu[i]*mu[j] for i,j in lists]
    def at_one(A,B):
        return sum((s*s*P[i]*P[j] for i in A for j in B if i!=j),Z)/4
    fresh=sum(masses[i]*masses[j]*at_one(A,B) for i,A in enumerate(lists) for j,B in enumerate(lists))
    reused=sum(masses[i]*at_one(A,A) for i,A in enumerate(lists))
    d=degree(a,1)
    require((reused if plant else fresh)==d*(d-1),"independencia",fresco=str(fresh),reuso=str(reused))
    require(reused==fresh/2,"reuso")
    require(sum(x%7==x%11==0 for x in range(1,n+1))==2,"ancla-duplicada")
    return [int(fresh),int(reused)]

def endpoint(plant=False):
    n=P[-1]**2
    require(all(p**1000>n**369 and p*p<=n for p in P),"extremo-franja")
    # Identidad de esperanza y pérdida por CRT, incluso cuando Q^2/n=1.
    loss=sum(mu[i]*mu[j]*s*s*((i==j)+R(P[i]*P[j],n)) for i,j in product(J,repeat=2))
    expected=s*s*sum(p*p for p in mu)+R(M*M,n)
    require(loss<=(expected-R(1,n) if plant else expected) and loss>=expected,"extremo-esperanza")
    for a in ((0,0,0),(1,1,1),(3,5,8),(6,2,7)):
        counts={p:{x for x in range(1,n+1) if x%p==b} for p,b in zip(P,a)}
        crt=Z
        for i,j in product(J,repeat=2):
            u,v=P[i],P[j]
            mass=Z if i==j else R(len(counts[u]&counts[v])*u*v,n)
            require(mass>=1-(i==j)-R(u*v,n),"extremo-crt")
            crt+=mu[i]*mu[j]*s*s*mass
        require(crt<=s*s+R(M*M,n) and crt>=s*s-loss,"extremo-norma")
    return str(loss)

def selftest():
    for key,tag in [("ley","independencia"),("log","log-vertices"),("cubo","cubica-cota"),("borde","extremo-esperanza")]:
        for mode,code,marker in [("plant",10,"VIOLATION:"),("control",0,"CONTROL_OK")]:
            p=subprocess.run([sys.executable,__file__,key,mode],capture_output=True,text=True,timeout=8)
            require(p.returncode==code and marker in p.stdout and (tag if code else key) in p.stdout,
                    "calibracion",clave=key,salida=p.stdout,error=p.stderr)
            print(key,mode,p.returncode,p.stdout.strip())

if __name__=="__main__":
    if len(sys.argv)==3:
        key,mode=sys.argv[1:]
        plant=mode=="plant"
        if key=="borde":
            endpoint(plant)
        elif key=="ley":
            alternate(plant)
        elif key=="log":
            log_decode(181,(0,0,0),plant)
        elif key=="cubo":
            cube(181,(3,5,8),plant)
        else:
            raise SystemExit(2)
        print("CONTROL_OK",key)
    elif sys.argv[1:]==["--self-test"]:
        selftest()
    else:
        print("ley",alternate(),"borde",endpoint())
        for n in (171,181,194):
            require(tuple(p for p in range(2,n) if all(p%d for d in range(2,isqrt(p)+1)) and
                          p**1000>n**369 and p**1000<=n**499)==P,"franja")
            for a in ((0,0,0),(1,1,1),(3,5,8),(6,2,7)):
                print(n,a,"log",log_decode(n,a),"cubica",cube(n,a))
