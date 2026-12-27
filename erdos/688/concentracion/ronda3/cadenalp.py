from scipy.sparse import coo_matrix
from scipy.optimize import linprog
from itertools import product
from math import floor,ceil,gcd
from functools import lru_cache
import sys,json
from collections import Counter
import numpy as np
from array import array
N=int(sys.argv[1])
M=N//6;L=N//4; H=N//2
rows=array('i');cols=array('i');vals=array('d'); idx={};names=[];obj=[];b=[];coef=[]
def newcol(name,c,pairs):
 for k,x in pairs:
    if k not in idx:
        idx[k]=len(b);b.append(int(k[0] in ('bound','P')))
    rows.append(idx[k]);cols.append(len(names));vals.append(x)
 names.append(name);obj.append(0);coef.append(c)
@lru_cache(None)
def hole(i,j,r):
 assert i!=j
 return [((r,k),1/abs(j-i)) for k in range(min(i,j),max(i,j))]
def kind(i,a,b):
 return (i%2,(i+a)%3==0,(i+b)%5==0)
def cap(r):return (1 if r[1] else 2)*(1 if r[2] else 4)/15
kinds=list(product([0,1],[0,1],[0,1]))
def ok(u,v):
 return not (u[1] and v[1] or u[2] and v[2])
def count(p,h,i,j,chain,odd,which):
 # displacement h+k*p, k in chain, h parity odd
 forms=[]
 for k in chain:
    a=h+k*p;b=h+j+k*(p+i)
    if a*b<0 or a==b or max(abs(a),abs(b))>H:return
    forms.append((k,abs(a),abs(b)))
 tags=set()
 for r,t in product(range(3),range(5)):
    opts=[]
    for k,a,b in forms:
       u=((k+odd)%2,(k+r)%3==0,(k+t)%5==0)
       opts.append((u,'A') if u==(1,False,False) and min(a,b)>=M else (u,))
    for tag in product(*opts):tags.add(tag)
 for tag in tags:
    pairs=hole(p,p+i,'I')
    for (_,a,b),g in zip(forms,tag): pairs=pairs+hole(a,b,g)
    newcol((which,p,h,i,j,tag),-len(chain),pairs)
dirs=[(1,2),(2,1),(1,-2),(2,-1),(1,-3),(1,3),(3,1),(3,-1),(3,2),(3,-2),(2,-3),(2,3)]
if 'small' in sys.argv:dirs=dirs[:4]
for p in range(M,H):
 newcol(('a',p),4 if p<L else 2,[(('bound',p),1),(('I',p),-1),(('A',p),-2)]+([(('B',p),-2)] if p<L else []))
 for h in range(H-p+1):
  for i,j in dirs:
   if h+j<0 or p+i>(L if p<L else H): continue
   if p<L:
    count(p,h,i,j,(-2,-1,0,1,2),1,'B5')
    if '6' in sys.argv:count(p,h,i,j,(-3,-2,-1,0,1,2),1,'B6')
   else:
    count(p,h,i,j,(-1,0,1),0,'A3')
    count(p,h,i,j,(-2,-1,0,1),0,'A4')
for i in range(H):
 for j in range(H):
  for u in [t for t in kinds if t[0]==0]+(['B'] if M<=i<L else []):
   k=2 if u=='B' else 1
   s=k*i+j
   if s<H: continue
   for v in [t for t in kinds if t[0]==1]+(['A'] if j>=M else []):
    if v!='A' and u!='B' and not ok(u,v):continue
    newcol(('F',i,j,u,v),-1,hole(i,i+1,u)+hole(j,j+1,v)+hole(s,s+1+k,'P'))
newcol('k',N,[(key,-cap(key[0]))for key in list(idx) if isinstance(key[0],tuple)])
obj[-1]=-1
for col,c in enumerate(coef):
    cols.append(col); rows.append(len(b)); vals.append(c)
b.append(N/2)
matrix=coo_matrix((vals,(rows,cols)),shape=(len(b),len(obj))).tocsc()
print(matrix.shape,flush=True)
W=linprog(obj,matrix,b,method='highs-ipm',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
print(W.message,W.fun,flush=True)
cnt=Counter();data=[]; D=10**10
for name,w in zip(names,W.x):
    if name=='k' or w<1e-9:continue
    val=(min(D,ceil(w*D)+10) if name[0]=='a' else floor(w*D)-10)
    if val>0:data.append([*name,val]); cnt[name[0]]+=w/N
print(cnt)
with open('candidato'+str(N)+'.json','w') as f:json.dump(data,f)
