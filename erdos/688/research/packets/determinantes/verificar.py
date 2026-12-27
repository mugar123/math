"""Controles finitos de B-62. Solo enteros y fracciones para decidir."""
import argparse
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, isqrt

def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)

def primes(lo, hi):
    return [p for p in range(max(2,lo),hi+1)
            if all(p%d for d in range(2,isqrt(p)+1))]

def margins():
    u,v,l,d,g=map(Q,("0.369","0.370","0.9965","0.00025","0.0013"))
    a,b=l-2*v,l-2*u
    mu=3*a-2*v
    values=[a,b,mu,mu-4*d,mu-4*d-6*g,3*v-3*u,Q("0.1")+b,
            Q("0.1")+1-2*u, Q("0.006")+3*Q("0.0004")+Q("0.020")]
    print("exponentes",*(float(x) for x in values))
    check(mu-4*d>Q("0.028") and mu-4*d-6*g>Q("0.020"),"reservas")
    check(v-2*u+2*(v-u)+b < 3*v-2*u and 3*v-3*u < mu-d,"errores")
    check(max(values[5:8])<u-d and values[8]<Q("0.028"),"márgenes")
    check(2*(1-u)-u<3*u and 3*u>1 and 2*b<2*u,"tamaños")

def counts(plant):
    # Para cada P se compara intersección literal con un mayorante
    # racional del error por frecuencias. Se conservan solo residuos centrados.
    ps=primes(17,43)
    checked=zeros=0
    for r in permutations((7,11,13)):
        R=prod(r)
        for lengths in [(2,3,4),(5,5,5),(6,2,3)]:
            err=Q(0)
            for P in ps:
                half=P//2
                inv=[pow(z,-1,P) for z in r]
                bound=Q(0)
                for i,j in product(range(-half,half+1),repeat=2):
                    if i==j==0:
                        continue
                    k=(-(inv[0]*i+inv[1]*j)*r[2]+half)%P-half
                    f=(i,j,k)
                    num=sum(t*(R//z) for t,z in zip(f,r))
                    check(num%P==0,"dual",P,f)
                    if num==0:
                        zeros+=1
                        check(sum(t//z for t,z in zip(f,r))==0 and
                              all(t%z==0 for t,z in zip(f,r)),"cero",r,f)
                    if max(map(abs,f))<min(r):
                        check(num!=0,"numerador",r,f)
                    bound+=prod(Q(L) if t==0 else min(Q(L),Q(P,2*abs(t)))
                                for t,L in zip(f,lengths))/P**2
                for starts in product(range(3),repeat=3):
                    sets=[{(z*t+s)%P for t in range(L)}
                          for z,s,L in zip(r,starts,lengths)]
                    c=len(set.intersection(*sets))
                    diff=abs(Q(c)-Q(prod(lengths),P**2))
                    check(diff<=(0 if plant else bound),"error_Fourier",r,P,lengths,starts,c,diff)
                    checked+=1
                err+=bound
            print("suma_error_mayorada",r,lengths,round(float(err),4)) if r==(7,11,13) else None
    check(zeros>0,"falta caso cero")
    print("cajas",checked,"ceros",zeros)
    # Frecuencias no nulas dentro de la banda de las etiquetas.
    test_ps=primes(41,67)
    for r in combinations(primes(17,37),3):
        for f in product(range(-8,9),repeat=3):
            if not any(f):
                continue
            num=sum(t*(prod(r)//z) for t,z in zip(f,r))
            hits=[P for P in test_ps if num%P==0]
            check(num and prod(hits)<=abs(num),"multiplicidad",r,f,hits)

def geometry():
    cases=0
    for h,k in permutations([i for i in range(-5,6) if i],2):
        c=(k-h,-k,h)
        for starts in product(range(3),repeat=3):
            j=max(range(3),key=lambda i:abs(c[i]))
            mid=[s+50 for s in starts]
            val=sum(t*z for t,z in zip(c,mid))
            sign=1 if val*c[j]>=0 else -1
            mid[j]+=sign*30
            for delta in product((-3,3),repeat=3):
                D=sum(t*(z+e) for t,z,e in zip(c,mid,delta))
                check(abs(D)>=21*max(map(abs,c)),"det",h,k,starts,delta)
                cases+=1
    print("extremos",cases)

def occupancy():
    # m posiciones, t lanzamientos. Comparación de la ley exacta y la recurrencia.
    for m in range(1,6):
        dist=[1]+[0]*m
        for t in range(7):
            hist=[0]*(m+1)
            for seq in product(range(m),repeat=t):
                hist[len(set(seq))]+=1
            check(hist==dist,"ocupación",m,t)
            dist=[0]+[j*dist[j]+(m-j+1)*dist[j-1] for j in range(1,m+1)]
    # Reserva artificial de tres colores. La poda codiciosa conserva
    # al menos una arista por cada 3D de partida.
    edges=list(product(range(2),repeat=3))
    for mask in range(256):
        E=[e for i,e in enumerate(edges) if mask>>i&1]
        D=max(sum(e[i]==x for e in E) for i in range(3) for x in range(2))
        keep=[]
        for e in E:
            if all(all(a!=b for a,b in zip(e,f)) for f in keep):
                keep.append(e)
        check(len(E)<=3*D*len(keep),"poda",mask)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--self-test",action="store_true")
    args=ap.parse_args()
    margins()
    counts(args.self_test)
    geometry()
    occupancy()
    print("CONTROL_OK")
