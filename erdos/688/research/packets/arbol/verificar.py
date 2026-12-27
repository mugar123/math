"""Ensayos finitos de separación por residuos. Todo el cálculo usa enteros."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
import sys

def need(ok,*data):
    if not ok:
        print("VIOLATION:",*data)
        raise SystemExit(10)

def valuation(d,s):
    u=0
    while d%s==0:
        u+=1
        d//=s
    return u

def tangents():
    beta=Q(2849,4772)
    need(Q(59696829,10**8)<beta<Q(641,1000),"exponente")
    need(Q(4772,2849)+Q(1,38000)<Q(67,40),"umbral")
    value=lambda x: 1-4*x*x+2*x**3
    need(value(Q(59696828,10**8))>0>value(Q(59696829,10**8)),"raíz")
    n=0
    for a,b,hi in ((2,1,55),(7,6,36),(5,2,36),(4772,2849,10)):
        c=min(b,a-b)
        for x in range(1,hi+1):
            for m in range(1,x+1):
                # (1-c/b(1-m/x))^b >= (m/x)^(a-b)
                need((b*x-c*(x-m))**b*x**(a-b) >= m**(a-b)*(b*x)**b,
                     "tangente",a,b,x,m)
                n+=1
    return n

def test(s,K,delta,plant):
    # rho=1/2, L=8, k=2, alfa=2, b=1.
    L=8
    need(4*L*s>K>=2*L*s and s>=16,"S")
    directions=[(h+1)*s**u for h in range(4) for u in range(7)]
    if delta==0:
        directions=[d*s**2 for d in directions]
    marked=set()
    rows={}
    for i,d in enumerate(directions):
        base=(0,-d*K//2,(-1)**i*(s+2*i+1))[delta]
        ts=[t for t in range(K) if (t*t+i*t+i+delta)%11<8]
        ts=sorted(set(ts).union(range((K+1)//2)))
        need(2*len(ts)>=K,"densidad")
        marked.update(base+t*d for t in ts)
        rows[d]=(base,ts)
    nodes=defaultdict(list)
    for idx,(d,(x,ts)) in enumerate(rows.items()):
        u=valuation(d,s)
        if plant and u>0:u-=1
        mod=s**u
        i=x%mod
        need(len({(x+t*d)%(s*mod) for t in range(s)})==s,"biyeccion",s,u,d)
        need(all((x+t*d)%mod==i for t in ts),"padre")
        nodes[u,i].append(d)
    current=Counter({0:len(marked)})
    charge=0
    for u in range(max(j[0] for j in nodes)+1):
        mod=s**u
        nxt=Counter(x%(mod*s) for x in marked)
        diff=sum(v*v for v in current.values())-sum(v*v for v in nxt.values())
        cost=0
        for (lvl,i),ds in nodes.items():
            if lvl!=u:continue
            children=[i+j*mod for j in range(s)]
            sizes={j:nxt[j] for j in children}
            heavy=max(children,key=sizes.get)
            h=current[i]-sizes[heavy]
            need(h*h<=current[i]**2-sum(x*x for x in sizes.values()),"descenso")
            cost+=h*h
            trophies=defaultdict(set)
            good=Counter()
            for d in ds:
                a,ts=rows[d]
                m=set(ts)
                count=0
                for r in range(s):
                    block=list(range(r,K,s))
                    need(2*L<=len(block)<=4*L,"bloque")
                    zs=[a+t*d for t in block if t in m]
                    if 8*len(zs)<len(block):continue
                    j=(a+r*d)%(s*mod)
                    need(j in sizes and len(zs)>=2 and all(z in marked and z%(s*mod)==j for z in zs),"hijo")
                    step=zs[1]-zs[0]
                    need(step%(s*d)==0 and 1<=step//(s*d)<=4*L,"paso")
                    good[j]+=1
                    trophies[j].add(step)
                    count+=1
                need(8*count>=s,"buenas")
            need(sum(good[j] for j in children if j!=heavy)*16>=s*len(ds),"hermanos")
            for j in children:
                need(good[j]<=4*L*len(trophies[j]) and len(trophies[j])<=sizes[j]**2,
                     "diferencias")
            need(h*h*16**2*4*L>=s*s*len(ds),"cuenta local")
        need(cost<=diff,"nivel")
        charge+=cost
        current=nxt
    need(len(marked)**2>=charge and charge*16**2*4*L>=s*s*len(directions),"balance")
    return len(marked),len(nodes)

def main():
    if sys.argv[1:]==["--self-test"]:
        test(17,272,0,True)
        raise SystemExit("No se detectó la alteración")
    need(len(sys.argv)==1,"uso")
    out=[test(s,K,d,False) for s in (17,19,23,29) for K in (16*s,24*s,32*s-1)
         for d in range(3)]
    print("partidas",len(out),"marcas distintas por partida, sumadas",sum(v[0] for v in out))
    print("nodos con pasos",sum(v[1] for v in out),"tangentes",tangents())
    print("CONTROL_OK")

if __name__=="__main__":
    main()
