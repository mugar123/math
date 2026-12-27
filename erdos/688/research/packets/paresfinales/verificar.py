"""B-222. Integer sweep for weighted witness pairs. No input from the optimiser."""
from fractions import Fraction as F
from math import lcm
import sys

def need(ok,*parts):
    if not ok:
        print("VIOLATION:",*parts)
        raise SystemExit(10)

def log_lower(m):
    def partial(a,b):
        u=F(a-b,a+b)
        return sum(2*u**k/k for k in range(1,43,2))
    k=m.bit_length()-1
    return k*partial(2,1)+partial(m,1<<k)

R=100000
Y=10**7
U=10**16
PROF=[[0,1297514],[200,1795584],[400,2221217],[500,2408518],[600,2515059],[800,2695058],[1000,2857042],[1500,3234555],[2000,3602093],[2500,3959656],[3000,4307244],[3500,4644858],[4000,4972498],[4500,5290162],[5000,5597853],[5500,5895568],[6000,6183309],[6500,6461075],[7000,6728867],[7500,6986683],[8000,7234526],[8500,7472393],[9000,7700286],[9500,7918205],[10000,8126149],[10500,8324118],[11000,8512112],[11500,8690132],[12000,8858177],[12500,9016248],[13000,9164344],[13500,9302465],[14000,9430612],[14500,9548784],[15000,9656982],[15500,9755205],[16000,9843453],[16500,9921726],[17000,9980051],[17500,10000000],[45500,10000000],[46000,9871853],[46500,9722234],[47000,9592564],[47500,9482843],[48000,9393071],[48500,9323249],[49000,9273375],[49500,9215051],[50000,9156727]]
PROQ=[[0,873109],[200,1144631],[400,1349417],[600,1520388],[800,1672366],[1000,1810238],[1500,2107433],[2000,2364871],[2500,2619073],[3000,2836756],[3500,3046605],[17000,8712542],[18000,9129522],[19500,9626013],[20000,9751754],[20500,9834503],[21500,10000000],[47500,10000000],[48000,9998640],[48500,9954288],[50000,9706042]]

def certify(data,M,lo,hi,audit=False,mutation=False):
    need(M>=3 and R//2<=lo<hi<=R,"rango")
    X=[x for x,y in data]
    H=[y for x,y in data]
    need(min(H)>=0 and max(H)==Y and X[0]==0 and X[-1]==R//2,"valores")
    X+= [R-x for x in X[-2::-1]]
    H+= H[-2::-1]
    widths=[z-x for x,z in zip(X,X[1:])]
    need(min(widths)>0,"nudos")
    scale=lcm(*widths)
    H=[scale*y for y in H]
    den=scale*Y
    mass=F(sum(w*(a+b) for w,a,b in zip(widths,H,H[1:])),2*R*den)
    slopes=[0]+[(b-a)//w for w,a,b in zip(widths,H,H[1:])]+[0]
    changes=[b-a for a,b in zip(slopes,slopes[1:])]
    var=sum(map(abs,changes))
    need(0<mass<=1 and sum(changes)==0,"área")
    # T=R*t. As T falls through |Xj-Xi|/k, the term at distance k*T
    # crosses knot j. Include the two breakpoints in the payment rule.
    n=len(data)
    lines=range(n)
    events={}
    def add(a,b,jump):
        key=(a*M*M)//b
        if key not in events:events[key]=(a,b,[])
        c,d,updates=events[key]
        need(a*d==b*c,"orden",a,b,c,d)
        if jump is not None:updates.append(jump)
    for x in (lo,hi):add(x,1,None)
    for i in lines:
        for j,c in enumerate(changes):
            a=abs(X[j]-X[i])
            if not a:continue
            val=H[j] if j==0 or j+1==len(X) else 0
            for b in range(1,a*M//R+1):
                add(a,b,(i,val+a*c,-b*c))
    A=H[:n]
    B=[0]*n
    def top(a,b):
        v=b*A[0]+a*B[0];k=0
        for i in range(1,n):
            z=b*A[i]+a*B[i]
            if z>v:v,k=z,i
        return v,k

    def direct(i,p,q):
        # q times the complete score at the interior point T=p/q
        x=q*X[i]
        j=total=0
        for d in range(-(x//p),(q*R-x)//p+1):
            t=x+p*d
            while t>q*X[j+1]:j+=1
            total+=q*H[j]+(t-q*X[j])*slopes[j+1]
        return total

    unit=2*R*den
    def trapezoid(a,b,m,c,d,l):
        return U*(m*d+l*b)*(a*d-b*c)//(unit*(b*d)**2)+1
    def integrate(a,b,m,i,c,d,l,j):
        if i==j:return trapezoid(a,b,m,c,d,l)
        p,q=A[j]-A[i],B[i]-B[j]
        need(q>0 and a*q>=b*p and c*q<=d*p,"cruce")
        h,k=top(p,q)
        if h>q*A[i]+p*B[i]:
            return (integrate(a,b,m,i,p,q,h,k)+integrate(p,q,h,k,c,d,l,j))
        return trapezoid(a,b,m,p,q,h)+trapezoid(p,q,h,c,d,l)
    a,b=R,1
    amount=0
    count=0
    singles=F(0)
    for key in sorted(events,reverse=True):
        c,d,updates=events[key]
        if a*d>b*c:
            inside=(a<=b*hi and c>=d*lo)
            p,q=a+c,b+d
            need(inside==(lo*q<p<hi*q),"banda")
            if audit:
                for i in lines:
                    need(q*A[i]+p*B[i]==direct(i,p,q),"suma en fase",i,p,q)
            if inside:
                singles+=F(a*d-b*c,b*d*R)
            else:
                m,i=top(a,b)
                l,j=top(c,d)
                amount+=integrate(a,b,m,i,c,d,l,j)
            count+=1
        for i,da,db in updates:
            A[i]+=da
            B[i]+=0 if mutation else db
        a,b=c,d
    need(M*a==R*b and singles==F(hi-lo,R),"extremos")
    tail=F(H[0],2*(M-1)*den)+F(R*var,32*M*M*den)
    margin=mass*log_lower(M)-F(amount,U)-singles-tail
    return margin,mass,F(min(H),den),tail,count

def left(data,x):
    for (a,A),(b,B) in zip(data,data[1:]):
        if a<=x<=b:
            return F(A*(b-x)+B*(x-a),b-a)
    raise ValueError("abscisa")

def edge():
    # For p/n>=.92, a paired class has left abscissae x,y with x+y<=.08.
    limit=8000
    inc=[v for x,v in PROF if x<=limit]
    need(inc==sorted(inc) and limit in dict(PROF),"extremo creciente")
    best=max(v+left(PROF,limit-x) for x,v in PROF if x<=limit)
    need(best==9944996 and best<Y,"dos extremos",best)

if __name__=="__main__":
    certify(PROF,5,50000,100000,True,'--self-test' in sys.argv)
    certify(PROQ,5,50000,75000,True,False)
    edge()
    for tag,prof,M,hi,out in [
            ('A',PROF,430,100000,(372820244,8927312679,1297514000,1701984,80364)),
            ('B',PROQ,365,75000,(35738426,8286745897,873109000,1342233,32242))]:
        m,a,v,t,num=certify(prof,M,50000,hi)
        digits=tuple(k*10**10//1 for k in (m,a,v,t))+(num,)
        need(digits==out,"cifras",tag,digits)
        need(m>F(3728 if tag=='A' else 357,100000),"beneficio",tag)
        if tag=='A':
            need(m>F(417,10000)*a,"corte desplazado")
            need(m>F(887,10000)*F(42,100),"porcentaje")
        print(tag,*digits)
    print("CONTROL_OK B-222")
