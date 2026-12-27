"""Cálculos exactos para la extensión de clases aleatorias, B-73."""
from fractions import Fraction as R
from itertools import product, permutations, combinations
import sys
from math import prod

def test(cond, msg):
    if not cond:
        print("VIOLATION:", msg)
        raise SystemExit(10)

def log_interval(x, n=20):
    y = (x-1)/(x+1)
    test(0 <= y < 1, 'dominio de la serie')
    lo = 2 * sum(y**(2*i+1)/(2*i+1) for i in range(n))
    return lo, lo + 2*y**(2*n+1)/((2*n+1)*(1-y*y))

def constants(neg):
    for b,left,right in [(R(51,100),2305803153,2305803154),(R(9,20),1611938430,1611938431)]:
        lo,hi = log_interval(1/b)
        m = R(9,25)/b
        test(R(left,10**10) < m*(1-hi) <= m*(1-lo) < R(right,10**10),'extensión')
        print('b',b,'fracción límite o inferior',float(m*(1-hi)))
    lo,hi=log_interval(R(29,24))
    test(hi**3/6<R(2,1000),'cota de ternas')
    rate = 12*(R(12,17)*lo**4/24-R(2,1000)/5000)
    hi_rate=12*(R(12,17)*hi**4/24-R(2,1000)/5000)
    test(R(44,100000) < rate <= hi_rate < R(45,100000),'margen doble')
    test(rate > R(45 if neg else 44,100000),'tasa garantizada de intercambios')
    print('intercambios',float(rate))

def rows(n, q, b):
    return {i for i in range(1,n+1) if i%q==b}

def martingale():
    count=0
    for q in (1,7,11):
        for b in range(q):
            full=rows(47,q,b)
            L=len(full)
            for ps in permutations((2,3,5)):
                surv=[full]
                for i,p in enumerate(ps):
                    following = prod(R(s-1,s) for s in ps[i+1:])
                    cap=(L+p-1)//p
                    nxt=[]
                    for U in surv:
                        vals=[len(U & rows(47,p,v)) for v in range(p)]
                        J=R(len(U),p)
                        test(max(vals)<=cap and sum(vals)==len(U),'clases sobre una progresión')
                        diffs=[(J-a)*following for a in vals]
                        test(sum(diffs)==0 and max(map(abs,diffs))<=cap,'incremento')
                        test(sum(d*d for d in diffs)/p<=cap*R(L,p),'varianza')
                        nxt.extend(U-rows(47,p,v) for v in range(p))
                        count+=1
                    surv=nxt
                test(R(sum(map(len,surv)),len(surv))==L*prod(R(p-1,p) for p in ps),'esperanza final')
    return count

def completions():
    cases=0
    for n in (17,23,24):
        Z=set(range(1,n+1))
        for a,b in product(range(2),range(3)):
            U=Z-rows(n,2,a)-rows(n,3,b)
            maxima=sum(max(len(U&rows(n,q,k)) for k in range(q)) for q in (5,7,11))
            upper=sum(len(U&rows(n,q,0)) for q in (5,7,11))
            holes=[len(U-rows(n,5,s)-rows(n,7,t)-rows(n,11,v))
                   for s,t,v in product(range(5),range(7),range(11))]
            test(len(U)-maxima<=min(holes)<=holes[0]==len(U)-upper,'límites de la mejor extensión')
            cases+=len(holes)
    return cases

def switches():
    for s,t in product(range(361,436),repeat=2):
        test(any(507-3*k<s<=510-3*k and 360<t<=360+3*k for k in range(25,50)),'extremos de celdas')
    labels=(2,3,5,7)
    for d in (True,False):
        es=[(a,b) for a,b in permutations(labels,2) if (a<b)==d]
        test(len(es)==6,'seis filas')
        pairs=[(e,f) for e,f in combinations(es,2) if set(e).isdisjoint(f)]
        test(len(pairs)==3 and len(set(x for pair in pairs for x in pair))==6,'emparejamiento único')

if __name__=="__main__":
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    constants(bool(sys.argv[1:]))
    switches()
    print("CONTROL_OK nodos",martingale(),"extensiones",completions())
