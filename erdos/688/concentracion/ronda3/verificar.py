"""Recuento independiente de los ejemplos y constantes de la tercera ronda."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, log


def primos(n):
    return [p for p in range(2, n+1) if all(p % i for i in range(2, isqrt(p)+1))]


def log_positivo(x, pasos=24):
    """Serie de atanh con cota geométrica de la cola, x racional >= 1."""
    assert isinstance(x, F) and x >= 1
    t = (x-1)/(x+1)
    lo = 2*sum(t**(2*i+1)/(2*i+1) for i in range(pasos))
    return lo, lo + 2*t**(2*pasos+1)/((2*pasos+1)*(1-t**2))


def finito71():
    n, b = 71, 36
    P = [p for p in primos(n) if p > 2]
    I = set(range(1, n+1))
    def fila(p, r):
        return {x for x in I if (x-r) % p == 0}
    H = I - set().union(*(fila(p, b) for p in P if p <= n//2))
    assert H == {4,20,28,32,34,35,37,38,40,44,52,68}
    tope = [max(len(fila(p,r) & H) for r in range(p)) for p in P if p > 29]
    assert tope == [2] + [1]*9 and sum(tope) < len(H)
    a = {p:b for p in P}
    a.update({29:38, 31:35, 37:28, 41:20, 43:32, 47:5, 53:34,
              59:37, 61:7, 67:40, 71:44})
    assert set(a) == set(P)
    assert set().union(*(fila(p, a[p]) for p in P)) == I
    assert {p for p in P if p <= n//2 and (a[p]-b) % p} == {29,31}
    P5 = P[1:]
    assert P5[0] == 5 and sum((n-1)//p+1 for p in P5) == 75
    cotas = []
    for r in range(5):
        S = fila(5, r)
        total = len(S)
        for p in P5[1:]:
            nuevos = max(len(fila(p,s)-S) for s in range(p))
            total += nuevos
        cotas.append(total)
    assert max(cotas) <= 70
    print('n=71 · huecos centrados', len(H), '· capacidad tras fijar 29', sum(tope))
    print('Desde 5 · cotas según el residuo', cotas, '· ε = log(3)/log(71) ≈', round(log(3)/log(71),9))


def terminos():
    # Comprobar la desigualdad asimétrica de energía en todas las clases
    # de tres primos para varias longitudes. El límite es uniforme en a.
    ejemplos = 0
    for P, longitudes in [((5,7,11),(13,19,34)), ((7,11,13),(53,76))]:
        for L in longitudes:
            assert all(p*q > L for p in P for q in P if p != q)
            for vals in product(*(range(p) for p in P)):
                d = [0]*(L+1)
                for p,r in zip(P, vals):
                    for z in range(r or p, L+1, p):
                        d[z] += 1
                V = [x for x,v in enumerate(d) if v]
                N = len(V)
                # Recuento por residuos de la cota superior para z=2x-y.
                sup = 0
                for p,r in zip(P, vals):
                    f = [0]*p
                    for x in V:
                        f[x % p] += 1
                    sup += sum(count*f[(2*i-r) % p] for i,count in enumerate(f))
                assert sup <= N*(N-1+len(P))
                K = (L-1)//(4*max(P))
                assert K**3*len(P)**2 <= N**2*(len(P)+N)
                ejemplos += 1
    print('Ternas ·', ejemplos, 'elecciones de clases verificadas por recuento')


def margenes():
    assert 1-2*F(87,200)*F(3,7) == F(439,700)
    assert 1-2*F(7,50) == F(18,25)
    assert F(7,50)*3 == F(21,50)
    h,w=F(3,550),F(76,550)
    assert h+3*w==F(21,50)
    assert (4*h+w)+(h+3*w)==5*h+4*w==F(29,50)
    assert 1-2*w==F(199,275) > F(723,1000)
    assert w==F(38,275) < F(139,1000)
    assert F(1,2)+F(1,4)-F(1,6)==F(7,12)
    # Radio de la contradicción para la estimación intermedia del 0,7.
    m, beta = F(9,5), F('0.596965')
    h, sigma = F('0.0115'), F('1.4885')
    assert beta*F('1.675131') < 1 and (5+beta)/8 > F('0.69962')
    assert (17*m+69*h+24*F('0.0005'))/7-3 == F('1.4865') < sigma
    assert 6-3*m-sigma*(1-beta) == F('0.0000824025')
    # Masa necesaria para la desigualdad ponderada.
    s = log_positivo(F(7,6))[0]
    t = log_positivo(F(25,21))[0]
    gasto = log_positivo(F(25,9))[1]-1
    assert s*s+4*s*t-6*gasto > F(13,10000)
    for j,k in product(range(101),repeat=2):
        d = j+k
        carga = max(0, j*(j-1)+4*j*k-6*max(d-1,0))
        assert not carga or (j >= 2 and d >= 5)
        assert carga <= 4*d*j
        assert 2*carga <= 3*max(d-4,0)*max(d-1,0)
    assert 2*(F(13,10000)-F(1,10**6))/3 == F(866,10**6)
    kappa = F(502,625)
    assert F(1,2)+kappa/(2+kappa)-47*kappa/48 == F(23,365000) > F(5,100000)
    assert F(768,15) == F('51.2')
    print('Carga crítica · margen > 13/10000 · masa de exceso ≥ 866 por millón')
    print('Construcción por parejas y desplazamientos · margen exacto 23/365000')


if __name__ == '__main__':
    finito71()
    terminos()
    margenes()
