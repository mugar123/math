"""Verificación exacta de los dos certificados locales y las constantes."""
from fractions import Fraction as F
from math import comb

for a in range(1,11):
    for b in range(1,11):
        # Pares ordenados por rango en cada franja, desde el primo menor.
        edges = [(i,j) for i in range(1,a+1) for j in range(1,b+1)]
        cost = sum(max(0,30-comb(i-1,2)*comb(j-1,2)) for i,j in edges)
        assert 13*cost <= 966*(a+b-1)
        sparse = sum(min(i,j)<3 or i+j<11 for i,j in edges)
        assert 12*sparse <= 24*(a+b-1)+7*a*(a-1)
        if a==7 and b==7:
            assert 13*cost == 966*(a+b-1)
# Fuera del cuadrado sólo contribuyen dos casillas por fila o columna añadida.
assert comb(10,2) >= 30 and 2*30*13 <= 966

W=F(21651248,10**9)
Y=30*F(622,10000)-F(966,13)*W
assert Y > F(2571457255,10**10)
print("Sextetos por n, cota inferior:", Y, float(Y))

def log_bounds(x, k=5):
    z=(x-1)/(x+1)
    assert 0<=z<1
    lo=2*sum(z**(2*i+1)/(2*i+1) for i in range(k))
    return lo,lo+2*z**(2*k+1)/(2*k+1)/(1-z*z)

c=F(9,25)
b=F(21,50)
A=log_bounds(b/c)[1]**2
N=128
cuts=[c+(b-c)*i/N for i in range(N+1)]
X=sum(log_bounds(v/u,2)[0]*log_bounds((1-v)/b)[0]
      for u,v in zip(cuts,cuts[1:]))
Z=X-2*W-F(7,12)*A
assert Z>F(4,10000)
print("Once primos por n, cota inferior:", float(Z))
