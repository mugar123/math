"""Verifica los ocho términos de Pascadi, Corollary 4.8, para la adenda de fracciones.md."""
from fractions import Fraction as F
z,d,t=F('.532'),F('.40'),F(7,64)
for x in (F(1,2),z):
    for y in (F(1,2),z):
        for a in (F(0),x+y-1+F('.00001')):
            terms=[(d+a)/2-z,(d+a)/16-z*(1-2*t)/4,-z/12-a/3,
                   (d-4*z-7*a)/32,-z*(1-2*t)/(12-28*t)-a*(2-7*t)/(6-14*t),
                   (d-4*z*(1-2*t)-(7-56*t)*a)/(16*(2-7*t)),
                   -z*3/28-a*(2-7*t)/(14-28*t),
                   (3*d+a*(56*t-5)-12*z*(1-2*t))/(16*(5-14*t))]
            e=z-(x+y)/2+a+max(terms)
            print(x,y,a,e,float(e))
            assert e < F('-.00017')
