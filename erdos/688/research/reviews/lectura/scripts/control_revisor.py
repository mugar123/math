"""Control independiente del revisor (R85). Reimplementa la regla de §3 desde el texto
con fracciones exactas y la enfrenta a adversarios adaptativos sobre particiones
aleatorias y sobre clases primas reales. Comprueba (6) en todo instante, (8), (9),
(10), M<=1, la cota de huecos y (3). Autoprueba: --plant invierte el signo de F."""
import random, sys
from fractions import Fraction as Q
from math import log, log2

def fail(*m):
    print("FALLO:", *m); raise SystemExit(10)

def play(n, parts, order_fn, adv, delta, plant=False, rng=None):
    X=list(range(n)); labels=list(parts)
    rp={p:max(len(c) for c in parts[p]) for p in labels}
    mp={p:max([1]+[len(R&T) for R in parts[p] for q in labels if q!=p for T in parts[q]]) for p in labels}
    r=max(rp.values()) if labels else 1
    C=log((n+2)*n*n)
    B=lambda m,t:(C*m/float(delta)+2*float(delta)*t)/(1-float(delta))
    M={x:0 for x in X}; V=set(X); G=Q(1)
    F={(p,k):Q(1,n*n) for p in labels for k in range(len(parts[p]))}
    pend=set(labels); D={x:0 for x in X}; hist=[]; missmass=0; Mpre={}
    def pot(): return sum(Q(2)**(-M[x]) for x in V)+G+sum(F.values())
    while pend:
        p=order_fn(pend,hist,rng)
        if pot()>n+2: fail("(6) antes de borrar")
        for k in range(len(parts[p])):
            del F[(p,k)]
        Mpre[p]=dict(M)
        for k,T in enumerate(parts[p]):
            if -sum(M[x] for x in T)>B(mp[p],rp[p])+1e-9: fail("(8)",p,k)
        pend.discard(p)
        def L(R):
            VR=V&R
            return (sum(Q(2)**(-M[x]) for x in VR)
                    +sum(delta*f*len(VR&parts[j[0]][j[1]])/mp[j[0]] for j,f in F.items())
                    -delta*G*len(VR)/r)
        Ls=[L(R) for R in parts[p]]
        g=Ls.index(min(Ls))
        a=adv(p,g,parts,V,hist,rng)
        Rg,Ra=parts[p][g],parts[p][a]
        before=pot()
        if g!=a:
            A=V&Rg; Bs=V&Ra; missmass+=len(Ra)
        else:
            A=set(); Bs=set()
        for x in A: M[x]-=1
        for x in Bs: M[x]+=1
        sgn=-1 if plant else 1
        for j in F:
            T=parts[j[0]][j[1]]
            F[j]*=1+sgn*delta*Q(len(A&T)-len(Bs&T),mp[j[0]])
            if F[j]<=0: fail("positividad")
        G*=1+delta*Q(len(Bs)-len(A),r)
        V-=Ra
        for x in Ra: D[x]+=1
        after=pot()
        if g!=a and after-before!=Ls[g]-Ls[a]: fail("cambio != L(prop)-L(real)")
        if after>before: fail("potencial sube")
        if after>n+2: fail("(6) fin de turno")
        if any(M[x]>1 for x in X) or any(M[x]>0 for x in V): fail("M<=1 / M<=0 en V")
        hist.append((p,g,a))
    W=sum(max(d-1,0) for d in D.values()); h=len(V)
    if sum(M.values())>B(r,n)+1e-9: fail("(9)")
    # (10)
    lhs=sum(M[x]*D[x] for x in X)
    real={p:a for p,g,a in hist}
    rhs=sum(Mpre[p][x] for p in labels for x in parts[p][real[p]])
    # E0 via first coverage
    first={}
    for i,(p,g,a) in enumerate(hist):
        for x in parts[p][a]:
            first.setdefault(x,(i,g!=a))
    E0=sum(1 for x,(i,miss) in first.items() if miss)
    if lhs!=rhs+E0: fail("(10)",lhs,rhs,E0)
    hole=h*log2((n+2)/h) if h else 0.0
    bud=2*W+hole+B(r,n)+sum(B(mp[p],rp[p]) for p in labels)
    if missmass>bud+1e-9: fail("(3)")
    if missmass>E0+W: fail("miss<=E0+W")
    return missmass,W,h,E0

def rand_parts(n,k,rng):
    parts={}
    for p in range(k):
        cells=rng.randint(2,4); lab=[rng.randrange(cells) for _ in range(n)]
        cs=[set(x for x in range(n) if lab[x]==c) for c in range(cells)]
        parts[p]=[c for c in cs if c]
        if len(parts[p])<1: parts[p]=[set(range(n))]
    return parts

def prime_parts(n,c):
    ps=[p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1)) and p>n**c]
    return {p:[set(x for x in range(n) if (x+1)%p==d) for d in range(p)] for p in ps}

# adversarios
def adv_deviate(p,g,parts,V,hist,rng):  # siempre falla, maximiza cobertura nueva
    opts=[k for k in range(len(parts[p])) if k!=g] or [g]
    return max(opts,key=lambda k:(len(parts[p][k]&V),-k))
def adv_deviate_min(p,g,parts,V,hist,rng):  # falla cubriendo lo mínimo
    opts=[k for k in range(len(parts[p])) if k!=g] or [g]
    return min(opts,key=lambda k:(len(parts[p][k]&V),k))
def adv_random(p,g,parts,V,hist,rng): return rng.randrange(len(parts[p]))
def adv_greedy(p,g,parts,V,hist,rng):
    return max(range(len(parts[p])),key=lambda k:(len(parts[p][k]&V),rng.random()))
def ord_random(pend,hist,rng): return rng.choice(sorted(pend))
def ord_inc(pend,hist,rng): return min(pend)
def ord_dec(pend,hist,rng): return max(pend)

if __name__=="__main__":
    plant="--plant" in sys.argv
    rng=random.Random(85)
    runs=0; worst=0
    advs=[adv_deviate,adv_deviate_min,adv_random,adv_greedy]
    for t in range(40 if not plant else 3):
        n=rng.randint(4,14); k=rng.randint(1,4)
        parts=rand_parts(n,k,rng)
        for adv in advs:
            for delta in (Q(1,2),Q(1,3),Q(1,7)):
                play(n,parts,ord_random,adv,delta,plant,rng); runs+=1
    for n,c in ((30,0.3),(40,0.35),(60,0.4)):
        parts=prime_parts(n,c)
        for adv in advs:
            for of in (ord_inc,ord_dec,ord_random):
                mm,W,h,E0=play(n,parts,of,adv,Q(1,3),plant,rng); runs+=1
    print("CONTROL_REVISOR_OK recorridos",runs)
