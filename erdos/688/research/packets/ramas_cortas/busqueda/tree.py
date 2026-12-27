from math import isqrt,prod
import json,sys,subprocess,time,pathlib
from functools import lru_cache

@lru_cache(None)
def primes(a,b):
    return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]

def leaf(m,hi,k,a,target=.2,steps=22):
    print(hi,m,k,a,steps,target,file=proc.stdin,flush=True)
    g,*w=proc.stdout.readline().split()
    if float(g)<=0:return None,float(g)
    w=list(map(int,w))
    if len(w)!=m:raise ValueError((m,k,a,g))
    return w,float(g)

def budgets(w,P):
    # Guardar las cotas exactas por si se puede acortar.
    return [[sum(w[j::p]) for j in range(p)] for p in P]

def shorten(w,P,extra):
    B=budgets(w,P)
    maxima=[max(t)for t in B]
    g=sum(w)-sum(maxima)
    if g<=0:return None
    d=0;least=g
    for i in range(len(w)-1,max(0,len(w)-1-extra),-1):
        g-=w[i]
        if w[i]:
            for j,p in enumerate(P):
                t=B[j];r=i%p
                was=t[r]
                t[r]-=w[i]
                if was==maxima[j]:
                    maxima[j]=max(t)
                    g+=was-maxima[j]
        if g<=0:break
        d+=1
        least=g
    return d,least

def narrow(w,P,g,extra):
    # Proponer redondeos y comprobarlos de nuevo sobre datos enteros.
    for den in ([32,64,128,256,512,1024,2048,8192,65536,100000000] if g>.05 else [512,2048,8192,65536,100000000]):
        z=[(v*den+50000000)//100000000 for v in w]
        t=shorten(z,P,extra)
        if t:
            d,margin=t
            return z[:len(w)-d],margin
    return None

proc=subprocess.Popen(["./dual"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
def solve(b,r,limit=23,depth=0,steps=22,start=13):
    allp=primes(7,limit);M=prod(primes(7,start-1));left=set(range(M))
    levels=[]
    for p in (k for k in allp if k>=start):
        t0=time.monotonic();P=primes(p+1,r)
        need={x+j*M for x in left for j in range(p)}
        M*=p
        if M>2000000000:raise ValueError("period too large")
        u=((b+1)*((M+1)//2))%M
        todo=sorted((x-u)%M for x in need if (x-u)%M<=M//2)
        original=len(need);witnesses=[];skips=cuts=0;bad=0;gaps=[]
        for i,j in enumerate(todo):
            a=(u+j)%M
            if a not in need:continue
            if i%150==0:print("case",i,len(todo),len(witnesses),bad,round(time.monotonic()-t0,1),flush=True)
            aim=(.85 if (a+1)%M in need else .065)
            w,g=leaf(b,r,p,a,aim,steps)
            if w is None:
                bad+=1
                continue
            t=narrow(w,P,g,12)
            if t is None:
                bad+=1
                continue
            v,gap=t;d=b-len(v)
            witnesses.append((a,v));gaps.append(gap)
            for h in range(d+1):
                need.discard((a+h)%M);need.discard((b+1-a-h)%M)
            cuts+=d
        left=need
        print("level",b,r,p,"M",M,"initial",original,"reps",len(todo),"cert",len(witnesses),"margin",min(gaps or [0]),"lost",len(left),"cuts",cuts,"time",round(time.monotonic()-t0,2),flush=True)
        levels.append([p,witnesses])
        if not left:break
        if len(left)>3000:break
    path=pathlib.Path("tree_%s_%s.json"%(b,r))
    path.write_text(json.dumps([b,r,start,levels],separators=(',',':'))+'\n')
    print("open",len(left),sorted(left)[:10],flush=True)
    return not left

if __name__=="__main__":
    for pair in sys.argv[1:]:
        b,r=map(int,pair.split(","))
        if not solve(b,r):break
    proc.stdin.close();proc.wait()
