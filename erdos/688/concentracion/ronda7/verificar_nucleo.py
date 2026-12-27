"""Restricciones de escalas y cotas locales del argumento de las ventanas."""
from fractions import Fraction as F
from certificado import a, half, c, check

for d, limite, theta, g0, g1 in [
    (6, '0.973', '0.02',   '0.61946202', '0.61927562'),
    (7, '0.9995','0.0004', '0.59751489', '0.59741573'),
]:
    Z, theta = F(limite), F(theta)
    for gamma,U in ((g0,F(0)),(g1,F(1,50000))):
        check(gamma,d,half,U)
        g=F(gamma)
        X0=(2-g)/3
        D=(1-g)/a
        X=max(X0,D/2)
        assert c<X<half
        assert half+X<Z and Z+theta<1
        assert max(half+X0,D)<=half+X
        assert 0<2*a<1 and (1+half-g-2*a*(D/2))==half
        assert half+D/2<=half+X
        print('Producto máximo por debajo de', float(Z), 'y exponente combinado', float(Z+theta))

# Con t≥7 la pérdida adicional de tres aristas no excede (t−1)/2.
assert F(3,7-1) <= F(1,2)
assert (7-2)*(7-3)>0
assert F(4-2,4)*F(4-3,4-1)==F(1,6)
assert F(2-1,2)**2==F(1,4)
