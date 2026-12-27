"""Barrido de las progresiones apoyadas en nudos. Solo cálculo racional."""
import sys
from fractions import Fraction as F
from math import lcm

def need(ok,*parts):
    if not ok:
        print("VIOLATION:",*parts)
        raise SystemExit(10)

def log_bajo(n):
    k=n.bit_length()-1
    def h(p,q):
        z=F(p-q,p+q)
        return 2*sum(z**i/i for i in range(1,39,2))
    return k*h(2,1)+h(n,2**k)

def cert(table,M,R=100000,guard=False,distort=False,display=False):
    xx=[x for x,y in table]+[R-x for x,y in table[-2::-1]]
    fs=[y for x,y in table]+[y for x,y in table[-2::-1]]
    need(xx[0]==0 and 2*table[-1][0]==R and min(fs)>=0,"datos")
    gaps=[x-u for u,x in zip(xx,xx[1:])]
    need(all(g>0 for g in gaps),"malla")
    D=lcm(*gaps)
    yy=[y*D for y in fs]
    a2=sum(g*(p+q) for g,p,q in zip(gaps,yy,yy[1:]))
    need(a2>0,"masa")
    slopes=[0]+[(q-p)//g for p,q,g in zip(yy,yy[1:],gaps)]+[0]
    jumps=[v-u for u,v in zip(slopes,slopes[1:])]
    tv=sum(abs(c) for c in jumps)
    # Cuando T disminuye, al pasar por |x_j-x_i|/d cambia la recta de la fase i.
    # El diccionario ordena todos esos valores sin recurrir a números en coma flotante.
    size=len(table)
    lines=list(range(size))
    A=yy[:size];B=[0]*size
    S=10**16
    events={}
    for i in lines:
        for j,c in enumerate(jumps):
            a=abs(xx[j]-xx[i])
            if not a:continue
            add=yy[j] if j==0 or j+1==len(xx) else 0
            da=add+a*c
            for d in range(1,a*M//R+1):
                key=a*M*M//d
                events.setdefault(key,[]).append((a,d,i,da,-d*c))
    def hit(a,b):
        best,j=b*A[0]+a*B[0],0
        for i in lines:
            v=b*A[i]+a*B[i]
            if v>=best:best,j=v,i
        return best,j
    def area(a,b,m,i,c,d,n,j):
        if i!=j:
            p=A[j]-A[i];q=B[i]-B[j]
            need(q>0 and a*q>=b*p and c*q<=d*p,"corte")
            h,k=hit(p,q)
            if h>q*A[i]+p*B[i]:
                return area(a,b,m,i,p,q,h,k)+area(p,q,h,k,c,d,n,j)
            p0=(m*q+h*b)*(a*q-b*p)
            p1=(h*d+n*q)*(p*d-c*q)
            return (S*p0)//(a2*(b*q)**2)+(S*p1)//(a2*(q*d)**2)+2
        return (S*(m*d+n*b)*(a*d-b*c))//(a2*(b*d)**2)+1
    def direct(i,p,q):
        X=xx[i]
        total=0
        for d in range(-(X*q//p),(R-X)*q//p+1):
            t=X*q+d*p
            j=0
            while t>q*xx[j+1]:j+=1
            total+=q*yy[j]+(t-q*xx[j])*slopes[j+1]
        return total
    amount=0
    a,b=R,1
    m,i=hit(a,b)
    cuts=0
    for key in sorted(events,reverse=True):
        updates=events[key]
        c,d=updates[0][:2]
        if a*d>b*c:
            n,j=hit(c,d)
            if guard:
                p,q=a+c,b+d
                for u in lines:need(q*A[u]+p*B[u]==direct(u,p,q),"valor directo",u,p,q)
            amount+=area(a,b,m,i,c,d,n,j)
            cuts+=1
        for x,r,l,s,t in updates:
            need(c*r==d*x,"orden")
            A[l]+=s
            B[l]+=t if not distort else 0
        a,b=c,d
        m,i=hit(a,b)
    need(M*a==R*b,"extremo")
    # Halla el coste integrado por encima del corte y añade una cota para la cola.
    tail=F(2*R,a2)*(F(yy[0],2*(M-1))+F(R*tv,32*M*M))
    total=F(amount,S)-log_bajo(M)+tail
    if display:print('eventos',cuts,'masa',float(F(a2,2*R*D)),'cola',float(tail),'coste',float(total))
    return total

DATA=[(0, 715343), (70, 1035260), (150, 1194617), (300, 1320728), (600, 1542654), (1000, 1811215), (1500, 2120981), (2000, 2407762), (2500, 2674255), (3000, 2922651), (3500, 3153608), (4000, 3371953), (4500, 3580972), (5000, 3781565), (5500, 3973162), (6000, 4155434), (33000, 13724909), (33400, 13729958), (33800, 13752853), (34300, 13801168), (35000, 13893223), (36000, 14042719), (36500, 14113516), (37000, 14172924), (38000, 14286405), (38500, 14320707), (48900, 14320707), (49200, 14315112), (49500, 14299063), (50000, 14256336)]

if __name__=="__main__":
    from math import factorial
    need(len(DATA)==30,"tamaño")
    neg="--self-test" in sys.argv
    cert(DATA,8,guard=True,distort=neg)
    t=cert(DATA,1550,display=True)
    # Las cifras impresas con float son ilustrativas. Las decisiones son exactas.
    need(t< F(14923041,10**8),"coste")
    exp=sum(F(1,factorial(i)) for i in range(13))
    need(t<F(548988,10**7)*exp,"coeficiente")
    mass=sum((v-u)*(p+q) for (u,p),(v,q) in zip(DATA,DATA[1:]))
    need(mass==1000000014020,"área")
    need(min(v for u,v in DATA)*10**5*10**4>715*mass,"mínimo")
    need(max(v for u,v in DATA)*10**5*10**4<14321*mass,"máximo")
    print("CONTROL_OK",len(DATA),"J<0.14923041","J/e<0.0548988")

