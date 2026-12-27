"""Control finito de B-104. Sin dependencias externas."""
import argparse
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def control(ok, label, *values):
    if not ok:
        print("VIOLATION:", label, *values)
        raise SystemExit(10)


def primes(P):
    sieve = bytearray([1]) * (2*P+1)
    for r in range(2, isqrt(2*P)+1):
        if sieve[r]:
            sieve[r*r::r] = bytes((2*P-r*r)//r+1)
    return [q for q in range(P+1, 2*P+1) if sieve[q]]


def digits(P, B, times, negative, first=False):
    Q = primes(P)
    L = 5 * max(times) * P
    m = len(times)
    coords, y = {}, {}
    hits = defaultdict(list)
    for q in Q:
        z = q-P
        u = []
        for j in range(m):
            z, u0 = divmod(z, B)
            u.append(u0)
        coords[q] = tuple(u+[z])
        y[q] = (P//2+z*B**m if first else L//2)-sum(t*v*B**j for j, (t,v) in enumerate(zip(times,u)))
        if first:
            control(0 < y[q] < q, "primer acierto", y[q], q)
        for x in range(1+(y[q]-1)%q, L+1, q):
            hits[x].append(q)
    valid = set(Q)
    for i, t in enumerate(times):
        groups = Counter(v[:i]+v[i+1:] for v in coords.values())
        seen = set()
        for q, v in coords.items():
            x = y[q]+t*q
            control(1 <= x <= L < P*P, "intervalo", q,x,L)
            actual = hits[x]
            size = groups[v[:i]+v[i+1:]]
            inside = 0
            for r in actual:
                w = coords[r]
                diff = tuple(a-b for a,b in zip(v,w))
                dx = x-y[r]-t*r
                formula = diff[-1]*(t+int(first))*B**m+sum((t-u)*diff[j]*B**j for j,u in enumerate(times))
                control(dx == formula and dx%r == 0, "diferencia", q,r)
                control((dx == 0) == (v[:i]+v[i+1:] == w[:i]+w[i+1:]), "fibra", q,r)
                if dx:
                    control(diff not in seen, "vector repetido", i,q,r)
                    seen.add(diff)
                else:
                    inside += 1
            control(inside == size <= B, "cardinal", q,inside,size)
            if size >= 2:
                control(len(actual) < size if negative else len(actual) >= size,
                        "grado frente a fibra", q,x,len(actual),size)
            if size < 2 or len(actual)>2*B:
                valid.discard(q)
        control(len(seen) <= (2*(P//B**m)+1)*(2*B-1)**m, "caja", i)
    control(bool(valid), "sin testigo simultáneo", times)
    print("P", P, "tiempos",times,"primos",len(Q),"grados simultáneos en [2,2B]",len(valid),"ejemplo",min(valid))


def windows():
    Q = primes(9)
    L = 79
    total = 0
    for vals in product(*(range(q) for q in Q)):
        hits = defaultdict(set)
        for q,y in zip(Q,vals):
            for x in range(1+(y-1)%q,L+1,q):
                hits[x].add(q)
        lifted = set()
        for q,y in zip(Q,vals):
            for h in range(1,4):
                for a in range(h):
                    chain = list(range(1+(y-1)%q+a*q,L+1,h*q))
                    for f in range(0,len(chain)-1,2):
                        xx = chain[f:f+2]
                        sets = [hits[x]-{q} for x in xx]
                        control(sets[0].isdisjoint(sets[1]), "pareja duplicada",q,h)
                        for j,Y in enumerate(xx):
                            X = h*q
                            control((X,Y) not in lifted, "colisión",X,Y)
                            lifted.add((X,Y))
                            for i,S in enumerate(sets):
                                for r in S:
                                    control((Y-vals[Q.index(r)]-(j-i)*X)%r==0, "marca",X,Y,r)
                        total += min(map(len,sets))
    control(total>0, "tramos vacíos")
    print("suma de puntuaciones para todas las clases de",Q,total)


def filtration():
    # G = Y²-XZ. Bajo (X,Y,Z)=(U²,UV,V²) las formas son binarias.
    # A es el producto de c rectas Y-Z-lX, reducidas módulo 11.
    count = 0
    for t in range(2,15):
        for c in range(1,6):
            poly = [1]
            for i in range(t//c+1):
                v = t-c*i
                pivots = {}
                for j in range(2*v+1):
                    row = [0]*j+poly+[0]*(2*v-j)
                    for a in range(len(row)):
                        if not row[a]:
                            continue
                        if a not in pivots:
                            pivots[a] = [(x*pow(row[a],-1,11))%11 for x in row]
                            break
                        row = [(x-row[a]*y)%11 for x,y in zip(row,pivots[a])]
                control(len(pivots)==2*v+1, "rango",t,c,i)
                control(2*v+1-max(0,2*(v-c)+1)<=2*c, "salto",v,c)
                count += 1
                for l in range(c):
                    poly = [(-x+y-l*z)%11 for x,y,z in zip(poly+[0,0],[0]+poly+[0],[0,0]+poly)]
    for width in range(1,90):
        for m in range(201):
            q,r = divmod(m,width)
            control(2*width*(width*q*(q-1)//2+q*r+m)>=m*m,"niveles",width,m)
    print("rangos comprobados",count)


def exponents():
    p = F(369,1000)
    u = 1-2*p
    delta = (p-u)/2
    b,c,a,eta = map(F,("0.03","0.02","0.04","0.004"))
    D = u-c+delta-eta
    margins = (2*D-(p-b)-(u-c), (p+c)-(a+2*(p-b)+u-c-2*D))
    control(margins==(b-c-2*eta,2*b-a-2*eta) and min(margins)>0,"márgenes",margins)
    e = F(54,1000)
    control(delta<e and 6*e<p<7*e,"dígitos",e,p)
    control(25*101**2 <= 10**6 and 600*101*2 < 10**12,"constantes")
    for scale in (10**12,10**13,10**15):
        control(369*(scale*(100-8))>3000*800+8*369,"primer determinante",scale)
        control(369*(scale*(400-32))>3000*12800+32*369,"segundo determinante",scale)
    print("umbral",delta,float(delta),"márgenes",margins,tuple(map(float,margins)),
          "exponente condicional",float(1-delta+eta))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    args = parser.parse_args()
    digits(160003,7,(1,2,3,4,5,6),args.self_test)
    digits(5003,7,(1,9,17),args.self_test)
    digits(5003,7,(0,1,3),args.self_test,first=True)
    windows()
    filtration()
    exponents()
    print("CONTROL_OK")
