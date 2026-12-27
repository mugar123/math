"""Intervalos racionales para la conservación de encuentros bajo perturbación."""
from fractions import Fraction as F

def loglo(x, k=20):
    assert x>=1
    t=(x-1)/(x+1)
    return 2*sum(t**(2*i+1)/(2*i+1) for i in range(k))

def loghi(x, k=20):
    t=(x-1)/(x+1)
    return loglo(x,k)+2*t**(2*k+1)/((2*k+1)*(1-t*t))

def coste_indice(b):
    assert F(18,100) <= b < F(1,4)
    t=2*(1-b)/3
    return (loglo(1/(4*b))/2+2*b-F(1,2)+(1-b)*loglo(2*t)
            -(F(1,2)+b)*loghi(1/(2*(1-t))))

c=F(9,25)
coste_max=loghi(1/c)-1
def coste_relativo(s):
    assert c/2 < s <= F(1,4)
    return loglo(2*s/c)+c/(2*s)-1

if __name__=='__main__':
    for f,coef,descuento in ((coste_indice,'0.19',372),(coste_indice,'0.1904',56),
                             (coste_relativo,'0.224',609),(coste_relativo,'0.2234',85)):
        v=f(F(coef))
        print(f.__name__,coef,'mínimo',float(v),'margen',float(v-coste_max))
        assert v-coste_max > F(descuento,10**6)
    print('Intervalos racionales verificados')
