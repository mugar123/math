"""Comprobación de las dos garantías con un corte final algo mayor que 1/2."""
from fractions import Fraction as F

def lo(x):
    assert x>=1
    t=(x-1)/(x+1)
    return 2*(t+t**3/3+t**5/5+t**7/7)

a=F('1.675131')
def loss(u,v):
    return max(0, ((3-a)*u-(2-a)*(1-v))/(1+a), u-(1-v)/2)

for j in range(5):
    for k in range(5-j):
        assert j*(j-1)+4*j*k<=6*max(0,j+k-1)

c=F('0.36')
for bb,xx,cap in [('.73','.4158','.51'),('.731','.415','.515'),('.7313','.41475','.515')]:
    b,x,cap=map(F,[bb,xx,cap])
    w=(1-b)/2
    assert loss(x,x)<w
    t=lo(x/c)
    value=t*t/6+2*t*lo(F('0.5')/x)/3
    for i in range(1,101):
        u=c+F(3*i,10000)
        top=min((1+w-u)*2/3, ((1+a)*(F('0.5')+w)-(3-a)*u+2-a)/3)
        v=min(cap,F(int(10**6*top-F('0.1')),10**6))
        if v<=F('0.5'):
            continue
        assert u<=x and u+v<1 and loss(u,v)+v-F('0.5')<w
        value+=2*lo(u/(u-F(3,10000)))*lo(2*v)/3
    print(a,xx,bb,cap,float(value))
    assert value>F('.02167')
