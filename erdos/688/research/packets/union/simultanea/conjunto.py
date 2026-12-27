"""Verificación exacta de la criba simultánea."""
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path
from hashlib import sha256
import sys,json,subprocess
S=10**9
KNOTS=(0,94,181,264,340,406,461,510,558,602,641,676,707,738,767,789,806,766,720,675,629,582,536,491,450,403,351,302,253,202,149,96,43,0,0,0,0,0,0,0,0)
def check(test,name,**extra):
    if not test:
        print("VIOLATION:",json.dumps(dict(caso=name,**extra),sort_keys=True))
        raise SystemExit(10)

def up(a,b):
    return -((-a)//b)

def integral(U,V):
    check(U%400==0 and V%100==0,"malla")
    total=0
    curves=[(V*3//4-j-1)**2 if j<V//4 else 0 for j in range(43*V//100)]
    for i in range(U//10):
        k,h=divmod(400*i,U)
        lam=S*(KNOTS[k]*(U-h)+KNOTS[k+1]*h)//(1000*U)
        G=U//4-i
        A=3*U//20
        alpha=max(0,up(2*S,3)-(100*S*i)//(100*A-43*G))
        subtotal=alpha+up(5*lam,32)
        for j,r2 in enumerate(curves):
            den=A*V-G*j
            if (G-1)*j<3*U*V//200:
                w=up(11*S,15)-(6*S*i*V)//(5*den)
                if G*(j+1)>=3*U*V//200:
                    w=max(w,up(2*S,3)-(S*i*V)//den)
            else:
                w=up(2*S,3)-(S*i*V)//den
            excess=w-alpha-(lam*r2)//(V*V)
            if excess>0:
                subtotal+=up(2*excess,V-j-1)
        total+=up(subtotal,3*U//4+i)
    return F(total,S)

def phi(k):
    return sum(gcd(i,k)==1 for i in range(1,k+1))

def mobius(k):
    v=1
    for p in range(2,k+1):
        if k%p==0:
            k//=p
            if k%p==0:
                return 0
            v=-v
    return v

def ram(k,a):
    h=k//gcd(k,a)
    return mobius(h)*(phi(k)//phi(h))

def valuation(a,p):
    e=0
    while a%p==0:
        a//=p
        e+=1
    return e

def local(a,b,D,p):
    e,f=sorted((valuation(a,p),valuation(b,p)))
    if D%p==0:
        return [F(1),-F(1,p)]
    poly=[F(phi(p**j)) for j in range(e+1)]
    poly.append(F(p**e,p-1) if e==f else -F(p**e))
    return [x-y/p for x,y in zip(poly+[F(0)],[F(0)]+poly)]

def coefficients(a,b,D,z):
    vals=[F(1)]*(z+1)
    for p in range(2,z+1):
        if phi(p)!=p-1:
            continue
        pol=local(a,b,D,p)
        for k in range(p,z+1,p):
            j=valuation(k,p)
            vals[k]*=pol[j] if j<len(pol) else 0
    return vals

def test_kernel(plant=False):
    for p in [2,3,7,11]:
        for e in range(4):
            for f in range(e,5):
                coeff=local(p**e,p**f,1,p)
                val=sum(coeff)
                deriv=-sum(j*c for j,c in enumerate(coeff))
                if e==f:
                    check(val==p**e and deriv==val*(F(1,p-1)-e-F(1,p**(e+1))),"diagonal")
                else:
                    expected=(0 if plant else 1)*(p**e-F(1,p))
                    check(val==0 and deriv==expected,"arista-prima",p=p,e=e,f=f)
    cases=0
    for D in (1,6,35,210):
        for a in range(1,10):
            for b in range(1,10):
                if gcd(a*b,D)!=1:
                    continue
                vals=coefficients(a,b,D,60)
                for k in range(1,61):
                    direct=F(ram(k,a)*ram(k,b),phi(k)) if gcd(k,D)==1 else F(0)
                    conv=sum(vals[k//d]/d for d in range(1,k+1) if k%d==0)
                    check(direct==conv,"convolucion",D=D,a=a,b=b,k=k)
                    cases+=1
    return cases

def test_dual(plant=False):
    results=[]
    for D in [1,6,35]:
        z=6
        period=60
        allowed=[k for k in range(1,z+1) if gcd(k,D)==1]
        weights={m:F(1,m) for m in range(1,5) if gcd(m,D)==1}
        def W(a):
            return sum(c*ram(k,a)*ram(k,m)/phi(k) for m,c in weights.items() for k in allowed)
        energy=sum(c*W(m) for m,c in weights.items())
        observed=0
        count=0
        for t in range(period):
            y=D*t+1
            observed+=W(y)**2
            for m in weights:
                if y%m==0 and gcd(period,y//m)==1:
                    check(W(m)==W(y),"evaluacion")
                    count+=1
        check(observed<=period*energy-int(plant) and observed>=period*energy,"dual-energia")
        results.append((D,count,str(energy)))
    return results

def logs(x):
    y=(x-1)/(x+1)
    lo=2*sum(y**(2*i+1)/(2*i+1) for i in range(25))
    return lo,lo+2*y**51/(51*(1-y*y))

def gain(b):
    return (5*b*b/2-b/2+2*(F(1,2)-b)**2*logs(1/(1-b))[0])/(F(1,2)+b)**2

def test_d(plant=False):
    margin=logs(F(33,25))[0]
    cost=logs(F(25,9))[1]-1
    rows=[]
    for beta in [F(6,25),F(7,25),F(9,25)]:
        b=min(beta,F(1,4))
        d=gain(b)
        w=1-2*logs(1/(1-beta))[1]+d
        rows.append((margin*w,F(97758,10**6)*w-cost))
    check(rows[0][0]>F(15622,10**5) and rows[0][1]>F(3335,10**5),"D-24")
    check(rows[1][0]>F(12839+100*int(plant),10**5),"D-28")
    check(rows[2][1]>F(53,10**5),"D-36")
    return [[float(x) for x in row] for row in rows]

def test_c(plant=False):
    rho=F(3,20)
    n=15
    tuples=0
    for k in range(-2,n):
        t=rho*k/n
        c=F(6,5) if t<F(3,200) else F(1)
        w=[max(0,(1+c)/3-c*F(i,n-k)) for i in range(n-k+1)]
        for i in range(n-k+1):
            for j in range(n-k-i+1):
                for h in range(n-k-i-j+1):
                    check(w[i]+w[j]+w[h]>=1,"pesos")
                    tuples+=1
    U,V=(4000,500) if plant else (20000,2000)
    T=integral(U,V)
    density=(logs(F(33,25))[0]-F(1,20000)-T)/2
    check(density>F(12504,10**5),"C-altura",U=U,V=V,T=str(T))
    return dict(cuadruplas=tuples,cota=str(T),decimal=float(T),densidad=float(density))

tests={"nucleo":(test_kernel,"arista-prima"),"dual":(test_dual,"dual-energia"),
       "D":(test_d,"D-28"),"C":(test_c,"C-altura")}

def selfcheck():
    for key,(fn,marker) in tests.items():
        for mode,code,tag in [("plant",10,"VIOLATION:"),("control",0,"CONTROL_OK")]:
            child=subprocess.run([sys.executable,__file__,key,mode],capture_output=True,text=True,timeout=9)
            check(child.returncode==code and tag in child.stdout and (marker if code else key) in child.stdout,
                  "calibracion",clave=key,salida=child.stdout,error=child.stderr)
            print(key,mode,code,child.stdout.strip())

if __name__=="__main__":
    if sys.argv[1:]==["--self-test"]:
        selfcheck()
    elif len(sys.argv)==3:
        key,mode=sys.argv[1:]
        tests[key][0](mode=="plant")
        print("CONTROL_OK",key)
    elif len(sys.argv)==1 or sys.argv[1:]==["--emit"]:
        out={key:fn() for key,(fn,_) in tests.items()}
        print(json.dumps(out,sort_keys=True))
        path=Path(__file__)
        report=dict(script=path.name,script_sha256=sha256(path.read_bytes()).hexdigest(),
                    constants=dict(rectangulos=out["C"]["cota"],densidad="0.12504",
                                   local24="0.15622",local28="0.12839",global36="0.00053"))
        if "--emit" in sys.argv:
            path.with_name("constants.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        elif report!=json.loads(path.with_name("constants.json").read_text()):
            raise SystemExit("manifest desactualizado")
    else:
        raise SystemExit(2)
