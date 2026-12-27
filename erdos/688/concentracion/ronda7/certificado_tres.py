"""Comprobación de las regiones para tres bajos y tres altos."""
from fractions import Fraction as F
from certificado import a, c, half, integral, log
for ix,U in enumerate((F(0),F(1,50000))):
 for b,g in [('0.5000',['0.59775465','0.59772635'][ix]),('0.5005',['0.59752495','0.59749663'][ix])]:
    b=F(b);g=F(g); z=(1-g)/a
    assert z<1 and z-b<half and z-c<F('0.639')
    margin=integral(c,z-b,z,1,b)-2*(log(1/c)[1]-1+U)
    print(float(U),float(b),float(g),float(z),float(margin))
    assert margin>F(1,10**10)
