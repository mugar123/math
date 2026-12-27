"""Pruebas finitas de A, B y C. Sin búsquedas de exclusión asintótica."""
from collections import Counter
from fractions import Fraction as F
from itertools import groupby, combinations
from math import gcd, isqrt, prod
import sys
import subprocess
import json
from pathlib import Path
from hashlib import sha256

constants={}
def record(name,digits,denom=100000):
    power=len(str(denom))-1
    constants[name]=f"{digits//denom}.{digits%denom:0{power}d}".rstrip("0")
    return F(digits,denom)


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

def check(ok, name, **details):
    if not ok:
        print("VIOLATION:",json.dumps(dict(caso=name,**details),sort_keys=True))
        raise SystemExit(10)

def band(n):
    return [q for q in range(2,n) if q**4>n**3 and q**100<=n**99 and prime(q)]

def progress(n,q,b):
    return range((b-1)%q+1,n+1,q)

def runs(P,h):
    check(prime(P) and (P-1)%h==0, "A-dominio")
    chars=[pow(x,(P-1)//h,P) for x in range(1,P)]
    start=1
    best={}
    for c,group in groupby(chars):
        length=len(list(group))
        best[c]=max(best.get(c,(0,0)),(length,start))
        start+=length
    check(len(best)==h,"A-orden")
    return best

def case_a(plant=False):
    totals=[]
    for P,h in [(4051,9),(41,2),(109,3),(1009,2)]:
        starts=runs(P,h)
        S=set()
        qs=[]
        for q in band(P):
            length,X=starts[pow(pow(q,(P-1)//h,P),-1,P)]
            if length*q<2*P:
                continue
            qs.append(q)
            k=(X*q-1)//P
            if X*q-k*P>q:
                k+=1
            b=(-k*P)%q
            for n in progress(P,q,b):
                idx=(n+k*P)//q
                check(X<=idx<X+length and idx*q==n+k*P,"A-indice",P=P,q=q)
                check(pow(n,(P-1)//h,P)==1,"A-coseta",P=P,q=q,n=n)
                S.add(n)
        check(bool(qs),"A-no-vacio",P=P)
        bound=len(S)-1 if plant else (P-1)//h
        check(len(S)<=bound,"A-rachas",p=P,h=h,union=len(S),cota=bound)
        totals.append((P,h,len(qs),len(S),bound))
    return totals

def vector(P,x,y,Q,R):
    root=isqrt(P)
    best=None
    for u in range(1,root+2):
        v=(u*x*pow(y,-1,P))%P
        if 2*v>P:
            v-=P
        if gcd(u,abs(v))>1:
            continue
        key=(max(abs(v)*Q,abs(u)*R),u,v)
        if best is None or key<best:
            best=key
    return best[1:]

def case_b(plant=False):
    total=rare=0
    for P in [101,257,1009,4051]:
        qs=band(P)
        for X in (0,1,P//3,P//2+1,isqrt(P),P-2):
            for e in (-1,0,1):
                hits={}
                for q in qs:
                    k=X*q//P+e
                    for n in progress(P-1,q,-P*k):
                        j=(n+k*P)//q-X
                        check(q*(X+j)==n+k*P and abs(j)*q<=3*P,"B-producto")
                        hits.setdefault(n,[]).append((q,j))
                rat=set()
                for n,labels in hits.items():
                    for (q,i),(r,j) in combinations(labels,2):
                        check(i!=j,"B-indices")
                        x,y=(X+i)%P,(X+j)%P
                        u,v=vector(P,x,y,q,r)
                        check((u*x-v*y)%P==0 and gcd(u,v)==1,"B-vector")
                        det=u*r-v*q
                        check(det%P==0 and det!=0,"B-determinante")
                        m=det//P
                        check(gcd(m,u*v)==1,"B-coprimos")
                        bound=abs(m)-1 if plant else (abs(u)*r+abs(v)*q)//P
                        check(abs(m)<=bound,"B-altura",P=P,m=m,cota=bound)
                        total+=1
                        b=u-v
                        a=v*j-u*i
                        if b and 2*abs(b)<=isqrt(P) and abs(a)<=isqrt(P):
                            rat.add(F(a,b))
                            rare+=1
                            check(u*(a+b*i)==v*(a+b*j),"B-racional")
                check(len(rat)<=1,"B-unicidad",p=P)
    check(total>0 and rare>0,"B-no-vacio")
    return dict(pares=total,excepcionales=rare)

def weight(u,t,rho):
    if t==rho:
        return F(1,3)
    return max(0,F(2,3)-u/(rho-t))

def triple_grid(N):
    count=0
    for t in range(-2,N+1):
        for i in range(N-t+1):
            for j in range(N-t-i+1):
                for k in range(N-t-i-j+1):
                    check(sum(weight(F(a,N),F(t,N),F(1)) for a in (i,j,k))>=1,"C-peso")
                    count+=1
    return count

def edge_c(plant=False):
    L,C=10**6,2
    cases=[(1,(60013,60017,60029)),(2,(50021,50023,50033)),(3,(40009,40013,40031))]
    for m,primes in cases:
        Q=prod(primes)
        a=1-m*Q
        check(all(prime(q) and L**3<q**4 and q**100<=L**99 for q in primes),"T-primos")
        check((L-a)**50<=C**50*L**119 and 1-a==m*Q,"T-altura")
        if m==1:
            check(Q**50>L**119,"T-fisura")
        effective=max(m,C) if plant else m
        # En estos tres ejemplos todos los pesos son positivos. Las comparaciones
        # con logaritmos se hacen por potencias con denominadores despejados.
        check(all(q**300*effective**200<C**200*L**251 for q in primes),"T-positivos")
        check((Q*effective)**50<=C**50*L**119,"T-truncamiento",m=m,C=C,Q=Q)
    return len(cases)

def sample_c():
    counts=[]
    for L,d,x0 in ((110,1,1),(256,6,117),(1000,30,30),(10000,210,17)):
        qs=band(L)
        a=d*x0-prod(qs[:3])
        check(gcd(a,d)==1 and max(abs(d-a),abs(d*L-a))**50<=L**119,"C-altura")
        hits={}
        for q in qs:
            b=(a*pow(d,-1,q))%q
            for x in progress(L,q,b):
                hits.setdefault(x,[]).append(q)
        dist=Counter(map(len,hits.values()))
        check(dist[3]>0 and max(dist)<=3,"C-grados")
        check(2*len(hits)>=sum(map(len,hits.values()))-dist[3],"C-identidad")
        for x,labels in hits.items():
            if len(labels)==3:
                f=abs(d*x-a)
                m=f//prod(labels)
                check(m*prod(labels)==f and m**100<=L**13 and gcd(m,d)==1,"C-cofactor")
                for q in labels:
                    step=q*m
                    check((d*x-a)%step==0 and gcd(d,step)==1 and L**88>=step**100,"C-fila")
                    check(all((f//step)%p for p in range(2,isqrt(L)+1) if prime(p)),"C-criba")
        counts.append((L,d,len(hits),dist[3]))
    return counts

def majorant(rho,N):
    series=sum((4*rho)**k*sum(F(2,3)**j/(j+2) for j in range(k+1))/((k+1)*(k+2))
               for k in range(N))
    return F(128,27)*rho**2*(series+(4*rho)**N/(4*(1-4*rho)))

def case_c(plant=False):
    lower=2*sum(F(4,29)**(2*j+1)/(2*j+1) for j in range(5))
    upper=majorant(F(13,100),18)
    missing=F(1,20000)
    guarantee=(lower-upper-missing)/2
    goal=F(126,1000) if plant else record('densidadC',12510)
    check(guarantee>goal,"C-densidad",garantia=str(guarantee),objetivo=str(goal))
    check(upper<record('triplesC',27348,10**6) and lower>record('masaC',277631,10**6),"C-redondeo")
    values=[majorant(F(r,100),18) for r in range(10,16)]
    check(all(x<y for x,y in zip(values,values[1:])),"C-monotonia")
    return dict(cota=str(guarantee),margen=float(guarantee-goal),
                triples=[float(x) for x in values],malla=triple_grid(18),ejemplos=sample_c())

def log_bounds(x,terms=24):
    z=(x-1)/(x+1)
    check(0<=z<1,"D-log-dominio")
    lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    return lo,lo+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))

def sample_rows():
    good=content=0
    for M in [3,5,11,21]:
        for A,B in [(0,13),(17,-19),(23*31,-23),(43,-43),(19,23),(-31,5)]:
            d=gcd(A,B)
            for t in range(M):
                v=abs(A*t+B)
                if v==0:
                    continue
                for r in range(M+1,200):
                    if v%r or not prime(r) or (v//r)**25>M**6:
                        continue
                    if d%r==0:
                        content+=1
                        continue
                    m=v//(r*d)
                    check(m>0 and gcd(m,A//d)==1 and (A*t+B)%(d*m)==0,"D-filtrado")
                    check((abs(A*t+B)//(d*m))==r and r>M,"D-resto")
                    good+=1
    check(good>0 and content>0,"D-no-vacio")
    return good,content

def core_count(N):
    pairs=list(combinations(range(N),2))
    for mask in range(1<<len(pairs)):
        edges=[e for i,e in enumerate(pairs) if mask>>i&1]
        for k in range(1,5):
            cur=edges.copy()
            vertices=set(range(N))
            while vertices:
                low=[v for v in vertices if sum(v in e for e in cur)<=k]
                if not low:
                    break
                vertices.remove(low[0])
                cur=[e for e in cur if low[0] not in e]
            check(len(cur)>=len(edges)-k*(N-1),"D-poda")
    return 1<<len(pairs)

def case_d(plant=False):
    a=F(720,999)
    l=log_bounds(1/a)[0]
    triangle=2*(l-1+a)+F(2,3)*(l-3*(1-a)+F(3,2)*(1-a*a)-(1-a**3)/3)
    check(triangle>record('trianguloD',97758,1000000),"D-triangulo")
    cap=log_bounds(F(25,9))[1]-1
    f=lambda beta:1-2*log_bounds(1/(1-beta))[1]
    local=log_bounds(F(33,25))[0]*f(F(6,25))
    check(local>record('localD',12524),"D-local")
    values=[]
    for b,k,margin in [(F(8,25),1,70),(F(6,25),1,2200),(F(6,25),2,70),
                       (F(1,8),3,660),(F(1,20),4,100)]:
        excess=record('trianguloD',97758,1000000)*f(b)-k*cap
        goal=record('gradoD'+str(k)+'_'+str(b.numerator),margin+(100 if plant else 0))
        check(excess>goal,"D-nucleo",beta=str(b),margen=str(goal))
        values.append([str(b),k,float(excess)])
    return dict(local=float(local),triangulo=float(triangle),nucleos=values,
                filas=sample_rows(),grafos=core_count(5))

cases=dict(A=case_a,B=case_b,C=case_c,D=case_d,T=edge_c)

def self_test():
    for key in cases:
        specific={'A':'A-rachas','B':'B-altura','C':'C-densidad','D':'D-nucleo','T':'T-truncamiento'}[key]
        for mode,code,marker in [("plant",10,"VIOLATION:"),("control",0,"CONTROL_OK")]:
            child=subprocess.run([sys.executable,__file__,mode,key],text=True,capture_output=True,timeout=8)
            check(child.returncode==code and marker in child.stdout and (specific if code else key) in child.stdout,
                  "calibracion",clave=key,modo=mode,salida=child.stdout,error=child.stderr)
            print(key,mode,child.returncode,child.stdout.strip())

if __name__=="__main__":
    if sys.argv[1:]==["--self-test"]:
        self_test()
    elif len(sys.argv)==3:
        mode,key=sys.argv[1:]
        cases[key](mode=="plant")
        print("CONTROL_OK",key)
    elif len(sys.argv)==1 or sys.argv[1:]==['--emit']:
        for key,fn in cases.items():
            print(json.dumps({key:fn()},sort_keys=True))
        path=Path(__file__)
        report=dict(script=path.name,script_sha256=sha256(path.read_bytes()).hexdigest(),constants=constants)
        if "--emit" in sys.argv:
            path.with_name("constants.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        elif report!=json.loads(path.with_name("constants.json").read_text()):
            raise SystemExit("manifest desactualizado")
    else:
        raise SystemExit(2)
