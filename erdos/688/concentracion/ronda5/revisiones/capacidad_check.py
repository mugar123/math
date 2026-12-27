"""Comprobación independiente de perfiles de capacidad geométrica."""
from bisect import bisect_right
from fractions import Fraction as Q
import json
from pathlib import Path
import math

def logbounds(v):
    k=v.bit_length()-1
    def part(x):
        z=(x-1)/(x+1)
        return sum(2*z**j/j for j in range(1,81,2))
    low=part(Q(v,2**k))+k*part(Q(2))
    return low,low+Q(3*(1+k),3**81)

N=240
rows=json.loads(Path(__file__).resolve().parents[1].joinpath('cap240_12.json').read_text())
mass=[0]*(N+1)
density=[Q(0)]*(N+1)
for row in rows:
    assert all(type(u)==int for u in row)
    k,d,a,b,m,w=row
    assert 12<=k<k+d<=N and m>=0 and w>=0
    mass[k]+=w
    mass[k+d]-=w
    for j in range(m+1):
        for reflect in [False,True]:
            u=a+j*k;v=a+b+j*(k+d)
            if reflect:u,v=N-v,N-u
            i,l=sorted((u,v))
            assert 0<=i<l<=N
            cost=Q(w*d,2*10**10*(l-i))
            density[i]+=cost
            density[l]-=cost
for i in range(1,N+1):
    density[i]+=density[i-1]
    mass[i]+=mass[i-1]
assert mass[-1]==density[-1]==0 and max(mass)<=10**10
lower=min(density[:-1])-logbounds(20)[1]

X=[0,1,2,3,4,5,6,33,38,50]
Y=[120,183,240,292,338,380,417,1372,1432,1432]
A=Q(sum((x-y)*(p+q) for x,y,p,q in zip(X[1:],X,Y,Y[1:])),100)
assert A==Q(50047,50)
slopes=[Q(100*(q-p),x-y) for x,y,p,q in zip(X[1:],X,Y,Y[1:])]
assert all(l>=r>=0 for l,r in zip(slopes,slopes[1:]))
L=math.lcm(*(x-y for x,y in zip(X[1:],X)))
def direct(t,k):
    n,d=t.numerator,t.denominator
    knots=[x*d for x in X]
    val=(k%2)*Y[-1]*d*L
    for i in range(k//2):
        u=50*(d-(k-1-2*i)*n)
        assert 0<=u<50*d
        j=bisect_right(knots,u)-1
        val+=2*(Y[j]*d*L+(Y[j+1]-Y[j])*(u-knots[j])*(L//(X[j+1]-X[j])))
    return Q(val,L*d)
B=1000
cuts=[set([Q(1,j),Q(1,j-1)]) for j in range(2,B+1)]
for x in X[1:-1]:
    for j in range(1,B):
        t=Q(50-x,50*j)
        m=1+(1//t)
        if 2<=m<=B and Q(1,m)<t<Q(1,m-1):
            cuts[m-2].add(t)
tot=0
for m,ts in enumerate(cuts,2):
    vals=[(x,direct(x,m),direct(x,m-1)) for x in sorted(ts)]
    for (x,a,b),(y,c,d) in zip(vals,vals[1:]):
        if (a-b)*(c-d)<0:
            s=(a-b)/(a-b-c+d)
            z=x+s*(y-x)
            h=a+s*(c-a)
            assert h==b+s*(d-b)
            I=((z-x)*(max(a,b)+h)+(y-z)*(h+max(c,d)))/2
        else:I=(y-x)*(max(a,b)+max(c,d))/2
        tot+=math.ceil(10**15*I/A)
upper=Q(tot,10**15)-logbounds(B)[0]+(Q(Y[0],B)+slopes[0]/(4*B**2))/A
print(len(rows),max(mass),float(lower),float(upper),float(upper*A/Y[-1]))
assert lower>Q(14303,100000) and upper<Q(149654,10**6)
