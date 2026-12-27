"""Contraste independiente del revisor (R89) para §1-§2 y Pajor (§5). Exacto, sin assert."""
import sys, random
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations
from math import prod, log, e

def need(ok,*d):
    if not ok: print("VIOLATION:",*d); raise SystemExit(10)

def subsets(s):
    for k in range(len(s)+1): yield from combinations(s,k)

def run(alph, wts, fams, rng, planted=False):
    I=range(len(alph))
    br=lambda f,p,a: frozenset(x for x in f if x[p]==a)
    @lru_cache(None)
    def d(f):
        best=Q(0)
        for p in I:
            gs=[g for a in range(alph[p]) if (g:=br(f,p,a))]
            if len(gs)<2: continue
            vals=sorted((d(g) for g in gs),reverse=True)
            best=max(best,wts[p]+vals[1])
        return best
    # juego: valor = d(F); predictor optimo vs adversario exhaustivo (orden libre)
    @lru_cache(None)
    def game(f):  # max error forzado por adversario contra el mejor predictor
        best=Q(0)
        for p in I:
            opts=[a for a in range(alph[p]) if br(f,p,a)]
            if len(opts)<2: continue
            v=min(max([wts[p]+game(br(f,p,a)) for a in opts if a!=g]+[game(br(f,p,g)) if br(f,p,g) else Q(-1)]) for g in range(alph[p]))
            best=max(best,v)
        return best
    def compress(f,x,sample,tau):
        ch=[]
        while True:
            for p in sample:
                g=br(f,p,x[p])
                if d(f)-d(g)>=tau[p]*wts[p]: ch.append(p); f=g; break
            else: return ch,f
    def decode(V,labels):
        out={}
        for p in labels:
            o=[a for a in range(alph[p]) if (g:=br(V,p,a)) and d(g)>d(V)-wts[p]]
            if len(o)!=1: return None
            out[p]=o[0]
        return out
    n=0
    for F in fams:
        dF=d(F)
        need(game(F)==dF,"valor",F)
        ball=sum(prod(alph[p]-1 for p in S) for S in subsets(list(I)) if sum(wts[p] for p in S)<=dF)
        need(len(F)<=ball-(1 if planted else 0),"bola",len(F),ball)
        # Pajor: |F| <= #conjuntos pulverizados (alfabeto binario)
        if all(k==2 for k in alph):
            sh=sum(1 for J in subsets(list(I)) if len({tuple(x[p] for p in J) for x in F})==2**len(J))
            need(len(F)<=sh,"pajor")
        certs={}
        for x in F:
            pr=list(I); rng.shuffle(pr)
            tau={p:rng.choice([Q(1),Q(2,3),Q(1,2)]) for p in I}
            ch,V=compress(F,x,pr,tau)
            need(sum(tau[p]*wts[p] for p in ch)<=dF,"masa")
            Vr=frozenset(y for y in F if all(y[p]==x[p] for p in ch))
            need(Vr==V,"interseccion")
            need(decode(V,I)=={p:x[p] for p in I},"decod")
            # muestra parcial arbitraria y supresion de un conjunto arbitrario de no guardados
            smp=[p for p in pr if rng.random()<0.6]
            ch2,V2=compress(F,x,smp,tau)
            need(decode(V2,smp)=={p:x[p] for p in smp},"muestra")
            uns=[p for p in smp if p not in ch2]
            for D in subsets(uns):
                need(compress(F,x,[p for p in smp if p not in D],tau)==(ch2,V2),"borrado",D)
            if all(tau[p]==1 for p in I):
                key=(tuple(sorted(ch)),tuple(x[p] for p in sorted(ch)))
                need(key not in certs,"colision"); certs[key]=x
            n+=1
    return n

def main():
    planted="--self-test" in sys.argv
    rng=random.Random(89)
    tot=0
    for alph,w in [((2,2,2,2),(Q(1,2),Q(1,3),Q(1,5),Q(1,7))),((3,3,2),(Q(1,3),Q(1,5),Q(1,7))),((2,3,2),(Q(1,2),Q(1,2),Q(1,3)))]:
        words=list(product(*(range(k) for k in alph)))
        fams=set()
        for _ in range(600):
            fams.add(frozenset(x for x in words if rng.random()<rng.choice([0.2,0.5,0.8])) or frozenset([words[0]]))
        fams.add(frozenset(words))
        tot+=run(alph,w,sorted(fams,key=lambda f:sorted(f)),rng,planted and alph[0]==3)
    S=log(25/9); f=lambda u:u*log(1/u,2)
    b0=2*(S-1); b1=2*(S-1+1/50000)+f(1/50000)
    print("CONTRASTE_OK casos",tot,"b0=%.7f b1=%.7f fr0=%.5f fr1=%.5f e*0.36=%.5f"%(b0,b1,1-b0/S,1-b1/S,e*0.36))
main()
