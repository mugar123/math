"""Verificación exacta del certificado de sexto.md. Ejecutar sin -O."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

N = 120
M, L, H = N//6, N//4, N//2
K = F(1050567, 1000000)
k = F(21, 20)
datos = json.loads(Path(__file__).with_name('sexto.json').read_text())
a = defaultdict(F)
uso = defaultdict(F)
masas = defaultdict(F)
beneficio = F()
rangos = {'I': (M, H), 'A': (M, H), 'B': (M, L), 'P': (H, N)}

def cargar(tipo, x, y, masa):
    lo, hi = sorted((x, y))
    li, ls = rangos.get(tipo, (0, H))
    assert li <= lo < hi <= ls,(modo, args, tipo, x,y)
    for j in range(lo, hi):
        uso[tipo, j] += masa / (hi - lo)

def verificar(formas, origen, paso, masa):
    """Cada forma es (coeficiente 1, coeficiente 2, tipo).
    El tipo 4 o 5 es para t liso par con 2t de tipo 0 o 2, respectivamente.
    """
    assert len(formas) <= 5 and sum(isinstance(t,int) for _,_,t in formas) <= 2
    for (a1,b1,_),(a2,b2,_) in combinations(formas,2):
        assert abs(a1*b2-a2*b1) in (1,2,3,4)
    for u,v,t in formas:
        assert gcd(u,v) == 1
        x = u*origen[0]+v*origen[1]
        y = x+u*paso[0]+v*paso[1]
        if t in (6,7,8,9):
            cargar((0 if t in (6,8) else 2),x,y,masa)
            cargar(4+(t-6),x,y,masa)
        elif t in (4,5):
            cargar(t,2*x,2*y,masa)
            cargar(0 if t == 4 else 2,2*x,2*y,masa)
        else:
            cargar(t,x,y,masa)
    # Clases módulo 12. Para cada liso par ordinario comprobamos
    # separadamente ambas posibilidades módulo 4.
    assert sum(t in (0,2) for _,_,t in formas)<=1
    for rem in [0,2]:
        tipos = {0:{r for r in range(12) if r%6 == 0 and r%4 == rem},
                 1:{1,5,7,11},
                 2:{r for r in range(12) if r%6 in (2,4) and r%4 == rem},
                 3:{3,9}, 4:{0,6}, 5:{2,4,8,10},
                 6:{0},7:{4,8},8:{6},9:{2,10}}
        objetivos = [tipos.get(t,tipos[1]) for _,_,t in formas]
        filas = [tuple((u*x+v*y)%12 for u,v,_ in formas)
                 for x,y in product(range(12),repeat=2)]
        adm = [f for f in filas if all(i in s for i,s in zip(f,objetivos))]
        assert adm
        for col,s in zip(zip(*adm),objetivos):
            assert set(col)==s and len(set(Counter(col).values()))==1

for modo,*args,num in datos:
    masa=F(num,10**8)
    assert masa>0
    masas[modo] += masa/N
    if modo in ('a','b'):
        i,=args
        assert (L<=i<H if modo=='a' else M<=i<L)
        a[i]+=masa
        continue
    if modo=='mixed':
        p,h,d,i,j,r=args
        assert L<=p<p+i<=H and r in (0,2) and d in (-1,1)
        verificar([(1,0,'I'),(0,1,r),(1,d,'A'),(1,-d,r+1)],(p,h),(i,j),masa)
        beneficio+=3*masa
    elif modo=='odd4':
        p,h,i,j,d=args
        assert M<=p<p+i<=L and d in (-1,1)
        verificar([(1,0,'I'),(0,1,3),(2,1,'A'),(2,-1,'A'),(1,d,2)],
                  (p,h),(i,j),masa)
        beneficio+=4*masa
    elif modo=='slot4':
        p,v,i,j,r,t=args
        assert L<=p<p+i<=H and (r,t) in [(1,'A'),(3,'A'),('A',1),('A','A')]
        verificar([(1,0,'I'),(0,1,'B'),(-1,2,r),(3,-2,t),(1,-1,5 if r==3 else 4)],
                  (p,v),(i,j),masa)
        beneficio+=4*masa
    elif modo=='slot5':
        p,h,i,j,z=args
        assert L<=p<p+i<=H and z in (0,1)
        verificar([(1,0,'I'),(0,1,6 if z else 8),(2,-1,9 if z else 7),
                   (1,-1,'A'),(1,1,'A')], (p,h),(i,j),masa)
        beneficio+=4*masa
    elif modo=='side':
        p,h,j,d,r,t=args
        assert L<=p<H and d in (-1,1) and j==-1
        assert min(h,h+2*j)>=0 and r in (1,3,'A') and t in (1,3,'A')
        verificar([(1,0,'I'),(1,d,r),(1,-d,t)],(p,h),(1,2*j),masa)
        beneficio+=2*masa
    elif modo=='free':
        i,j,r,t=args
        assert r in (0,2) and t in (1,3,'A')
        verificar([(1,0,r),(0,1,t),(1,1,'P')],(i,j),(1,1),masa)
        beneficio+=masa
    else:
        assert modo=='twice'
        i,j,t=args
        assert t in (1,3)
        verificar([(1,0,'B'),(0,1,t),(2,1,'P')],(i,j),(1,1),masa)
        beneficio+=masa
for i in range(M,H):
    assert 0<=a[i]<=1 and uso['I',i]<=a[i] and uso['A',i]<=2*a[i]
    if i<L:
        assert uso['B',i]<=2*a[i]
for i in range(H):
    for r,w in enumerate([2,4,4,2,1,2,1,2]):
        assert uso[r,i]<=K*w/6
for i in range(H,N):
    assert uso['P',i]<=1
coste=(K+2*masas['a']+4*masas['b']-beneficio/N)*k/K
assert coste<F(1,2)-F(1,4000)
assert coste==F(2000002787,4002160000)
print(len(datos),dict(masas))
print('coste',coste,'margen',F(1,2)-coste)
