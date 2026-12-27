"""Comprobación independiente en aritmética exacta. Ejecutar python3 sin -O."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

N = 60
K = F(108279, 100000)
k = F(541, 500)
M,L,H = N//6,N//4,N//2
rangos = {'I': (M,H), 'A': (M,H), 'B': (M,L), 'P': (H,N)}
assert __debug__ and 0<k<=K and N%12==0

def sistema(modo,args):
    if modo=='amplia':
        p,h,i,j,r,s,t,u=args
        assert L<=p<p+i<=H
        assert r in (0,2) and s in (-1,0,2) and t in (1,3,'A') and u in (1,3,'A')
        formas=[(1,0,'I'),(0,1,r),(1,-1,t),(1,1,u)]
        if s!=-1: formas.append((2,-1,s))
        return formas,(p,h),(i,j)
    if modo=='odd5':
        p,h,i,j=args
        assert M<=p<p+i<=L
        return [(1,0,'I'),(0,1,3),(2,1,'A'),(2,-1,'A'),(1,1,2),(1,-1,2)],(p,h),(i,j)
    if modo=='free':
        i,j,r,t=args
        assert r in (0,2) and t in (1,3,'A')
        return [(1,0,r),(0,1,t),(1,1,'P')],(i,j),(1,1)
    assert modo=='twice'
    i,j,t=args
    assert t in (1,3)
    return [(1,0,'B'),(0,1,t),(2,1,'P')],(i,j),(1,1)

@lru_cache(None)
def residuos(formas,par,cero):
    """Comprueba uniformidad de todas las marginales entre residuos admisibles."""
    lisos=[t for _,_,t in formas if t not in rangos]
    assert len(formas)<=6 and len(lisos)<=3
    assert par in (0,2) and -1<=cero<len(lisos)
    assert sum(t%2==0 for t in lisos)<=2
    for (a,b,_),(c,d,_) in combinations(formas,2):
        assert abs(a*d-b*c) in (1,2,3,4)
    objetivos=[]; cargas=[]
    cont=0; rem=par
    for u,v,t in formas:
        assert gcd(u,v)==1
        if t in rangos:
            objetivos.append({r for r in range(60) if gcd(60,r)==1})
            cargas.append(t)
        else:
            z=cont==cero; cont+=1
            r4=rem if t%2==0 else -1
            objetivos.append({r for r in range(60) if min(r%6,-r%6)==t
                              and (r4==-1 or r%4==r4) and (r%5==0)==z})
            cargas.append((t,r4,z))
            if t%2==0: rem=2-rem
    adm=[]
    for x,y in product(range(60),repeat=2):
        f=tuple((u*x+v*y)%60 for u,v,_ in formas)
        if all(i in s for i,s in zip(f,objetivos)): adm.append(f)
    assert adm
    for col,s in zip(zip(*adm),objetivos):
        assert set(col)==s and len(set(Counter(col).values()))==1
    return tuple(cargas)

datos=json.loads(Path(__file__).with_name('centro60.json').read_text())
a=defaultdict(F); uso=defaultdict(F); masas=defaultdict(F); beneficio=F()
for modo,*args,num in datos:
    assert isinstance(num,int) and num>0 and all(isinstance(z,int) or z=='A' for z in args)
    masa=F(num,10**10)
    masas[modo]+=masa/N
    if modo in ('a','b'):
        i,=args
        assert (L<=i<H if modo=='a' else M<=i<L)
        a[i]+=masa
        continue
    *args,par,cero=args
    formas,(p,h),(i,j)=sistema(modo,args)
    cargas=residuos(tuple(formas),par,cero)
    for (u,v,t),tipo in zip(formas,cargas):
        x=u*p+v*h; y=x+u*i+v*j
        lo,hi=sorted((x,y))
        li,ls=rangos.get(t,(0,H))
        assert li<=lo<hi<=ls
        for celda in range(lo,hi): uso[tipo,celda]+=masa/(hi-lo)
    beneficio+=masa*(1 if modo in ('free','twice') else len(formas)-1)
for i in range(M,H):
    assert 0<=a[i]<=1 and uso['I',i]<=a[i] and uso['A',i]<=2*a[i]
    if i<L: assert uso['B',i]<=2*a[i]
for (tipo,i),valor in uso.items():
    if tipo=='P': assert valor<=1
    if isinstance(tipo,tuple):
        r,rem,z=tipo
        nres=sum(1 for a0 in range(60) if min(a0%6,-a0%6)==r
                 and (rem==-1 or a0%4==rem) and (a0%5==0)==z)
        assert valor<=2*K*nres/60
coste=(K+2*masas['a']+4*masas['b']-beneficio/N)*k/K
print(len(datos),dict(masas))
print('coste',coste,'margen',F(1,2)-coste)
assert coste==F(54100226061719,108279000000000)
assert coste<F(1,2)-F(1,3000)
