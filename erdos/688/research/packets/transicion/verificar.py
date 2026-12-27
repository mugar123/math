"""Control exacto del recorte por clase y las dos etapas del redondeo."""
import sys
from itertools import product, combinations
from fractions import Fraction as F
from math import prod, comb
def exigir(test,*args):
    if not test:
        print("VIOLATION:",*args)
        raise SystemExit(10)

def intervalos():
    total=0
    for ns in product(range(5),repeat=5):
        h=sum(ns)
        top=(h+3)//4
        counts=[0]*5
        for offset in range(4):
            k=0
            marks=[]
            for i,a in enumerate(ns):
                if (offset-k)%4<a:
                    marks.append(i)
                    counts[i]+=1
                k+=a
            exigir(len(marks)<=top,"rango",ns)
        exigir(tuple(counts)==ns,"marginales")
        total+=1
    return total

def subconjuntos(H):
    for k in range(len(H)+1):
        for S in combinations(sorted(H),k):
            yield frozenset(S)

def restriccion(alterar):
    X=set(range(1,8))
    P=(3,5,7)
    r=F(3,10)
    pesos={}
    for p in P:
        for a in range(p):
            row={i for i in X if i%p==a}
            # Dos puntos como máximo, marginal constante dentro de la fila.
            q=F(len(row),2)
            for U in subconjuntos(row):
                if abs(len(U)-q)<=F(1,2) and len(U)>0:
                    pesos[p,U]=F(1,p*comb(len(row),len(U))*(2 if q.denominator==2 else 1))
    carga=sum(F(1,2*p) for p in P)
    exigir(all(sum(w for (p,U),w in pesos.items() if i in U)==carga for i in X),"carga")
    exigir(carga>r,"exceso")
    z=r/carga
    fin={}
    for (p,U),w in pesos.items():
        for V in subconjuntos(U):
            if V:
                fin[p,V]=fin.get((p,V),0)+w*z**len(V)*(1-z)**(len(U)-len(V))
    exigir(all(sum(w for (p,U),w in fin.items() if i in U)==r for i in X),"reducción")
    puntos={i:0 for i in X}
    primos={p:0 for p in P}
    for H in subconjuntos(X):
        prob=r**len(H)*(1-r)**(len(X)-len(H))
        for (p,U),w in fin.items():
            if U<=H:
                v=prob*w/r**(len(U)-int(alterar))
                primos[p]+=v
                for i in U:
                    puntos[i]+=v/r
    exigir(all(t==1 for t in puntos.values()),"grado condicionado",puntos[1])
    for p in P:
        exigir(primos[p]==sum(w for (q,U),w in fin.items() if p==q)<=1,"grado primo")
    return len(fin)

def una_ronda(alterar):
    xs=set(range(5))
    edges=[({0,1,2},F(1,4)),({1,3},F(1,3)),({0,2,4},F(2,7)),({2,3},F(2,5))]
    K=max(len(e) for e,w in edges)
    alpha=F(1,13)
    s=1-alpha
    d={i:sum(w for e,w in edges if i in e) for i in xs}
    Delta=max(sum(w for e,w in edges if i in e and j in e) for i,j in combinations(xs,2))
    act=[(e,alpha*w) for e,w in edges]
    for i in xs:
        t=prod(1-alpha*w for e,w in edges if i in e)
        act.append(({i},1-s/t if not alterar else alpha*(1-d[i])))
    exigir(all(0<=v<=1 for e,v in act),"probabilidad")
    past={S:0 for S in subconjuntos(xs)}
    lost={i:0 for i in xs}
    y={i:0 for i in xs}
    for B in subconjuntos(range(len(act))):
        prob=prod(v if j in B else 1-v for j,(e,v) in enumerate(act))
        hits=set().union(*(act[j][0] for j in B))
        rem=xs-hits
        for S in subconjuntos(rem):
            past[S]+=prob
        won=set()
        for j in B:
            if j<len(edges) and all(j==k or not(act[j][0]&act[k][0]) for k in B):
                won.update(act[j][0])
        for i in hits-won:
            lost[i]+=prob
        for e,w in edges:
            for i in e:
                if e-{i}<=rem:
                    y[i]+=prob*w*s**(1-len(e))
    for S,v in past.items():
        exigir(0<=v-s**len(S)<=alpha*comb(len(S),2)*Delta,"producto",sorted(S))
    for i in xs:
        exigir(lost[i]<=alpha*(1-d[i])+K*alpha**2,"pérdida")
        exigir(d[i]<=y[i]<=d[i]+alpha*comb(K,2)*Delta*s**(1-K),"grado antes de recortar")
    return len(past)

if __name__=="__main__":
    a=intervalos()
    b=restriccion("--self-test" in sys.argv)
    c=una_ronda("--auxiliar" in sys.argv)
    print("CONTROL_OK",a,b,c)

