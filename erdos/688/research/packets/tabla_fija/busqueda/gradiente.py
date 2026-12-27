from math import isqrt,prod
import subprocess,sys,json,time,os,pathlib
from functools import lru_cache

@lru_cache(None)
def primes(a,b):
 return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]

def gap(w,P):
 return sum(w)-sum(max(sum(w[k::p])for k in range(min(len(w),p)))for p in P)

proc=subprocess.Popen(["./dual"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
def leaf(m,hi,k,a,target=.2,steps=22):
 print(hi,m,k,a,steps,target,file=proc.stdin,flush=True)
 g,*w=proc.stdout.readline().split()
 if float(g)<=0:return None,float(g)
 w=list(map(int,w))
 if not len(w)==m:raise ValueError((m,k,a,g))
 return w,float(g)
def toint(w,P):
 w0=max(w)
 if w0<1:raise ValueError('zero')
 den=max(8,int(0.65*len(P)/max(1e-8,gap(w,P)/w0)))
 for z in [2**k for k in range(4,23) if 2**k>=den//4]+[w0]:
  v=[(t*z+w0//2)//w0 for t in w]
  t=gap(v,P)
  if t>0:return v,t
 raise ValueError('round')
def anchors(b,stop,k,d,base=None,steps=18,target=.65,trace=False):
 start=time.monotonic()
 P=primes(k+1,stop);M=prod(primes(7,k))
 m=b-d;u=((b+1)*((M+1)//2))%M
 needed=set(range(M)) if base is None else set(base)
 leaves=[];margins=[]
 pos=0
 while pos<=(M-1)//2:
  a=(u+pos)%M
  if a in needed:
   w,g=leaf(m,stop,k,a,target,steps)
   if w is None:
    if trace:print("fail",b,stop,k,d,a,pos,len(leaves),g,round(time.monotonic()-start,2),flush=True)
    return None
   v,t=toint(w,P)
   margins.append(t);leaves.append([a,v])
   for j in range(d+1):needed.discard((a+j)%M);needed.discard((b+1-a-j)%M)
  pos+=1
 if needed:raise ValueError(needed)
 print('OK',b,stop,k,d,len(leaves),min(margins or [0]),round(time.monotonic()-start,2),flush=True)
 return [b,stop,m,primes(7,k),leaves]
def store(folder,key,K):
 folder=pathlib.Path(folder);folder.mkdir(exist_ok=True)
 s=json.dumps(K,separators=(',',':'))+'\n'
 (folder/(str(key)+'.json')).write_text(s)
if __name__=="__main__":
 for b,hi,ds in [(521,540,[15,10,6,3]),(541,556,[9,6,3,1]),(557,562,[10,6,4,2]),(563,568,[8,5,3,1]),(569,570,[8,5,2,1]),(571,576,[7,4,2,1]),(577,586,[6,3,2,1]),(587,592,[4,2,1,0])]:
  for d in ds:
   t=anchors(b,hi,13,d,steps=27,target=.5,trace=True)
   if t:
    store('nogo3',b,t);break
  else:break
 proc.stdin.close();proc.wait()
