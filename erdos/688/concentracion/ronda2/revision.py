"""Verificación externa de los coeficientes sin cuadraturas ni imports de los certificados."""
from fractions import Fraction as F
from math import comb

def log(q):
    # log q = sum (1 - 1/q)^k / k, para q >= 1
    assert q >= 1
    t=1-1/F(q)
    v=sum(t**k/k for k in range(1,111))
    return v, v+t**111/(111*(1-t))

def integral(a,b,d,B):
    # ∫_a^b log((d-y)/B)/y dy = log(d/B)log(b/a)-Li2(b/d)+Li2(a/d)
    a,b,d,B=map(F,(a,b,d,B))
    assert 0 < a < b < d and d>=B
    x=b/d; y=a/d
    v=sum((x**k-y**k)/(k*k) for k in range(1,111))
    return log(d/B)[0]*log(b/a)[0]-v-x**111/(111**2*(1-x)),log(d/B)[1]*log(b/a)[1]-v

c=F('0.36')
h=F('0.5')
omega=log(1/c)[1]-1
# trece centros mediante estados, codificación en filas de 8 enteros
moves=((0,)*8,(1,0,0,0,0,0,0,0),(0,1,0,0,0,0,0,0),(0,0,1,0,0,0,0,0),
 (2,0,0,1,0,0,0,0),(1,1,0,0,1,0,0,0),(0,2,0,0,0,1,0,0),(1,0,1,0,0,0,1,0),(0,1,1,0,0,0,0,1))
states={(0,)*8}
for _ in range(13):
    states={tuple(map(sum,zip(s,t))) for t in moves for s in states}
assert len(states)==comb(21,8)
zer=0
for j,k,r,ll,lm,mm,lr,mr in states:
    gain=50*j*(k+r)-25*j*(j-1)+425*ll+125*(lm+mm)+58*lr+8*mr-j*(125*ll+50*(lm+mm+lr+mr))
    slack=125*max(0,j+k+r-1)-gain
    assert slack>=0
    zer+=int(slack==0)
print('estados 13',len(states),'igualdad',zer)
x=F('0.422'); l,L=log(x/c); m,M=log(h/x)
A=F(7,5)-L; B=F(3,5)-F(2,5)*L; C=1-F(2,5)*L
assert A>0 and B>0 and C>0 and A*C>B*B and L<F(4,25)
g13=F(2,5)*(integral(c,x,1,x)[0]-L*L/2)+(A*l*l+2*B*l*m+C*m*m)/26-omega
assert g13>F('0.000025')
print('margen 13',float(g13),'lambda',float(L),'det',float(A*C-B*B))
for singles in range(8):
    for doubles in range(8-singles):
        j=singles+2*doubles
        assert j<=14 and 2*j*(j-1)+(18-4*j)*doubles<=14*max(j-1,0)
z=F('0.495'); u,U=log(z/c)
g7=u*u/7+integral(c,z,1,h)[0]/14+(5-2*U)*u*u/98-omega
assert g7>F('0.00052')
print('margen 7',float(g7))
beta=F('0.59696')
a=1/beta
assert F(3,2)<a<2 and a**3-4*a+2>0
for K,D,t in [(4,'0.897','0.638'),(5,'0.929','0.625'),(6,'0.96255','0.612'),(7,'0.9989','0.597'),(9,'0.9986','0.597')]:
    D=F(D); r=h if K<9 else D-c
    gap=integral(c,r,D,c)[0]-K*omega
    assert gap > F('0.00009') and 1-D*(1-beta)>F(t)
    print('pares',K,'margen',float(gap),'exponente',float(1-D*(1-beta)))
d=F('0.907')
corner=-integral(d-h,h,d,h)[0]
assert corner<F('0.01975') and 1-d*(1-beta)>F('0.634')
print('rincón',float(corner))
for x,e,bound in [('0.4342','0.65','0.01992'),('0.435','0.649','0.0194')]:
    x=F(x)
    assert log(h/x)[1]**2 < F(bound) and 1-2*x*(1-beta)>F(e)
    print('límite fila',float(x),float(log(h/x)[1]**2),'exponente',float(1-2*x*(1-beta)))
for K,x,e in [(4,'0.419','0.662'),(5,'0.457','0.631'),(6,'0.48','0.613')]:
    x=F(x); a=F(1,6); b=F(8-K,6)
    for j in range(K+1):
        for k in range(K+1-j):
            assert a*j*(j-1)+b*j*k <= max(0,j+k-1)
    assert b*(K-3)<=1 and a*(K-3)<=1
    I=integral(c,2*x-h,2*x,h)[0] if 2*x>h+c else 0
    gap=a*log(x/c)[0]**2+b*log(x/c)[0]*log(h/x)[0]+I/K-omega
    assert gap > F('0.00004') and 1-2*x*(1-beta)>F(e)
    if K==4: assert gap>F('0.00006')
    print('fila',K,'margen',float(gap),'exponente',float(1-2*x*(1-beta)))
