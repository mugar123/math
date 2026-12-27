"""Control independiente del revisor: categorías de cifras de B-118 §5 (reglas 1 y 2)
con el conjunto excluido completo U_s = {D(v): |v_j|<=B//20, ||v||^2=s}, para todo s.
Plantado: con --self-test se fusionan las capas diádicas de 'norma superior' en un solo grupo."""
import sys
from itertools import product
from collections import defaultdict
ST="--self-test" in sys.argv
def D(v,B): return sum(d*B**j for j,d in enumerate(v))
def tipo(v,B,s):
    js=[j for j,d in enumerate(v) if abs(d)>B//8]
    if js:
        j=js[0]
        return ("cifra",j,v[j]<0,30*abs(v[j])//B)
    r=sum(d*d for d in v)-s
    if r>0: return ("fuera",0 if ST else r.bit_length()-1)
    if r==0: return ("esfera",)
    return ("dentro",D(v,B)%2)
def run(B,k,smax=None):
    core=list(product(range(-(B//20),B//20+1),repeat=k))
    ss=sorted({sum(d*d for d in v) for v in core if any(v)})
    if smax: ss=ss[:smax]
    full=list(product(range(-(B//2),B//2+1),repeat=k))
    n=0
    for s in ss:
        U={D(v,B) for v in core if sum(d*d for d in v)==s}
        G=defaultdict(list)
        for v in full:
            if D(v,B) not in U: G[tipo(v,B,s)].append(D(v,B))
        for key,vals in G.items():
            Vs=set(vals)
            for a in vals:
                for b in vals:
                    if key[0]=="dentro":
                        bad=(a+b)//2 in U
                    else:
                        bad=(2*a-b) in U
                    if bad:
                        print("VIOLATION",B,k,s,key,a,b); raise SystemExit(10)
                    n+=1
    return n
tot=0
for B,k,sm in ((21,2,None),(41,2,None),(61,2,None),(81,2,None),(21,3,None),(41,3,2)):
    tot+=run(B,k,sm)
print("pares",tot); print("OK")
