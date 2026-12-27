"""Verificación exacta. Cada celda representa 1/(2N) en la coordenada normalizada."""
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product, combinations
from math import gcd
import json,sys
import hashlib,subprocess
from argparse import ArgumentParser

def require(test, name):
    if not test:
        print("VIOLATION: "+json.dumps({"case":name},sort_keys=True))
        raise SystemExit(10)

def parser():
    a=ArgumentParser()
    a.add_argument("N",type=int,default=120,nargs="?")
    a.add_argument("K",type=Q,default=Q("1.130516"),nargs="?")
    a.add_argument("k",type=Q,default=Q("1.13045"),nargs="?")
    a.add_argument("--self-test",action="store_true")
    a.add_argument("--mutacion",action="store_true")
    a.add_argument("--json",action="store_true")
    return a.parse_args()

options=parser()
if options.self_test:
    child=[sys.executable,"-O",__file__]
    for extra,code,word in ((["--mutacion"],10,"VIOLATION: "),([],0,"Margen ")):
        test=subprocess.run(child+extra,capture_output=True,text=True,timeout=9)
        if test.returncode!=code or not test.stdout.startswith(word):
            raise SystemExit(f"Calibración fallida {test}")
        if code:
            require(json.loads(test.stdout[len(word):])=={"case":"mínimo de ganancia"},"control")
            print(test.stdout.strip())
    print("CONTROL_OK")
    raise SystemExit(0)

N,K,k=options.N,options.K,options.k
require(N % 12 == 0 and 1 < k < K, 'N % 12 == 0 and 1 < k < K')
M,L,H=N//6,N//4,N//2
bounds={'I':(2*M,2*H),'A':(2*M,2*H),'B':(2*M,2*L),'P':(2*H,2*N)}
choices={'A3':range(-1,2),'A4':range(-2,2),'B5':range(-2,3),'B6':range(-3,3)}
prob=defaultdict(Q)
use=defaultdict(Q)
totals=Counter()
raw=(Path(__file__).resolve().parents[2]/'research'/'packets'/'dobles'/f'dobles{N}.json').read_bytes()
data=json.loads(raw)
forms_count=0
cost=K
def normalize(t):
    if isinstance(t,str):
        require(t in ('A', 'B'), "t in ('A', 'B')")
        return t
    a,b,c=t
    require(a in (0, 1, 2) and b in (0, 1) and (c in (0, 1)), 'a in (0, 1, 2) and b in (0, 1) and (c in (0, 1))')
    return (a,b,c)
def even(t):
    return t=='B' or (isinstance(t,tuple) and t[0]!=1)
def residues(t):
    if isinstance(t,str):
        return {r for r in range(30) if gcd(r,30)==1}
    return {r for r in range(30) if (r%2,int(r%3==0),int(r%5==0))==(int(t[0]!=0),t[1],t[2])}
def check(forms,X,Y,m):
    global forms_count
    forms_count+=1
    targets=[]
    for a,b,t in forms:
        require(gcd(a, b) == 1, 'gcd(a, b) == 1')
        lo,hi=sorted([a*x+b*y for x,y in (X,Y)])
        l,h=bounds.get(t,(0,H if even(t) else 2*H))
        require(l <= lo < hi <= h, 'l <= lo < hi <= h')
        for z in range(lo,hi):
            use[t,z]+=m/(hi-lo)
        targets.append(residues(t))
    require({(1, 0), (0, 1)} <= {(a, b) for a, b, t in forms}, '{(1, 0), (0, 1)} <= {(a, b) for a, b, t in forms}')
    for (a,b,_),(c,d,_) in combinations(forms,2):
        require(abs(a * d - b * c) in (1, 2, 3, 4, 5, 6, 8, 10), 'abs(a * d - b * c) in (1, 2, 3, 4, 5, 6, 8, 10)')
    legal=[]
    for x,y in product(range(30),repeat=2):
        vals=[(a*x+b*y)%30 for a,b,t in forms]
        if all(r in z for r,z in zip(vals,targets)):
            legal.append(vals)
    require(legal, 'legal')
    for vals,tgt in zip(zip(*legal),targets):
        require(set(vals) == tgt and len(set(Counter(vals).values())) == 1, 'set(vals) == tgt and len(set(Counter(vals).values())) == 1')
for key,*args,w in data:
    require(isinstance(w, int) and w > 0, 'isinstance(w, int) and w > 0')
    m=Q(w,10**10)
    totals[key]+=m/N
    if key=='a':
        i,=args
        require(M <= i < H, 'M <= i < H')
        prob[i]+=m
        cost+=m*(4 if i<L else 2)/N
    elif key=='F':
        x,y,u,v=args
        u,v=normalize(u),normalize(v)
        require(even(u) and (not even(v)), 'even(u) and (not even(v))')
        X=(x*(2 if u=='B' else 1),2*y)
        Y=((x+1)*(2 if u=='B' else 1),2*y+2)
        check([(1,0,u),(0,1,v),(2,1,'P')],X,Y,m)
        cost-=m/N
    else:
        p,h,i,j,tags=args
        require(M <= p < p + i <= L if key[0] == 'B' else L <= p < p + i <= H, "M <= p < p + i <= L if key[0] == 'B' else L <= p < p + i <= H")
        require(0 <= h <= p and 0 <= h + j <= p + i, '0 <= h <= p and 0 <= h + j <= p + i')
        tags=list(map(normalize,tags))
        steps=choices[key]
        require(len(steps) == len(tags), 'len(steps) == len(tags)')
        k0=0 if even(tags[steps.index(0)]) else 1
        X=(2*p,h+k0*p)
        Y=(2*(p+i),h+j+k0*(p+i))
        forms=[(1,0,'I')]
        for v,t in zip(steps,tags):
            require(even(t) == ((v - k0) % 2 == 0), 'even(t) == ((v - k0) % 2 == 0)')
            sgn=1 if v>=0 else -1
            r=2 if even(t) else 1
            forms.append((sgn*(v-k0)//r,sgn*2//r,t))
        check(forms,X,Y,m)
        if 'B' in tags:totals['dentro']+=m/N
        cost-=m*len(tags)/N
for z in range(2*M,2*H):
    a=prob[z//2]
    require(0 <= a <= 1, '0 <= a <= 1')
    require(use['I', z] <= a / 2, "use['I', z] <= a / 2")
    require(use['A', z] <= a, "use['A', z] <= a")
    if z<2*L:require(use['B', z] <= a, "use['B', z] <= a")
for z in range(2*H,2*N):require(use['P', z] <= Q(1, 2), "use['P', z] <= Q(1, 2)")
for t,z in use:
    if isinstance(t,tuple):
        require(use[t, z] <= K * len(residues(t)) / 30, 'use[t, z] <= K * len(residues(t)) / 30')
gap=Q(1,2)-cost*k/K
require(gap>(Q(1,30000) if options.mutacion else Q(1,50000)),"mínimo de ganancia")
require(totals["dentro"]>Q(217,10000),"masa de dobles")
if options.json:
    print(json.dumps({"registros": len(data), "formas": forms_count, "margen": str(gap),
            "masa_B": str(totals["dentro"]), "kappa": str(k), "K": str(K),
            "capacidad": True, "uniformidad": True, "geometria": True, "datos": hashlib.sha256(raw).hexdigest()},
            sort_keys=True,ensure_ascii=False))
else:
    print("Margen",gap,float(gap))
    print("Registros",len(data),"masas",{x:float(v) for x,v in totals.items()})
    print("K",K,"kappa",k)
