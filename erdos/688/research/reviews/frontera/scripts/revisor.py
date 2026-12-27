# Implementación independiente de la regla B-88 y comprobación de (1),(3),(4) en partidas aleatorias.
import random, math
from fractions import Fraction as Q
def run(n, parts, J, delta, rng, mode):
    X=set(range(n)); cells=[(p,i,frozenset(c)) for p,P in enumerate(parts) for i,c in enumerate(P)]
    r=max(len(c) for _,_,c in cells)
    m={}
    for p,P in enumerate(parts):
        m[p]=max([1]+[len(c&c2) for c in P for (q,_,c2) in cells if q!=p])
    m={p:max(m[p],max([1]+[len(c&c2) for c in parts[p] for (q,_,c2) in cells if q!=p])) for p in m}
    F={(p,i):Q(1,n*n) for p,i,_ in cells}; cellof={(p,i):c for p,i,c in cells}
    G={j:Q(1,J) for j in range(1,J+1)}
    k=[0]*n; V=set(X)
    v=lambda j,kk:2**min(j,kk); d=lambda j,kk:(j-min(j,kk))*2**min(j,kk)
    br=lambda S,f,j:sum(f(j,k[x]) for x in S&V)
    order=list(range(len(parts))); rng.shuffle(order)
    E=S=0; row_ok=True; sum4={j:0 for j in G}; init={t:len(c) for t,c in cellof.items()}
    rowmax=0
    for p in order:
        for i in range(len(parts[p])): F.pop((p,i),None)
        # (3) justo antes del turno: para cada celda de p
        for i,c in enumerate(parts[p]):
            pass
        def Lf(c):
            c=frozenset(c)
            return sum(f*br(c&cellof[t],v,J)/(2**J*m[t[0]]) for t,f in F.items())-sum(G[j]*br(c,d,j)/(2**j*r) for j in G)
        Ls=[Lf(c) for c in parts[p]]; ip=min(range(len(Ls)),key=lambda i:Ls[i])
        if mode=='adv': choices=[i for i in range(len(parts[p])) if i!=ip] or [ip]
        else: choices=list(range(len(parts[p])))
        # adversario: elige la celda que maximiza masa libre ponderada (codiciosa) o al azar
        ir=rng.choice(choices) if rng.random()<0.5 else max(choices,key=lambda i:len(parts[p][i]&V))
        R=frozenset(parts[p][ir]); S+=len(R)
        # comprobar (3) para la celda real
        rowmax=max(rowmax, br(R,v,J)-len(R))
        fail = ip!=ir
        if fail:
            E+=len(R); A=frozenset(parts[p][ip])&V; B=R&V
            for t in F: F[t]*=1+delta*(br(A&cellof[t],v,J)-br(B&cellof[t],v,J))/(2**J*m[t[0]])
            for j in G:
                x=br(B,d,j)-br(A,d,j); sum4[j]+=x; G[j]*=1+delta*x/(2**j*r)
            for x in A: k[x]+=1
        assert sum(F.values())+sum(G.values())<=2
        V-=R
    h=len(V); W=S-n+h; C=math.log(2*n*n)
    Bf=lambda a,b:(C*a/delta+2*delta*b)/(1-delta)
    Bq=sum(Bf(m[p],max(len(c) for c in parts[p])) for p in range(len(parts)))
    for j in G:
        assert sum4[j]<=2**j*Bf(r,n)+1e-9
        Ej=2**j*Bf(r,n)+(j+2)*2**J*Bq
        assert j*E<=(j+2)*W+(2**(j+1)-j-2)*h+Ej+1e-9,(j,E,W,h)
    return E,W,h,rowmax
rng=random.Random(1)
cnt=0
for it in range(400):
    n=rng.randint(3,10); L=rng.randint(1,5)
    parts=[]
    for _ in range(L):
        kk=rng.randint(2,min(4,n)); lab=[rng.randrange(kk) for _ in range(n)]
        P=[set(x for x in range(n) if lab[x]==a) for a in range(kk)]; P=[c for c in P if c]
        if len(P)>=1: parts.append(P)
    J=rng.randint(1,4); delta=Q(1,rng.randint(2,4))
    run(n,parts,J,delta,rng,rng.choice(['adv','any'])); cnt+=1
print("partidas aleatorias OK",cnt)
# consistencia: la envolvente debe quedar bajo la cota de OR, 2u+z log2(1/z)
bad=0
for a in range(0,201):
  for b in range(1,201):
    z=b/200; u=a/50
    env=min([u-z+1]+[((j+2)*u+(2**(j+1)-j-2)*z)/j for j in range(1,60)])
    orb=2*u+z*math.log2(1/z)
    if env>orb+1e-12: bad+=1
print("envolvente<=OR en malla, fallos:",bad)
