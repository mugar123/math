"""Verificación racional de los dos certificados. Solo biblioteca estándar."""
from fractions import Fraction as F
from pathlib import Path
import json

def logsmall(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lo = 2*sum(z**i/i for i in range(1,64,2))
    return lo, lo + 2*z**65/(65*(1-z*z))

def logs(x):
    k = 0
    while x > 2:
        x /= 2
        k += 1
    return tuple(a+k*b for a,b in zip(logsmall(x),logsmall(F(2))))

def primal(N,L):
    data = json.loads(Path(__file__).with_name(f'cap{N}_{L}.json').read_text())
    mass = [0]*N
    load = [0]*N
    for row in data:
        assert all(type(u) is int for u in row)
        k,d,a,b,m,w = row
        assert L<=k<k+d<=N and m>=0 and w>=0
        for i in range(k,k+d):
            mass[i] += w
        for j in range(m+1):
            x = a+j*k
            y = x+b+j*d
            assert 0<=x<=N and 0<=y<=N and x!=y
            for i in range(min(x,y),max(x,y)):
                q = F(w*d,2*abs(x-y)*10**10)
                load[i] += q
                load[N-1-i] += q
    assert max(mass)<=10**10
    return min(load)-logs(F(N,L))[1]

profile = [(0,120),(1,183),(2,240),(3,292),(4,338),(5,380),
           (6,417),(33,1372),(38,1432),(50,1432)]
points = [(F(x,100),F(y)) for x,y in profile]
area = sum((v-u)*(p+q) for (u,p),(v,q) in zip(points,points[1:]))
slopes = [(q-p)/(v-u) for (u,p),(v,q) in zip(points,points[1:])]
jumps = [(1-2*u,(s-r)/2) for (u,_),s,r in zip(points[1:],slopes,slopes[1:])]
assert all(c>=0 for _,c in jumps) and slopes[-1]==0

def centered(m,t):
    v = m*points[-1][1]
    for z,c in jumps:
        h = max(0,(m-(z//t))//2)
        v -= 2*c*h*(t*(m-h)-z)
    return v

def dual(N):
    upper = 0
    scale = 10**14
    for m in range(2,N+1):
        a,b = F(1,m),F(1,m-1)
        knots = {a,b}
        for z,_ in jumps:
            d = int(m*z)
            if d>0 and a<z/d<b:
                knots.add(z/d)
        values = [(t,centered(m,t),centered(m-1,t)) for t in sorted(knots)]
        for (u,p,q),(v,r,s) in zip(values,values[1:]):
            avg = (max(p,q)+max(r,s))/2
            if (p-q)*(r-s)<0:
                avg -= abs((p-q)*(r-s))/(2*abs((p-q)-(r-s)))
            upper += int((v-u)*avg/area*scale)+1
    tail = (points[0][1]/N+slopes[0]/(4*N*N))/area
    return F(upper,scale)-logs(F(N))[0]+tail

if __name__=="__main__":
    lo, hi = primal(240,12), dual(1000)
    print("C entre",float(lo),"y",float(hi))
    assert lo>F(14303,100000) and hi<F(149654,1000000)
