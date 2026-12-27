"""Contraste exacto de consultas, retículos y ponderación de las parejas."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product
from math import gcd,isqrt
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import sys,json,subprocess

def check(ok,tag,**details):
    if not ok:
        print("VIOLATION:",json.dumps({"caso":tag,**details},sort_keys=True))
        raise SystemExit(10)

def primes(lo,hi):
    return [q for q in range(max(2,lo+1),hi+1) if all(q%p for p in range(2,isqrt(q)+1))]

@lru_cache(None)
def approximation(k,theta,r,Y,Q):
    alpha=(k+theta)/r
    err,b,a=min((abs(b*alpha-round(b*alpha)),b,round(b*alpha)) for b in range(1,Y+1))
    check(err*Y<=1 and gcd(a,b)==1 and a!=0,"aproximacion")
    U=F(b,r)+Q*err
    V=F(Q,b) if not err else min(F(Q,b),1/(r*err))
    check(U*V<=F(2*Q,r),"area")
    return a,b,U,V

def lattice(plant=False):
    p,Q,Y=13,1000,100
    n=p*Q*8
    tests=[F(0),F(1,2),F(1,3),F(2,7),F(37,101),F(59,113),F(1009,2027),F(999,1000)]
    counts=Counter()
    for r,theta in product((31,37,41,43),tests):
        h=r//3
        for c in (h,-n//(3*p),n//(3*p)):
            K=(n-1-h*p)//(p*r)+1
            byline=defaultdict(list)
            for q in primes(Q,2*Q):
                for d in (-1,0,1):
                    b0=c+int(theta*q)+d
                    j=(b0-h)*pow(r,-1,q)%q
                    if j>=K:
                        continue
                    k=(h+r*j-b0)//q
                    x=1+p*(h+r*j)
                    check(x<=n and (x-1-p*b0)%q==0,"consulta")
                    counts["total"]+=1
                    if abs(r*j+h-c)<=2*Q+2:
                        counts["retirados"]+=1
                        continue
                    check(abs(k+theta)>1,"recorte")
                    a,b,U,V=approximation(k,theta,r,Y,Q)
                    m=a*q-b*j
                    radius=(2*U if not plant else F(0))
                    check(abs(m-F(b*(h-c),r))<=radius and gcd(m,b)==1,"determinante",r=r,q=q,k=k)
                    byline[k,m].append((q,j))
                    counts["racional" if b==r*theta.denominator else "otra"]+=1
            for (k,m),pairs in byline.items():
                a,b,U,V=approximation(k,theta,r,Y,Q)
                q0,j0=pairs[0]
                for q,j in pairs:
                    check((q-q0)%b==0 and a*(q-q0)==b*(j-j0) and q-q0<=4*V*b,"segmento")
                counts["segmentos_multiples"]+=int(len(pairs)>1)
    check(min(counts[x] for x in ("racional","otra","retirados","segmentos_multiples"))>0,"cobertura")
    return dict(counts)

def exceptional(plant=False):
    count=0
    for A,B in ((0,1),(1,3),(2,5)):
        for delta in [F(0),F(1,10**6),-F(1,10**6)]:
            theta=F(A,B)+delta
            if not 0<=theta<1:
                continue
            for r,k in product([31,37,41],[-3,-2,2,3]):
                check(0<abs(B*k+A)<r,"racional-dominio")
                for b in range(1,250):
                    z=b*(k+theta)
                    a=round(z/r)
                    if gcd(a,b)!=1 or abs(a*r-z)>F(1,1000):
                        continue
                    check(round(z)==a*r and a!=0,"entero-primo")
                    check(b==(B if plant else B*r),"denominador",A=A,B=B,b=b,r=r)
                    count+=1
    check(count>0,"racional-vacio")
    return count

def sample(n,offset,plant=False):
    A=[7,11]; B=[13,17]; T=primes(19,38)
    labels=A+B+T
    residues={p:1+(offset*p//3+offset*offset)%p for p in labels}
    pos=range(1,n+1)
    sets={p:{x for x in pos if (x-residues[p])%p==0} for p in labels}
    rows={(p,r):sets[p]&sets[r] for p,r in product(A,B)}
    forbidden=set()
    ok=defaultdict(set)
    cost=0
    total=frac=inv=mass=F(0)
    for (p,r),row in rows.items():
        h=((residues[r]-residues[p])*pow(p,-1,r))%r
        c=h+offset
        theta=F(offset,7)
        for x in row:
            y=(x-residues[p])//p
            check(y>=h and (y-h)%r==0,"indices")
            degree=sum(x in sets[q] for q in T)
            captured=0
            erased=abs(y-c)<=2*19+2
            if erased:
                forbidden.add(x)
            for q in T:
                if any((y-(c+int(theta*q)+d))%q==0 for d in (-1,0,1)):
                    ok[q,x%q].add(x)
                    captured+=int(x in sets[q])
                    cost+=int(not erased)
            if not erased:
                total+=1+captured
                frac+=F(1+captured,1+degree)
                inv+=F(1,1+degree)
                mass+=1
    X=set.union(*rows.values())
    Z=X-forbidden
    bound=0
    for q in T:
        full=max(sum(x%q==b for x in Z) for b in range(q))
        adm=max(len(ok[q,b]&Z) for b in range(q))
        esc=max(sum(x%q==b and x not in ok[q,b] for x in Z) for b in range(q))
        check(full<=adm+esc,"descomposicion")
        bound+=adm
    check(bound<=cost,"maximos")
    check(frac**2<=total*inv,"cauchy")
    d={x:sum(x in sets[p] for p in labels) for x in pos}
    w=F(sum(max(0,x-1) for x in d.values()),n)
    l=sum(F(1,p) for p in A+B)/sum(F(1,p) for p in T)
    eps=F(len(labels)**2,n)
    rhs=2*(1+l)**2*eps+(1+4*l+2*l*l)*w
    check(inv/n<=(0 if plant else rhs),"transferencia",n=n,offset=offset)
    return [n,offset,len(X),len(Z),bound,cost]

def transfer(plant=False):
    values=[sample(n,i,plant) for n,i in product((1300,1600),(0,1,2,3))]
    check(sum(v[4] for v in values)>0,"no-vacio")
    return values

def centers(plant=False):
    Q=2000
    count=zero=0
    qs=primes(Q,2*Q)
    for r,B in product([43,47,53],[1,2,3,5]):
        h=3
        L=5*Q
        for a in (h*B+int(B>1),-13*B+1,19*B+1):
            check(gcd(B,a)==1,"centro-primitivo")
            for q in qs:
                j=(a-B*h)*pow(B*r,-1,q)%q
                if h+r*j>L:
                    continue
                m=(B*(h+r*j)-a)//q
                if m==0:
                    zero+=1
                    continue
                check(abs(m)<r and gcd(m,B*r)==1,"centro-coprimo")
                residue=(B*h-a)*pow(m,-1,B*r)%(B*r)
                check((q+int(plant))%(B*r)==residue,"centro-progresion",q=q,r=r,B=B)
                count+=1
    check(count>0 and zero>0,"centro-no-vacio")
    return [count,zero]

def powers(plant=False,bands=((36900,36920),(36930,36950),(36980,37000))):
    # Unidad de medida 10^(-5) para todos los exponentes.
    (a0,a1),(b0,b1),(t0,t1)=bands
    gap=t0-b1
    check(gap>24 and b0-(100000-a0-t0)>10000,"bandas")
    check(100000-a1-b1>26000 and t1-b0<100,"longitudes")
    alpha=1 if not plant else 4
    check(alpha+1-4<0,"paleta",alpha=alpha)
    return gap,alpha+1-4

cases={"centro":(centers,"centro-progresion"),"recta":(lattice,"determinante"),"racional":(exceptional,"denominador"),
       "bloques":(transfer,"transferencia"),"potencias":(powers,"paleta")}

def selftest():
    for key,(_,name) in cases.items():
        for mode,code,tag in [("plant",10,"VIOLATION:"),("control",0,"CONTROL_OK")]:
            child=subprocess.run([sys.executable,__file__,key,mode],capture_output=True,text=True,timeout=9)
            check(child.returncode==code and tag in child.stdout and (name if code else key) in child.stdout,
                  "autoprueba",clave=key,salida=child.stdout,error=child.stderr)
            print(key,mode,code,child.stdout.strip())

if __name__=="__main__":
    if sys.argv[1:]==["--self-test"]:
        selftest()
    elif len(sys.argv)==3:
        key,mode=sys.argv[1:]
        cases[key][0](mode=="plant")
        print("CONTROL_OK",key)
    elif len(sys.argv)==1 or sys.argv[1:]==["--emit"]:
        out={key:fn() for key,(fn,_) in cases.items()}
        print(json.dumps(out,sort_keys=True))
        path=Path(__file__)
        report=dict(script=path.name,script_sha256=sha256(path.read_bytes()).hexdigest(),
                    constants=dict(casos=str(out["recta"]["total"]),racionales=str(out["racional"]),
                                   balance=str(out["potencias"][1])))
        if "--emit" in sys.argv:
            path.with_name("constants.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        elif report!=json.loads(path.with_name("constants.json").read_text()):
            raise SystemExit("manifest desactualizado")
    else:
        raise SystemExit(2)
