# Comprobaciones independientes del revisor (aritmética exacta).
import random, sys
from fractions import Fraction as F
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
bad=0
def disc_max(f,r,c):
    # max sobre intervalos de |sum (r[v≡c]-1) f(v)|
    tot=lo=hi=0
    for v,x in enumerate(f):
        tot+=(r*(v%r==c)-1)*x; lo=min(lo,tot); hi=max(hi,tot)
    return hi-lo
def primes_in(a,b):
    return [p for p in range(max(2,a),b+1) if all(p%d for d in range(2,int(p**.5)+1))]
# 1) criba maximal con f adversaria: indicador de una clase, alternancias, picos
for trial in range(60):
    L=random.randint(40,300); Q=random.randint(5,int(L/2)); rs=primes_in(3,Q)
    if not rs: continue
    r0=random.choice(rs); kind=trial%4
    if kind==0: f=[int(v%r0==1) for v in range(L)]
    elif kind==1: f=[(-1)**v for v in range(L)]
    elif kind==2: f=[random.randint(-5,5) for v in range(L)]
    else: f=[int(v<L//2 and v%r0==0) - int(v>=L//2 and v%r0==0) for v in range(L)]
    d=1+(L-1).bit_length()
    lhs=sum(F(sum(disc_max(f,r,c)**2 for c in range(r)),r) for r in rs)
    rhs=2*d*d*(Q*Q+13*L)*sum(x*x for x in f)
    if lhs>rhs: bad+=1; print("criba falla",L,Q,kind)
# 2) instancia: ley de (2), simetria, E beta exacta, perdida por r ausente
for n,ps in [(400,(7,11,13,17)),(2000,(13,17,19,23,29,31))]:
  for rep in range(6):
    res={p:random.randrange(p) or p for p in ps}
    rows={p:list(range(res[p],n+1,p)) for p in ps}
    lab={x:set() for x in range(1,n+1)}
    for p in ps:
        for x in rows[p]: lab[x].add(p)
    D={x:len(lab[x]) for x in lab}; W=sum(max(0,D[x]-1) for x in lab)
    A=sum(D[x]*(D[x]-1) for x in lab)
    X=lambda p,q:[x for x in rows[p] if q in lab[x]]
    lost=F(0); Eb=F(0); PV=F(0); sym={}
    for p in ps:
      L=len(rows[p]); idx={x:i for i,x in enumerate(rows[p])}
      for q in ps:
        if q==p: continue
        Xpq=X(p,q)
        for x in Xpq:
          others=[y for y in Xpq if y!=x]
          if len(others)==0: continue
          for y in others:
            wy=F(1,A*len(others)); beta=1-F(abs(y-x),p*L); Eb+=wy*beta
            rest=lab[x]-{p,q}
            if not rest: lost+=wy; continue
            for r in rest:
              Xpr=[z for z in X(p,r) if z!=x]
              for z in Xpr:
                wt=wy/len(rest)/len(Xpr); u=y+z-x
                if 1<=u<=n:
                  PV+=wt
                  assert p in lab[u] and not ({q,r}&lab[u])
                key=(p,x,q,y,r,z); sym[key]=sym.get(key,0)+wt
    asym=sum(1 for (p,x,q,y,r,z),v in sym.items() if sym.get((p,x,r,z,q,y))!=v)
    print(n,"W",W,"A",A,"perdida",float(lost),"<=2W/A",float(F(2*W,A)),"Ebeta",float(Eb),"P(V=1)",float(PV),"asimetrias",asym)
    if lost>F(2*W,A) or asym: bad+=1
print("bad",bad)
