"""Cotas racionales inferiores para las dos separaciones de rigidez_anclas.md."""
from fractions import Fraction as F

def lo(x):
    assert x >= 1
    t = (x - 1) / (x + 1)
    return 2 * sum(t**(2*i+1)/(2*i+1) for i in range(10))

def hi(x):
    t = (x - 1) / (x + 1)
    return lo(x) + 2*t**21/(21*(1-t*t))

c = F(9,25)
capacity = hi(1/c) - 1
margin0 = (1-c)*lo(F(16,15)) + F(1,25)*(lo(F(5,3))-1) - capacity
assert margin0 > F(86,10**6)

# Riemann inferior por cotas separadas del numerador y 1/(x(1−x)).
N = 256
h = (F(1,2)-c)/N
lower = F(0)
for i in range(N):
    x = c+i*h
    w = 1-c/x
    upper = x+h
    lower += h*w/(1+16*w)/(upper*(1-upper))
margin8 = lower-capacity
assert margin8 > F(15,10000)
print(float(margin0),float(margin8))
