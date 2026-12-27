"""Verificación exacta de los exponentes de dispersión y del margen de presión."""
from fractions import Fraction as Q
from math import factorial

def log_interval(x):
    """Serie de atanh con resto geométrico para x >= 1."""
    assert x >= 1
    z = (x - 1) / (x + 1)
    lo = 2 * sum(z**i / i for i in range(1, 120, 2))
    return lo, lo + 2*z**121/(121*(1-z*z))

e_lo = sum(Q(1, factorial(j)) for j in range(26))
e_hi = e_lo + Q(27,26*factorial(26))
c_lo, c_hi = 1/e_hi, 1/e_lo
assert Q('.36787944') < c_lo < c_hi < Q('.36787945')
assert Q('.14303')*c_lo > Q('.05261')
assert Q('.149654')*c_hi < Q('.05506')

def omega(u,v,eta,method):
    a,b = 3*v-1, 1-2*u
    assert Q(1,3)<u<=v<Q(1,2) and 0<=eta<u
    if method == 'simples':
        return max(a/2, a+(b-v+eta)/8, (a+(b-3*eta)/8)*2/3)
    if method == 'pares':
        return max(a/2, a+(b-v+eta)/4, a/2+(b-eta)/8)
    assert method == 'pares refinados'
    return max(a/2, a+(b-v+eta)/4, (2*a+b-eta)/6)

def check():
    for c in (c_lo,c_hi):
        for method, eta, goal, lower, upper in [
            ('simples', Q(0), (13-22*c)/6, '.8177753','.8177754'),
            ('simples', (7-19*c)/9, (46-85*c)/18, '.8183470','.8183471'),
            ('pares', (3-8*c)/3, (12-19*c)/6, '.8350484','.8350485'),
            ('pares refinados', (7-19*c)/5, (9-13*c)/5, '.8435134','.8435135')]:
            assert 1-2*omega(c,c,eta,method)==goal and Q(lower)<goal<Q(upper)
        assert Q('.8963616') < 2-3*c < Q('.8963617')
        assert Q('.9481808') < (3-3*c)/2 < Q('.9481809')
    u,v=Q('.36788'),Q('.36790')
    assert c_hi < u < v
    assert 1-2*omega(u,v,Q('.00114'),'simples') > Q('.8182')
    assert 1-2*omega(u,v,Q('.01892'),'pares') == Q('.83497')
    assert 1-2*omega(u,v,Q('.001972'),'pares refinados') == Q('.843444')
    v=Q('.367881')
    assert omega(u,v,Q('.0020518'),'pares refinados')<Q('.078246')
    assert Q('.8435')+2*Q('.078246')<1
    eta=Q('.000008')
    assert v-u<eta/4 and eta<(3*u-1)/2
    assert 1-2*(2*v-(1+u)/2+eta)==Q('.896340')
    bands = list(map(Q,['.36','.38','.3865','.388']))
    for u,v in zip(bands,bands[1:]):
        assert omega(u,v,0,'pares refinados')<Q('.1238')
    assert Q('.752') + 2*Q('.1238') < 1 < Q('.752')+2*Q('.125')
    low = log_interval(Q(25,18))[0]**2 - log_interval(Q(125,97))[1]**2 - 2*(log_interval(Q(25,9))[1]-1)
    assert low>Q('.00029')>Q('.00028')>2*Q(27,200000)
    assert (3-3*Q('.36'))/2 == Q('.96')
    print('Exponentes comprobados con fracciones. Margen de presión superior a',float(low-Q(1,10**14)))

if __name__=='__main__':
    check()
