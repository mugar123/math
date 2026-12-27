"""Verifica cotas de soporte mediante intervalos racionales, sin librerías externas."""
from fractions import Fraction as F

c=F(9,25); half=F(1,2)
beta=F("0.5969682832")
assert half<beta<F(3,5) and 1-4*beta**2+2*beta**3>0
a=1-beta
def serie(t,k):
    assert 0<=t<1
    N=90
    lo=sum(t**i/i**k for i in range(1,N+1))
    return lo,lo+t**(N+1)/((N+1)**k*(1-t))
def log(x):
    return serie(1-1/x,1)
def integral(l,r,p,q,b):
    # Integral log((p-qx)/b) dx/x
    assert c<=l<r<=half and p-q*r>=b and p+(1-q)*r<=1
    return (log(r/l)[0]*log(p/b)[0]
            +serie(q*l/p,2)[0]-serie(q*r/p,2)[1])
def cruces(g,b):
    X=(2-g)/3; D=(1-g)/a
    z=max(half+X,D)
    assert z<1
    # max(z-x, 1.5-g-2ax)
    p=1+half-g; q=2*a
    t=(z-p)/(1-q)
    u=min(t,z-b,half)
    v=max(c,t)
    w=min((p-b)/q,half)
    if b>half: assert w<=v
    s=F(0)
    if u>c: s+=integral(c,u,z,1,b)
    if w>v: s+=integral(v,w,p,q,b)
    return s
def check(g,r,b,U):
    g=F(g);b=F(b)
    value=cruces(g,b)
    if r:
        X=max((2-g)/3,(1-g)/(2*a))
        assert c<X<half and b==half
        l=log(X/c)[0]; k=log(half/X)[0]
        value=(l*l+2*l*k+value)/r
    diff=value-(log(1/c)[1]-1+U)
    print('m',r,'b',float(b),'U',float(U),'gamma',float(g),'margen inferior',float(diff))
    assert diff>F(1,10**11)
if __name__=="__main__":
    for ix,U in enumerate((F(0),F(1,50000))):
        check(['0.61946202','0.61927562'][ix],6,half,U)
        check(['0.59751489','0.59741573'][ix],7,half,U)
        check(['0.60196735','0.60194788'][ix],0,'.53',U)
        check(['0.59756320','0.59754355'][ix],0,'.54',U)
