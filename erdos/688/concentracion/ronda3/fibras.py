"""Verificación racional de los seis márgenes de fibras.md."""
from fractions import Fraction as F

def log_bounds(z):
    assert z>=1
    t=(z-1)/(z+1)
    n=12
    lo=2*sum(t**(2*i+1)/(2*i+1) for i in range(n))
    return lo,lo+2*t**(2*n+1)/((2*n+1)*(1-t**2))

def loss(a,u,v):
    return max(0, ((3-a)*u-(2-a)*(1-v))/(1+a), u-(1-v)/2)

for j in range(5):
    for k in range(5-j):
        assert j*(j-1)+4*j*k<=6*max(0,j+k-1)

c=F('0.36')
cap=log_bounds(1/c)[1]-1
for aa,xx,bb,extra in [
    ('11/6','.419','.7232',False),('7/4','.419','.7247',False),
    ('1.675131','.419','.726',False),('11/6','.416762','.7254',True),
    ('7/4','.416824','.7271',True),('1.675131','.416884','.7287',True)]:
    a,x,b=map(F,[aa,xx,bb])
    w=(1-b)/2
    assert loss(a,x,x)<w
    t=log_bounds(x/c)[0]
    value=t*t/6+2*t*log_bounds(F('0.5')/x)[0]/3
    if extra:
        for i in range(1,101):
            u=c+F(3*i,10000)
            top=min((1+w-u)*2/3, ((1+a)*(F('0.5')+w)-(3-a)*u+2-a)/3)
            v=F(int(10**6*top-F('0.1')),10**6)
            if v<=F('0.5'):
                continue
            assert u<=x and u+v<1 and loss(a,u,v)+v-F('0.5')<w
            value+=log_bounds(u/(u-F(3,10000)))[0]*log_bounds(2*v)[0]/4
    print(aa,xx,bb,float(value-cap))
    assert value-cap>F('.000004')
