"""Controles enteros y racionales de B-71. Python 3, sin dependencias."""
from fractions import Fraction as R
from itertools import product
from math import isqrt
import sys


def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def rows(n, primes):
    return {p: [set(range(b or p, n+1, p)) for b in range(p)] for p in primes}


def degree(n, table, labels):
    d = [0]*(n+1)
    for p, b in labels:
        for x in table[p][b]:
            d[x] += 1
    return d


def cross(n, table, e, f):
    a, b = degree(n, table, e), degree(n, table, f)
    c = degree(n, table, set(e) & set(f))
    loss = score = cost = pairs = 0
    for i, j, k in zip(a, b, c):
        z = i*j-k-max(i-1, 0)*max(j-1, 0)
        l = j if i >= 2 else j-k if i else 0
        check(l <= 2*z and z <= l+max(i-1, 0), (i, j, k))
        score += l
        loss += z
        pairs += i*j-k
    for p, r in f:
        other = set().union(*(table[q][h] for q, h in e if q != p))
        cost += len(other & table[p][r])
    check(cost == score, ("solapamiento", e, f))
    check(abs(n*pairs-sum(n*n//(p*q) for p,_ in e for q,_ in f if p != q))
          <= (n+1)*len(e)*len(f), "CRT")
    return cost, loss


def oriented(n, table, e, f):
    a, b = degree(n, table, e), degree(n, table, f)
    u = sum(i for i, j in zip(a,b) if j)
    ab = sum(i*j for i, j in zip(a,b))
    a2 = sum(i*(i-1) for i in a)
    gb2 = sum(max(j-1,0)**2 for j in b)
    check((ab-u)**2 <= (a2+u)*gb2, ("orientación", n, e, f))
    return u


def barrier(planted):
    ps = [p for p in range(101,152) if all(p%d for d in range(2,isqrt(p)+1))]
    n = ps[-1]**2+1
    s = sum(R(1,p) for p in ps)
    p,r,q = ps[:3]
    x = p*r
    d = sum(x%l == 0 for l in ps)
    check(d == 2 and n < p**3, "ejemplo centrado")
    for t in (1, 2, 8, 100):
        sample = s*s*p*r*q/(n*(d+t))
        real = R(q,n)*sum(R(max(j-1,0)*j,j+t) for j in
                         (sum(y%l == 0 for l in ps) for y in range(x%q or q,n+1,q)))
        check(real <= s+R(q*len(ps),n), "cota por fila")
        check(sample >= s*s*p**3/(n*(t+2)), "cota de un átomo")
        if t==1:
            upper = real+R(1,100) if planted else s*s*p*r*q/(n*3)
            check(sample <= upper, f"una pareja, q={q}, muestra={sample}, tope={upper}")
            print(f"átomo={float(sample):.6f} real={float(real):.6f} margen={float(sample-real):.6f}")


def decoder(n, ps, residues, t):
    table = rows(n, ps)
    m = len(ps)
    d = degree(n, table, list(zip(ps,residues)))
    s = sum(R(1,p) for p in ps)
    # Listas uniformes de todos los primos. F agrupa las dos orientaciones.
    cells = [(i,j,x,2*s*s*p*q/(m*m*n))
             for i,p in enumerate(ps) for j,q in enumerate(ps) if i<j
             for x in table[p][residues[i]] & table[q][residues[j]]]
    mass = sum(w for _,_,_,w in cells)
    penalty = sum(w/(d[x]+t) for i,j,x,w in cells)
    slack = R(0)
    for k,p in enumerate(ps):
        for row in table[p]:
            obs = sum(w*p/(d[x]+t) for i,j,x,w in cells if k not in (i,j) and x in row)
            goal = R(p,n)*sum(max(d[x]-1,0) for x in row)
            slack = max(slack,obs-goal)
    z = [[R(b==0) for b in range(p)] for p in ps]
    h = R(1,16)
    steps = 0
    while True:
        grad = [[R(0)]*p for p in ps]
        low = R(0)
        for i,j,x,w in cells:
            rest = [k for k in range(m) if k not in (i,j)]
            f = sum(z[k][x%ps[k]] for k in rest)
            for k in rest:
                grad[k][x%ps[k]] += w/(2+f)
            low += w*f/(d[x]+t)
        y = [max(range(p),key=g.__getitem__) for p,g in zip(ps,grad)]
        gap = sum(max(g)-sum(a*b for a,b in zip(g,v)) for g,v in zip(grad,z))
        if gap <= h:
            break
        eta = h/(2*m*m)
        z = [[(1-eta)*a+eta*(b==u) for b,a in enumerate(v)] for u,v in zip(y,z)]
        steps += 1
        check(steps < 500, "tope local de pasos")
    corr = sum(R(max(d[x]-1,0),n)*sum(v[x%p] for p,v in zip(ps,z)) for x in range(1,n+1))
    check(mass-h-(2*t+2)*penalty <= low <= corr+s*slack, ("gradiente",n,t))
    return steps


def main():
    barrier(sys.argv[1:]==["--self-test"])
    for r, inv, cap in product((12,96,1024), (1,2,128,10000), (1,2,17,1000000000)):
        length = 128*r*max(inv**2, inv*(isqrt(cap-1)+1))
        check(length >= 16*inv**2*r*(4+R(8*cap*r,length)), "concentración")
    u,d,eta = R(369,1000),R(2,100),R(1,1000)
    exponent = max(2*eta,eta+(3*u-1-d+eta)/2)
    check(exponent == R(45,1000), "exponente de muestra")
    print("exponente",exponent,float(exponent))
    count = 0
    for n in (77,78,91,104):
        ps = [3,5,7,11]
        tab = rows(n,ps)
        for rs in product(*(range(p) for p in ps)):
            f = list(zip(ps,rs))
            oriented(n, tab, f[:2], f[2:])
            e = [(3,0),(5,0),(7,0)]
            cross(n,tab,e,f)
            count += 1
        cross(n,tab,e,[(3,0),(3,1),(3,2),(5,1),(7,0),(11,4)])
    steps = [decoder(n,[5,7,11,13],rs,t) for n in (143,171,211,384)
             for rs in ((0,0,0,0),(1,3,7,12)) for t in (1,5)]
    for d,t,b in product(range(2,30),[1,2,7,128],range(61)):
        y = 2+R(b,3)
        check(R(d)/y >= 2-(2*t+y)/(d+t), ("tangente",d,t,y))
    print("perfiles", count, "decodificaciones",len(steps),"pasos",sum(steps))
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
