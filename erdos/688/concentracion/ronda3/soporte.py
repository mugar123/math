"""Verifica con aritmética racional los márgenes de soporte.md."""
from fractions import Fraction as F

def log_bounds(z):
    assert z >= 1
    t = (z - 1) / (z + 1)
    n = 30
    lo = 2 * sum(t**(2*i+1)/(2*i+1) for i in range(n))
    return lo, lo + 2*t**(2*n+1)/((2*n+1)*(1-t**2))

def row_cost(u, v):
    return max(u/3, u-(1-v)/2)+max(v,F('0.5'))-F('0.5')

x, c, b = map(F, ['0.41699','0.36','0.722'])
assert row_cost(x,x)<(1-b)/2
for j in range(5):
    for k in range(5-j):
        assert j*(j-1)+4*j*k<=6*max(j+k-1,0)
l = log_bounds(x/c)[0]
a = log_bounds(F('0.5')/x)[0]
total = l**2/6+2*l*a/3
prev = c
for u,v,ex in [('0.36725','0.51449','0.138985'),('0.3745','0.50966','0.138990'),('0.38175','0.50483','0.138995')]:
    u,v,ex=map(F,[u,v,ex])
    assert prev<u<=x and F('0.5')<v and u+v<1
    assert row_cost(u,v)==ex<(1-b)/2
    total += log_bounds(u/prev)[0]*log_bounds(2*v)[0]/4
    prev=u
cost=log_bounds(1/c)[1]-1
assert total>F('0.0216678') and cost<F('0.0216513')
assert total-cost>F('0.000015')
print(float(total), float(cost), float(total-cost))
