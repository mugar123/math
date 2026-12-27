"""Controles exactos de B-96. Sin certificados asintóticos."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, lcm, prod
import sys


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def congruence(m, k, D, V, omit=False):
    direct = sum((d*v-k) % m == 0 for d in range(1,D+1) for v in range(1,V+1))
    count = 0
    density = F()
    for g in divisors(gcd(k,m)):
        if omit and g > 1:
            continue
        b = m//g
        for u in range(1,D//g+1):
            if gcd(u,b) == 1:
                residue = (k//g)*pow(u,-1,b) % b
                count += (V-residue)//b + int(residue > 0)
                density += F(1,b)
    ideal = sum(F(gcd(d,m),m) for d in range(1,D+1) if k % gcd(d,m) == 0)
    check(count == direct and ideal == density, "inversa", m,k,D,V,count,direct)


def crt(p,a,h,d,r,s,D,V):
    # C2=0, C1=h, x=s*d2*v
    M=p*d*r
    k=h+d*r*((a-h)*pow(d*r,-1,p)%p)
    b=gcd(s,M)
    count=0
    mass=F()
    if k%b==0:
        m=M//b
        K=(k//b)*pow(s//b,-1,m)%m
        for e in range(1,D+1):
            count+=sum((e*v-K)%m==0 for v in range(1,V+1))
            if K%gcd(e,m)==0:
                mass+=F(V*gcd(e,m),m)
    direct=sum((s*e*v-h)%(d*r)==0 and (s*e*v-a)%p==0
               for e in range(1,D+1) for v in range(1,V+1))
    expected=sum(F(s*V*e,p*lcm(d*r,e*s)) for e in range(1,D+1)
                 if h%gcd(d*r,e*s)==0)
    check(count==direct and mass==expected,"CRT",p,a,h,d,r,s,count,direct,mass,expected)


def sieve(bits,groups):
    vals=[]
    for group in groups:
        hits=[i for i in group if bits[i]]
        vals.append(sum((-1)**k*len(list(combinations(hits,k))) for k in range(3)))
    return prod(vals)


def local(l,h,H):
    # Valoraciones truncadas, la última celda contiene toda la cola.
    m=l**H
    freq=[sum(gcd(x,m)==l**j for x in range(m)) for j in range(H+1)]
    total=F()
    for i,j in product(range(H+1),repeat=2):
        exact=sum(gcd(x,m)==l**i and gcd(x-h,m)==l**j for x in range(m))
        b=F(m*exact,freq[i]*freq[j])
        total+=b*F(freq[i]*freq[j],m*m)
        if max(i,j)<H:
            L=l**max(i,j)
            ok=h%l**min(i,j)==0
            allowed=sum(x%l**i==0 and (x-h)%l**j==0 and
                        x%l**(i+1)!=0 and (x-h)%l**(j+1)!=0
                        for x in range(l*L))
            check(b==F(l**(i+j)*allowed,l*L)*F(l,l-1)**2 and (ok or not b),
                  "local",l,h,i,j)
    check(total==1,"media",l,h,total)


def mobius(a):
    primes=[q for q in divisors(a) if len(divisors(q))==2]
    return (-1)**len(primes) if prod(primes)==a else 0


def filter_pairs():
    total=0
    for h in range(1,51):
        for f in divisors(h):
            coeff=[(f*a,mobius(a)) for a in divisors(h//f)]
            for d in range(1,51):
                check(sum(mu for b,mu in coeff if d%b==0)==int(gcd(d,h)==f),
                      "filtro",h,f,d)
                total+=1
    for q,r in ((11,13),(13,17),(17,11)):
        for a,b in product(range(1,11),repeat=2):
            h=abs(q*a-r*b)
            check(gcd(a,h)==gcd(b,h),"necesidad",q,r,a,b)
    return total


def transfer():
    for values in product(range(4),repeat=6):
        D,H=values[:3],values[3:]
        W=sum(max(d+h-1,0) for d,h in zip(D,H))
        L=sum(d*h for d,h in zip(D,H))
        for a,b in ((D,H),(H,D)):
            check(L*L<=W*sum(x*y*y for x,y in zip(a,b)),"contacto",D,H,W)


def main():
    congruence(6,2,6,6,"--self-test" in sys.argv)
    print("filtros",filter_pairs())
    transfer()
    n=0
    for m in range(1,41):
        for k,D,V in product(range(m),(3,12,23),(4,17)):
            congruence(m,k,D,V)
            n+=1
    t=0
    for a,h,d,r,s in product((1,5,9),range(-5,6),range(1,10),(1,2,3,6),(1,2,3,6)):
        crt(11,a,h,d,r,s,10,19)
        t+=1
    for l,h in product((2,3,5,7),range(1,15)):
        local(l,h,3)
    groups=[range(4),range(4,8)]
    for bits in product(range(2),repeat=8):
        check(sieve(bits,groups)>=int(not any(bits)),"Bonferroni",bits)
    for ps in product((F(0),F(1,3),F(1,2)),repeat=4):
        upper=sum((-1)**k*sum(prod(c) for c in combinations(ps,k)) for k in range(3))
        true=prod(1-p for p in ps)
        check(true<=upper<=true+sum(prod(c) for c in combinations(ps,3)),"criba",ps)
    # Energía después de agrupar por módulo A y separar el término diagonal.
    for A,N in product(range(2,10),range(1,30)):
        f=[(j*j+3*j)%7-3 for j in range(N)]
        energy=sum(sum(f[a::A])**2 for a in range(A))
        corr=sum(x*x for x in f)+2*sum(sum(f[i]*f[i+j] for i in range(N-j))
                                       for j in range(A,N,A))
        check(sum(f)**2<=A*energy and energy==corr,"desplazamientos",A,N)
    U=F(1,3)
    P=F(371,1000)
    R=F(1,5000)
    B=P+U+R-F(229,1000)
    E=max((U+F(231,1000))/2,U/2+B/4+2*R)
    margins=[1-P-F(62,100)-2*R,1-P-U-F(29,100)-2*R,
             F(29,100)-E,F(62,100)-U-F(231,1000)-2*R]
    check(min(margins)>0,"márgenes",margins)
    print("inversas",n,"CRT",t,"exponente",E,float(E),"márgenes",*[float(x) for x in margins])
    print("CONTROL_OK")


if __name__=="__main__":
    main()
