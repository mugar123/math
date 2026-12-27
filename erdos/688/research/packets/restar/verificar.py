"""Control finito de B-126. Solo aritmética exacta en las decisiones."""
from fractions import Fraction as F
from math import isqrt
import sys


def require(ok, *case):
    if not ok:
        print("VIOLATION:", *case)
        raise SystemExit(10)


def envelope(p, D):
    # máximo de la suma de la parábola dividido por D
    l = 1
    while l*(l+1)*p*p < D*D:
        l += 1
    return F(3*l*D*D-l*(l*l-1)*p*p, 2*D**3)


def primitive(a, D):
    return 3*a*a*D-2*a**3


def check(n, m, p, plant=False):
    D = n-m
    weights = [primitive(a+1,D)-primitive(a,D) for a in range(D)]
    require(sum(weights)==D**3, 'normalización', n,m)
    b = envelope(p,D)*m
    if plant:
        b /= 2
    require(b*p <= m*(1+F(p*p*(D+p),2*D**3)), 'cola',n,m,p)
    k = n//m
    q,r = divmod(m,p)
    for residue in range(p):
        def count(a):
            return (a+m-residue)//p-(a-residue)//p
        z = sum(w*count(a) for a,w in enumerate(weights))
        require(z <= b*D**3,'parábola', n,m,p,residue,F(z,D**3),b)
        for lengths in ([count(i*m) for i in range(k)],
                        [sum((i+1+j*k)%p==residue for j in range(m))
                         for i in range(k)] if p>k and all(p%d for d in range(2,isqrt(p)+1)) else []):
            require(all(q<=v<=q+1 for v in lengths)
                    and sum(lengths)<=k*q+(k*r+p-1)//p,'bloques',n,m,p,residue)
        if 2*m>n and m//p>=1 and q*p>m-D and (q+1)*p>=n:
            require(count(0)+count(D)<=2*q+1,'extremos',n,m,p,residue)
        if 2*m>n and p>m and residue==m:
            require(all(count(a)==1 for a in range(D+1)), 'común',n,m,p)


def constant():
    # cota superior de 1/sqrt(j(j+1))
    scale = 10**12
    lower = sum(F(1,j)-F(isqrt(scale**2//(j*(j+1)))+1,scale)
                for j in range(1,1001))-F(1,6)
    require(lower>F(39,100),'delta',lower)
    print('Delta parcial inferior',float(lower),'margen',float(lower-F(39,100)))


if __name__ == '__main__':
    check(6,3,5,sys.argv[1:]==['--self-test'])
    cases = 0
    for n in range(2,32):
        for m in range(1,n):
            for p in range(2,n+1):
                check(n,m,p)
                cases += 1
    constant()
    print('CONTROL_OK',cases)
