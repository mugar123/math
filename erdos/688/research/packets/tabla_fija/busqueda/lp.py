from math import isqrt
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np
from time import perf_counter as clock
import json,sys,pathlib
def primes(a,b):
 return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]
def cap(w,p):
 return max(sum(w[k::p]) for k in range(min(len(w),p)))
def lp(m,P,take):
 U=[x for x in range(1,m+1) if all(x%p!=a for p,a in zip(P,take))]
 P=P[len(take):];N=len(U)
 rows=[];cols=[];coeff=[];k=0
 for i,p in enumerate(P):
  B=[[]for _ in range(p)]
  for j,x in enumerate(U):B[x%p].append(j)
  for b in B:
   if len(b)<2:continue
   rows.extend([k]*(1+len(b)));cols.extend([N+i]+b);coeff.extend([-1]+[1]*len(b));k+=1
 A=coo_matrix((np.array(coeff,dtype=float),(rows,cols)),(k,N+len(P))).tocsc()
 z=linprog([-1]*N+[1]*len(P),A,np.zeros(k),bounds=[(0,1)]*N+[(1,None)]*len(P),method='highs-ds')
 target=max(1,int(-z.fun+1e-6))
 if z.fun >= -1e-6:return None
 w=[0]*m
 for den in ([1,2,3,4,6,8,12,16,24,32,48,64,96,128,192,256,512,1024,2048,4096,8192,16384,32768,65536,131072,2**20,2**26,2**35]):
  for x,b in zip(U,z.x[:N]):w[x-1]=round(float(b)*den)
  gap=sum(w)-sum(cap(w,p) for p in P)
  if gap>(target-1)*den:
   if not all(w[x-1]==0 for p,a in zip(primes(7,m),take) for x in range(a or p,m+1,p)):raise ValueError(take)
   return w,(gap-1)//max(w)
 raise ValueError(z.fun)
def seven(b):
 P=primes(7,b)
 for d in (3,1,0):
  m=b-d
  if d==3:seeds=[(4*(m+4))%7]
  elif d==1:seeds=[(4*(m+4))%7,(4*(m+2))%7,(4*(m+6))%7]
  else:seeds=[a for a in range(7) if a<=(m+1-a)%7]
  if {(a+h)%7 for s in seeds for a in (s,m+1-s) for h in range(d+1)}!=set(range(7)):raise ValueError(seeds)
  leaves=[];c=1000
  for a in seeds:
   r=lp(m,P,[a])
   if not r:break
   w,extra=r;leaves.append([a,w]);c=min(c,extra)
  else:return m,leaves,c
 return None
def gen():
 b=int(sys.argv[1]); stop=int(sys.argv[2]);dr=pathlib.Path('nogo');dr.mkdir(exist_ok=True)
 while b<=stop:
  t=clock()
  P=primes(7,b)
  r=seven(b)
  if not r:
   print('SEVEN FAIL',b,flush=True)
   break
  m,leaves,c=r
  bound=primes(b+1,5000)[c]-1
  print(b,m,bound,c,len(leaves),[max(w) for a,w in leaves],round(clock()-t,2),flush=True)
  (dr/('n%d.json'%b)).write_text(json.dumps([b,bound,m,leaves],separators=(',',':'))+'\n')
  b=bound+1
if __name__=='__main__':gen()
