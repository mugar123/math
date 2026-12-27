"""Comprobaciones exactas de B-135. Python 3, sin dependencias."""
import argparse
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt

def exigir(ok, caso):
    if not ok:
        print("VIOLATION:", caso)
        raise SystemExit(10)

def primos(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]

def geometria(d, fallo):
    c = min(d, 2)
    m = c/(2+c)
    a = 1/(2+c)
    b = F(1,2)+m
    exigir(m == c*a and m <= 2*a and 2*a+b-1 == F(1,2), ("soporte", d))
    # Vectores (m/4, ±sqrt(h²)) de longitud a/2.
    h2 = a*a/4-m*m/16
    exigir(h2 >= 0 and 4*(h2+m*m/16) == a*a, ("vectores", d))
    exigir(2*c*a*a+m*m == m, ("integral", d))
    if d <= 2:
        for i in range(33):
            for j in range(33-i):
                u, v = F(i,64), F(j,64)
                t = 1-u-v
                coste = 2*sum(max(0,z) for z in (a-u,a-v,b-t))
                exigir(coste >= 1+int(fallo), ("dual",d,u,v,coste))

def local(q, paso, modo, i, j):
    base = set(range(q)) if modo != 'vertice' else set(range(1,q))
    def buenas(x):
        return base - ({x,(x+paso)%q} if modo=='color' else {x})
    s = F(len(buenas(i)),len(base))
    r = F(len(buenas(i)&buenas(j)),len(base))/s**2
    return s,r

def residuos():
    for q in primos(31)[1:]:
        for modo in ('vertice','color','punto'):
            vals = range(int(modo=='vertice'),q)
            for p in (range(1,q) if modo=='color' else [1]):
                for i in vals:
                    total = 0
                    for j in vals:
                        s,r = local(q,p,modo,i,j)
                        total += r
                        choque = (i-j)%q in ({0,p,q-p} if modo=='color' else {0})
                        exigir(abs(r-1)<=F(40,q*q)+F(40*choque,q), ("cola",q,p,modo,i,j))
                    exigir(total==len(vals), ("media",q,p,modo,i))

def criba():
    casos = 0
    for n in range(10,24):
        for y in (2,3,5):
            qs = [q for q in primos(n//2) if q>y]
            ps = [p for p in primos(n) if 2*p>n]
            x = 1
            p = ps[0]
            ensayos = list(product(*(range(q) for q in qs)))
            libres = [{i for i in range(1,n+1) if all(i%q!=a for a,q in zip(A,qs))}
                      for A in ensayos]
            for modo in ('vertice','color','punto'):
                if modo=='vertice':
                    datos = [H for H in libres if x in H]
                    vals = [r for r in ps if r+x<=n]
                    grados = [sum(x+r in H for r in vals) for H in datos]
                else:
                    datos = libres
                    vals = range(1,n+1-p) if modo=='color' else range(1,n+1)
                    grados = [sum(i in H and (modo!='color' or i+p in H) for i in vals)
                              for H in datos]
                s = prod((local(q,p,modo,1,1)[0] for q in qs),start=F(1))
                e2 = sum(prod(local(q,p,modo,i%q,j%q)[1] for q in qs)
                         for i in vals for j in vals)*s*s
                exigir(sum(grados)==len(datos)*len(vals)*s, ("media real",n,y,modo))
                exigir(sum(g*g for g in grados)==len(datos)*e2, ("momento real",n,y,modo))
                casos += 1
    return casos

def constantes():
    # H_N-log(N+1) < gamma < H_N-log N. Acotar exp(H_N).
    N = 64
    H = sum(F(1,k) for k in range(1,N+1))
    term = S = F(1)
    for k in range(1,41):
        term *= H/k
        S += term
    sup = S+term*H/(41-H)
    for y in (2,3,5):
        factor = prod(F(q,q-1) for q in primos(y))
        lo, hi = N*factor/sup,(N+1)*factor/S
        exigir(lo>1 and (hi<2 if y<5 else lo>2), ("rango",y))
        print("y",y,"intervalo d (aprox.)",float(lo),float(hi),"margen a 2",float(min(abs(lo-2),abs(hi-2))))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--self-test',action='store_true')
    args = parser.parse_args()
    for i in range(1,33):
        geometria(F(i,8),args.self_test)
    constantes()
    residuos()
    print("CONTROL_OK momentos",criba())

if __name__=='__main__':
    main()
