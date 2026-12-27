from fractions import Fraction as F
import sys, subprocess, json

KNOTS=(0,94,181,264,340,406,461,510,558,602,641,676,707,738,767,789,806,766,720,675,629,582,536,491,450,403,351,302,253,202,149,96,43,0,0,0,0,0,0,0,0)

def test(ok, case, **params):
    if not ok:
        print("VIOLATION:",json.dumps({"case":case,**params},sort_keys=True,default=str))
        raise SystemExit(10)

def mesh():
    # Coordinates are exactly i/20000, j/2000; U*V=40,000,000.
    precision = 10**14
    total=0
    cross=0
    counts=[0,0,0]
    for i in range(2000):
        k,h=divmod(i,50)
        # lambda exact via barycentric interpolation, denominator 50000.
        lam=KNOTS[k]*(50-h)+KNOTS[k+1]*h
        g=5000-i
        last=6_000_000-860*g
        alpha=max(0,2*last-6000*i)
        aden=3*last
        base = -((-precision*(32*50000*alpha+5*lam*aden))//(32*50000*aden))
        # upper column integral using exact rational subtraction first.
        for j in range(860):
            den=6_000_000-g*j
            # 11/15 - 6*u/(5*(rho-t)), 2/3 - u/(rho-t)
            small=11*den-36000*i
            large=10*den-30000*i
            if (g-1)*j>=600_000:
                num=large
                counts[1]+=1
            elif g*(j+1)<600_000:
                num=small
                counts[0]+=1
            else:
                num=max(small,large)
                counts[2]+=1
                cross += int(small!=large)
            if num<=0:
                continue
            dr=15*den
            penalty=lam*(1499-j)**2 if j<500 else 0
            rem=(num*aden-alpha*dr)*200_000_000_000-penalty*dr*aden
            if rem>0:
                base += 1+(2*precision*rem-1)//(dr*aden*200_000_000_000*(1999-j))
        total += 1+(base-1)//(15000+i)
    test(sum(counts)==2000*860 and cross>0,'cells',counts=counts)
    print(json.dumps(dict(cells=counts,total=total,scale=precision,mass=float(F(total,precision)))))
    return F(total,precision)


from math import gcd,lcm,isqrt,prod
from functools import lru_cache
from pathlib import Path
from hashlib import sha256

@lru_cache(None)
def divisors(k):
    return [d for d in range(1,k+1) if k%d==0]

@lru_cache(None)
def mob(k):
    return int(k==1)-sum(mob(d) for d in divisors(k) if d<k)

@lru_cache(None)
def phi(k):
    return sum(d*mob(k//d) for d in divisors(k))

def c(k,t):
    return sum(d*mob(k//d) for d in divisors(gcd(k,t)))

def a(k,m,h,D):
    return F(c(k,m)*c(k,h),phi(k)) if gcd(k,D)==1 else F(0)

def coeff(n,m,h,D):
    return sum(a(n//r,m,h,D)*F(mob(r),r) for r in divisors(n))

def local(mutant=False):
    # G is evaluated from the divisor formula, including the last nonzero term.
    count=0
    for p in (2,3,5,7):
        for e in range(3):
            for f in range(e,4):
                m,h=p**e,p**f
                for D in (1,p):
                    # Only use m,h coprime to d as in K.
                    if D==p and f:
                        continue
                    seq=[coeff(p**i,m,h,D) for i in range(e+4)]
                    value=sum(seq)
                    # derivative in s, divided by log p
                    slope=-sum(i*x for i,x in enumerate(seq))
                    if D==p:
                        v=1-F(1,p)
                        r=F(1,p)
                    elif e<f:
                        v=0
                        r=(p**e-F(1,p))*(-1 if mutant and (p,e,f)==(2,1,2) else 1)
                    else:
                        v=m
                        r=v*(F(1,p-1)-e-F(1,p**(e+1)))
                    test(seq[-1]==0 and v==value and slope==r,'kernel_sign',p=p,e=e,f=f,D=D,slope=slope,expected=r)
                    count+=1
    triples=0
    for m,h,D in ((1,1,6),(2,4,3),(8,12,-5),(9,9,10),(25,1,12)):
        H=F(0)
        K=F(0)
        for k in range(1,121):
            H+=F(1,k)
            K+=a(k,m,h,D)
            if k in (1,6,42,120):
                check=sum(coeff(j,m,h,D)*sum(F(1,t) for t in range(1,k//j+1)) for j in range(1,k+1))
                test(check==K,'convolution',D=D,m=m,h=h,k=k)
                triples+=1
    print(json.dumps(dict(local=count,convolutions=triples)))

def energy(mutant=False):
    cases=0
    for z in (4,6,8,10):
        for D,E in ((-6,5),(5,-7),(1,0),(11,4)):
            ks=[k for k in range(1,z+1) if gcd(k,D)==1]
            hs=[h for h in range(1,8) if gcd(h,D)==1]
            per=lcm(*ks)
            # Omit the common scalar g(d)/log M. The identity is homogeneous.
            A={k:sum(F(c(k,h),h*phi(k)) for h in hs) for k in ks}
            def W(x):
                return sum(A[k]*c(k,x) for k in ks)
            lhs=sum(W(D*j+E)**2 for j in range(-3,per-3))/per
            rhs=sum(sum(a(k,m,h,D) for k in ks)/(m*h) for m in hs for h in hs)
            cap=rhs*F(99,100) if mutant else rhs
            test(lhs==cap,'period_energy',z=z,D=D,E=E,lhs=lhs,target=cap)
            for m in hs:
                for r in (1,11,11*13,-11*17):
                    test(W(m*r)==W(m),'rough',z=z,m=m,r=r)
            cases+=1
    print(json.dumps(dict(energy=cases)))

def logrange(x):
    # 2 atanh t = log x, x >= 1. Direct geometric majorant of the tail.
    test(x>=1,'log_domain',x=x)
    r=(x-1)/(x+1)
    lo=2*sum(r**j/j for j in range(1,81,2))
    return lo,lo+2*r**81/(81*(1-r*r))

def dbounds(mutant=False):
    a=F(720,999)
    ell=logrange(1/a)[0]
    tri=2*(ell-1+a)+F(2,3)*(ell-3*(1-a)+F(3,2)*(1-a*a)-(1-a**3)/3)
    test(tri>F(97758,10**6),'triangle',tri=tri)
    out={}
    for bnum,goal in ((6,F(15622,10**5)),(7,F(12839,10**5)),(9,F(54 if mutant else 53,10**5))):
        beta=F(bnum,25)
        b=min(beta,F(1,4))
        h=F(1,2)+b
        # Integrate after polynomial division in (1-v), without using the displayed Delta.
        cost=2*(b-b*b/2+2*b*(h-1)+(h-1)**2*logrange(1/(1-b))[0])
        saving=(cost-b*(1+b)/2)/(h*h)
        if bnum==9:
            test(saving>F(11948,10**5),'delta',saving=saving)
        survive=1-2*logrange(1/(1-beta))[1]+saving
        value=(F(97758,10**6)*survive-logrange(F(25,9))[1]+1 if bnum==9
               else logrange(F(33,25))[0]*survive)
        test(value>goal,'D_margin',beta=beta,margin=float(value-goal),goal=goal)
        out[str(beta)]=dict(lower=float(value),margin=float(value-goal))
    print(json.dumps(dict(D=out,triangle=float(tri)),sort_keys=True))

def cbounds(mutant=False):
    T=mesh()
    cap=F(27496,10**6) if mutant else F(1099911,40000000)
    test(T<=cap,'C_mesh',upper=T,cap=cap)
    # Use the author's looser cap to check the conclusion, too.
    v=(logrange(F(33,25))[0]-F(1,20000)-cap)/2
    goal=F(12504,10**5)
    test(v>goal,'C_density',margin=float(v-goal))
    print(json.dumps(dict(C_lower=float(v),margin=float(v-goal),C_stronger=float(v+(cap-T)/2))))
    return T

def negative_t():
    L=10**6
    primes=[q for q in range(64000,64100) if all(q%p for p in range(2,isqrt(q)+1))][:3]
    Q=prod(primes)
    # d=1, a=1-Q, C=2. Truncating t to zero would fail for this triple.
    test(len(primes)==3 and L**12<Q**5 and (Q+L-1)**5<=2**5*L**12,'height',qs=primes)
    test(all(q**4>L**3 and q**100<=L**99 and q**120<L**101 for q in primes),'weights',qs=primes)
    print(json.dumps(dict(L=L,Q=Q,triple=primes)))
    return Q

def control(which,fail):
    {"sign":local,"period":energy,"D":dbounds,"C":cbounds}[which](fail)
    print("CONTROL_OK",which)

def self_test():
    for key,name in (("sign","kernel_sign"),("period","period_energy"),("D","D_margin"),("C","C_mesh")):
        for mode,code,marker in (("--planted",10,"VIOLATION:"),("--control",0,"CONTROL_OK")):
            child=subprocess.run([sys.executable,__file__,mode,key],capture_output=True,text=True)
            print(key,mode,child.returncode,child.stdout.strip(),child.stderr.strip())
            test(child.returncode==code and marker in child.stdout and (code==0 or name in child.stdout),'selftest',key=key)

def main():
    if sys.argv[1:]==["--self-test"]:
        self_test()
    elif len(sys.argv)==3 and sys.argv[1] in ("--planted","--control"):
        control(sys.argv[2],sys.argv[1]=="--planted")
    else:
        local()
        energy()
        dbounds()
        T=cbounds()
        Q=negative_t()
        src=Path(__file__)
        report={"script":src.name,"script_sha256":sha256(src.read_bytes()).hexdigest(),
                "constants":{"T":str(T),"Q":str(Q),"cgoal":"0.12504","Dglobal":"0.00053"}}
        manifest=src.with_name("constants.json")
        if sys.argv[1:]==["--emit"]:
            manifest.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        else:
            test(report==json.loads(manifest.read_text()),"manifest")

if __name__=="__main__":
    main()
