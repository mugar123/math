"""Certificado de las constantes en treinta.md."""
from fractions import Fraction as F
def log_bounds(x):
    z=(x-1)/(x+1)
    assert 0<z<1
    lo=2*sum(z**i/i for i in range(1,100,2))
    return lo,lo+2*z**101/(1-z**2)
s,S=log_bounds(F(4999,3600))
v,V=log_bounds(F(9999,5001))
w=F(21662,10**6)
assert log_bounds(F(25,9))[1]-1+F(1,10**5)<w
assert F(328304,10**6)<s<S<F(328305,10**6)
a=F('0.0775')
assert a*a/2+(s-a)*(a-a*a/2)>w
assert s/(s-a)<F('1.31')
for k in range(1,31):
    for d in range(1,51):
        for u in range(d+1):
            for i in [0,1]:
                left=1000*d*k+1310*i*d-1000*max(0,u-2*(30-k))
                right=(6120+444*i)*(d+k-1)+(870*d-80*u)*(d-1)
                assert left<=right,(d,k,u,i)
        if k<=28:
            assert d*(100*k+131)<=637*(d+k-1)+82*d*(d-1)
margins=[]
for aa,bb in [('6.12','.87'),('6.564','.79'),('6.37','.82')]:
    margin=s*(v-F('0.0003'))-F(aa)*w-F(bb)*S*S
    assert margin>F(20,10**6)
    margins.append(float(margin))
print(margins)
