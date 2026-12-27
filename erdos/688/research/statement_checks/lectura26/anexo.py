"""B-219. Contraste finito de la regla y dos criterios de selección."""
from itertools import product
import sys

def need(ok,*detail):
    if not ok:
        print("VIOLATION:",*detail)
        raise SystemExit(10)

def site(x,y,b):
    d=x+y
    v=max(d,1)
    k=min(v*d,v+(x-y)**2)
    r=max(0,4*x*y-v)
    p=(x-y)**2-d
    q=(d-b)**2-d-b
    need(k+r==d*v and (d>0)*v<=k<=d*v,"partición",x,y,b)
    return k,r,p,q,v

def rule(mutant):
    eq=0
    count=0
    for x,y,b in product(range(41),range(41),range(97)):
        k,_,p,q,v=site(x,y,b)
        c=4 if mutant else 5
        slack=v*(c*max(0,x+y+b-1)+3*p+q)-2*b*k
        need(slack>=0,"factor",x,y,b,slack)
        eq+=int(slack==0)
        count+=1
    for t in (1,2,17,10**24):
        k,_,p,q,v=site(t,0,2*t)
        need(k==v*t and p==t*t-t and q==t*t-3*t,"crecimiento",t)
    return count,eq

def filter_case():
    # y = suma de los dos aciertos de 3 y 5. R en tercios.
    P=[];R=[]
    for a in range(7):
        fee=reward=0
        for i in range(1,50):
            if i%7!=a:
                continue
            x=int(i%2==0)
            y=int(i%3==0)+int(i%5==0)
            fee+=int(x+y>0)
            _,r,_,_,v=site(x,y,1)
            need((3*r)%v==0,"escala",i)
            reward+=3*r//v
        P.append(fee);R.append(reward)
    need(P==[5,4,5,5,6,5,5] and R==[3,3,5,6,3,6,9],"fibras",P,R)
    need(P.count(min(P))==R.count(max(R))==1,"empate")
    need(P.index(min(P))!=R.index(max(R)),"selección")
    return P.index(min(P)),R.index(max(R))

if __name__=="__main__":
    print("CONTROL_OK",rule("--self-test" in sys.argv),filter_case())
