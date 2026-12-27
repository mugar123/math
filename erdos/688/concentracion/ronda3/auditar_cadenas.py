"""Revisión independiente de cadenalp. Aritmética exacta, Python sin -O."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, ceil
from pathlib import Path
import sys,json

@lru_cache(None)
def residuos(tipo):
    if isinstance(tipo,str):
        assert tipo in ('I','A','B','P')
        return frozenset(a for a in range(30) if gcd(a,30)==1)
    assert len(tipo)==3 and all(b in (0,1) for b in tipo)
    return frozenset(a for a in range(30) if (a%2,a%3==0,a%5==0)==tipo)

@lru_cache(None)
def auditar(formas):
    assert 3<=len(formas)<=7
    for (u,v,_),(s,t,_) in combinations(formas,2):
        assert 1<=abs(u*t-v*s)<=5
    for u,v,_ in formas: assert gcd(u,v)==1
    objetivos=[residuos(t) for _,_,t in formas]
    permitidos=[]
    for a,b in product(range(30),repeat=2):
        fila=tuple((u*a+v*b)%30 for u,v,_ in formas)
        if all(r in obj for r,obj in zip(fila,objetivos)):
            permitidos.append(fila)
    assert permitidos
    for col,obj in zip(zip(*permitidos),objetivos):
        assert set(col)==obj and len(set(Counter(col).values()))==1
def tipo(t):
    return tuple(t) if isinstance(t,list) else t

def verificar(N,archivo,K=None,k=None):
    assert N%12==0 and __debug__
    M,L,H=N//6,N//4,N//2
    datos=json.loads(Path(archivo).read_text())
    gasto=defaultdict(F); seleccion=defaultdict(F)
    masas=defaultdict(F); costes=F(); ganancias=F()
    for modo,*args,num in datos:
        assert type(num)==int and num>0
        w=F(num,10**10)
        masas[modo]+=w/N
        if modo=='a':
            celda,=args
            assert M<=celda<H
            seleccion[celda]+=w
            costes+=w*(4 if celda<L else 2)/N
            continue
        if modo=='F':
            p,h,x,y=args
            i=j=1
            r=2 if x=='B' else 1
            assert x=='B' or (isinstance(x,list) and x[0]==0)
            assert y=='A' or (isinstance(y,list) and y[0]==1)
            formas=[(1,0,tipo(x)),(0,1,tipo(y)),(r,1,'P')]
            ganancias+=w/N
        else:
            p,h,i,j,tipos=args
            a,b={'A3':(-1,1),'A4':(-2,1),'B5':(-2,2),'B6':(-3,2)}[modo]
            assert (L<=p<p+i<=H if modo[0]=='A' else M<=p<p+i<=L)
            assert 0<=h<=p and 0<=h+j<=p+i
            assert len(tipos)==b-a+1
            formas=[(1,0,'I')]
            for d,t in enumerate(tipos,a):
                assert t=='A' or isinstance(t,list)
                x=h+d*p; y=h+j+d*(p+i)
                assert x*y>=0 and x!=y
                signo=1 if max(x,y)>0 else -1
                formas.append((signo*d,signo,tipo(t)))
            ganancias+=w*len(tipos)/N
        auditar(tuple(formas))
        for u,v,t in formas:
            x=u*p+v*h; y=x+u*i+v*j
            low,high=sorted((x,y))
            lo,hi={'I':(M,H),'B':(M,L),'A':(M,H),'P':(H,N)}.get(t,(0,H))
            assert lo<=low<high<=hi
            for z in range(low,high): gasto[t,z]+=w/(high-low)
    assert all(0<=w<=1 for w in seleccion.values())
    minimo=F()
    for (t,z),w in gasto.items():
        if isinstance(t,tuple): minimo=max(minimo,15*w/len(residuos(t)))
        elif t=='P': assert w<=1
        else: assert w<=seleccion[z]*(1 if t=='I' else 2)
    if K is None: K=F(ceil(minimo*10**6),10**6)
    assert minimo<=K
    if k is None: k=F((K*1000)//1,1000)
    assert 0<k<=K
    coste=k*(K+costes-ganancias)/K
    print(N,len(datos),dict(masas))
    print('K,k',K,k,'minimo',minimo,'coste',coste,'margen',F(1,2)-coste,float(F(1,2)-coste))
    assert coste<F(1,2)
    return coste
if __name__=='__main__':
    for s in sys.argv[1:]:
        verificar(int(s),Path(__file__).parent/('cad'+s+'.json'), k=F('1.1167') if s=='120' else None)
